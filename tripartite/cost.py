"""Ethos cost model. Forecasts are scored; they are not trusted because they were emitted."""

from __future__ import annotations

import json
import math
from pathlib import Path

from tripartite.lock import var_lock


def gaussian_nll(observed: float, mean: float, sigma: float) -> float:
    sigma = max(sigma, 1e-3)
    z = (observed - mean) / sigma
    return 0.5 * math.log(2 * math.pi * sigma * sigma) + 0.5 * z * z


def brier(probability: float, outcome: bool) -> float:
    p = min(1.0, max(0.0, probability))
    y = 1.0 if outcome else 0.0
    return (p - y) ** 2


# Same-budget median needs three samples. Below that, the named fallback is
# the median of recent latencies, which does not look at token count.
MIN_SAME_BUDGET = 3
MIN_MEDIAN_FALLBACK = 3
RECENT_WINDOW = 12
# A sample is slow when it sits above this multiple of the quiet-half median.
SLOW_FENCE_RATIO = 3.0


def token_scale(forecast: dict | None, tokens: int | None = None) -> int:
    """One token count for observe and forecast: the Ethos budget."""
    if forecast and forecast.get("max_tokens") is not None:
        return max(1, int(forecast["max_tokens"]))
    if tokens is None:
        return 1
    return max(1, int(tokens))


def align_recent_budget(trunk: dict) -> dict:
    """Keep recent_budget aligned with recent_latency_ms.

    A stored model can hold latencies and no budgets. Padding the missing
    prefix with None keeps later observes paired with the latencies written
    beside them. Unpaired older latencies are not same-budget evidence.
    """
    recent = list(trunk.get("recent_latency_ms") or [])
    budget = list(trunk.get("recent_budget") or [])
    if len(budget) < len(recent):
        trunk["recent_budget"] = [None] * (len(recent) - len(budget)) + budget
    elif len(budget) > len(recent):
        trunk["recent_budget"] = budget[-len(recent) :] if recent else []
    else:
        trunk["recent_budget"] = budget
    return trunk


def same_budget_latencies(recent: list, recent_budget: list, tokens: int) -> list[float]:
    """Latencies whose stored budget equals tokens. Unequal lists are not evidence."""
    if len(recent_budget) != len(recent):
        return []
    paired: list[float] = []
    for latency, budget in zip(recent, recent_budget):
        if budget is None:
            continue
        if int(budget) == int(tokens):
            paired.append(float(latency))
    return paired


def fenced_median(samples: list[float]) -> float:
    """Median after fencing slow samples against the quiet half.

    A single slow sample cannot move the median. Two slow samples also cannot
    lift the forecast into the tens of seconds while a quiet cluster remains.
    """
    if not samples:
        raise ValueError("fenced_median needs at least one sample")
    ordered = sorted(float(x) for x in samples)
    half = max(1, len(ordered) // 2)
    lower = ordered[:half]
    quiet_ref = lower[len(lower) // 2]
    cap = max(quiet_ref * SLOW_FENCE_RATIO, quiet_ref + 1.0)
    kept = [x for x in ordered if x <= cap]
    use = kept if kept else ordered
    return use[len(use) // 2]


def score_forecast_rows(rows: list[dict]) -> dict:
    if not rows:
        return {"n": 0}
    n = len(rows)
    return {
        "n": n,
        "mean_latency_nll": round(sum(r["latency_nll"] for r in rows) / n, 4),
        "mean_brier_on_time": round(sum(r["brier_on_time"] for r in rows) / n, 4),
        "on_time_rate": round(sum(1 for r in rows if r["on_time"]) / n, 4),
        "energy_mae_j": round(sum(abs(r["energy_j"] - r["forecast_energy_j"]) for r in rows) / n, 4),
    }


class CostModel:
    """Per-trunk online model with exponential forgetting.

    Private to Ethos. Other minds see only the published forecast.
    """

    def __init__(self, path: Path, forget: float = 0.2):
        self.path = path
        self.forget = forget
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            self.state = json.loads(self.path.read_text(encoding="utf-8"))
        else:
            self.state = {"trunks": {}, "scores": []}
            self._save()

    def _save(self) -> None:
        with var_lock(self.path.parent):
            self.path.write_text(json.dumps(self.state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def _trunk(self, trunk_id: str) -> dict:
        trunks = self.state["trunks"]
        if trunk_id not in trunks:
            trunks[trunk_id] = {
                "n": 0,
                "overhead_ms": 400.0,
                "ms_per_token": 40.0,
                "resid_ms": 200.0,
                "joules_per_s": 8.0,
                "resid_j": 5.0,
                "recent_latency_ms": [],
                "recent_tokens": [],
                "recent_budget": [],
            }
        trunk = trunks[trunk_id]
        trunk.setdefault("recent_latency_ms", [])
        trunk.setdefault("recent_tokens", [])
        trunk.setdefault("recent_budget", [])
        align_recent_budget(trunk)
        return trunk

    def observations(self, trunk_id: str) -> int:
        return int(self._trunk(trunk_id)["n"])

    def forecast(self, trunk_id: str, max_tokens: int, power_mw: float | None) -> dict:
        t = self._trunk(trunk_id)
        tokens = max(1, int(max_tokens))
        recent = list(t.get("recent_latency_ms") or [])
        recent_budget = list(t.get("recent_budget") or [])
        # Missing or short recent_budget is not same-budget evidence. zip would
        # otherwise pair new budgets with the oldest remaining latencies.
        same_budget = same_budget_latencies(recent, recent_budget, tokens)
        if len(same_budget) >= MIN_SAME_BUDGET:
            latency_ms = fenced_median(same_budget)
            energy_source_latency = "median_same_budget"
        elif len(recent) >= MIN_MEDIAN_FALLBACK:
            latency_ms = fenced_median(recent)
            energy_source_latency = "median_recent_latency"
        else:
            latency_ms = t["overhead_ms"] + tokens * t["ms_per_token"]
            energy_source_latency = "ewma"
        # A residual that collapses makes the log score explode on ordinary jitter.
        # Keep at least a fifth of the forecast as the predictive spread.
        sigma_ms = max(t["resid_ms"], 0.2 * latency_ms, 1.0)
        if int(t["n"]) >= 1:
            joules = t["joules_per_s"] * (latency_ms / 1000.0)
            energy_source = "learned_rail_joules_per_s"
        elif power_mw and power_mw > 0:
            joules = (power_mw / 1000.0) * (latency_ms / 1000.0)
            energy_source = "rail_power_x_forecast_latency"
        else:
            joules = t["joules_per_s"] * (latency_ms / 1000.0)
            energy_source = "prior_joules_per_s"
        # Probability the call finishes inside 1.5x the forecast, from the residual.
        p_on_time = 0.5 * (1.0 + math.erf((0.5 * latency_ms) / (sigma_ms * math.sqrt(2))))
        return {
            "trunk_id": trunk_id,
            "max_tokens": tokens,
            "latency_ms": round(latency_ms, 1),
            "latency_sigma_ms": round(sigma_ms, 1),
            "energy_j": round(joules, 4),
            "energy_source": energy_source,
            "latency_source": energy_source_latency,
            "p_within_1_5x": round(p_on_time, 4),
            "observations": int(t["n"]),
        }

    def observe(self, trunk_id: str, forecast: dict, latency_ms: float, energy_j: float, tokens: int) -> dict:
        t = self._trunk(trunk_id)
        # Train on the same budget the forecast multiplied. Completion tokens
        # sit on a different scale and are not the observe-time count.
        budget = token_scale(forecast, tokens)
        a = self.forget
        sample_overhead = max(1.0, latency_ms - budget * t["ms_per_token"])
        sample_rate = max(0.1, (latency_ms - min(t["overhead_ms"], latency_ms * 0.5)) / budget)
        t["overhead_ms"] = (1 - a) * t["overhead_ms"] + a * sample_overhead
        t["ms_per_token"] = (1 - a) * t["ms_per_token"] + a * sample_rate
        resid = abs(latency_ms - forecast["latency_ms"])
        t["resid_ms"] = (1 - a) * t["resid_ms"] + a * resid
        seconds = max(latency_ms / 1000.0, 1e-3)
        t["joules_per_s"] = (1 - a) * t["joules_per_s"] + a * (energy_j / seconds)
        t["resid_j"] = (1 - a) * t["resid_j"] + a * abs(energy_j - forecast["energy_j"])
        t["n"] = int(t["n"]) + 1
        align_recent_budget(t)
        recent = list(t.get("recent_latency_ms") or [])
        recent_tokens = list(t.get("recent_tokens") or [])
        recent_budget = list(t.get("recent_budget") or [])
        recent.append(latency_ms)
        recent_tokens.append(budget)
        recent_budget.append(budget)
        t["recent_latency_ms"] = recent[-RECENT_WINDOW:]
        t["recent_tokens"] = recent_tokens[-RECENT_WINDOW:]
        t["recent_budget"] = recent_budget[-RECENT_WINDOW:]
        nll = gaussian_nll(latency_ms, forecast["latency_ms"], forecast["latency_sigma_ms"])
        on_time = latency_ms <= 1.5 * forecast["latency_ms"]
        score = {
            "trunk_id": trunk_id,
            "latency_nll": round(nll, 4),
            "brier_on_time": round(brier(forecast["p_within_1_5x"], on_time), 4),
            "latency_ms": round(latency_ms, 1),
            "forecast_latency_ms": forecast["latency_ms"],
            "energy_j": round(energy_j, 4),
            "forecast_energy_j": forecast["energy_j"],
            "on_time": on_time,
        }
        self.state["scores"].append(score)
        self.state["scores"] = self.state["scores"][-500:]
        self._save()
        return score

    def score_summary(self) -> dict:
        scores = self.state["scores"]
        if not scores:
            return {"n": 0}
        n = len(scores)
        return {
            "n": n,
            "mean_latency_nll": round(sum(s["latency_nll"] for s in scores) / n, 4),
            "mean_brier_on_time": round(sum(s["brier_on_time"] for s in scores) / n, 4),
            "on_time_rate": round(sum(1 for s in scores if s["on_time"]) / n, 4),
            "energy_mae_j": round(
                sum(abs(s["energy_j"] - s["forecast_energy_j"]) for s in scores) / n, 4
            ),
        }


def replay_receipts(
    receipts: list[dict],
    path: Path,
    power_mw: float | None = None,
) -> dict:
    """Score the current forecast rule on stored receipts. Writes only to path."""
    model = CostModel(path)
    rows = []
    for receipt in receipts:
        trunk_id = receipt.get("trunk_id") or "lfm2-350m"
        budget = int(receipt["budget"])
        forecast = model.forecast(trunk_id, budget, power_mw)
        score = model.observe(
            trunk_id,
            forecast,
            float(receipt["latency_ms"]),
            float(receipt["energy_j"]),
            budget,
        )
        rows.append(score)
    summary = score_forecast_rows(rows)
    summary["forecasts"] = [
        {
            "latency_ms": row["forecast_latency_ms"],
            "energy_j": row["forecast_energy_j"],
            "on_time": row["on_time"],
        }
        for row in rows
    ]
    summary["rows"] = rows
    return summary
