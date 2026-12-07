# ALV-specific gates — four checks the kit does not yet enforce

Demand-loaded from `SKILL.md`. These four checks are genuinely new relative to
the kit homes named there; they do not restate RAP build order or Clean Core
release-state rules. If a kit home later owns one of them, replace that section
with a pointer and delete the rule here.

## 1. Stable OData keys

Prove uniqueness for every supported selection and stability across pages.
Normalise blank/null, decimal precision, currency/unit, language text and time
zone before comparing legacy and target rows. Do not translate ALV key columns
directly into entity keys without that proof.

## 2. No row-by-row database or API calls (N+1)

Reject a provider design that calls a database or API once per row. Batch-load
dependencies, use hashed lookup and requested-element optimisation. A virtual
element that needs a per-row call is out of scope for virtual elements.

## 3. Bounded retrieval, no load-all-then-filter

Apply filters and authorisation before count and paging. Use deterministic
order and a documented maximum page size. When post-filter candidate rows
exceed a measured bound, require restrictive filters, pushdown redesign or
asynchronous extraction — not a larger in-memory fetch. The source framework's
5,000-20,000 candidate range is a starting guardrail, not an SAP limit.

## 4. No behavior for a genuinely read-only service

Do not create RAP behavior only because the migration pattern expects it.
Justify any operation with a verified legacy action or an approved requirement.
Read-only means read-only; inferred edit intent is not approval.

## Evidence labels — use the kit axes, not a parallel vocabulary

| Source word | Kit label to use | Home |
|---|---|---|
| Verified | `CHECKED` / `OBSERVED` | evidence manifest; `sap-evidence-audit` |
| Inferred | `HYPOTHESIS` / `INTERPRETATION` | `idea-handoff.md` §2 |
| Unknown | `NOT_REPORTED` / `UNCHECKABLE` | evidence manifest coverage axis |
| Conflict | `BEHAVIOR_FAILED` / `BEHAVIOR_UNCERTAIN` | `BEHAVIOR_*` axis, not an evidence state |

`IDEA` is an idea status, never an evidence state. A conflict between legacy and
target is a behavior finding, not a new evidence category.

## Validator scope warning

`scripts/validate_assessment.py` in the source bundle checks seven structural
JSON keys and five allowed disposition strings only. It does not check ALV
facts, RAP design, activation or equivalence. A PASS is structural; equivalence
needs comparison evidence through `sap-data-verify` and `sap-evidence-audit`.
