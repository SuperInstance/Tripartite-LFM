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

# CPU-trunk degrade inputs. GPU utilization is published and used only for a GPU trunk.
CPU_LOAD_FACTOR = 0.7
GPU_UTIL_DEGRADE_PCT = 50.0
DEGRADE_MEM_AVAILABLE_MB = 2048
DEGRADE_JUNCTION_C = 80.0
DEGRADE_CPU_SOC_MW = 45000


def gpu_utilization_pct(snapshot: dict) -> float | None:
    gpu = snapshot.get("gpu") or {}
    value = gpu.get("utilization_pct")
    if value is None:
        value = snapshot.get("gpu_utilization_pct")
    if value is None:
        value = (snapshot.get("tegrastats") or {}).get("gpu_util_pct")
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def cpu_load_high(snapshot: dict) -> bool:
    load = snapshot.get("loadavg") or {}
    load1 = load.get("1") if isinstance(load, dict) else snapshot.get("load1")
    try:
        load1 = float(load1 or 0)
    except (TypeError, ValueError):
        load1 = 0.0
    cpus = snapshot.get("cpu_count") or os.cpu_count() or 1
    return load1 >= float(cpus) * CPU_LOAD_FACTOR


def cpu_pressure_reasons(snapshot: dict) -> list[str]:
    reasons: list[str] = []
    if cpu_load_high(snapshot):
        reasons.append("cpu_load")
    mem = snapshot.get("mem_available_mb")
    if mem is not None and float(mem) < DEGRADE_MEM_AVAILABLE_MB:
        reasons.append("available_memory")
    junction = snapshot.get("junction_c")
    if junction is not None and float(junction) >= DEGRADE_JUNCTION_C:
        reasons.append("junction")
    cpu_soc = (snapshot.get("tegrastats") or {}).get("cpu_soc_mw")
    if cpu_soc is None:
        cpu_soc = snapshot.get("cpu_soc_mw")
    if isinstance(cpu_soc, (int, float)) and float(cpu_soc) >= DEGRADE_CPU_SOC_MW:
        reasons.append("cpu_soc_rail")
    return reasons


def contended_for_trunk(snapshot: dict, device: str) -> bool:
    """CPU trunks ignore GPU utilization. GPU trunks treat GPU load as contention."""
    if cpu_pressure_reasons(snapshot):
        return True
    if device == "gpu":
        util = gpu_utilization_pct(snapshot)
        return util is not None and util >= GPU_UTIL_DEGRADE_PCT
    return False


def _ina3221_hwmon() -> Path | None:
    base = Path("/sys/class/hwmon")
    if not base.exists():
        return None
    for hwmon in sorted(base.glob("hwmon*")):
        if _read(str(hwmon / "name")) == "ina3221":
            return hwmon
    return None


def _hwmon_rail_mw(hwmon: Path, label: str) -> int | None:
    for label_path in hwmon.glob("in*_label"):
        if _read(str(label_path)) != label:
            continue
        idx = label_path.name[2 : -len("_label")]
        volt = _read(str(hwmon / f"in{idx}_input"))
        curr = _read(str(hwmon / f"curr{idx}_input"))
        if volt is None or curr is None:
            return None
        try:
            # hwmon reports millivolts and milliamps.
            return int(round(int(volt) * int(curr) / 1000.0))
        except ValueError:
            return None
    return None


def _tegrastats_first_line(timeout_s: float = 0.4) -> str | None:
    """One tegrastats line. Stops after the first sample instead of waiting 1.2 s."""
    try:
        proc = subprocess.Popen(
            ["tegrastats", "--interval", "50"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except FileNotFoundError:
        return None
    line = None
    try:
        if proc.stdout is not None:
            deadline = time.monotonic() + timeout_s
            while time.monotonic() < deadline:
                ready = proc.stdout.readline()
                if ready and ready.strip():
                    line = ready.strip()
                    break
                if proc.poll() is not None:
                    break
                time.sleep(0.01)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=0.4)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=0.4)
    return line


def rail_power_mw() -> dict:
    """Chosen-rail milliwatts without a full snapshot, nvidia-smi, or endpoints."""
    hwmon = _ina3221_hwmon()
    if hwmon is not None:
        cpu = _hwmon_rail_mw(hwmon, "VDD_CPU_SOC_MSS")
        gpu = _hwmon_rail_mw(hwmon, "VDD_GPU")
        vin_sys = _hwmon_rail_mw(hwmon, "VIN_SYS_5V0")
        if isinstance(cpu, int) and cpu > 0:
            return {
                "cpu_soc_mw": cpu,
                "gpu_mw": gpu,
                "vin_sys_mw": vin_sys,
                "source": "ina3221",
                "measured_at": time.time(),
            }
    parsed = _parse_tegrastats(_tegrastats_first_line())
    if parsed.get("cpu_soc_mw") or parsed.get("gpu_mw"):
        parsed["source"] = "tegrastats"
        parsed["measured_at"] = time.time()
        return parsed
    return {"source": None, "measured_at": time.time()}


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
        "cpu_count": os.cpu_count() or 1,
        "gpu": smi,
        "gpu_utilization_pct": smi.get("utilization_pct")
        if smi.get("utilization_pct") is not None
        else tegra.get("gpu_util_pct"),
        "tegrastats": {k: v for k, v in tegra.items() if k != "raw"},
        "disk": _disk("/"),
    }
    # Default trunk is CPU. GPU utilization stays a published fact.
    snap["contended"] = contended_for_trunk(snap, "cpu")
    if probe_endpoints:
        snap["endpoints"] = [_endpoint(url) for url in KNOWN_ENDPOINTS]
    return snap
