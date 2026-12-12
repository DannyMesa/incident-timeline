# Postmortem: checkout-api payment timeouts (synthetic)

## Timeline (UTC)

- 13:55 checkout-api 1.4.2 deployed (deploys.csv:2)
- 14:03 payment gateway timeouts start in checkout-api (logs.jsonl:2)
- 14:03 responder-a reports error rate above 5% (slack-export.json:1)
- 14:10 payments-worker retry queue depth 1200 (logs.jsonl:4)
- 14:10 responder-a rolls back checkout-api to 1.4.1 (slack-export.json:3)
- 14:12 rollback to 1.4.1 finished (deploys.csv:3)
- 14:15 responder-b reports error rate back to normal (slack-export.json:4)
