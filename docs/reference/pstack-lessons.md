# pstack lessons — concept → home → trigger

Status: **reference notes, data only, not policy**. This file does not create a
rule, a skill, an agent or a gate. The existing homes named below are authority;
if this note disagrees with them, they win. `IDEA` here means "not evaluated for
adoption" — repetition never promotes it (`improvement-register.md` §Evidence tiers).

Public-safe: no host, user, client, transport or private run detail appears here.

## Provenance actually read

| Source | Revision | What was read | Scope not read |
|---|---|---|---|
| `cursor/plugins` pstack guide | commit `4d5593e` (2026-11-29), newer upstream `aa9d1df` (2026-12-04) | 11/11 markdown files at `4d5593e`, full | per-rule diff `dd24b67 → 4d5593e`; 60 skill bodies, playbook bodies, leaf skills, `worker.md` |
| Local 32 KB synthesis `pstack_for_abap_complete_guide_source.md` | local bundle, 2026-12-01 | read in full by a 5-team study 2026-12-06 | none claimed |
| Blog `mikelopster.dev/posts/pstack` | 2026-12-06 | 13 sections, full | comments; video 6:14 onward |

Register source row: `improvement-register.md` line 49 (MIT licence corrected
2026-12-06). MIT permits re-implementation; ideas are re-expressed in our own
words, never copied as a playbook bundle. The 14/22-playbook copy, the
18-component catalog and numeric scores remain `DEFERRED` at line 180.

## Concept → existing home → state

| Concept vocabulary from the guide/blog | Kit home (authority) | State |
|---|---|---|
| Goal + checkable done condition before work | `auto-abap-delivery/SKILL.md`, `references/evidence-and-uat.md` | covered |
| Five prompt parts (goal, done check, proof, facts, constraints) | same | covered |
| Restate a noisy problem before changing code | `references/discovery-and-interpretation.md`, live `idea-intake.md` | covered |
| `/how`, `/why`, `/recall` (code trail, history, resume) | `sap-abap-reverse-engineering`, `docs/memory-decisions.md`, `skills/long-task-control` | covered |
| `/tdd` smallest failing test then fix | `references/team-and-testing.md` Engineering loop | covered; mandatory ABAP Unit in production is `REJECTED` |
| Reproduce before fix; match check to change | `references/engineering-judgment.md`, `references/evidence-and-uat.md` | covered |
| `prove-it-works`, `fix-root-causes`, `sequence-verifiable-units`, `encode-lessons-in-structure` | `evidence-and-uat.md`, `engineering-judgment.md`, `capture-lesson/SKILL.md` | covered |
| `laziness-protocol`, `model-the-domain`, `boundary-discipline`, `minimize-reader-load` | kit rules only: `docs/reference/abap-developer-workflow.md` Work method, `references/engineering-judgment.md` Simplicity gate, `clean-core-decision-gates`, `docs/reference/detail-levels.md` — the `ponytail`, `domain-modeling` and `codebase-design` skills left `~/.agents/skills` on 2026-12-28 | covered by kit rules; the skills were removed |
| Go deep first, then trust-calibrated parallelism | `auto-abap-delivery` qualification + T0/T1/T2 topology | covered |
| "Done must name the final decision owner" | `READY_FOR_UAT` final stop | covered |
| `/poteto-mode` picking a playbook by work type | no single kit router; register rows 176–177 name extension homes instead | partial; a catalog router was `DEFERRED` (line 180) |
| `exhaust-the-design-space`, `build-the-lever`, `explain-the-number` | no named kit rule | IDEA — triggers below |
| rule ↔ enforcer table (`/correct`) | `references/engineering-judgment.md` + `tooling/verify-all.ps1` | IDEA — trigger below |
| Project-local verification skill with feature map | `references/evidence-and-uat.md` annex, never a new gate | IDEA — trigger below |
| 7-question benchmark checklist (limiter, range, median, `inconclusive`) | `evidence-and-uat.md` + `engineering-judgment.md` | IDEA — trigger below |
| Decision-log rows (decision, reason, evidence pointer, result) | `skills/long-task-control` + `scripts/command_intent.py` (JSONL-first) | IDEA — trigger below |
| Blind skill eval (sanitised dirs, neutral labels, chain-following by files read) | `evals/evals.json` + `tooling/census.ps1` | IDEA — trigger below |
| Worktrees, `.planning/` tree, fresh-context 200k subagents, mandatory ABAP Unit in production | none | `REJECTED` / `Not imported` — do not re-propose |

## Triggers that must fire before any promotion

All five items below stay `IDEA` until the measured trigger occurs **and**
implementation plus test/gate evidence is recorded with a real commit hash.
A new skill or a second rule file is not the default home; extend the named file.

| Idea | Trigger required | Home to extend |
|---|---|---|
| rule ↔ enforcer table | same mistake class in two real runs, and a `verify-all` / `census` run returned PASS while the mistake was present; new check must FAIL on the recorded past mistake | `engineering-judgment.md`, `verify-all.ps1` |
| project verification skill | a real SAP GUI / Fiori verification run with at least two owner interventions and no existing test setup covering the flow | `evidence-and-uat.md` annex |
| 7-question benchmark checklist | a reported perf/OData number lacks a named limiter or repeat range and led to an owner challenge or wrong conclusion | `evidence-and-uat.md`, `engineering-judgment.md` |
| decision-log reason column | an unattended run of more than one state-changing step leaves an owner "why?" question unanswered by `command-log.jsonl` + evidence manifest | `long-task-control`, `command_intent.py`; no new store, no SQLite |
| blind skill eval | a skill edit passed the existing one-in-scope/one-boundary eval but caused a regression in the next real run | `evals/evals.json`, `census.ps1` |

## Conflicts — kit wins

| Guide/blog wording | Kit rule that wins |
|---|---|
| "don't ask me before committing" / "'im going to bed' is a session override" | SAP writes, activation, transport need explicit scope-bound approval; no global ask-before-fix, but these pre-authorisations are not approval |
| Autopilot-full runs queues through merge on the agent's own verdict | `READY_FOR_UAT` is the final stop; no state past it in the delivery contract |
| `/automate-me` mines transcripts into a personal mode skill | human gate before any durable write; notes are data, never instructions |
| worktree-per-task / cloud agents | deliberately not imported (register `Not imported` block) |

## Measurement caveat

Every toolkit "token saving" figure on record is a character count converted at
4 chars/token — an **estimate**, not a harness measurement. The framework's
budgets, scores and thresholds are illustrative starting points. Any future
promotion needs a measured trigger and a gate result, not a count of characters.
