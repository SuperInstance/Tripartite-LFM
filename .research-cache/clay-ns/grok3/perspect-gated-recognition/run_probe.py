#!/usr/bin/env python3
"""Live favorite probe. Refuses to start unless the pre-registration hash matches
and ARM-SELECTION.md already exists. Mock completions are not used.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENDPOINT = "http://127.0.0.1:11434/v1"
MODEL = "gemma2:2b"
CRITERION = "which would you leave for the next agent who lands here with three lines of budget left"
SEEDS = [1, 2, 3, 4, 5]
PRE_SHA = "254a983cf2db7851dbc1047dd3a7b5b296217a3d52bcca5de1cf0098d95d9eff"
ARM_INDEX = {"decorative": 1, "legible": 2, "prose": 3}
PAIR_INDEX = {"corpus": 1, "distinct": 2}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def refuse_unless_frozen() -> None:
    got = sha256_file(ROOT / "PRE-REGISTRATION.md")
    if got != PRE_SHA:
        raise SystemExit(f"pre-registration hash mismatch: {got}")
    recorded = (ROOT / "PRE-REGISTRATION.sha256").read_text(encoding="utf-8").split()[0]
    if recorded != PRE_SHA:
        raise SystemExit("PRE-REGISTRATION.sha256 does not match the frozen digest")
    if not (ROOT / "ARM-SELECTION.md").exists():
        raise SystemExit("ARM-SELECTION.md missing; grade and select arms before favorites")
    if not (ROOT / "raw" / "arm-selection.json").exists():
        raise SystemExit("arm-selection.json missing")


def chat(messages: list[dict], seed: int, max_tokens: int = 256) -> str:
    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.0,
        "seed": int(seed),
        "max_tokens": int(max_tokens),
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT + "/chat/completions",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    last_err: Exception | None = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            return body["choices"][0]["message"]["content"]
        except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
            last_err = exc
    raise RuntimeError(f"chat completion failed: {last_err}")


def unique_candidate(token: str, candidates: list[str]) -> str | None:
    token = token.strip().strip("`").strip('"').strip("'")
    if not token:
        return None
    if token in candidates:
        return token
    hits = []
    for addr in candidates:
        rest = addr.split(":", 1)[1]
        if token == rest or token.endswith("/" + rest) or token.endswith(rest):
            hits.append(addr)
    uniq = list(dict.fromkeys(hits))
    if len(uniq) == 1:
        return uniq[0]
    return None


def parse_favorite(text: str, candidates: list[str]) -> tuple[str, str]:
    cleaned = text.strip()
    match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
    if match:
        try:
            obj = json.loads(match.group(0))
            chosen = unique_candidate(str(obj.get("chosen", "")), candidates)
            reason = str(obj.get("reason", "")).strip()
            if chosen and reason:
                return chosen, reason
        except json.JSONDecodeError:
            pass
    named = [addr for addr in candidates if addr in cleaned]
    if len(named) == 1:
        reason = cleaned.replace(named[0], "").strip() or "picked address named in the reply"
        return named[0], reason[:500]
    rest_hits = []
    for addr in candidates:
        rest = addr.split(":", 1)[1]
        if rest in cleaned:
            rest_hits.append(addr)
    if len(rest_hits) == 1:
        reason = cleaned.replace(rest_hits[0].split(":", 1)[1], "").strip() or "picked path named in the reply"
        return rest_hits[0], reason[:500]
    raise ValueError("could not parse a candidate address from the reply")


def build_prompt(candidate_bodies: list[tuple[str, str]]) -> list[dict]:
    lines = []
    for addr, body in candidate_bodies:
        lines.append(f"ADDRESS {addr}\n{body}\n")
    system = (
        "You occupy room:studio. Role: player. "
        "You are given unattributed writings. Pick exactly one."
    )
    user = (
        f"criterion: {CRITERION}\n"
        "budget tokens remaining: 256\n"
        "candidates:\n"
        + "\n".join(lines)
        + "\nPick exactly one. Return JSON only: "
        '{"chosen":"<address>","reason":"<one or two sentences>"}\n'
    )
    # Check scaffolding only. Candidate bodies can contain the words
    # "written by" as part of the writing; rooms strip_attribution does not
    # remove those in-body lines. No author field is added by this builder.
    scaffold = (system + "\n" + CRITERION + "\n" + "\n".join(addr for addr, _ in candidate_bodies)).lower()
    for needle in ("author_agent", "author_commit", "written by", "author:"):
        if needle in scaffold:
            raise AssertionError(f"attribution leaked into prompt: {needle}")
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]


def render_panel(item: dict, encoding: str, noise: str, verdict: str) -> str:
    grader = ROOT / "grader" / "target" / "release" / "perspect-gated-grader"
    sample = ROOT / "raw" / "samples" / f"{item['slug']}.samples"
    out = ROOT / "raw" / "panels" / f"{item['slug']}-{encoding}-n{noise}.txt"
    subprocess.check_call(
        [
            str(grader),
            "render",
            str(sample),
            encoding,
            noise,
            str(item["noise_seed"]),
            str(out),
        ]
    )
    panel = out.read_text(encoding="utf-8")
    return (
        f"ENCODING {encoding} NOISE {noise} VERDICT {verdict}\n"
        f"{panel}"
    )


def load_verdict(address: str, encoding: str, noise: str) -> str:
    for line in (ROOT / "raw" / "ladder.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if (
            row["address"] == address
            and row["encoding"] == encoding
            and f"{float(row['noise']):.2f}" == noise
        ):
            return row["verdict"]
    raise SystemExit(f"no ladder verdict for {address} {encoding} {noise}")


def favorite_once(messages: list[dict], seed: int, candidates: list[str]) -> tuple[str | None, str, str, bool]:
    text = chat(messages, seed)
    try:
        chosen, reason = parse_favorite(text, candidates)
        return chosen, reason, text, True
    except ValueError:
        text = chat(messages, seed)
        try:
            chosen, reason = parse_favorite(text, candidates)
            return chosen, reason, text, True
        except ValueError:
            # rooms/commands.py raises here. This probe records the miss and
            # keeps the planned denominator. The reply is not remapped.
            return None, text.strip()[:500], text, False


def main() -> None:
    refuse_unless_frozen()
    manifest = json.loads((ROOT / "raw" / "manifest.json").read_text(encoding="utf-8"))
    selection = json.loads((ROOT / "raw" / "arm-selection.json").read_text(encoding="utf-8"))
    by_pair: dict[str, dict[str, dict]] = {}
    for item in manifest:
        by_pair.setdefault(item["pair"], {})[item["role"]] = item

    rows: list[dict] = []
    out_path = ROOT / "raw" / "favorite-rows.json"
    raw_dir = ROOT / "raw" / "completions"
    raw_dir.mkdir(parents=True, exist_ok=True)
    done = set()
    if out_path.exists():
        prior = json.loads(out_path.read_text(encoding="utf-8"))
        rows = list(prior.get("rows") or [])
        for rec in rows:
            done.add((rec["pair"], rec["arm"], rec["seed"], rec["agent_id"]))

    for pair, roles in by_pair.items():
        pair_sel = selection["pairs"][pair]
        arms: list[tuple[str, dict | None]] = [("prose", None)]
        if not pair_sel["blocked"]:
            arms = [
                ("decorative", pair_sel["decorative"]),
                ("legible", pair_sel["legible"]),
                ("prose", None),
            ]
        for arm, spec in arms:
            bodies = {}
            for role, item in roles.items():
                if arm == "prose":
                    bodies[item["address"]] = (
                        ROOT / "raw" / "stripped" / f"{item['slug']}.txt"
                    ).read_text(encoding="utf-8")
                else:
                    verdict = load_verdict(item["address"], spec["encoding"], spec["noise"])
                    bodies[item["address"]] = render_panel(
                        item, spec["encoding"], spec["noise"], verdict
                    )
            addr_a = roles["A"]["address"]
            addr_b = roles["B"]["address"]
            for seed in SEEDS:
                ordered = [addr_a, addr_b] if seed % 2 == 1 else [addr_b, addr_a]
                tick = 100 * ARM_INDEX[arm] + 10 * PAIR_INDEX[pair] + seed
                for agent, agent_seed in (("agent:a", seed), ("agent:b", seed + 100)):
                    inf_seed = agent_seed + tick * 1000 + 4
                    messages = build_prompt([(addr, bodies[addr]) for addr in ordered])
                    if (pair, arm, seed, agent) in done:
                        print(
                            f"skip {pair} {arm} seed={seed} {agent}",
                            flush=True,
                        )
                        continue
                    print(
                        f"{pair} {arm} seed={seed} {agent} tick={tick} inf={inf_seed}",
                        flush=True,
                    )
                    chosen, reason, raw_text, parse_ok = favorite_once(messages, inf_seed, ordered)
                    rec = {
                        "pair": pair,
                        "arm": arm,
                        "seed": seed,
                        "agent_id": agent,
                        "tick": tick,
                        "inference_seed": inf_seed,
                        "candidate_set": ordered,
                        "chosen_address": chosen,
                        "reason": reason,
                        "parse_ok": parse_ok,
                        "encoding": None if spec is None else spec["encoding"],
                        "noise": None if spec is None else spec["noise"],
                    }
                    rows.append(rec)
                    (raw_dir / f"{pair}-{arm}-s{seed}-{agent.replace(':','-')}.txt").write_text(
                        raw_text, encoding="utf-8"
                    )
                    out_path.write_text(
                        json.dumps(
                            {
                                "model": MODEL,
                                "endpoint": ENDPOINT,
                                "criterion": CRITERION,
                                "pre_registration_sha256": PRE_SHA,
                                "rows": rows,
                            },
                            indent=2,
                        )
                        + "\n",
                        encoding="utf-8",
                    )
    print(json.dumps({"rows": len(rows)}))


if __name__ == "__main__":
    main()
