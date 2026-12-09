---
name: alv-to-rap-converter
description: >-
  Convert and modernize classic SAP ABAP ALV reports (REUSE_ALV, CL_GUI_ALV_GRID,
  SALV, selection screens, variants, events and editable behavior) into RAP and
  Fiori Elements List Report solutions. Use for ALV-to-RAP assessment, target
  provider decisions, metadata-extension and annotation design, value-help
  discovery, feature traceability and legacy-to-RAP equivalence checks.
  Analysis-specific gates live here; RAP build order lives in rap-lifecycle,
  read-only evidence rules in sap-abap-reverse-engineering, and the final stop
  in auto-abap-delivery. Model-triggered; no by-pongg suffix (agents only).
---
# ALV to RAP Converter Report

Display title: **ALV to RAP Converter Report by Pongg**. This is a
**model-triggered analysis skill**, not a second rule surface and not a
delivery coordinator. If this file disagrees with a named home below, that
home wins.

## One home for the rules

- ALV reverse engineering and read-only evidence: `sap-abap-reverse-engineering`
- RAP build order, behavior, service publication: `rap-lifecycle`
- Released API / Clean Core placement and DCL: `clean-core-decision-gates`
- Standard-first suitability (CDS vs Custom Entity): `sap-standard-api-analysis`
- Human gates and final stop `READY_FOR_UAT`: `auto-abap-delivery`
- Classic-to-RAP option fork: register row 176 (`IDEA`); extend
  `methodology-and-capability.md`, no new file
- Classic verification annex: register row 177 (`IDEA`); extend
  `evidence-and-uat.md`, never a new gate

Nothing here restates those rules. No G1-G9 ladder and no state past
`READY_FOR_UAT` — the delivery contract above wins.

## When to use

A classic ALV report is being assessed, redesigned or verified as a RAP
List Report. Work read-only until the owner approves scope-bound writes.

## Core workflow

1. Load `references/alv-specific-gates.md` for the ALV-specific checks
   (including the measured metadata-extension scope rules in §5 and the
   value-help discovery procedure in §6).
2. Inventory the legacy scope with `sap-abap-reverse-engineering` (ALV output
   contract, field catalog, variants, events, editable behavior). Read the real
   legacy source when it exists on the system; the exercise outline may be
   smaller than the program.
3. Decide the target provider (CDS View Entity first; Custom Entity only for
   BAPI/FM/class API/remote/procedural logic; virtual elements display-only).
   The provider decision extends the named homes, it does not replace them.
4. Resolve every released source and value-help entity on the target system
   before design: `API_STATE` for the release contract, `TADIR` plus a source
   read for value helps. Never assume an `I_<X>StdVH` exists.
5. Build and publish through `rap-lifecycle` only within approved scope, and
   follow gates §7-§10 for behavior, metadata extension, value help and
   publication.
6. Verify equivalence with `sap-data-verify` and `sap-evidence-audit`; use the
   kit label axes from `references/alv-specific-gates.md`, never a parallel
   `Verified/Inferred/Unknown/Conflict` axis.
7. Optional assessment JSON: run `validation/validate_assessment.py` when the
   script is present. It checks structural keys and dispositions only — a
   PASS is not equivalence evidence.

## Stop condition

Stop at every human gate in `auto-abap-delivery`. `READY_FOR_UAT` is the final
stop. No activation, publication, transport or production step is authorised
by this skill. Inferred intent is never an approved requirement.
