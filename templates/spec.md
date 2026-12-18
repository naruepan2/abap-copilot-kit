# <PROGRAM> — functional spec

Use this template only when **we** author the spec (`spec_mode: authored`). When a functional
already wrote one, do not reformat it into this shape — put it in `spec/source/` untouched and
write `spec/INDEX.md` from `templates/spec-INDEX.md` instead.

Keep the whole file under ~120 lines. If a section grows past that, split it into `spec-<area>.md`
— line ranges are only useful when the file can be sliced.

## Summary

- **Purpose** — <one sentence: what problem, for whom>
- **Trigger** — <T-code, job, event, or caller>
- **Input** — <selection screen, parameters, interface payload>
- **Output** — <list, file, print, table write>
- **Must not** — <explicit exclusions; the part reviewers rely on>

## Input selection

| Field | Type | Required | Meaning | Source |
|---|---|---|---|---|

## Processing rules

Numbered, each one testable. State the rule, not the implementation.

1. <rule>
2. <rule>

## Output

| Item | Content | Format | Notes |
|---|---|---|---|

## Edge cases

| Case | Expected behaviour |
|---|---|

## Acceptance criteria

One row per run. `Pending` is not `passed` — write the evidence only after the run happened.

| ID | Given / When / Then | REQ | Evidence |
|---|---|---|---|
| AC-01 | Given <state>, when <action>, then <observable result> | REQ-01 | Pending |

## Traceability

A derived view, not a second store: every row is rebuilt from the REQ table and the AC table above.
Do not enter facts here that are not already in one of them. Rebuild it whenever a REQ or AC changes;
if it disagrees with those tables, they win and this view is stale.

| REQ | Covered by AC | Evidence state |
|---|---|---|
| REQ-01 | AC-01 | Pending |

One row per REQ: list the AC IDs whose `REQ` cell names it, then the weakest Evidence among them
(`Pending` < `partial` < `passed`), so a fully-tested REQ is visible at a glance and an orphan REQ
(no AC) shows an empty cell instead of being silently assumed done.

## Open questions

- <unresolved decision and who owns it>

## Change history

| Ver | Date | Change |
|---|---|---|
