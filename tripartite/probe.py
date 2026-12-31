"""Read the machine this process is actually running on."""

from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


def _read(path: str) -> str | None:
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return None


def _meminfo() -> dict[str, int]:
    out: dict[str, int] = {}
    text = _read("/proc/meminfo") or ""
    for line in text.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0].endswith(":"):
            out[parts[0][:-1]] = int(parts[1])  # kB
    return out


def _thermal() -> dict[str, float]:
    zones: dict[str, float] = {}
    base = Path("/sys/class/thermal")
    if not base.exists():
        return zones
    for zone in sorted(base.glob("thermal_zone*")):
        name = _read(str(zone / "type")) or zone.name
        raw = _read(str(zone / "temp"))
        if raw and raw.lstrip("-").isdigit():
            zones[name] = int(raw) / 1000.0
    return zones


def _tegrastats_line() -> str | None:
    try:
        proc = subprocess.run(
            ["tegrastats", "--interval", "200"],
            capture_output=True,
            text=True,
            timeout=1.2,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        if isinstance(exc, subprocess.TimeoutExpired) and exc.stdout:
            text = exc.stdout if isinstance(exc.stdout, str) else exc.stdout.decode()
            lines = [ln for ln in text.splitlines() if ln.strip()]
            return lines[-1] if lines else None
        return None
    lines = [ln for ln in (proc.stdout or "").splitlines() if ln.strip()]
    return lines[-1] if lines else None


def _parse_tegrastats(line: str | None) -> dict:
    if not line:
        return {}
    parsed: dict = {"raw": line}
    ram = re.search(r"RAM (\d+)/(\d+)MB", line)
    if ram:
        parsed["ram_used_mb"] = int(ram.group(1))
        parsed["ram_total_mb"] = int(ram.group(2))
    tj = re.search(r"tj@([0-9.]+)C", line)
    if tj:
        parsed["junction_c"] = float(tj.group(1))
    gpu = re.search(r"VDD_GPU (\d+)mW", line)
    if gpu:
        parsed["gpu_mw"] = int(gpu.group(1))
    cpu = re.search(r"VDD_CPU_SOC_MSS (\d+)mW", line)
    if cpu:
        parsed["cpu_soc_mw"] = int(cpu.group(1))
    vin = re.search(r"VIN (\d+)mW", line)
    if vin:
        parsed["vin_mw"] = int(vin.group(1))
    gr3d = re.search(r"GR3D_FREQ (\d+)%", line)
    if gr3d:
        parsed["gpu_util_pct"] = int(gr3d.group(1))
    return parsed


def _nvidia_smi() -> dict:
    try:
        proc = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,driver_version,utilization.gpu,temperature.gpu,power.draw",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=3,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return {}
    if proc.returncode != 0 or not proc.stdout.strip():
        return {}
    parts = [p.strip() for p in proc.stdout.strip().split(",")]
    if len(parts) < 5:
        return {"raw": proc.stdout.strip()}
    def num(value: str):
        try:
            return float(value)
        except ValueError:
            return None
    return {
        "name": parts[0],
        "driver": parts[1],
        "utilization_pct": num(parts[2]),
        "temperature_c": num(parts[3]),
        "power_w": num(parts[4]),
    }


def _disk(path: str = "/") -> dict:
    st = os.statvfs(path)
    free = st.f_bavail * st.f_frsize
    total = st.f_blocks * st.f_frsize
    return {
        "path": path,
        "free_gb": round(free / 1e9, 2),
        "total_gb": round(total / 1e9, 2),
        "used_pct": round(100.0 * (1.0 - free / total), 1) if total else None,
    }


def _endpoint(url: str, timeout: float = 0.6) -> dict:
    started = time.monotonic()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            body = resp.read(4000)
        elapsed_ms = (time.monotonic() - started) * 1000.0
        model = None
        try:
            payload = json.loads(body.decode("utf-8", errors="replace"))
            data = payload.get("data") or payload.get("models") or []
            if data:
                model = data[0].get("id") or data[0].get("name")
        except json.JSONDecodeError:
            model = None
        return {"url": url, "reachable": True, "latency_ms": round(elapsed_ms, 1), "model": model}
    except (urllib.error.URLError, TimeoutError, socket.timeout, OSError):
        return {"url": url, "reachable": False, "latency_ms": None, "model": None}


KNOWN_ENDPOINTS = (
    "http://127.0.0.1:8792/v1/models",
    "http://127.0.0.1:8001/v1/models",
    "http://127.0.0.1:8002/v1/models",
    "http://127.0.0.1:8099/v1/models",
    "http://127.0.0.1:11434/api/tags",
)


def snapshot(probe_endpoints: bool = True) -> dict:
    mem = _meminfo()
    tegra = _parse_tegrastats(_tegrastats_line())
    smi = _nvidia_smi()
    jetpack = _read("/etc/nv_tegra_release")
    load1, load5, load15 = os.getloadavg()
    junction = tegra.get("junction_c")
    if junction is None:
        temps = _thermal()
        junction = max(temps.values()) if temps else None
    else:
        temps = _thermal()
    power_mw = tegra.get("vin_mw")
    if power_mw is None and smi.get("power_w") is not None:
        power_mw = int(smi["power_w"] * 1000)
    snap = {
        "measured_at": time.time(),
        "hostname": socket.gethostname(),
        "machine": os.uname().machine,
        "jetpack_release": jetpack.splitlines()[0] if jetpack else None,
        "loadavg": {"1": load1, "5": load5, "15": load15},
        "mem_total_mb": round(mem.get("MemTotal", 0) / 1024),
        "mem_available_mb": round(mem.get("MemAvailable", 0) / 1024),
        "swap_used_mb": round((mem.get("SwapTotal", 0) - mem.get("SwapFree", 0)) / 1024),
        "junction_c": junction,
        "thermal_c": temps,
        "power_mw": power_mw,
        "gpu": smi,
        "tegrastats": {k: v for k, v in tegra.items() if k != "raw"},
        "disk": _disk("/"),
        "contended": bool(
            (smi.get("utilization_pct") or 0) >= 50
            or load1 >= (os.cpu_count() or 1) * 0.7
        ),
    }
    if probe_endpoints:
        snap["endpoints"] = [_endpoint(url) for url in KNOWN_ENDPOINTS]
    return snap
