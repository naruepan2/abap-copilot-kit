# Self-authored backup — file manifest

Snapshot: **2026-11-25; refreshed 2026-12-07, again 2026-12-09 for pingpong-help, pingpong-to-spec and its single architecture-flow template; refreshed 2026-12-25 for the pingpong-help inventory update and again 2026-12-25 for the V10.2 challenged-conclusion extension (13 live files across agents and kit skills); refreshed 2026-12-27 for the V10.3 merges in the delivery skill (7 files); refreshed 2026-12-28 for the adaptive task summary contract in the developer agent (1 file, twice the same day: heading names then the adaptive task summary wording).** Source paths use `~` notation, not machine-specific absolute paths.
Live copies are authoritative. Restore only when the live copy is gone. Never edit the snapshot to change behaviour.

## Snapshot contents

| group | source (live) | snapshot | files |
|---|---|---|---:|
| agents | ~/.copilot/agents | backup/self-authored/agents | 5 |
| copilot-skills | ~/.copilot/skills | backup/self-authored/copilot-skills | 22 |
| agent-skills | ~/.agents/skills | backup/self-authored/agent-skills | 40 |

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
| ~/.copilot/skills/pingpong-to-spec/SKILL.md | backup/self-authored/copilot-skills/pingpong-to-spec/SKILL.md | `0b601dbd8a0b74fee0c029f2b8694744b26cb3d5d1a1929ad180ed128b9df272` |
| ~/.copilot/skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md | backup/self-authored/copilot-skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md | `6ae83624114a921f468a852b2f7fce4f92390532f446dbb097c177934bf39fb8` |

Refreshed 2026-12-25 (agents and kit skills caught up with the live files):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/agents/abap-developer-by-pongg.agent.md | backup/self-authored/agents/abap-developer-by-pongg.agent.md | `566ffc1debf3c451a36e110f9fd43d2c180953697e01eb9d7a4f14e0d5be08f8` |
| ~/.copilot/agents/sap-abap-reverse-engineer-by-pongg.agent.md | backup/self-authored/agents/sap-abap-reverse-engineer-by-pongg.agent.md | `6563e08bed70c5bef6d970554df7114dc7dba91deec7755f95f3ec3e50582f78` |
| ~/.copilot/agents/sap-se38-report-tester-by-pongg.agent.md | backup/self-authored/agents/sap-se38-report-tester-by-pongg.agent.md | `4036d5a2eb9b4b2507cb02ebdedf00ca73a0431248d5715d53fc3a532e10a2d9` |
| ~/.copilot/agents/sap-st22-dump-analysis-by-pongg.agent.md | backup/self-authored/agents/sap-st22-dump-analysis-by-pongg.agent.md | `63df66c17b191b0858d047dd941e41d3399075cd376bfd63f4e0697824c253cf` |
| ~/.copilot/skills/capture-lesson/SKILL.md | backup/self-authored/copilot-skills/capture-lesson/SKILL.md | `92c256d1ac066b44bbccd8f66c991066d435a02d2da2778071faa5a15ff77b9c` |
| ~/.copilot/skills/clean-core-decision-gates/SKILL.md | backup/self-authored/copilot-skills/clean-core-decision-gates/SKILL.md | `924dba29dc680474a33571b743a6637536e08f4b02af44350316490769317701` |
| ~/.copilot/skills/sap-data-verify/SKILL.md | backup/self-authored/copilot-skills/sap-data-verify/SKILL.md | `fbc65274421d8edc0ef87ff0f41192564d89b9dd07b1d6dad69e85fde11d6ec4` |
| ~/.copilot/skills/sap-evidence-audit/SKILL.md | backup/self-authored/copilot-skills/sap-evidence-audit/SKILL.md | `760d7aca53e35c6ca6d61ab54660059ce53db80f888eafb0922b54c1367ef0b3` |
| ~/.copilot/skills/sap-new-program/SKILL.md | backup/self-authored/copilot-skills/sap-new-program/SKILL.md | `ce1275d7e769cce9fba1285c92dfa5a27f96a21f2a059f07e51db5d398ed880a` |
| ~/.copilot/skills/sap-new-project/SKILL.md | backup/self-authored/copilot-skills/sap-new-project/SKILL.md | `56cf0bc4b350a9245a914aaa1ba6d988f66427237a38e64291dc8651ebfb0677` |
| ~/.copilot/skills/sap-new-record/SKILL.md | backup/self-authored/copilot-skills/sap-new-record/SKILL.md | `dc035101864ce0438c1f7dccb469fb35b1fdb588d377f0e58a9042301c8d181f` |
| ~/.copilot/skills/sap-program-unregister/SKILL.md | backup/self-authored/copilot-skills/sap-program-unregister/SKILL.md | `674e6a3743526a3c04c7956bbbe5235bc4b53c7f0e6b6725e717cdb95890352a` |

Refreshed 2026-12-27 (V10.3 merges in the delivery skill, `~/.agents/skills/auto-abap-delivery`):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.agents/skills/auto-abap-delivery/references/state-machine-and-recovery.md | backup/self-authored/agent-skills/auto-abap-delivery/references/state-machine-and-recovery.md | `a6d9d5089206ce1349e1556cb701e525a303ec5666d8fae58096061c2c061835` |
| ~/.agents/skills/auto-abap-delivery/references/capability-and-intake.md | backup/self-authored/agent-skills/auto-abap-delivery/references/capability-and-intake.md | `2fffe9b2d74f36aec070cb04048f91668f10d69eb793e3473a4d2995d1ac7abc` |
| ~/.agents/skills/auto-abap-delivery/references/engineering-judgment.md | backup/self-authored/agent-skills/auto-abap-delivery/references/engineering-judgment.md | `a80a2248530e743146fa0a4872840048d701be465b4b79c689749184ec2e141c` |
| ~/.agents/skills/auto-abap-delivery/references/adversarial-review.md | backup/self-authored/agent-skills/auto-abap-delivery/references/adversarial-review.md | `4faaedc9d68e47932c85a4f6a09263041619be9fd254415f61d247f5b9543103` |
| ~/.agents/skills/auto-abap-delivery/assets/schemas/approval-package.schema.json | backup/self-authored/agent-skills/auto-abap-delivery/assets/schemas/approval-package.schema.json | `c605b18f7358f7f3d4bc117eb67bc7af2cb3fd3fe8e808b9930ddceb77fc65c4` |
| ~/.agents/skills/auto-abap-delivery/assets/templates/APPROVAL_PACKAGE.json | backup/self-authored/agent-skills/auto-abap-delivery/assets/templates/APPROVAL_PACKAGE.json | `06981e66d2d56f32c7b5b06d8c6ef0551fed8cbf4b4b4a54d0a431d25375532e` |
| ~/.agents/skills/auto-abap-delivery/scripts/validate_approval.py | backup/self-authored/agent-skills/auto-abap-delivery/scripts/validate_approval.py | `ca7d8b429b593930e38fe24bc8ebb8f034cb38ec3fef863df3dd94907ac2b44e` |

Refreshed 2026-12-28 (adaptive task summary contract in the developer agent):

| source (live) | snapshot | SHA-256 at snapshot |
|---|---|---|
| ~/.copilot/agents/abap-developer-by-pongg.agent.md | backup/self-authored/agents/abap-developer-by-pongg.agent.md | `362cbc729ce88b2c4187131384e8ca58280c1efa0eadc1f659aa6e2958fba8ce` |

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

