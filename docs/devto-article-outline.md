# dev.to Article Outline

> Day 11-12 deliverable. Maps each required dev.to section to the
> evidence shipping in this repo.

## Required sections (per Gemma 4 Challenge rules)

### What I Built

- One paragraph: cadence-tracker, real production lineage from LANE,
  dual-variant Gemma 4 routing.
- Link to the public GitHub repo.

### Demo

- Embed the 60-second screencast (YouTube unlisted).
- Below: pre-staged screenshot of the real production Slack alert
  from LANE.

### Code

- Link to the public GitHub repo.
- Highlight: `cadence/router.py` (routing decision), `cadence/replay.py`
  (replay engine with `--compare e4b-only`).

### How I Used Gemma 4

- The 30-task eval battery showing where `gemma4:e4b` alone fails at
  synthesis. Quote 2-3 specific examples.
- Why `gemma4:26b` MoE for synthesis (3.8B active params, fits Atlas
  VRAM with TTL-based eviction).
- The VRAM constraint and how replay batches by model.
- One-paragraph footnote on the dspy ChatAdapter UnionType bug as
  context flavor (already fixed upstream).

## Tags

`gemma`, `gemma4`, `dspy`, `llmops` — plus whatever specific challenge
tag dev.to requires (verify Day 1).
