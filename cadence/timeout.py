"""Bounded-timeout wrapper. Lifted cell from LANE Phase 8g (re-implementation)."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable
from typing import TypeVar

T = TypeVar("T")


class CadenceTimeout(Exception):
    """Raised when a bounded operation exceeds its budget."""


async def with_timeout(awaitable: Awaitable[T], seconds: float) -> T:
    """Run *awaitable* with a hard deadline.

    Re-raises CadenceTimeout (not asyncio.TimeoutError) so callers can
    distinguish operator-budget violations from generic transport errors.
    """
    try:
        return await asyncio.wait_for(awaitable, timeout=seconds)
    except asyncio.TimeoutError as exc:
        raise CadenceTimeout(f"exceeded {seconds}s budget") from exc
