# Demo Script (60-second screencast)

> Day 13 deliverable. The exact terminal commands and pacing for the
> screencast that embeds in the dev.to article.

## Target

Show `cadence replay` running against the redacted fixture, with
`--compare e4b-only --show-routing`. Judges see the dual-variant
pipeline catch a degraded post and synthesize a recommendation, while
the e4b-only baseline produces a strictly weaker output.

## Outline

1. (5s) `ls incidents/` — show the redacted fixture exists.
2. (5s) `cat configs/lane.yaml.example | head -20` — show the config.
3. (40s) `cadence replay incidents/lane-violation-redacted.jsonl --compare e4b-only --show-routing`.
4. (10s) Cut to a pre-staged screenshot of the real production Slack
   alert (captured Day 1 from LANE history).
