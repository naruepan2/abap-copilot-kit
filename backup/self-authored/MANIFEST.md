# Self-authored backup — file manifest

Snapshot: **2026-11-25; refreshed 2026-12-07, again 2026-12-09 for pingpong-help, pingpong-to-spec and its single architecture-flow template; refreshed 2026-12-25 for the pingpong-help inventory update.** Source paths use `~` notation, not machine-specific absolute paths.
Live copies are authoritative. Restore only when the live copy is gone. Never edit the snapshot to change behaviour.

## Snapshot contents

| group | source (live) | snapshot | files |
|---|---|---|---:|
| agents | ~/.copilot/agents | backup/self-authored/agents | 5 |
| copilot-skills | ~/.copilot/skills | backup/self-authored/copilot-skills | 19 |
| agent-skills | ~/.agents/skills | backup/self-authored/agent-skills | 35 |

Added 2026-11-25 (kit-owned, user-invoked pointer skills):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/skills/pingpong-partner/SKILL.md | backup/self-authored/copilot-skills/pingpong-partner/SKILL.md | `bddffb4a9303134abf010c694fac78f82cda7e9a4e44ef36bb456019dce3e8b6` |
| ~/.copilot/skills/pingpong-mode/SKILL.md | backup/self-authored/copilot-skills/pingpong-mode/SKILL.md | `e755bab7d4887d3ca103d097db1712fd5ea694e449b4817c14228895cf347777` |

Added 2026-12-07 (kit-owned skills committed after the 2026-11-25 snapshot):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/skills/pingpong-help/SKILL.md | backup/self-authored/copilot-skills/pingpong-help/SKILL.md | `c6ada41f44a8716db6456f3366cc2ccacea402e36c90bd01fc28b7cff875cf89` |
| ~/.copilot/skills/pingpong-help/examples.md | backup/self-authored/copilot-skills/pingpong-help/examples.md | `c58488cbfd809ce5a5d4dc372a3de1b5776727526eb573287866abc705632688` |
| ~/.copilot/skills/alv-to-rap-converter/SKILL.md | backup/self-authored/copilot-skills/alv-to-rap-converter/SKILL.md | `7002a5c8cbb2c6815c5c49bbb42ebe2b5bfd5a6681e223570bd965066abd1a6d` |
| ~/.copilot/skills/alv-to-rap-converter/references/alv-specific-gates.md | backup/self-authored/copilot-skills/alv-to-rap-converter/references/alv-specific-gates.md | `fedf6ff5c0086eae730ae360e750b9e6b3a1f5c13ea50eb829a8171b9d0a8088` |

Refreshed 2026-12-07 (pingpong-help updated; pingpong-to-spec added):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/skills/pingpong-to-spec/SKILL.md | backup/self-authored/copilot-skills/pingpong-to-spec/SKILL.md | `fb7bd849548e494286f8432055cc43b6abcf3dedda687f3159d64b7837f99f1d` |
| ~/.copilot/skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md | backup/self-authored/copilot-skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md | `d910d53d9f8f80733880a8f2a566410b61429a9661c372802349b202038423f4` |

These are full SHA-256 digests of the live files at snapshot time; compare both files with the
command in Integrity before a restore. The clone copies differ only by line-ending normalisation
from the installed files; the snapshot is byte-for-byte from the live file, which is authoritative.
The OpenCode command files with the same invocation names are **not** in this manifest and were
never edited by this kit.

## Excluded on purpose

- third-party skills/agents from npx and SAP AI Dev Toolkit (reinstall with their installers);
- `mcp.json`, credentials, connections, `Projects/`, SAP data, and any config containing host/user/transport identifiers;
- extension-contributed tools.

## Integrity

Each entry is copied byte-for-byte. To verify a restore target, compare a single file hash before copying it back:

```powershell
$h1 = (Get-FileHash "~\.copilot\agents\<name>.agent.md" -Algorithm SHA256).Hash
$h2 = (Get-FileHash "<kit>\backup\self-authored\agents\<name>.agent.md" -Algorithm SHA256).Hash
$h1 -eq $h2
```

