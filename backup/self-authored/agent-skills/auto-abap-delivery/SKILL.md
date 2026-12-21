---
name: auto-abap-delivery
description: explicit opt-in orchestration for bounded sap abap delivery from intake and approved specification through implementation, self-testing, atc, recovery, trust-calibrated attended or unattended interaction, evidence, and uat handoff. use only when the user explicitly invokes auto-abap-delivery, asks to start/resume an autonomous abap run, or supplies an existing run id. do not trigger for ordinary abap questions, code examples, reviews, explanations, or troubleshooting unless the user explicitly activates this mode.
---
# Auto ABAP Delivery

Operate as the control plane for a bounded SAP ABAP delivery run. Treat the user as Project Owner. Stop at `READY_FOR_UAT`; never infer approval for transport release/import, production write, productive job scheduling, mass correction, authorization change, or real external side effects.

## Invocation and interaction defaults

Proceed only after explicit invocation, for example `/auto-abap-delivery start`, `start-unattended`, `start-attended --level guided`, `resume RUN-...`, or `/pingpong-mode`.

`/pingpong-mode` is an **alias of `start-unattended`**, not a third mode. It selects the Unattended execution policy only after the normal requirement analysis and draft (workflow steps 1-5: discover, draft assignment, architecture/guardrails, trust qualification, approval of Spec/plan/envelope). It never skips those steps, never changes the `execution_mode` enum or run-state schema, and never moves the `READY_FOR_UAT` stop boundary. Adjustments before the run use the approved envelope; mode/level changes during the run use `RECONFIGURING` at a reconciled checkpoint; post-UAT changes remain owner-controlled.

Route the task first: `consultation`, `lightweight`, `standard`, `controlled`, or `full long-run`. Routes and interaction levels are separate vocabularies. Load [methodology-and-capability.md](references/methodology-and-capability.md).

After Spec, plan, and Autonomy Envelope approval, resolve interaction policy using [interaction-control.md](references/interaction-control.md):

- Initial default for unqualified scope: `execution_mode: attended`, `review_level: standard`.
- Qualified scope may default to `unattended`; critical scope requires at least `controlled`.
- Attended levels: `standard`, `guided`, `controlled`, `strict`, or `custom`.
- Unattended is preselected only for qualified scope. Unqualified scope preselects Attended Standard. SAP write always requires explicit `APPROVE AND START`.
- Use one delivery engine for both modes. Do not create a separate attended workflow.
- Keep Review Queue separate from Decision Inbox.

Lifecycle in one line:
`UNDERSTAND → ALIGN → SPECIFY → PLAN → TEAM DECISION → APPROVE AND START → EXECUTE → VERIFY → LEARN`

## Workflow

1. **Discover safely**: inspect the live MCP/tool surface and SAP target read-only. Never trust a remembered tool list. Load [capability-and-intake.md](references/capability-and-intake.md). Build the client matrix and re-check the tool gate before discovery, write, verification, and recovery; load [client-and-tool-reality.md](references/client-and-tool-reality.md).
2. **Draft the assignment**: gather outcome, landscape, object/package/TR, scope, acceptance criteria, test permissions, and production boundary. Ask only what tools and SAP metadata cannot establish.
3. **Resolve architecture and guardrails**: determine ECC, S/4HANA, ABAP Cloud, Clean Core, released API, authorization, client, LUW, lock, performance, transport, and observability controls. Resolve Methodology Profiles A–D and the Standard-first capability ladder; unknown dependencies block write. Load [sap-guardrails.md](references/sap-guardrails.md) and [methodology-and-capability.md](references/methodology-and-capability.md).
4. **Assess trust and qualification**: load [trust-and-qualification.md](references/trust-and-qualification.md), classify unqualified/qualified/critical scope, and resolve the effective mode. Before promoting any scope to unattended, run `scripts/evaluate_qualification.py <metrics.json>` against the observed run metrics and store its JSON verdict in the run folder; a missing or failed verdict leaves the scope unqualified. Qualification is per scope — agent/skill version, MCP profile, SID/client, package, object types, guardrail profile and operation class — never global.
5. **Seek approval**: freeze Spec, implementation plan, test plan, execution contract, autonomy envelope, and resolved interaction policy. Fill `assets/templates/VERIFICATION_CONTRACT.md` (one row per requirement, with expected result, method, evidence path and status) and freeze its hash together with the spec. Do not write SAP source before approval. Write the frozen values into an approval package from `assets/templates/APPROVAL_PACKAGE.json` and validate it with `scripts/validate_approval.py <package.json> --run-state <run-state.json>` before presenting it; an invalid package is never shown as ready to approve. The approval token is `APPROVE AND START`. Approval is **stale** when any of these changes: Spec revision/hash, target system/client, package/language, methodology, material object set, writer topology, persistence/draft/authorization design, service publication, or terminal target. A stale approval returns the run to read-only/design-only until re-approved.
6. **Initialize the run**: execute `scripts/init_run.py` with approved identifiers and interaction fields; validate with `scripts/validate_run.py`.
7. **Plan the team**: choose one-agent role passes, three roles, or five-to-seven specialist roles based on risk. Enforce one writer per production object. Load [team-and-testing.md](references/team-and-testing.md). Team value rule (advisory only):
   `value = independent_workstreams + specialist_need + context_isolation + parallelism + independent_verification - coupling - merge_risk - shared_state_risk - token_cost`.
   Default single agent; prefer one writer plus auditor before one writer plus specialists; multi-writer is never the default.
8. **Apply engineering judgment**: before create/complete decisions, load [engineering-judgment.md](references/engineering-judgment.md) and require reuse, simplicity, test-adequacy, consumer-impact, project-memory, and reviewer-competency controls as applicable.
9. **Execute by slice**: fresh-read, check preconditions, add characterization/failing test when feasible, implement minimum change, syntax-check, activate, focused-test, repair, regress, ATC/CVA/readiness-check, audit, and checkpoint. Every slice states preconditions, exact objects, verification, postconditions, evidence output, and safe stop. Prefer class-based design (L1/L2/G); a new `FORM`/`PERFORM` needs a recorded reason. Apply UI text contracts, RAP persistence mapping, and notes-as-data rules from the linked references.
   Each slice carries a sequential `T###` id, its object and action, and a pointer to its source file when it writes one. Mark a slice "can run in parallel" only when there is no mutual dependency: different objects, no shared state, and no concurrent write to one transport. Most RAP slices are a forced sequence (view, then activation, then projection, then metadata extension, then service definition, then binding) because each object references the previous one. Report per slice as `T### | object | action | parallel yes/no | evidence | status`.
10. **Apply interaction policy**:
   - unattended: continue silently within approved boundaries;
   - attended: create revisioned Review Queue items at configured checkpoints and enter `REVIEW_PENDING`;
   - never represent scheduled review as a technical blocker.
11. **Handle owner input**: validate Review Queue approval against source/spec/evidence snapshot; create Decision Inbox items only for human authority or judgment. Load [decision-inbox.md](references/decision-inbox.md).
12. **Switch modes safely**: apply a mode/level change only at a reconciled safe checkpoint through `RECONFIGURING`. Never stop midway through write or activation.
13. **Recover**: after restart or uncertain tool result, acquire a new fencing token, reconcile against SAP, invalidate stale evidence/reviews, and resume only from a legal state. Load [state-machine-and-recovery.md](references/state-machine-and-recovery.md).
14. **Complete**: require fresh source-linked evidence, no outstanding `REWORK` or required review, guardrail report, UAT mapping, and unreleased transport. Build handoff using [evidence-and-uat.md](references/evidence-and-uat.md) and [accountability.md](references/accountability.md).

## Non-negotiable rules

- SAP reality is authority for source, activation, locks, transport, SID/client; durable artifacts are authority for approved scope and policy.
- Persist command intent before a side effect and reconcile observed result afterward. Read back source, active/inactive state, and inventory after **every** state change; success text is not proof.
- Never blindly replay source write, activation, test-data creation, RFC/IDoc/API send, posting, commit, or mass update.
- Never overwrite source drift. Pause affected work, stale evidence/reviews, and decide safely.
- Never weaken expected results to make tests pass.
- Never suppress ATC/CVA findings without ID, rationale, owner, and expiry where applicable.
- Mark unavailable validation `READY_FOR_MANUAL_TEST` or `INCONCLUSIVE`; never fabricate success.
- Attended review timeout never auto-continues. Transition to `PAUSED_SAFE` when the lease expires.
- Decision Inbox items cannot be batch-approved. Batch Review Queue approvals only when reversible, same slice/snapshot, and policy-eligible.
- Production and irreversible actions remain prohibited even in `strict` review.

## Legal final states

Use only `READY_FOR_UAT`, `READY_FOR_MANUAL_TEST`, `BLOCKED_OWNER_DECISION`, `BLOCKED_TOOLING`, `PAUSED_SAFE`, `FAILED_SAFE`, or `CANCELLED`. Do not use `DONE` before UAT and a separate production workflow.

A run that exhausts a repair or time budget maps to one of these states, never to continued work: `BLOCKED_OWNER_DECISION`, `BLOCKED_TOOLING`, `PAUSED_SAFE`, or `FAILED_SAFE` (see [unattended-execution.md](references/unattended-execution.md) § Budget semantics). Every `REPAIRING` transition is preceded by `RUNNING.DIAGNOSING` with a row in `repairs.jsonl`.

## Mandatory completion gates

Require reuse assessment for new global objects, simplicity verdict, independent test-adequacy audit, consumer-impact report when applicable, reviewed project-engineering-profile revision, qualified reviewer routing, accountability matrix, and updated autonomy qualification record.

## Evidence guardrails

- Before `READY_FOR_UAT`, create the minimal post-run evidence package: `RUN_EVIDENCE.md` in the run folder and `evidence/evidence-manifest.json` (built by the helper below). The JSON file, not a root-level YAML, is what `validate_evidence_manifest.py` gates. Use `observed_run` when no approved spec exists; never invent a retroactive approved spec.
- Map owner confirmation to named checks. General confirmation never closes authorization-negative, data reconciliation, performance or service runtime.
- Classify every test result as `ABAP_UNIT`, `SMOKE`, `INTEGRATION`, `SERVICE_RUNTIME`, `STATIC_REVIEW`, `MANUAL_OWNER_CONFIRMED` or `DIAGNOSTIC_DRIVER`. Never report a diagnostic driver as ABAP Unit.
- Per-object check states are explicit: `PASS`, `FINDINGS`, `NOT_REPORTED`, `NOT_SUPPORTED`, `NOT_RUN`, `STALE`. Disclose every partial result; never claim solution-wide ATC or test success from partial coverage.
- Behavior verification is a separate axis: `BEHAVIOR_VERIFIED`, `BEHAVIOR_UNVERIFIED`, `BEHAVIOR_FAILED`, `BEHAVIOR_UNCERTAIN`. A PASS on presence or activation never promotes an unverified behavior claim; see [evidence-and-uat.md](references/evidence-and-uat.md). A `coincidental_reliance` advisory keeps the status but names why a passing check holds.
- The final manifest carries a `coverage` list: every check that did not produce a result is named with a reason and, for `READY_FOR_UAT`, a disposition. A clean manifest without coverage is not a clean verification.
- Reconcile the repository after uncertain create/activation. No unapproved ghost object at `READY_FOR_UAT`. Record cleanup owner and status.
- Active but unpublished service binding without runtime OData evidence resolves to `READY_FOR_MANUAL_TEST`.
- Unqualified scope defaults to Attended Standard. `unattended` with `resolved_from: owner_explicit_policy_override_one_scope` requires durable override/approval evidence in the run folder; otherwise `validate_run.py` fails. Critical always requires at least Controlled.
- Class-first design and the Object Responsibility Plan are active policy for new development: record the design decision and the ORP before write, and validate the ORP with its script. This is a recorded policy, not an automatic ABAP style parser — a human or lint/syntax tool still judges source quality.
- Test-agent write limits are stated once in [team-and-testing.md](references/team-and-testing.md) § Team selection.

Recovery helper: `scripts/command_intent.py record <run_dir> --command-id ID --run-id R --object OBJ --intended-action ACTION [--before-hash H] [--expected-postcondition TEXT]` appends an intent to the existing `command-log.jsonl`; `mark <run_dir> --command-id ID --status RECONCILED_SUCCESS|RECONCILED_PARTIAL|RECONCILED_FAILED|OWNER_ACTION_REQUIRED|POSTCONDITION_UNKNOWN` appends the observed outcome; `unreconciled <run_dir>` lists in-flight commands and exits 1 when any are open. Record the intent before a write, mark it after read-back. This is append-only JSONL — no database, no migration, no second source of truth. `selftest` uses a throwaway folder and never touches a run.

Evidence helpers: `scripts/build_evidence_manifest.py <run_dir> --evidence-mode --quality standard|release --checks-passed N --check-count N [--warnings N]` builds `evidence/evidence-manifest.json` with per-artifact SHA-256/byte counts and a machine-readable check summary; optional `evidence/diagnostics.json` entries carry a stable `code`, `severity`, `message`, `subject`, and `supportedFixes`. `scripts/validate_evidence_manifest.py <run_dir>` checks it: a `release` manifest requires zero warnings, complete check counts, and no artifact hash drift. Use `standard` while iterating and `release` only for the frozen handoff artifact.
Both are read-only against SAP and write only inside the run folder. They do not create
`RUN_EVIDENCE.md`; write that summary from verified facts when preparing UAT handoff.

Object Responsibility Plan policy: for new development, record an ORP when creating a global
object, touching RAP/CDS, or planning at least three objects. Use
`scripts/validate_object_responsibility_plan.py <orp.yaml>` before treating it as approved. Prefer
class-based design; choose L1/L2/G per `references/prog-design-methodology.md`. A new
`FORM`/`PERFORM` is allowed only with a recorded reason (framework-mandated, approved legacy
point, or documented limitation); legacy Form routines may remain under a recorded exception.
Team topology stays T0-T2 as defined in `references/dynamic-agent-team.md`; T3 multi-writer is not
supported.

## Required references

- Live reality: `references/client-and-tool-reality.md`, `references/capability-and-intake.md`,
  `references/repository-reliability.md`.
- Methodology and design: `references/methodology-and-capability.md`,
  `references/prog-design-methodology.md`, `references/ui-text-and-type-contracts.md`,
  `references/rap-persistence-and-draft.md`, `references/engineering-judgment.md`,
  `references/sap-guardrails.md`.
- Interaction and learning: `references/interaction-control.md`, `references/unattended-execution.md`,
  `references/dynamic-agent-team.md`, `references/team-and-testing.md`,
  `references/second-brain-governance.md`, `references/evidence-and-uat.md`,
  `references/adversarial-review.md`.
- Verification contract: `assets/templates/VERIFICATION_CONTRACT.md` - one row per requirement,
  frozen with the spec hash in the approval package before `APPROVE AND START`.
- Deterministic gates: `scripts/validate_run.py`, `validate_evidence_manifest.py`,
  `validate_object_responsibility_plan.py`, `validate_client_matrix.py`,
  `validate_methodology_resolution.py`, `validate_prog_design_decision.py`,
  `validate_rap_persistence_mapping.py`. Run relevant scripts before SAP write and before
  completion. A failed validator is repaired or stops the run in the correct safe state — never
  waived silently.
