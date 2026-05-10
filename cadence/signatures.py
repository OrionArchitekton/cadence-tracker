"""DSPy signatures for cadence classification + degraded-class synthesis.

Targets dspy>=3.2 — the ChatAdapter UnionType / PEP 604 bug from dspy 2.4.16
is fixed upstream so `str | None` output annotations are safe here.
"""

from __future__ import annotations

# from typing import Literal
# import dspy


# TODO Day 4 — DECISION POINT (5-10 lines).
#
# Define the two DSPy signatures below. The shapes you choose will drive
# router.py's prompts, the eval-task schema in failed-e4b-only.jsonl, and
# the synth_when gating logic. This is the most consequential code shape
# in the whole repo: get the inputs/outputs right and the rest writes
# itself.
#
# Signature 1: CadenceClassify (runs on gemma4:e4b)
#   Inputs: post event (text), recent rule state for the channel
#   Output: classification (healthy/degraded/unknown), confidence float
#   Trade-off: Literal types give the strictest output but constrain the
#   model — if e4b struggles with strict literal grammars, switch to
#   `str` + sentinel parsing. Eval data on Day 9 will tell you which.
#
# Signature 2: DegradedExplain (runs on gemma4:26b only when degraded)
#   Inputs: post event, classification context, recent_history string
#   Output: explanation (free text, ~3-5 sentences), recommended_action
#   (one operator-actionable sentence)
#   Trade-off: longer recent_history gives 26b more context but eats
#   tokens and slows replay. Default to last N posts; tune later.
#
# Implement both below as `dspy.Signature` subclasses.


# class CadenceClassify(dspy.Signature):
#     """One-line task description shown to the model."""
#     post_event: str = dspy.InputField()
#     rule_state: str = dspy.InputField()
#     classification: Literal["healthy", "degraded", "unknown"] = dspy.OutputField()
#     confidence: float = dspy.OutputField()


# class DegradedExplain(dspy.Signature):
#     """One-line task description shown to the model."""
#     post_event: str = dspy.InputField()
#     classification: str = dspy.InputField()
#     recent_history: str = dspy.InputField()
#     explanation: str = dspy.OutputField()
#     recommended_action: str = dspy.OutputField()
