# Pingpong help — example requests and suggestions

Demand-loaded from `SKILL.md` only when the user asks for examples or
suggestions. These are **example user prompts**, not new rules and not extra
invocation tokens. Each one must still be resolved against the live repo
inventory before answering.

## Suggestions by intent

| ถ้าผู้ใช้ถามว่า | ชี้ไปที่ | เหตุผล |
|---|---|---|
| "อยากได้second opinion ก่อนตัดสินใจ" | `/pingpong-partner` |คิด/-brainstorm, ไม่ใช่ delivery run |
| "เริ่มงาน ABAP ด้วยโหมด unattended เลย" | `/pingpong-mode` → forwards to `auto-abap-delivery` `start-unattended` | qualification + approval + `READY_FOR_UAT` stop ยังต้องทำ |
| "มี object แล้วแต่ยังไม่มี record" | `sap-new-record` → `sap-new-program` (read-the-facts path) | ตัดจาก filesystem ไม่เดา SID/client |
| "จะสร้าง project record ใหม่" | `sap-new-project` | ถามทีละข้อ, ห้ามเดา client/transport |
| "จะยุติ/เพิกถอน record" | `sap-program-unregister` / `sap-project-unregister` | มี confirmation gate แยก |
| "อ่าน/วิเคราะห์ ABAP/CDS ด้วย evidence" | `sap-abap-reverse-engineering` | มี parser/gate ของตัวเอง |
| "refresh technical spec ของโปรแกรม X" | `/pingpong-to-spec` | manual, ถามทีละข้อ, local หรือ ADT, เขียน MD อย่างเดียว ไม่ write SAP |
| "ทำ spec พร้อม diagram" | `/pingpong-to-spec` → `skills/pingpong-to-spec/templates/technical-specification-architecture-flow.md` (recommended) | template เลือกได้เฉพาะ headings; กฎ evidence ใน §3 และ Markdown-only ยังอยู่ |
| "technical spec กับ RE ต่างกันยังไง" | `pingpong-to-spec` เทียบ `sap-abap-reverse-engineering` | คนละสกิล: อันหลังมี canonical template + contract ห้ามแตะ |
| "จะเริ่ม delivery จริงได้เมื่อไหร่" | `/pingpong-mode` → `auto-abap-delivery` | ต้องผ่าน qualification + ได้ `APPROVE AND START` ก่อน SAP write; จบที่ `READY_FOR_UAT` |
| "ตรวจว่าโปรแกรม processed data ถูกไหม" | `sap-data-verify` | อ่านข้อมูลจริงก่อน claims |
| "ทำ ALV report เก่าเป็น RAP/Fiori" | `alv-to-rap-converter` | analysis + gates ก่อนสร้าง RAP/Fiori Elements |
| "จะเริ่มสร้าง RAP BO ยังไง" | `rap-lifecycle` | ลำดับขั้นและ server เจ้าของแต่ละขั้น |
| "จะตัดสิน Clean Core Level A–D ยังไง" | `clean-core-decision-gates` | unclassified = Level C; wrapper governance |
| "audit งานที่ทำมา เชื่อได้แค่ไหน" | `sap-evidence-audit` | evidence tiers + verdict marks |
| "งานยาวข้าม request / context ใกล้เต็ม" | `long-task-control` | stop condition, handoff, stale evidence |
| "มี finding ควรเก็บไหม" | `capture-lesson` | เลือกที่เก็บ + exact diff + human gate |
| "MCP tool หายหรือ route ผิด" | `mcp-surface-audit` | rebuild live surface จาก config + manifests |
| "เช็ค MCP version ใหม่" | `sap-mcp-upgrade` | compare local vs newest, ถามก่อน upgrade |
| "backup/restore agent กับ skill" | `kit-backup` | snapshot / verify / restore ใต้ `backup/self-authored/` |
| "audit ว่าเปลี่ยนแปลงอะไรใน transport/draft" | `sap-transport-release` (installed) | **UNVERIFIED ใน repo scope** — ตรวจ inventory ก่อนตอบ |

Last row is deliberate: a name that is not in `skills/*` must be marked
`UNVERIFIED`, never presented as a repo skill.

## Example prompts

### 1. Help with no topic

User: `/pingpong-help`

Assistant must ask one question with options, in Thai:

> อยากให้ help เรื่องไหน? เลือก 1 ข้อ: `skill ทั้งหมด` / `pingpong` /
> `project records (sap-new-*)` / `RE` / `ABAP quality & design` / `continuity` /
> `kit maintenance` / `agents` / `technical spec` / `ตัวอย่าง prompt`

It must not answer with a full skill list immediately.

### 2. A specific skill

User: `/pingpong-help sap-new-record ไว้ทำอะไร`

Answer pattern:

- อ่าน `skills/sap-new-record/SKILL.md` จาก disk ก่อน
- สรุป: ตัดว่าต้องสร้าง record ไหม แล้วส่งต่อไป `sap-new-project` หรือ `sap-new-program`
- ระบุข้อจำกัด: ไม่สร้างไฟล์เอง, ไม่เดา SID/client/transport, ไม่แตะ `mcp.json`
- ชี้ reference ต่อ: ไฟล์เดียวกัน §2–§3

### 3. Choosing between the two pingpong entries

User: `/pingpong-help จะใช้ pingpong-mode หรือ pingpong-partner ดี`

Answer pattern:

- `/pingpong-partner` = คู่คิด/brainstorm/second opinion; pointer ไป `idea-intake.md`
- `/pingpong-mode` = alias ของ `auto-abap-delivery start-unattended`; ต้อง approval ก่อน SAP write; stop ที่ `READY_FOR_UAT`
- ถ้าผู้ใช้ยังไม่ชัดเจนว่ากำลัง brainstorm หรือจะ delivery → ถามต่อ 1 ข้อ อย่าเลือกแทน

### 4. Asking for a review prompt

User: `/pingpong-help ตัวอย่าง prompt สำหรับให้ AI อีกตัว audit toolkit ด้วยโหมด read-only`

Answer pattern:

- demand-load this file
- ยกตัวอย่าง prompt ที่บังคับ: read order (`idea-intake.md` → `idea-handoff.md` §1–2 → register → decisions), measure git state, read-only, human gate, and `UNVERIFIED`/`HYPOTHESIS` labelling
- ห้ามอ้าง hash/tag/ตัวเลข skill จากความจำ — ให้ AI อีกตัววัดเอง
- ห้ามแนะนำดัดแปลง thing ที่ owner ปิดไปแล้ว (hook preflight, ย่อ description, ถอด `technical-specification-contract.md`)

## Anti-examples — do not emit

- listing installed-root skills as if they were repo skills
- claiming a token saving as measured when only char counts exist
- proposing a hook for RE preflight (owner chose no hook; no blocking gate event exists)
- proposing to shorten skill descriptions (owner decided not to, 2026-12-04)
- editing any file during a help request — help is read-only
