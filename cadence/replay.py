"""Incident replay engine — runs a recorded JSONL through the router pipeline.

The headline command:

    cadence replay incidents/lane-violation-redacted.jsonl \\
        --compare e4b-only --show-routing

By default, replay is *accelerated*: events stream through the router as
fast as the model pipeline allows, single-stream, target <60s end-to-end.
A `--realtime` flag (Day 13 screencast) replays at the original event
timestamps for screen-recorder-friendly pacing.
"""

from __future__ import annotations

# from collections.abc import Iterator
# from .schema import DegradedClass


# TODO Day 9-10:
#
# Implement replay() with two execution modes:
#
#   MODE 1 — Dual-variant (default): run each event through the full
#   router. This is what the deployed system does.
#
#   MODE 2 — `--compare e4b-only`: run each event through gemma4:e4b alone,
#   skip the synthesizer regardless of synth_when. Output strictly
#   classification-only. This is the baseline that demonstrates the
#   "intentional model selection" judging criterion.
#
# Both modes write per-event traces with the SAME schema so the eval
# harness can diff them.
#
# Implementation note: leverage models.py's batched=True path during replay
# to avoid VRAM thrash. Group events by which model they need — run all
# e4b classifications first, unload, load 26b, run synthesis for the
# subset where the fast path emitted a synth_when verdict.
