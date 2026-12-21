# Verification contract - <PROGRAM>

Created before `APPROVE AND START` and frozen with the spec hash in the approval package. One row
per requirement. Activation alone never proves business completion.

| Field | Meaning |
|---|---|
| `id` | `VC-<n>`, stable across the run |
| business outcome | what the owner gets, in one line |
| scope / object | exact SAP object(s) or screen |
| precondition | client, data, authorization, lock state needed first |
| expected result | observable, not "it works" |
| verification method | ABAP Unit / SMOKE / INTEGRATION / SERVICE_RUNTIME / MANUAL |
| tool / permission | the tool and authority the check needs |
| evidence path | where the raw result is stored |
| status | `NOT_RUN` `PASS` `FAIL` `BLOCKED` `MANUAL` `STALE` `NOT_APPLICABLE` |
| fallback / manual owner | what happens if the check cannot run, and who owns it |

## Rows

| id | business outcome | scope / object | precondition | expected result | method | tool / permission | evidence path | status | fallback / owner |
|---|---|---|---|---|---|---|---|---|---|
| VC-01 | <outcome> | <object> | <client, data, auth> | <observable> | <ABAP Unit / SMOKE / ...> | <tool, read-only or write> | <path> | NOT_RUN | <manual owner> |

## Rules

- Reapproval is required when an acceptance outcome or the verification authority materially
  changes. Never weaken a pass criterion to make a check pass.
- Every `FAIL` records its root cause and a bounded alternate method in `repairs.jsonl`.
- A final report lists each `VC` id with current SAP evidence, timestamp, SID/client and limits.
- Service publication stays `MANUAL` or `NOT_APPLICABLE` unless separately authorized.
