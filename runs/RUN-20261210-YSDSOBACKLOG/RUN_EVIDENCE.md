# RUN_EVIDENCE - RUN-20261210-YSDSOBACKLOG

Task: convert ALV report YSD_SO_BACKLOG_ANALYSIS to a RAP Fiori Elements List Report (read-only).
Target: GSD / client 110 (S/4HANA 2023, SAP_BASIS 758 SP03, S4CORE 108). Data checks: client 120.
Final state: READY_FOR_MANUAL_TEST (binding is active but unpublished; owner publishes in 120).

## Delivered objects (all active in TEST_DEMO_VSCODE_005, verified by read-back / object_state)

| Object | Type | State |
|---|---|---|
| YI_SO_BACKLOG | DDLS | active, inactive divergence = false |
| YC_SO_BACKLOG | DDLS | active, inactive divergence = false |
| YC_SO_BACKLOG_MDE | DDLX | active, inactive divergence = false |
| YUI_SO_BACKLOG | SRVD | active (active == inactive, SHA-256 identical) |
| YUI_SO_BACKLOG_O4 | SRVB | active, OData V4, category UI, published = false |

## Checks (per-object states)

| Check | Result | Classification |
|---|---|---|
| Syntax check per DDLS/DDLX (inactive draft, SAPRead SYNTAX) | PASS after fixes | STATIC_REVIEW |
| DDLS YI_SO_BACKLOG | PASS (search-help warnings only) | STATIC_REVIEW |
| DDLS YC_SO_BACKLOG | PASS | STATIC_REVIEW |
| DDLX YC_SO_BACKLOG_MDE | PASS | STATIC_REVIEW |
| ATC, all 5 objects (variant ZABAP_CLOUD_DEVELOPMENT_3TIER, run 068C2CDE34431FD1BD8E1C07692AF406) | FINDINGS (2 x priority 3) | STATIC_REVIEW |
| Data query YI_SO_BACKLOG on client 120 | PASS | INTEGRATION |
| Legacy equivalence counts | PASS | INTEGRATION |
| OData runtime of YUI_SO_BACKLOG_O4 | NOT_RUN - binding unpublished | - |
| FES presentation variants (pItem / pVariant) | NOT_RUN - needs published service | - |

## ATC findings (disclosed, not suppressed)

1. YI_SO_BACKLOG and 2. YC_SO_BACKLOG - priority 3 - "CDS entity has access control warning"
   (CDS Access Control Attributes check). Informational: both views declare
   @AccessControl.authorizationCheck: #CHECK and inherit the DCL of the released sources
   (I_SalesDocumentItem / I_SalesDocument / I_Customer). No own DCL was created; no exemption was
   requested. Earlier priority 1/2 usageType findings were fixed by setting serviceQuality #C
   (view exceeds 5 underlying tables, mixed data classes).
3. Earlier run also flagged the SRVB with "Error while checking the object with RAP runtime"
   (priority 3) because the binding was unpublished; the latest run reports 0 findings for SRVB.

## Equivalence evidence (client 120, read-only, 2026-12-10)

| Metric | Legacy expectation | Target measured |
|---|---|---|
| Open item count | 572 | 572 |
| Overdue items | 572 | 572 |
| CRITICAL band | 567 | 567 |
| WARNING band | 3 | 3 |
| OPEN band | 2 | 2 |
| Summary key groups | 86 | 86 |

Sample row: 3100004832/000010, sales org 1000, customer 0010000024, delivery 20260923, key date
20261210, open qty 1000, net 65750.00 THB, 78 overdue days, CRITICAL.

## Known differences / decisions

- D1 summary mode is a UI variant (groupBy + totals), not a second entity.
- D2 key date is $session.system_date; DAYS_BETWEEN is unavailable on this release, so DATS_DAYS_BETWEEN is used.
- D3 authorization is DCL #CHECK only (legacy V_VBAK_VKO check is not re-implemented).
- D4 owner publishes YUI_SO_BACKLOG_O4 in client 120; publication in 110 is not allowed (Customizing).
- D5 package is local / non-transportable.
- VA03 hotspot navigation is not part of v1.
- Row colors are not carried over (no direct FES equivalent; criticality is a v1.1 option).

## Open items (owner)

1. Publish YUI_SO_BACKLOG_O4 in client 120 (SAP Activate, publish service binding).
2. Open Fiori Elements preview and check the two presentation variants.
3. Decide on VA03 navigation, row criticality and a free key date for v1.1.

## Change timeline (generated from `command-log.jsonl`, append-only)

| # | Object | Intended action | Before hash | Status | Transport | Object version |
|---|---|---|---|---|---|---|
| CMD-001 | YI_SO_BACKLOG | create DDLS in TEST_DEMO_VSCODE_005 | - | RECONCILED_PARTIAL | - | - |
| CMD-002 | YI_SO_BACKLOG | write source + activate | - | RECONCILED_SUCCESS | - | - |
| CMD-003 | YC_SO_BACKLOG | create projection DDLS | - | RECONCILED_SUCCESS | - | - |
| CMD-004 | YC_SO_BACKLOG_MDE | create DDLX | - | RECONCILED_SUCCESS | - | - |
| CMD-005 | YUI_SO_BACKLOG | create SRVD | - | RECONCILED_SUCCESS | - | - |
| CMD-006 | YUI_SO_BACKLOG_O4 | create SRVB (OData V4 UI) | - | RECONCILED_SUCCESS | - | - |
| CMD-007 | five objects | ATC check | - | RECONCILED_SUCCESS | - | - |
| CMD-008 | YC_SO_BACKLOG_MDE | add @UI.facet identification reference | - | RECONCILED_SUCCESS | - | - |

`-` means the field is empty in the ledger. Rollback pointers (before hash, transport,
object version) were not recorded for this run, so a precise revert must use SAP's own
version management and the package's transport state. The package is LOCAL (D5), so no
correction transport exists for it. The ledger now warns when a record has no before hash
and accepts `--transport` / `--object-version` on `mark`; future runs can fill them.
