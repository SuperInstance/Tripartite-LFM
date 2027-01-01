"""Read-only preflight. Does not bind ports or generate."""

from __future__ import annotations

import json
import socket
from pathlib import Path

from tripartite import learn, trunk
from tripartite.witness import WitnessChain


ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = Path("/home/caseydigennaro/models/LFM2-350M/LFM2-350M-Q4_K_M.gguf")
PORTS = (
    {"port": 8791, "role": "console"},
    {"port": 8792, "role": "cpu-trunk"},
    {"port": 8001, "role": "gpu-qwen3-coder"},
    {"port": 8002, "role": "gpu-qwen3-vl"},
    {"port": 8099, "role": "gpu-dory2"},
)
GPU_PORTS = (8001, 8002, 8099)


def port_listening(port: int, host: str = "127.0.0.1", timeout: float = 0.4) -> bool:
    """TCP connect only. Does not bind, and does not send an HTTP body."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
        return True
    except OSError:
        return False
    finally:
        sock.close()


def _weights() -> dict:
    present = WEIGHTS.is_file()
    return {
        "path": str(WEIGHTS),
        "present": present,
        "bytes": WEIGHTS.stat().st_size if present else None,
    }


def _learner(root: Path) -> dict:
    mind = root / "var" / "dianoia.dmnd"
    return {
        "binary": str(learn.LIVE),
        "binary_present": learn.available(),
        "mind": str(mind),
        "mind_present": mind.is_file(),
        "mind_bytes": mind.stat().st_size if mind.is_file() else None,
    }


def _witness(root: Path) -> dict:
    path = root / "var" / "witness.jsonl"
    if not path.is_file():
        return {"ok": False, "count": 0, "error": "witness file is missing", "path": str(path)}
    # WitnessChain touches a missing file. The path exists, so this is a read.
    report = WitnessChain(path).verify()
    report["path"] = str(path)
    return report


def _ports() -> list[dict]:
    rows = []
    for item in PORTS:
        rows.append(
            {
                "port": item["port"],
                "role": item["role"],
                "listening": port_listening(item["port"]),
            }
        )
    return rows


def _listening(ports: list[dict], port: int) -> bool:
    for row in ports:
        if row["port"] == port:
            return bool(row["listening"])
    return False


def report(root: Path | None = None, idle: bool = False) -> dict:
    root = root or ROOT
    weights = _weights()
    learner = _learner(root)
    witness = _witness(root)
    ports = _ports()
    found = trunk.discover()
    default_choice = trunk.choose(found, None, False)
    gpu_choice = trunk.choose(found, None, True)
    cpu_up = _listening(ports, 8792)
    console_up = _listening(ports, 8791)
    gpu_up = all(_listening(ports, port) for port in GPU_PORTS)
    # Idle success is the between-tasks state of this Thor: console and CPU
    # trunk down, weights present, witness verifies, and a default ask would
    # select no trunk. GPU listen state stays a published fact and is not an
    # idle-success requirement, because those servers are often already down.
    idle_and_safe = (
        not console_up
        and not cpu_up
        and bool(weights["present"])
        and bool(witness.get("ok"))
        and default_choice is None
    )
    receipt = {
        "mode": "idle-and-safe" if idle else "default-cpu-trunk",
        "weights": weights,
        "learner": learner,
        "witness": witness,
        "ports": ports,
        "trunks": [
            {
                "id": item["id"],
                "device": item["device"],
                "reachable": item["reachable"],
                "served_model": item.get("served_model"),
            }
            for item in found
        ],
        "default_choose": None if default_choice is None else default_choice["id"],
        "allow_gpu_without_trunk_id": None if gpu_choice is None else gpu_choice["id"],
        "idle_and_safe": idle_and_safe,
        "gpu_servers_listening": gpu_up,
        "cpu_trunk_required": not idle,
        "cpu_trunk_reachable": cpu_up,
    }
    if idle:
        receipt["ok"] = idle_and_safe
        if not idle_and_safe:
            reasons = []
            if console_up:
                reasons.append("console port 8791 is listening")
            if cpu_up:
                reasons.append("CPU trunk port 8792 is listening")
            if not weights["present"]:
                reasons.append("LFM2-350M weights are missing")
            if not witness.get("ok"):
                reasons.append("witness did not verify")
            if default_choice is not None:
                reasons.append("a default ask would select a trunk")
            receipt["reasons"] = reasons
    else:
        reasons = []
        if not cpu_up:
            reasons.append("default CPU trunk on 8792 is down")
        if not weights["present"]:
            reasons.append("LFM2-350M weights are missing")
        if not witness.get("ok"):
            reasons.append("witness did not verify")
        if default_choice is not None and default_choice.get("device") == "gpu":
            reasons.append("a default ask would select a GPU trunk")
        receipt["ok"] = not reasons
        if reasons:
            receipt["reasons"] = reasons
    return receipt


def run(idle: bool = False, root: Path | None = None) -> int:
    receipt = report(root=root, idle=idle)
    print(json.dumps(receipt, indent=2))
    return 0 if receipt["ok"] else 1
