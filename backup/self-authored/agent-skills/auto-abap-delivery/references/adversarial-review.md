# Adversarial review

After the normal checks, challenge the assumptions of the result. Read-only: never write
unapproved test data to make a check possible.

- For a small task, pick at most 3 highest-risk negative scenarios; more only when material risk
  warrants it. Destructive, production and external actions stay separately authorized.
- Each scenario records: hypothesis, expected failure behavior, safe method, observed evidence
  and status. A static prediction is labelled as one; only an executed check counts as evidence.

## Domain prompts (use only what applies)

| Domain | Negative scenarios to consider |
|---|---|
| Classic | empty selection, duplicates, date boundaries, background execution, missing authorization, high row count, unexpected `sy-subrc` |
| RAP | invalid EML operation, validation failure, failed/reported handling, lock and concurrency, draft lifecycle if enabled, DCL/authorization, partial save, association cardinality |
| Integration | timeout, replay/idempotency, malformed payload, partial response, credential redaction |
| Modernization | filter/aggregation/total parity, user defaults, authorization, sort/format semantics |

If an independent auditor adds little value, a single-agent adversarial checklist is enough; say
so rather than pretending a second opinion ran.
