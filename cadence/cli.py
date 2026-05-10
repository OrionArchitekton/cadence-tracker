"""CLI entry points for cadence-tracker."""

from __future__ import annotations

import click


@click.group()
@click.version_option(package_name="cadence-tracker")
def main() -> None:
    """cadence — flight recorder for creator operations."""


@main.command()
@click.option("--config", "-c", type=click.Path(exists=True), required=True,
              help="YAML config defining channels and cadence rules.")
@click.option("--state", type=click.Path(), default=".cadence/state.jsonl",
              help="JSONL state file.")
def check(config: str, state: str) -> None:
    """Run one cadence check against the configured channels."""
    raise NotImplementedError("Day 7-8: end-to-end check pipeline.")


@main.command()
@click.argument("incident_jsonl", type=click.Path(exists=True))
@click.option("--compare", type=click.Choice(["e4b-only"]), default=None,
              help="Run a baseline alongside the dual-variant routing for comparison.")
@click.option("--show-routing", is_flag=True,
              help="Print the per-event routing decision (fast_only vs fast_then_synth).")
def replay(incident_jsonl: str, compare: str | None, show_routing: bool) -> None:
    """Replay a recorded incident JSONL through the routing pipeline."""
    raise NotImplementedError("Day 9-10: replay engine + comparison harness.")


if __name__ == "__main__":
    main()
