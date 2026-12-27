# Skills — inventory reference

Read on demand. The rules that must apply in **every** session stay in user memory; this file
holds the counts and family tables you need only when updating or auditing skills.

Counts drift whenever an installer runs. Regenerate them; never quote a number from here
without checking first.

```powershell
@("$env:USERPROFILE\.agents\skills","$env:USERPROFILE\.copilot\skills") | ForEach-Object {
  (Get-ChildItem $_ -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }).Count
}
```

## Where each family lives

Installed counts, measured 2026-12-28: `~/.copilot/skills` 37 folders, `~/.agents/skills` 23
folders, `~/.agents/.skill-lock.json` 83 entries. By family: `~/.agents/skills` holds 13
arc-mcp/arc-1 skills, 5 hand-installed SAP skills, 4 sap-ui-automation setup skills and 1 kit
skill; `~/.copilot/skills` holds 20 kit skills, 11 SAP AI Dev Toolkit manifest skills and 6
other installed skills. `tooling/verify-all.ps1` section 5f compares these and the counts
written in `agent-skill-ownership-map.md` with the live roots and the toolkit manifest, so a
changed root fails the gate until the docs are updated.

| Family | Location | Lock-tracked | Installed 2026-12-28 |
|---|---|---|---|
| arc-mcp/arc-1 | `~/.agents/skills` | yes | yes |
| SAP AI Dev Toolkit | `~/.copilot/skills` | **no** | yes |
| sap-ui-automation setup family | both roots | **no** | yes |
| No upstream source (hand-installed) | `~/.agents/skills`, `~/.copilot/skills` | **no** | yes |
| Hand-maintained in this kit | `~/.copilot/skills`; `auto-abap-delivery` in `~/.agents/skills` | **no** — edited by hand | yes |
| mattpocock/skills (`skills/engineering/*`, `skills/productivity/*`) | lock entry only — not installed | yes | no |
| JuliusBrussee/caveman | lock entry only — not installed | yes | no |
| DietrichGebert/ponytail | lock entry only — not installed | yes | no |

## `~/.copilot/skills-disabled/` — parked on purpose

Every skill's `name` + `description` loads into **every** request. `disable-model-invocation: true`
suppresses automatic selection — the skill is offered only when named — but this harness still
showed all three such descriptions in the loaded list (measured 2026-11-16 from this session's
transcript), so do not claim a token saving from that flag alone. 6 installed skills declare it as
of 2026-12-28: the kit's five user-invoked entry points (`kit-backup`, `pingpong-help`,
`pingpong-mode`, `pingpong-partner`, `pingpong-to-spec`) and `sap-mcp-upgrade`. A skill that
is irrelevant to the current work still costs tokens forever. On 2026-11-14 these eleven were moved to
`~/.copilot/skills-disabled/`, saving roughly 750 tokens per request:

`btp-platform-administration`, `bw-datasphere-migration`, `cloud-alm-operations`,
`datasphere-administration`, `datasphere-development`, `hana-cloud-inspection`,
`hana-cloud-native-development`, `hana-cloud-validation`, `integration-suite-delivery`,
`process-automation-development`, `sap-integration-architect`. `sap-webgui-fallback` joined the
parked folder on 2026-12-18 (the sap-gui / webgui MCP server is no longer configured).

To use one: move the folder back into `~/.copilot/skills/` and start a new chat. A toolkit
reinstall may recreate them in the live root — move them out again rather than deleting them, so
a future reader can see they were parked rather than lost. A copy of all eleven is at
`~/.copilot/docs/archive/skills-disable-2026-11-14/`.

The hand-installed skills with no upstream, installed on 2026-12-28: `sapui5`,
`senior-abap-development`, `sap-abap-reverse-engineering`, `sap-se38-report-tester`,
`sap-st22-dump-analysis`. Two more (`sap-abap`, `sap-abap-cds`) were removed when `~/.agents/skills`
was trimmed to 23 folders on 2026-12-28. Nothing updates them, so edits survive; keep a copy if an
edit is large.

Extension-provided skills are a fourth source and are not user-managed: ABAP Remote FS ships 13,
plus Pylance, TypeScript, and VS Code built-ins.

## Update coverage

Against `~/.agents/.skill-lock.json`:

- `npx skills update -g -y` refreshes **only** skills that are both lock-tracked and installed.
  Lock entries for uninstalled skills are stale — never assume a lock entry means present.
- Toolkit skills are refreshed only by **reinstalling** (`npm i -g sap-ai-dev-toolkit`); the
  `skills` CLI never touches them.
- None of `~/.copilot/skills` is lock-tracked, so `skills update` does nothing for it.
- Edits to a lock-tracked skill are overwritten on update. To customise, copy it to a new folder
  name instead of editing in place.

Recount the lock:

```powershell
@((Get-Content "$env:USERPROFILE\.agents\.skill-lock.json" -Raw | ConvertFrom-Json).skills.PSObject.Properties).Count
```

The original one-liner ended in `.PSObject.Properties.Count` without the `@()`. Measured: that prints
83 lines of `1` rather than one number, because `.Count` enumerates a property collection in
PowerShell 5.1 and each entry reports its own count.

Regenerate any name list rather than trusting a table:

```powershell
(Get-ChildItem ~/.agents/skills -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }).Name
```

## `~/.claude/skills` is not a Copilot loader root

It looks like one and holds real skill files, but Copilot does not load it. A skill that exists
only there is unreachable until it is copied into `~/.agents/skills` or `~/.copilot/skills`.
Check for this whenever a skill "exists but never activates".
