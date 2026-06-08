"""Ollama provider config + load/unload routing for dual-variant inference.

Atlas (24GB VRAM) cannot hold both gemma4:e4b (9.6GB) + gemma4:26b (18GB)
simultaneously. This module owns the policy: replay batches operations by
model — run all e4b stages, unload, load 26b, run synthesis stages.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


ModelTag = Literal["gemma4:e4b", "gemma4:26b"]


@dataclass(frozen=True)
class OllamaEndpoint:
    """Where to find the Ollama daemon. Default localhost; judges hit their own."""

    base_url: str = "http://127.0.0.1:11434"


# TODO Day 2: implement the load/unload policy.
#
# Two designs to choose between based on what the eval harness reveals:
#
#   1. **Strict batching**: replay groups events, runs all e4b classifications,
#      unloads e4b, loads 26b, runs all syntheses. One load per model per batch.
#      Best for replay. Worst for live mode (latency on every cadence check
#      that needs synth, since we'd have to swap).
#
#   2. **Lazy with TTL**: rely on Ollama's keep-alive TTL (default 5min). Each
#      generate() call specifies which model. The daemon evicts stale models.
#      Best for live mode. May thrash during replay.
#
# Live cadence-checking is gap-driven (minutes-to-hours between checks) so
# strategy 2 is fine there. Replay is accelerated and runs <60s, so strategy 1
# wins for the demo. Likely answer: BOTH, with a flag.
#
# Function signature target:
#   async def generate(endpoint: OllamaEndpoint, model: ModelTag, prompt: str,
#                      *, batched: bool = False) -> str: ...
