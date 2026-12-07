# ALV to RAP Converter Agent
## Detailed User Guide

**Version:** 1.0  
**Skill:** `alv-to-rap-converter`  
**Purpose:** Analyze, design, generate, verify, and review the conversion of classic ABAP ALV reports into SAP RAP and SAP Fiori Elements applications.

---

## Table of contents

1. [Purpose and operating principles](#1-purpose-and-operating-principles)
2. [What the Agent can and cannot do](#2-what-the-agent-can-and-cannot-do)
3. [Prerequisites](#3-prerequisites)
4. [Installation and setup](#4-installation-and-setup)
5. [Execution modes](#5-execution-modes)
6. [Required and recommended inputs](#6-required-and-recommended-inputs)
7. [Standard end-to-end workflow](#7-standard-end-to-end-workflow)
8. [How to run each mode](#8-how-to-run-each-mode)
9. [Decision tree used by the Agent](#9-decision-tree-used-by-the-agent)
10. [Human approval gates](#10-human-approval-gates)
11. [Expected deliverables](#11-expected-deliverables)
12. [Prompt library](#12-prompt-library)
13. [Worked example](#13-worked-example)
14. [Using the Agent with ABAP MCP and ADT](#14-using-the-agent-with-abap-mcp-and-adt)
15. [Assessment validation](#15-assessment-validation)
16. [Quality review checklist](#16-quality-review-checklist)
17. [Troubleshooting](#17-troubleshooting)
    - [Incident response workflow](#171-incident-response-workflow)
    - [Tool and connectivity failures](#172-tool-and-connectivity-failures)
    - [Source discovery failures](#173-source-discovery-failures)
    - [Architecture decision failures](#174-architecture-decision-failures)
    - [CDS and SADL failures](#175-cds-and-sadl-failures)
    - [Custom Entity failures](#176-custom-entity-failures)
    - [Fiori Elements and metadata failures](#177-fiori-elements-and-metadata-failures)
    - [Actions and transactional failures](#178-actions-and-transactional-failures)
    - [Authorization failures](#179-authorization-failures)
    - [Performance failures](#1710-performance-failures)
    - [Verification and equivalence failures](#1711-verification-and-equivalence-failures)
    - [Deployment and transport failures](#1712-deployment-and-transport-failures)
18. [Recommended operating model](#18-recommended-operating-model)
19. [Limitations and extension points](#19-limitations-and-extension-points)
20. [Quick-start checklist](#20-quick-start-checklist)

---

# 1. Purpose and operating principles

The Agent treats an ALV-to-RAP conversion as **reverse engineering plus SAP-native redesign**, not as direct syntax conversion.

A classic ALV report may combine several responsibilities in one executable program:

- Selection screen
- Database access
- Data enrichment
- Calculated fields
- Authorization checks
- ALV field catalog and layout
- Hotspots and navigation
- Custom GUI status and toolbar commands
- Editable-grid behavior
- BAPI, function module, or transaction calls
- File export and spool
- Background execution

A RAP/Fiori Elements solution normally separates these responsibilities into a semantic data model, behavior, service, UI metadata, navigation, actions, jobs, and authorization.

The Agent therefore follows these principles:

1. **Evidence before architecture**  
   Inspect actual source, metadata, runtime behavior, target release, and tool capability before selecting a RAP pattern.

2. **CDS/SADL before Custom Entity**  
   For read-only local relational data, prefer a CDS View Entity served through SADL. A Custom Entity requires a specific, evidence-backed reason.

3. **Business behavior before screen similarity**  
   Preserve selection semantics, calculations, authorization, actions, and outcomes rather than reproducing SAP GUI controls mechanically.

4. **No silent feature loss**  
   Every legacy capability must be mapped, redesigned, intentionally removed, blocked, or sent for a human decision.

5. **Verification before completion**  
   Activation alone is not proof of successful conversion. The result must be compared with the original ALV.

6. **Human control over consequential SAP operations**  
   Creation, activation, service publication, transport, deployment, and production release are separate approval boundaries.

---

# 2. What the Agent can and cannot do

## 2.1 Supported capabilities

The Agent can:

- Analyze `REUSE_ALV_GRID_DISPLAY`, `REUSE_ALV_GRID_DISPLAY_LVC`, `CL_GUI_ALV_GRID`, `CL_SALV_TABLE`, SALV hierarchy/tree, SALV IDA, and custom wrappers.
- Discover includes, classes, function modules, CDS views, DDIC objects, authorization objects, GUI status, transactions, and enhancements.
- Reconstruct selection-screen and runtime behavior.
- Build an ALV feature inventory and traceability matrix.
- Decide between List Report and alternative target experiences.
- Select among CDS View Entity, analytical CDS, Table Function, Virtual Element, Custom Entity, composition, Managed RAP, Managed RAP with Unmanaged Save, and Unmanaged RAP.
- Map toolbar commands and ALV events to RAP actions, functions, intent navigation, file services, or Application Jobs.
- Define RAP objects and their dependency order.
- Generate implementation artifacts when the connected tools allow it and approval has been granted.
- Run or coordinate syntax checks, activation, ATC, unit tests, OData tests, authorization tests, and legacy-versus-target comparison.
- Review an existing ALV-to-RAP implementation independently.

## 2.2 Operations that depend on connected tools

The Agent can only perform these operations when an ABAP/ADT/MCP tool explicitly supports them:

- Read repository objects directly from the SAP system
- Resolve where-used relationships
- Create or modify repository objects
- Activate objects
- Run ATC or ABAP Unit
- Publish service bindings
- Execute an OData request
- Run the original report and capture output
- Deploy the Fiori application
- Create or release a transport

If a connected MCP can only read source, the Agent must not claim that it can create, activate, debug, or execute objects.

## 2.3 Operations the Agent must not perform automatically

The Agent must not automatically:

- Choose a RAP feature without verifying target-release support
- Publish a service binding
- Deploy or transport objects
- Remove a legacy function
- Relax authorization
- Replace a BAPI with direct table updates
- Convert an editable ALV into a read-only Custom Entity
- Treat personal ALV variants as directly migratable Fiori variants
- Report the migration as complete without equivalence evidence

---

# 3. Prerequisites

## 3.1 Minimum prerequisites for assessment

For static assessment, provide:

- Main ABAP program or class
- All relevant includes
- Local and global classes used by the report
- Field catalog construction
- Selection-screen definitions
- Event handlers and user-command logic
- Data structures and DDIC references

Exported text files are sufficient if direct SAP connectivity is unavailable.

## 3.2 Recommended prerequisites for design

Provide or allow the Agent to discover:

- SAP S/4HANA or SAP_BASIS release
- ABAP language version of the target package
- Target software component and package
- OData V2/V4 and RAP capability
- SAPUI5/Fiori Elements constraints
- Clean Core policy and ATC variant
- Released API/CDS availability
- Expected data volumes
- Authorization roles or test users
- Representative selections and ALV outputs
- Critical shared variants

## 3.3 Additional prerequisites for implementation

Before generation or system mutation, define:

- Target package
- Naming convention
- Transport request or transport policy
- Allowed object types
- Mutation scope
- Activation permission
- Service publication permission
- Test data and test client
- Rollback or cleanup procedure

## 3.4 Recommended tool capabilities

A strong setup provides separate capabilities for:

- Repository read and dependency analysis
- Repository create/change/activate
- Syntax check, ATC, and ABAP Unit
- OData or service-preview execution
- File-system output for reports and evidence
- Optional SAP GUI or computer-use automation for legacy runtime capture

The Agent must discover actual tool capabilities instead of assuming that every MCP server supports every operation.

---

# 4. Installation and setup

## 4.1 Install the Skill

1. Download `skill.zip`.
2. Import or unpack it into the Skill location supported by the AI environment.
3. Confirm that the root directory is named `alv-to-rap-converter`.
4. Confirm that `SKILL.md` exists directly under that directory.
5. Ensure the `references`, `assets`, `agents`, and `scripts` directories remain inside the Skill.

Expected structure:

```text
alv-to-rap-converter/
├── SKILL.md
├── agents/
├── assets/
├── references/
└── scripts/
```

## 4.2 Configure the custom Agent

Use the following role as the Agent's primary instruction:

> You are an SAP ABAP modernization agent specializing in evidence-driven conversion of classic ALV reports into RAP and SAP Fiori Elements solutions. Use the `alv-to-rap-converter` Skill as the controlling workflow. Discover actual system and tool capabilities before selecting or executing operations. Prefer SAP-native and release-compatible patterns, maintain feature traceability, verify legacy-to-target equivalence, and stop at defined human approval boundaries.

Recommended Agent settings:

| Setting | Recommended value |
|---|---|
| Default mode | Assess |
| Mutation | Disabled until G6 approval |
| Service publication | Disabled until G7 approval |
| Transport/deployment | Manual approval only |
| Evidence style | Verified / Inferred / Unknown / Conflict |
| Output language | User-selected; English recommended for technical artifacts |
| Source loading | Dependency-driven, not entire-repository by default |
| Repair loop | Bounded and evidence-producing |

## 4.3 Connect tools

Connect only tools needed for the requested mode. For example:

- **Assess:** repository read, metadata read, file-system write
- **Design:** assessment capabilities plus release/API discovery
- **Generate:** repository create/change and syntax check
- **Verify:** activation, ATC, unit tests, OData execution, runtime comparison
- **Deploy:** service publication and deployment tools, only after approval

## 4.4 Run an initial capability check

First prompt:

> Use the ALV-to-RAP Converter Skill. Do not analyze a report yet. Inspect the connected tools and produce a Capability Profile showing which operations are supported for repository read, dependency discovery, create/change, activation, ATC, ABAP Unit, OData testing, SAP GUI execution, service publication, deployment, and transport. Mark unsupported or unverified operations as Unknown. Do not modify the SAP system.

Review the Capability Profile before starting a real conversion.

---

# 5. Execution modes

## 5.1 Assess mode

Use when deciding whether and how to migrate an ALV.

Produces:

- Source scope
- ALV behavior inventory
- Target suitability
- Architecture candidates
- Risks and unknowns
- Human decision inbox

Does not create SAP objects.

## 5.2 Design mode

Use after source scope is sufficiently understood.

Produces:

- Selected target floorplan
- Selected provider pattern
- Object model
- Selection and variant mapping
- Event/action mapping
- Authorization design
- Performance guards
- Verification plan
- Target object inventory

Does not modify the SAP system unless explicitly combined with Generate mode.

## 5.3 Generate mode

Use after architecture approval.

Generates objects in dependency order:

1. Data access and interface model
2. Query implementation if required
3. Authorization artifacts
4. Root/projection model
5. Behavior artifacts if justified
6. Metadata extension
7. Service definition
8. Service binding
9. Fiori Elements configuration
10. Tests and evidence artifacts

Creation and activation require explicit approval.

## 5.4 Verify mode

Use for a newly generated or existing target implementation.

Checks:

- Syntax and activation
- ATC
- ABAP Unit where applicable
- OData metadata
- Query filter/sort/paging/count behavior
- Key uniqueness
- Authorization
- Data equivalence
- Actions and messages
- Navigation
- Performance
- Export and background handling

## 5.5 Review mode

Use for independent architecture and quality review.

Typical findings include:

- Custom Entity used where CDS/SADL would be simpler
- Unstable entity key
- Paging after full retrieval
- Incorrect total count
- Missing filter operators
- N+1 API or SQL access
- Lost authorization semantics
- Editable ALV converted into an improper read-only design
- Missing variant or action mapping
- Unsupported release assumptions

---

# 6. Required and recommended inputs

## 6.1 Minimum request contract

Include:

```text
Main object:
Target mode: Assess | Design | Generate | Verify | Review
Target system/release:
Target package:
Mutation permission:
Known constraints:
```

If a value is unknown, write `Unknown`. Do not invent it.

## 6.2 Recommended detailed request

```text
Main report/transaction: ZSD_OPEN_ORDER / ZSD_OPEN
Current package: ZSD_REPORTS
Target package: ZRAP_SD
Target landscape: S/4HANA 2023 on-premise
ABAP language version: Standard ABAP
Target UX: To be decided by the Agent
Expected maximum rows: 200,000
Typical filtered rows: 2,000-10,000
Important variants: SALES_ORG_OVERVIEW, OVERDUE
Known actions: Display sales order, release order, export Excel
Authorization: V_VBAK_VKO and custom Z_SD_REL
Requested mode: Assess and Design only
Mutation permission: None
Required output language: English
```

## 6.3 Runtime evidence

For higher-confidence results, provide at least three scenarios:

1. Normal selection with typical row volume
2. Edge selection with no or few records
3. Largest permitted selection

For transactional reports, add:

- Successful action
- Validation failure
- Authorization failure
- Partial-success or mass-processing scenario

---

# 7. Standard end-to-end workflow

## Phase 1: Capability discovery

The Agent determines:

- Target release and language version
- RAP and binding support
- Released APIs
- Connected-tool permissions
- Package and transport constraints

**Exit condition:** Capability Profile created. Unknown capabilities are explicit.

## Phase 2: Scope discovery

The Agent follows dependencies from the main object and finds:

- Includes and classes
- Data sources
- APIs and function modules
- Field catalog and events
- GUI status
- Authorization
- Variants
- Enhancements

**Exit condition:** Source-scope inventory is sufficiently complete or G1 is raised.

## Phase 3: Behavioral reconstruction

The Agent reconstructs:

- Selection semantics
- Data retrieval and enrichment
- Calculated fields
- Semantic keys
- Currency and units
- Interaction and navigation
- Update behavior
- Export, spool, and jobs

**Exit condition:** Legacy behavior model and evidence statuses created.

## Phase 4: Target-experience decision

The Agent decides whether the target should be:

- Fiori Elements List Report
- List Report plus Object Page
- Analytical List Page or analytical application
- Transactional RAP application
- Application Job
- Form/output service
- Freestyle UI5 application
- Hybrid solution

**Exit condition:** G2 approval if target experience changes materially from the initial expectation.

## Phase 5: Architecture decision

The Agent selects:

- CDS/SADL
- CDS aggregation
- Table Function
- Virtual Element
- Custom Entity
- Composition/association
- Managed/Unmanaged behavior
- Actions/functions/jobs

**Exit condition:** Architecture Decision Record and G3 approval.

## Phase 6: Detailed design

The Agent builds:

- Object graph
- Selection mapping
- Variant mapping
- Field mapping
- Interaction mapping
- Authorization design
- Resource guards
- Verification cases

**Exit condition:** All significant features have dispositions.

## Phase 7: Generation

The Agent generates objects incrementally. It must not generate every object and activate them all at once without intermediate checks.

**Exit condition:** Target objects reach the approved state, such as Generated or Activated.

## Phase 8: Verification and repair

The Agent runs checks, repairs failures within the approved scope, and records evidence.

**Exit condition:** Mandatory tests pass, or remaining failures are handed off with clear blockers.

## Phase 9: Publication and deployment

This phase is separately approved and can include:

- Service binding publication
- Fiori app deployment
- Catalog/target mapping setup
- Transport release
- UAT
- Production release

**Exit condition:** Exact state is reported without conflating publication, deployment, transport, UAT, and production.

---

# 8. How to run each mode

## 8.1 Run Assess mode

Prompt:

> Use the `alv-to-rap-converter` Skill in Assess mode for report `ZSD_OPEN_ORDER`. Read all relevant includes, classes, DDIC/CDS dependencies, ALV field catalog, selection-screen logic, events, authorization, variants, and update behavior that are accessible through the connected tools. Do not create or modify any SAP object. Produce an adaptive Migration Assessment, evidence statuses, a feature inventory, target-experience candidates, architecture candidates, risks, unknowns, and Decision Inbox.

Review:

- Is source scope complete?
- Did the Agent find all event handlers?
- Did it distinguish read-only navigation from data-changing actions?
- Did it identify dynamic selection logic?
- Did it report unknowns instead of guessing?

## 8.2 Run Design mode

Prompt:

> Continue the approved assessment in Design mode. Select the preferred target architecture using the Skill's decision tree. Prefer CDS/SADL for local set-based read-only data, and require explicit justification for Custom Entity, Table Function, or Virtual Element. Produce the target object graph, selection/variant/field/action mapping, authorization design, performance and paging strategy, feature traceability matrix, implementation sequence, verification plan, and approval points. Do not create objects.

Review the rejected alternatives as carefully as the selected architecture.

## 8.3 Run Generate mode safely

Prompt:

> Use the approved design in Generate mode. You may create and activate objects only in package `ZRAP_SD` and only for the approved object inventory. Do not publish the service binding, create or release a transport, deploy a Fiori application, or modify objects outside the package. Generate incrementally in dependency order, run syntax checks after each group, repair failures within scope, and record every created or changed object with activation evidence.

A good approval is narrow. Avoid prompts such as “create everything needed” without package, object, and publication boundaries.

## 8.4 Run Verify mode

Prompt:

> Use Verify mode for the original report `ZSD_OPEN_ORDER` and the target RAP service. Compare the same representative selections. Verify key uniqueness and stability, row counts, field values, calculations, currency/unit semantics, filters including ranges and exclusions, sort, paging, total count, authorization, actions, navigation, export, and representative/worst-permitted performance. Normalize null/initial values, decimal precision, language texts, and time zones before comparison. Do not publish or transport anything. Produce evidence and classify each mismatch.

## 8.5 Run Review mode

Prompt:

> Review the existing ALV-to-RAP implementation independently. Do not assume the selected architecture is correct. Check whether CDS/SADL should replace Custom Entity, whether filtering and paging are pushed down, whether count is calculated before paging, whether the entity key is stable and unique, whether authorization semantics were preserved, whether actions use an appropriate transactional contract, whether there are N+1 calls, and whether every legacy feature has a traceability disposition. Produce prioritized findings with evidence and concrete remediation.

---

# 9. Decision tree used by the Agent

## 9.1 Target floorplan

```text
Is the primary work tabular search, filtering, listing, and row interaction?
├── Yes → List Report candidate
└── No
    ├── Aggregated KPIs/pivot → Analytical target
    ├── Hierarchy/tree-centric → Hierarchy-capable or custom target
    ├── Guided multistep work → Freestyle/wizard
    ├── Long batch execution → Application Job
    └── Print/output-centric → Output service/form
```

## 9.2 Read-only versus transactional

```text
Does the report persist business changes?
├── No → Read-only provider decision
├── Local CRUD → Managed RAP
├── Managed lifecycle with legacy save → Managed RAP with Unmanaged Save
└── Legacy/API-controlled lifecycle → Unmanaged RAP
```

## 9.3 Data provider

```text
Is the data local and relational?
├── Yes
│   ├── Set-based CDS-expressible → CDS View Entity + SADL
│   ├── Aggregation → CDS aggregation/analytical model
│   └── Justified DB procedural set logic → Table Function candidate
└── No or procedural
    ├── BAPI/FM/class/remote/mixed source → Custom Entity candidate
    └── Long-running/unbounded → Integration or Application Job
```

## 9.4 Calculated field

```text
Can it be calculated in CDS?
├── Yes → CDS expression
└── No
    ├── Display-only, bounded page, not filter/sort/group relevant → Virtual Element
    ├── Query-wide procedural requirement → Custom Entity/provider
    └── Reusable transactional business logic → Domain/BO service
```

## 9.5 ALV command

```text
What does the command mean?
├── Open another object/app → Intent navigation
├── Change selected record → Instance action
├── Create from context → Factory action
├── Non-instance command → Static action
├── Stateless calculation → Function
├── Long-running mass work → Application Job
└── File generation → Export or file/media service
```

---

# 10. Human approval gates

| Gate | Decision | Typical approver |
|---|---|---|
| G1 | Source scope is complete enough | ABAP developer/owner |
| G2 | Target experience is appropriate | Product owner + UX/architect |
| G3 | RAP architecture is approved | SAP architect/lead developer |
| G4 | Feature redesign or removal is accepted | Product owner/business owner |
| G5 | Authorization design is approved | Security + application owner |
| G6 | Object creation/activation is allowed | Development lead |
| G7 | Service publication is allowed | Development/platform owner |
| G8 | Equivalence and UAT are accepted | Business/UAT owner |
| G9 | Transport/deployment is allowed | Release/change management |

An approval should include scope, for example:

> G6 approved for creating and activating the listed objects in package `ZRAP_SD` in DEV only. Service publication, deployment, transport release, and changes outside that package are not approved.

---

# 11. Expected deliverables

The Agent uses an adaptive structure and omits irrelevant sections.

## 11.1 Migration Assessment

Contains:

- Executive assessment
- Environment capability
- Source scope
- Legacy behavior
- Target suitability
- Architecture candidates
- Risks and unknowns
- Decision Inbox

## 11.2 Architecture Decision Record

Contains:

- Selected pattern
- Evidence and assumptions
- Release constraints
- Rejected alternatives
- Security and performance implications
- Resource guards
- Human approvals

## 11.3 Feature Traceability Matrix

Minimum fields:

| Field | Meaning |
|---|---|
| Legacy feature | Existing capability |
| Evidence | Object, method, statement, metadata, or runtime proof |
| Target | RAP/Fiori implementation |
| Disposition | Mapped, Redesigned, Intentionally Removed, Blocked, or Requires Human Decision |
| Rationale | Why the mapping was selected |
| Verification | How it will be tested |
| Approval | Required owner or gate |

## 11.4 Target Object Inventory

Example:

| Order | Object | Type | Purpose | Status |
|---:|---|---|---|---|
| 1 | `ZI_SDOpenOrder` | Interface CDS | Semantic data model | Designed |
| 2 | `ZC_SDOpenOrder` | Projection CDS | Service-facing model | Designed |
| 3 | `ZC_SDOpenOrder_MDE` | Metadata extension | List/filter annotations | Designed |
| 4 | `ZUI_SD_OPEN_ORDER` | Service definition | Service exposure | Designed |
| 5 | `ZUI_SD_OPEN_ORDER_O4` | Service binding | OData V4 UI | Pending approval |

## 11.5 Verification Report

Must distinguish:

- Passed
- Failed
- Blocked
- Not executed
- Not applicable

Each result should include concrete evidence rather than a generic statement.

---

# 12. Prompt library

## 12.1 Analyze a read-only SALV report

> Analyze `ZFI_AGING_REPORT` with the `alv-to-rap-converter` Skill in Assess mode. Determine whether it is genuinely read-only, reconstruct all selection and calculation behavior, and evaluate whether CDS/SADL can support the target. Treat Custom Entity as a fallback requiring explicit justification. Do not modify SAP objects.

## 12.2 Analyze an editable ALV

> Analyze `ZMM_MASS_UPDATE` and focus on editable-grid behavior, `DATA_CHANGED`, validation, enqueue/dequeue, update APIs, commit handling, authorization, mass-processing semantics, and partial failures. Decide whether Managed RAP, Managed RAP with Unmanaged Save, or Unmanaged RAP best preserves the business transaction. Do not model editing as a read-only Custom Entity.

## 12.3 Analyze a complex procedural report

> Analyze `ZSD_COMPLEX_REPORT`. Decompose its complexity into SQL joins, aggregations, procedural enrichment, remote/API calls, calculated fields, and actions. Decide separately whether each part belongs in CDS, a Table Function, Virtual Element, Custom Entity, RAP action, or Application Job. Report N+1 and unbounded-volume risks.

## 12.4 Review a Custom Entity

> Review the Custom Entity and `IF_RAP_QUERY_PROVIDER` implementation for filter support, range/exclusion semantics, sorting, deterministic paging, total count before paging, requested elements, authorization before count, stable keys, maximum page size, exception handling, N+1 calls, and source-volume bounds. Identify any request option that is ignored silently.

## 12.5 Map selection screen and variants

> Analyze all `PARAMETERS`, `SELECT-OPTIONS`, `AT SELECTION-SCREEN`, listboxes, radio buttons, search helps, report variants, and ALV layout variants. Classify each input as a data filter, query parameter, UI control, action parameter, or job parameter. Propose Fiori views/value helps/defaults without claiming that classic variants are directly importable.

## 12.6 Verify data equivalence

> Compare the ALV and RAP results for the supplied test scenarios. Sort by semantic key; normalize initial/null values, decimal scale, currency/unit, text language, date/time zone, and presentation-only fields. Compare row counts, duplicate keys, calculated columns, totals, and authorization-filtered results. Classify every mismatch and do not declare equivalence if any mandatory scenario remains untested.

---

# 13. Worked example

Assume report `ZSD_OPEN_ORDER` has:

- `SELECT-OPTIONS`: sales organization, customer, document date
- Local joins across sales-order tables
- `READ_TEXT` in a loop
- Calculated open quantity
- Hotspot on sales-order number
- Toolbar button to release selected orders
- Excel export
- Authorization checks for sales organization and release action

## 13.1 Expected Agent analysis

1. Classify the report as a List Report candidate.
2. Separate display/query behavior from release behavior.
3. Prefer CDS for local joins and open-quantity calculation if set-based.
4. Investigate text retrieval and remove row-by-row `READ_TEXT` if a released association/API or bulk strategy exists.
5. Map the sales-order hotspot to intent-based navigation.
6. Model release as a transactional action only after analyzing API, locking, authorization, commit, idempotency, and partial success.
7. Preserve sales-organization read authorization and use separate action authorization if required.
8. Use standard Fiori export if it meets volume and formatting requirements; otherwise design asynchronous extraction.

## 13.2 Example architecture outcome

```text
CDS Interface View
  → CDS Projection
  → Metadata Extension
  → Service Definition
  → OData V4 UI Service Binding
  → Fiori Elements List Report

Release command
  → RAP action or separate transactional BO

Large export
  → Standard export within limit
  → Application Job/file service above limit
```

## 13.3 Example human decisions

- Whether long text is essential in the initial table or only on the Object Page
- Whether release must support 10,000 selected orders interactively
- Whether personal ALV variants need user recreation
- Whether the release API is permitted under Clean Core policy

## 13.4 Example verification scenarios

| Scenario | Selection | Expected focus |
|---|---|---|
| Normal | One sales organization, 30 days | Row and field equivalence |
| Multi-range | Two organizations, excluded customer | Range/exclusion semantics |
| No data | Future date | Empty response and count |
| High volume | Broad permitted date range | Paging and performance |
| Unauthorized | Restricted organization | Read access |
| Release success | Eligible order | Action result and refresh |
| Release failure | Ineligible status | Validation and reported message |

---

# 14. Using the Agent with ABAP MCP and ADT

## 14.1 Read-only tool configuration

The Agent can perform Assess, Design, and much of Review mode when tools can:

- Read source
- Read metadata
- Resolve dependencies
- Read CDS/DDIC definitions
- Save findings to the file system

It must produce an implementation plan rather than claim that objects were created.

## 14.2 Write-capable tool configuration

Before Generate mode, verify the tool supports the specific object types required:

- CDS DDL source
- Metadata extension
- DCL
- Behavior definition and projection
- ABAP classes
- Service definition
- Service binding
- Fiori artifacts if included

A tool that can create classes may not support service bindings. Unsupported artifacts should be generated as source files or handoff instructions, not falsely reported as created.

## 14.3 Debug-assisted analysis

If runtime debugging remains human-controlled in Eclipse ADT:

1. Human starts the report and reaches relevant breakpoints.
2. Human captures runtime values, call stacks, selected branches, SQL/API behavior, and output.
3. Agent reads static source through ABAP MCP.
4. Agent stores runtime findings through the file-system tool.
5. Agent updates evidence status from Inferred to Verified where justified.

Do not assume the Agent can control Eclipse debugging unless a connected tool explicitly provides that capability.

## 14.4 Context and token efficiency

Use staged retrieval:

1. Load the main program and direct includes.
2. Extract referenced entities and calls.
3. Follow only dependencies relevant to data, behavior, security, and UI.
4. Summarize each object before loading deeper dependencies.
5. Load conditional Skill references only when the corresponding pattern is detected.
6. Preserve an evidence index so unchanged source does not need repeated full analysis.

Do not truncate the intended source scope silently to save tokens. If limits are reached, checkpoint the run and state what remains.

---

# 15. Assessment validation

The Skill contains `scripts/validate_assessment.py`.

It validates that an assessment JSON contains:

- `environment`
- `source_scope`
- `target_experience`
- `architecture`
- `traceability`
- `verification`
- `delivery_state`

Each traceability item must use one of these dispositions:

- `Mapped`
- `Redesigned`
- `Intentionally Removed`
- `Blocked`
- `Requires Human Decision`

Example command:

```bash
python scripts/validate_assessment.py assessment.json
```

Example minimal JSON:

```json
{
  "environment": {"release": "S/4HANA 2023"},
  "source_scope": {"main": "ZSD_OPEN_ORDER"},
  "target_experience": "Fiori Elements List Report",
  "architecture": {"pattern": "CDS View Entity plus SADL"},
  "traceability": [
    {
      "legacy_feature": "Sales order hotspot",
      "disposition": "Mapped",
      "target": "Intent-based navigation"
    }
  ],
  "verification": {"status": "Planned"},
  "delivery_state": "DESIGNED"
}
```

The validator checks structural completeness. It does not prove that the architecture or SAP implementation is correct.

---

# 16. Quality review checklist

## 16.1 Architecture

- [ ] Target floorplan matches the actual user task.
- [ ] CDS/SADL was evaluated before Custom Entity.
- [ ] Table Function has a justified database-side reason.
- [ ] Virtual Elements are limited to appropriate display calculations.
- [ ] Transactional ALV behavior maps to a proper RAP BO.
- [ ] Long-running work is not forced into an interactive request.

## 16.2 Query contract

- [ ] Stable unique entity key is proven.
- [ ] All required filter operators are supported.
- [ ] Authorization is applied before count and paging.
- [ ] Sort order is deterministic.
- [ ] Count represents all filtered rows, not only the current page.
- [ ] Paging does not require unbounded retrieval.
- [ ] Requested elements are used where they reduce expensive work.

## 16.3 Semantics

- [ ] Amount fields have currency references.
- [ ] Quantity fields have unit references.
- [ ] Text and language behavior is preserved.
- [ ] Date/time-zone behavior is explicit.
- [ ] ALV key columns were not assumed to be entity keys.

## 16.4 Interaction

- [ ] Navigation is separated from business actions.
- [ ] Action parameters and value help are defined.
- [ ] Locking, ETag, authorization, validation, and idempotency are addressed.
- [ ] Partial-success behavior is defined for mass actions.
- [ ] Messages use appropriate RAP `reported` and `failed` semantics.

## 16.5 Verification

- [ ] Representative and edge selections were tested.
- [ ] Duplicate keys were checked.
- [ ] Row counts and field values were compared.
- [ ] Calculations and totals were compared.
- [ ] Positive and negative authorization were tested.
- [ ] Performance was measured for normal and worst permitted requests.
- [ ] Feature traceability has no unexplained omissions.

---

# 17. Troubleshooting

This chapter is an operational runbook. Do not repair a symptom before identifying the failing layer and preserving evidence. The Agent should keep the last known good delivery state and must not broaden mutation scope merely to make a check pass.

## 17.1 Incident response workflow

Use this sequence for every failure:

1. **Freeze the state**: record mode, phase, object list, system/client, package, transport, user, timestamp, last successful check, and exact failing operation.
2. **Capture evidence**: error text, ADT Problems view, activation log, ATC finding, HTTP status, response body, request URI/options, ST22 dump ID, SU53 result, STAUTHTRACE excerpt, ST05/SQL Monitor evidence, or browser console/network entry as applicable.
3. **Classify the failing layer**:
   - Tool/connector
   - Source discovery
   - ABAP syntax/activation
   - CDS semantic model
   - RAP behavior
   - Service exposure/OData
   - Fiori Elements metadata/UI
   - Authorization
   - Performance/resource limit
   - Equivalence/test data
   - Deployment/transport
4. **Reproduce minimally**: use the smallest object, selection, filter, page size, or action instance that still fails.
5. **Compare with the last known good state**: source diff, metadata diff, active/inactive versions, service metadata, and changed configuration.
6. **Choose the narrowest repair**: do not switch architecture solely to bypass an implementation error.
7. **Re-run the failed check plus adjacent regression checks**.
8. **Record disposition**: Resolved, Workaround, Blocked, Requires Human Decision, or Environment Defect.

### Mandatory incident record

```text
Issue ID:
Phase and delivery state:
System/client/user:
Affected objects:
Observed symptom:
Exact error/code:
Reproduction:
Evidence locations:
Expected behavior:
Suspected layer:
Root cause:
Repair applied:
Checks rerun:
Result:
Residual risk:
Approval required:
```

### Stop conditions

Stop the repair loop when any of these occurs:

- The repair requires modifying an unapproved package or object.
- The error points to missing release support or an unreleased API.
- Authorization change is required.
- Data loss, direct table update, or transport rollback is possible.
- Two repair attempts change the symptom without producing a verified root cause.
- Test data or expected results are insufficient to establish correctness.

## 17.2 Tool and connectivity failures

### Symptom: Agent cannot read an ABAP object

**Likely causes**

- Wrong SAP system/client or destination alias
- Tool supports classes but not the requested repository object type
- Object is generated, local, inactive, or outside the accessible package
- Missing repository authorization
- Name passed without namespace/package context

**Diagnosis**

1. Ask the tool for its supported operations and object types.
2. Read a known object in the same package.
3. Check active versus inactive version in ADT.
4. Verify exact object type, name, package, and namespace.
5. Use ADT Repository Browser or SE80 as a human cross-check.
6. If access is denied, capture SU53 immediately; use STAUTHTRACE only with security approval.

**Resolution**

- Correct the destination, object type, or exact name.
- Export unsupported object types as source files.
- Mark inaccessible evidence `Unknown`; do not infer missing logic.
- Ask for narrowly scoped repository-read authorization rather than broad development access.

### Symptom: Tool can read but cannot create or activate

**Likely causes**

- Connector is intentionally read-only
- Missing S_DEVELOP or package/transport authorization
- Object type not implemented by the connector
- Target package language version rejects the artifact
- Object is locked in another transport or session

**Diagnosis**

- Compare the capability profile with the requested operation.
- Try syntax validation without mutation if supported.
- Check transport ownership and ADT lock information.
- Verify package and software component.

**Resolution**

- Generate source/handoff artifacts for manual ADT creation.
- Do not use SAP GUI scripting as a hidden replacement for missing repository APIs.
- Request G6 approval only after the tool is confirmed write-capable.

### Symptom: MCP call times out or returns truncated content

**Diagnosis**

- Determine whether timeout occurs by object size, dependency expansion, or server load.
- Request source by include/method or bounded line range.
- Check whether the connector returns a continuation handle.

**Resolution**

- Retrieve incrementally and preserve an evidence index.
- Do not restart full-repository retrieval repeatedly.
- If a single generated object cannot be retrieved safely, export it manually and mark provenance.

## 17.3 Source discovery failures

### Symptom: Agent finds columns but misses business behavior

**Likely cause:** analysis stopped at the output internal table or ALV display call.

**Required search**

- `SET PF-STATUS`, `USER_COMMAND`, `I_CALLBACK_USER_COMMAND`
- Registered handlers for `CL_GUI_ALV_GRID`, `CL_SALV_EVENTS_TABLE`, hotspot, double click, toolbar, `DATA_CHANGED`, `ONF4`
- `AUTHORITY-CHECK`, `ENQUEUE_`, `DEQUEUE_`, `COMMIT WORK`, update/task calls
- BAPI/FM/RFC/HTTP calls
- `SUBMIT`, `JOB_OPEN`, spool/download, `GUI_DOWNLOAD`
- `AT SELECTION-SCREEN`, `AT SELECTION-SCREEN OUTPUT`, MODIF ID, variants
- Enhancements, BAdIs, user exits, customizing switches

**Exit criterion:** every discovered callback, handler, and custom function code has a disposition in traceability.

### Symptom: Dynamic field catalog cannot be reconstructed statically

**Diagnosis**

- Identify runtime field-symbol/dynamic type creation, configuration-driven columns, RTTI, and variant-dependent fields.
- Capture the final field catalog and output structure at runtime for representative modes.

**Resolution choices**

1. Create separate stable target views for known business scenarios.
2. Redesign as analytical/freestyle UI if columns are genuinely dynamic.
3. Reject a static Fiori Elements List Report when the entity contract cannot remain stable.

Do not create a wide entity containing every possible technical field merely to imitate dynamic ALV output.

### Symptom: Dependencies expand without a clear boundary

Use relevance tiers:

- Tier 1: directly executed data, behavior, authorization, and UI logic
- Tier 2: reusable domain services and structures called by Tier 1
- Tier 3: framework utilities with no report-specific semantics

Analyze Tier 1 fully, Tier 2 to the required contract, and Tier 3 only when behavior depends on its implementation. Record excluded objects and why they are out of scope.

## 17.4 Architecture decision failures

### Symptom: Agent chooses Custom Entity too quickly

Require a **SADL Eligibility Assessment**:

```text
Local relational source:
CDS-expressible joins/calculation:
Filter pushdown:
Sort pushdown:
Paging/count:
DCL suitability:
Remote/procedural dependency:
Reason CDS was rejected:
```

If local CDS can provide filter, sort, paging, count, semantics, and authorization, use CDS/SADL. Complexity of the legacy ABAP alone is not a valid Custom Entity reason.

### Symptom: Agent forces every ALV into a List Report

Reassess the primary task:

- Pivot/KPI/aggregation-heavy: analytical model or Analytical List Page
- Tree/hierarchy-centric: hierarchy-capable or custom UI
- Guided multistep processing: freestyle UI/wizard
- Long-running extraction: Application Job
- Print-centric output: form/output service
- Dense spreadsheet editing: dedicated transactional UI

Raise G2 if the target floorplan changes.

### Symptom: Editable ALV became read-only

Reconstruct:

- Editable fields and field-level enablement
- `DATA_CHANGED` validation
- Lock and commit behavior
- Save API and status transitions
- Mass change and partial success
- Authorization by operation

Then decide Managed RAP, Managed RAP with Unmanaged Save, or Unmanaged RAP. A read-only Custom Entity plus ad hoc action is not a substitute for a transactional BO when consistent persistence is required.

### Symptom: Architecture changes merely to make activation pass

Treat activation errors as implementation evidence, not proof that the approved architecture is wrong. Change architecture only when the error reveals a verified release limitation, unsupported contract, or invalid semantic assumption, and reopen G3.

## 17.5 CDS and SADL failures

### Symptom: CDS activation fails

**Diagnosis order**

1. Record the exact DDL source line and activation message.
2. Verify referenced entities are active and visible from the package/language version.
3. Check element aliases, data-type compatibility, association ON conditions, cardinality, annotations, parameters, and authorization annotations.
4. Verify released API status for ABAP Cloud packages.
5. Activate dependencies before projections, metadata extensions, service definitions, and bindings.

**Common root causes**

- Referencing a classic table/API forbidden by package language version
- Association field not exposed or ON condition type mismatch
- Amount/quantity annotation references a missing currency/unit element
- Projection exposes unsupported or renamed element
- Annotation unsupported on the target release

Do not remove semantic annotations merely to activate; repair the semantic model or document a verified release-compatible alternative.

### Symptom: Duplicate or apparently overwritten rows in Fiori

**Primary suspect:** entity key is not unique or stable.

**Diagnosis**

- Compare total rows with distinct candidate-key rows for representative and broad selections.
- Include item, schedule-line, language, or source-system components when they define entity identity.
- Check joins and associations for row multiplication.
- Inspect `$metadata` to confirm exposed key properties.

**Resolution**

- Select a stable business/technical composite key.
- Correct join cardinality or pre-aggregate to the intended grain.
- Never use a generated row number unless it is deterministic across filter, sort, paging, and refresh.

### Symptom: Amount or quantity is formatted incorrectly

Check:

- ABAP/CDS data type and decimal scale
- `@Semantics.amount.currencyCode`
- `@Semantics.quantity.unitOfMeasure`
- Currency/unit element exposure
- Conversion or aggregation across mixed currencies/units

Never aggregate amounts across currencies without grouping or explicit conversion logic.

### Symptom: Filter is ignored or unavailable

Check whether the property is exposed, filterable, parameterized, calculated, or hidden by metadata. For CDS, ensure the filter can be translated by SADL. For calculated fields, move the calculation into CDS or redesign when filtering is required; a display-only virtual element is usually not a valid filter basis.

### Symptom: Text association or value help is blank

Check language key, client, association ON condition, text element annotations, value-help entity exposure, additional binding, authorization, and whether the value-help service is included in the same service definition. Test the value-help entity directly before debugging the UI.

## 17.6 Custom Entity failures

### Symptom: Query provider throws `CX_RAP_QUERY_PROVIDER`

Capture the underlying exception and request options. Validate each call before use:

- Is data requested?
- Is total count requested?
- Can the filter be converted to ranges?
- Are requested sort fields supported?
- Is paging bounded?
- Are requested elements available?

Map unsupported query options to a clear controlled exception. Never catch all exceptions and return an empty result, because that disguises defects as “no data.”

### Symptom: Total count is wrong

Correct sequence:

1. Parse and validate filter.
2. Apply authorization scope.
3. Retrieve or count the complete filtered result.
4. Set total number of records.
5. Apply deterministic sort.
6. Apply skip/top paging.
7. Set page data.

Do not set total count from the paged internal table.

### Symptom: Paging duplicates or skips records

Ensure sort order is deterministic and ends with unique key fields. If the remote API uses continuation tokens, do not pretend it supports arbitrary `$skip`; map tokens explicitly or restrict the contract. Re-test page boundaries, refresh, and concurrent source changes.

### Symptom: Range or exclusion filters produce incorrect results

Test separately:

- EQ and multiple include values
- BT intervals
- GE/GT/LE/LT
- Exclusion ranges
- Empty filter
- Initial/null semantics
- Unsupported functions such as contains/startswith

If `get_as_ranges()` cannot represent the expression, either implement an expression-aware path or reject the request clearly. Do not silently drop unsupported clauses.

### Symptom: Custom Entity consumes too much memory

Look for full source retrieval, copies of large internal tables, post-filtering, post-sorting, and enrichment before paging. Push restrictive filters to the source API. Enforce maximum page size and candidate-row threshold. If the provider cannot bound the request, require mandatory filters or move extraction to an Application Job.

### Symptom: Composition child list is empty or incorrect

Check:

- Parent and child keys
- Composition/association ON condition
- Navigation request filter generated by RAP
- Query-provider routing between root and child
- Child count and paging
- Referential consistency

Test root collection, root-by-key, navigation to children, and the child entity directly where possible.

## 17.7 Fiori Elements and metadata failures

### Symptom: Service preview opens but no columns appear

Check exposed properties, metadata extension activation, `@UI.lineItem`, metadata layering, service definition exposure, and whether the app points to the expected entity set. Refresh service metadata and browser cache only after confirming the active backend version.

### Symptom: Filter field or default value does not appear

Check `@UI.selectionField`, manifest/filter configuration, parameter versus property semantics, annotation qualifier, and whether the field is hidden or non-filterable. A classic `OBLIGATORY` field does not automatically become a mandatory Fiori filter; implement the approved target rule.

### Symptom: Dropdown should be value help, or value help is unusable

Use dropdowns only for short stable lists, typically 2-10 values. Prefer searchable value help for larger, authorization-dependent, contextual, or dynamic values. Check fixed domain values, CDS value-help annotations, key/text arrangement, additional binding, and result cardinality.

### Symptom: Variant behavior differs from ALV

Determine whether the legacy artifact stores selection, table layout, both, or job parameters. Fiori variant storage is not the same persistence mechanism. Recreate business-critical shared views explicitly; ask users to recreate personal variants unless an approved migration mechanism exists.

### Symptom: Action button is missing or disabled

Check behavior projection exposure, service exposure, metadata annotation, instance/static action type, feature control, authorization, selected context, draft state, and side-effect configuration. Test the action through the service before debugging only the UI.

### Symptom: UI continues showing stale metadata

Verify backend object activation and service binding first. Then refresh the service metadata/cache using the project’s approved procedure, restart preview, and clear browser cache only as a last local step. Avoid repeated republishing without confirming what version the binding exposes.

## 17.8 Actions and transactional failures

### Symptom: RAP action executes but UI does not refresh

Check action result, affected entities, side effects, returned `%tky`/keys, and whether the operation changes properties outside the current response. Configure the required refresh semantics and verify the backend result independently.

### Symptom: Action reports success but no persistent change exists

Inspect save sequence, API return messages, failed/reported handling, commit ownership, transactional buffer, unmanaged save implementation, and rollback. Do not add `COMMIT WORK` blindly inside RAP behavior; align with the RAP transaction contract and underlying API.

### Symptom: Mass action partially succeeds without clear feedback

Define per-instance `failed` and `reported` messages, idempotency, retry behavior, and whether atomic or partial processing is required. For thousands of records or long processing time, redesign as an Application Job with status and result log.

### Symptom: Lock or ETag conflict

Determine whether the source uses enqueue locks, ETag/concurrency, or both. Reproduce with two sessions/users. Return a meaningful conflict message and refresh instructions. Do not disable concurrency control to make the test pass.

### Symptom: Managed RAP cannot use the legacy save API cleanly

Evaluate Managed RAP with Unmanaged Save before moving to fully Unmanaged RAP. Move to Unmanaged only when lifecycle, keys, locking, numbering, validation, or persistence genuinely require full control. Reopen G3 and document the added implementation/test burden.

## 17.9 Authorization failures

### Symptom: User sees no rows while admin does

**Diagnosis order**

1. Reproduce with the affected user and exact filters.
2. Capture SU53 immediately after failure.
3. Test the underlying CDS/entity and source API separately.
4. Check DCL role assignment and `@AccessControl.authorizationCheck`.
5. Check query-provider authorization applied before paging/count.
6. Use STAUTHTRACE with security approval when SU53 is insufficient.

Do not “fix” by changing authorization check to `#NOT_REQUIRED` without G5 approval and security design evidence.

### Symptom: Row count leaks unauthorized data

Count must be computed after authorization filtering. Test that unauthorized users receive neither records nor a total count derived from inaccessible records.

### Symptom: Action is visible but execution is unauthorized

UI visibility is not backend enforcement. Implement operation authorization in RAP behavior or preserve authorization in the called API. Test both authorized and unauthorized users and verify the error message does not expose sensitive details.

### Symptom: DCL semantics differ from legacy `AUTHORITY-CHECK`

Compare ACTVT, organizational fields, wildcard behavior, derived roles, and per-row checks. Some procedural authorization cannot be translated mechanically into DCL. Maintain an explicit security mapping and obtain G5 approval.

## 17.10 Performance failures

### Symptom: Initial List Report load times out

Check whether the app triggers an unfiltered initial request. Apply the approved strategy:

- Disable automatic initial load where appropriate
- Provide a selective default date window
- Require a high-selectivity filter
- Cap page size
- Push filter and sort to CDS/source API
- Move broad extraction to an Application Job

Do not rely only on a frontend row limit if the backend still retrieves all records.

### Symptom: SQL/API calls grow with row count

This is an N+1 pattern. Use ST05 SQL Trace or SQL Monitor for database access, and source/API instrumentation for remote calls. Repair by collecting page keys, bulk-reading dependencies, using associations/joins, caching immutable reference data cautiously, and honoring requested elements.

### Symptom: Sorting or filtering is performed in ABAP for very large data

Prefer database/source pushdown. If the source API cannot support it, publish explicit restrictions, mandatory filters, and candidate-row bounds. Above the approved interactive threshold, use asynchronous extraction rather than increasing memory/time limits.

### Symptom: Virtual Element is slow

Confirm it runs only for requested elements and current page rows. Replace per-row reads with bulk access. If the field is required for filter/sort/group/aggregate, move it out of the virtual element design.

### Performance evidence package

Record:

```text
Scenario and filters:
Expected/returned row count:
Page size and number:
Elapsed backend time:
DB statements and rows examined:
Remote call count:
Memory/timeout symptoms:
Baseline ALV time:
Target threshold:
Result and bottleneck:
```

Starting guardrails in the Skill, such as default page size 50-100 and configurable maximum 500-1000, are hypotheses to validate, not universal SAP limits.

## 17.11 Verification and equivalence failures

### Symptom: ALV and RAP row counts differ

Investigate in this order:

1. Same system, client, user, language, date/time, and data snapshot
2. Same selection includes, intervals, and exclusions
3. Same authorization scope
4. Inner/outer join and association grain
5. Duplicate-key collapse in OData
6. Text/language joins multiplying rows
7. ALV post-filtering or hidden rows
8. RAP paging versus total count
9. Concurrent data changes

Classify differences as defect, approved redesign, data-timing difference, authorization difference, or unresolved.

### Symptom: Values differ only by blank/null, decimal, date, or time

Normalize before comparison:

- ABAP initial versus OData null/empty
- Decimal scale and rounding rule
- Currency and unit
- Date and timestamp timezone
- Conversion exits and leading zeros
- Language-dependent texts

Preserve raw values and normalized values in evidence so normalization does not hide a real defect.

### Symptom: Totals differ

Check grouping grain, duplicate joins, currency/unit grouping, rounding order, ALV subtotal logic, filtered versus visible rows, and whether totals are computed before or after paging. Never compare a page subtotal with an ALV full-result total.

### Symptom: Test passes only for one sample

Require normal, no-data, multi-range/exclusion, high-volume, unauthorized, boundary-value, and action success/failure scenarios as applicable. Keep verification status `Incomplete` until mandatory scenarios run.

### Symptom: Original ALV cannot be executed automatically

Use a controlled human-assisted capture:

- Record exact selection and variant
- Export ALV result to a stable format
- Record user, system/client, language, timestamp, row count, sort, filters, and visible/hidden fields
- Preserve checksum or immutable evidence file where possible

Mark runtime evidence provenance clearly and do not claim automated equivalence.

## 17.12 Deployment and transport failures

### Symptom: Service binding cannot be published

Check binding type support, active service definition, exposed entity consistency, authorization, package/transport state, and whether publication is permitted in the current system. Publication requires G7 even if activation succeeded.

### Symptom: App works in preview but not in Launchpad

Check semantic object/action, target mapping, catalog/space/page assignment, system alias, ICF/OData activation where applicable, role assignment, and destination. Test direct service access separately from Launchpad navigation.

### Symptom: Transport imports with inactive or missing dependencies

Compare the approved object inventory with transport contents and dependency order. Ensure CDS dependencies, metadata extension, DCL, classes, behavior, service definition/binding, and Fiori artifacts are captured according to the landscape procedure. Do not repair production directly; use the approved correction transport process.

### Symptom: Target release rejects an annotation or behavior feature

Confirm the actual target release rather than the development system only. Replace with a verified release-compatible pattern or separate release variants. Reopen G3 when the compatibility change affects architecture or user behavior.

### Symptom: Rollback is requested

Rollback should identify:

- Objects to restore/delete
- Service publication state
- Launchpad configuration
- Transport correction path
- Data changes caused by actions or migration
- Evidence and approvals

Repository rollback does not automatically reverse business data changed by executed actions. Escalate data correction separately.

## 17.13 Diagnostic prompt library

### Diagnose without changing objects

> Use the `alv-to-rap-converter` Skill in Review mode. Diagnose the reported failure without modifying SAP objects. Identify the failing layer, capture exact evidence, reproduce minimally, compare with the last known good state, provide ranked root-cause hypotheses, and propose the narrowest repair plus regression checks. Mark any required authorization, architecture, publication, or transport decision with the corresponding human gate.

### Diagnose Custom Entity paging/count

> Inspect the Custom Entity query provider for filter parsing, authorization order, deterministic sorting, total count before paging, skip/top behavior, requested elements, unsupported operators, and source-volume bounds. Reproduce with page boundaries and multiple sort values. Do not accept full retrieval followed by in-memory paging unless the approved bounded-volume evidence supports it.

### Diagnose Fiori metadata/UI

> Trace the issue from active CDS and metadata extension through service definition, service binding, OData metadata, entity set, annotations, app manifest, and browser network response. First prove whether the backend metadata and data are correct, then diagnose the Fiori Elements presentation. Do not republish or clear caches until the active backend version is confirmed.

### Diagnose authorization

> Reproduce with the affected user and exact filters/action. Compare DCL, RAP authorization, source API authorization, and legacy `AUTHORITY-CHECK` semantics. Use SU53 evidence and request STAUTHTRACE only if necessary and approved. Verify that both rows and total count respect authorization. Do not weaken access control as a workaround.

### Diagnose equivalence mismatch

> Compare ALV and RAP using the same system/client/user/language/data snapshot and selection. Normalize initial/null, conversion exits, decimal scale, currency/unit, language text, and time zone while preserving raw evidence. Investigate selection semantics, authorization, join grain, duplicate keys, post-filtering, paging, and concurrent data change. Classify each mismatch and keep migration status incomplete until mandatory mismatches are resolved or explicitly approved.

# 18. Recommended operating model

## 18.1 First pilot

Choose a report with:

- Read-only behavior
- Local database/CDS source
- Modest selection complexity
- No dynamic columns
- No editable grid
- One or two navigation interactions
- Representative test data

This validates source discovery, CDS/SADL design, annotations, service exposure, and result comparison before introducing Custom Entities or transactional behavior.

## 18.2 Second pilot

Choose a report with:

- Procedural enrichment or API source
- Custom Entity justification
- Multiple filters
- Paging and count requirements
- One action or value help

Use it to validate the query-provider and performance guardrails.

## 18.3 Third pilot

Choose an editable or action-heavy ALV and validate:

- Managed versus Unmanaged decision
- Authorization
- Locking and concurrency
- Action parameters
- Partial success
- UAT evidence

## 18.4 Governance recommendation

Keep these roles distinct even if one person performs several roles:

- Migration Coordinator
- Legacy ALV Analyzer
- RAP Architect
- RAP Implementation Agent
- Verification Agent
- Human product/security/release approvers

The Coordinator owns run state and synthesis. Specialist outputs are evidence, not independent final decisions.

---

## Practice exercises

Two synthetic exercises are included in `assets/ALV-to-RAP-Exercises.md`:

- Easy: read-only Open Sales Order ALV using CDS/SADL, filter mapping, navigation, key, currency, and unit semantics.
- Intermediate: purchasing exception ALV with local and supplier modes, remote API enrichment, Custom Entity alternatives, action/job decision, idempotency, partial success, and continuation-token paging.

Use the Student package first and reveal the Expected solution guide only after the Agent responds. Each exercise includes a 100-point rubric and critical-error conditions.

# 19. Limitations and extension points

The initial Skill provides the control workflow, decision references, templates, and assessment validator. It does not yet include a universal parser that can fully extract every ALV pattern from arbitrary ABAP source.

Useful future extensions include:

- ABAP source export parser
- Dependency graph builder
- ALV field-catalog extractor
- Selection-screen extractor
- Static detector for ALV events and update behavior
- Custom Entity query-contract test generator
- CSV/JSON result-set comparator
- CDS key-uniqueness test generator
- Release-specific RAP capability catalog
- Naming-convention and object-inventory generator
- ATC finding classifier
- Automated feature-traceability builder

Add such scripts only when they can consume reliable source formats and produce verifiable output. Keep system-specific operations behind capability checks.

---

# 20. Quick-start checklist

1. [ ] Install `skill.zip`.
2. [ ] Configure the custom Agent instruction.
3. [ ] Connect read-only repository and file-system tools.
4. [ ] Run a Capability Profile.
5. [ ] Select a read-only pilot ALV.
6. [ ] Run Assess mode without mutation.
7. [ ] Review G1 source scope.
8. [ ] Run Design mode.
9. [ ] Approve the target experience and architecture at G2/G3.
10. [ ] Define package, naming, and mutation scope.
11. [ ] Approve G6 for limited generation/activation.
12. [ ] Generate incrementally and collect evidence.
13. [ ] Run Verify mode against the original ALV.
14. [ ] Resolve all `Blocked` and `Requires Human Decision` items.
15. [ ] Approve service publication separately at G7.
16. [ ] Complete UAT before transport/deployment approval.
17. [ ] Record the exact final delivery state.

---

## Recommended first command

> Use the `alv-to-rap-converter` Skill. Start in Assess mode. First inspect and report the connected tool capabilities. Then analyze the specified ALV report and its relevant dependencies without modifying the SAP system. Produce an evidence-based Migration Assessment, feature inventory, target-experience decision, architecture candidates, risks, unknowns, and Decision Inbox. Stop before Design approval.
