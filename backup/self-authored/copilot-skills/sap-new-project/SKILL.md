---
name: sap-new-project
description: Scaffold one project record under Projects/<PROJECT>/ - project.yaml, README, AGENTS.md and optional prog-template/ or doc-template/ starter folders. Use for "register new project", "onboard project", "เพิ่มโปรเจคใหม่". Asks for every unknown, never guesses a SID or client, never creates a program, never connects to SAP, never edits mcp.json or reads credentials.
---

# New project — one project record

Creates `Projects/<PROJECT>/` only, with an optional `prog-template/` starter folder. No program
folder, no SAP call, no config edit. If you need a program as well, stop here and load skill
`sap-new-program` after this record exists.

Read `Projects/README.md` first. It owns the layout and the "one fact, one file" rules.

## 1. Ask, one question at a time

Skip anything the user already stated. Restate known values, ask only what is missing, and
validate each answer before the next question. Use options rather than free prose. Match the
user's language.

- **Project code** — exact characters as typed. `ABC`, `Abc` and `abc` are different names.
  Do not uppercase, lowercase or "fix" it. Check `Projects/README.md` and the folder names;
  if a folder with that exact name exists, stop and tell the user to load skill `sap-new-program`.
- **SID, code client, test client, language** — ask the user. If unknown, leave the field blank.
  A blank field is a pending question, not permission to proceed, and it may be filled later at
  logon with the source stated. Never infer these from `mcp.json`, a connection list, another
  project, or the folder name.
- **Transport** — not asked here. Transport belongs to each program record; do not write one
  into `project.yaml`.
- **PROG template starter** — ask one question for the project: `bundled SALV` (copy the five
  base `.abap` files and their MANIFEST lines from `reference-assets/salv/` into `prog-template/`,
  byte-for-byte; set `prog_template: project-default`) or `blank` (create an empty `prog-template/`
  and set `prog_template: none`). Never pick one silently. If the user already has a template,
  they may copy it into `prog-template/` later and change the field; record that provenance in
  the project README. Do not ask for a transport or a password — transport belongs to a program.- **RE document template starter** — ask one question: `canonical` (leave `doc_template: canonical`),
  `bundled FSD` (copy the kit RE `templates/functional-specification.md` byte-for-byte into
  `doc-template/functional-specification.md`, set `doc_template: project-default`, and record source
  hash plus copy date in the project README), or `blank` (create empty `doc-template/` and set
  `doc_template: none`). Never pick silently. A project may later overwrite `doc-template/` with an
  approved template; record provenance and hash in the project README. A selected template governs
  structure only and never overrides RE evidence, claim-class, final-acceptance or validator rules.
Never read, resolve or echo `${input:...}`, `SAP_PASSWORD`, SAP user or client values from
`mcp.json`. Passing config shape is not part of this skill.

## 2. Create from templates

```
Projects/<PROJECT>/project.yaml     from templates/project.yaml
Projects/<PROJECT>/README.md        from templates/project-README.md
Projects/<PROJECT>/prog-template/   created per the starter answer above
Projects/<PROJECT>/doc-template/    created per the RE document template answer above
```

For `bundled SALV`, resolve the kit root as in `docs/reference/salv-template.md`, copy the five
base variant files byte-for-byte, and write a `MANIFEST.sha256` containing only those five lines
from the central manifest. Never mix base with edit1/edit2. For `blank`, leave the folder empty.

For `doc_template: project-default`, verify `doc-template/` contains exactly one approved document
template and record its path and SHA-256 in the project README. Reject mixed canonical PRD and FSD
files in the same folder; stop and ask the owner which one governs. PRD is archived, so prefer FSD.
For `doc_template: none`, leave the folder empty.

Fill only what the user confirmed. Leave unverified fields empty and list them in the report.
`project.yaml` owns the system and clients; a program record pins the values it actually works
with and repeats them only when they genuinely differ. Transport is never written into
`project.yaml`.

Create `AGENTS.md` at project level from `templates/project-AGENTS.md`: scope, the system table
and the programs list. The root contract states the shared access rules once; this file adds only
what is specific to the project. Do not create `_archive/` or `_sandbox/` until there is content
to put there.

## 3. Verify

A Projects notebook can live in a git working tree or in a plain folder. Decide which one
first, from the Projects root (not from this skill's own location):

```powershell
git -C "<Projects root>" rev-parse --is-inside-work-tree
```

- **`true`** (the real notebook is inside some repository) — the record must be ignored:

  ```powershell
  git -C "<Projects root>" check-ignore -v "<PROJECT>/project.yaml"
  ```

  It must report IGNORED. If it does not, stop — a customer identifier is about to be committed.
- **exit 128, `not a git repository`** (a plain folder, e.g. a standalone SAP Projects root) —
  the ignore check does not apply. Report `NOT APPLICABLE - Projects root is not in a git work
  tree` and continue. Do not call it a pass of the ignore check and do not stop on it; nothing
  can commit the record. Never invent a repository to make the check runnable.

Re-read every file you created and confirm every filled value came from the user or a tool result.
If `prog_template: project-default`, verify the folder has one main source and every `INCLUDE`
it names exists; stop and ask the user if that check fails.

## 4. Report

List the exact files written and every field left blank. State that nothing connected to SAP and
no password was read. Next step: load skill `sap-new-program` for each program in this project.
