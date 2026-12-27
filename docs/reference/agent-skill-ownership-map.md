# Agent and skill ownership map

Status: **reference notes, data only, not policy**. This file classifies what exists on
this machine so a later discussion can edit the right objects. It creates no rule, skill,
agent or gate. It was measured on 2026-12-15 from the kit clone and the two loader roots, and
re-measured on 2026-12-28 (`.agents/skills` holds 23 folders).

**Maintenance:** update this file in the same commit whenever an agent or skill is added,
renamed or removed in the kit clone, or when the lock file gains or loses a skill. The counts
are a measurement, not a promise; re-derive them with the commands below instead of trusting
the table.

Public-safe: no host, user, client, transport or private run detail appears here.

Measurement commands: `Get-ChildItem` over `D:\abap-copilot-kit\agents`, `…\skills`,
`C:\Users\narue\.copilot\agents`, `C:\Users\narue\.agents\skills`, and
`C:\Users\narue\.agents\.skill-lock.json` (83 locked third-party skills).

## 1. Self-authored agents (4, in the kit clone)

| Agent | Home |
|---|---|
| `abap-developer-by-pongg` | `agents/` |
| `sap-abap-reverse-engineer-by-pongg` | `agents/` |
| `sap-se38-report-tester-by-pongg` | `agents/` |
| `sap-st22-dump-analysis-by-pongg` | `agents/` |

Plus one installed coordinator, also ours: `abap-auto-delivery-by-pongg` in
`~/.copilot/agents/` (backed up in the kit).

## 2. Self-authored skills (20, in the kit clone)

| Group | Skill |
|---|---|
| pingpong entry points | `pingpong-help`, `pingpong-mode`, `pingpong-partner`, `pingpong-to-spec` |
| project records | `sap-new-record`, `sap-new-project`, `sap-new-program`, `sap-program-unregister`, `sap-project-unregister` |
| reverse engineering and evidence | `sap-abap-reverse-engineering`, `sap-evidence-audit` |
| delivery and quality | `rap-lifecycle`, `clean-core-decision-gates`, `sap-data-verify`, `long-task-control`, `capture-lesson` |
| conversion | `alv-to-rap-converter` |
| maintenance | `kit-backup`, `mcp-surface-audit`, `sap-mcp-upgrade` |

Plus one installed skill, also ours: `auto-abap-delivery` in `~/.agents/skills/`
(snapshot in the kit backup).

## 3. Third-party agents installed by SAP AI Dev Toolkit (13 - do NOT edit)

`abap-developer`, `abap-runtime-debugger`, `hana-cloud-hdi-specialist`,
`rap-service-developer`, `sap-advanced-event-mesh-administrator`,
`sap-btp-infrastructure-admin`, `sap-bw-datasphere-migration-specialist`,
`sap-datasphere-developer`, `sap-devops-observability-specialist`,
`sap-integration-architect`, `sap-integration-developer`,
`sap-process-automation-developer`, `sap-solution-architect`

(They live in `~/.copilot/agents/`, are hash-tracked by the toolkit manifest, and carry
no kit namespace rule. Reinstall with their installer, never by edit.)

## 4. Third-party skills under `~/.agents/skills` (lock-tracked or hand-installed - do NOT edit)

The lock file `~/.agents/.skill-lock.json` lists **83** entries, but the folder holds only
**23** skill folders as of 2026-12-28; the rest of the lock entries are not installed (the
2026-12-28 trim took the folder from 100 to 23). The installed set is listed below. A lock
entry is not an install: re-read the folder before assuming a name exists.

| Group | Count | Installed (2026-12-28) |
|---|---:|---|
| arc-mcp/arc-1 (lock-tracked) | 13 | `convert-ui5-to-fiori-elements`, `debug-slow-sql`, `explain-abap-code`, `generate-abap-unit-test`, `generate-cds-unit-test`, `generate-rap-logic`, `generate-rap-service`, `generate-rap-service-researched`, `migrate-custom-code`, `modernize-ui5-app`, `sap-clean-core-atc`, `sap-object-documenter`, `sap-unused-code` |
| SAP community skills (hand-installed, no lock entry) | 5 | `sap-abap-reverse-engineering`, `sap-se38-report-tester`, `sap-st22-dump-analysis`, `sapui5`, `senior-abap-development` |
| sap-ui-automation setup family | 4 | `sap-ui-automation`, `sap-ui-automation-cli`, `sap-ui-automation-setup`, `sap-ui-workflow-authoring` |
| This kit (installed under `~/.agents/skills`) | 1 | `auto-abap-delivery` |

A lock-tracked skill is updated only through its own installer (`npx skills ...`), never by
editing the installed `SKILL.md`; the hand-installed and setup families have no upstream. The
status of any single name is decided by the folder and the lock file, not by this table;
re-read them before acting.

## 5. Workspace and extension surfaces (not kit content)

- ABAP Remote FS extension (`murbani.vscode-abap-remote-fs`) contributes tools such as
  `abapfs_*`; they are extension-owned, not kit content.
- The `adt://` and `abap:/repotree-v1/…` workspace roots are live SAP objects, not
  local files.

## 6. Summary

| Category | Count (measured) | Editable by this kit? |
|---|---:|---|
| Self-authored agents | 4 (+1 installed coordinator) | Yes, in the clone then reinstall |
| Self-authored skills | 20 (+1 installed) | Yes, in the clone then reinstall |
| Toolkit-installed agents | 13 | No |
| npx/GitHub-locked skills | 83 locked entries; 23 folders installed 2026-12-28 | No |
| Extension-owned tools | workspace-dependent | No |

Skill and agent counts change on every install; re-derive them instead of trusting this
table.
