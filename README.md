# cadence-tracker

A flight recorder for creator operations. Watches your publishing cadence,
classifies degraded posts with a fast-path local LLM, and synthesizes the
"why + recommended action" with a bigger one. Built on Gemma 4 (`e4b`
fast-path + `26b` MoE synthesizer) via Ollama.

Submission for the [dev.to Gemma 4 Challenge](https://dev.to/devteam/join-the-gemma-4-challenge-3000-prize-pool-for-ten-winners-23in).

## Quickstart (judges, you are here)

```bash
# 1. Install Ollama and pull the models (one time, ~28GB total)
ollama pull gemma4:e4b      # ~9.6GB, fast-path classifier
ollama pull gemma4:26b      # ~18GB,  MoE synthesizer

# 2. Clone and install
git clone https://github.com/OrionArchitekton/cadence-tracker.git
cd cadence-tracker
pip install -e .

# 3. Replay a real cadence violation, comparing dual-variant vs e4b-only
cadence replay incidents/lane-violation-redacted.jsonl \
  --compare e4b-only \
  --show-routing
```

You should see the e4b fast-path flag a degraded post, the 26b MoE
synthesize the explanation + recommend a recovery action, and the
e4b-only baseline produce a strictly weaker output. Total replay time:
under 60 seconds (after model cold-load).

## Why dual-variant?

`gemma4:e4b` is a 4.5B-effective-parameter model. It's fast, cheap, and
correctly classifies "is this post degrading?" against deterministic
cadence rules. It's NOT good at writing the *explanation* of why, or
the *recommended action* for the operator. We measured this — see
[`docs/model-selection.md`](docs/model-selection.md) for the 30-task
eval battery showing where `e4b`-only fails.

`gemma4:26b` (MoE, 3.8B active) handles the synthesis. Routing is
deterministic: classification gates whether the synthesizer runs at
all, so most posts never invoke 26b.

This isn't a benchmark. It's a working system that has caught real
cadence violations on the author's own publishing pipeline.

## Configuration

See [`configs/lane.yaml.example`](configs/lane.yaml.example) for the
full schema. Minimal example:

```yaml
version: 1
channels:
  - id: my-channel
    cadence:
      expected_post_interval_hours: 24
      degraded_after_silent_hours: 36
    routing:
      fast_path: gemma4:e4b
      synthesizer: gemma4:26b
      synth_when: [degraded]
```

## Status

Active development for 2026-05-24 submission deadline. See
[`docs/architecture.md`](docs/architecture.md) for the design.

## License

MIT. See [LICENSE](LICENSE).
