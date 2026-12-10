# Spec draft 0.1 - YSD_SO_BACKLOG_ANALYSIS (ALV) -> RAP Fiori Elements List Report

Run: RUN-20261210-YSDSOBACKLOG | System: GSD (S/4HANA 2023, SAP_BASIS 758) | Client: 110 (implement)
Test data: client 120 (Unit Test, category T) | Legacy program package: TEST_DEMO_VSCODE_005

## 1. Legacy scope inventory (from active source, PROG YSD_SO_BACKLOG_ANALYSIS)

Framework: SALV (CL_SALV_TABLE), two display modes.

Selection screen:
- s_vkorg (VBAK-VKORG, obligatory), s_kunnr, s_erdat, s_vbeln (header fields)
- p_item / p_cust radio (mode: item list vs customer summary), default item
- p_onlyod checkbox (only overdue, default X), p_keydt key date (default sy-datum, mandatory check)
- p_vari layout variant (REUSE_ALV_VARIANT_F4)

Read: VBAK inner join VBAP (abgru = space) left join KNA1 (name1).
Auth: V_VBAK_VKO ACTVT 03 per distinct VKORG (from VBAK data, not config).
Derived: open_qty = kwmeng - kbmeng (min 0); overdue_days = key_date - vdatu when open and vdatu < key date;
band CRITICAL (>=30), WARNING (>=7), OPEN (open qty), COMPLETE; row colors; aggregates.

Item list: VBELN hotspot -> VA03 (SET PARAMETER AUN). Summary: per VKORG/KUNNR/WAERK/VRKME with counts,
sum open qty, sum netwr, max overdue, critical count.

Variants: layout variants saved per report (SAVE 'A').

## 2. Target provider decision

Primary source I_SalesDocumentItem (released C0+C1) + association _SalesDocument to I_SalesDocument
(released C0+C1) for header fields and to I_Customer for customer name.
=> CDS View Entity (plain define view entity, no provider contract), read-only (no BDEF).
Precedent in the same package: YI/YC_SDOPENSALESORDERITEM + YUI_SD_OPEN_SO + YUI_SD_OPEN_SO_O4 (no behavior).

Summary mode: cannot aggregate in a List Report -> proposed as a second analytical entity or
OUT OF SCOPE v1 (DECISION).

## 3. Proposed objects (Y prefix, package TEST_DEMO_VSCODE_005, no collisions found)

| Object | Type | Name (proposed) |
|---|---|---|
| Interface view | DDLS | YI_SO_BACKLOG |
| Projection view | DDLS | YC_SO_BACKLOG |
| Metadata extension | DDLX | YC_SO_BACKLOG |
| Service definition | SRVD | YUI_SO_BACKLOG |
| Service binding (V4 UI) | SRVB | YUI_SO_BACKLOG_O4 |

## 4. Field mapping (legacy -> released API)

| Legacy | Source | Notes |
|---|---|---|
| vbeln | item.SalesDocument | key |
| posnr | item.SalesDocumentItem | key |
| vkorg | item.SalesOrganization | filter + column |
| kunnr | item.SoldToParty | filter + column |
| customer_name | _SalesDocument._SoldToParty.CustomerName | text |
| erdat | item.CreationDate | filter |
| vdatu | item.RequestedDeliveryDate | overdue base |
| matnr / arktx | item.Material (+ text) | |
| kwmeng / kbmeng | item.OrderQuantity / ConfdDelivQtyInOrderQtyUnit | |
| vrkme | item.OrderQuantityUnit | UoM |
| netwr / waerk | item.NetAmount / item.TransactionCurrency | amount + currency |
| open_qty | OrderQuantity - ConfdDelivQtyInOrderQtyUnit | calculated |
| overdue_days | days_between(RequestedDeliveryDate, key date) | needs key-date source |
| backlog_band | CASE on overdue_days/open qty | calculated |

## 5. Behavior / semantics changes (must be acknowledged)

- Legacy filters are on VBAK header fields; released API exposes them on item or header via
  association -> filter semantics must be validated (item-level SalesOrganization is VKORG_ANA).
- abgru = space restriction: need to check I_SalesDocumentItem rejection fields/filter.
- Legacy auth is an explicit V_VBAK_VKO check; RAP relies on DCL (#CHECK inherits I_SalesDocumentItem DCL).
- Key date parameter: legacy takes any date at runtime; CDS can only use session date unless the
  key date becomes a select option/parameter (DECISION: param vs NAV session date).

## 6. Open decisions (block or shape the build)

D1 Summary mode: analytical second entity, or v1 item list only?
D2 Key date: CDS view parameter (p_key_date) or $session.system_date?
D3 Authorization: keep DCL #CHECK only, or add explicit V_VBAK_VKO check (behavior)?
D4 Publication: client 110 is Customizing (publish not allowed). Publish in 120 / separate client?
D5 Transport: package is LOCAL - objects are non-transportable. Confirm this is intended.

## 7. Constraints recorded

- GSD 110 = Customizing client (category C) -> service publication is blocked there.
- 120 = Unit Test client with live SD test data (572 open items, 86 customer/currency/unit groups).
- RAP feature (days_between, $session) must be syntax-checked against SAP_BASIS 758 before use.
