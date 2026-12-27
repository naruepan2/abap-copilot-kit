# abap-copilot-kit

A reproducible VS Code Copilot setup for SAP/ABAP work. Three habits make it work:

1. **Route by task.** Choose the server by what the task needs; a fixed global priority stops
   being true the moment its top pick cannot do the job.
2. **Never guess.** Environment claims need a tool result or file read from this session. A labelled
   hypothesis is fine; a guess stated as fact is not.
3. **You decide.** The agent detects drift and proposes changes. A human approves edits and every
   durable rule.

SAP tooling changes quickly — servers update, extensions add tools, installers rewrite agents.
This kit stays honest by checking the live surface instead of accumulating instructions that were
true once.

**Windows only:** scripts run on PowerShell 5.1 and paths use `%USERPROFILE%`. Active VS Code MCP
entries prompt for the password through `${input:<id>}`; the connection launcher and Windows
Credential Manager remain the CLI and rollback path. Agent, skill and hook files are portable; the
tooling is not. See `docs/reference/arc-1.md` for the current credential and client-identity
rules, and `SETUP-NEW-MACHINE.md` for the fresh-machine setup handed to the AI.

**Contents:** [What is here](#what-is-here) · [Read first](#one-fact-worth-reading-before-anything-else) ·
[Two work modes](#two-work-modes) · [Kit skills](#kit-skills) · [Hooks](#hooks) ·
[Design](#design-in-one-diagram) · [Install](#install) ·
[Not here](#what-is-deliberately-not-here) · [Backup](#backup-and-restore) ·
[Local notebook](#the-local-notebook) ·
[Contract backup](#where-a-programs-contract-is-backed-up) · [Releasing](#releasing) ·
[Adapting](#adapting-it) · [License](#license)

## What is here

```
AGENTS.md          workspace contract: connections, access rules, session start
INDEX.md           one-screen map of the repo and of where memory lives
CHANGELOG.md       release index: one row per tag (full notes live in the tag and release)
SETUP-NEW-MACHINE.md  step-by-step fresh-machine setup handed to the AI
roster.json        delegation allowlist (read-only subagents)
agents/            shipped agents: the developer and three read-only specialists
skills/            hand-written skills for records, working mode, ABAP quality, continuity, maintenance
docs/              architecture, tool routing, ownership, anti-hallucination, memory model and decisions
docs/reference/    lookup detail kept out of memory: developer workflow, detail levels, ARC-1,
                   skills, memory setup, improvement register, idea handoff, sap-docs MCP, coedit notes
docs/auto-abap-delivery/   evidence copy of an earlier delivery package (not installed)
config-templates/  VS Code mcp.json, CLI mcp-config, settings.json and ARC-1 skeletons
memory-templates/  user profile seed
templates/         project / program / spec / notes / plan / agent-context-note templates
reference-assets/  bundled SALV template sets shared by new report programs
tooling/           verify-all, census, install-kit, context-pack, measure-context, who-locks,
                   connection + credential scripts, auth probe, workspace-sync, write gate
hooks/             shared watch-only hooks; the enforcement hook is inline in the agent
runs/              recorded delivery-run evidence kept in the repository
backup/            snapshots: self-authored agents and skills, user-memory mirror, dated pre-change backups
Projects/          local notebook, gitignored except README.md
```

## One fact worth reading before anything else

**SAP connections belong to the user, not the workspace.** MCP servers live in the active VS Code
profile's `mcp.json`; ABAP FS and ADT endpoints live in the user `settings.json`. Opening a folder
changes nothing — several systems can be reachable at the same time.

Profiles matter: a profile without its own `mcp.json` inherits the default one **only when**
`useDefaultFlags.mcp` is `true` for that profile (both current profiles have it `true`). If a server
disappears from the picker, check that flag and the active profile's MCP configuration, then reload
the window and start a new chat before declaring it broken.

A folder named after a project is a label, not a fence. Say the system and client out loud before
reading or writing anything. A workspace `.mcp.json` would pin them down, but that means copying
the whole server config, so this kit deliberately leaves it alone. `AGENTS.md` tells the agent the
same thing.

## Two work modes

- **`ABAP Developer by Pongg`** — single tasks and short changes. It routes by task, checks the
  live tool surface, keeps the write gate at the commit window, and follows the detailed
  procedures in `docs/reference/abap-developer-workflow.md` (work method, format pass, report
  contract, progress and stop). Send it one clear objective.
- **`ABAP Auto Delivery by Pongg`** — a bounded multi-object run after the requirement is clear.
  It adds run state, a client matrix, methodology and design gates, an Object Responsibility Plan,
  per-object evidence and a stop at `READY_FOR_UAT`. It never releases or imports transports and
  performs no production action. Its agent, skill and validator scripts are installed in the user
  profile and backed up under `backup/self-authored/`; they are not shipped in `agents/`.

Three read-only specialists may be delegated to through `roster.json`: reverse engineering, SE38
report replay and ST22 dump analysis. They never write SAP.

Both working agents use the same routing and evidence habits. Only the scope and gates differ.
Neither pins a `tools:` list: the session supplies whatever MCP and extension tools are currently
available, including public SAP documentation when present. Tool names are observed at runtime,
never assumed from a config file or memory.

Reports follow `docs/reference/detail-levels.md`: `terse` by default (verdict, changed numbers,
only what failed or needs a decision, `UNVERIFIED`, what was suppressed), with `full` or `raw` on
request. A closing summary is the adaptive task summary, in the user's language: optional ✅ What I
Did / ⚠️ Worth Noting / ➡️ What's Next / 💡 My Suggestions headings, only those that apply — and a
write, an error or a skipped check is never shortened.

## Kit skills

`install-kit.ps1` installs every folder under `skills/` that has a `SKILL.md`. Loader roots and
update rules are in `docs/reference/skills.md`.

| Group | Skills |
| --- | --- |
| Records | `sap-new-record` (route to project or program), `sap-new-project`, `sap-new-program`, `sap-program-unregister`, `sap-project-unregister` |
| Working mode and intent | `pingpong-partner` (thinking-partner entry point), `pingpong-mode` (alias forwarding an unattended delivery run to `auto-abap-delivery`), `pingpong-help`, `pingpong-to-spec` |
| ABAP quality and design | `sap-abap-reverse-engineering`, `alv-to-rap-converter`, `rap-lifecycle`, `clean-core-decision-gates`, `sap-evidence-audit`, `sap-data-verify` |
| Continuity | `long-task-control` (stop condition, handoff, stale evidence), `capture-lesson` (turn a finding into a durable artifact behind a human gate) |
| Kit maintenance | `mcp-surface-audit`, `sap-mcp-upgrade`, `kit-backup` |

## Hooks

The shared hooks in `hooks/` only watch. They use `~/.copilot/hooks/hooks.json` (Copilot CLI
format: `version: 1`, camelCase event names, one command entry per event); one file per event is not
supported because the loader wants a single top-level `hooks` object. `install-kit.ps1` copies the
three `*.cjs` files; `hooks.json` itself is a manual step (copy the template, resolve
`{{COPILOT_HOME}}`).

| Event | Script | What happens |
| --- | --- | --- |
| `sessionStart` | `session-drift.cjs` | reports changes in agents, skills, MCP servers and tool counts |
| `subagentStart` | `subagent-rules.cjs` | prepends namespace and evidence rules; blocks agents absent from `roster.json` |
| `postToolUseFailure` | `lesson-capture.cjs` | writes one evidence row per failed call |

A hook that injects context must reply as
`{"hookSpecificOutput":{"hookEventName":"<event>","additionalContext":"…"}}`; a top-level
`additionalContext` is dropped. For `sessionStart`, a fresh `takenAt` in
`~/.copilot/state/surface.json` proves it fired.

The delivery agent also declares an inline `PreToolUse` hook pointing at
`<kit>\tooling\aad_write_gate.py`. Instructions guide; this hook enforces. It denies transport
release, import, delete, service publication, production writes and write targets outside
`Z*`/`Y*`/`$TMP`/`TEST_DEMO*`. It is deliberately narrow and fails open on an unreadable payload;
it is not a full permission boundary, so the agent body still governs every write. A denial stops
that call — reconcile and replan, never rephrase to slip past it.

## Design in one diagram

Route → gate → capture → promote:

```mermaid
flowchart LR
    U(["Your request"]) --> R{"Route"}
    R -->|"single task"| D["ABAP Developer<br/>read · change · verify"]
    R -->|"bounded run"| A["ABAP Auto Delivery<br/>client matrix · gates · evidence"]

    subgraph SESSION["In this session"]
        direction TB
        D --> W["Work"]
        A --> W
        W --> L["Finding worth keeping<br/>still in context"]
    end

    subgraph DELEGATE["Optional: read-only subagents"]
        direction TB
        D1["reverse engineering"]
        D2["SE38 replay"]
        D3["ST22 dump"]
    end
    D -.->|"allowlisted only"| DELEGATE
    A -.->|"allowlisted only"| DELEGATE
    DELEGATE --> L

    L --> C["capture-lesson<br/>choose by half-life"] --> H{"HUMAN GATE<br/>exact diff + approval"}

    subgraph STORE["Durable homes"]
        direction TB
        M["User memory<br/>every request"]
        P["Repo memory<br/>on demand"]
        Q["Agent / skill rule<br/>routing or safety"]
    end
    H -->|"approve"| STORE
    H -->|"decline"| X["Nothing — ephemeral"]

    classDef gate fill:#fff3cd,stroke:#b8860b,color:#000,stroke-width:2px
    classDef mem fill:#e8f4ff,stroke:#2f6fa8,color:#000
    classDef task fill:#eef7ee,stroke:#3a7d3a,color:#000
    class H gate
    class M,P,Q mem
    class D,A,W task
```

Both memory layers live outside this repository: user memory in the VS Code user data folder,
repo memory in each workspace. Copying them here would create a second version nothing reads.
The design is documented once in [`docs/memory-model.md`](docs/memory-model.md) with its
adopt/reject/defer decisions in [`docs/memory-decisions.md`](docs/memory-decisions.md);
external ideas and their status are in
[`docs/reference/improvement-register.md`](docs/reference/improvement-register.md).

Capture is a skill rather than a hook on purpose: the failure hook has not produced a ledger in
this harness, so the loop runs while the finding is still fresh in context.

## Install

Let the scripts do the copying. What remains needs a decision or a real value.

```powershell
powershell -File tooling\install-kit.ps1 -Check     # preview only
powershell -File tooling\install-kit.ps1           # copy what is missing
powershell -File tooling\verify-all.ps1            # is anything wrong?
powershell -File tooling\census.ps1                # what exists, and what no gate reads?
```

`install-kit.ps1` copies the shipped agents, tooling files, whole skill folders and the three hook
scripts, and writes the kit-root pin `~/.copilot/state/kit-root.txt`. Re-running is safe; it will
not overwrite a live file that differs unless you pass `-Force`. It locates the kit through
`$env:ABAP_KIT_ROOT`, then a saved `kit-root.txt`, then the parent of `tooling\`. `roster.json` and
`hooks.json` are left as human decisions and are never overwritten or created.

Both checks only read and exit non-zero on a problem. `verify-all` prints `SKIP` with a reason
instead of pretending to pass. `census` names artifacts nothing accounts for — earlier rounds
looked clean while backup files outside the repository held internal hostnames, beyond the reach
of `git ls-files`. Add `-Detail full` to either script for the full list.

### Steps

1. **Agents, tooling, skills, hooks, roster.** `install-kit.ps1` copies `agents/*.agent.md` to
   `~/.copilot/agents/`, tooling `.ps1`/`.js`/`.json` files to `~/.copilot/state/`,
   `skills/<name>/` subtrees to `~/.copilot/skills/`, and the three hook scripts to
   `~/.copilot/hooks/`. It walks folders, so a skill added later needs no list edit; skills load
   only in a fresh chat. Then copy `roster.json` to `~/.copilot/roster.json` yourself and edit it
   as the allowlist — an agent absent from it is not delegatable.
2. **MCP servers.** Copy `config-templates/mcp.json.template` to the active profile's `mcp.json`
   and fill every `{{PLACEHOLDER}}`. It is JSONC; remove comments if your editor objects.
3. **Credentials.** Keep secrets out of JSON. In VS Code use `${input:<id>}` (one input per logon,
   id distinct per client); the CLI has no Quick Input, so it uses a named connection plus the
   launcher and Windows Credential Manager. Never put a literal password in `env`.

   ```powershell
   tooling\sap-connection.ps1 -Add -Name example-100 -Url https://example.invalid:44300 -Client 100 -User <sap user>
   powershell -ExecutionPolicy Bypass -File tooling\sap-secret.ps1 -Set -Key example-100_SAP_PASSWORD
   ```

   `-Set` stores the CLI value in Windows Credential Manager. The launcher template remains for
   CLI use and rollback; active VS Code entries start ARC-1 through `npx -y arc-1@latest` and
   take the password from `${input:<id>}` instead. Leave policy switches such as
   `SAP_ALLOW_WRITES` and `SAP_ALLOWED_PACKAGES` in `env`, and never set `SAP_URL` or `SAP_USER`
   twice — the audit checks both files for that.

   When a script spawns a process, use the interpreter's full path; a bare `powershell` can fail
   with `ENOENT` under a trimmed `PATH`, and the only symptom is that server tools never appear.
   The scripts themselves use `$PSHOME`.

   At startup `sap-auth-probe.js` checks the launcher's stored password (CLI path only). `OK`
   starts normally; `STALE` opens the Windows prompt, saves the new value and retries; `UNKNOWN`
   (network, TLS, server down) reports once and starts, because a broken network is not a bad
   password. The prompt times out after `-PromptTimeoutSec` (default 180 seconds).

   With several SAP servers configured, do not infer a client from the tool name or picker. Read
   the identity through the same tool prefix; if it does not name the client, ask the owner or the
   toolkit developer. Full rule: `docs/reference/arc-1.md`.

4. **Settings and profile (optional).** Merge `config-templates/settings.json.template` into your
   own `settings.json`; do not overwrite. Keep `memory-templates/user-profile.md` short — user
   memory loads on every request.
5. **Workspace contract (optional).** Opening this repository as a workspace brings `AGENTS.md`
   into every request; delete it if you only want the files.
6. **Hooks (optional).** The installer already copies `hooks/*.cjs` to `~/.copilot/hooks/`. Copy
   `hooks/hooks.json.template` to `~/.copilot/hooks/hooks.json` and replace `{{COPILOT_HOME}}`.
   Run `node --check <file>` on each script and enable events one at a time.

### Skills without cloning

```powershell
npx skills add naruepan2/abap-copilot-kit -s capture-lesson -g
```

Agents, tooling and templates still come from the clone.

## What is deliberately not here

| Excluded | Why |
| --- | --- |
| Installed agents and skills | owned by their packages; reinstall rather than copy |
| `mcp.json` with real values | contains hostnames, users and CA paths |
| `settings.json` | contains an ADT token |
| `.skill-lock.json` | absolute paths and hashes from one machine |
| Memory contents | may contain system identifiers and business data |
| `Projects/<PROJECT>/…` | customer SID, client and transport numbers |
| `Projects/_routing.local.md` | which server reaches which system and client |
| Live `hooks/*.json` | machine-specific absolute paths |

**No tracked file names a customer, host or user.** Routing tables state only what a server may
do; the machine-specific mapping lives in gitignored `Projects/_routing.local.md`, which the agent
reads before its first SAP call. The audit pulls sensitive patterns from the gitignored connection
store at run time and checks history as well as the working tree — a working-tree-only scan once
missed this kind of leak for many commits. One-off values belong in
`tooling/verify-patterns.local.txt` (gitignored, one value per line).

**If a value could identify a customer, system, person or session, it goes in a gitignored file;
the tracked file only says where to look.**

A fresh clone provides the tracked files, not a working SAP connection, memory or project records.
Use `git ls-files` for the exact list; counts written in prose go stale.

## Backup and restore

`backup/self-authored/MANIFEST.md` is the allowlist for a byte-for-byte snapshot of self-authored
agents and skills. It excludes credentials, MCP config, connection details, customer projects and
third-party installer content. Live files remain authoritative.

The `kit-backup` skill is user-invoked and offers `verify` (read-only hash comparison),
`snapshot` (refresh after showing the file list) and `restore` (per-file diff and approval). It
never changes SAP state or configuration, and never overwrites a live file during verification.

Beside the self-authored snapshot, `backup/` keeps dated pre-change snapshots (`backup/2026*/`)
and a sanitized `backup/user-memory/` mirror of live user memory. Nothing in `backup/` loads at
runtime.

## The local notebook

`Projects/` is a notebook, not a boundary: it selects no SAP system and restricts no tool.
`Projects/README.md` is the convention; project records are gitignored and never committed.

- A **project** has `README.md`, `AGENTS.md` and `project.yaml` (plus `_archive/` and `_sandbox/`
  work folders). `project.yaml` may set `prog_template` (`none` or `project-default`) and
  `doc_template` (`canonical`, `project-default` or `none`) to point at that project's own
  template folders; `sap-new-project` asks for both and records the choice in the project README.
- A **program** has `README.md`, `AGENTS.md`, `program.yaml` (pins the target system and clients),
  `CHANGELOG.md` (one row per activated change, newest first), `spec.md` at the program root and a
  `spec/` folder (`INDEX.md`, `notes.md`, `source/`). `.baseline/` holds pre-activation source,
  one file per object per transport request.

`prog-template/` holds a project's single classic report template set — the bundled YSMILE SALV
base (`reference-assets/salv/`) or a blank shell. `doc-template/` holds the approved
reverse-engineering document set: the canonical `TECHNICAL_SPECIFICATION` plus an opt-in
`FUNCTIONAL_SPECIFICATION` that follows the official reverse-engineered FS structure. PRD is a
logical archive, not a selectable option; `HTML` is one combined, evidence-shared rendition with
TS/FSD × TH/EN panels. Shape rules, dynamic section policy and validation live in
`sap-new-project`, `sap-new-program`, the RE skill and the improvement register, not here.

## Where a program's contract is backed up

`Projects\<PROJECT>\<PROGRAM>` is gitignored because it holds customer identifiers, so its
contract had no history or off-machine copy. `tooling/workspace-sync.ps1` mirrors it into a second
private repository using an **allowlist**:

| Mirrored | Never mirrored |
| --- | --- |
| `README.md`, `AGENTS.md`, `project.yaml`, `program.yaml`, `CHANGELOG.md`, `spec.md` | `spec\source\**` — the functional document |
| `spec\INDEX.md`, `spec\notes.md`, `spec\spec.md`, `spec\CHANGELOG.md` | `.baseline\**` — captured customer source |
| `manifest.json` (sha256, bytes, lines) | anything else |

An allowlist means a file type nobody has named yet is not mirrored, so nothing leaks by default.
The functional document stays out; its integrity is still watched through `spec_lines` and
`spec_bytes` in `program.yaml`, and `-Check` reports a changed version.

```powershell
tooling\workspace-sync.ps1 -Workspace <clone>            # preview
tooling\workspace-sync.ps1 -Workspace <clone> -Check     # drift, exit 1 if any
tooling\workspace-sync.ps1 -Workspace <clone> -Write     # copy and refresh manifest
```

`-RepoMemory <path>` also includes per-workspace memory recursively. This is a backup, not a move:
VS Code keeps reading the live folder. Passwords and tokens are refused; customer names are
expected. Hashes fold CRLF→LF and strip BOM, and the mirror pins `eol=lf`, so editor line endings
do not look like real changes.

## Releasing

`CHANGELOG.md` is an index: one row per tag with date, short theme and peeled commit. Full notes
live in the tag annotation, the GitHub release body and `~/.copilot/backups/release-notes-<tag>.md`
(the copy of record) — not in the index, where a second copy would drift. The release flow:

```powershell
$last = git describe --tags --abbrev=0
git log --oneline "$last..HEAD"              # notes are written from these commits
# write ~/.copilot/backups/release-notes-vNEXT.md, then add the CHANGELOG.md row in one commit
git tag -a vNEXT -F notes.txt                # tag body = the notes, minus the footer
git push origin main vNEXT
gh release create vNEXT --title "vNEXT — <theme>" --notes-file "$env:USERPROFILE\.copilot\backups\release-notes-vNEXT.md"
```

Audit 9d compares a tag with its notes file; 9f checks that every tag has a row and every row names
a real tag. Never rewrite a released tag — fix forward. The most recent release is the top row of
the changelog and the latest GitHub release.

## Adapting it

Keep these ideas if you keep nothing else:

- **Allowlist, not denylist.** A newly installed agent becomes delegatable only after a human says
  so.
- **Ownership by hash.** Compare with the installer manifest; file names can lie.
- **Capture stays separate from action.** A logged failure never rewrites a rule by itself.
- **One home per rule.** A duplicated table is not backup — it is a drift waiting to happen.
- **Enforce at the right layer.** Prompts guide; hooks and validators decide what can pass.
- **Set the target before the first edit.** For a measurable change name the metric, baseline and
  target; one attempt is one hypothesis, and the target is never moved silently.

## License

MIT. Adapt the agent and skill files freely. Third-party names (SAP, ABAP, RAP, ARC-1) belong to
their owners; this repository is not affiliated with or endorsed by SAP SE.
