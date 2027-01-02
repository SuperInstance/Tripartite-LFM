"""Exclusive lock for writers of a runtime var directory."""

from __future__ import annotations

import fcntl
import os
import threading
from pathlib import Path


_LOCKS: dict[str, "VarLock"] = {}
_LOCKS_GUARD = threading.Lock()


class VarLock:
    """Process-reentrant exclusive flock on var/.lock.

    CLI and console are separate processes, so the flock serializes them.
    Nested acquires in one process share the same file descriptor.
    """

    def __init__(self, var_dir: Path):
        self.var_dir = Path(var_dir)
        self.path = self.var_dir / ".lock"
        self._thread = threading.RLock()
        self._fd: int | None = None
        self._depth = 0

    def acquire(self) -> None:
        self._thread.acquire()
        try:
            if self._depth == 0:
                self.var_dir.mkdir(parents=True, exist_ok=True)
                fd = os.open(self.path, os.O_CREAT | os.O_RDWR, 0o644)
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX)
                except Exception:
                    os.close(fd)
                    raise
                self._fd = fd
            self._depth += 1
        except Exception:
            self._thread.release()
            raise

    def release(self) -> None:
        try:
            if self._depth <= 0:
                return
            self._depth -= 1
            if self._depth == 0 and self._fd is not None:
                fcntl.flock(self._fd, fcntl.LOCK_UN)
                os.close(self._fd)
                self._fd = None
        finally:
            self._thread.release()

    def __enter__(self) -> "VarLock":
        self.acquire()
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.release()


def var_lock(var_dir: Path) -> VarLock:
    key = str(Path(var_dir).resolve())
    with _LOCKS_GUARD:
        lock = _LOCKS.get(key)
        if lock is None:
            lock = VarLock(Path(var_dir))
            _LOCKS[key] = lock
        return lock
