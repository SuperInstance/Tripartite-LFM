"""Ablation-runner refusal. These tests do not call a model and are not the harness control."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tripartite import ablation
from tripartite.__main__ import main


ROOT = Path(__file__).resolve().parents[1]


class AblationRunnerTests(unittest.TestCase):
    def test_current_status_exits_and_reports_ablation_was_not_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "skeleton.json"
            code = ablation.run(root=ROOT, out=out)
            self.assertEqual(code, 2)
            skeleton = json.loads(out.read_text(encoding="utf-8"))
            self.assertFalse(skeleton["ablation_run"])
            self.assertEqual(skeleton["reason"], "ablation was not run")
            self.assertEqual(skeleton["prereg_status"], "sealed, not run")
            self.assertIsNone(skeleton["verdict"])
            prereg = (ROOT / "prereg" / "private-state-ablation.md").read_text(encoding="utf-8")
            self.assertIn("sealed, not run", prereg)

    def test_cli_reports_that_the_ablation_was_not_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "skeleton.json"
            code = main(["ablate", "--out", str(out)])
            self.assertEqual(code, 2)
            self.assertTrue(out.is_file())
            skeleton = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(skeleton["reason"], "ablation was not run")

    def test_play_test_receipt_cannot_be_loaded_as_an_ablation_arm(self):
        with tempfile.TemporaryDirectory() as tmp:
            receipt = Path(tmp) / "play-test.json"
            receipt.write_text(
                json.dumps(
                    {
                        "kind": "harness_play_test",
                        "label": "harness play-test",
                        "scores": {"PASS": 1},
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(ablation.AblationError) as raised:
                ablation.load_arm_receipt(receipt)
            self.assertIn("play-test", str(raised.exception))
            out = Path(tmp) / "skeleton.json"
            code = main(["ablate", "--out", str(out), "--arm-receipt", str(receipt)])
            self.assertEqual(code, 2)
            self.assertFalse(out.exists())

    def test_runner_stays_out_of_the_harness_control(self):
        harness = (ROOT / "tests" / "test_harness.py").read_text(encoding="utf-8")
        self.assertNotIn("ablation", harness)
        self.assertNotIn("ablate", harness)


if __name__ == "__main__":
    unittest.main()
