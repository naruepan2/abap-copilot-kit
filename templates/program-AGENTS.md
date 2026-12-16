# <PROGRAM> rules

## Scope

- level: program
- Part of project `<PROJECT>`; read/write inside this folder only.
- Anything outside this folder (including other programs of `<PROJECT>`) needs explicit user
  permission.
- SAP is on-demand: **never connect at session start**. Confirm the target before any call.

## System

| Item | Value |
|---|---|
| System | <SID> |
| Code client | <client> (ADT) |
| Test client | <client> (SAP GUI) |
| Transport | <TR, or `none yet - question in spec.md`> |

## Constraints

- State the program-specific constraints: which objects may change, which must not, and what
  must never run in which client.
- Never modify SAP standard code.

## Deploy

State whether deploy is approved and under what conditions (pre-approved end to end, or ask
first). Name what must not be written.

## Session start

1. Read `program.yaml` and this file.
2. Read `spec.md` - the requirements and the open questions are the scope.
3. Read `README.md` for status and `CHANGELOG.md` for what was already deployed.
4. Confirm the SAP target and scope, then ask before reading or writing anything outside this
   program.

<!--
The project AGENTS.md and the root AGENTS.md already state their rules. This file adds only what is
specific to this object. Do not copy the parent rules here.
-->
