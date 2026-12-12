# Implementation Plan: Cited incident timeline and draft evaluation

**Branch**: `001-timeline-eval` | **Date**: 2026-12-12 | **Spec**: [spec.md](./spec.md)

## Summary

A Python CLI with two commands. `build` reads exported files, normalizes timestamps to UTC, merges events and renders them with citations. `eval` builds the same timeline, parses the draft's timeline lines and compares the two to produce findings. Both are deterministic and offline.

## Technical Context

**Language/Version**: Python 3.12+

**Primary Dependencies**: Standard library only (`json`, `csv`, `datetime`, `argparse`). Dev: pytest, pytest-cov, ruff.

**Storage**: Input files on disk. No database.

**Testing**: pytest with synthetic fixtures in `tests/fixtures/` and eval cases in `evals/cases/`.

**Target Platform**: Linux, macOS, Windows command line.

**Project Type**: CLI, src layout, published to PyPI.

**Performance Goals**: Handle exports of tens of thousands of lines in seconds. Not a v0.1 blocker.

**Constraints**: Offline. Deterministic output. Every event cited.

**Scale/Scope**: v0.1 as defined in the spec.

## Constitution Check

No constitution file yet. Working rules: synthetic data only, tests before or with each behavior, Conventional Commits.

## Project Structure

### Documentation (this feature)

```text
specs/001-timeline-eval/
├── spec.md
└── plan.md
```

### Source Code (repository root)

```text
src/incident_timeline/
├── cli.py         # argument parsing for build and eval
├── events.py      # Event, Citation, parse_timestamp
├── sources.py     # readers for Slack JSON, JSONL logs, deploys CSV
├── timeline.py    # merge, sort, render Markdown/JSON
└── evaluate.py    # draft parsing and findings

tests/
├── fixtures/      # synthetic inputs
├── test_events.py
├── test_timeline.py
├── test_evaluate.py
└── test_cli.py

evals/cases/       # draft + sources + expected findings
```

**Structure Decision**: Single package with src layout. One module per step of the pipeline.

## Suggested order

1. Timestamp normalization edge cases.
2. One reader at a time, starting with JSONL logs.
3. Merge and render.
4. Draft parsing and the three finding types.
5. Grow eval cases to 20.

## Open decisions

- Citation for Slack messages: file line or message index.
- How to decide which timeline events are "key" for `missing_key_event`.
- How strictly a draft line must match an event to count as supported.

Record each decision in `docs/adr/`.
