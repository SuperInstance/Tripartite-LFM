"""Harness invariants. These tests do not call a model."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tripartite import arbitrate, learn
from tripartite.cost import CostModel, brier, gaussian_nll
from tripartite.fuel import FuelLedger
from tripartite.minds import Logos, Pathos
from tripartite.witness import WitnessChain


ROOT = Path(__file__).resolve().parents[1]


class WitnessTests(unittest.TestCase):
    def test_chain_verifies_and_detects_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            chain = WitnessChain(Path(tmp) / "witness.jsonl")
            chain.append("answer", {"n": 1})
            chain.append("answer", {"n": 2})
            self.assertTrue(chain.verify()["ok"])
            lines = chain.path.read_text(encoding="utf-8").splitlines()
            record = json.loads(lines[1])
            record["body"]["n"] = 99
            lines[1] = json.dumps(record)
            chain.path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            self.assertFalse(chain.verify()["ok"])


class LearnTests(unittest.TestCase):
    def test_reward_follows_the_verdict(self):
        self.assertGreater(learn.reward_for("PASS", True), 0)
        self.assertLess(learn.reward_for("FAIL", True), 0)
        self.assertEqual(learn.reward_for("REFUSE", False), 0)

    def test_observation_uses_the_machine(self):
        bits = learn.observation_bits(
            {"contended": True, "mem_available_mb": 40000, "junction_c": 55},
            "hello",
            {"must_include": ["Thor"]},
            "human",
        )
        self.assertIn(3, bits)
        self.assertIn(4, bits)
        self.assertIn(6, bits)


class FuelTests(unittest.TestCase):
    def test_debit_reduces_remaining(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = FuelLedger(Path(tmp) / "fuel.json", budget_j=10)
            self.assertTrue(ledger.can_afford(4))
            ledger.debit(4, "r1", measured=True)
            self.assertAlmostEqual(ledger.remaining_j, 6)
            self.assertFalse(ledger.can_afford(7))


class ScoreTests(unittest.TestCase):
    def test_proper_scores_prefer_truth(self):
        self.assertLess(brier(0.9, True), brier(0.2, True))
        self.assertLess(gaussian_nll(10, 10, 2), gaussian_nll(30, 10, 2))

    def test_model_learns_from_observation(self):
        with tempfile.TemporaryDirectory() as tmp:
            model = CostModel(Path(tmp) / "cost.json")
            forecast = model.forecast("lfm2-350m", 16, 20000)
            model.observe("lfm2-350m", forecast, latency_ms=800, energy_j=12, tokens=16)
            self.assertEqual(model.observations("lfm2-350m"), 1)
            self.assertEqual(model.score_summary()["n"], 1)


class ArbitrationTests(unittest.TestCase):
    def setUp(self):
        self.policy, self.digest = arbitrate.load_policy(ROOT / "policy" / "arbitration.json")

    def test_veto_beats_every_mind(self):
        decision = arbitrate.decide(
            self.policy,
            "operator veto",
            {"verdict": "ADMIT", "reasons": []},
            {"verdict": "PASS", "reasons": []},
            {"form": "plain"},
        )
        self.assertEqual(decision["verdict"], "REFUSE")
        self.assertEqual(decision["winner"], "external_veto")

    def test_hardware_beats_a_passing_goal(self):
        decision = arbitrate.decide(
            self.policy,
            None,
            {"verdict": "REFUSE", "reasons": ["too hot"]},
            {"verdict": "PASS", "reasons": []},
            {"form": "plain"},
        )
        self.assertEqual(decision["winner"], "hardware_feasibility")

    def test_open_is_not_pass(self):
        decision = arbitrate.decide(
            self.policy,
            None,
            {"verdict": "ADMIT", "reasons": []},
            {"verdict": "OPEN", "reasons": ["no checkable success criterion was declared"]},
            {"form": "structured"},
        )
        self.assertEqual(decision["verdict"], "OPEN")

    def test_pathos_cannot_change_content(self):
        with self.assertRaises(RuntimeError):
            arbitrate.assert_content_unchanged("keep 3.14", {"content": "keep 3.15", "form": "plain", "rendered": "keep 3.15"})


class MindPrivacyTests(unittest.TestCase):
    def test_logos_open_without_a_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            logos = Logos(Path(tmp) / "logos.json")
            logos.set_goal("hello", None)
            judged = logos.judge("hello there")
            self.assertEqual(judged["verdict"], "OPEN")

    def test_logos_fail_closed_on_missing_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            logos = Logos(Path(tmp) / "logos.json")
            logos.set_goal("say Thor", {"must_include": ["Thor"]})
            judged = logos.judge("a small computer")
            self.assertEqual(judged["verdict"], "FAIL")

    def test_logos_does_not_accept_a_digit_inside_a_longer_number(self):
        with tempfile.TemporaryDirectory() as tmp:
            logos = Logos(Path(tmp) / "logos.json")
            logos.set_goal("2+2", {"must_include": ["4"]})
            judged = logos.judge("24")
            self.assertEqual(judged["verdict"], "FAIL")
            logos.set_goal("2+2", {"exact": "4"})
            self.assertEqual(logos.judge("4")["verdict"], "PASS")

    def test_pathos_structured_form_keeps_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            pathos = Pathos(Path(tmp) / "pathos.json")
            pathos.observe_request("agent")
            view = pathos.present("exact content", "OPEN")
            arbitrate.assert_content_unchanged("exact content", view)
            self.assertEqual(view["form"], "structured")

    def test_pathos_publish_omits_event_history_from_counts_call(self):
        with tempfile.TemporaryDirectory() as tmp:
            pathos = Pathos(Path(tmp) / "pathos.json")
            pathos.consume("abc", "edited")
            published = pathos.published_counts()
            self.assertNotIn("events", published)
            self.assertEqual(published["audience"], "human")


if __name__ == "__main__":
    unittest.main()
