# Architecture

> Day 11-12 deliverable. Mermaid diagram of routing flow goes here.

## High-level

```text
post event
  │
  ▼
[deterministic gate] ── content-hash dedup, bounded-timeout wrapper
  │
  ▼
[fast path: gemma4:e4b] ── classification + confidence
  │
  ├── verdict ∉ synth_when ──► DegradedClass(routing_path="fast_only")
  │
  └── verdict ∈ synth_when ──► [synthesizer: gemma4:26b]
                                    │
                                    ▼
                               DegradedClass(routing_path="fast_then_synth")
```

## VRAM constraint

Atlas-01 has 24GB VRAM. `gemma4:e4b` (9.6GB) + `gemma4:26b` (18GB) = 27.6GB,
which doesn't fit. Replay batches by model: run all e4b stages, unload, load
26b, run synthesis stages. Live mode relies on Ollama's TTL-based eviction
since cadence checks are minutes-to-hours apart.
