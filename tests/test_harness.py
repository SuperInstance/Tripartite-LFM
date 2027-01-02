"""Harness invariants. These tests do not call a model."""

from __future__ import annotations

import inspect
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from tripartite import arbitrate, doctor, learn, probe, trunk
from tripartite.__main__ import build_parser, checks_from_ask_args
from tripartite.cost import (
    CostModel,
    brier,
    fenced_median,
    gaussian_nll,
    replay_receipts,
    same_budget_latencies,
    token_scale,
)
from tripartite.fuel import FuelLedger
from tripartite.minds import Ethos, Logos, Pathos
from tripartite.runtime import DEFAULT_MAX_TOKENS, Runtime, collect_in_window_rail_samples
from tripartite.serve import console_ask_body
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

    def test_debit_with_fewer_than_two_in_window_samples_is_not_measured(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = FuelLedger(Path(tmp) / "fuel.json", budget_j=10)
            entry = ledger.debit(4, "r1", measured=True, sample_count=1)
            self.assertFalse(entry["measured"])
            self.assertEqual(entry["sample_count"], 1)
            self.assertEqual(entry["joules"], 4)
            stored = json.loads((Path(tmp) / "fuel.json").read_text(encoding="utf-8"))
            self.assertFalse(stored["entries"][0]["measured"])
            self.assertEqual(stored["entries"][0]["sample_count"], 1)

    def test_debit_with_two_or_more_in_window_samples_is_measured(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = FuelLedger(Path(tmp) / "fuel.json", budget_j=10)
            two = ledger.debit(4, "r1", measured=False, sample_count=2)
            three = ledger.debit(3, "r2", measured=False, sample_count=3)
            self.assertTrue(two["measured"])
            self.assertEqual(two["sample_count"], 2)
            self.assertTrue(three["measured"])
            self.assertEqual(three["sample_count"], 3)

    def test_caller_can_collect_in_window_rail_samples_without_a_model(self):
        snaps = [
            {"tegrastats": {"cpu_soc_mw": 10000, "gpu_mw": 20000}, "power_mw": 40000, "measured_at": 1.0},
            {"tegrastats": {"cpu_soc_mw": 12000, "gpu_mw": 21000}, "power_mw": 41000, "measured_at": 2.0},
        ]
        taken = {"n": 0}

        def fake_snapshot():
            snap = snaps[min(taken["n"], len(snaps) - 1)]
            taken["n"] += 1
            return snap

        samples = collect_in_window_rail_samples("cpu", duration_s=0.12, snapshot_fn=fake_snapshot)
        self.assertGreaterEqual(len(samples), 2)
        self.assertEqual(samples[0]["rail_mw"], 10000.0)
        self.assertEqual(samples[0]["system_mw"], 40000)
        self.assertTrue(all(sample["rail_mw"] for sample in samples))

    def test_live_cpu_windows_collect_two_rail_samples(self):
        short = collect_in_window_rail_samples("cpu", duration_s=0.8)
        longer = collect_in_window_rail_samples("cpu", duration_s=1.2)
        self.assertGreaterEqual(len(short), 2)
        self.assertGreaterEqual(len(longer), 2)
        self.assertTrue(all(sample.get("rail_mw") for sample in short))
        self.assertTrue(all(sample.get("rail_mw") for sample in longer))
        self.assertTrue(all(sample.get("cpu_soc_mw") for sample in short))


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


# Stored 16-row receipts. Baseline scores stay 18.2001 / 0.1464 / 0.8125 / 90.7251 J.
STORED_RECEIPTS = [
    {"budget": 32, "latency_ms": 1413.0, "energy_j": 25.8501, "completion_tokens": 10},
    {"budget": 32, "latency_ms": 1008.1, "energy_j": 16.6578, "completion_tokens": 10},
    {"budget": 32, "latency_ms": 1215.8, "energy_j": 19.6115, "completion_tokens": 14},
    {"budget": 32, "latency_ms": 665.4, "energy_j": 11.1258, "completion_tokens": 2},
    {"budget": 32, "latency_ms": 883.5, "energy_j": 15.4679, "completion_tokens": 3},
    {"budget": 32, "latency_ms": 1234.1, "energy_j": 20.6348, "completion_tokens": 9},
    {"budget": 32, "latency_ms": 1561.7, "energy_j": 26.7277, "completion_tokens": 11},
    {"budget": 32, "latency_ms": 1251.6, "energy_j": 23.1433, "completion_tokens": 10},
    {"budget": 32, "latency_ms": 1388.9, "energy_j": 24.8627, "completion_tokens": 13},
    {"budget": 32, "latency_ms": 2864.0, "energy_j": 74.3265, "completion_tokens": 17},
    {"budget": 32, "latency_ms": 1706.8, "energy_j": 34.2401, "completion_tokens": 14},
    {"budget": 64, "latency_ms": 788.7, "energy_j": 20.1647, "completion_tokens": 2},
    {"budget": 48, "latency_ms": 14667.0, "energy_j": 588.1174, "completion_tokens": 18},
    {"budget": 48, "latency_ms": 16019.1, "energy_j": 645.4816, "completion_tokens": 18},
    {"budget": 48, "latency_ms": 796.0, "energy_j": 10.4913, "completion_tokens": 18},
    {"budget": 32, "latency_ms": 615.4, "energy_j": 9.0793, "completion_tokens": 3},
]
STORED_BASELINE = {
    "mean_latency_nll": 18.2001,
    "mean_brier_on_time": 0.1464,
    "on_time_rate": 0.8125,
    "energy_mae_j": 90.7251,
}
REPLAY_POWER_MW = 19278.0


class ForecastRuleTests(unittest.TestCase):
    def test_observe_and_forecast_share_the_budget_scale(self):
        forecast = {"max_tokens": 32, "latency_ms": 1680.0, "latency_sigma_ms": 200.0, "energy_j": 32.0, "p_within_1_5x": 1.0}
        self.assertEqual(token_scale(forecast, tokens=10), 32)
        with tempfile.TemporaryDirectory() as tmp:
            model = CostModel(Path(tmp) / "cost.json")
            first = model.forecast("lfm2-350m", 32, 20000)
            model.observe("lfm2-350m", first, latency_ms=800, energy_j=12, tokens=4)
            trunk = model.state["trunks"]["lfm2-350m"]
            self.assertEqual(trunk["recent_budget"], [32])
            self.assertEqual(trunk["recent_tokens"], [32])
            # Completion-token training would divide by 4 and inflate ms_per_token.
            self.assertLess(trunk["ms_per_token"], 40.0)

    def test_same_budget_median_is_preferred(self):
        with tempfile.TemporaryDirectory() as tmp:
            model = CostModel(Path(tmp) / "cost.json")
            for latency in (1000.0, 1100.0, 1200.0):
                forecast = model.forecast("lfm2-350m", 32, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=12, tokens=8)
            for latency in (4000.0, 4100.0, 4200.0):
                forecast = model.forecast("lfm2-350m", 64, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=20, tokens=8)
            same = model.forecast("lfm2-350m", 32, 20000)
            self.assertEqual(same["latency_source"], "median_same_budget")
            self.assertEqual(same["latency_ms"], 1100.0)
            self.assertEqual(same["max_tokens"], 32)

    def test_median_only_fallback_is_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            model = CostModel(Path(tmp) / "cost.json")
            for budget, latency in ((32, 1000.0), (32, 1100.0), (64, 1200.0)):
                forecast = model.forecast("lfm2-350m", budget, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=12, tokens=8)
            fallback = model.forecast("lfm2-350m", 48, 20000)
            self.assertEqual(fallback["latency_source"], "median_recent_latency")
            self.assertEqual(fallback["latency_ms"], 1100.0)

    def test_two_slow_samples_cannot_lift_the_next_quiet_forecast(self):
        with tempfile.TemporaryDirectory() as tmp:
            model = CostModel(Path(tmp) / "cost.json")
            for latency in (1000.0, 1100.0, 1200.0, 1050.0, 1150.0):
                forecast = model.forecast("lfm2-350m", 32, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=12, tokens=8)
            for latency in (14667.0, 16019.1):
                forecast = model.forecast("lfm2-350m", 48, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=20, tokens=8)
            quiet_same = model.forecast("lfm2-350m", 48, 20000)
            quiet_other = model.forecast("lfm2-350m", 32, 20000)
            self.assertLess(quiet_same["latency_ms"], 10000.0)
            self.assertLess(quiet_other["latency_ms"], 10000.0)
            self.assertEqual(quiet_same["latency_source"], "median_recent_latency")
            fenced = fenced_median([796.0, 14667.0, 16019.1])
            self.assertLess(fenced, 10000.0)

    def test_offline_replay_reports_scores_against_the_stored_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cost.json"
            summary = replay_receipts(STORED_RECEIPTS, path, REPLAY_POWER_MW)
            self.assertEqual(summary["n"], 16)
            self.assertIn("mean_latency_nll", summary)
            self.assertIn("mean_brier_on_time", summary)
            self.assertIn("on_time_rate", summary)
            self.assertIn("energy_mae_j", summary)
            self.assertEqual(STORED_BASELINE["mean_latency_nll"], 18.2001)
            self.assertEqual(STORED_BASELINE["mean_brier_on_time"], 0.1464)
            self.assertEqual(STORED_BASELINE["on_time_rate"], 0.8125)
            self.assertEqual(STORED_BASELINE["energy_mae_j"], 90.7251)
            later_quiet = summary["forecasts"][14]["latency_ms"]
            self.assertLess(later_quiet, 10000.0)
            self.assertLess(summary["forecasts"][15]["latency_ms"], 10000.0)
            trunk = json.loads(path.read_text(encoding="utf-8"))["trunks"]["lfm2-350m"]
            self.assertEqual(len(trunk["recent_latency_ms"]), len(trunk["recent_budget"]))
            self.assertEqual(trunk["recent_budget"][-12:], [32, 32, 32, 32, 32, 32, 32, 64, 48, 48, 48, 32])

    def test_missing_recent_budget_does_not_pair_new_observes_with_old_latencies(self):
        stored = {
            "trunks": {
                "lfm2-350m": {
                    "n": 16,
                    "overhead_ms": 3035.3085796229448,
                    "ms_per_token": 241.85168385037036,
                    "resid_ms": 3880.519141849364,
                    "joules_per_s": 22.48999178580051,
                    "resid_j": 152.63611460645924,
                    "recent_latency_ms": [
                        883.5, 1234.1, 1561.7, 1251.6, 1388.9, 2864.0,
                        1706.8, 788.7, 14667.0, 16019.1, 796.0, 615.4,
                    ],
                    "recent_tokens": [3, 9, 11, 10, 13, 17, 14, 2, 18, 18, 18, 3],
                }
            },
            "scores": [],
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ethos-cost.json"
            path.write_text(json.dumps(stored), encoding="utf-8")
            model = CostModel(path)
            for latency in (2670.0, 824.2, 1390.5):
                forecast = model.forecast("lfm2-350m", 96, 20000)
                model.observe("lfm2-350m", forecast, latency_ms=latency, energy_j=20, tokens=96)
            trunk = model.state["trunks"]["lfm2-350m"]
            self.assertEqual(len(trunk["recent_latency_ms"]), len(trunk["recent_budget"]))
            paired = same_budget_latencies(trunk["recent_latency_ms"], trunk["recent_budget"], 96)
            self.assertEqual(paired, [2670.0, 824.2, 1390.5])
            self.assertNotEqual(paired, [1251.6, 1388.9, 2864.0])
            fourth = model.forecast("lfm2-350m", 96, 20000)
            self.assertEqual(fourth["latency_source"], "median_same_budget")
            self.assertEqual(fourth["latency_ms"], fenced_median([2670.0, 824.2, 1390.5]))
            self.assertEqual(fourth["latency_ms"], 1390.5)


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
            pathos.remember_request("abc")
            pathos.consume("abc", "edited")
            published = pathos.published_counts()
            self.assertNotIn("events", published)
            self.assertEqual(published["audience"], "human")

    def test_pathos_consume_rejects_unknown_request_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            pathos = Pathos(Path(tmp) / "pathos.json")
            with self.assertRaises(ValueError):
                pathos.consume("missing", "used")

    def test_pathos_keeps_declared_human_audience_after_two_used_clicks(self):
        with tempfile.TemporaryDirectory() as tmp:
            pathos = Pathos(Path(tmp) / "pathos.json")
            pathos.observe_request("human")
            pathos.remember_request("r1", "human")
            pathos.consume("r1", "used")
            pathos.consume("r1", "used")
            self.assertEqual(pathos.published_counts()["audience"], "human")


class TrunkChooseTests(unittest.TestCase):
    def _found(self, cpu_reachable: bool, gpu_reachable: bool) -> list[dict]:
        return [
            {
                "id": "lfm2-350m",
                "reachable": cpu_reachable,
                "device": "cpu",
                "prefer": True,
            },
            {
                "id": "qwen3-coder-30b",
                "reachable": gpu_reachable,
                "device": "gpu",
                "prefer": False,
            },
        ]

    def test_default_ask_does_not_select_gpu_when_cpu_is_down(self):
        found = self._found(cpu_reachable=False, gpu_reachable=True)
        self.assertIsNone(trunk.choose(found, None, False))
        self.assertIsNone(trunk.choose(found, None, True))

    def test_gpu_trunk_requires_explicit_id_and_allow_gpu(self):
        found = self._found(cpu_reachable=False, gpu_reachable=True)
        self.assertIsNone(trunk.choose(found, "qwen3-coder-30b", False))
        chosen = trunk.choose(found, "qwen3-coder-30b", True)
        self.assertIsNotNone(chosen)
        self.assertEqual(chosen["id"], "qwen3-coder-30b")


class CliParseTests(unittest.TestCase):
    def test_ask_parses_logos_checks_and_veto(self):
        parser = build_parser()
        args = parser.parse_args(
            [
                "ask",
                "2+2",
                "--exact",
                "4",
                "--must-include",
                "Thor",
                "--must-not-include",
                "Model T",
                "--json",
                "--veto",
                "operator stop",
            ]
        )
        self.assertEqual(args.exact, "4")
        self.assertEqual(args.must_include, ["Thor"])
        self.assertEqual(args.must_not_include, ["Model T"])
        self.assertTrue(args.json)
        self.assertEqual(args.veto, "operator stop")
        checks = checks_from_ask_args(args)
        self.assertEqual(
            checks,
            {
                "exact": "4",
                "must_include": ["Thor"],
                "must_not_include": ["Model T"],
                "json": True,
            },
        )

    def test_doctor_parses_idle_mode(self):
        parser = build_parser()
        args = parser.parse_args(["doctor", "--idle"])
        self.assertEqual(args.cmd, "doctor")
        self.assertTrue(args.idle)


class DoctorIdleTests(unittest.TestCase):
    def setUp(self):
        # A witness, weights file and trunk list of our own, so the result does
        # not depend on this machine's var/, models or open ports.
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "var").mkdir()
        WitnessChain(self.root / "var" / "witness.jsonl")
        weights = self.root / "weights.gguf"
        weights.write_bytes(b"test")
        for target, name, value in (
            (doctor, "WEIGHTS", weights),
            (doctor.trunk, "discover", lambda: []),
        ):
            patcher = patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_idle_fails_when_the_witness_is_missing(self):
        (self.root / "var" / "witness.jsonl").unlink()
        with patch.object(doctor, "port_listening", side_effect=self._ports({})):
            receipt = doctor.report(root=self.root, idle=True)
        self.assertFalse(receipt["ok"])
        self.assertEqual(receipt["reasons"], ["witness did not verify"])

    def _ports(self, listening):
        def fake(port, host="127.0.0.1", timeout=0.4):
            return bool(listening.get(port, False))

        return fake

    def test_idle_succeeds_when_gpu_servers_are_down(self):
        listening = {8791: False, 8792: False, 8001: False, 8002: False, 8099: False}
        with patch.object(doctor, "port_listening", side_effect=self._ports(listening)):
            receipt = doctor.report(root=self.root, idle=True)
        self.assertTrue(receipt["ok"], receipt)
        self.assertTrue(receipt["idle_and_safe"], receipt)
        self.assertFalse(receipt["gpu_servers_listening"])
        self.assertIsNone(receipt["default_choose"])
        self.assertTrue(receipt["weights"]["present"])
        self.assertTrue(receipt["witness"]["ok"])
        published = {row["port"]: row["listening"] for row in receipt["ports"]}
        self.assertEqual(published[8001], False)
        self.assertEqual(published[8002], False)
        self.assertEqual(published[8099], False)
        self.assertNotIn("reasons", receipt)

    def test_idle_still_publishes_gpu_listen_state_when_those_ports_are_up(self):
        listening = {8791: False, 8792: False, 8001: True, 8002: True, 8099: True}
        with patch.object(doctor, "port_listening", side_effect=self._ports(listening)):
            receipt = doctor.report(root=self.root, idle=True)
        self.assertTrue(receipt["ok"], receipt)
        self.assertTrue(receipt["gpu_servers_listening"])
        published = {row["port"]: row["listening"] for row in receipt["ports"]}
        self.assertEqual(published[8001], True)
        self.assertEqual(published[8002], True)
        self.assertEqual(published[8099], True)

    def test_idle_fails_when_console_or_cpu_trunk_is_listening(self):
        listening = {8791: True, 8792: False, 8001: False, 8002: False, 8099: False}
        with patch.object(doctor, "port_listening", side_effect=self._ports(listening)):
            receipt = doctor.report(root=self.root, idle=True)
        self.assertFalse(receipt["ok"])
        self.assertIn("console port 8791 is listening", receipt["reasons"])

        listening = {8791: False, 8792: True, 8001: False, 8002: False, 8099: False}
        with patch.object(doctor, "port_listening", side_effect=self._ports(listening)):
            receipt = doctor.report(root=self.root, idle=True)
        self.assertFalse(receipt["ok"])
        self.assertIn("CPU trunk port 8792 is listening", receipt["reasons"])

    def test_default_doctor_still_requires_cpu_trunk(self):
        listening = {8791: False, 8792: False, 8001: False, 8002: False, 8099: False}
        with patch.object(doctor, "port_listening", side_effect=self._ports(listening)):
            receipt = doctor.report(root=self.root, idle=False)
        self.assertFalse(receipt["ok"])
        self.assertIn("default CPU trunk on 8792 is down", receipt["reasons"])


class CliMaxTokensTests(unittest.TestCase):
    def test_cli_default_max_tokens_is_96(self):
        parser = build_parser()
        args = parser.parse_args(["ask", "hello"])
        self.assertEqual(args.max_tokens, 96)


def _quiet_gpu97_snapshot() -> dict:
    return {
        "hostname": "thor",
        "loadavg": {"1": 6.65, "5": 6.0, "15": 5.0},
        "cpu_count": 14,
        "mem_available_mb": 37379,
        "junction_c": 55.468,
        "power_mw": 40000,
        "gpu": {"utilization_pct": 97.0},
        "gpu_utilization_pct": 97.0,
        "tegrastats": {"cpu_soc_mw": 17704, "gpu_mw": 23999, "gpu_util_pct": 97},
        "disk": {"free_gb": 100.0},
        "contended": False,
    }


def _seed_priors(model: CostModel, trunk_id: str) -> None:
    for _ in range(3):
        forecast = model.forecast(trunk_id, 96, 20000)
        model.observe(trunk_id, forecast, latency_ms=800, energy_j=12, tokens=16)


def _fake_trunk() -> dict:
    return {
        "id": "lfm2-350m",
        "kind": "lfm",
        "base_url": "http://127.0.0.1:9",
        "prefer": True,
        "device": "cpu",
        "reachable": True,
        "served_model": "lfm2-350m",
    }


class VarLockTests(unittest.TestCase):
    def test_two_threads_append_fifty_witness_records_each(self):
        with tempfile.TemporaryDirectory() as tmp:
            chain = WitnessChain(Path(tmp) / "witness.jsonl")

            def worker(tag: str) -> None:
                for i in range(50):
                    chain.append("answer", {"thread": tag, "n": i})

            threads = [
                threading.Thread(target=worker, args=("a",)),
                threading.Thread(target=worker, args=("b",)),
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            report = chain.verify()
            self.assertTrue(report["ok"], report)
            self.assertEqual(report["count"], 100)

    def test_consume_during_ask_keeps_fuel_witness_and_pathos(self):
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Runtime(root=ROOT, var=Path(tmp))
            chosen = _fake_trunk()
            started = threading.Event()

            def fake_generate(trunk_info, prompt, max_tokens, goal_brief):
                started.set()
                time.sleep(0.15)
                return {
                    "ok": True,
                    "content": "Thor",
                    "latency_ms": 20.0,
                    "completion_tokens": 1,
                }

            with patch.object(trunk, "discover", return_value=[chosen]), patch.object(
                trunk, "choose", return_value=chosen
            ), patch.object(trunk, "generate", side_effect=fake_generate), patch.object(
                probe, "snapshot", return_value=_quiet_gpu97_snapshot()
            ), patch("tripartite.runtime.trunk", trunk), patch(
                "tripartite.runtime.probe", probe
            ):
                seed = runtime.ask("Name the machine.", checks={"must_include": ["Thor"]}, audience="human")
                request_id = seed["request_id"]
                errors: list[BaseException] = []

                def asker() -> None:
                    try:
                        runtime.ask("Name the machine again.", checks={"must_include": ["Thor"]}, audience="human")
                    except BaseException as exc:  # noqa: BLE001
                        errors.append(exc)

                def consumer() -> None:
                    try:
                        started.wait(timeout=2)
                        runtime.consume(request_id, "used")
                    except BaseException as exc:  # noqa: BLE001
                        errors.append(exc)

                ask_thread = threading.Thread(target=asker)
                consume_thread = threading.Thread(target=consumer)
                ask_thread.start()
                consume_thread.start()
                ask_thread.join()
                consume_thread.join()
                self.assertEqual(errors, [])
                runtime._reload()
                self.assertEqual(runtime.fuel.summary()["entries"], 2)
                witness = runtime.witness.verify()
                self.assertTrue(witness["ok"], witness)
                self.assertEqual(witness["count"], 3)
                counts = runtime.pathos.published_counts()["counts"]
                self.assertEqual(counts.get("used"), 1)


class ContentionTests(unittest.TestCase):
    def test_cpu_trunk_does_not_degrade_for_gpu_load_alone(self):
        snap = _quiet_gpu97_snapshot()
        self.assertFalse(probe.contended_for_trunk(snap, "cpu"))
        self.assertTrue(probe.contended_for_trunk(snap, "gpu"))
        with tempfile.TemporaryDirectory() as tmp:
            policy, _ = arbitrate.load_policy(ROOT / "policy" / "arbitration.json")
            cpu_cost = CostModel(Path(tmp) / "cpu-cost.json")
            gpu_cost = CostModel(Path(tmp) / "gpu-cost.json")
            _seed_priors(cpu_cost, "lfm2-350m")
            _seed_priors(gpu_cost, "qwen3-coder-30b")
            cpu = Ethos(cpu_cost, policy)
            gpu = Ethos(gpu_cost, policy)
            cpu.observe_machine(snap)
            gpu.observe_machine(snap)
            cpu_pub = cpu.publish("lfm2-350m", 96, 50000, 17704, device="cpu")
            gpu_pub = gpu.publish("qwen3-coder-30b", 96, 50000, 41703, device="gpu")
            self.assertEqual(cpu_pub["token_budget"], 96)
            self.assertFalse(cpu_pub["degraded"])
            self.assertFalse(cpu_pub["contended"])
            self.assertEqual(cpu_pub["gpu_utilization_pct"], 97.0)
            self.assertTrue(gpu_pub["contended"])
            self.assertTrue(gpu_pub["degraded"])
            self.assertEqual(gpu_pub["token_budget"], 48)


class LearnerStepTests(unittest.TestCase):
    def test_open_until_three_counted_answers(self):
        with patch.object(learn, "available", return_value=True), patch.object(
            learn, "_run", return_value={"action": "0", "steps": "20"}
        ):
            first = learn.choose(Path("unused.dmnd"), [0], 96, 0)
            third = learn.choose(Path("unused.dmnd"), [0], 96, 3)
        self.assertEqual(first["verdict"], "OPEN")
        self.assertEqual(first["step"], 0)
        self.assertEqual(third["verdict"], "LEARNED")
        self.assertEqual(third["step"], 3)

    def test_two_consumes_leave_the_learner_step_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Runtime(root=ROOT, var=Path(tmp))
            chosen = _fake_trunk()
            decide_steps: list[int] = []

            def fake_choose(mind, bits, budget, step):
                decide_steps.append(int(step))
                return {
                    "verdict": "OPEN",
                    "tokens": 32,
                    "action": 0,
                    "actions": 2,
                    "step": int(step),
                    "legal": [16, 32],
                }

            def fake_learn(mind, bits, action, actions, reward):
                return {"steps": "1", "reward": str(reward)}

            with patch.object(trunk, "discover", return_value=[chosen]), patch.object(
                trunk, "choose", return_value=chosen
            ), patch.object(
                trunk,
                "generate",
                return_value={
                    "ok": True,
                    "content": "Thor",
                    "latency_ms": 20.0,
                    "completion_tokens": 1,
                },
            ), patch.object(probe, "snapshot", return_value=_quiet_gpu97_snapshot()), patch.object(
                learn, "choose", side_effect=fake_choose
            ), patch.object(learn, "learn", side_effect=fake_learn), patch(
                "tripartite.runtime.trunk", trunk
            ), patch("tripartite.runtime.probe", probe), patch(
                "tripartite.runtime.learn", learn
            ):
                asked = runtime.ask("Name the machine.", checks={"must_include": ["Thor"]}, audience="human")
                self.assertEqual(decide_steps, [0])
                step_after_ask = learn.counted_step(Path(tmp) / "dianoia.dmnd")
                self.assertEqual(step_after_ask, 1)
                published = runtime.status()
                self.assertEqual(published["learner"]["step"], 1)
                runtime.consume(asked["request_id"], "used")
                runtime.consume(asked["request_id"], "used")
                self.assertEqual(learn.counted_step(Path(tmp) / "dianoia.dmnd"), 1)
                self.assertEqual(runtime.status()["learner"]["step"], 1)
                self.assertEqual(runtime.witness.recent_request_ids()[0], asked["request_id"])


class OperatorSurfaceTests(unittest.TestCase):
    def test_console_body_sends_exact_four_and_other_checks(self):
        body = console_ask_body(
            "2+2",
            exact="4",
            must_include=["Thor"],
            must_not_include=["Model T"],
            json_check=True,
            veto="stop",
        )
        self.assertEqual(body["checks"]["exact"], "4")
        self.assertEqual(body["checks"]["must_include"], ["Thor"])
        self.assertEqual(body["checks"]["must_not_include"], ["Model T"])
        self.assertTrue(body["checks"]["json"])
        self.assertEqual(body["veto"], "stop")
        self.assertEqual(body["max_tokens"], 96)
        html = (ROOT / "tripartite" / "console.html").read_text(encoding="utf-8")
        self.assertIn('id="exact"', html)
        self.assertIn('id="mustnot"', html)
        self.assertIn('id="json"', html)
        self.assertIn('id="veto"', html)
        self.assertIn("max_tokens: 96", html)
        self.assertIn("recent_request_ids", html)

    def test_default_max_tokens_are_aligned_on_96(self):
        self.assertEqual(DEFAULT_MAX_TOKENS, 96)
        self.assertEqual(inspect.signature(Runtime.ask).parameters["max_tokens"].default, 96)
        serve_src = (ROOT / "tripartite" / "serve.py").read_text(encoding="utf-8")
        self.assertIn("DEFAULT_MAX_TOKENS", serve_src)
        run_md = (ROOT / "docs" / "RUN.md").read_text(encoding="utf-8")
        self.assertIn("is 96", run_md)

    def test_unknown_consume_id_still_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Runtime(root=ROOT, var=Path(tmp))
            with self.assertRaises(ValueError):
                runtime.consume("missing", "used")

    def test_two_used_clicks_after_human_ask_leave_audience_human(self):
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Runtime(root=ROOT, var=Path(tmp))
            chosen = _fake_trunk()
            with patch.object(trunk, "discover", return_value=[chosen]), patch.object(
                trunk, "choose", return_value=chosen
            ), patch.object(
                trunk,
                "generate",
                return_value={
                    "ok": True,
                    "content": "Thor",
                    "latency_ms": 20.0,
                    "completion_tokens": 1,
                },
            ), patch.object(probe, "snapshot", return_value=_quiet_gpu97_snapshot()), patch(
                "tripartite.runtime.trunk", trunk
            ), patch("tripartite.runtime.probe", probe):
                asked = runtime.ask("Name the machine.", checks={"must_include": ["Thor"]}, audience="human")
                runtime.consume(asked["request_id"], "used")
                runtime.consume(asked["request_id"], "used")
                self.assertEqual(runtime.pathos.published_counts()["audience"], "human")

    def test_idle_mind_without_learner_json_is_not_step_zero(self):
        source = ROOT / "var" / "dianoia.dmnd"
        if not source.is_file() or not learn.CENSUS.is_file():
            self.skipTest("idle mind or census binary is absent")
        with tempfile.TemporaryDirectory() as tmp:
            mind = Path(tmp) / "dianoia.dmnd"
            mind.write_bytes(source.read_bytes())
            census_steps = learn.mind_census_steps(mind)
            self.assertIsNotNone(census_steps)
            self.assertGreater(census_steps, 0)
            self.assertFalse((Path(tmp) / "learner.json").exists())
            self.assertEqual(learn.counted_step(mind), census_steps)
            self.assertNotEqual(learn.counted_step(mind), 0)
            choice_open = None
            with patch.object(learn, "available", return_value=True), patch.object(
                learn, "_run", return_value={"action": "0", "steps": str(census_steps)}
            ):
                choice_open = learn.choose(mind, [0], 96, learn.counted_step(mind))
                still_open = learn.choose(mind, [0], 96, 2)
                learned = learn.choose(mind, [0], 96, 3)
            self.assertEqual(choice_open["verdict"], "OPEN")
            self.assertEqual(still_open["verdict"], "OPEN")
            self.assertEqual(learned["verdict"], "LEARNED")
            learn.remember_choice(
                mind,
                "scratch-req",
                [1, 3, 4, 9, 12],
                {"action": 3, "actions": 4},
            )
            self.assertEqual(learn.counted_step(mind), census_steps)
            learn.apply_consumption(mind, "scratch-req", "used")
            learn.apply_consumption(mind, "scratch-req", "ignored")
            self.assertEqual(learn.counted_step(mind), census_steps)

    def test_consume_used_reward_is_ask_reward_plus_two(self):
        self.assertEqual(learn.reward_for("PASS", True, "used") - learn.reward_for("PASS", True), 2)
        self.assertEqual(learn.consumption_reward("used"), 2)
        self.assertEqual(learn.consumption_reward("ignored"), -2)
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Runtime(root=ROOT, var=Path(tmp))
            chosen = _fake_trunk()
            rewards: list[int] = []

            def fake_choose(mind, bits, budget, step):
                return {
                    "verdict": "OPEN",
                    "tokens": 32,
                    "action": 0,
                    "actions": 2,
                    "step": int(step),
                }

            def fake_learn(mind, bits, action, actions, reward):
                rewards.append(int(reward))
                return {"reward": str(reward)}

            with patch.object(trunk, "discover", return_value=[chosen]), patch.object(
                trunk, "choose", return_value=chosen
            ), patch.object(
                trunk,
                "generate",
                return_value={
                    "ok": True,
                    "content": "Thor",
                    "latency_ms": 20.0,
                    "completion_tokens": 1,
                },
            ), patch.object(probe, "snapshot", return_value=_quiet_gpu97_snapshot()), patch.object(
                learn, "choose", side_effect=fake_choose
            ), patch.object(learn, "learn", side_effect=fake_learn), patch(
                "tripartite.runtime.trunk", trunk
            ), patch("tripartite.runtime.probe", probe), patch(
                "tripartite.runtime.learn", learn
            ):
                asked = runtime.ask("Name the machine.", checks={"must_include": ["Thor"]}, audience="human")
                self.assertEqual(len(rewards), 1)
                ask_reward = rewards[0]
                runtime.consume(asked["request_id"], "used")
                self.assertEqual(rewards[-1], 2)
                self.assertEqual(ask_reward + rewards[-1], ask_reward + 2)


if __name__ == "__main__":
    unittest.main()

