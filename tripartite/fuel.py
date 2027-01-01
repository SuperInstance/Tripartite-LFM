"""Fuel ledger. Energy is debited from measurement, not from a guess after the fact."""

from __future__ import annotations

import json
import time
from pathlib import Path

from tripartite.lock import var_lock


class FuelLedger:
    def __init__(self, path: Path, budget_j: float = 50_000.0):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            self.state = json.loads(self.path.read_text(encoding="utf-8"))
        else:
            self.state = {
                "budget_j": budget_j,
                "spent_j": 0.0,
                "entries": [],
            }
            self._save()

    def _save(self) -> None:
        with var_lock(self.path.parent):
            self.path.write_text(json.dumps(self.state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    @property
    def remaining_j(self) -> float:
        return float(self.state["budget_j"]) - float(self.state["spent_j"])

    def can_afford(self, forecast_j: float) -> bool:
        return forecast_j <= self.remaining_j

    def debit(
        self,
        joules: float,
        request_id: str,
        measured: bool,
        sample_count: int | None = None,
    ) -> dict:
        with var_lock(self.path.parent):
            joules = max(0.0, float(joules))
            if sample_count is not None:
                sample_count = int(sample_count)
                measured = sample_count >= 2
            entry = {
                "request_id": request_id,
                "joules": round(joules, 4),
                "measured": measured,
                "at": time.time(),
            }
            if sample_count is not None:
                entry["sample_count"] = sample_count
            self.state["spent_j"] = float(self.state["spent_j"]) + joules
            self.state["entries"].append(entry)
            self._save()
            return entry

    def summary(self) -> dict:
        return {
            "budget_j": self.state["budget_j"],
            "spent_j": round(float(self.state["spent_j"]), 4),
            "remaining_j": round(self.remaining_j, 4),
            "entries": len(self.state["entries"]),
        }
