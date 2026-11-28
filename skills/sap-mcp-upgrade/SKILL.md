---
name: sap-mcp-upgrade
description: >-
  User-invoked only: compare each mcp.json MCP server's local version with the
  newest available version, list only new versions (not VS Code extensions),
  then ask which MCP to update or whether to update all available. Skills are
  reported separately. Read-only detect; no install, config edit or restart
  without approval.
disable-model-invocation: true
---

# SAP MCP upgrade

This is a user-invoked maintenance procedure, not an automatic updater. It never
selects a server, package or skill on the model's own initiative. Show the facts
first; ask second; change nothing until the user answers.

## Boundaries

- Owns: MCP servers declared in `mcp.json`, their installed npm packages, and
  skills in the two user roots.
- Does not own: VS Code extensions (a different discovery surface), SAP systems,
  credentials, hosts, users or connection names.
- Upgrade candidates are MCP servers declared in `mcp.json` only. MCP servers
  contributed by VS Code extensions update through their extension: list them as
  Excluded, never as candidates or as part of "upgrade all".
- Default mode is DETECT. APPLY happens only for items the user names.
- Never auto-install, auto-pin, auto-restart or edit an installer-owned `SKILL.md`.

## 1. DETECT — read-only, do not mutate

1. Read the source snapshot `docs/reference/mcp-server-sources.md`. It is a
   snapshot, not a registry — enumerate the live config again every run.
2. Enumerate `mcp.json` servers (VS Code user config and, where relevant, the
   Copilot CLI config). These are the only upgrade candidates. Classify each
   launch shape: pinned npm package, unpinned `npx`/`github:` spec, hosted HTTP,
   or launcher script. Never guess a repository from a server key or a tool name;
   an unknown source stays `UNVERIFIED SOURCE`. Enumerate extension
   `mcpServerDefinitionProviders` separately and carry them only into the
   Excluded list, never into the candidate table.
3. Enumerate skills from both roots (`~/.copilot/skills`, `~/.agents/skills`).
   Read only `name` and `description`; do not load whole skill bodies into
   context.
4. For every candidate, establish a **local version** first: installed
   `package.json` for a pinned npm package, the resolved version in the local
   npm/uv cache or the Copilot CLI config for an unpinned spec, or `NOT_LOCAL`
   when no local copy exists. Then read the newest available version from the
   matching GitHub release or registry (`latest`). A hosted service has no local
   version to compare: report its upstream release but state that the deployed
   endpoint version was not queried.
5. Compare the two. A candidate goes into the checklist only when a newer
   version is available, including an unpinned spec whose local version is older
   or unknown (`NOT_LOCAL`): that is still a real upgrade to a known version.
   Up-to-date, hosted-only and unverified-source candidates go into a separate
   not-in-checklist list with a reason; never silently drop a failed check.
6. Group by resolved package identity. Two server entries backed by one package
   are one candidate, not two. For every candidate record: key, launch class,
   source, local version, available version, upgrade method, evidence path, risk
   and whether a newer version exists.

Completion: every candidate is an `mcp.json` server; extension-provided servers
appear only in the Excluded list; nothing was installed, pinned or restarted.

## 2. SHOW — mandatory before asking

Present these tables first, in this order. **Only MCP servers from `mcp.json` are
candidates.** Extension-provided servers go under Excluded, never in a checklist.

### Version checklist — new versions only (mcp.json servers outside extensions)

| check | MCP server (`mcp.json` key) | local version | new available | source | evidence | upgrade method | status | safe order |
|---|---|---|---|---|---|---|---|---|

List **only** rows where `new available` is newer than `local version`, or where
the local version is `NOT_LOCAL` and a version is available. Number `check` 1..N
for every listed row; all of them are selectable in SELECT. One row per resolved
package identity, not per server key.

### Not in checklist — no new version or not comparable

| MCP server (`mcp.json` key) | reason |
|---|---|
| (enumerate live) | `UP_TO_DATE` / `HOSTED_ONLY` / `UNVERIFIED_SOURCE` — say which and why |

Every candidate not in the checklist appears here, so a missing version check
stays visible instead of looking like an up-to-date server.

### Skills — reported, never part of "upgrade all MCP"

| skill | current | available | evidence | status |
|---|---|---|---|---|

### Excluded — provided by VS Code extensions

| server | why excluded |
|---|---|
| (enumerate live from extension manifests) | updates with its extension; out of scope |

Rules for the tables:

- `source` is the repository or registry URL actually checked, not a guessed one.
  Unknown source reads `UNVERIFIED SOURCE` with the reason.
- `evidence` names where each version came from: installed `package.json` path,
  GitHub release page, npm registry metadata, or the hosted endpoint's own
  health/status response. Two versions need two evidence references.
- `status` is `UPDATE_AVAILABLE` for every checklist row; the not-in-checklist
  list carries `UP_TO_DATE`, `HOSTED_ONLY` or `UNVERIFIED_SOURCE` with a reason.
- State the check date and that live `tools/list` is authoritative for the tool
  surface, not for package version.
- Do not hide a failed or missing check. `UNVERIFIED` is a result, not a blank.
- Compute the safety order as data; selection happens in SELECT.

If the user asks only to check versions, stop after these tables. If the
checklist has no rows, report that no new MCP version is available and stop
there — do not ask a scope question with nothing to select.

## 3. SELECT — one radio, then one checkbox

Ask **one** radio question. It covers MCP servers from the checklist only; skills
and extension-provided servers are never in "upgrade all":

```text
Which MCP would you like to update? (mcp.json servers only)
 ○ (suggested) Select which MCP to update — tick exact checklist rows next
 ○ Upgrade all available MCP servers — every checklist row, in safe order
 ○ No upgrade — stop after the SHOW tables
```

Every checklist row is a selectable new version. Choosing `Select which MCP`
lets the user update an exact subset; choosing `Upgrade all available MCP
servers` applies the whole checklist. The two choices must both be offered.

Compute the **safety order automatically**; do not ask the user to reorder it.
It is already recorded in the checklist's `safe order` column; the class reasons
are:

| safety class | order | reason |
|---|---|---|
| installer package | first | installed skills come from this package |
| independent npm package | middle | no dependency on other selected items |
| `mcp.json` edit (pinning) | last | affects restart; skipped if an earlier item fails |
| hosted / UNVERIFIED / grouped | not in sequence | no local action, or no confirmed version |

If the user chose `Select which MCP`, ask **one** follow-up checkbox listing the
checklist rows by `check` number and server key, in safe order. Every option must
state the command, local → new version, backup path, rollback command and restart
need. Currently unpinned rows offer pinning to the shown version; skill and
extension-provided servers are absent from the checkbox.
Selecting a `mcp.json` pin row **is** the approval for that config edit — the
checkbox shows its backup and rollback, so do not ask a third question.

`No upgrade` or a blank answer: stop. A "yes" to the SHOW tables alone is not
consent to apply.

At most two questions total. Never ask the user to choose the order.

## 4. APPLY — approved items only

- Apply **one item at a time** in the auto safety order. Never run two npm global
  installs in parallel; they share `node_modules`.
- Save the old version and the relevant config backup before each item.
- Pinned npm package: upgrade only to the version shown in the table. If the
  available version changed since the table, stop and show the table again.
- Unpinned `npx`/`github:` spec: pinning in `mcp.json` is allowed here only when
  that exact row was selected in the checkbox; the checkbox itself carried the
  backup, rollback and restart notice.
- Hosted service: no local upgrade exists. Report only.
- Skills from an installer update through that installer's package, never by
  editing the installed `SKILL.md`. Kit skills update from the kit clone plus
  `install-kit.ps1`.
- Write a checkpoint after each item: applied / failed / not attempted. Stop on
  the first failure; never continue to the next item.
- If rollback is later requested, revert in **reverse** apply order.

## 5. VERIFY

For each applied item:

- re-read the installed `package.json` or skill folder and compare with the
  target version shown before approval;
- ask the user to reload the MCP server/host, then confirm through `tools/list`
  that the tools still resolve. The MCP host decides when a server reloads; this
  skill does not restart it.
- On mismatch: stop, show the rollback command and ask before reverting.

## 6. REPORT

`terse` by default: verdict, rows changed with versions before/after, what was
skipped, and what remains `UNVERIFIED`. Never report a failed or unrun upgrade as
success.

## Reference

- `docs/reference/mcp-server-sources.md` — source map, version identity and the
  dynamic discovery protocol this skill follows.
