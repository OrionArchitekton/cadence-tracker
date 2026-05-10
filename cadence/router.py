"""Routing logic: deterministic gate → fast-path classifier → optional synthesizer.

The fast path runs gemma4:e4b on every event. The synthesizer (gemma4:26b)
runs only when the channel's `synth_when` list permits it AND the fast path
emits a verdict in that list. This is the routing decision the dev.to article
will document and the eval harness will measure.
"""

from __future__ import annotations

# from .schema import DegradedClass


# TODO Day 7 — DECISION POINT (5-10 lines).
#
# Implement the route() function below. It owns the most consequential
# behavior in the whole codebase: when do we spend a 26b inference, and
# when does the fast path's answer stand alone?
#
# Three reasonable policies to consider:
#
#   POLICY A — Confidence threshold:
#     Run synth if fast_path_verdict in synth_when AND confidence < THRESHOLD.
#     Pros: e4b's hedging triggers escalation; trusts e4b when it's sure.
#     Cons: e4b may be confidently wrong. Eval data will reveal this.
#
#   POLICY B — Verdict-class only:
#     Run synth if fast_path_verdict in synth_when, ignore confidence.
#     Pros: simplest, predictable cost profile, easiest to explain in writeup.
#     Cons: pays for synth even when e4b is highly certain (low marginal value).
#
#   POLICY C — Two-of-N agreement:
#     Run e4b twice with temperature spread. If verdicts agree AND in
#     synth_when, run synth. If they disagree, escalate regardless.
#     Pros: best routing accuracy, novel angle for the article.
#     Cons: 2x e4b cost; fast path no longer single-pass.
#
# Recommendation: start with Policy B for Day 7 (simplest), let Day 9 eval
# drive the upgrade decision. This is also what the dev.to article will
# narrate as the journey: "we started simple and the data taught us X."
#
# Function signature target:
#   async def route(event: dict, config: ChannelConfig) -> DegradedClass: ...
