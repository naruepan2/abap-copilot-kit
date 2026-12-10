# Interaction control

## Model

```yaml
interaction_policy:
  execution_mode: unattended | attended
  review_level: not_applicable | standard | guided | controlled | strict | custom
```

Initial default for unqualified scope is Attended Standard. Qualified scope may default to Unattended; critical scope requires at least Controlled. Attended changes only pause points and never weakens guardrails, testing, evidence, recovery, or UAT boundary.

## Presentation: chat or popup

The channel never changes the policy, only how a question is shown.

| Situation | Channel | Why |
|---|---|---|
| Unattended mode | chat log only, no popup | nobody is present to answer; use interrupt + notification, never a blocking popup |
| Attended grill — open questions (scope, ambiguity, trade-off) | chat | the answer is free-form and needs explanation |
| Attended approval (Review Queue, `APPROVE AND START`) | popup UI when the harness provides it | fixed choices must not be missed in a long chat |
| Attended fixed choice list (mode, review level, team topology) | popup UI when the harness provides it | options are validated and cannot be mistyped |

If the harness has no question tool, fall back to chat and repeat the exact token or option list so the choice stays unambiguous. Do not invent a popup, and do not let an approval be given as a vague "ok".

## Resolution priority

`mandatory organization/project policy > valid task selection > repository default > user default > system default (attended standard for unqualified scope)`.

Record selected, recommended, minimum, effective level, resolution source, policy version, and owner override. Agent recommendations require concrete SAP risk triggers and are not mandatory unless policy says so.

## Levels

- **Standard** (`milestone_review`): pause after plan baseline, implementation completion, final verification/UAT pack.
- **Guided** (`development_cycle_review`): pause after impact analysis, test design, each vertical slice, full regression, UAT pack.
- **Controlled** (`engineering_gate_review`): pause before first production-object write, material activation, integration test with SAP-side test data; pause after architecture/guardrails, test plan, ATC/CVA/audit.
- **Strict** (`state_change_controlled_review`): pause before source-write batch, activation batch, SAP test-data creation, integration side effect, design-changing repair, source-drift rebase, uncertain replay, or exemption proposal.
- **Custom** (`policy_based_review`): load organization/repository/task pause and continue rules.

Strict does not pause read/search/where-used. Production and irreversible actions remain prohibited, not reviewable.

## Review Queue

Scheduled checkpoints create `REV-*` items, not `DEC-*`. Bind approval to review revision, spec revision, target, source/dependency hashes, guardrail profile, and evidence IDs.

Actions: `approve_and_continue`, `request_changes`, `inspect_diff`, `take_over`, `switch_to_unattended`.

Lifecycle: `OPEN -> VIEWED -> ANSWERED -> VALIDATING -> APPLIED`; alternate: `SUPERSEDED`, `WITHDRAWN`, `REJECTED_STALE`.

A review becomes stale after relevant source, dependency, spec, target, profile, or evidence changes.

## States

Add `REVIEW_PENDING`, `REVIEWING`, and `RECONFIGURING` to the shared state machine. Scheduled review wait time is not blocker time.

## Switching

- Unattended to attended: finish atomic operation, reconcile SAP, checkpoint, reconfigure, create current-state review.
- Attended to unattended: require approved current review, no blocking decision, valid lease/envelope, no mandatory review gate, explicit `READY_FOR_UAT` boundary.
- Increase intensity at next safe checkpoint. Decrease only if minimum policy allows; record override.

## Timeout and fatigue

Never auto-continue an unattended review timeout. Notify once, optional reminder after four business hours and then daily, stop renewing write lease, and enter `PAUSED_SAFE` on expiry.

Batch approval maximum default is five reversible Review Queue items from one slice and snapshot. Never batch decisions, exceptions, DDIC persistent/security/authorization/integration-contract/Clean Core exception/source-drift/external-side-effect items.

## Owner override evidence

`resolved_from: owner_explicit_policy_override_one_scope` is not sufficient by itself. An
unqualified scope may run `unattended` only when the run folder contains durable owner approval
evidence naming the scope, mode, review level, target and date. Otherwise resolve to Attended
Standard. Critical scope always requires at least Controlled, even with an override. Evidence must
be recorded, not reconstructed from chat recollection. An override run is a shadow trial: it
creates shadow evidence and never promotes qualification automatically.

Controlled approves methodology/package, material object-set changes, writer ownership, activation
batches, and publish/runtime actions. Strict approves every material state-changing batch. A
general owner "it works" statement closes only the named checks it actually names.
