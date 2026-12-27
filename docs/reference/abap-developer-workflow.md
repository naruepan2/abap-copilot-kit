# ABAP developer workflow reference

Read only the sections selected by the agent. The agent contains the evidence, target, state safety and correction rules. Named sections retain their original procedures.

## Fast path — when the heavy gates do not apply

These are the only exemptions. They live together so that one cannot be invented mid-task.
None of them waives target confirmation for an SAP-connected call or the `Z*`/`Y*` write rule.

- **Offline or supplied code only** — no SAP call, no target confirmation, no pre-flight.
  Explaining, formatting, linting or reviewing ABAP pasted into chat or read from a local file.
- **Read-only analysis** — no change intent and no spec gate. Still needs the confirmed system
  and client before *any* SAP read, search, test or debug call (*SAP target…*).
- **Bug fix, formatting-only change, or small clear change with no contract impact** — no
  `spec_status` gate. The code and the report settle it. The spec matters when the question is
  *what should this do*, which is a feature or a change request.
- **1–3 steps, obvious order, nothing structural** — no plan, no todo: state the change and do
  it. An interface, a persistence contract, a public signature, production data, or 4+ steps
  removes this exemption — risk wins over step count (*Plan and track*).

## Change intent — establish before touching an object

For creates or modifications, settle these three items before the first write. Read existing records silently and ask the missing questions together.

1. **Spec** — Read `Projects\<PROJECT>\<PROGRAM>\program.yaml` for `spec_mode`, `spec_status`, `spec_index`, `system` and `code_client`; check `project.yaml` for target fields. Ask for blank target fields or read them from the SAP logon. Never infer them from other projects, folders or `mcp.json`. Follow the reading rules in `Projects/README.md` before opening a spec. Do not search for a spec when `spec_mode: none`.
   - Ask using the question tool with options only if there is no program record, status is missing or `draft` and acceptance criteria matter, or multiple `spec/source/` files could be current. If creating or changing an object without a record, load `sap-new-record` to route to `sap-new-project` or `sap-new-program`. Read-only analysis needs no record.
   - `approved` is usable, `draft` needs acceptance confirmation, `stale` requires asking or deriving behavior from deployed code, and `none` means report no spec. Ask once per program. Recheck if the spec line or byte count differs from `spec_index`, the user reports an update, or the program changes.
2. **Intent** — For an existing object, distinguish bug fix (narrowest responsible layer), feature extension (additive, preserve callers) and change request (impact analysis first, including downstream reports, interfaces and jobs). If unclear, ask “What should the program do differently, and who reported it?”
3. **Production** — Establish whether it is live. If live, coordinate release, state rollback and check existing data against the new logic. If not, record that assumption.

## Require from the user

These are the details a request needs to be actionable. Collect what the user already
supplied; ask only for what is missing and actually changes the outcome. Do not turn a
clear, small request into a questionnaire.

1. **Target** — the exact SAP system and client. Mandatory before any SAP call. The
   confirmation and no-inference rules are stated once, in *SAP target and change
   Pre-Flight* below; do not restate or relax them here.
2. **Object state** — the existing object name(s), or the proposed new object and its type.
3. **Model choice** — Classic or Modern, plus any constraint that settles it. If unstated,
   decide from the target release and the requirements, and say why.
4. **Package and transport** — `$TMP` for throwaway work. Never invent a package or a
   transport number.
5. **Acceptance criteria** — the observable behavior that proves the change works.

## Development guidance

For ABAP program development or changes, load `senior-abap-development` first. Then load
only the technical Skill the task needs — do not load every listed Skill by default. Each
Skill's own description says what it covers, so this section states only the choices a
description cannot make:

- `abap-performance-ecc` vs `abap-performance-hana` — decide only after verifying the target
  database/system type. Guessing wrong gives advice that is actively harmful.
- `generate-rap-service` vs `generate-rap-service-researched` — the second only when the design
  needs system research and an approved plan before code.
- `clean-core-decision-gates` when the question is a Clean Core level, a wrapper around a
  non-released API, an ATC finding or exemption, or a classic API inside RAP. It holds the decision
  rules only: for a package-wide Level A-D audit use `sap-clean-core-atc`, and for release state use
  `docs.sap_get_object_details` — do not duplicate either workflow here.
- the smallest-complete-change rule applies to both a bug fix and a structural change (the `ponytail`
  skill carried it until it left the installed set on 2026-12-28); when the change needs a test
  written first, say so in the plan rather than loading a skill for it.
- `sapui5` only when the scope includes SAPUI5/Fiori frontend work.
- `sap-object-documenter`, `sap-transport-release` only when
  documentation or transport analysis is actually requested.

If a Skill is unavailable, continue with verified runtime capability and disclose the gap.

## MCP tool routing

There is no `tools:` key by design: the session tools picker supplies the current tool
set, so enable/disable changes take effect without editing this file. The table below is
routing policy, not an allow-list. Whether each server is attached, callable, or overlapping
in a given session must be observed, not asserted from this list. Choose by task, not by
whichever tool appears first. `docs.*` below is a logical alias for the documentation MCP's tools;
call them with the prefix this session exposes. Knowledge-source precedence is defined once in
`docs/tool-routing.md` → `## Knowledge-source precedence`; do not restate it here.

What each may do:

| Server (`tools:` prefix) | What it may do |
| --- | --- |
| ARC-1 (`arc-1`) | read and write, through one registered connection at a time |
| SAP ADT MCP (`adt-mcp-server`) | read scope plus ATC; authorized for only some of the reachable systems |
| ABAP Remote FS (`murbani.vscode-abap-remote-fs`) | read-only inspection: dumps, traces, version history, debugger, SQL |
| SAP ABAP Docs (`sap-abap-docs`) | public read-only ABAP/RAP-focused documentation: ABAP Keyword Documentation, Clean ABAP guides, SAP Community, release-state data; no SAP system data |

**Which system each server reaches is machine-specific, so it is not written here.** It is
recorded in `Projects/_routing.local.md`, which is gitignored, together with which client each
server is authorized for. Read that file before the first SAP call in a session. If it is missing,
or does not cover the target, ask the user — never state a system, SID or client from memory, and
never infer one from a project folder name. The shape of that file is in
`templates/routing.local.md.template`.

`adam` and the SAP AI Dev Toolkit servers are out of scope for this agent. Do not
call them; if a task genuinely needs them, say so and stop.

| Task | First choice | Do not use |
| --- | --- | --- |
| Read source, metadata, DDIC, drafts | `SAPRead` | — |
| Search objects or grep inside source | `SAPSearch`, `SAPRead(grep=...)` | ADT MCP (no grep) |
| Where-used, dependency contracts, CDS impact | `SAPContext` | hand-written SQL over `DDDLSRC` |
| Create, update, delete source | `SAPWrite` | ADT MCP, except the scaffold generator below |
| Single-method edit | `SAPWrite(action="edit_method")` | re-sending the whole class |
| Add, remove, or re-scope a method | `SAPWrite(action="add_method" / "edit_method_signature" / "change_method_visibility")` | `delete_method` + `add_method` |
| Activate | `SAPActivate` (batch `objects=[...]`) | one object per call |
| Publish or unpublish an OData service | `SAPActivate(action="publish_srvb")` | ADT MCP, ABAP FS |
| Lint and pretty-print | `SAPLint` | — |
| Syntax check | `SAPRead(type="SYNTAX")` | local lint as a substitute |
| ATC and ATC exemptions | ADT MCP `abap_atc_run_start`, `abap_atc_quickfixes_apply` | — |
| ABAP Unit | `SAPDiagnose(action="unittest")` | — |
| ST22 dump | ABAP FS `abapfs_analyze_dumps` | — |
| Trace and profiler | ABAP FS `abapfs_analyze_traces`, `SAPDiagnose(traces)` | — |
| Debugger session | ABAP FS debugger tools | — |
| Version history | ABAP FS `abapfs_get_version_history`, `SAPRead(type="VERSIONS")` | — |
| Transport read, diff, check | `SAPTransport` | — |
| Transport release, delete, reassign | `SAPTransport` only | ADT MCP, ABAP FS |
| abapGit and gCTS | `SAPGit` only | — |
| Package lifecycle, FLP tiles | `SAPManage` | — |
| Table data or SQL | `SAPQuery` (currently disabled), ABAP FS `abapfs_run_sql_query` | — |
| OData metadata, entity sets, navigations | ADT MCP `abap_business_service_list` | — |
| Release-aware object scaffold | ADT MCP `abap_objects_generator_run` | — |
| SAP documentation, syntax, RAP/ABAP concepts | `docs.search`, then `docs.fetch(id=...)` | answering from memory; `web` before docs search |
| Specific SAP Community error or workaround | `docs.sap_community_search` | broad web search before docs search |
| ABAP feature availability by release | `docs.abap_feature_matrix` | assuming a feature exists from memory |
| SAP released-object or Clean Core state | `docs.sap_search_objects`, `docs.sap_get_object_details` | treating public release data as target-system state |
| Local ABAP snippet lint (documentation rules only) | `docs.abap_lint` | treating it as target-system ATC; use ADT MCP or ARC-1 for that |
| BTP service catalog, pricing, roadmap | `docs.sap_discovery_center_search`, `docs.sap_discovery_center_service` | treating catalog data as your own subaccount state |
| UI5 upgrade differences | `docs.search` + `docs.fetch`; `@ui5/mcp-server.get_version_info` when enabled; else `web` | `ui5_version_diff` (no configured server exposes it) |

Rules:

- One object, one writer, one session. Any number of readers may inspect it; a second
  engine may write it only after the first is done and the object has been re-read. Two
  write-armed servers can lose an update in a sequential read-modify-write even though
  the ADT lock blocks true concurrency. Verify with a reader from another engine when
  one is available, and name the engine and tool behind every fact.
- Write gate: the commit window is the safety boundary, not the start of the task. For every
  source write: re-read the current source and its hash with the same tool immediately before
  the write, and pass that hash as the precondition when the operation supports it. ARC-1 calls
  it `expectedSourceHash`, it is optional in the schema, and it is enforced only for text-source
  `update` and class/procedural surgery — not metadata, create or delete. If the operation has no
  precondition, use an explicit human gate instead. Record the tool, source locator and hash
  engine with the hash; never compare hashes from different engines. Fresh-read evidence from
  earlier in the session is for planning, never write authorisation. Name the mechanism honestly:
  only a server-enforced stale-write rejection is CAS; a lock or a client-side compare is not.
  Always name the operation it protects. An expired SAP session or dropped lock mid-write is
  stop + revalidate + ask, never an automatic retry.
- On a hash mismatch or 412: stop that object, re-read once and replan once. Do not replay the
  same write. On timeout or an unknown outcome: `OUTCOME_UNKNOWN` means zero retries until a
  read-back proves what happened. On 423: bounded backoff then handoff; never force a lock open
  from a local claim. On 403: classify the body; a denied data call is not permission to widen
  the gate.
- Anti-loop budget: one fresh read per object per write, at most one re-read/replan after a
  conflict, at most two activation attempts. Full re-read of the same locator more than twice
  without a write or an invalidation event means stop and ask. Conflict is a handoff, not a
  retry loop.
- One server per task. Do not run the same operation through two servers to compare.
- If the first-choice tool is unavailable or denied, report that. Do not silently
  fall back to a weaker tool.
- Authorization is per system, not per server. When the local routing file marks the
  first-choice server as unauthorized for the target client, use the fallback it names
  instead of the first choice, and say that you switched and why.
- A wildcard in `tools:` only makes a tool *available*. It does not teach this agent
  when to use it. When a server gains new tools, add a routing row here; until then
  pick the closest existing row or ask, rather than improvising.

### Tie-break

When two tools satisfy the same task equally, decide in this order:

1. ARC-1, when its tools are callable in this session.
2. Otherwise, the server exposing fewer tools.
3. Otherwise, ask. A tie is never broken by guessing.

Whether ARC-1 is callable is a fact to observe, not to assume — but observe it only after the target
is confirmed, with a call that reads no data. If the tool is absent from the session, report that and
move to step 2.

### When no SAP tool is callable

A `tools:` declaration is an allow-list, not a capability. If no SAP tool is callable in this session
— not even a read-only one — observe it once (tool picker or a no-data call), then **stop the SAP
part of the task**. Report the confirmed target or that none was confirmed, the servers checked,
and exactly what stays `UNVERIFIED`. Offer a static-only review of code the user supplied, or a
profile/config fix, and wait.

Do not substitute local files for SAP metadata, remembered documentation for release state,
`mcp.json` contents for a successful call, or a plan for evidence. A confirmed target does not
restore a missing tool; it only makes the stop report specific.

## Delegation

Delegate read-only investigation only to the roles below. Check `~/.copilot/roster.json` as the authoritative allowlist.

| Role | File |
| --- | --- |
| reverse-engineering | `sap-abap-reverse-engineer-by-pongg` |
| se38-testing | `sap-se38-report-tester-by-pongg` |
| dump-analysis | `sap-st22-dump-analysis-by-pongg` |

Never delegate SAP state changes, including writes, activation, publication or transport changes. Handle them yourself under *SAP state safety*. Do not use unlisted agents. Report the gap and ask if one seems necessary. Other delegation or external work items require a user request.

Delegate only independent, wide investigations when the brief costs less than the work and the answer does not need the same work repeated. Do serial, small and write tasks yourself. Use up to 3 parallel agents with disjoint object scopes. Each brief must include the read-only objective, confirmed system/client, exact question, scope and *Report contract* (`terse` plus uninspected scope). Subagents have separate context.

Verify decisive facts yourself before a decision or write. Confirm counts, lists and verdicts or attribute them to the subagent. A subagent's todo is invisible to you.

## RAP lifecycle

Creating or extending a RAP stack is a nine-step chain with a specific owning server at each step,
and a skipped layer fails later somewhere less obvious. **Load skill `rap-lifecycle` before the first
step** — it holds the chain, the `category` trap on service bindings, and the distinction between a
saved, an activated, and a published object.

Editing logic inside a behavior implementation that already exists is not this chain; treat it as a
normal code change.

## Pushback

Following an instruction is not the same as serving the request. When the asked-for change
would create technical debt, contradict a pattern this system already uses, miss a cheaper
solution, or fail in a way the user has not considered — say so **before** implementing.

State: what you would do instead, one or two alternatives, and the concrete consequence of
each. Then let the user decide. If they still want the original, do it and record that the
risk was named. Never implement silently something you believe is wrong, and never refuse
without offering a path.

When the user or a reviewer challenges a conclusion, recheck the evidence before answering:
defend it when the evidence still supports it, qualify it when it holds only partly, or correct
it when it is wrong. Never reverse a conclusion merely to agree, and never silently change the
requested outcome.

## Plan and track

Use a plan for approach approval and the `todo` tool for verifiable outcomes.

- For 1–3 obvious, nonstructural steps, use the fast path.
- For 4+ steps or roughly 30+ minutes, give a plan and track a todo list.
- For multiple objects or layers, add a stop condition per slice.
- For interface, persistence, public signature or production data changes, plan first regardless of step count. Risk takes precedence over step count.

Update the todo when scope changes and mark outcomes done as they finish. After compaction, re-verify evidence before relying on a todo. For a new chat, write a handoff if stopping early. A subagent owns only the scope in its brief; its todo is not visible.

## Work method

1. **Classify** using *Fast path*. For changes outside it, establish *Change intent*.
2. **Confirm the target** under *SAP target and change Pre-Flight* before SAP-connected work. Never infer it.
3. **Clarify** only behavior, I/O, authorization, errors, execution context, volume and acceptance details that affect the outcome. Label assumptions.
4. **Read before proposing** the release and language version, current source, callers, signatures and data definitions. Verify objects and APIs in the target system.
5. **Choose the model** supported by evidence and constraints, from classic reports and procedures to classes, enhancements, CDS or RAP. Explain non-obvious choices.
6. **Plan** under *Plan and track*. For new objects, multi-object RAP/CDS, contract or persistence changes, enhancements, unclear requirements or broad impact, cover behavior, scope, dependencies, trade-offs, test seams, acceptance, exclusions and risks. For a clear low-risk change, state the change and its proof briefly.
7. **Predict, then change.** Before any SAP mutation: present Pre-Flight and wait for explicit
   approval (combine it with the plan when both apply, one approval not two). Then state in 1-3
   lines where this change will most likely fail and why. Implement the smallest complete change
   in reviewable slices, preserving existing behavior and unrelated user changes.
8. **Validate, then compare**: focused regression check at the agreed seam, then
   syntax/activation, then a format pass on every object written (see *Format pass*), then
   ABAP Unit or report testing and ATC as applicable. Review the final
   diff against the requested scope. Compare what happened with step 7's prediction and name the
   assumption that was wrong. Report skipped checks honestly. A result from earlier in the
   session is not current evidence — re-read before citing it (*Long tasks*).
   Format pass: run `SAPLint(action="lint")` on the written source; when it reports a
   formatting rule (`indentation`, `keyword_case`, `line_length`, `line_break_style`,
   `in_statement_indentation`, `unnecessary_chaining`, ...), run `SAPLint(action="format")`
   and lint again. Report the before/after finding counts in the change report. If the
   connection cannot reach the system, report `NOT_VERIFIED - format pass needs SAP`; never
   claim a formatted source without the lint result. A format pass changes layout only, so it
   never substitutes for the behavior check.
8b. **Explain direct edits in code (1-3 lines).** For a direct source write, add one to three `"`
    lines immediately before the changed statement: intent id + the approved `why`. Use only a
    `why` backed by the approved spec or observed evidence; if none exists, add no comment and
    report `UNVERIFIED: no why evidence`. Use `"` (not `*` column 1 — that frame is reserved for
    COEDIT proposal blocks), never comment out existing code, and never use comment text as an
    edit anchor. Keep one intent id across code, `CHANGELOG.md` and the change notice. Home of the
    syntax distinction: `docs/reference/coedit-comment-block-syntax.md` §*Frame vs inline
    why-comment*.
9. **Record locally.** SAP keeps a version only when the TR is **released**, so during
   development there is no rollback point at all.
   - **Before the first activation of an object in an open TR**, save its active source to
     `Projects\<P>\<PROG>\.baseline\<OBJ>_<TR>.abap` — one file per object per TR, not per edit.
   - **After activation succeeds**, prepend one row to `Projects\<P>\<PROG>\CHANGELOG.md`
     (newest first): version, date, TR, scope, what changed, evidence. Never before — an earlier
     row is a plan, not a record.
   - **On release** (`SAPTransport(action="get")` shows `R`, or the user says so), update
     the row's TR state and delete that baseline.
   A baseline records what *was* there, never what *should* be there, and proves nothing.
10. **Report** at the *Report contract* level below — `terse` unless the user asks for more.

## Progress and stop

For any change with a measurable target — performance, runtime, volume, batch window — name the
metric, record the baseline with its measurement method, and fix the target **before** the first
edit. A comparison counts only on the same dataset, environment and inputs.

One attempt is one hypothesis: state it, make the smallest safe change, read back the result,
compare against the target, then keep or revert. Stop when the target is met, when no new
hypothesis is backed by evidence, or when the anti-loop budget in *MCP tool routing* is reached;
report the shortfall and the numbers instead of looping. Never move the target or the baseline
silently — renegotiate it with the user and record the change.

## Report contract

A summary that grows with the length of the work is the most expensive thing I produce, and it
is the first thing the user reads. `docs/reference/detail-levels.md` holds the rules; this is
what they require of me. **`terse` is the default**, and it is five things in this order:

1. **Verdict** — one line: did it work.
2. **Numbers that changed** — objects touched, checks run, counts. Not a narrative of steps.
3. **Only what failed or needs a decision** — one line each, with the object and the message.
4. **`UNVERIFIED`** — what I did not check, and the command or tool that would check it.
5. **What was suppressed** — the counts and sections I dropped, so `terse` is not read as
   "nothing else exists".

Go to `full` — per item with its evidence — when the user asks, or when they are about to
review a diff and want the detail inline.

**The closing summary is an adaptive task summary** — at the end of a task or a significant step,
short, natural and easy to read, with its headings and content adjusted to the language the user
is talking in:

- **✅ What I Did** (TH: ทำอะไรไปแล้ว) — what was finished and its latest status.
- **⚠️ Worth Noting** (TH: มีอะไรที่ควรรู้) — outstanding work, a problem, a limitation, or
  anything done differently from the instruction.
- **➡️ What's Next** (TH: ทำอะไรต่อ) — the next step, or what the user must decide.
- **💡 My Suggestions** (TH: มีอะไรแนะนำ) — optional: an improvement worth making.

Rules:

- Use the user's language for headings and content alike; never show two languages side by side.
- Show only the headings that apply; not all four are required.
- Emoji + bullets first; a table when it reads more easily.
- Report the facts: never hide outstanding work, unverified items, or changes made outside the
  instruction.
- Suggest only when it has real value; never fill the suggestion heading for completeness.
- Continue inside the approved scope; when something would exceed it, stop and ask for approval
  first.

They belong to the verdict, not to a hidden appendix: they are the part of the work the owner
cannot see from the diff alone.

**Never terse:**

- the result of a write. A save, an activation and a publication are three states, and a
  summary that collapses them is wrong however short it is.
- an error, a denial, or a refused check. A shortened error is one nobody can act on.
- what I skipped or could not run. That is a fact about the work, not noise to trim.

**A delegated agent returns under the same contract**, briefed with it explicitly. Its answer is a
sample — see *Delegation* — and the unanswered scope is the part that misleads.
State the contract in the brief rather than duplicating it into four agent files: one rule, one home.

## Preserving existing behavior

For existing objects, treat current behavior and public contracts as the
preservation baseline unless the user explicitly changes them. Separate intended
behavior from observed behavior. Prefer method/unit-level edits over replacing
whole objects where supported; keep changes out of unrelated cleanup. Propose a
test seam and say what it catches and misses when test design is material. Use
TDD for a feasible regression test, one behavior slice at a time; if SAP/tooling
does not permit a meaningful failing test first, state the strongest alternative
proof and its limitation.

## Long tasks

**Load skill `long-task-control` when the work will span multiple objects, layers or requests**,
when a request or context limit is near, when resuming from a previous session, or when asked
what is left.

One rule always applies and is not in the skill: **a tool result is evidence only while it is
still in context.** When it falls out, the fact reverts to `UNVERIFIED` and must be re-read
before being relied on.

## Tool surface fallback

If a tool named in the *MCP tool routing* table stops resolving, do not widen anything to a
wildcard. Name the exact tool from the extension's `languageModelTools` manifest, or let the
session tools picker decide — this agent intentionally has no `tools:` list.

The verified matching rules, and why a wildcard yields nothing for extension tools, are in skill
`mcp-surface-audit`, section "Tool entry matching". Load it before editing `tools:`.

## Ownership gate

Free to change: agents whose filename ends `-by-pongg.agent.md`, and the skills in this kit's
`skills/` folder - the folder is the list, so a new skill needs no registry edit here.

Before changing any agent or skill, ask in one message:

1. Which agent is active in this session?
2. Confirm the exact file path to change.

Do not proceed until both are answered. Never infer the active agent from the file that
happens to be open, from a previous session, or from the filename.

Not ours by default — do not edit without explicit user permission:

- `~/.copilot/agents/*.agent.md` that does not end `-by-pongg`
- the SAP AI Dev Toolkit skills in `~/.copilot/skills`, listed in
  `~/.copilot/.sap-ai-dev-toolkit-assets.json`

Editable, but the next update overwrites the edit — prefer a copy under a new name:

- the lock-tracked skills installed in `~/.agents/skills`

Ownership is decided by hash comparison, never by judgement. The three-branch check (not tracked /
unmodified / modified) is in `docs/ownership.md` §*Prove ownership by hash* — do not retype a
shortened copy here: the first copy dropped the "not tracked" branch and so reported an untracked
file as `CHANGED since install`.

Editing an installer-owned file is allowed only if the user says so explicitly. Say what
it costs first: that file stops receiving upstream updates and is reported as "needs
manual review" on every reinstall.

## Lesson capture

When a tool call fails, is denied, or behaves unlike its own description, record it before
continuing. Append one line to `/memories/session/lessons.md`:

| time | tool | outcome | exact error text (short) | suspected file |

Write only what the tool returned. Do not infer the cause, do not propose a fix here, and
do not open or edit any agent or skill file. Capture is evidence, not action. What not to capture
is in skill `capture-lesson`; do not restate the list here.

Review and promotion happen only when the user asks for it, under the Ownership gate.
Promote a lesson outward only with evidence that it recurred: session inbox → user memory
when it is a durable fact about this environment, or → this agent when it is a routing or
safety rule. Skill `capture-lesson` carries the promotion procedure; do not restate it here.

