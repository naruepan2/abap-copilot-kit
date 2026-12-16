---
name: sap-new-program
description: Scaffold one program record under Projects/<PROJECT>/<PROGRAM>/ - program.yaml, README, AGENTS.md, CHANGELOG.md and spec wiring. Use for "register new program", "new Z program", "เพิ่มโปรแกรมใหม่", "เริ่มโปรแกรมใหม่". Requires the project record to exist. Asks for every unknown, never guesses a SID, client, transport or FS, never connects to SAP, never reads credentials.
---

# New program — one program record

Creates `Projects/<PROJECT>/<PROGRAM>/` only. Never creates a project, never connects to SAP,
never edits `mcp.json`. If the project record is missing, stop and load skill `sap-new-project`
first. The router for this family is skill `sap-new-record`.

Read `Projects/README.md` first. It owns the layout, the "one fact, one file" rules, and the
spec contract.

## 1. Resolve the project first

A program cannot exist without a project. Resolve it **before any other question or SAP call**.

- If the code came from the user or the session, restate it **exactly as typed** for confirmation.
  `ABC`, `Abc` and `abc` are three different names. Never change the case silently.
- If it is not known, ask the user directly. Do not infer it from the object name, a recent
  conversation, or a folder listing.
- If several projects exist, read `Projects/README.md` (not a recursive scan) and offer the
  project codes as options.
- If nothing matches **exactly**, stop and offer two choices: re-check the spelling, or load
  skill `sap-new-project` to register that exact code first. Do not pick a near-match and do
  not ask which SAP system to use.

Once the folder matches exactly, read that project's `project.yaml` for `system`, `code_client`,
`test_client` and `prog_template`. These are the source of truth for the record. If a field is
blank, keep it blank and name it in the report as a pending question — do not infer it to unblock
work.

## 1b. Preflight — object lookup before any registration question

After the project is resolved and the target system/client are confirmed, do a read-only lookup
when an ARC-1 connection is available:

```
SAPSearch(searchType="tadir_lookup", names=[<program name>], objectTypes=[<types>])
```

- **Found** → report the object details (type, package, description, transport if visible) and
  **stop**: the program already exists in the system. Do not ask the registration questions and
  do not create a record. If the owner wants a separate local record for an existing object, that
  is a new explicit decision, not this skill's default path.
- **Not found** → continue to step 2.
- Lookup failed, no logon, or unclear result → `NOT_COLLECTED`; stop and ask the owner. Never
  claim "does not exist" from a failed call. No SAP writes.

## 2. Ask, one question at a time

Skip values already known. Restate them, ask only what is missing, validate each answer before
the next question, and use options rather than free prose. Match the user's language. Batch
questions only if the user explicitly asks to answer all at once.

- **Program name** — the SAP object name, exactly as typed.
- **One-line purpose** — what the object is for.
- **Spec** — `none` / exists in `spec/source` / elsewhere and the user will copy it in.
- **Transport** — ask only if the project context does not settle it; see step 3. Never invent a
  transport number.

Do not ask for a password and never read or echo `${input:...}`, `SAP_PASSWORD`, SAP user or
client values from `mcp.json`. Asking the user in chat is the only fallback.

## 2b. Template gate — only for a new executable report (PROG)

If the object will be a **new classic executable report (PROG)** and step 1b confirmed it does not
exist, choose the report template before writing code. Do not run this gate for CLAS, FUGR, FUNC,
DDLS, RAP or an existing report.

Ask one question, in the user's language:

```text
Before creating a new classic ABAP report (SE38), choose the reference template:
1. Project default — use Projects/<PROJECT>/prog-template/ (the project's single template set;
   requires prog_template: project-default in project.yaml).
2. Default SALV template — use the shared YSMILE SALV base variant in the repository asset
   reference-assets/salv/. Resolve and verify it with docs/reference/salv-template.md.
3. Blank template — create an empty report shell with no includes and no classes.
```

Rules:

- **Project default** — read `prog_template` first. If it is `none` or the folder is empty, stop
  and tell the owner to populate the folder and set the field; do not fall back silently.
- **One main source, not five files.** A custom template may legitimately have any number of
  `.abap` files. Identify the main source (the file with `REPORT`, or the one no other file
  `INCLUDE`s) and require exactly one. If more than one main exists, or two variant patterns are
  mixed (base + edit1, for example), stop, list the files, and ask the owner which set to keep.
  Never pick one or merge includes from different templates. Missing includes named by the main
  source also stop the run. Extra files are allowed as helpers only after the owner confirms.
- When overwriting the project template, record its provenance in `spec/notes.md`. Do not treat a
  changed hash as drift by itself; ask if the change was intentional.
- Bundled SALV is still a fixed five-file + MANIFEST contract. Read the bundled `.abap` files before
  generating code; they are the authoritative pattern, not the Markdown summary. Keep all includes
  from one variant; do not mix base and edit1/edit2 fragments.
- Blank template is a deliberate choice: record the reason in `spec/notes.md`. It has no SALV
  include structure to preserve.
- Record the template choice in `spec/notes.md` as a decision. Do not add a new field to
  `program.yaml`.
- Before business logic, scan the chosen template's comments, event flow and extension hooks.
  Preserve its naming, include boundaries, class responsibilities and event flow unless the
  requirement changes them.
- Class-first still applies: a new report is a thin selection/event shell and business logic goes
  to a justified class. If material logic grows beyond a small scope, record the reason and propose
  the class extraction rather than silently expanding a local class.

## 3. Transport

Transport belongs to the **program**, never to `project.yaml` (two programs in one project are
normally developed on different requests). `$TMP` is for throwaway work. If the lookup returned a
package and TR, reuse them. Otherwise offer "has TR / not yet / use $TMP" and record the answer.
Never invent a number. Write `transport: none` when there is no request.

## 4. Create from templates

```
Projects/<PROJECT>/<PROGRAM>/program.yaml   from templates/program.yaml  (fill `project:`)
Projects/<PROJECT>/<PROGRAM>/README.md      from templates/program-README.md
Projects/<PROJECT>/<PROGRAM>/AGENTS.md      from templates/program-AGENTS.md
Projects/<PROJECT>/<PROGRAM>/CHANGELOG.md   from templates/CHANGELOG.md
Projects/<PROJECT>/<PROGRAM>/spec/notes.md   from templates/spec-NOTES.md
```

`spec/notes.md` is created for every spec mode, including `none`, as the working notes beside
`spec.md` (questions, contradictions, decisions). `AGENTS.md` is created at program level on
purpose: the root contract states the shared access rules once, and the program file adds only
its own scope, system table and deploy constraints.

`CHANGELOG.md` is the pre-release change log and the rollback index: one row per activated
change, newest first. `.baseline/` is not created here — it appears on the first activation, as
described in `templates/CHANGELOG.md`.

Spec files:

- FS exists and was given → `spec/source/<FS>` untouched, plus `spec/INDEX.md` from
  `templates/spec-INDEX.md`, with real line and byte counts in the integrity block.
- We write the spec → `spec/spec.md` from `templates/spec.md`, `spec_mode: authored`.
- No FS → `spec_mode: none` and **do not create an index**. An index with no spec behind it is a
  broken pointer that will be read as if it were valid.

The main spec is `spec.md` at the program root (the real records use it); `spec/` holds the
source documents and, optionally, the section index and notes. Only add an index for a spec big
enough to need one.

## 5. Verify

A Projects notebook can live in a git working tree or in a plain folder. Decide which one
first, from the Projects root (not from this skill's own location):

```powershell
git -C "<Projects root>" rev-parse --is-inside-work-tree
```

- **`true`** (the real notebook is inside some repository) — the record must be ignored:

  ```powershell
  git -C "<Projects root>" check-ignore -v "<PROJECT>/<PROGRAM>/program.yaml"
  ```

  It must report IGNORED. If it does not, stop — a customer identifier is about to be committed.
- **exit 128, `not a git repository`** (a plain folder, e.g. a standalone SAP Projects root) —
  the ignore check does not apply. Report `NOT APPLICABLE - Projects root is not in a git work
  tree` and continue. Do not call it a pass of the ignore check and do not stop on it; nothing
  can commit the record. Never invent a repository to make the check runnable.

For a vendored spec, confirm the integrity numbers match the file exactly. Re-read every file
you created and confirm each filled value came from the user, a tool result, or the project
record — not from this skill.

## 6. Report

List exact files written, the lookup result (or `SKIPPED — no confirmed target`), and every field
left blank. State that nothing was deployed and no password was read. Never claim a scaffold is
a working program.
