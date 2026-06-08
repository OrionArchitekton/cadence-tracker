"""YAML cadence-rule loading + validation."""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, Field


# TODO Day 2: this schema captures the design-doc YAML example. Extend with
# any fields the deterministic evaluator needs (engagement thresholds,
# multi-post pattern detection windows, channel-specific overrides). Keep
# it strict — pydantic validation is the canary for config drift.


class EngagementThreshold(BaseModel):
    min_reactions_within_hours: int
    post_age_hours_before_eval: int


class CadenceRule(BaseModel):
    expected_post_interval_hours: int
    degraded_after_silent_hours: int
    engagement_threshold: EngagementThreshold | None = None


class RoutingRule(BaseModel):
    fast_path: str
    synthesizer: str
    synth_when: list[str] = Field(default_factory=list)


class ChannelConfig(BaseModel):
    id: str
    cadence: CadenceRule
    routing: RoutingRule


class CadenceConfig(BaseModel):
    version: int
    channels: list[ChannelConfig]


def load(path: str | Path) -> CadenceConfig:
    """Load and validate a cadence config from YAML."""
    raw = yaml.safe_load(Path(path).read_text())
    return CadenceConfig.model_validate(raw)
