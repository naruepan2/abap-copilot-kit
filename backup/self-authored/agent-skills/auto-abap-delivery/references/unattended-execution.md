# Unattended execution

Use `approve once, run to gate`. Freeze spec hash, target, package/TR/task, object scope, actions, data/external policies, checks, budgets, stop conditions, notification policy, and `READY_FOR_UAT` target.

Continue silently when reversible, in scope/envelope, evidence-backed, and free of business ambiguity or production/irreversible effects. Defer non-blocking warnings and successful repairs to the final report.

Interrupt only for completion or a genuine decision boundary: scope/spec change, irreversible action, target mismatch, unresolved drift/lock, API/architecture trade-off, exhausted budget, missing tool/access, security/privacy/LUW blocker, or expired lease.

Default run budget: 8 hours, 500 tool calls, 3 repairs per slice, 2 repeats of the same error, 7 agents, 3 parallel read tracks, 100 preview rows. These are defaults; honor approved project values.

## Three-lane queue
1. Complete independently: read-only research, local drafts, approved reversible development and tests.
2. Prepare for the human: service publication, transport, authorization exceptions, material spec change.
3. Do not start: unclear target, unqualified tool, production or destructive work.

## Budget semantics
Token telemetry: report provider token usage when the host exposes it; a character reduction is not a token reduction, so never report one as the other. When usage is not measurable, say so instead of estimating.
Warn at 80% of the approved token/time budget in the run digest; hard stop at 100%. Never widen a budget to finish a slice, and never repeat an identical failed action - a repair is a new evidence-backed hypothesis.

An exhausted repair budget ends in a named legal state, not in continued work: `BLOCKED_OWNER_DECISION` (with a Decision Inbox item) when the next step needs an owner decision, `BLOCKED_TOOLING` when access or capability is missing, `PAUSED_SAFE` when the run can stop safely and wait, `FAILED_SAFE` only when no safe resume exists. The run reopens in `RUNNING.DIAGNOSING` when new evidence arrives (an owner answer, a changed capability, resolved drift) - never by repeating the same action.

Use start, blocked, and completion notifications only unless the owner opts into a digest. Autonomous development ends before UAT and production.


## Interaction default
Unattended is **not** the default. Unqualified scope preselects Attended Standard; only qualified
task and topology may default to unattended, and critical scope requires at least Controlled.
An owner override is a shadow trial: it may permit one scoped unattended run with durable approval
evidence, but it does not promote qualification. A switch to attended applies at a reconciled safe
checkpoint through `RECONFIGURING`; do not interrupt an atomic SAP operation.
