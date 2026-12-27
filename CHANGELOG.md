# Changelog — release index

One row per annotated tag. This is a **timeline**, not a copy of the release notes: the full notes
are in the tag annotation, the GitHub release body, and `~/.copilot/backups/release-notes-<tag>.md`
on the author's machine. Do not paste release bodies here — that would create a second home for
text that has to stay identical in three places already.

| Version | Date | Theme (from the tag subject) | Commit |
|---|---|---|---|
| v0.9.0 | 2026-11-15 | First tagged state | `890a56f` |
| v0.9.1 | 2026-11-15 | Repository stops carrying what it must not carry | `dedec6f` |
| v0.9.2 | 2026-11-15 | The contract has a backup, and the backup has a check | `d88f6e5` |
| v0.9.3 | 2026-11-15 | A check that remembers, and four that cannot be fooled | `5684ad6` |
| v0.9.4 | 2026-11-16 | Deep audit: 18 defects fixed, six gates negative-tested | `4022288` |
| v0.9.4.1 | 2026-11-16 | Nine defects, three new gates, two domain blocks parked | `d456d69` |
| v0.9.4.2 | 2026-11-16 | Eleven defects, two gates, a context figure off by 4,952 characters | `c5a6493` |
| v0.9.4.3 | 2026-11-16 | Round 4: eleven gates that could pass examining nothing | `caa9dfe` |
| v0.9.4.4 | 2026-11-16 | Round 5: say less, read less; three coverage holes closed | `290e0d3` |
| v0.9.4.5 | 2026-11-16 | Round 6: a gate for silently mis-decoded text | `cde952e` |
| v0.9.4.6 | 2026-11-16 | Round 7: gates that could not fire, a contradicted README claim | `5252443` |
| v0.9.4.7 | 2026-11-16 | Round 8: inventory what exists before fixing what looks wrong | `0d239a0` |
| v0.9.4.8 | 2026-11-16 | Deep audit v4: documentation and comments, not logic | `f5158a1` |
| v0.9.4.9 | 2026-11-16 | Deep audit v5: three atomic commits, two fixes, one residual | `5303f46` |
| v0.9.5 | 2026-11-17 | Toolkit review and pre-release rollback design | `1b2e09e` |
| v0.10.0 | 2026-11-18 | Skills for review, data and retirement; public-repo safety | `8eeb4e7` |
| v0.11.0 | 2026-11-23 | Evidence taxonomy, one memory model, hardened delivery agent | `3e0fb85` |
| v0.12.0 | 2026-11-23 | One docs MCP, knowledge-source precedence, audit-hardened gates | `e6880d0` |
| v0.12.1 | 2026-11-23 | V9.4 review, JSONL recovery ledger, derived-index option, benchmark preflight | `45eed51` |
| v0.13.0 | 2026-11-24 | Relocatable kit, whole-skill installer, shared SALV assets, reverse-engineering skill | `911b29d` |
| v0.13.1 | 2026-11-25 | Idea intake wiring, memory backup, upstream re-check, safe skill drift resolution | `0102889` |
| v0.13.2 | 2026-11-25 | Pingpong-mode alias and verified V2.0 source intake | `d03b6c4` |
| v0.13.3 | 2026-11-25 | One register status cell corrected from a verified commit hash | `49d0946` |
| v0.13.4 | 2026-11-25 | Model-change handoff note and pingpong-partner alias | `3cbb627` |
| v0.13.5 | 2026-11-25 | Pingpong skills, scan fixes, identity card and FRIDAY alias | `2cfbe30` |
| v0.13.6 | 2026-12-01 | Read-back validator and lean always-on surface | `57c358a` |
| v0.13.7 | 2026-12-04 | Official FSD structure, evidence-only EV registers, hardened delivered validation | `1513448` |
| v0.13.8 | 2026-12-04 | Delivered-FSD gate, Thai corruption guard, repaired HTML | `24f20b7` |
| v0.13.9 | 2026-12-06 | Help router and delivered-artifact read-back hardening | `1d10979` |
| v0.13.10 | 2026-12-11 | Spec-template consolidation, question-UI guidance, tooling fixes | `3f805c0` |
| v0.13.11 | 2026-12-23 | Record conventions, format pass, honest learning rules | `9a3e668` |
| v0.13.12 | 2026-12-25 | V10.2 review: progress-and-stop and challenged-conclusion rules | `41d1717` |
| v0.13.13 | 2026-12-25 | README rewritten for the current kit: inventory, work modes, skills, notebook, release flow | `7caf010` |
| v0.13.14 | 2026-12-25 | Pingpong-help refresh, challenged-conclusion coverage, backup snapshot, INDEX fixes | `c3fa3ba` |
| v0.13.15 | 2026-12-28 | V10.3 merges, adaptive task summary contract, AGENTS.md connection fix | `d0515a9` |
| v0.13.16 | 2026-12-28 | Dead-skill routing fixes, examples.md gate scan, trimmed-root docs | `6585566` |
| v0.13.17 | 2026-12-28 | Family tables follow the installed set; verify-all 5f compares stated skill counts | `ea13617` |

`verify-all.ps1` section 9f checks that every tag has a row and every row names a real tag.
Add the new row in the same commit as the release notes, before creating the tag. Do not rewrite
a published row: if the theme was imprecise, put the correction in the release notes instead.
