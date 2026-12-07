# Self-authored backup — file manifest

Snapshot: **2026-11-25; refreshed 2026-12-07 for pingpong-help and pingpong-to-spec.** Source paths use `~` notation, not machine-specific absolute paths.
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
| ~/.copilot/skills/pingpong-help/SKILL.md | backup/self-authored/copilot-skills/pingpong-help/SKILL.md | `152740370d70dc4eb8aea7a1edbfbb7034c2ca73f4a2071581f7b00a127d2716` |
| ~/.copilot/skills/pingpong-help/examples.md | backup/self-authored/copilot-skills/pingpong-help/examples.md | `db3864bb47733ec0dddbbc0afd2b086caf3e344919494e08884d16992970d920` |
| ~/.copilot/skills/alv-to-rap-report/SKILL.md | backup/self-authored/copilot-skills/alv-to-rap-report/SKILL.md | `0a8251c9b90674b66b1f88c93b39921b9dcbea6dcfc0cbf85a717b29b1f0106c` |
| ~/.copilot/skills/alv-to-rap-report/references/alv-specific-gates.md | backup/self-authored/copilot-skills/alv-to-rap-report/references/alv-specific-gates.md | `75a18bea8096617b5dfc1bae3182b8342513e26bb7f259f74e504f9e6067f789` |

Refreshed 2026-12-07 (pingpong-help updated; pingpong-to-spec added):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/skills/pingpong-to-spec/SKILL.md | backup/self-authored/copilot-skills/pingpong-to-spec/SKILL.md | `bbda11aea7ec2c0989b72d6e6cfb82b608efb8db96acb3ba4b03c9311f193d51` |
| ~/.copilot/skills/pingpong-to-spec/templates/technical-specification-unified.md | backup/self-authored/copilot-skills/pingpong-to-spec/templates/technical-specification-unified.md | `0c59db5b30e5149d0f3bbc3939570d577b836266be6262e3d0b384c40a1d5ae6` |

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

