# {{CAPABILITY_NAME}} — Functional Specification

> **Document purpose:** Describe the current functional behavior of an existing SAP solution from the evidence available at analysis time.
> **Evidence status:** {{EVIDENCE_STATUS_SUMMARY}}
> **Architecture classes:** {{ARCHITECTURE_CLASSES}}
> **Overall confidence:** {{OVERALL_CONFIDENCE}}
> **Business evidence baseline:** {{BUSINESS_EVIDENCE_BASELINE_OR_NOT_PROVIDED}}

<!-- Canonical FSD structure, adapted from the official SAP Reverse-Engineered Functional Specification. FSD derives from the same analysis and evidence model as TS and describes as-is capability, never approved future-state requirements. Business intent, personas, KPIs, vision, and priority require direct business evidence; otherwise mark UNVERIFIED_INTENT or omit. -->

## Dynamic Document Generation Policy (mandatory before writing)

Classify each section before writing it into exactly one class:

1. **Applicable with confirmed information** — include and document the confirmed functional behavior.
2. **Applicable but no corresponding behavior identified** — include one concise sentence stating what was reviewed and what was not identified; do not emit an empty table.
3. **Applicable but insufficient information** — include only when the gap matters to functional understanding; mark `Unknown` or `Confirmation Required`.
4. **Conflicting information identified** — include and mark `Conflict Identified`; do not pick one source as correct without further evidence.
5. **Not applicable to the analyzed solution** — omit the whole section: heading, tables, examples, and numbering.

Mandatory output rules:

- Never reproduce all template sections automatically; renumber the remaining sections sequentially.
- Never use `N/A`, `None`, or placeholder text for an unused section; remove guidance, sample values, and unused rows from the final document.
- Never generate a table without at least one meaningful entry.
- Never invent SAP objects, business rules, users, roles, interfaces, authorizations, configuration, error handling, or test results.
- Absence within the analyzed scope is not proof that a control does not exist; say what was reviewed.
- Include architecture-specific content only for the architecture actually identified.
- Keep terminology consistent across functional flow, business rules, data mapping, technical objects, and test scenarios.
- Map the source vocabulary to this skill's claim classes without dropping either side: `Verified`→`OBSERVED`, `Derived`→`INTERPRETATION`, `Assumed`→`ASSUMPTION`, `Unknown`/`Confirmation Required`→`NOT_COLLECTED`, `Conflict Identified`→`NOT_COLLECTED` with a conflict reason. Preserve `HYPOTHESIS` and `UNVERIFIED_INTENT`. The external kit has no equivalent for those two.
- Write the final document concisely and formally, suitable for Functional/Technical Consultants, Testers, Support, and Business Process Owners.

## Document Control

| Field | Value |
|---|---|
| Document Title | {{FSD_DOCUMENT_TITLE}} |
| Primary Object | {{FSD_PRIMARY_OBJECT}} |
| Business Process | {{FSD_BUSINESS_PROCESS_OR_UNKNOWN}} |
| SAP Landscape | {{FSD_SAP_LANDSCAPE_OR_UNKNOWN}} |
| Analysis Scope | {{FSD_ANALYSIS_SCOPE}} |
| Version / Status | {{FSD_VERSION_STATUS}} |
| Prepared By / Date | {{FSD_PREPARED_BY_DATE}} |

### Evidence Status

- **Verified**: directly supported by code, metadata, configuration, runtime, or test evidence.
- **Inferred / Interpretation**: strongly indicated but not explicitly confirmed.
- **Unknown / Confirmation Required**: not determinable from available evidence.
- **Conflict Identified**: evidence sources disagree.

# 1. Functional Overview

## 1.1 Purpose and Business Outcome

{{FSD_PURPOSE_OUTCOME}}
<!-- Three to five sentences: trigger, what the solution does, business objects involved, resulting outcome. Omit only when no evidence supports an outcome statement. -->

## 1.2 Solution Summary

{{FSD_SOLUTION_SUMMARY}}
<!-- Table: Entry Point | Processing Mode | Main Business Objects | Main Output or Update | Users or Consumers. Keep only rows with meaningful entries; unknown values use Unknown/Confirmation Required. -->

## 1.3 Scope and Limitations

{{FSD_SCOPE_LIMITATIONS}}
<!-- Two explicit groups: Included in Scope; Excluded or Requiring Confirmation (configuration not reviewed, runtime not verified, dynamic calls unresolved, objects outside scope). -->

# 2. Functional Flow and Business Rules

## 2.1 End-to-End Process Flow

{{FSD_END_TO_END_FLOW}}
<!-- Functional steps only: Trigger or Input | Functional Processing | Result. Implementation names belong in Section 5. Omit the whole section if no flow is evidenced. -->

## 2.2 Processing Scenarios

{{FSD_PROCESSING_SCENARIOS}}
<!-- Include only when behavior changes by document type, org data, status, source, or user action: Scenario | Condition | Processing Variation | Result. -->

## 2.3 Business Rules

{{FSD_BUSINESS_RULES}}
<!-- Rule ID | Condition | Rule/Calculation | Result | Priority. Observed fallback processing and any Conflict Identified as plain statements. Never invent approval. -->

# 3. Inputs, Outputs, and Data Mapping

## 3.1 Input and Selection Criteria

{{FSD_INPUTS_SELECTION}}
<!-- Include for reports/jobs/APIs/actions/events receiving input: Field | Business Description | Mandatory | Multiple/Range | Default or Validation. -->

## 3.2 Outputs and Data Updates

{{FSD_OUTPUTS_UPDATES}}
<!-- Target Object/Field | Business Description | Source/Derivation | Update Method | Processing Condition. When no persistent update exists, describe the output produced. -->

## 3.3 Data Sources and Configuration

{{FSD_DATA_SOURCES_CONFIG}}
<!-- SAP Object | Object Type | Functional Purpose | Key Selection/Join | Fields Used. Custom configuration only where it directly affects behavior. -->

## 3.4 Missing Data and Multiple-Record Handling

{{FSD_MISSING_MULTIPLE_RECORDS}}
<!-- Situation | Observed System Behavior | Functional Impact. No matching / multiple / blank / duplicate processing; mark Unknown where not evidenced. -->

# 4. Validation, Error Handling, and Authorization

## 4.1 Validations and System Messages

{{FSD_VALIDATIONS_MESSAGES}}
<!-- Validation ID | Condition | System Response | Processing Continues. Add message class/number when available; omit the table if nothing is evidenced. -->

## 4.2 Failure and Recovery Behavior

{{FSD_FAILURE_RECOVERY}}
<!-- Failure Point | Observed Handling | Recovery/Retry | Functional Impact. If no handling was found, state only that none was identified within the analyzed scope. -->

## 4.3 Authorization and Control Mechanisms

{{FSD_AUTHORIZATION_CONTROLS}}
<!-- Control Area | Observed Behavior: access, AUTHORITY-CHECK/DCL/RAP authorization, org restriction, change/audit log. Never infer business roles or SoD from technical names; use Confirmation Required. -->

# 5. Technical Realization

## 5.1 Main Technical Objects

{{FSD_MAIN_TECHNICAL_OBJECTS}}
<!-- Technical Object | Object Type | Functional Responsibility | Caller/Consumer. Full canonical names only. -->

## 5.2 Dependencies

{{FSD_DEPENDENCIES}}
<!-- Source Object | Relationship | Target Object | Functional Relevance. Reuse TS dependency evidence and edge kinds; keep occurrence/canonical counting. -->

## 5.3 Architecture-Specific Details

{{FSD_ARCHITECTURE_DETAILS}}
<!-- Keep only the subsection for the architecture actually identified: Program/Report/Job; Class or Function Module; Enhancement/BAdI/User Exit; RAP Application; CDS/Analytics; Interface/Integration; Other SAP Object. Omit all others including their headings. -->

# 6. Test Scenarios

{{FSD_TEST_SCENARIOS}}
<!-- Test ID | Scenario | Input/Preconditions | Expected Result | Rule or Object Covered. Restate observed behavior; remove scenarios not applicable. Put EV IDs in the evidence locator/appendix, never in narrative prose. -->

# 7. Findings and Open Questions

{{FSD_FINDINGS_OPEN_QUESTIONS}}
<!-- ID | Classification | Finding/Question | Impact | Responsible Party. Classifications: Unknown | Confirmation Required | Conflict Identified | Risk. Recommendations only if within the agreed scope. -->

# 8. Evidence, Acceptance, and Traceability

{{FSD_EVIDENCE_REGISTER}}
<!-- Stable EV-... IDs with object/type, source version/endpoint, location, read date. Full canonical names. EV labels live here and in traceability rows only, never in narrative prose. -->

{{FSD_CLAIMS_AND_LIMITATIONS}}
<!-- OBSERVED / INTERPRETATION / ASSUMPTION / NOT_COLLECTED / HYPOTHESIS / UNVERIFIED_INTENT; evidence gaps, count hygiene, provider limits. -->

{{FSD_TS_TRACEABILITY}}
<!-- If TS is also selected, map FSD claims to TS sections and the shared evidence model. -->

### Final Acceptance

{{FINAL_ACCEPTANCE_SUMMARY}}
<!-- Status declaration only: structural/semantic completion, remaining gaps, final outcome (ACCEPTED / ACCEPTED_WITH_LIMITATIONS / NOT_COMPLETE). -->

**Readiness for Functional Review:** the flow, rules, inputs, outputs, data reads/updates, applicable controls, test scenarios, and unresolved matters are documented without unsupported business claims.
