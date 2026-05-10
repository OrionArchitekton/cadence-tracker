"""Degraded-class output schema. Lifted cell from LANE Phase 8g."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal


Verdict = Literal["healthy", "degraded", "unknown"]
RoutingPath = Literal["fast_only", "fast_then_synth"]


@dataclass(frozen=True)
class DegradedClass:
    """Output of a single cadence routing decision.

    The synthesizer fields are populated only when *routing_path* is
    ``"fast_then_synth"``. *elapsed_ms* is wall-clock for the full pipeline,
    including any model load/unload churn.
    """

    post_id: str
    classified_at: datetime
    fast_path_verdict: Verdict
    fast_path_confidence: float
    synth_explanation: str | None
    synth_recommended_action: str | None
    routing_path: RoutingPath
    elapsed_ms: int
