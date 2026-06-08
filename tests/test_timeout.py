"""Tests for the bounded-timeout cell.

Requires pytest-asyncio (declared in [project.optional-dependencies].dev).
asyncio_mode="auto" is set in pyproject.toml so async test functions run
without needing per-test markers.
"""

import asyncio

import pytest

from cadence.timeout import CadenceTimeout, with_timeout


async def test_completes_under_budget() -> None:
    async def quick() -> int:
        await asyncio.sleep(0.01)
        return 42

    assert await with_timeout(quick(), seconds=1.0) == 42


async def test_raises_on_overrun() -> None:
    async def slow() -> int:
        await asyncio.sleep(1.0)
        return 1

    with pytest.raises(CadenceTimeout):
        await with_timeout(slow(), seconds=0.05)
