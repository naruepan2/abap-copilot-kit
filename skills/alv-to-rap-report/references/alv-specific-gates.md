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

## 5. Metadata-extension and annotation scope (measured on S/4HANA 2023, SAP_BASIS 758)

These were hit for real while building a List Report; each produced a failed
activation until corrected.

- `@UI.facet` belongs on an **element inside the `with { }` block**, not in an
  entity-level `@UI: { ... }` block. The entity-level form is rejected with
  `UI.facet.<n> used at wrong position (wrong scope)`.
- A metadata extension on a view entity needs `@Metadata.allowExtensions: true`
  on the view, or activation fails with `Annotation 'Metadata.allowExtensions'
  missing`.
- `@Search.*` in an MDE needs `@Search.searchable: true` on the view **and**
  `@Search.defaultSearchElement: true` on at least one element, or activation
  fails with `At least one element has to be set as 'defaultSearchElement'`.
- In view entities, `@Semantics.unitOfMeasure` and `@Semantics.currencyCode`
  are **not allowed** on the unit/currency element. Put
  `@Semantics.quantity.unitOfMeasure` / `@Semantics.amount.currencyCode` on the
  quantity/amount element only; the referenced element needs no annotation.
- `@AccessControl.authorizationCheck: #INHERITED` is not a valid value here.
  Use `#CHECK` (keep the source view's DCL in force) or an own DCL.
- `@UI.selectionField.type` (`#RANGE`, `#INTERVAL`) is unknown on this release;
  filter ranges/intervals come from the field's DDIC type and value help.
- `provider contract transactional_query` requires the projection to belong to
  a business object (a behavior definition). For a genuinely read-only report
  (gate 4) use a plain `define view entity ... as select from` instead of
  `as projection on` and do not invent a BDEF.

## 6. Value-help discovery before writing `@Consumption.valueHelpDefinition`

Never guess a value-help entity name. Resolve it on the target system first:

1. `TADIR` query for the expected pattern, e.g.
   `WHERE object = 'DDLS' AND obj_name LIKE 'I_MATERIAL%VH'` (one LIKE per query;
   the freestyle SQL endpoint rejects `IN` mixed with repeated `LIKE`).
2. Read the candidate with `SAPRead(type="DDLS")` and confirm it exposes the
   element you bind (`element:` must exist in the VH view).
3. Record the resolved name as `OBSERVED` in the traceability; a name that was
   never resolved is `NOT_REPORTED`, not a default.

Names that do **not** exist on every release (a real trap): `I_<X>StdVH` for
every domain. On S/4HANA 2023, `C_SalesOrganizationVH`, `I_Customer_VH`,
`I_MaterialStdVH`, `I_CurrencyStdVH` and `C_SalesDocumentTypeVH` were confirmed
present; `I_SalesOrganizationStdVH` and `I_CustomerStdVH` were not.

## 7. RAP action and behavior gates (measured on S/4HANA 2023, SAP_BASIS 758)

Each rule below comes from a failed activation in a real build.

- **Response parameters are implicit.** Declare only `RESULT result` in the
  action handler signature, then append to `failed-<alias>` and
  `reported-<alias>` inside the method. Any explicit `FAILED`/`REPORTED`
  declaration is rejected (`"FOR" expected after "FAILED"` or
  `"RESULT field" was expected`).
- `result` carries only real UI changes; errors go to `failed-<alias>` and
  `reported-<alias>`. For an error entry use
  `%fail = VALUE #( cause = if_abap_behv=>cause-unspecific )`.
- The action parameter type must be an **abstract entity**; a table or
  view is rejected (`required ... as action parameter/result type`).
- A projection BDEF needs a base BDEF on its interface entity first
  (`There is no behavior definition for ...`).
- An entity with no persistency uses `managed with unmanaged save`. The saver is
  a **local class** `lsc_<alias>` inheriting `cl_abap_behavior_saver`, inside the
  behavior pool. A separate global saver class is rejected.
- Local classes (`lhc_`, `lsc_`) belong in the class **implementations include**,
  never the main source.
- Date-like fields that may be empty (for example a due date supplied by the
  user) should be `CHAR(10)` in both the parameter type and the entity, then
  converted in the handler. A `DATS` field rejects an empty value with
  `Parameter IV_VALUE has invalid value`.
- A read-only projection of a released API still has to be a `root` entity to
  carry a BDEF, and `root` requires its interface source to be root too.
- Projected elements keep quantity/currency references only if the annotation is
  repeated on the projected element (`... reference information missing`).

## 8. Metadata extension gates

- `@UI.facet` goes on an element inside the `with { }` block, never in an
  entity-level `@UI: { ... }` block (`UI.facet.id used at wrong position`).
- The view needs `@Metadata.allowExtensions: true` before an MDE can annotate it.
- `@Search.*` in an MDE needs `@Search.searchable: true` on the view and
  `@Search.defaultSearchElement: true` on at least one element.
- `@Semantics.unitOfMeasure` and `@Semantics.currencyCode` are not allowed on
  elements in view entities. Annotate the amount/quantity instead.
- `@ObjectModel.text.element` must be an array: `[ 'SupplierName' ]`.

## 9. Value-help discovery

Never guess a value-help entity name. Resolve it on the target system with a
`TADIR` lookup, then read the candidate and confirm it exposes the element you
bind. Names differ by domain: on S/4HANA 2023, `C_SalesOrganizationVH`,
`I_Customer_VH`, `I_MaterialStdVH`, `I_CURRENCYSTDVH` and
`C_SalesDocumentTypeVH` exist, while `I_SalesOrganizationStdVH` and
`I_CustomerStdVH` do not. A name that was never resolved is `NOT_REPORTED`.

## 10. Service publication

The OData service binding is published only if the client allows it. In a
Customizing client, `publish_srvb` fails with `(Un-)Publishing of SRVB in
Customizing Client not allowed`. Verify the client's publish setting before
promising a preview, and report a saved, activated and published object as three
different states.

## Validator scope warning

`scripts/validate_assessment.py` in the source bundle checks seven structural
JSON keys and five allowed disposition strings only. It does not check ALV
facts, RAP design, activation or equivalence. A PASS is structural; equivalence
needs comparison evidence through `sap-data-verify` and `sap-evidence-audit`.
