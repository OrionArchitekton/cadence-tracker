"""Content-hash dedup. Lifted cell from LANE Phase 8g (re-implementation)."""

from __future__ import annotations

import hashlib


def content_hash(text: str) -> str:
    """Stable SHA-256 hex digest of normalized post content.

    Normalization rules: strip trailing whitespace, collapse internal whitespace
    to single spaces, lowercase. Posts that differ only in trivial formatting
    collide deterministically and get suppressed by the dedup gate.
    """
    normalized = " ".join(text.lower().split())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()
