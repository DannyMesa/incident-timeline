# incident-timeline

> **Pre-release (WIP).** Nothing works end to end yet. The CLI, the specs and the fixtures are in place; `build` and `eval` are not implemented.

Build a cited incident timeline from exported Slack messages, logs and deploys, and check a postmortem draft against that timeline.

## The problem

After an incident, someone rebuilds what happened from chat threads, alerts, deploys and logs, then writes the postmortem. That reconstruction takes hours, and drafts written with an AI assistant can add events that no source supports or leave out key ones. incident-timeline does the mechanical part: it merges the exported evidence into one UTC timeline where every entry cites its source file and line, and it reports claims in a draft that the evidence does not support.

It does not write the postmortem for you.

## Quickstart

Requires Python 3.12 or newer.

```bash
git clone https://github.com/DannyMesa/incident-timeline.git
cd incident-timeline
uv sync            # or: python -m venv .venv && . .venv/bin/activate && pip install -e . --group dev
uv run incident-timeline --help
```

The package is not on PyPI yet.

## Usage

Planned for v0.1:

```bash
incident-timeline build --slack slack-export.json --logs app.jsonl --deploys deploys.csv
incident-timeline eval draft.md --slack slack-export.json --logs app.jsonl --deploys deploys.csv
```

Sample inputs are in [`tests/fixtures/`](tests/fixtures/). Today both subcommands print `not implemented yet` and exit with code 2.

## Development

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

Tests marked `TODO` are skipped. They describe the v0.1 acceptance criteria; unskip each one as you implement it.

## Status and roadmap

- [x] Project skeleton, CI, specs and synthetic fixtures
- [ ] `build`: read Slack export JSON, JSONL logs and deploys CSV
- [ ] `build`: merge into one UTC timeline with citations, Markdown and JSON output
- [ ] `eval`: flag unsupported claims, order mismatches and missing key events
- [ ] 20 published eval cases in [`evals/`](evals/)
- [ ] v0.1 on PyPI

Later, out of scope for v0.1: more input formats, optional LLM-assisted draft generation checked by `eval`.

Specs: [`specs/001-timeline-eval/`](specs/001-timeline-eval/spec.md). Decisions: [`docs/adr/`](docs/adr/).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Use synthetic data only.

## License

[MIT](LICENSE)
