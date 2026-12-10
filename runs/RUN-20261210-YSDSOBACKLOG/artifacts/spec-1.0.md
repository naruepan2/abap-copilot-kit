# Spec 1.0 (FROZEN DRAFT - awaiting APPROVE AND START) - ALV -> RAP List Report

Run: RUN-20261210-YSDSOBACKLOG | GSD / client 110 (implement), 120 (data + owner publish)
Legacy: PROG YSD_SO_BACKLOG_ANALYSIS (SALV) | Package: TEST_DEMO_VSCODE_005 (LOCAL, no transport)
S/4HANA 2023, SAP_BASIS 758 | Profile B (classic package, released-API RAP, read-only)

## Owner decisions (2026-12-10)

| ID | Decision | Resolution |
|---|---|---|
| D1 | Summary mode | Same entity + @UI.presentationVariant / @UI.selectionPresentationVariant (no second entity) |
| D2 | Key date | $session.system_date |
| D3 | Authorization | DCL #CHECK only (inherits released APIs' DCL); no V_VBAK_VKO re-check, no behavior |
| D4 | Publication | Owner publishes YUI_SO_BACKLOG_O4 in client 120 themselves; binding left active-unpublished in 110 |
| D5 | Transport | Confirmed local / non-transportable package |

## Target design

Read-only CDS View Entity List Report (no BDEF, no behavior pool, no draft, no actions - ALV gates §4).
Source: I_SalesDocumentItem (C0+C1) + to-parent association _SalesDocument (I_SalesDocument) + _SoldToParty (I_Customer).

| # | Object | Type | Name |
|---|---|---|---|
| 1 | Interface view | DDLS | YI_SO_BACKLOG |
| 2 | Projection view | DDLS | YC_SO_BACKLOG |
| 3 | Metadata extension | DDLX | YC_SO_BACKLOG_MDE |
| 4 | Service definition | SRVD | YUI_SO_BACKLOG |
| 5 | Service binding V4 UI | SRVB | YUI_SO_BACKLOG_O4 |

All in TEST_DEMO_VSCODE_005, Y prefix, no collisions (searched 2026-12-10).

## Feature traceability (legacy -> target)

| Legacy feature | Target |
|---|---|
| s_vkorg obligatory | SalesOrganization filter, mandatory |
| s_kunnr / s_erdat / s_vbeln | SoldToParty / CreationDate / SalesDocument filters |
| p_item (item list) | selectionPresentationVariant 'spItem' |
| p_cust (summary) | selectionPresentationVariant 'spVariant' (groupBy VKORG,KUNNR,NAME,WAERK,VRKME + totals) |
| p_onlyod (only overdue) | filter on OverdueDays > 0 |
| p_keydt (key date) | $session.system_date (D2) |
| p_vari (variant) | FES variants (user-managed, not transported) |
| open_qty = kwmeng - kbmeng, min 0 | OpenQuantity (where open > 0 keeps legacy delete) |
| overdue_days | OverdueDays = max(days_between(delivery, key date), 0) |
| backlog_band + row colors | BacklogBand + BacklogCriticality (FES criticality) |
| VBELN hotspot -> VA03 | NOT in v1 (navigation extension option; no behavior) |
| V_VBAK_VKO check | DCL #CHECK inherited (D3) |
| Aggregations (SALV) | @Aggregation.default SUM/MAX on measures |
| abgru = '' | WHERE SalesDocumentRjcnReason = '' |
| abgru/waerk/vrkme/customer_name from VBAK/KNA1 | via _SalesDocument / _SoldToParty paths |

## Semantics differences to accept (documented)

1. Legacy filters header fields (VBAK). Target reads them through the item's to-parent
   association, so the filter value is the order's header value - equivalent in intent, but
   row multiplicity is item-based in both.
2. Legacy takes any key date at runtime; target uses the session date (D2). A view parameter
   can be added later if the owner needs a free key date.
3. Row colors become FES criticality (no striped/striped pattern equivalent).
4. Summary grouping is a UI variant, not a server-side aggregation entity; totals come from
   FES $apply. MaxOverdue uses MAX aggregation.
5. VA03 hotspot is not carried over in v1.

## Verification plan

- syntax check per object (SAPRead SYNTAX on the inactive draft), activation read-back (object_state
  / SAPRead active source) after every write.
- ATC on all five objects (SAPDiagnose atc) - findings disclosed, none suppressed.
- Data equivalence on client 120 (read-only): count of YI_SO_BACKLOG rows = legacy open-item count
  (572 measured 2026-12-10); overdue count (567); summary group count (86) via groupBy query.
- Binding state check: active, published=false in 110 (owner publishes in 120).
- Final state: READY_FOR_MANUAL_TEST (unpublished binding -> no runtime OData evidence).

## Open questions

None blocking. VA03 navigation and a free key date are noted as v1.1 candidates.
