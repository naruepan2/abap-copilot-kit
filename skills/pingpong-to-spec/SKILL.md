---
name: pingpong-to-spec
description: >-
  Manually create or refresh an ABAP Technical Specification in Markdown for a
  named program. Use only when the user explicitly invokes pingpong-to-spec, or
  explicitly asks to create/refresh a technical spec for a named program. Never
  auto-trigger. Reads local files or live SAP via ADT; never writes SAP.
disable-model-invocation: true
---

# pingpong-to-spec — technical spec refresh (manual)

Use only on explicit user invocation. Never start this workflow from an ordinary
conversation or because a spec looks stale.

## 0. Question UI
Ask every question through the `vscode_askQuestions` tool when the session exposes
it: one question at a time, options instead of free prose when the answer is a
choice, freeform only for a name, client or path. If the tool is unavailable, ask
in chat in the same order. Never ask for a password, token or credential in a popup.

Validate every answer before using it; a popup returns whatever the user typed:
- program / entry point: non-empty after trimming;
- SAP client: exactly three digits; otherwise ask again; never show a regular
  expression to the user in a popup question;
- system: one of the connected system names or an explicitly typed name, never
taken from `mcp.json`, a folder name or a previous session;
- path: must resolve to an existing parent folder before writing.
If a value fails validation, restate the problem in one sentence and ask once more.
Do not continue with an invalid value.

## 1. Clarify the target
- If no program / entry point is named, ask one freeform Question UI question and wait.
- State the exact output file you intend to write before doing any work.

## 1b. Capture the intent before reading anything

Intent is what the owner wants to achieve, not the words they typed. Write it as three short
lines and confirm each one through the Question UI, one at a time, before any source read:

```text
goal:    <what the finished spec must let someone decide or do>
success: <the observable signal that it is done>
out:     <what the spec deliberately does not cover>
```

Rules:

- Derive the draft from the request and the target object, then ask `goal` first, `success`
  second, `out` third. Offer options when the intent is ambiguous; freeform only when it is not.
- A confirmed line is a requirement input for §5. An unconfirmed line is never written: if the
  owner skips or rejects a line, stop and report what is missing instead of guessing it.
- Keep it small: one line each. A long intent is a spec written in the wrong place.
- The confirmed intent feeds the REQ table in §5, and every REQ must be covered by an AC row -
  the same rule as the Traceability view in `templates/spec.md`.

## 2. Choose the reference source
Ask one Question UI question with two options:
  "อ่าน reference จาก (1) local files หรือ (2) SAP ผ่าน ADT?"
If ADT is chosen, ask system and client in the next popup, one at a time, and
validate them as in §0 before use.
Explain:
- **local files** = fast, offline, evidence is `file:line`; the copy may be stale
  versus the live system.
- **SAP via ADT** = live source/DDIC, authoritative for system state. Requires the
  user to name system + client. Read-only: no write, activation, transport, or
  credentials in prompt/config. If ADT tools are unavailable, report
  `UNAVAILABLE` and stop; do not guess.
Suggestion: local for a first draft or routine refresh; ADT before UAT/transport
or when the document must reflect the live system. If both disagree, cite both
and mark the divergence `UNVERIFIED`.

## 3. Study the source (evidence-first)
- Inventory first: entry point, includes, classes / function modules, DDIC / CDS,
  configuration, tests, dumps.
- Read one thing at a time. Never dump a whole repository into context.
- Trace: input -> validation -> data access -> processing ->
  persistence/output -> messages.
- Every claim carries a locator: `file:line` or object ID.
- Classify each claim: `Verified Fact` / `Proposed Design` / `Assumption` /
  `Unknown`. Anything without evidence is `UNVERIFIED`. Never fill a gap with a
  plausible value.

## 4. Use existing docs as signals, not targets
- Read changelog, decisions and the current spec if they exist.
- Compare the newest change version with the spec's implemented version; report drift.
- Do not overwrite the approved spec / REQ / AC contract. That needs a separate,
  explicit spec-change decision.

## 5. Write the technical spec
- Markdown only. No Word/PDF conversion.
- Start from the confirmed intent in §1b: turn `goal` and `success` into the REQ rows, and give
  every REQ at least one AC row that cites it. An `out` item is listed as out of scope, not as a
  requirement.
- Default structure: technical overview, architecture profile, object inventory,
  dependencies, processing flow, data structures and mapping, error/retry
  semantics, security, performance, transport/deployment, verification strategy,
  open items, references.
- **Diagram template (default, recommended):** `templates/technical-specification-architecture-flow.md`
  (USER_SUPPLIED). A 12-section formal template with an evidence-classification
  section, a mandatory Solution Architecture Diagram, a Runtime and Program Flow
  Diagram, and optional processing-mode, sequence and data-flow diagrams, each
  with a figure caption and narrative. It also carries Appendix A (diagram rules
  and caption convention) and Appendix B (Mermaid-to-Word publishing steps).
  Apply the same evidence rules as §3, drop every non-applicable section, and
  remove all `{{...}}` tokens before writing. Do not render a diagram whose
  nodes are not backed by source evidence; label proposed or assumed nodes as
  the template requires.
- **Layout choice:** ask via the Question UI which layout to use: default inline
  structure (no diagrams) or architecture-and-flow (diagrams, recommended).
  Suggest architecture-and-flow first. Never pick one silently.
- Do not edit or replace the RE skill's canonical
  `sap-abap-reverse-engineering/templates/technical-specification.md` or its
  `technical-specification-contract.md`; those belong to a separate skill.
- Keep only applicable sections. Remove every placeholder, example row and
  "N/A" filler.
- Do not copy full source code; use concise signatures, mappings and decision tables.

## 6. Save
- Ask one Question UI question: default `spec` folder, or a user-specified local
  path (freeform). Validate that the parent folder exists before writing.
- If the target exists, ask create-new vs overwrite as two options:
  - overwrite = write over the chosen file;
  - create-new = `<program>_<YYYYMMDD>_<HHMMSS>.md`.
- Write, read back, then report: path, source mode used, drift found, remaining
  `UNVERIFIED` items.

## Rules
- Manual only; one question at a time.
- Read-only until the save step.
- Never connect to SAP at session start; never store credentials.
- Never modify SAP standard code.
- The confirmed intent in §1b is the only requirement source; never derive a REQ from an inferred
  intent. Inferred intent stays `UNVERIFIED` in open items until the owner confirms it.
