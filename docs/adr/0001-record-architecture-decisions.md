# 1. Record architecture decisions

Date: 2026-12-12

## Status

Accepted

## Context

The project makes design choices that are not obvious from the code: citation format, tie-breaking order, what counts as a key event, how drafts are matched to events. Without a record, the reasons get lost.

## Decision

We record each significant architecture decision as a numbered Markdown file in `docs/adr/`, using this format:

- Title: `N. Decision`
- Date
- Status: proposed, accepted, superseded by N
- Context: the problem and the options
- Decision: what was chosen and why
- Consequences: what becomes easier or harder

## Consequences

Reviewers can see why the code is the way it is. Superseded decisions stay in place and point to the replacement.
