# <PROJECT> rules

## Scope

- level: project
- Read/write inside `<PROJECT>`: allowed, targeted only.
- Read/write another project: require explicit user permission.
- Local `_archive` and `_sandbox` belong to this project.
- Shared read-only: `project.yaml`, the framework, the memory card.

## System

| Item | Value |
|---|---|
| System | <SID> (<description>) |
| Code client | <client> (ADT) |
| Test client | <client> (SAP GUI) |
| Transport | per program - see each `program.yaml` |

## Programs

- [<PROGRAM>](<PROGRAM>/README.md) - one-line purpose

## Conventions

Rules every program in this project follows. They are **project rules, not SAP rules** - another
project may choose differently - so they live here, not in the shared knowledge base.

- Add a convention here with its date and the decision behind it.

## Deploy

State the deploy policy for this project (who approved it, and what may be written or
activated without a new approval). Program-specific details live in each program's `AGENTS.md`.

## Session start

1. Read `project.yaml`.
2. Read the program `AGENTS.md`, `program.yaml` and `spec.md` if working in a program.
3. Confirm the scope and target; ask before reading or writing outside `<PROJECT>`.

<!--
The root AGENTS.md states the shared access rules once. This file adds only what is specific to
this project: scope, system, conventions, deploy policy. Do not copy the root rules here.
-->
