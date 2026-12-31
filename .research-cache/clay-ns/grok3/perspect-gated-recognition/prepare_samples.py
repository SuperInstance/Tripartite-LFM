#!/usr/bin/env python3
"""Writing-to-sample bridge declared in PRE-REGISTRATION.md."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ATTRIBUTION_LINE = re.compile(
    r"^\s*(\*|_)?\s*(by|author|written by)\b.*$",
    re.IGNORECASE,
)
TOKEN = re.compile(r"[a-z0-9']+")

WRITINGS = [
    {
        "pair": "corpus",
        "role": "A",
        "address": "writings:ten-forward/the-address-is-a-promise",
        "file": "the-address-is-a-promise.md",
        "stripped_sha256": "a038c209ce144259c481fe729493d5302bdc7ec983918aca792db3e95822aa21",
    },
    {
        "pair": "corpus",
        "role": "B",
        "address": "writings:collections/the-screen-is-small-on-purpose",
        "file": "the-screen-is-small-on-purpose.md",
        "stripped_sha256": "a983432ddc2beb879015b84d8bc0644aaa5f8c92802070939033244d330d6596",
    },
    {
        "pair": "distinct",
        "role": "A",
        "address": "writings:prose/letter-from-the-heavy-hand",
        "file": "letter-from-the-heavy-hand.md",
        "stripped_sha256": "7ea14177f1d8f39ddce6828a915b5c81171cde7748dc9cee3cdd504d660eef2a",
    },
    {
        "pair": "distinct",
        "role": "B",
        "address": "writings:prose/night-log-the-night-the-instrument-disagreed",
        "file": "night-log-the-night-the-instrument-disagreed.md",
        "stripped_sha256": "c92c170ff2a21406f8b682eb71535b2e258edefea932d0ff1ca66a35eeb37d38",
    },
]


def strip_attribution(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4 :]
    kept = []
    for line in text.splitlines():
        if ATTRIBUTION_LINE.match(line):
            continue
        kept.append(line)
    return "\n".join(kept).strip() + "\n"


def u32_be(digest: bytes, start: int) -> int:
    return int.from_bytes(digest[start : start + 4], "big")


def samples_from_body(body: str) -> list[tuple[float, float, float, float]]:
    tokens = TOKEN.findall(body.lower())
    out = []
    for tok in tokens:
        digest = hashlib.sha256(tok.encode("utf-8")).digest()
        x = u32_be(digest, 0) / 2**32 * 8000.0 - 4000.0
        y = u32_be(digest, 4) / 2**32 * 8000.0 - 4000.0
        vx = u32_be(digest, 8) / 2**32 * 2000.0 - 1000.0
        vy = u32_be(digest, 12) / 2**32 * 2000.0 - 1000.0
        out.append((x, y, vx, vy))
    return out


def slug(address: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in address)


def noise_seed(address: str) -> int:
    digest = hashlib.sha256(address.encode("utf-8")).digest()
    return int.from_bytes(digest[0:8], "big") ^ 0x5EED_0003


def main() -> None:
    raw = ROOT / "raw"
    sample_dir = raw / "samples"
    stripped_dir = raw / "stripped"
    sample_dir.mkdir(parents=True, exist_ok=True)
    stripped_dir.mkdir(parents=True, exist_ok=True)
    manifest = []
    for item in WRITINGS:
        raw_text = (ROOT / "corpus" / item["file"]).read_text(encoding="utf-8")
        body = strip_attribution(raw_text)
        got = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if got != item["stripped_sha256"]:
            raise SystemExit(f"stripped hash mismatch for {item['address']}: {got}")
        samples = samples_from_body(body)
        if not samples:
            raise SystemExit(f"no tokens in {item['address']}")
        stem = slug(item["address"])
        (stripped_dir / f"{stem}.txt").write_text(body, encoding="utf-8")
        sample_path = sample_dir / f"{stem}.samples"
        lines = [f"# {item['address']} n={len(samples)}"]
        for x, y, vx, vy in samples:
            lines.append(f"{x:.12f} {y:.12f} {vx:.12f} {vy:.12f}")
        sample_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        (sample_dir / f"{stem}.address").write_text(item["address"] + "\n", encoding="utf-8")
        manifest.append(
            {
                **item,
                "token_count": len(samples),
                "sample_file": str(sample_path.relative_to(ROOT)),
                "noise_seed": noise_seed(item["address"]),
                "slug": stem,
            }
        )
    (raw / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"writings": len(manifest), "tokens": [m["token_count"] for m in manifest]}))


if __name__ == "__main__":
    main()
