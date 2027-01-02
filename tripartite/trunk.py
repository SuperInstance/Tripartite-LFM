"""Trunk slot. The runtime talks to whatever trunk this instance actually has."""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request


DEFAULT_TRUNKS = (
    {
        "id": "lfm2-350m",
        "kind": "lfm",
        "base_url": "http://127.0.0.1:8792",
        "prefer": True,
        "device": "cpu",
    },
    {
        "id": "qwen3-coder-30b",
        "kind": "openai",
        "base_url": "http://127.0.0.1:8001",
        "prefer": False,
        "device": "gpu",
    },
    {
        "id": "dory2-4b",
        "kind": "openai",
        "base_url": "http://127.0.0.1:8099",
        "prefer": False,
        "device": "gpu",
    },
)


def _get(url: str, timeout: float = 1.5) -> dict | None:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return None


def discover(trunks: tuple[dict, ...] = DEFAULT_TRUNKS) -> list[dict]:
    found = []
    for trunk in trunks:
        payload = _get(trunk["base_url"] + "/v1/models")
        item = dict(trunk)
        item["reachable"] = payload is not None
        if payload:
            data = payload.get("data") or []
            item["served_model"] = data[0].get("id") if data else None
        else:
            item["served_model"] = None
        found.append(item)
    return found


def choose(found: list[dict], requested: str | None, allow_gpu: bool) -> dict | None:
    """Pick a trunk. A default ask stays on CPU. A GPU trunk needs an id and allow_gpu."""
    reachable = [t for t in found if t["reachable"]]
    if requested:
        for trunk in reachable:
            if trunk["id"] == requested:
                if trunk["device"] == "gpu" and not allow_gpu:
                    return None
                return trunk
        return None
    preferred = [t for t in reachable if t.get("prefer") and t["device"] != "gpu"]
    if preferred:
        return preferred[0]
    cpu = [t for t in reachable if t["device"] != "gpu"]
    if cpu:
        return cpu[0]
    return None


def generate(trunk: dict, prompt: str, max_tokens: int, goal_brief: dict) -> dict:
    system = (
        "You are the shared trunk of a Tripartite runtime. "
        "Answer the user. Do not claim a check you were not given. "
        f"Checkable goal declared: {bool(goal_brief.get('has_checkable_goal'))}."
    )
    body = {
        "model": trunk.get("served_model") or trunk["id"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": int(max_tokens),
        "temperature": 0.2,
    }
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        trunk["base_url"] + "/v1/chat/completions",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    started = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
        return {
            "ok": False,
            "error": str(exc),
            "latency_ms": round((time.monotonic() - started) * 1000.0, 1),
            "content": "",
            "completion_tokens": 0,
        }
    latency_ms = (time.monotonic() - started) * 1000.0
    choices = payload.get("choices") or []
    content = ""
    if choices:
        message = choices[0].get("message") or {}
        content = message.get("content") or choices[0].get("text") or ""
    usage = payload.get("usage") or {}
    tokens = int(usage.get("completion_tokens") or 0)
    if tokens <= 0:
        tokens = max(1, len(content.split()))
    return {
        "ok": True,
        "content": content,
        "latency_ms": round(latency_ms, 1),
        "completion_tokens": tokens,
        "prompt_tokens": usage.get("prompt_tokens"),
        "raw_model": payload.get("model"),
    }
