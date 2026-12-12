# Postmortem: checkout-api payment timeouts (synthetic)

## Timeline (UTC)

- 13:55 checkout-api 1.4.2 deployed (deploys.csv:2)
- 14:03 payment gateway timeouts start in checkout-api (logs.jsonl:2)
- 14:15 responder-b reports error rate back to normal (slack-export.json:4)
