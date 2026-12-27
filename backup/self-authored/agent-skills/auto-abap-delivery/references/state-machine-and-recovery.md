# State machine and recovery

Top-level: `DRAFT -> AWAITING_APPROVAL -> QUEUED -> STARTING -> RUNNING -> VERIFYING_FINAL -> READY_FOR_UAT`.
Exceptional: `BLOCKED`, `PAUSING -> PAUSED`, `RECOVERING`, `FAILED_SAFE`, `CANCELLED`, `SUPERSEDED`.

RUNNING substates: DISCOVERING, ANALYZING_IMPACT, PLANNING_TEAM, DESIGNING_TESTS, IMPLEMENTING_SLICE, ACTIVATING, TESTING_FOCUSED, DIAGNOSING, REPAIRING, TESTING_REGRESSION, RUNNING_ATC, AUDITING, DOCUMENTING, BUILDING_UAT_PACK.

`DIAGNOSING` runs before every `REPAIRING`. It records one append-only row in `repairs.jsonl` in the run folder (`attempt`, slice id, object, error `signature`, `hypothesis`, evidence used, classification `proven|empirical|unresolved`, outcome `confirmed|falsified`). The signature is the check name plus the first stable line of its message. A repair of the same signature twice requires a new hypothesis backed by new evidence; an identical hypothesis is never retried.

Persist transition actor/reason/time, command ID, spec revision, before/after hashes, evidence IDs, and lease fencing token. Accept side effects only with active lease, matching token, correct SID/client, matching hashes, allowed object/action, valid TR/lock, and no blocking decision.

After restart: acquire new fencing token; load append-only logs; rediscover tools/identity; identify in-flight command; reconcile source, active/inactive version, lock, TR and evidence against SAP; classify replay safety; persist recovery report; resume only from a legal state.

Replay: reads/tests without side effects may repeat. Source write requires hash reconciliation. Activation requires active/inactive reconciliation. External sends, postings, commit/mass updates never replay without idempotency proof and are normally outside this skill.


## Checkpoint integrity

After a context compaction, an agent restart, or a resumed session, compare the checkpoint with the
run state before any write: spec revision and hash, approval package and envelope, target SID and
client, object set, current slice, verification contract, repair budget and stop conditions. Any
mismatch blocks SAP writes and returns the run to `RECOVERING`, recovered from the append-only logs
and a SAP readback, never from a summary or from memory. A checkpoint field that cannot be read is a
mismatch, not a blank.

## Review states
Add `REVIEW_PENDING`, `REVIEWING`, and `RECONFIGURING`. Review approvals are revisioned evidence snapshots and become stale when source, dependency, spec, target, profile, or evidence changes. Recovery must restore open reviews and revalidate their snapshot before applying an answer.

## Additional states

Add `RUNNING.REPOSITORY_RECONCILIATION`, `RUNNING.BUILDING_POST_RUN_EVIDENCE`,
`RUNNING.REPAIRING_EVIDENCE`, and `REVIEWER_REQUIRED`. Enter reconciliation on timeout, `409`,
`500`, or an ambiguous create/edit/activation response; it uses read-only repository checks and
never replays an uncertain create. Evidence generation uses a frozen source and object inventory.
If a required reviewer is unavailable, transition to `REVIEWER_REQUIRED` rather than continuing
unattended.
