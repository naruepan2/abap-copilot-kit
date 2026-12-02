# ARC-1 — operating reference

Read on demand. The rules that must apply in **every** session stay in user memory; this file
holds the detail you need only when updating or debugging ARC-1.

## Keeping it current — one command

```powershell
powershell -ExecutionPolicy Bypass -File ~\.agents\arc1-update.ps1 -CheckOnly  # report only
powershell -ExecutionPolicy Bypass -File ~\.agents\arc1-update.ps1            # update
```

Reports drift for all three layers, updates skills, and detects the VS Code file lock on the
plugin package instead of failing. `-InstallSchedule` registers a Windows task (Sundays 09:00).
ARC-1 ships every 1-3 days; **monthly** is plenty.

## Three separate layers — do not confuse them

| Layer | Where | Updated via | VS Code may be open? |
|---|---|---|---|
| **MCP runtime** | `npx -y arc-1@latest` (npm) | nothing — `@latest` self-resolves on next start | yes |
| **Plugin package** | `~/.copilot/installed-plugins/arc-1/arc-1` | `copilot plugin update arc-1@arc-1` | **NO — os error 32** |
| **Skills** | `~/.agents/skills/<name>/` | `npx -y skills@latest add arc-mcp/arc-1 -g -y -s "*"` | yes |

- Plugin version is tracked in `~/.copilot/config.json` (`installedPlugins[].version`).
- No git clone exists — it is a marketplace snapshot (`source_sha`), so `git pull` is not an
  option.

## Gotchas (verified)

- **`copilot plugin update` fails while VS Code is open** — "os error 32 … used by another
  process" on `~/.copilot/installed-plugins/arc-1/arc-1`. Close all VS Code windows first.
- **`npx skills update` only sees skills listed in `.skill-lock.json`.** Manually copied skills
  are invisible to it ("No installed skills found matching: …"). Use `skills add` — it
  overwrites.
- The skills CLI log is polluted by an unrelated broken skill at
  `~/AppData/Local/hermes/skills/email-automation/SKILL.md` (YAML parse error). Filter output.
- Upstream `arc1-cursor-regression` has a YAML frontmatter parse error → silently skipped.
- After a server restart the feature cache clears: the first `SAPManage(action="features")`
  returns "No features probed yet". Run `action="probe"` once.

## TLS: self-signed SAP cert → every call fails as "network error"

Symptom: every `SAPManage(action="features")` returns `available:false, "network error"`.

Diagnose, in this order:

1. `Resolve-DnsName <host>` → resolves
2. `Test-NetConnection <host> -Port <port>` → succeeds
3. `curl.exe -s .../sap/bc/adt/discovery` → `http_code=000` (TLS trust failure)
4. `curl.exe -sk ...` → `http_code=200` ← confirms TLS trust, not connectivity

**Fix — never set `SAP_INSECURE=true`.** It accepts any certificate and masks a MITM.

```jsonc
"SAP_INSECURE": "false",
"NODE_EXTRA_CA_CERTS": "<absolute path to your CA bundle .crt>"
```

The live value lives in `%APPDATA%\Code\User\mcp.json`, which is gitignored — copy it from there
rather than from this document, so this file never becomes a second copy of a machine-specific
path. Restart after an env change. A working `abapfs` does **not** prove the ARC-1 host is fine —
they can point at different landscapes.

## PowerShell 5.1 constraints (this machine)

- No inline `if` expression: `(if($x){1}else{2})` is a parse error — assign to a variable first.
- No `??`. Here-strings with braces get mangled inline.
- `~/.copilot/config.json` starts with a `//` comment line, so `ConvertFrom-Json` needs it
  stripped first.
- Long multi-line command pastes get truncated by the integrated terminal — run one line at a
  time, and pre-assign values instead of chaining `.Count` on a pipeline.
- **Keep `.ps1` files pure ASCII.** A `.ps1` without a BOM is decoded as ANSI, so a non-ASCII
  character corrupts into mojibake. This matters most in a quoted string: an em dash (U+2014) is
  stored as the three bytes `E2 80 94`; decoded as ANSI those become U+00E2 U+20AC U+009D, and the
  last of the three is a right double quotation mark, which PowerShell accepts as the string
  terminator and then reports as a parse error somewhere else entirely. In a `#` comment the same
  bytes are harmless, which is why a stray accent can sit in a script for months. Verify with
  `([regex]::Matches($raw,'[^\x00-\x7F]')).Count` and expect `0`.
  This file spells the damage as codepoints rather than showing it, so that
  `tooling/verify-all.ps1` can detect it without quoting it: section 9b derives a mojibake run by
  encoding non-ASCII text back to a candidate code page and decoding strictly as UTF-8. Genuine
  non-ASCII (this em dash, or Thai) is allowed, so the gate is not an ASCII-only rule.

## Launcher, server keys and client scoping (moved from user memory 2026-12-01)

- **Launcher stays as a tool, not as the active launch shape.** `sap-arc1-launcher.ps1` with
  `-Connection` still reads `arc1-connections.json` plus Windows Credential Manager and exports
  `SAP_*` vars before `npx -y arc-1@latest serve`; it remains useful for `-Check -NoProbe`.
  Active `servers` entries no longer call it — see the one-shape rule below.
- **Credential source per server — one shape: `${input:<id>}`.** Every `servers` entry that
  authenticates to SAP keeps the secret **out of `mcp.json`** in a VS Code input whose value lives
  in secret storage, not in the file. Every authenticated server uses one input per logon, with a
  distinct id per client. Never write a literal password into
  `env`, and do not restore a connection-based launcher merely for appearance: it reads a
  different store and would reintroduce a second maintenance location. When a password changes,
  update the stored input value; do not edit config text to rotate it. A prompt-string
  `description` must name the server and client it belongs to; verify that description against
  the consuming server's real endpoint before relying on it.
- **Identify the client before trusting any read.** When more than one ARC-1 server is configured,
  never infer the target client from a tool prefix, picker state, an earlier answer, or a previous
  session log. Call `SAPRead(type="SYSTEM")` through the same prefix and report the identity the
  tool actually returns. If the response does not identify the target client, **ask the owner (or
  the toolkit developer) a direct question** to confirm which prefix maps to that client before
  any client-scoped read. Never infer it from a server key, naming pattern, picker entry, or older
  session log: keys get renamed and those names become stale. If nobody can confirm, stop and
  report `UNVERIFIED`; guessing is not an acceptable fallback. A picker that lists a tool as
  enabled is not proof of which server answered.
- **One server entry = one SAP logon.** Add a sibling entry per client (for example `<sid>-dev`
  and `<sid>-test`) instead of overloading one `env` block. Tool IDs derive from the server key
  (`mcp_<safe-key>_*`), so renaming a key changes the prefix: an open chat keeps the old names and
  Copilot reports `Tool ... is currently disabled by the user`. That is Copilot's `availableTools`
  name mismatch, **not** auth. Recovery: enable in Chat: Open Customizations → Tools, then
  `MCP: Reset Cached Tools`, `Developer: Reload Window`, and a **new chat**. Keep keys stable.
- **VS Code profiles:** `mcp.json` is profile-scoped. `Code\User\mcp.json` belongs to the default
  profile; a profile with no own `mcp.json` inherits it only when `useDefaultFlags.mcp` is `true`
  for that profile (both current profiles had `mcp=true`, verified 2026-11-23). Check that flag
  before adding a duplicate entry. Reload + new chat — picker state can stay stale in an open chat.
- **Test client = read-only at the server ceiling:** `SAP_ALLOW_WRITES=false` on the test entry,
  keep data preview/SQL on for verification. A prompt or skill saying "do not write" is not
  enforcement — ARC-1 flags and SAP auth are the boundary. One MCP entry cannot protect a client
  if other entries still point at it; check each entry and re-check VS Code vs CLI flags (per
  entry, can drift).
