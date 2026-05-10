"""JSONL state machine — append-only event log."""

from __future__ import annotations

import json
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any


def append(path: str | Path, event: dict[str, Any]) -> None:
    """Append a single event as one JSON line."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, sort_keys=True) + "\n")


def read(path: str | Path) -> Iterator[dict[str, Any]]:
    """Stream events back from disk, oldest first."""
    p = Path(path)
    if not p.exists():
        return
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def append_many(path: str | Path, events: Iterable[dict[str, Any]]) -> None:
    """Bulk append helper for replay seeding."""
    for ev in events:
        append(path, ev)
