# Feature Specification: Cited incident timeline and draft evaluation

**Feature Branch**: `001-timeline-eval`

**Created**: 2026-12-12

**Status**: Draft

**Input**: User description: "Build a cited incident timeline from exported Slack, logs and deploys, and check postmortem drafts against it."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Build a timeline from exported evidence (Priority: P1)

An engineer preparing a postmortem exports the incident channel, the application logs and the deploy history. They run `incident-timeline build` and get one timeline in UTC, ordered by time, where each entry says which file and line it came from.

**Why this priority**: The timeline is the base for everything else, including evaluation.

**Independent Test**: Run `build` on the fixtures in `tests/fixtures/` and compare the output with the expected timeline.

**Acceptance Scenarios**:

1. **Given** a Slack export JSON, a JSONL log file and a deploys CSV, **When** the user runs `build` with all three, **Then** the output lists every event from all sources ordered by UTC timestamp.
2. **Given** any timeline entry, **When** the user reads it, **Then** it cites the source file and the line (or message index) it came from.
3. **Given** only one of the three sources, **When** the user runs `build`, **Then** the timeline is built from that source alone.
4. **Given** the same inputs, **When** `build` runs twice, **Then** the output is byte-identical.

---

### User Story 2 - Check a postmortem draft against the timeline (Priority: P1)

The engineer has a draft postmortem, written by hand or with an AI assistant. They run `incident-timeline eval draft.md` with the same sources and get a list of findings: claims no source supports, events in the wrong order, and key timeline events missing from the draft.

**Why this priority**: Checking drafts against evidence is what separates this tool from postmortem generators.

**Independent Test**: Run `eval` on each case in `evals/cases/` and compare the findings with `expected.json`.

**Acceptance Scenarios**:

1. **Given** a draft whose timeline matches the evidence, **When** the user runs `eval`, **Then** there are no findings and the exit code is 0.
2. **Given** a draft that mentions an event at a time no source supports, **When** the user runs `eval`, **Then** the output reports an `unsupported_claim` finding with the draft line.
3. **Given** a draft that omits a key event such as a deploy or rollback, **When** the user runs `eval`, **Then** the output reports a `missing_key_event` finding.
4. **Given** a draft whose events are listed out of chronological order, **When** the user runs `eval`, **Then** the output reports an `order_mismatch` finding.
5. **Given** any findings, **When** `eval` finishes, **Then** the exit code is non-zero.

---

### User Story 3 - Run the published eval cases (Priority: P2)

A contributor or reviewer runs the eval cases shipped in the repository to see how the checker behaves on known drafts.

**Why this priority**: Published cases make the tool's claims checkable.

**Independent Test**: Run the eval cases in CI and compare with their expected findings.

**Acceptance Scenarios**:

1. **Given** the repository, **When** a reviewer opens `evals/`, **Then** there are at least 20 synthetic cases, each with sources, a draft and expected findings.

---

### Edge Cases

- Two events with the same timestamp: the order must be deterministic.
- Timestamps with numeric offsets, Slack epoch timestamps, and timestamps without a time zone.
- Malformed JSON lines, CSV rows or Slack messages: report them with their location instead of dropping them silently.
- Slack thread replies stored in separate files by export tools.
- Draft lines that mention a time without a date, or a date in another time zone.
- Empty input files.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The CLI MUST provide `build` and `eval` subcommands.
- **FR-002**: `build` MUST read Slack export JSON, JSONL logs and deploys CSV, each optional, with at least one required.
- **FR-003**: `build` MUST normalize all timestamps to UTC.
- **FR-004**: `build` MUST output events ordered by timestamp, with a deterministic order for ties.
- **FR-005**: Every output event MUST cite its source file and line or message index.
- **FR-006**: `build` MUST support Markdown and JSON output.
- **FR-007**: `eval` MUST report `unsupported_claim`, `order_mismatch` and `missing_key_event` findings.
- **FR-008**: `eval` MUST exit 0 with no findings and non-zero otherwise.
- **FR-009**: Malformed records MUST be reported with their location on stderr.
- **FR-010**: The tool MUST run offline and MUST NOT send input data anywhere.
- **FR-011**: The repository MUST publish at least 20 synthetic eval cases before v0.1.

### Key Entities

- **Event**: one timeline entry with UTC timestamp, source type, actor or service, summary and citation.
- **Citation**: source file and line or message index.
- **Finding**: kind, detail and optional draft line.
- **Eval case**: sources, draft and expected findings.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `build` produces the expected timeline for the fixtures, and the output is identical across runs.
- **SC-002**: `eval` matches `expected.json` for every published eval case.
- **SC-003**: Test coverage of implemented code is at least 80%.
- **SC-004**: CI passes lint and tests on Python 3.12 and 3.13.

### Adoption Metrics

Tracked monthly after the first public release:

- PyPI downloads per week and per month.
- GitHub stars.
- Issues and pull requests opened by people other than the maintainer.
- Eval cases contributed by others.

## Out of Scope

- Generating postmortem text, with or without an LLM.
- Connecting to Slack, log stores or deploy systems through APIs. v0.1 reads exported files only.
- Input formats other than Slack export JSON, JSONL logs and deploys CSV.
- Root cause analysis.
- A web UI or hosted service.

## Assumptions

- Users can export the incident channel and logs themselves.
- Drafts list timeline events as Markdown list items that start with a time.
- All sample data in the repository is synthetic.
