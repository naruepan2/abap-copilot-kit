# Analysis Intensity and Document Detail

`compact-preflight.md` Q2 selects one intensity profile. Use these exact names; do not substitute a level from another vocabulary.

## Intensity profiles (the only selectable values)

| Profile | Depth | Breadth | Source profile | Document detail |
|---|---|---|---|---|
| `FOCUSED` | `CRITICAL_PATHS_TO_TERMINAL` | critical dependency/call branches for the root kind | `DEEP` | `DETAILED` |
| `COMPREHENSIVE` (default) | `TO_DATABASE_TABLE_MAXIMUM` (translated for non-CDS roots) | all relevant custom branches | `EXTENDED` | `EXHAUSTIVE` |
| `MAXIMUM` | `TO_DATABASE_TABLE_MAXIMUM` | all reachable in-scope branches, including readable standard wrappers | `EXTENDED` | `EXHAUSTIVE` |
| `CUSTOM` | user-set per dimension | user-set | user-set | user-set |

Companion source depth follows the selected profile; it is part of source profile, not a separate preflight question:

- `FOCUSED`: public signatures plus method bodies only for methods cited on critical paths.
- `COMPREHENSIVE`: public signatures plus method bodies for companion classes shown in the dependency diagram, exposure chain or call chain; each method-body claim needs line evidence.
- `MAXIMUM`: every readable method body for in-scope companion classes, expanded until a verified terminal or explicit limitation.
- `CUSTOM`: set companion source depth separately from other dimensions.

A companion class listed in a diagram without method-body evidence is `INTERPRETATION` (or `NOT_COLLECTED` when unreadable), never `OBSERVED` at behavior level.

## Document detail levels (derived, not separately selectable)

- `DETAILED`: root-appropriate dependency/call structure, joins and set operations when applicable, filters, calculations, field groups, configuration, authorization, edge cases, and tests.
- `EXHAUSTIVE`: all in-scope objects/occurrences and output fields, selected rules, critical lineage, material companions/history, evidence coverage, unresolved/provider-limited items, and native reconciliation when available.

A request for maximum detail maps to `MAXIMUM`. Do not turn `DETAILED` or `EXHAUSTIVE` into summary-only prose.

The selected delivery mode (`TECHNICAL_SPECIFICATION`, `CHAT_ANALYSIS`, or `BOTH`) changes presentation, not the agreed intensity. When a request implies a different effort level without naming a profile, choose the closest profile and state it in the plan instead of inventing a new level name.
