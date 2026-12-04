# {{CAPABILITY_NAME}} — Functional Specification

> **Evidence status:** {{EVIDENCE_STATUS_SUMMARY}}
> **Architecture classes:** {{ARCHITECTURE_CLASSES}}
> **Overall confidence:** {{OVERALL_CONFIDENCE}}
> **Business evidence baseline:** {{BUSINESS_EVIDENCE_BASELINE_OR_NOT_PROVIDED}}

<!-- Canonical FSD structure for the RE skill. FSD is a business-facing capability description derived from the same evidence model as TS. It never replaces evidence IDs, evidence classes, limitation reporting, count hygiene, canonical-name validation, or final acceptance. Business background, standard gap, alternatives, personas, KPI, vision and priority require direct business evidence; otherwise mark UNVERIFIED_INTENT or omit. -->

## 1. Context

### 1.1 Business Background
{{FSD_BUSINESS_BACKGROUND}}
<!-- Direct business evidence required. From source alone: INTERPRETATION or UNVERIFIED_INTENT. -->

### 1.2 Why Is SAP Standard Not Appropriate or Sufficient?
{{FSD_STANDARD_GAP}}
<!-- Standard-capability or business evidence required. Never infer business rejection from custom code existence. -->

### 1.3 Alternative Approaches Considered
{{FSD_ALTERNATIVES}}
<!-- Options with evidence. No evidence → UNVERIFIED_INTENT or omit. -->

### 1.4 Out of Scope
{{FSD_OUT_OF_SCOPE}}
<!-- Three explicit groups: in scope / excluded-or-inaccessible with reason / expected-but-missing with bounded search record. -->

### 1.5 Assumptions
{{FSD_ASSUMPTIONS}}

### 1.6 Dependencies
{{FSD_DEPENDENCIES}}
<!-- Reuse TS dependency evidence and edge kinds. Keep full canonical names and occurrence/canonical counting. -->

### 1.7 Links
{{FSD_LINKS}}

## 2. Solution Design

This template is for a new custom application/transaction or a major enhancement. For a simple enhancement with no data-model/UI change, record that decision here and keep the same evidence gates.

### 2.1 Data Model
{{FSD_DATA_MODEL}}
<!-- Data elements, DDIC objects, fields, business meaning. Business meaning from code = INTERPRETATION. -->

### 2.2 User Interface
{{FSD_UI}}
<!-- Screens, fields, dynamic behaviour, navigation, UI technology. Evidence class per claim. -->

### 2.3 Enhancement Logic
{{FSD_ENHANCEMENT_LOGIC}}

### 2.4 Application Logic
{{FSD_APPLICATION_LOGIC}}
<!-- Inputs, processing/call or SQL logic, calculations, outputs, critical lineage. -->

### 2.5 Flow Diagram
{{FSD_FLOW_DIAGRAM}}
<!-- Mermaid summary. Full canonical names in node labels. >4 interacting components require a diagram. -->

### 2.6 Validation and Error Handling
{{FSD_VALIDATION_ERRORS}}

### 2.7 Authorizations
{{FSD_AUTHORIZATIONS}}
<!-- Map from TS authorization evidence. No role inference from code alone. -->

### 2.8 Extension of Associated Objects for Interfaces, Data Migration and Reporting
{{FSD_ASSOCIATED_OBJECTS}}
<!-- IDOC, APIs/BAPI/RFC/web service, LSMW, analytics data model. Suppress absent modules. -->

## 3. How to Test

{{FSD_TEST_SCENARIOS}}
<!-- Given/When/Then restates observed behaviour. Put EV IDs in the evidence locator column, not in the narrative sentence. Never present business-approved acceptance without direct business evidence. -->

## 4. Evidence and Acceptance

{{FSD_EVIDENCE_REGISTER}}
<!-- Stable EV-... IDs with object/type, source version or endpoint, location, read date. Keep full canonical names. Keep EV labels in this register and traceability table; narrative sections name object and location naturally. -->

{{FSD_CLAIMS_AND_LIMITATIONS}}
<!-- OBSERVED / INTERPRETATION / ASSUMPTION / NOT_COLLECTED / HYPOTHESIS / UNVERIFIED_INTENT. Include unresolved, provider-limited, evidence gaps, count hygiene. -->

{{FSD_TS_TRACEABILITY}}
<!-- If TS is also selected, map FSD claims to TS sections and the shared evidence model. -->

### Final Acceptance
{{FINAL_ACCEPTANCE_SUMMARY}}
<!-- Status declaration only: structural/semantic completion, remaining gaps, final outcome (ACCEPTED / ACCEPTED_WITH_LIMITATIONS / NOT_COMPLETE), and pointer to VALIDATION_REPORT.md when requested. -->

# Appendix. Evidence Pointer Register
{{EVIDENCE_POINTER_REGISTER}}

<!-- OPTIONAL MODULES: include only with direct business evidence; otherwise omit entirely. -->
## Optional Module: Problem or Opportunity
<!-- Requires ticket, BRD, interview, approved requirement, or equivalent evidence. -->
## Optional Module: Vision and Objectives
<!-- Requires approved product or business evidence. -->
## Optional Module: Success Metrics
<!-- Requires KPI definition, baseline, target, and owner. -->
## Optional Module: Release and Priority Context
<!-- Requires backlog, roadmap, release, transport, or approved priority evidence. -->
