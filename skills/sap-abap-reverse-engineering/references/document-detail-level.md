# Analysis Intensity and Document Detail

`compact-preflight.md` Q2 selects one intensity profile. Use these exact names; do not substitute a level from another vocabulary.

## Intensity profiles (the only selectable values)

| Profile | Depth | Breadth | Source profile | Document detail |
|---|---|---|---|---|
| `FOCUSED` | `CRITICAL_PATHS_TO_TERMINAL` | critical dependency/call branches for the root kind | `DEEP` | `DETAILED` |
| `COMPREHENSIVE` (default) | `TO_DATABASE_TABLE_MAXIMUM` (translated for non-CDS roots) | all relevant custom branches | `EXTENDED` | `EXHAUSTIVE` |
| `MAXIMUM` | `TO_DATABASE_TABLE_MAXIMUM` | all reachable in-scope branches, including readable standard wrappers | `EXTENDED` | `EXHAUSTIVE` |
| `CUSTOM` | user-set per dimension | user-set | user-set | user-set |

**`MAXIMUM` cost warning.** This is the most expensive profile: it expands readable standard wrapper chains until each path hits a verified terminal, so source reads, tool round-trips and document size all grow several-fold over `COMPREHENSIVE`. A run takes substantially longer — often hours — and can consume a large amount of token/context budget; on a wide standard VDM or framework graph the context window may end before every path closes. Treat it as an explicit, cost-aware owner decision with the warning stated (see `compact-preflight.md` Q2), run it under the wave checkpoints in `scalable-analysis.md`, and when a limit is reached report the partial scope plus a resume point instead of promoting the label. `COMPREHENSIVE` already completes a custom application; `MAXIMUM` buys only the additional standard-wrapper recursion, so choose it when that specific completeness is required, not for a general "deeper" run. A bounded deep run is `CUSTOM` with a stated budget, not `MAXIMUM` with an early stop.

Companion source depth follows the selected profile; it is part of source profile, not a separate preflight question:

- `FOCUSED`: public signatures plus method bodies only for methods cited on critical paths.
- `COMPREHENSIVE`: public signatures plus method bodies for companion classes shown in the dependency diagram, exposure chain or call chain; each method-body claim needs line evidence.
- `MAXIMUM`: every readable method body for in-scope companion classes, expanded until a verified terminal or explicit limitation.
- `CUSTOM`: set companion source depth separately from other dimensions.

**Read order for non-root classes (companion, helper, or test class).** Read the public contract or signatures first through whatever read tool the session exposes, then read only the method bodies a claim needs. Do not fetch whole-class source for a non-root class. Escalate to full source only when the signature list cannot identify the relevant methods, recording the reason and an evidence ID. Reading full source for a companion or test class does not upgrade its claims beyond the methods actually cited; a method-body claim without cited lines stays `INTERPRETATION`. This is a read-depth policy, not a tool-name requirement: use the read capabilities the current session actually exposes.

A companion class listed in a diagram without method-body evidence is `INTERPRETATION` (or `NOT_COLLECTED` when unreadable), never `OBSERVED` at behavior level.

## Document detail levels (derived, not separately selectable)

- `DETAILED`: root-appropriate dependency/call structure, joins and set operations when applicable, filters, calculations, field groups, configuration, authorization, edge cases, and tests.
- `EXHAUSTIVE`: all in-scope objects/occurrences and output fields, selected rules, critical lineage, material companions/history, evidence coverage, unresolved/provider-limited items, and native reconciliation when available.

A request for maximum detail maps to `MAXIMUM`. Do not turn `DETAILED` or `EXHAUSTIVE` into summary-only prose.

The selected delivery mode (`TECHNICAL_SPECIFICATION`, `CHAT_ANALYSIS`, or `BOTH`) changes presentation, not the agreed intensity. When a request implies a different effort level without naming a profile, choose the closest profile and state it in the plan instead of inventing a new level name.
