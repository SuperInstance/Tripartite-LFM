"""One request through the reference harness."""

from __future__ import annotations

import threading
import time
import uuid
from pathlib import Path

from tripartite import arbitrate, learn, probe, trunk
from tripartite.cost import CostModel
from tripartite.fuel import FuelLedger
from tripartite.lock import var_lock
from tripartite.minds import Ethos, Logos, Pathos
from tripartite.witness import WitnessChain


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MAX_TOKENS = 96


class Runtime:
    def __init__(self, root: Path | None = None, var: Path | None = None):
        self.root = root or ROOT
        self.var = Path(var) if var is not None else self.root / "var"
        self.var.mkdir(parents=True, exist_ok=True)
        self.lock = var_lock(self.var)
        self.policy, self.policy_hash = arbitrate.load_policy(self.root / "policy" / "arbitration.json")
        self.cost = CostModel(self.var / "ethos-cost.json")
        self.fuel = FuelLedger(self.var / "fuel.json")
        self.witness = WitnessChain(self.var / "witness.jsonl")
        self.ethos = Ethos(self.cost, self.policy)
        self.logos = Logos(self.var / "logos.json")
        self.pathos = Pathos(self.var / "pathos.json")

    def _reload(self) -> None:
        """CLI and console share the files. Reload before reading or writing them."""
        self.cost = CostModel(self.var / "ethos-cost.json")
        self.fuel = FuelLedger(self.var / "fuel.json")
        self.logos = Logos(self.var / "logos.json")
        self.pathos = Pathos(self.var / "pathos.json")
        self.ethos = Ethos(self.cost, self.policy)

    def status(self) -> dict:
        with self.lock:
            self._reload()
            snap = probe.snapshot(probe_endpoints=True)
            found = trunk.discover()
            witness = self.witness.verify()
            return {
                "runtime": "tripartite-lfm-harness",
                "trained_triad": False,
                "ablation_run": False,
                "policy_version": self.policy["version"],
                "policy_hash": self.policy_hash,
                "machine": {
                    "hostname": snap["hostname"],
                    "mem_available_mb": snap["mem_available_mb"],
                    "junction_c": snap["junction_c"],
                    "power_mw": snap["power_mw"],
                    "contended": snap["contended"],
                    "gpu_utilization_pct": snap.get("gpu_utilization_pct"),
                    "disk_free_gb": snap["disk"]["free_gb"],
                    "gpu": snap["gpu"],
                },
                "trunks": found,
                "fuel": self.fuel.summary(),
                "scores": self.cost.score_summary(),
                "pathos": self.pathos.published_counts(),
                "witness": witness,
                "recent_request_ids": self.witness.recent_request_ids(),
                "learner": {
                    "step": learn.counted_step(self.var / "dianoia.dmnd"),
                    "open_until": learn.OPEN_UNTIL_ANSWERS,
                },
            }

    def witness_report(self) -> dict:
        with self.lock:
            report = self.witness.verify()
            report["recent_request_ids"] = self.witness.recent_request_ids()
            return report

    def ask(
        self,
        prompt: str,
        *,
        checks: dict | None = None,
        audience: str | None = None,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        trunk_id: str | None = None,
        allow_gpu: bool = False,
        veto: str | None = None,
    ) -> dict:
        with self.lock:
            return self._ask(
                prompt,
                checks=checks,
                audience=audience,
                max_tokens=max_tokens,
                trunk_id=trunk_id,
                allow_gpu=allow_gpu,
                veto=veto,
            )

    def _ask(
        self,
        prompt: str,
        *,
        checks: dict | None,
        audience: str | None,
        max_tokens: int,
        trunk_id: str | None,
        allow_gpu: bool,
        veto: str | None,
    ) -> dict:
        self._reload()
        request_id = uuid.uuid4().hex[:12]
        before = probe.snapshot(probe_endpoints=False)
        self.ethos.observe_machine(before)
        self.pathos.observe_request(audience)
        self.logos.set_goal(prompt, checks)
        self.pathos.remember_request(request_id, audience)

        if not prompt or not prompt.strip():
            veto = veto or "empty prompt"

        found = trunk.discover()
        chosen = trunk.choose(found, trunk_id, allow_gpu)
        if chosen is None and not veto:
            ethos_pub = {
                "verdict": "REFUSE",
                "reasons": ["no reachable trunk fits the admission policy"],
                "token_budget": 0,
                "forecast": None,
                "contended": probe.contended_for_trunk(before, "cpu"),
                "degraded": False,
                "gpu_utilization_pct": probe.gpu_utilization_pct(before),
            }
        else:
            tid = chosen["id"] if chosen else "none"
            device = chosen["device"] if chosen else "cpu"
            before = dict(before)
            before["contended"] = probe.contended_for_trunk(before, device)
            self.ethos.observe_machine(before)
            ethos_pub = self.ethos.publish(
                tid,
                max_tokens,
                self.fuel.remaining_j,
                _rail_mw(before, device),
                device=device,
            )
            if ethos_pub["verdict"] != "REFUSE":
                bits = learn.observation_bits(before, prompt, checks, audience)
                mind = self.var / "dianoia.dmnd"
                step = learn.counted_step(mind)
                choice = learn.choose(
                    mind,
                    bits,
                    int(ethos_pub["token_budget"]),
                    step,
                )
                ethos_pub["learner"] = choice
                learn.remember_choice(mind, request_id, bits, choice)
                if choice.get("tokens"):
                    ethos_pub["token_budget"] = int(choice["tokens"])
                    ethos_pub["forecast"] = self.cost.forecast(
                        tid,
                        ethos_pub["token_budget"],
                        _rail_mw(before, device),
                    )

        early = arbitrate.decide(self.policy, veto, ethos_pub, None, None)
        if early["verdict"] == "REFUSE":
            record = self.witness.append(
                "refuse",
                {
                    "request_id": request_id,
                    "policy_hash": self.policy_hash,
                    "decision": early,
                    "ethos": _public_ethos(ethos_pub),
                    "trunk": chosen["id"] if chosen else None,
                },
            )
            return {
                "request_id": request_id,
                "verdict": "REFUSE",
                "decision": early,
                "content": "",
                "presentation": None,
                "ethos": _public_ethos(ethos_pub),
                "witness": record["hash"],
                "trunk": chosen["id"] if chosen else None,
            }

        assert chosen is not None
        rail_samples, generated = _generate_with_rail_samples(
            chosen, prompt, ethos_pub["token_budget"], self.logos.publish_brief()
        )
        after = probe.snapshot(probe_endpoints=False)
        latency_ms = float(generated["latency_ms"])
        energy_j, energy_measured, sample_count = _rail_energy(rail_samples, latency_ms, chosen["device"])
        system_j = _system_energy(before, after, latency_ms)
        self.fuel.debit(energy_j, request_id, energy_measured, sample_count=sample_count)

        if not generated["ok"]:
            logos_pub = {"verdict": "FAIL", "reasons": [generated.get("error") or "trunk error"], "content": ""}
            content = ""
        else:
            content = generated["content"]
            logos_pub = self.logos.judge(content)

        pathos_pub = self.pathos.present(logos_pub.get("content") or content, logos_pub["verdict"])
        arbitrate.assert_content_unchanged(logos_pub.get("content") or content, pathos_pub)
        decision = arbitrate.decide(self.policy, None, ethos_pub, logos_pub, pathos_pub)

        score = None
        if generated["ok"] and ethos_pub.get("forecast"):
            score = self.cost.observe(
                chosen["id"],
                ethos_pub["forecast"],
                latency_ms,
                energy_j,
                int(ethos_pub["token_budget"]),
            )
        learner = ethos_pub.get("learner") or {}
        learned = None
        mind = self.var / "dianoia.dmnd"
        if learner.get("action") is not None:
            on_time = None if score is None else bool(score.get("on_time"))
            learned = learn.learn(
                mind,
                learn.observation_bits(before, prompt, checks, audience),
                int(learner["action"]),
                int(learner.get("actions") or 1),
                learn.reward_for(decision["verdict"], on_time),
            )
            if learned is not None:
                learn.record_answer(mind)

        record = self.witness.append(
            "answer",
            {
                "request_id": request_id,
                "policy_hash": self.policy_hash,
                "trunk": chosen["id"],
                "device": chosen["device"],
                "decision": decision,
                "ethos": _public_ethos(ethos_pub),
                "logos": {"verdict": logos_pub["verdict"], "reasons": logos_pub["reasons"]},
                "pathos": {"audience": pathos_pub["audience"], "form": pathos_pub["form"]},
                "latency_ms": latency_ms,
                "energy_j": round(energy_j, 4),
                "energy_rail": "cpu_soc" if chosen["device"] == "cpu" else "gpu_plus_cpu_soc",
                "system_window_j": system_j,
                "energy_measured": energy_measured,
                "energy_sample_count": sample_count,
                "completion_tokens": generated.get("completion_tokens"),
                "content_sha256": _sha(content),
                "score": score,
                "learner": {"choice": learner, "after": learned, "step": learn.counted_step(mind)},
            },
        )
        return {
            "request_id": request_id,
            "verdict": decision["verdict"],
            "decision": decision,
            "content": content if decision["content_allowed"] else "",
            "presentation": pathos_pub,
            "ethos": _public_ethos(ethos_pub),
            "logos": {"verdict": logos_pub["verdict"], "reasons": logos_pub["reasons"]},
            "trunk": chosen["id"],
            "latency_ms": latency_ms,
            "energy_j": round(energy_j, 4),
            "energy_rail": "cpu_soc" if chosen["device"] == "cpu" else "gpu_plus_cpu_soc",
            "system_window_j": system_j,
            "energy_measured": energy_measured,
            "energy_sample_count": sample_count,
            "score": score,
            "learner": {"choice": learner, "after": learned, "step": learn.counted_step(mind)},
            "witness": record["hash"],
            "machine_before": {
                "mem_available_mb": before.get("mem_available_mb"),
                "junction_c": before.get("junction_c"),
                "power_mw": before.get("power_mw"),
                "contended": before.get("contended"),
                "gpu_utilization_pct": probe.gpu_utilization_pct(before),
            },
        }

    def consume(self, request_id: str, behaviour: str) -> dict:
        with self.lock:
            self._reload()
            if not request_id or not (
                self.pathos.knows_request(request_id) or self.witness.has_request(request_id)
            ):
                raise ValueError("unknown request id")
            if not self.pathos.knows_request(request_id):
                self.pathos.remember_request(request_id)
            result = self.pathos.consume(request_id, behaviour)
            learned = learn.apply_consumption(self.var / "dianoia.dmnd", request_id, behaviour)
            record = self.witness.append(
                "consume",
                {
                    "request_id": request_id,
                    "behaviour": behaviour,
                    "audience": result["audience"],
                    "learner_reward": learn.consumption_reward(behaviour),
                    "learner_step": learn.counted_step(self.var / "dianoia.dmnd"),
                },
            )
            result["witness"] = record["hash"]
            result["learner"] = {
                "after": learned,
                "reward": learn.consumption_reward(behaviour),
                "step": learn.counted_step(self.var / "dianoia.dmnd"),
            }
            return result


def _public_ethos(ethos_pub: dict) -> dict:
    return {
        "verdict": ethos_pub.get("verdict"),
        "reasons": ethos_pub.get("reasons"),
        "token_budget": ethos_pub.get("token_budget"),
        "forecast": ethos_pub.get("forecast"),
        "contended": ethos_pub.get("contended"),
        "degraded": ethos_pub.get("degraded"),
        "gpu_utilization_pct": ethos_pub.get("gpu_utilization_pct"),
    }


def _rail_mw(snapshot: dict, device: str) -> float | None:
    tegra = snapshot.get("tegrastats") or {}
    if device == "cpu":
        value = tegra.get("cpu_soc_mw")
        return float(value) if isinstance(value, (int, float)) and value > 0 else None
    parts = [tegra.get("gpu_mw"), tegra.get("cpu_soc_mw")]
    nums = [float(v) for v in parts if isinstance(v, (int, float)) and v > 0]
    if nums:
        return sum(nums)
    value = snapshot.get("power_mw")
    return float(value) if isinstance(value, (int, float)) and value > 0 else None


def sample_chosen_rail(device: str, snapshot: dict | None = None) -> dict:
    """One rail reading. A caller can collect these inside a decode window."""
    if snapshot is None:
        rails = probe.rail_power_mw()
        snap = {
            "tegrastats": {
                "cpu_soc_mw": rails.get("cpu_soc_mw"),
                "gpu_mw": rails.get("gpu_mw"),
            },
            "power_mw": rails.get("vin_mw") or rails.get("vin_sys_mw"),
            "measured_at": rails.get("measured_at"),
            "rail_source": rails.get("source"),
        }
    else:
        snap = snapshot
    tegra = snap.get("tegrastats") or {}
    return {
        "rail_mw": _rail_mw(snap, device),
        "cpu_soc_mw": tegra.get("cpu_soc_mw"),
        "gpu_mw": tegra.get("gpu_mw"),
        "system_mw": snap.get("power_mw"),
        "measured_at": snap.get("measured_at"),
        "rail_source": snap.get("rail_source"),
    }


def collect_in_window_rail_samples(
    device: str,
    *,
    duration_s: float | None = None,
    stop_event: threading.Event | None = None,
    snapshot_fn=None,
) -> list[dict]:
    """Collect chosen-rail samples for a window. Needs no model.

    Stops when duration_s elapses, when stop_event is set, or after one sample
    if neither bound is given.
    """
    # Full snapshots cost about 1.22 s on this Thor. In-window samples read the
    # chosen rail directly so a quiet CPU window can collect two readings.
    take = snapshot_fn
    samples: list[dict] = []
    started = time.monotonic()
    while True:
        if stop_event is not None and stop_event.is_set():
            break
        samples.append(sample_chosen_rail(device, None if take is None else take()))
        if stop_event is not None and stop_event.is_set():
            break
        if duration_s is not None and (time.monotonic() - started) >= float(duration_s):
            break
        if stop_event is None and duration_s is None:
            break
        if stop_event is not None:
            if stop_event.wait(0.05):
                break
        else:
            time.sleep(0.05)
    return samples


def _generate_with_rail_samples(chosen: dict, prompt: str, max_tokens: int, brief: str) -> tuple[list[dict], dict]:
    """Sample the chosen rail while generate is running."""
    stop = threading.Event()
    samples: list[dict] = []

    def worker() -> None:
        samples.extend(
            collect_in_window_rail_samples(
                chosen["device"],
                stop_event=stop,
            )
        )

    thread = threading.Thread(target=worker, name="tripartite-rail-sampler", daemon=True)
    thread.start()
    try:
        generated = trunk.generate(chosen, prompt, max_tokens, brief)
    finally:
        stop.set()
        thread.join(timeout=5.0)
    return samples, generated


def _rail_energy(samples: list[dict], latency_ms: float, device: str) -> tuple[float, bool, int]:
    rail_mw = []
    for sample in samples:
        value = sample.get("rail_mw")
        if value is None:
            value = _rail_mw(sample, device)
        if isinstance(value, (int, float)) and value > 0:
            rail_mw.append(float(value))
    count = len(rail_mw)
    measured = count >= 2
    if not rail_mw:
        return 0.0, False, 0
    watts = (sum(rail_mw) / count) / 1000.0
    return watts * (latency_ms / 1000.0), measured, count


def _system_energy(before: dict, after: dict, latency_ms: float) -> float | None:
    samples = [p for p in (before.get("power_mw"), after.get("power_mw")) if isinstance(p, (int, float)) and p > 0]
    if not samples:
        return None
    watts = (sum(samples) / len(samples)) / 1000.0
    return round(watts * (latency_ms / 1000.0), 4)


def _sha(text: str) -> str:
    import hashlib

    return hashlib.sha256(text.encode()).hexdigest()
