"""Append-only witness chain. Hash the bytes you have."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from tripartite.lock import var_lock


GENESIS = "0" * 64


def canonical(payload: dict) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest(prev_hash: str, payload: dict) -> str:
    h = hashlib.sha256()
    h.update(prev_hash.encode())
    h.update(b"\n")
    h.update(canonical(payload))
    return h.hexdigest()


class WitnessChain:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.touch()

    def _records(self) -> list[dict]:
        rows = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rows.append(json.loads(line))
        return rows

    def tip(self) -> str:
        rows = self._records()
        return rows[-1]["hash"] if rows else GENESIS

    def append(self, kind: str, body: dict) -> dict:
        with var_lock(self.path.parent):
            prev = self.tip()
            payload = {
                "kind": kind,
                "prev_hash": prev,
                "recorded_at": time.time(),
                "body": body,
            }
            record = dict(payload)
            record["hash"] = digest(prev, payload)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(record, sort_keys=True) + "\n")
            return record

    def has_request(self, request_id: str) -> bool:
        if not request_id:
            return False
        for record in self._records():
            if record.get("kind") not in {"answer", "refuse"}:
                continue
            body = record.get("body") or {}
            if body.get("request_id") == request_id:
                return True
        return False

    def recent_request_ids(self, limit: int = 20) -> list[str]:
        ids: list[str] = []
        for record in reversed(self._records()):
            if record.get("kind") not in {"answer", "refuse"}:
                continue
            request_id = (record.get("body") or {}).get("request_id")
            if request_id and request_id not in ids:
                ids.append(str(request_id))
            if len(ids) >= limit:
                break
        return ids

    def verify(self) -> dict:
        prev = GENESIS
        count = 0
        for record in self._records():
            payload = {
                "kind": record["kind"],
                "prev_hash": record["prev_hash"],
                "recorded_at": record["recorded_at"],
                "body": record["body"],
            }
            if record["prev_hash"] != prev:
                return {"ok": False, "count": count, "error": "prev_hash mismatch", "at": count}
            if digest(prev, payload) != record["hash"]:
                return {"ok": False, "count": count, "error": "hash mismatch", "at": count}
            prev = record["hash"]
            count += 1
        return {"ok": True, "count": count, "tip": prev}
