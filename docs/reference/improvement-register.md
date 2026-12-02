# Improvement register

**Purpose.** One place to record ideas harvested from external systems, what was actually done with
them, and what is still open. An AI asked to "improve the kit" must read this file first so the work
continues from decisions already made instead of re-discovering them.

**Status:** working document, 2026-11-25. This file is the single intake register: it is read
before any kit/agent/skill improvement, as wired in `AGENTS.md` session start. Update the status
cell **in the same commit** as the change that implements or rejects an idea. This file is a
register, not policy: a rule that appears only here is not active. Policy lives in the agent,
skill and gate files named in each row.

**Public-safe:** this file names public repositories, kit paths and generic techniques. It never
names a customer, host, SAP user, client, transport or private run folder.

**Memory decisions have a second, narrower view:** [`../memory-decisions.md`](../memory-decisions.md)
records *why* a memory idea was adopted/rejected/deferred and aligns vocabulary across sources.
This register stays the record of *what was read* and the status of every idea. The model overview
is [`../memory-model.md`](../memory-model.md). Do not maintain two copies of a decision.

## Evidence tiers

| Mark | Meaning |
|---|---|
| `APPLIED` | Implemented in the named policy file; kit commit hash given |
| `APPLIED-UNCOMMITTED` | Implemented in the live file and backup snapshot, but not yet committed |
| `PENDING` | Accepted as worth doing, not implemented |
| `DEFERRED` | Worth keeping with a measurable trigger; not active until that trigger occurs |
| `REJECTED` | Considered and deliberately not adopted; reason recorded |
| `IDEA` | Not yet evaluated; no action implied. `UNVERIFIED` license or an unread source stays here |

These are **idea statuses**, not evidence states (`BEHAVIOR_*`) and not memory-note states
(`status`, `freshness`). Never promote `IDEA` to policy by repetition. Promotion needs an
implementation plus a test or a gate result; `APPLIED (this commit)` is not reproducible and must
be replaced with a hash.

## Sources read

| Source ID | What it is + revision reviewed | License | Read on / last checked | Evidence basis / scope NOT read | Re-read trigger |
|---|---|---|---|---|---|
| V9.3-bundle | Local design bundle: docs, skills, schemas, validators, exercise evidence; version stated as V9.3, no upstream revision | local design, provenance not asserted | 2026-11-22; last checked same | All files read, duplicate hashes checked. NOT read: two ZIPs claimed in README but absent from the extracted bundle | New local bundle or an incident contradicts a rule |
| abap-skills | 17 composable ABAP skills, `likweitan/abap-skills`; upstream commit UNVERIFIED | MIT | 2026-11-22; last checked same | All text files read in full. NOT read as prose: 129 SVG icons and the 4.7 MB `AppList.json` (data assets) | Upstream tag/commit change; version-sensitive claim needed |
| gsd-core | Meta-prompting / spec-driven phase loop; `@opengsd/gsd-core` v1.23.0 (user also writes `open-gsd/gsd-core` — identity UNVERIFIED) | MIT | 2026-11-23; last checked same | README, context-engineering explanation, ADR-22, ADR-1671, `gsd-verifier.md`, temporal-context note. NOT read in full: large test tree (test names only) | Upstream version change |
| openviking | Context database: virtual filesystem, L0/L1/L2, retrieval, session memory; revision UNVERIFIED | **AGPLv3** | 2026-11-23; last checked same | README + concept docs 03/07/08 read in full. NOT read: implementation tree (~6k files). Code must never be copied | Upstream version change; license re-check |
| opencode-mem | Persistent-memory plugin; Turso/libSQL + vectors, markdown vault, capture/hygiene; revision UNVERIFIED | MIT | 2026-11-23; last checked same | README read in full from GitHub. NOT considered: vector/embedding infrastructure | Upstream version change |
| V9.4-design | Local experimental design: 1,080-line master + 58-line traceability addendum + partial benchmark harness | local design, provenance not asserted | 2026-11-23; last checked 2026-11-25 | Both documents read in full; harness and smoke result inspected. NOT built: migrations 002-008, adapters, validators, full test matrix | A measured trigger in `derived-index-design.md` fires |

| ecc | `affaan-m/ECC` (canonical casing; source row from the earlier `affaan-m/ecc` alias), release v2.2.3 (2026-10-01), main `4adeee6`; 72 agents / 328 skills / 99 commands, Memory Vault, instincts, AgentShield | MIT (confirmed in README and LICENSE) | 2026-11-25; last checked same | README fetched in full. NOT read: full agent/skill/hook source trees; no local install performed | New upstream release or an install decision |
| pstack | `cursor/plugins` pstack `poteto-mode` guide + `SKILL.md` + playbook directory (22 playbooks, dir commit `dd24b67`) | **UNVERIFIED** — GitHub API reports `license: null`, no root LICENSE | 2026-11-25; last checked same | Guide, SKILL.md and playbook file list fetched. NOT read: all 22 playbook bodies, leaf principle skills, worker.md | Upstream commit change or a license file appears |
| V2.0-operating-model | Local synthesis "SAP ABAP Classic-to-RAP Agent Operating Model V2.0 Complete" | local design, provenance not asserted | 2026-11-25; last checked same | Full document read. NOT built: §19 schema, §21 test matrix, §22 harness, §27 rollout tree. Upstreams fetched separately above; synthesis fidelity to upstream not line-verified | New local revision or a measured trigger |
| RE-search-bundle | Local bundle at `C:\Users\narue\Desktop\abap-reverse-engineering-search` (8 files: SKILL.md, standalone prompt, 4 references, README, ui_metadata) | local design, **license UNVERIFIED** (no LICENSE file; only README) | 2026-12-01; last checked same | All 8 files read in full. Source of the `LIMITED(n)` dimension and the explicit profile matrix; no code copied — small rules re-expressed into existing RE skill homes | New local revision or an observed trigger |

License consequence: ideas from MIT sources may be re-implemented freely; **do not copy OpenViking
code**. Re-express the idea in our own words, as with the other sources. An `UNVERIFIED` license
keeps the source at `IDEA` with no policy home. Use the Source ID in idea rows; add a source row
only for genuinely new provenance, never for an alias of an existing row. A version change updates
the **same** row's revision/checked fields and only opens a new idea row if the diff changes a rule.

Re-checked 2026-11-25: `JuliusBrussee/caveman` (upstream v4.2.0 / main `47c61be`,
2026-11-24), `DietrichGebert/ponytail` (v5.3.3 / main `ebd8654`, 2026-11-22) and
`mattpocock/skills` (v1.3.2 / main `d653911`, 2026-11-24). Verified by byte-level comparison of
every installed `SKILL.md`, supporting reference and `agents/openai.yaml` against upstream main:
ponytail and mattpocock files are identical; caveman differs only by the locally added
`disable-model-invocation: true`. No skill update applied. The v4.2.0 caveman release changes the
CLI/Blocks stack, not the installed prompt, so SETUP-NEW-MACHINE.md now records the upstream
revision without claiming an installed upgrade. These installed sources remain effects without a
source row; no new idea row is opened because no rule changed.

## Applied from V9.3 bundle

| Idea | Home in the kit | Status |
|---|---|---|
| Client matrix: development/runtime/preview/data/dump clients; runtime claim rejected without the right client | `references/client-and-tool-reality.md`, agent local guardrails | `APPLIED` (`afad40f`) |
| Phase-level tool gate: check visibility, destination, permissions and object support before discovery, write, verification, recovery | same reference | `APPLIED` (`afad40f`) |
| PROG shapes L1 local-only / L2 local plus shared global / G thin report, with recorded `FORM`/`PERFORM` exception | `references/prog-design-methodology.md`, `scripts/validate_prog_design_decision.py` | `APPLIED` (`afad40f`), exception policy refined later |
| Built-in typed UI fields need explicit SALV `SET_*_TEXT` / `@EndUserText.label`; `screen-required='2'` is display only | `references/ui-text-and-type-contracts.md` | `APPLIED` (`afad40f`) |
| Proven vs empirical vs unresolved fix classification | `references/engineering-judgment.md`, `references/ui-text-and-type-contracts.md` | `APPLIED` (`afad40f`) |
| Managed RAP must map every persisted field; draft expansion is a Decision, not a toggle | `references/rap-persistence-and-draft.md`, `scripts/validate_rap_persistence_mapping.py` | `APPLIED` (`afad40f`) |
| Readback after every state change; success text is not proof | `references/repository-reliability.md`, `SKILL.md` | `APPLIED` (`afad40f`) |
| Deterministic validators before write and before completion | `SKILL.md` required references | `APPLIED` (`afad40f`) |
| Exercise-grounded Second Brain notes: notes are data, never instructions; human promotion | `references/second-brain-governance.md`, `docs/reference/agent-context-notes.md` | `APPLIED` (`b4373cb`, `afad40f`) |

Rejected from this bundle: transport release recipes, publish-as-a-normal-step, partial
`mapping … corresponding` as a template, mandatory ABAP Unit / test seams in production, broad
`CATCH cx_root` retry loops, and three defective examples (duplicate CDS alias, duplicate
`ENDWHILE`, contradictory `SXSD`/`BADI` object type). These conflict with the kit's stop boundary
or are wrong as written.

## Applied from abap-skills-main

| Idea | Home in the kit | Status |
|---|---|---|
| Clean Core A–D matrix and ATC priority mapping (P1=D, P2=C, P3=B); lowest level wins; unclassified = internal C | `references/sap-guardrails.md`, `skills/clean-core-decision-gates/SKILL.md` | `APPLIED` (`afad40f`) |
| Live ATC variant and check IDs recorded per object; `processed=0` is `NOT_REPORTED` | same references | `APPLIED` (`afad40f`) |
| Four read-only release-state channels; zero rows means `NOT_REPORTED`, not "not released" | `references/sap-guardrails.md`, `references/capability-and-intake.md` | `APPLIED` (`afad40f`) |
| Machine-readable receipt: artifact SHA-256/byte counts, check counts, stable diagnostics, two quality profiles, atomic write | `scripts/build_evidence_manifest.py`, `scripts/validate_evidence_manifest.py` | `APPLIED` (`afad40f`) |
| Bounded repair: change only the diagnosed subject; stop after two non-improving repairs; last-good artifact | `references/engineering-judgment.md` | `APPLIED` (`afad40f`) |
| RAP admin fields distinct (`LocalLastChangedAt` ETag vs `LastChangedAt` total ETag); late save is point of no return | `references/rap-persistence-and-draft.md` | `APPLIED` (`afad40f`) |
| Annotation mistakes, facet labels, negative authorization at binding/IAM layer | `references/ui-text-and-type-contracts.md`, `references/evidence-and-uat.md` | `APPLIED` (`afad40f`) |
| Test-double vocabulary and prohibition on permanent test drivers | `references/team-and-testing.md` | `APPLIED` (`afad40f`) |
| Skill evals: one in-scope and one boundary case per skill | `evals/evals.json` for `auto-abap-delivery`; census reason in `tooling/census.ps1` | `APPLIED` (`afad40f`) |

## Applied from GSD Core

| Idea | Home in the kit | Status |
|---|---|---|
| Behavior verification as a separate axis from check states: `BEHAVIOR_VERIFIED`, `BEHAVIOR_UNVERIFIED`, `BEHAVIOR_FAILED`, `BEHAVIOR_UNCERTAIN` | `references/evidence-and-uat.md`, `scripts/validate_evidence_manifest.py` | `APPLIED` (`182c976`) |
| `coincidental_reliance` advisory with three details (`undeclared-precondition`, `incidental-ordering`, `fixture-only`); advisory only, no score change | same files | `APPLIED` (`182c976`) |
| Verification coverage block: every check that did not produce a result is named with status, reason and disposition; `READY_FOR_UAT` requires dispositions | `scripts/build_evidence_manifest.py`, `scripts/validate_evidence_manifest.py`, `SKILL.md` | `APPLIED` (`182c976`) |
| Agent upgrade: no pinned `tools:` list, reasoning effort preference, restricted subagents, handoffs, deterministic `PreToolUse` gate | `~/.copilot/agents/abap-auto-delivery-by-pongg.agent.md`, `tooling/aad_write_gate.py` | `APPLIED` (`02c2b57`) |
| README rewritten to match current structure (two agents, inline gate, profile-scoped MCP config) | `README.md` | `APPLIED` (`02c2b57`) |

GSD mechanisms deliberately **not** imported: fresh-context 200k subagents, worktrees, phase loop,
`.planning/` state tree, per-runtime hook matrix, byte-cap ratchet. Scale mismatch. GSD's rejection
of a separate `HANDOFF.json` supports our choice of a written handoff in `long-task-control` and
reviewed notes in `agent-context/`.

## Open ideas from OpenViking

| Idea | Kit analogue | Status | Why / next step |
|---|---|---|---|
| Freshness metadata on notes: `source_revision`/`reviewed_source_revision`, pack marks a note `STALE` if source changed after review | `templates/agent-context-note.md`, `docs/reference/agent-context-notes.md`, `tooling/context-pack.ps1` | `APPLIED` (`9f95178`) | `agent_context: true` used to mean "reviewed once", not "still current". Pack now reports `CURRENT`/`UNDATED`/`STALE`, warns, and places stale notes last. No embedding or VLM needed. |
| L0/L1/L2 progressive disclosure: one-sentence abstract in note, pack loads abstracts by default and full bodies with `-Full` | `tooling/context-pack.ps1` | `PENDING` (defer) | Pack is only ~540 tokens in the measured fixture. Add complexity only when notes actually grow. |
| Scoped `find` vs context-aware `search` at note level | `context-pack.ps1 -Project -AppliesTo` | `PENDING` (defer) | Folder scoping already exists; a `-Query` filter over abstracts can come later without LLM intent analysis. |

Not imported: `viking://` virtual filesystem, vectors, VLM, session→memory LLM extraction, Studio UI.
AGPLv3 plus scale mismatch.

## Ideas from opencode-mem (long-term memory without vectors)

All rows are `PENDING` until a separate decision implements them. The capture pipeline, user-profile
learning, Turso/libSQL, embeddings, dreaming and web UI are out of scope.

| Idea | Kit analogue | Status | Why / next step |
|---|---|---|---|
| Distinguish memory from AGENTS.md and Skills; capture is not authority; summaries must separate plans, attempts, failures, observed results and unverified claims | `docs/memory-decisions.md`, `skills/capture-lesson/SKILL.md`, behavior axis in evidence manifest | `APPLIED` (`9f95178`) | Already aligned; `memory-decisions.md` now records the fifth source that agrees. No behavior change. |
| Capture provenance on each note: which session/run produced it and when (`captured_at`, `source_run`) | `templates/agent-context-note.md`, `docs/reference/agent-context-notes.md` | `PENDING` | Makes the new freshness pair meaningful (which run reviewed which source revision). Fits `Seen`/`Last confirmed` in capture-lesson. |
| Redact credential shapes at the write boundary, before a lesson/memory is persisted; `<private>` regions fail closed | `skills/capture-lesson/SKILL.md`, delivery `references/second-brain-governance.md` | `APPLIED` (`9f95178`) | Closes a pre-write gap; gates were detective only. Best-effort, never a full secret scrub claim. |
| Tool evidence in a note is bounded and partial: state omissions; a model summary is not a verifier | `skills/capture-lesson/SKILL.md`, behavior/coverage axes | `APPLIED` (`9f95178`) | `capture-lesson` now says evidence is a sample and omissions must be stated. Complements `coincidental_reliance`. |
| Hygiene vocabulary: `pinned` notes never auto-edited, `status: deprecated` names `superseded_by`, soft-delete recoverable, imports reject newer `schemaVersion` rather than guessing | `references/second-brain-governance.md`, note frontmatter | `PENDING` (lower priority) | Human promotion already exists; add vocabulary only when contradictions actually appear. Do not copy the background LLM consolidation. |
| Pending-draft digest: `-Pending` on `tooling/context-pack.ps1` prints up to five inbox drafts by metadata only and never loads a draft body or promotes it | `tooling/context-pack.ps1`, `docs/reference/agent-context-notes.md` | `APPLIED` (`3a03485`) | Observed trigger: the default pack skipped `inbox` at line 22 with no digest, so a draft the owner forgot became invisible to later sessions. Dry-run with one synthetic draft showed metadata only (`confidence=low`, `source=DRYRUN-SESSION`) and `marker_in_pack=False`; no real inbox existed before or after. Auto-capture, auto-promote, profile learning and dreaming remain rejected. Hash added in the follow-up commit because a commit must exist before the register can name it. |

Not imported: local vector search, Turso shards, auto-capture on idle, profile learning, dreaming
consolidation via LLM, web UI, API tokens. Scale and the user's explicit no-vector decision.

## Reviewed from V9.4 Embedded SQL Memory Layer (2026-11-23)

Five read-only analysis teams (idea, memory, delivery, safety, scale) reviewed the design. Verdict:
**keep experimental, revise rather than redesign.** Most of its ideas are existing kit rules in SQL
form; its 8 migrations, 76 tests and 1M-row benchmark profiles are sized for a multi-user platform,
while this kit has one writer, two program records and no agent-context notes. Full decision
rationale is in [`../memory-decisions.md`](../memory-decisions.md).

| Idea | Status | Why / next step |
|---|---|---|
| Unreconciled command-intent ledger (`command_id`, status enum, partial index) for restart recovery | `APPLIED` (`462af99`) — JSONL-first | Genuinely new: after a crash we could not tell "action sent, outcome unknown" from "never sent". `scripts/command_intent.py` appends intent/status events to the existing `command-log.jsonl`, lists open commands with a fail-closed detector, and is exercised by verify-all §5e. No DB, migration or FTS. SQL remains deferred until the query is too slow. |
| SQLite as authoritative run state, `.abap-agent/memory.db` at project root | `DEFERRED` | Only a store form, not new semantics. Requires a Markdown↔index divergence detector, fail-closed rebuild and a fenced single writer first. Recorded scale trigger: a real recovery failure or measured query cost, not the design's SLO table. |
| `knowledge_notes` table as an index of reviewed notes | `DEFERRED` | Would create a second source of truth for `agent_context`, freshness and `instructional_authority`; `context-pack.ps1` parses frontmatter fresh and has nothing to diverge today. Revisit only when a real note corpus exists and divergence detection is implemented. |
| Numeric retrieval budgets (200/50/12 notes, 120 KB) and FTS5 ranking | `DEFERRED` | ~220× the measured ~540-token pack; same reason L0/L1/L2 was deferred. FTS only after the design's own trigger (>5,000 notes or 25,000 chunks). |
| Schema-enforced `instructional_authority = 0` SQL CHECK | `DEFERRED` | Redundant while Markdown is canonical and `context-pack.ps1` skips such notes. Keep as an invariant only if a DB becomes a retrieval source. |
| Evidence metadata fields `source_hash`, `spec_hash`, `tool_profile_hash`, `expires_at` | `DEFERRED` | Evidence manifest 1.1 already has per-artifact SHA-256, behavior/coverage axes and freshness prose. Add fields only after a freshness incident. |
| Python writer + Node read-only dual adapter, migration checksum chain, 76-test matrix, 1M-row benchmark profiles | `DEFERRED` | Scale mismatch and unmet prerequisites: the local harness has 1 SQL file, 8 tables and one smoke run; its config uses 2 warmups/5 iterations against a required ≥5/≥30. |
| Future PostgreSQL + pgvector "shared team platform" | `REJECTED` (reconfirmed) | Reopens the decision already closed by the explicit no-vector and no-multi-writer policy; multi-writer is `PENDING / not qualified` in the register. |
| Commit "sanitized evidence summaries" containing `system_id`, client, `file_path`, hashes | `REJECTED` | Would commit exactly the identifier join that §9c of `verify-all.ps1` exists to prevent. Only schema DDL with placeholders and synthetic benchmark config may be tracked. |
| `OWNER_ACTION_REQUIRED` as a blocking status, or owner approval for migrations during a run | `DEFERRED` with constraint | If ever implemented, define it as a terminal handoff for a genuine decision boundary only, and restrict migrations to initialization. A mid-run gate would break Unattended's "approve once, run to gate" contract. The separate approval-card design stays `IDEA` and is not imported here. |

## Reviewed from the V2.0 operating model (2026-11-25)

Three read-only teams compared the local V2.0 synthesis with the toolkit; the three upstream URLs were
then fetched (ECC and pstack rows above carry the verified identity). Verdict: most V2.0 components
are existing kit rules under different names. Keep the small SAP-specific delta, do not scaffold the
catalog. Full comparison and rationale are in [`../memory-decisions.md`](../memory-decisions.md).

| Idea | Status | Why / next step |
|---|---|---|
| Classic-to-RAP option comparison with weighted scorecard and veto constraints (`V2.0` §8.1-8.3) | `IDEA` | Genuinely new: our Methodology Profiles A-D classify current/language target, not Preserve / Refactor / Facade / Unmanaged / Managed / Retire. If adopted, extend `references/methodology-and-capability.md` and `validate_methodology_resolution.py`; no new file. Trigger: a real fork where A-D cannot decide. |
| Classic verification profile: selection screen, SALV/ALV, spool, background, update task, locks (`V2.0` §15.2) | `IDEA` | Our verification strengths are RAP-side. Add as an annex in `references/evidence-and-uat.md`, never as a new gate. Trigger: a Classic maintenance task needing explicit verification evidence. |
| Four-way capability grade: Native / Connected Tool / Instruction Only / Unavailable (`V2.0` §7.2) | `IDEA` | ECC's README uses "instruction-only" for Copilot Chat, so the distinction has precedent. Extend `references/capability-and-intake.md` "Live discovery" so simulated validation cannot masquerade as a connected call. |
| `/pingpong-mode` as an alias of `start-unattended`, selected only after requirement analysis and scope draft, with `READY_FOR_UAT` unchanged | `APPLIED` (`0a4f6e7`) | Trigger alias only. Workflow steps 1-5, the `execution_mode` enum, run-state schema, validator, evidence manifest and UAT stop are unchanged. Acceptance checked: identical run-state key set, no alias field, `validate_run.py` passes on the unmodified validator, scripts hash unchanged. Adjustments use the approved envelope, `RECONFIGURING`, or owner post-UAT review. |
| Not imported: 18-component catalog, 17-entity SQLite schema, 14/22-playbook copy, 15-test matrix, 10-metric harness, 6-phase rollout tree, numeric E1-E7 confidence scores | `DEFERRED` | Scale mismatch like V9.4; preflight, gates, inbox, recovery, learning and one-home rules already have homes. SQLite and multi-writer decisions stay deferred/rejected until overridden with measured evidence. |

| RE preflight: separate Q1 presentation from Q1b document set, always ask document set, friendly labels, allow freeform for Q3/Q6, HTML-only ships one file | `PARTIAL: APPLIED (5c03481, f8ba260) + APPLIED-UNCOMMITTED (RE agent routing outside repo)` | Rule home: `compact-preflight.md` Q1/Q1b/Q3/Q5/Q6 + `output-packaging.md` + `SKILL.md` + RE agent routing (skill/agent outside repo). Owner corrections 2026-11-26: (1) silent `TS_ONLY` from a request that never mentioned a PRD — document set must always be asked; (2) Q1 presentation-only with friendly labels, enum unchanged; (3) Q3/Q6 typed answers; (4) selecting `HTML` for an `EN+TH` run shipped `.md` build sources beside the HTML and the HTML lost `langToggle`/TOC/SVG — fixed: HTML is the sole deliverable, build sources go to `_build/`, canonical sample shell required. The kit-owned copies were committed in 5c03481/f8ba260; the installed `~/.agents` copy is a deployment target, not a second rule home. |
| RE delivery hardening: static SVG Mermaid in HTML with per-panel id, PowerShell 5.1 BOM check, localhost render evidence, wildcard discovery for ID-like roots, companion classes for generated CDS/AMDP, resolve Q1 before analysis, harness failures treated as `NOT_COLLECTED`, canonical shell requires navToggle/scrim/sidebar state plus real click test | `PARTIAL: APPLIED (5c03481, f8ba260, b3e7af2, cec8772) + APPLIED-UNCOMMITTED (final-acceptance-review.md outside repo)` | Rule home: `output-packaging.md`, `final-acceptance-review.md`, `discovery-and-interpretation.md`, `object-type-strategies.md`, `thai-output-rules.md` + RE agent routing (skill/agent outside repo). Owner approved "แก้ได้เลย" 2026-11-26 after a private RE run exposed 10 delivery defects; an 11th (missing hamburger + `side is not defined` runtime error found only by clicking) was recorded and folded into the same two reference files the same day. Full evidence and mapping live in the gitignored RE run lessons note §5 (path withheld; public-safe summary only). Checked: 9 expected markers plus navToggle/sidebar/hamburger markers present, CJK drift 0 in edited files, templates/schema/SAP untouched. 2026-12-02: six installed-vs-repo drift files resolved with repo as authority; the companion-class rule was promoted from the installed skill and committed in cec8772. |

| RE preflight: companion class source depth tied to Q2 intensity (signatures / critical-path method bodies / all readable method bodies) plus method-level acceptance gate; no separate permanent question | `PARTIAL: APPLIED (5c03481, b7dafe0, cec8772) + APPLIED-UNCOMMITTED (final-acceptance-review.md outside repo)` | Rule home: `compact-preflight.md` Q2, `document-detail-level.md`, `object-type-strategies.md`, `final-acceptance-review.md` (skill outside repo). Trigger: a private RE run needed two owner prompts to reach method-level class detail; root cause was an unspecified floor and no acceptance gate, not a missing question. Owner approved "บันทึกผล และขยาย 1-4 ได้" 2026-11-26. Default `COMPREHENSIVE` = signatures plus method bodies for classes in the diagram/call chain with line evidence; signature-only classes are `INTERPRETATION` at behavior level. Full design options and evidence live in the gitignored RE run lessons note §6 (path withheld; public-safe summary only). Checked: four target markers present, CJK drift 0, no Q7 added, templates/schema untouched. 2026-12-02: `object-type-strategies.md` companion rule promoted from the installed skill into the repo and committed in cec8772; installed copies synced. |
| RE HTML responsive contract: one breakpoint value shared by CSS and JS, full-width sweep test, complete canonical shell button set, per-panel SVG ids, scroll restoration, CSSOM validation and Mermaid label-clipping gate | `PARTIAL: APPLIED (5c03481, f8ba260, b3e7af2, cec8772) + APPLIED-UNCOMMITTED (clippedLabelCount gate in final-acceptance-review.md)` | Observed in two private RE runs: missing theme/export/print, CSS/JS breakpoint mismatch, duplicate SVG ids, dropped CSS declarations, restored scroll hiding the title, and clipped Mermaid node labels (`white-space:break-spaces; max-width:200px` inside a 24px `foreignObject` truncating long object names). Owner approved C (2026-11-26) and A (2026-11-27) in sequence. Rule home: `output-packaging.md`, `final-acceptance-review.md`, `thai-output-rules.md`, sample HTML + RE agent (skill/agent outside repo). Includes no-hard-coded-approval-state, final-rebuild language check, and `clippedLabelCount=0` presentation gate. The kit-owned HTML rules were committed in 5c03481/f8ba260/b3e7af2; the `clippedLabelCount` assertion remains in the installed skill outside the repo. 2026-12-02: canonical sample's static-SVG comment and scroll-restoration block promoted into the repo in cec8772; all six drift files resolved with repo as authority. |

| RE HTML: `## 4. Technical Architecture` shipped with a layer table but no architecture diagram, and Appendix G then justified the omission as "by design" | `APPLIED (57c358a)` | Observed 2026-12-01 in a private RE run (TS+PRD, four HTML panels): the validator returned PASS and the browser checks passed, yet Section 4 carried no `flowchart` even though the analysed object graph had well over four interacting components (UI app → service binding → projection → behavior → processing class → BDC adapter → two classic transactions). Root cause was not a missing rule but three enforcement defects, now fixed: (1) `technical-specification-contract.md` kept an unverifiable escape hatch ("omit diagrams when they add no value") that silently overrode the >4-component trigger — replaced by two testable exemptions plus a required component count; (2) the same file folded the trigger into "choose the smallest presentation", so a table always won and no counting method existed — the trigger is now a stated requirement with an explicit counting rule (interacting components, not layers); (3) `final-acceptance-review.md` Pass C only checked that an existing Mermaid block was rendered, so zero blocks passed trivially — now a diagram-coverage gate with `diagram_coverage`, `diagram_count` and `max_component_count`, where a zero diagram count over four components reopens the gap; (4) the canonical template's Appendix G placeholder required no decision record — now requires diagram IDs or `NO_DIAGRAM` with count and exemption. Rule home: `references/technical-specification-contract.md`, `references/final-acceptance-review.md`, `templates/technical-specification.md` (all three synced to both loader roots; not yet committed). Enabler verified this session: `@mermaid-js/mermaid-cli` is unusable here (puppeteer network error) but a local `mermaid` 11.17.2 install rendered static SVG via `_build/render.html` + a save endpoint, which is the pattern the run now uses. |

| RE `MAXIMUM` intensity carried no cost warning, so the option read like a free "deeper" setting while it silently multiplies runtime and token use | `APPLIED (57c358a)` | Owner request 2026-12-01 after an attended TS+PRD run: `MAXIMUM` recurses into readable standard wrapper chains until each path reaches a verified terminal, so source reads, tool round-trips and document size grow several-fold over `COMPREHENSIVE`, and a wide standard VDM/framework graph can exhaust the context window before the last path closes — producing a partial result plus a resume point rather than a completed run. Fixed in four places so the warning reaches the owner at decision time and is not just documentation: (1) `compact-preflight.md` Q2 item 3 now carries a **Cost warning — state this to the owner when offering the option** block (long runtime, many tool calls, large token/context use, possible partial result, wave checkpoints required); (2) `document-detail-level.md` adds the `MAXIMUM` cost-warning note and states that `COMPREHENSIVE` already completes a custom application, so a bounded deep run is `CUSTOM` with a budget, not `MAXIMUM` with an early stop; (3) `SKILL.md` preflight step 2 requires the warning when the option is offered, and the load map now triggers `scalable-analysis.md` whenever the intensity is `MAXIMUM`; (4) `templates/technical-specification.md` Document Control requires the owner's cost acknowledgement next to `intensity_requested`. All four files synced to both loader roots (`~/.agents/skills`, `~/.copilot/skills`) with matching hashes; template kit validator PASS. Not yet committed. |

| Token/context reduction: always-on user memory carried the same rule in several places, and delivered artifacts were re-read in full by the model merely to check structure | `APPLIED (57c358a)` | Owner approved a major refactor 2026-12-01 with read-only teams and divided responsibilities. Measured baseline before change: 197 memory lines / 13,821 chars; after: 172 lines / 11,707 chars (25 lines and 2,114 chars removed, ~528 tok by a 4-char/token estimate). Removed only duplication whose detail already lives in a repo home (`docs/reference/arc-1.md`, `memory-setup.md`, `sap-docs-mcp.md`, `skills.md`, `idea-handoff.md`); the hard rules themselves (no `SAP_INSECURE=true`, no credentials in tracked files, human gates, thinking-partner role) were retained. Backup mirror `backup/user-memory` verified byte-identical after sync. Rule home: the six memory files plus their existing repo detail docs; no new rule home created. |
| RE delivered-artifact validation: structural read-back was missing, so the model re-emitted whole `.md`/`.html` files to check shell, panels, evidence and encoding | `APPLIED (57c358a)` | Owner approved 2026-12-01. `tools/validate_template_kit.py` gained repeatable `--delivered <path>` (legacy positional form kept): UTF-8 decode, leftover template placeholders, mojibake markers, hard-coded approval state, evidence-ID parity across delivered MD/HTML, balanced code fences with a declared Mermaid diagram type, four panels, non-empty panel bodies, shell marker set, and a SHA-256 comparison of the `<style id="shell-style">` block against the canonical sample. `SKILL.md` step 9 and `references/output-packaging.md` now name that validator as the structural read-back; semantic checks, browser click test and final acceptance remain. Evidence: default PASS; sample MD+HTML PASS; one real delivered TS+HTML pair PASS (3 diagrams, 40 evidence IDs per panel); 7 injected-defect negative tests all FAIL with the intended message; one real delivered HTML correctly FAILed on a non-canonical shell-style block (5,014 chars vs the sample's 7,424). Managed root synced with the documented installer `-Force`; unmanaged `~/.agents` root copied explicitly; content parity verified for all three changed files. A pass is structural only. |

| Round-2 token cut: stale "reopen / validate from disk" rules still forced whole-artifact reads, and the RE agent restated skill rules instead of routing | `APPLIED (57c358a)` | Owner approved option (ข) 2026-12-01: level 1 plus the RE agent router cut, with option (ค) deferred. Four read-only teams measured baseline before the edits. Fixed the read-back drift in all three homes: `output-packaging.md` (mojibake re-open → validator + targeted Thai literal search), `discovery-and-interpretation.md` §8 (in both repo and `.agents` roots, preserving that root's other differences), and `agents/sap-abap-reverse-engineer-by-pongg.agent.md` (both roots, canonical-name rule and all validator-bearing intensity/scratchpad tokens kept verbatim — validator still PASS). Always-on memory cut again: 197 → 172 → **159 lines**, 13,821 → 11,707 → 10,752 chars (3,069 chars removed; ~767 tok by 4 chars/token, Thai-aware tokenizer may differ); kit-root pointer now has one home in `memory-setup.md`; FRIDAY identity card and `sap-docs-mcp.md` tool list de-duplicated; backup mirror byte-identical. `sapui5` frontmatter description 783 → 327 chars (456 chars / ~114 tok per request), kit-unowned and not lock-tracked, snapshotted first. The agent router shrank 9,719 → 7,482 chars (~559 tok) per root with both copies normalized-identical. Team B's item 6 was **downgraded**: its proposed 280 tok saving would have deleted the unique `VALIDATION_REPORT.md` rule with no other home, so only safe wording compression plus a pointer was applied. Gates after sync: `verify-all` 2 ISSUE baseline, `census` complete, validator PASS, installer `0 differ`, `.agents` drift unchanged at the same 6 owner-decision files. Snapshot: `D:\abap-kit-snapshots\2026-12-01-round2-before-level1` (reverse-check PASS at creation). Rollback recipe recorded after a later deep scan found `git apply --reverse` now exits 1 on the advanced dirty tree: `git checkout -- .` → `git apply D:\abap-kit-snapshots\2026-12-01-round2-before-level1\uncommitted.patch` → restore the copied files from that snapshot (`memory\`, `skills\sap-abap-reverse-engineering\`, `agents\sap-abap-reverse-engineer-by-pongg.agent.md`, `sapui5\SKILL.md`, and `agents-discovery-and-interpretation.md` to the unmanaged `.agents` root). |
| Item-3 trial: `compact-preflight.md` was loaded on every RE run even when every decision was explicit | `REJECTED` | Owner approved the trial 2026-12-01 after asking what to prepare. Prepared first: new snapshot `D:\abap-kit-snapshots\2026-12-01-item3-preflight-trigger` (patch, status, `SKILL.md`, `compact-preflight.md`, validator, and both installed `SKILL.md` copies), exact line reads, validator coupling (`validate_template_kit.py:102,269,273,280`), and a six-check matrix. Change is one row: `SKILL.md` always-read set loses `compact-preflight.md`; one trigger row adds it for "a preflight question must be asked, delivery mode not explicit, or mode is `TECHNICAL_SPECIFICATION`/`BOTH`" because Q1b/Q2/Q3/Q5/Q5b/Q6 and the `TS_ONLY`-must-be-chosen gate live only there. The 3,030-char condensed block stays always-loaded (`MAXIMUM` warning, explicit path approval, PRD companion, request-first resolution); `compact-preflight.md` is byte-unchanged, so the validator's `Q5b`/`brand.docx`/`TS_ONLY — recommended default` checks stay satisfied. Statically verified: always-read no longer lists the file, trigger row present, condensed gates present, preflight hash unchanged, template validator PASS, `verify-all` 2 ISSUE baseline, `census` complete, installer `0 differ`, all three `SKILL.md` copies byte-identical after line-ending normalization, `.agents` drift unchanged at the same 6 owner-decision files. **NOT verified in this chat:** checks 1 and 2 of the matrix (chat-only with explicit decisions must not open the reference; file mode missing the document set must open it and ask Q1b) require a new chat/session — report them `UNVERIFIED` until tested, do not claim the ~3,816-token saving as measured end-to-end. **Real test (two new chats, owner-designated read-only test client and package, read-only): case 1 chat-only with every decision explicit DID open `compact-preflight.md` → FAIL; case 2 file-mode opened it and asked Q1b → PASS.** Stop condition fired: the load-map row was reverted from `D:\abap-kit-snapshots\2026-12-01-item3-preflight-trigger` in the repo and both loader roots, so `compact-preflight.md` is always-read again. Test logs: owner-supplied local result files (two new chats; paths withheld for public safety). Confirmation round (two more new chats, same read-only scope, read-only): case 1 opened the reference and skipped Q1b; case 2 opened it, asked Q1b before writing, and wrote the TS only after the answer — both match the restored baseline. Logs: owner-supplied local confirmation files (round 2, cases 1 and 2; paths withheld). Trial closed; no further load-map change. |

## Open items from earlier work (still valid)

| RE source reads: non-root classes could be fetched whole (measured 88,950 B / ~22k tok for one 1,418-line companion, plus 25,535 B for a test class) because the depth rules stated *how much* to read but never *in what order*, and contained zero tool-shape guidance | `PARTIAL: APPLIED-UNCOMMITTED` | Owner approved option (ก) 2026-12-01 after three read-only roster agents (RE/SE38/ST22; ST22 declined as out-of-scope and its files were measured directly) confirmed that the by-pongg agents are a router-plus-restatement family, that agent bodies (~7–10k chars) are far smaller than SAP responses (142,498 B measured across three full-source reads), and that `method=` appeared zero times in the RE skill while `COMPREHENSIVE` required method bodies for every companion. Added one tool-agnostic paragraph in `references/document-detail-level.md` after the companion-depth bullets: signatures/contract first through whatever read tool the session exposes, then only method bodies a claim needs; no whole-class source for non-root classes; full source only with a recorded reason and evidence ID; un-cited method claims stay `INTERPRETATION`. No tool name was hard-coded, so SE38 ranged-read and ST22 read-only ARC-1 scopes stay untouched. Rule home: `document-detail-level.md` only; synced to repo + both loader copies, all three normalized-identical at 4,170 chars. Validator PASS with no code change (inline edit, no new reference file). Also fixed an unrelated gate false alarm: the owner's plugin backup under `.copilot\backups` had pushed `verify-all` to 1901 ISSUE (BLIND + credential-shaped); with owner approval it was moved outside the gate's scan root, and the gate returned to the 2-ISSUE baseline. Local backup paths are intentionally withheld from this public register. `.agents` drift unchanged at the same 6 owner-decision files. Local snapshot path withheld for public safety. **UNVERIFIED:** end-to-end token saving — requires fresh-chat runs measuring `responseBytes` before claiming any reduction. 2026-12-02: two fresh-chat A/B runs were executed with the same object, system/client, profile, question and chat-only output, OLD rule against NEW rule; the pre-registered pass criteria required lower total `responseBytes` plus no loss of cited-line method-body claims. Result: FAIL / metric not collectable — no read tool in either session reported `responseBytes`, so the primary metric was `NOT_COLLECTED` in both rounds and no byte or token saving was claimed. Cited-line method-body claims were 10 in both rounds; INTERPRETATION counts were 8 (OLD) and 6 (NEW), which is not a pass criterion. The earlier 142,498 B reference was not substituted because it came from a different scope. No threshold was changed after seeing results. Rule stays in place as a read-depth policy; saving remains UNVERIFIED. Pre-registered protocol and transcripts stay outside the repo. |

## Open items from earlier work (still valid)

These are not from the source tables above; they are carried forward so they are not lost.

| Item | Status | Reference |
|---|---|---|
| Formal local-index benchmark with a blind agent; current state is dry-run plus guardrails | `INCOMPLETE` — preflight 2026-11-23, 0/24 tasks measured (no SAP tools, no confirmed target, blank gold set, no index to test) | `docs/reference/coedit-index-benchmark-plan.md`; verdict in `docs/reference/coedit-gap-closure.md` §5.11 |
| `activated` hash plus `force_refresh` probe | `UNVERIFIED` | `docs/reference/coedit-gap-closure.md` |
| Approval card + disabled comment blocks (two axes: write mode apply/blocks/save-only, activation strategy groups/selected/defer). Comment blocks are themselves writes (fresh read + hash + read-back); only `INSERT_AFTER` is uncommentable; DDLS/BDEF `//` syntax still `UNVERIFIED`. Not wired into any agent or skill, and it is a human gate, so it conflicts with Unattended — adopting it would mean an explicit attended/deferred run, never a global ask-before-fix rule. | `IDEA` — designed 2026-11-19, not implemented | `docs/reference/coedit-gap-closure.md` §5.12, `docs/reference/coedit-comment-block-syntax.md` |
| Cross-harness ledger, graph server and T3 multi-writer | `PENDING` / not qualified | same |
| `agents/abap-developer-by-pongg.agent.md` mojibake reported by git diff | `RESOLVED` | Bytes were verified `E2 80 94` (valid UTF-8 em dash) in working tree and live profile; the mojibake was a PowerShell pipe display artifact, not file corruption. The diff is a real tools-unpin plus Fast-path addition and is safe to commit. |
| Content-level skill-version scan (compare installed `SKILL.md` + supporting files with upstream `main` and install-time commit; no install/edit) | `APPLIED` (`c36ff82`) — skill lives in `~/.agents/skills`, outside the repo | `~/.agents/skills/skill-version-scan/{SKILL.md,scan.ps1}`; trigger = caveman v4.2.0 re-check 2026-11-25; `sap-mcp-upgrade` still owns upgrades; no source row because no rule changed |
| Confidence Score formula (w1-w4 weights) for UAT exit — replaces test pass rate with structural gates + assumption risk | `IDEA` | Extend `evidence-and-uat.md` + `validate_evidence_manifest.py`; trigger = real run where test pass rate unavailable but structural gates passed |
| Spec Clarity Score threshold (70%, configurable) gate at Spec Intake | `IDEA` | Extend `auto-abap-delivery` step 2 + `validate_run.py`; trigger = real spec intake where score < 70% caused rework > 2hr |
| Error-pattern library per RAP layer (YAML + confidence) for activation errors | `IDEA` | New `references/error-pattern-library.md` + Scribe Agent; trigger = real RAP activation error not in library caused >2hr debug |
| 6-role team topology (Architect, Dev Classic, Dev RAP, Reviewer, Activation, Scribe) | `IDEA` | Extend `dynamic-agent-team.md` + `auto-abap-delivery` step 7; trigger = real T2 run where current topology caused bottleneck > 30min |

## How to maintain this register

1. **Check aliases before adding.** Search this file and `docs/memory-decisions.md` for the idea
   under every known name. An existing row is updated in place; a second row is a defect. Add a
   source row only for genuinely new provenance, not for another name for a source already here.
2. When an idea is implemented, change only its status cell and add the **kit commit hash**. Do not
   move the rule text here; the rule stays in its one home in an agent, skill or gate file.
3. When an idea is rejected or deferred, record the reason and, for `DEFERRED`, the measurable
   trigger. Do not delete it — the next reviewer will otherwise re-propose it.
4. When an upstream version changes, update the **same** source row's revision, last-checked date,
   evidence basis and scope-not-read. Open a new idea row only if the diff changes a rule.
5. `UNVERIFIED` license or model recollection stays at `IDEA` with no policy home; "I heard/saw
   somewhere" is not an evidence basis.
6. Before proposing a change, check the `Not imported` blocks. Most bad proposals fail there.
7. Keep public-safe. If a detail needs a customer, host, user, client or transport, it belongs in a
   gitignored project file, not here.
