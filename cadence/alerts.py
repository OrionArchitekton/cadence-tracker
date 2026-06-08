"""Slack webhook adapter for degraded-class output."""

from __future__ import annotations

# import httpx
# from .schema import DegradedClass


# TODO Day 7 — DECISION POINT (5-10 lines).
#
# Implement format_payload(deg: DegradedClass) -> dict and send(payload, url).
# Two payload formats to choose between (or support both via a flag):
#
#   FORMAT A — Block Kit (Slack's rich layout JSON):
#     - Sections, dividers, action buttons (Mark resolved, Snooze).
#     - Demo screencap looks polished. Judges' UX bar is met visually.
#     - Slightly more code (~30 lines) and constrained payload schema.
#
#   FORMAT B — Plain text (simpler `{"text": "..."}`):
#     - Two-line message. Faster to write, faster to demo.
#     - Less screencap-impressive.
#     - 80% of incoming-webhook integrations work this way in practice.
#
# Recommendation: Block Kit for the Day 13 screencast, plain-text fallback
# for the test path / CI-skip case. Both share the same `send()` HTTP call
# (POST to the webhook URL with JSON body). Slack's webhook interface
# accepts either schema interchangeably.
#
# Function signatures target:
#   def format_block_kit(deg: DegradedClass) -> dict: ...
#   def format_plain(deg: DegradedClass) -> dict: ...
#   async def send(payload: dict, webhook_url: str) -> None: ...
