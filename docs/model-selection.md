# Model Selection

> Day 11-12 deliverable.

## Why dual-variant?

`gemma4:e4b` handles classification well — assign a `healthy/degraded/unknown`
label given a post event and the channel's recent rule state. It's NOT
reliable at writing the *explanation* of why or the *recommended action*.

`gemma4:26b` (MoE, 3.8B active) handles synthesis: a 3-5-sentence explanation
plus a single operator-actionable recommendation.

## The 30-task eval battery

> Day 9-10 deliverable. See `incidents/failed-e4b-only.jsonl` for raw traces
> and `incidents/failed-e4b-only.md` for the analysis.

## Sidebar: An older bug we no longer need to work around

In dspy 2.4.16, `ChatAdapter` raised `AttributeError` on PEP 604 union
output annotations like `topic: str | None = dspy.OutputField()`. The
adapter walked annotations via `field.annotation.__name__` and
`types.UnionType` doesn't expose that attribute. Production code (LANE
Phase 8f) shipped a sentinel-plus-normalization shim: declare the field
as `str`, return `""` or `"none"` for absent values, normalize after.

dspy 3.x fixes this upstream — `dspy/adapters/utils.py` now explicitly
handles `(Union, types.UnionType) and type(None) in get_args(annotation)
and str in get_args(annotation)`. New code targeting `dspy>=3.x` (this
repo included) declares unions directly with no shim. Old 2.4.16-pinned
consumers keep the shim until they upgrade.
