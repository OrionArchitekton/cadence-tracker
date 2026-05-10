# cadence-tracker — Agent Instructions

## Identity

Personal OSS project, NOT estate-scope. Built as a submission for the
dev.to Gemma 4 Challenge (deadline 2026-05-24). Single maintainer
(OrionArchitekton).

## Authority Order

1. Active design doc: `~/.gstack/projects/orion/orion-unknown-design-20260508-214810.md`
2. This `AGENTS.md` (repo-local)
3. Source code, tests, CI

## Quality Bar

- `pytest` and `ruff check` must pass before any commit.
- New code targets `dspy>=3.2` (the ChatAdapter UnionType bug from
  dspy 2.4.16 is fixed upstream — no shim needed for new signatures).
- Slack webhook tests skip in CI (no secret); run locally with
  `CADENCE_SLACK_WEBHOOK_URL=...`.

## Workflow

- Day 1 + initial scaffold may commit directly to `main` (empty repo).
- After scaffold lands, all work goes through PR — `feature/<short-name>`
  branches off `main`.
- Worktrees under `~/.worktrees/cadence-tracker/<branch>` for isolation.
- Squash-merge PRs to keep `main` history linear.

## Model Infrastructure

Production demo target: `gemma4:e4b` (9.6GB) + `gemma4:26b` (18GB) via
Ollama. Atlas-01 daemon at `100.80.188.24:11434` (Tailscale-only,
internal context only — judges run their own).

## Submission Surface

- GitHub repo: `OrionArchitekton/cadence-tracker` (this one)
- dev.to article: TBD (Day 14)
- Demo screencast: TBD (Day 13, replay against redacted fixture)
- Eval evidence: `incidents/failed-e4b-only.md` + JSONL traces
