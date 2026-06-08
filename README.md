# cadence-tracker

A publishing-cadence tracker for creator operations: watch a channel's posting
rhythm, classify degraded or silent posts with a fast local LLM, and synthesize
the "why + recommended action" with a larger one — routing between the two
deterministically.

Submission for the [dev.to Gemma 4 Challenge](https://dev.to/devteam/join-the-gemma-4-challenge-3000-prize-pool-for-ten-winners-23in).

> Status: early-stage scaffold. The data model, config loader, and core leaf
> utilities are implemented and tested. The model-driven pipeline (classify →
> route → synthesize → alert) is designed but not yet wired — see
> [What's working today](#whats-working-today) and [Roadmap](#roadmap) for the
> exact line.

## What's working today

These are implemented and covered by tests (`pytest` runs 6 passing, 8 skipped):

- `cadence/config.py` — load and validate a cadence config from YAML into a
  Pydantic v2 model (`CadenceConfig` → channels → cadence rule + routing rule).
- `cadence/hash.py` — `content_hash()`, a normalized SHA-256 digest for
  post-content dedup (whitespace-collapsing, case-insensitive).
- `cadence/timeout.py` — `with_timeout()`, an asyncio bounded-deadline wrapper
  that raises a distinct `CadenceTimeout`.
- `cadence/state.py` — append-only JSONL event log (`append`, `read`,
  `append_many`).
- `cadence/schema.py` — `DegradedClass`, the frozen dataclass that one routing
  decision produces.
- The `cadence` CLI is installed with two commands (`check`, `replay`); both
  currently raise `NotImplementedError` (see Known limitations).

## Known limitations

The consequential modules are design stubs with TODO/decision notes, not
working code:

- `cadence/router.py` — the routing decision (`route()`) is not implemented.
- `cadence/replay.py` — the incident replay engine is not implemented.
- `cadence/models.py` — Ollama load/unload and `generate()` are not implemented;
  no model is actually called anywhere yet.
- `cadence/signatures.py` — the DSPy signatures are commented out.
- `cadence/alerts.py` — the Slack webhook adapter is not implemented.

Because of this, there is no end-to-end classify/synthesize/alert path yet, and
`cadence check` / `cadence replay` exit with `NotImplementedError`. No model
inference, no benchmark, and no eval results exist in this repo.

## Quickstart

The runnable surface today is the test suite and the leaf utilities. Ollama and
the Gemma models are **not** required to run anything that currently works.

```bash
# 1. Clone and install with dev extras (pytest, pytest-asyncio, ruff)
git clone https://github.com/OrionArchitekton/cadence-tracker.git
cd cadence-tracker
pip install -e ".[dev]"

# 2. Run the tests (CI runs the same)
pytest -v          # 6 pass, 8 skipped (skipped = unimplemented modules)
ruff check .

# 3. The CLI is installed; check/replay are stubs for now
cadence --help
```

Note: a plain `pip install -e .` (without `[dev]`) installs the package but
cannot run the async tests, which need `pytest-asyncio`.

### Using the config loader

`cadence.config.load()` validates a YAML cadence config against the Pydantic
schema. See [`configs/lane.yaml.example`](configs/lane.yaml.example) for the
full example.

```python
from cadence.config import load

config = load("configs/lane.yaml.example")
for channel in config.channels:
    print(channel.id, channel.routing.synth_when)
```

## Design

The intended pipeline routes each post event through a deterministic gate, a
fast-path classifier, and an optional synthesizer:

```text
post event
  │
  ▼
[deterministic gate]  ── content-hash dedup, bounded-timeout wrapper
  │
  ▼
[fast path: classifier]  ── classification + confidence
  │
  ├── verdict ∉ synth_when ──► DegradedClass(routing_path="fast_only")
  │
  └── verdict ∈ synth_when ──► [synthesizer]
                                    │
                                    ▼
                               DegradedClass(routing_path="fast_then_synth")
```

The idea behind two models: a small, fast classifier answers "is this post
degrading?" against deterministic cadence rules cheaply; a larger model writes
the explanation and the operator-actionable recommendation. Routing is meant to
be deterministic — classification gates whether the synthesizer runs at all, so
most posts never invoke the larger model.

The target runtime is Gemma 4 via Ollama (a small `e4b`-style fast path plus a
larger MoE synthesizer). The model tags are declared in `cadence/models.py`;
verify the exact published Ollama tags and sizes against the live registry
before relying on them. None of this is wired yet — it is the work tracked in
Roadmap.

See [`docs/architecture.md`](docs/architecture.md) for the routing-flow notes.

## Configuration

See [`configs/lane.yaml.example`](configs/lane.yaml.example) for the full schema
(validated by `cadence/config.py`). Minimal example:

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

### Environment variables

| Variable | Required | Purpose |
|---|---|---|
| `CADENCE_SLACK_WEBHOOK_URL` | No | Slack incoming-webhook URL for degraded-class alerts. The alert path is not implemented yet; the Slack tests skip when this is unset. |

### CLI surface (planned behavior)

| Command | Status | Notes |
|---|---|---|
| `cadence check --config <yaml>` | stub | One cadence check; writes JSONL state to `.cadence/state.jsonl` (gitignored). |
| `cadence replay <incident.jsonl>` | stub | Replay a recorded incident through the routing pipeline; `--compare e4b-only` and `--show-routing` flags are defined. |

## Tech stack

- Python `>=3.10` (CI runs 3.11)
- [Click](https://click.palletsprojects.com/) — CLI
- [Pydantic v2](https://docs.pydantic.dev/) — config validation
- PyYAML, httpx
- [dspy-ai](https://github.com/stanfordnlp/dspy) `>=3.2` — signatures (planned)
- Ollama — declared target runtime for Gemma 4 inference (not yet wired)
- hatchling — build backend
- pytest + pytest-asyncio, ruff — dev tooling
- GitHub Actions CI — `ruff check` + `pytest -v` on Python 3.11

## Roadmap

Clearly aspirational — none of this is built yet:

- Implement `models.generate()` against Ollama, with a load/unload policy for
  running two Gemma 4 variants under a single-GPU VRAM budget.
- Define the DSPy classify and synthesize signatures (`signatures.py`).
- Implement the routing decision (`router.py`) and the incident replay engine
  (`replay.py`), including the `--compare e4b-only` baseline.
- Wire the end-to-end `cadence check` pipeline.
- Implement the Slack webhook alert adapter (`alerts.py`).
- Commit a redacted incident fixture and an eval battery comparing
  classifier-only vs. dual-variant output, then document the results.

## Contributing

Single-maintainer project. Before committing, `pytest` and `ruff check .` must
pass.

## License

MIT. See [LICENSE](LICENSE).
