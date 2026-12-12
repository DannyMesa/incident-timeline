# Eval cases

Each folder under `cases/` is one synthetic incident with its sources, a draft
postmortem and the findings `incident-timeline eval` should report.

| Case | What it checks |
| --- | --- |
| `001-faithful` | A draft that matches the evidence produces no findings. |
| `002-unsupported-claim` | A draft event that no source supports is flagged. |
| `003-missing-key-event` | A key timeline event missing from the draft is flagged. |

`expected.json` is the target output. The exact schema is part of the v0.1
design; adjust it if you find a better one, and record the decision in an ADR.

All names, services and addresses are synthetic. `192.0.2.0/24` is reserved
for documentation (RFC 5737). The v0.1 target is 20 published cases.
