---
title: "ABAP Technical Specification"
subtitle: "{{Technical solution or primary development object}}"
document-id: "TS-{{MODULE}}-{{NNN}}"
version: "0.1"
status: "Draft"
author: "{{Author name}}"
date: "{{YYYY-MM-DD}}"
confidentiality: "Internal"
toc: true
toc-depth: 3
numbersections: false
---

| Document information | Value |
|---|---|
| **Document ID** | {{TS-FI-001}} |
| **Solution / primary object** | {{program_name or solution name}} |
| **Related requirement / FS** | {{Reference or source request}} |
| **Package / software component** | {{Package / component}} |
| **Target system / release** | {{Verified system and ABAP release}} |
| **Architecture profile** | {{Classic / RAP / Mixed capabilities}} |
| **Author** | {{Author name}} |
| **Version / status** | {{0.1 / Draft}} |
| **Last updated** | {{YYYY-MM-DD}} |

> **Document applicability rule:** This unified template supports ABAP Classic, CDS-based applications, the ABAP RESTful Application Programming Model (RAP), and mixed technical architectures. Retain only sections supported by verified objects, approved design decisions, or explicitly recorded assumptions. Remove all non-applicable subsections, sample rows, instructional text, and unresolved placeholders before publication. Do not retain empty sections or use “N/A” as substitute content.

# 1. Technical Solution Overview

## 1.1 Purpose and Technical Scope

{{In 1-3 concise paragraphs, state what the solution does technically, what is being created or changed, its entry point, its consumers, and the boundary of this document. Keep business background brief.}}

## 1.2 Solution Architecture Profile

| Dimension | Classification | Evidence status |
|---|---|:---:|
| Primary runtime | {{Classic executable / RAP service / API / job / mixed}} | {{Verified Fact / Assumption}} |
| User interaction | {{Selection screen, ALV, Fiori Elements, API, none}} | {{Status}} |
| Application logic | {{Local/global classes, behavior pool, function modules}} | {{Status}} |
| Data access | {{Open SQL, CDS, released API, query provider}} | {{Status}} |
| Persistence | {{Read-only, direct table update, managed RAP, unmanaged save}} | {{Status}} |
| Service exposure | {{None, OData V4 UI, Web API, RFC, event}} | {{Status}} |
| Configuration | {{Static, customizing, configuration service}} | {{Status}} |

## 1.3 Evidence Classification

- **Verified Fact:** Directly supported by source code, repository metadata, active configuration, target-system capability, runtime evidence, executed test, or approved requirement.
- **Proposed Design:** Recommended technical choice that is not yet implemented or approved.
- **Assumption:** Working premise without sufficient direct evidence. State validation and impact if false.
- **Unknown / Open Decision:** Missing evidence or decision requiring an owner.

## 1.4 Solution Architecture Diagram

Retain this diagram as the preferred baseline for every non-trivial solution. A solution is non-trivial when it contains at least three material technical components, multiple layers, persistent updates, more than one processing mode, an external API or BAPI, RAP behavior, editable interaction, background processing, or explicit transaction handling.

**AI architecture instruction:** Generate one Mermaid `flowchart TB` that shows the consumer or triggering actor, technical entry point, presentation or service layer, application or domain logic, data access or integration layer, persistence target, relevant configuration, and authorization mechanism. Use exact verified SAP object names when available. Label proposed and assumed nodes with `[Proposed]` or `[Assumption]`. Show transaction ownership when persistent data is changed. Omit methods, fields, minor helper classes, and technical objects that do not materially affect the architecture. Use approximately 6-15 nodes.

**Optional Mermaid style (use once per diagram, only when the owner wants the SAP-blue look):** open the diagram with a short YAML config block. Keep it minimal; a diagram must stay readable without it. Do not repeat the full theme in every diagram of one document if they share it - state "same style as Figure 1" instead.

````markdown
```mermaid
---
config:
  flowchart:
    htmlLabels: false
    curve: basis
  theme: base
  themeVariables:
    fontFamily: "Segoe UI, Tahoma, sans-serif"
    primaryColor: "#eef3f8"
    primaryBorderColor: "#1f5fa8"
    lineColor: "#5b6b7c"
    edgeLabelBackground: "#ffffff"
---
flowchart LR
  A["Object<br/>role"] -->|relationship| B["Object 2<br/>role"]
```
````

```mermaid
flowchart TB
  subgraph CONSUMER["Consumer and Entry Point"]
    USER["{{User or calling system}}"]
    ENTRY["{{Selection Screen / Fiori Elements / API / Job}}"]
  end
  subgraph APPLICATION["Application Layer"]
    CONTROLLER["{{Program / Controller / Behavior Pool}}"]
    DOMAIN["{{Application or domain component}}"]
  end
  subgraph ACCESS["Data Access and Integration"]
    DATA["{{Repository / CDS / Released API / BAPI}}"]
    CONFIG["{{Configuration provider, if applicable}}"]
    AUTH["{{AUTHORITY-CHECK / DCL / RAP authorization}}"]
  end
  subgraph PERSISTENCE["Persistence and External Dependencies"]
    DB[("{{Table / RAP persistence entity}}")]
    EXTERNAL["{{External SAP or non-SAP system, if applicable}}"]
  end
  USER -->|"initiates"| ENTRY
  ENTRY -->|"delegates or exposes"| CONTROLLER
  CONTROLLER -->|"coordinates"| DOMAIN
  CONTROLLER -->|"authorizes"| AUTH
  DOMAIN -->|"reads/calls"| DATA
  DOMAIN -->|"uses rules"| CONFIG
  DATA -->|"reads/writes"| DB
  DATA -->|"integrates"| EXTERNAL
```

**Diagram narrative:** {{Explain the solution boundary, responsibility of each layer, material dependencies, authorization path, and transaction ownership in 2-4 sentences. Identify any Proposed Design or Assumption shown in the diagram.}}

# 2. Technical Object and Component Structure

## 2.1 Technical Object Inventory

| Object / component | Type | Package | Role | Change | Evidence |
|---|---|---|---|:---:|:---:|
| {{Object name}} | {{Program / Class / CDS / BDEF / Service / Table}} | {{Package}} | {{Concise responsibility}} | {{Create / Change / Reuse}} | {{Verified / Proposed}} |

## 2.2 Component Responsibilities

| Component | Responsibility | Main input | Main output / side effect |
|---|---|---|---|
| {{Entry point}} | {{Receive request and delegate}} | {{Selection / OData request}} | {{Normalized request}} |
| {{Application component}} | {{Coordinate processing}} | {{Request}} | {{Result and messages}} |
| {{Data component}} | {{Read or persist data}} | {{Filters / entities}} | {{Typed data / database change}} |

## 2.3 Dependencies and Technical Impact

{{Describe callers, consumed APIs/CDS entities, custom tables, configuration providers, shared classes, services, jobs, roles, and downstream consumers. Mention only dependencies verified or proposed for this solution.}}

## 2.4 Detailed Dependency Diagram (Optional)

Retain a separate detailed dependency diagram only when the Solution Architecture Diagram would become unreadable or when activation, transport, package, or reuse dependencies require a more detailed view. Do not duplicate the Solution Architecture Diagram. If retained, group objects by package or layer and label only material `calls`, `reads`, `writes`, `exposes`, or `configures` relationships.

# 3. Processing and Application Logic Design

## 3.1 End-to-End Processing Description

1. {{Initialize defaults or receive the request.}}
2. {{Validate input and authorization.}}
3. {{Resolve configuration and processing mode.}}
4. {{Read data through the selected access path.}}
5. {{Apply calculations, mapping, validation, or behavior logic.}}
6. {{Persist changes when applicable.}}
7. {{Return output and controlled messages.}}

## 3.2 Runtime and Program Flow Diagram

Retain this diagram as the preferred baseline when the solution has multiple runtime phases, processing modes, validation or authorization decisions, editable interaction, RAP operations, API or BAPI calls, persistent changes, commit or rollback handling, retry, recovery, or material error paths. A trivial linear utility may omit the diagram when the omission is stated in generation notes.

**AI runtime-flow instruction:** Generate a Mermaid `flowchart TD`. Start with the actual runtime trigger. Show validation and authorization in the verified execution order. Show only material decisions. Identify the responsible component in a node label when responsibility is ambiguous. Separate read processing from persistent changes. Show commit, rollback, retry, or recovery when evidenced. End with a controlled output, response, or error. Use approximately 8-18 nodes. Split materially different modes into a Processing Mode Diagram instead of overloading the main flow.

```mermaid
flowchart TD
  START(["{{Runtime trigger}}"])
  INPUT["{{Receive input or request}}"]
  VALIDATE["{{Validate input}}"]
  VALID{"Input valid?"}
  AUTH["{{Perform authorization check}}"]
  ALLOWED{"Authorized?"}
  MODE["{{Resolve processing mode}}"]
  READ["{{Read required data}}"]
  PROCESS["{{Apply processing and mapping}}"]
  WRITE{"Persistent change required?"}
  SAVE["{{Validate and persist changes}}"]
  COMMIT{"Save successful?"}
  OUTPUT["{{Prepare output or response}}"]
  ROLLBACK["{{Rollback or recovery handling}}"]
  ERROR["{{Return controlled error}}"]
  END(["End"])
  START --> INPUT --> VALIDATE --> VALID
  VALID -- "No" --> ERROR
  VALID -- "Yes" --> AUTH --> ALLOWED
  ALLOWED -- "No" --> ERROR
  ALLOWED -- "Yes" --> MODE --> READ --> PROCESS --> WRITE
  WRITE -- "No" --> OUTPUT
  WRITE -- "Yes" --> SAVE --> COMMIT
  COMMIT -- "Yes" --> OUTPUT
  COMMIT -- "No" --> ROLLBACK --> ERROR
  OUTPUT --> END
  ERROR --> END
```

**Diagram narrative:** {{Explain the runtime trigger, major decision points, component ownership, persistence boundary, success path, and controlled error path. Identify unverified paths as Assumption or Open Decision.}}

## 3.3 Processing Modes and Execution Variants

Retain this subsection only when execution is routed by report option, user action, entity type, interface message, job parameter, or another explicit processing mode.

| Mode / trigger | Data source | Processing | Output / persistence |
|---|---|---|---|
| {{Mode identifier}} | {{Source}} | {{Distinct logic}} | {{Layout, response, table update}} |

### 3.3.1 Processing Mode Diagram (Optional)

Retain this diagram when three or more modes use materially different data sources, methods, outputs, or persistence paths. Group modes that share the same technical pattern instead of creating one branch for every radio button or action.

```mermaid
flowchart LR
  ENTRY["{{Entry point}}"] --> MODE{"{{Selected processing mode}}"}
  MODE --> M1["{{Display-only modes}}"] --> P1["{{Read and prepare output}}"]
  MODE --> M2["{{Update modes}}"] --> P2["{{Validate and persist}}"]
  MODE --> M3["{{Document-creation modes}}"] --> P3["{{Call BAPI / API}}"]
  P1 --> RESULT["{{Common output or response}}"]
  P2 --> RESULT
  P3 --> RESULT
```

**Diagram narrative:** {{Explain how modes are grouped, what differs technically, and which flow owns output, persistence, or external document creation.}}

## 3.4 Validation and Calculation Rules

| ID | Rule / condition | Implementation point | Result / message |
|:---:|---|---|---|
| TR-001 | {{Validation or calculation}} | {{Method, event, RAP validation, CDS expression}} | {{Result or controlled error}} |

## 3.5 Error and Exception Management

{{Describe expected validation messages, exception boundaries, technical root-cause preservation, application/job/integration logging, and user-safe responses.}}

# 4. Data Access and Persistence Design

## 4.1 Data Sources and Access Strategy

| Source / API | Access path | Filter / join / association | Release or authorization consideration |
|---|---|---|---|
| {{Table / CDS / API}} | {{Open SQL / CDS consumption / EML}} | {{Key filters and relationship}} | {{Released state, DCL, target-release check}} |

## 4.2 Data Structures and Field Mapping

| Source | Target | Type / semantics | Transformation |
|---|---|---|---|
| {{Source field}} | {{Target field}} | {{Type, unit, currency}} | {{Direct mapping / calculation}} |

## 4.3 Persistence and Transaction Management

Retain this subsection only when the solution creates, changes, or deletes persistent data.

| Concern | Design |
|---|---|
| Persistence mechanism | {{Direct SQL / BAPI / managed RAP / unmanaged save / API}} |
| Transaction owner | {{Program, framework, save sequence, external caller}} |
| Locking / concurrency | {{Enqueue, ETag, optimistic concurrency, none verified}} |
| Commit / rollback | {{Single LUW, framework-managed, explicit behavior}} |
| Duplicate / idempotency control | {{Key check, request ID, database constraint}} |
| Audit fields | {{Created/updated by/date/time ownership}} |
| Recovery | {{Retry, restart, compensation, manual procedure}} |

## 4.4 Data Flow or Data Model Diagram

Retain one of the following diagram types when data lineage, transformation, RAP composition, or persistence ownership is not clear from the mapping tables. Do not generate both unless each answers a distinct question.

**AI diagram instruction:**
- Use Mermaid `flowchart LR` for data lineage from source to transformation to output or persistence.
- Use Mermaid `erDiagram` only for actual entities and verified relationships or cardinalities.
- For RAP, include root, child, projection, behavior, service definition, and service binding only when those objects exist or are explicitly proposed.
- Do not infer cardinality from naming conventions. Mark unverified cardinality as an open decision outside the diagram.

```mermaid
flowchart LR
  S1[("{{Source table, CDS entity, or API}}")] --> ACCESS["{{Access component}}"]
  ACCESS --> MAP["{{Mapping and calculation}}"]
  MAP --> RESULT["{{Output structure or projection}}"]
  MAP --> TARGET[("{{Persistence target, if applicable}}")]
```

**Diagram narrative:** {{Describe authoritative sources, transformation ownership, unit/currency semantics, and persistence ownership.}}

# 5. User Interaction and Service Exposure

Retain only the subsections applicable to the verified or proposed technical architecture.

## 5.1 Classic Selection Screen and SAP GUI Processing

| Element / event | Technical behavior |
|---|---|
| {{INITIALIZATION / PBO / PAI}} | {{Defaults and dynamic screen behavior}} |
| {{Parameter / select-option}} | {{Type, required state, validation, value help}} |
| {{Variant}} | {{Handle, save scope, validation}} |

## 5.2 ALV and List Output Design

| Concern | Design |
|---|---|
| Technology | {{SALV / CL_GUI_ALV_GRID / REUSE ALV / spool}} |
| Layouts | {{Result structures and selection by mode}} |
| Interaction | {{Hotspot, editable cells, insert/delete, data change}} |
| Variant / export | {{Variant ownership, Excel, spool}} |
| Save behavior | {{Validation, confirmation, persistence}} |

## 5.3 RAP Business Object and Behavior Design

| Layer | Object | Purpose |
|---|---|---|
| Data model | {{ZI_* root/child entity}} | {{Read or transactional model}} |
| Projection | {{ZC_* projection}} | {{Consumer exposure}} |
| Behavior | {{BDEF / behavior pool}} | {{Operations, validations, determinations, actions}} |
| Service | {{Definition / binding}} | {{OData V4 UI or Web API}} |

| Concern | Design |
|---|---|
| Implementation model | {{Managed / managed with unmanaged save / unmanaged / read-only}} |
| Draft / composition | {{Only when applicable}} |
| Authorization | {{DCL, global, instance}} |
| Feature control | {{Operation or field control}} |
| Save sequence | {{Framework managed or custom}} |

## 5.4 Fiori Elements, API, Interface, and Event Exposure

{{Document material selection fields, line items, facets, actions, navigation, value help, API contract, authentication, idempotency, retry, and monitoring only when actually used.}}

## 5.5 Interaction or Service Sequence Diagram

Retain this subsection when sequence and ownership across a user interface, service, application logic, framework, and persistence layer are important. Typical cases include editable ALV save, RAP action/save sequence, API calls, background handoff, or error propagation.

**AI diagram instruction:** Generate a Mermaid `sequenceDiagram` using exact component names. Show one representative scenario, not every possible path. Include transaction or commit ownership when data changes. Use `alt`, `opt`, or `loop` only when supported by evidence or approved design.

```mermaid
sequenceDiagram
  actor User as {{User or calling system}}
  participant UI as {{Selection Screen / ALV / Fiori Elements / API}}
  participant APP as {{Program / Application Class / Behavior Pool}}
  participant DATA as {{Repository / CDS / Released API}}
  participant DB as {{Persistence / RAP Framework}}
  User->>UI: {{Start action or submit request}}
  UI->>APP: {{Normalized request}}
  APP->>APP: {{Validate and authorize}}
  APP->>DATA: {{Read or execute operation}}
  DATA-->>APP: {{Typed result}}
  opt {{Data change is required}}
    APP->>DB: {{Persist through defined transaction owner}}
    DB-->>APP: {{Save result}}
  end
  APP-->>UI: {{Result and controlled messages}}
  UI-->>User: {{Display response}}
```

**Diagram narrative:** {{State transaction ownership, authorization timing, error propagation, and any framework-managed step.}}

# 6. Configuration and Rule Management

Retain this section only when runtime behavior is controlled by configuration, customizing, decision tables, or externalized rules.

| Configuration source | Identifier / key | Consumer | Technical effect | Missing-value behavior |
|---|---|---|---|---|
| {{Class/table/customizing}} | {{Identifier}} | {{Method/component}} | {{Screen, filter, routing, mapping}} | {{Default, warning, hard error}} |

{{Explain configuration transport, ownership, caching, refresh, validation, and dependency on system ID or client when relevant.}}

# 7. Security and Authorization Design

| Access path / operation | Control | Implementation point | Failure behavior |
|---|---|---|---|
| {{Classic read or update}} | {{AUTHORITY-CHECK object/activity}} | {{Before data access or save}} | {{Reject / filter}} |
| {{CDS query}} | {{DCL}} | {{Exposed entity}} | {{Row restriction}} |
| {{RAP operation}} | {{Global/instance authorization}} | {{Behavior implementation}} | {{Disable / reject}} |
| {{Service access}} | {{Role/catalog/communication arrangement}} | {{Runtime exposure}} | {{Access denied}} |

{{Describe only controls that are verified or explicitly proposed. Do not assume CDS DCL protects an access path that bypasses the protected entity.}}

# 8. Performance and Resource Management

| Concern | Design / guard | Verification |
|---|---|---|
| Database / API access | {{Filter pushdown, joins, no SELECT in loops}} | {{ST05 / SQLM / trace}} |
| Internal processing | {{Table keys, grouping, loop complexity}} | {{SAT / runtime analysis}} |
| Volume and paging | {{Expected/peak rows, package size, OData paging}} | {{Representative-volume test}} |
| Memory | {{Bounded internal tables, cleanup, streaming}} | {{Memory observation}} |
| Runtime mode | {{Online threshold or background strategy}} | {{End-to-end measurement}} |

# 9. Transport and Deployment Design

| Item | Design |
|---|---|
| Package / software component | {{Package and transport layer}} |
| Dependency sequence | {{DDIC/CDS before dependent code, behavior, service, configuration}} |
| Configuration / activation | {{Variants, customizing, roles, binding, job, communication arrangement}} |
| Post-import verification | {{Activation and targeted smoke tests}} |
| Disablement / rollback | {{Feature switch, job/service disablement, restore or correction transport}} |

# 10. Technical Verification Strategy

## 10.1 Static Analysis and Build Verification

- {{Activation or syntax check of all changed objects and dependencies}}
- {{Applicable ATC variant and finding disposition}}
- {{Package and released-API checks where applicable}}

## 10.2 Technical Test Scenarios

| ID | Test | Status | Expected result | Evidence |
|:---:|---|:---:|---|---|
| TT-001 | {{Happy path}} | Planned | {{Correct result}} | {{Required evidence}} |
| TT-002 | {{Validation / boundary}} | Planned | {{Controlled result}} | {{Required evidence}} |
| TT-003 | {{Authorization}} | Planned | {{No unauthorised data or operation}} | {{Required evidence}} |
| TT-004 | {{Volume / paging}} | Planned | {{Threshold met}} | {{Trace or measurement}} |
| TT-005 | {{Save / rollback / recovery, if applicable}} | Planned | {{Consistent data state}} | {{Database/log evidence}} |

Allowed test statuses are **Planned**, **Executed-Passed**, **Executed-Failed**, and **Blocked**. Never claim execution without evidence.

# 11. Open Technical Items and Risks

| ID | Type | Statement | Impact if false / unresolved | Validation / owner |
|:---:|---|---|---|---|
| OT-001 | {{Assumption / Decision / Risk / Unknown}} | {{Technical item}} | {{Impact}} | {{Evidence or decision needed}} |

# 12. References and Supporting Evidence

| Reference | Identifier / location | Purpose |
|---|---|---|
| {{Requirement / FS}} | {{Reference}} | {{Approved behavior}} |
| {{SAP or target-system evidence}} | {{Reference}} | {{Release/API/capability evidence}} |
| {{Existing object}} | {{Object name}} | {{Reuse and impact}} |

---

## Appendix A. AI Document Generation Rules

### A.1 Diagram Selection and Generation Rules

1. Generate a diagram only when it communicates architecture, runtime flow, dependency, data lineage, transaction ownership, or interaction sequence more clearly than prose or a table.
2. A typical document should contain **2-3 diagrams**. Use more only when the solution has materially distinct runtime paths, interfaces, or data models.
3. For a non-trivial solution, generate diagrams in this priority order:
   1. **Solution Architecture Diagram** for boundaries, layers, dependencies, security, and persistence.
   2. **Runtime and Program Flow Diagram** for execution order, decisions, persistence, and error handling.
   3. **Interaction or Save Sequence Diagram** when call order and transaction ownership matter.
   4. **Data Flow or Data Model Diagram** when lineage, transformation, or entity relationships are not clear from tables.
   5. **Processing Mode Diagram** when multiple modes have materially different technical paths.
4. The first two diagrams are the preferred baseline for non-trivial solutions. A baseline diagram may be omitted only when the solution is sufficiently simple and the omission is stated in generation notes.
5. A separate Detailed Dependency Diagram is optional and must not duplicate the Solution Architecture Diagram.
6. Use exact verified object names. Mark Proposed Design and Assumption nodes explicitly.
7. Do not infer classes, APIs, RAP objects, relationships, cardinalities, calls, commits, locks, or authorization paths from naming conventions alone.
8. Keep each diagram readable on a portrait Word page: approximately 6-15 architecture nodes or 8-18 flow nodes. Split large diagrams by responsibility or scenario.
9. Every retained diagram requires a descriptive heading, figure caption, evidence source, and 2-4 sentence technical narrative.
10. Validate Mermaid syntax before conversion and remove unused sample diagrams before publication.

### A.2 Diagram Evidence and Caption Convention

Use the following caption pattern below each rendered diagram:

`Figure {{section.figure-number}} — {{Descriptive title}}. Evidence: {{Verified Fact / Proposed Design / Assumption}}. Source: {{objects, configuration, runtime evidence, or approved design reference}}.`

When a diagram combines evidence states, state them in the narrative and mark individual proposed or assumed nodes in the diagram.

### A.3 General Document Generation Rules

1. Build the Architecture Profile before selecting document sections.
2. Select sections by detected capability, not by a single Classic-versus-RAP label.
3. Always keep: Technical Solution Overview, Technical Object and Component Structure, Processing and Application Logic Design, Data Access and Persistence Design, Security, Performance, Transport, Verification, Open Technical Items, and References.
4. Include Classic UI topics only when report events, selection-screen processing, Dynpro, ALV, or GUI dependencies exist.
5. Include RAP topics only when CDS-based RAP objects, behavior, EML, service exposure, or Fiori Elements are evidenced or proposed.
6. Include Persistence and Transaction Behavior whenever create/update/delete exists, regardless of Classic or RAP.
7. Include Configuration and Decision Rules when configuration controls screens, routing, filters, mappings, or calculations.
8. Treat CDS consumption as data-access evidence, not proof that the solution is RAP.
9. Separate Verified Fact, Proposed Design, Assumption, and Unknown/Open Decision. A plausible inference is not a fact.
10. Remove examples, unused rows, instructions, and every `{{...}}` token before publishing.
11. Do not copy full source code. Use concise signatures, mappings, decision tables, and short critical snippets only when necessary.
12. Update Word fields and visually inspect every DOCX/PDF page after conversion.


## Appendix B. Mermaid-to-Word Publishing Guidance

Markdown and Word do not render Mermaid identically. Use the following publishing model:

1. AI generates and validates Mermaid source in the Markdown document.
2. A build step extracts each Mermaid block into a `.mmd` file.
3. Mermaid CLI (`mmdc`) renders each diagram to SVG for Microsoft Word or to PNG when SVG compatibility is constrained.
4. The build step replaces or supplements the Mermaid block with the rendered image and a figure caption.
5. Pandoc converts the processed Markdown using the approved Word reference document.
6. The generated DOCX and PDF are visually inspected for label size, page width, clipping, and grayscale readability.

Recommended render characteristics:

- Use SVG when the target Microsoft Word version handles SVG reliably.
- For PNG, use a minimum width of approximately 1,600-2,000 pixels for a full-page technical diagram.
- Use a light background and restrained SAP-blue/neutral-gray palette suitable for print and PDF.
- Keep labels concise; place detailed explanations in the diagram narrative.
- Do not rely on color alone to communicate evidence status or decision paths.
