---
name: pingpong-help
description: >-
  User-invoked help router for this kit: when asked what a skill or agent is for,
  reads the repo inventory and reports purpose and invocation. With no arguments
  it asks one clarifying question instead of guessing. Pointer only; no rules restated.
disable-model-invocation: true
---

# Pingpong help — repo inventory router

User-invoked help entry point, not a second rule surface and not a hard gate. It
reports what exists in **this repo only**. It does not restate or override the
rules in `pingpong-partner`, `pingpong-mode` or any other skill. If this file
disagrees with a skill's own `SKILL.md`, that skill wins.

## One home for the rules

- Thinking-partner behaviour and autonomy: live user memory `idea-intake.md`.
- Continuity map and vocabulary: `docs/reference/idea-handoff.md` §2.
- Status and provenance for kit improvements: `docs/reference/improvement-register.md`
  followed by `docs/memory-decisions.md`.

Nothing here overrides those files. A remembered skill name stays `UNVERIFIED`
until it is read from disk.

## Scope — repo only

Inventory sources, all under the kit clone:

- `skills/*/SKILL.md` — frontmatter `name` and `description`, plus an
  `## Invocation` or `## When to use` section when the file has one.
- `agents/*.agent.md` — agent purpose and ownership boundary.
- `docs/reference/improvement-register.md` — status and APPLIED hash when the
  user asks "is this implemented?".

Do not read or report skills from `~/.agents/skills` or `~/.copilot/skills`.
Installed roots are deployment targets, not rule homes; a name found only there
is out of scope and must be reported as `UNVERIFIED`, never as a kit skill.

## Invocation

Read the arguments exactly as typed. Do not infer a topic from context or from
a previous question.

### No arguments, or only whitespace

Do not guess. Ask the user **one question at a time**, with options rather than
free prose, in the user's language. Restate anything already known; ask only
what is missing. Use the same pattern as `sap-new-project` §1.

First question:

> อยากให้ help เรื่องไหน? เลือก 1 ข้อ: `skill ทั้งหมด` / `pingpong` /
> `project records (sap-new-*)` / `RE` / `ABAP quality & design` / `continuity` /
> `kit maintenance` / `agents` / `technical spec` / `ตัวอย่าง prompt`

Then branch:

- `skill ทั้งหมด` — list the real `skills/*` names read from disk, one line each
  with the purpose from that file's frontmatter. Do not add commentary.
- a named category — list only the matching skills/agents from the inventory.
  Group names follow the *Kit skills* table in `README.md`; membership is still
  read from each `SKILL.md` on disk.
- `pingpong` — include `pingpong-to-spec` when present on disk: a manual,
  user-invoked ABAP Technical Specification refresh; it confirms the target,
  captures three intent lines (goal / success / out) before reading source,
  then asks for one reference source (local files or live SAP via ADT) and a
  layout, writes Markdown only, and never writes SAP. Its recommended diagram
  layout is
  `skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md`.
  Unlike `pingpong-partner`, `pingpong-mode` and `pingpong-help`, it is not a
  pointer skill: it owns its procedure.
- `technical spec` — read `skills/pingpong-to-spec/SKILL.md` from disk and
  report its sections in order (§0 to §6, including §1b intent capture). Do
  not point at the RE canonical template unless the user asks about
  `sap-abap-reverse-engineering`; that is a different skill.
- a specific skill name the user typed — verify it against disk before answering.
  If the name is not present, say so and offer to list the real names.
- `ตัวอย่าง prompt` — read `examples.md`, then ask which example category.

Stop after each question and wait for the answer. Never answer two branches at
once. If the answer is not in the inventory, stop and report `UNVERIFIED`.

### With arguments

Resolve the argument against the repo inventory. For each matched item report:

1. What it is for (from that item's own file, not from memory).
2. How to invoke it (user-invoked `/name`, or skill-loaded by trigger).
3. Which reference to load next, if the item names one.

Demand-load `examples.md` only when the user asks for suggestions or examples.
Do not emit the examples unprompted. Never claim a name exists without a disk
read that proves it.

## Ownership boundary

Kit-owned, same family as `pingpong-partner` and `pingpong-mode`. Edit in the kit
clone, reinstall with `install-kit.ps1`, and include it in the kit-backup
allowlist. Do not copy or edit the owner's OpenCode command repository.
