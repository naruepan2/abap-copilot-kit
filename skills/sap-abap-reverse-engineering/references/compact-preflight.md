# Compact Decision Preflight

Resolve the decisions below from the request and available context first. Infer delivery mode and language from natural language when clear. Discover object type, package, dependencies, and companions with authorized safe reads; do not ask the user for discoverable facts. Treat supplied dependency artifacts as available evidence.

Ask only about decisions that remain ambiguous, cannot be safely discovered, and materially affect scope or writes. Collect every missing decision into one batch of questions; do not ask in repeated rounds, and do not ask a question the request already answered.

## Q1. Delivery presentation (mode)
Ask only if the request does not make the presentation clear. This question decides *how the result is delivered*, not which document is written — that is Q1b. The three values below are stable internal enum values; when asking the user, show the friendly label followed by the enum in parentheses.
1. **Write artifacts** (`TECHNICAL_SPECIFICATION`): write the document set explicitly chosen in Q1b (`TS_ONLY`, `TS_FSD`, or `FSD_ONLY`) from the selected template; include root-appropriate architecture/processing, full-name graphs when useful, outputs, evidence, limits, risks, tests, and applicable appendices.
2. **Chat only** (`CHAT_ANALYSIS`): provide the analysis in chat only; create no file and record `CHAT_ONLY` in Q1b without asking. Keep evidence, full canonical names, scope, limitations, and completion status visible in the response.
3. **Write + chat summary** (`BOTH`): write the document set chosen in Q1b and provide a concise chat summary. Do not redo or materially shorten the analysis in the summary; point to the file(s) for detail.

All three modes use the same discovery, evidence, and interpretation workflow. Only presentation and artifact-specific validation differ. If the user's request explicitly says “chat only” or “no file,” select `CHAT_ANALYSIS` without asking again. If it explicitly requests a file/artifact, select `TECHNICAL_SPECIFICATION` (or `BOTH` when a chat summary is requested); the exact document set still comes from Q1b.

## Q1b. After the reverse engineering: which document(s)?
Always include the document-set question in the preflight batch for file modes; ask it with Q1/Q3/Q5/Q6, not in a later round. Offer `TS_ONLY` as the recommended default, but never substitute it silently: the user must explicitly choose among the options below. A silent `TS_ONLY` is a preflight defect even when the request never mentioned an FSD. PRD is a logical archive and is not a Q1b option; a user asking for PRD maps to FSD unless they explicitly require the archived contract.
1. `TS_ONLY` — **recommended default** — Technical Specification only.
2. `TS_FSD` — both documents, derived from one analysis and one evidence model.
3. `FSD_ONLY` — Functional Specification only.
4. `CHAT_ONLY` — no documents (equivalent to Q1 `CHAT_ANALYSIS`).
In chat-only mode skip this question and record `CHAT_ONLY`.

When both are selected, the FSD describes as-is capability unless direct business evidence exists for intent, persona, KPI, vision, or priority (`prd-and-architecture-modules.md`). Never author plausible business content to fill an FSD. An FSD-only request still runs the same read-only discovery; it does not relax evidence rules.

Q2 (intensity) and Q4 (language) apply to every mode. Q3 (template), Q5 (output format), and Q6 (file destination) apply only to modes that write files; for `CHAT_ONLY`/`CHAT_ANALYSIS`, skip them entirely.

## Q2. How intensive should the analysis be?
**File modes (`TECHNICAL_SPECIFICATION` / `BOTH`): include Q2 in the preflight batch and let the owner choose explicitly.** `COMPREHENSIVE` is the recommended default, but never substitute it silently — an undeclared intensity is a preflight defect, the same as a silent `TS_ONLY`. The four enum values below are unchanged; a bounded request maps to `CUSTOM` with an explicit depth/breadth budget, not a new profile name. For `CHAT_ANALYSIS`, default to `COMPREHENSIVE` and state the profile in the plan. This rule governs the owner's *preference*; it does not override the separate rule that discoverable facts (object type, package, dependencies) must not be turned into questions.
1. `FOCUSED`: critical paths and critical fields only. Faster, smaller, and not exhaustive.
   - Depth: `CRITICAL_PATHS_TO_TERMINAL`
   - Breadth: critical dependency/call branches appropriate to the root kind
   - Source profile: `DEEP`
   - Document detail: `DETAILED`
2. `COMPREHENSIVE`, recommended for routine deep reverse engineering: every in-scope root dependency path from a supplied artifact, every relevant custom dependency/call/SQL branch, critical standard continuations, material companions, detailed history, and exhaustive selected deliverable. A supplied artifact's structural occurrences are reconciled in full at every intensity; intensity controls additional source-reading depth, not whether exported rows/paths are silently omitted.
   - Boundary in plain terms: cover all in-scope custom CDS and the readable wrappers encountered; **systematic recursion into standard-only chains is `MAXIMUM` only**. A custom application is complete here; a standard VDM graph is not claimed complete.
   - Depth: `TO_DATABASE_TABLE_MAXIMUM`
   - Breadth: all relevant custom dependency/call/SQL branches
   - Source profile: `EXTENDED`
   - Document detail: `EXHAUSTIVE`
Companion class source depth is part of the profile in `document-detail-level.md`: `FOCUSED` reads signatures plus critical-path method bodies, `COMPREHENSIVE` reads method bodies for classes in the diagram/call chain, `MAXIMUM` reads every readable method body to terminal. `CUSTOM` sets it separately. Do not add a separate preflight question for this dimension.
3. `MAXIMUM`: every supported active dependency path for the selected object kind, including all readable standard wrappers, to physical/valid terminals or explicit limitations; maximum source reading and native reconciliation.
   - Depth: `TO_DATABASE_TABLE_MAXIMUM`
   - Breadth: all reachable in-scope dependency/call/SQL branches
   - Source profile: `EXTENDED`
   - Document detail: `EXHAUSTIVE`
   - **Cost warning — state this to the owner when offering the option.** `MAXIMUM` recursively expands standard-only wrapper chains, so the number of source reads and tool round-trips grows several-fold over `COMPREHENSIVE` on the same root. Expect a long run — many tool calls, potentially hours of wall-clock time — and a large token/context consumption; a wide standard VDM graph can exhaust the context window before the last path closes, which turns the run into a partial result plus a resume point rather than a completed `MAXIMUM`. Offer it as an explicit, cost-aware choice, never as a default and never silently. Say that `COMPREHENSIVE` already completes a custom application and only leaves standard-wrapper recursion declared as a boundary, that a bounded subset can be expressed as `CUSTOM` with a stated budget, and that a `MAXIMUM` run should use the wave checkpoints in `references/scalable-analysis.md` so it can stop and resume safely. If the owner still selects it, record the cost acknowledgement in Document Control next to `intensity_requested`.
4. `CUSTOM`: configure depth, breadth, source profile, companion scope, history, and detail separately.

For CDS roots, maximum breadth includes active FROM/JOIN/set-operation/table-function/AMDP and materialized-association paths. It excludes unused, text-only, value-help-only, and navigation-only associations from the SQL denominator. For non-CDS roots, apply the equivalent breadth to relevant calls, exposure, enhancement, and data-dependency relations without treating those as SQL edges. `TO_DATABASE_TABLE_MAXIMUM` is a CDS/SQL depth label only; translate it into the applicable terminal/boundary criterion for other object kinds and say so in the plan.

**Record both `intensity_requested` (what the owner asked for) and `intensity_achieved` (what the evidence supports).** If they differ, state the reason in Document Control and label the run by the achieved profile — never silently promote the requested label. Changing an intensity label mid-task is not a resolution: reopen Q2, re-check provider capability, and record the new decision. A bounded stop with pending paths is not `MAXIMUM`; report the partial scope plus a resume point.

## Q3. Which template governs the document structure?
File modes only. Resolve without asking when the request names a template, supplies one, or explicitly keeps the default. When asking, allow a freeform answer (`allowFreeformInput: true` in the VS Code questions tool): options 2–4 are examples, not a closed enum. A user-typed path, attachment name, or pasted structure is valid input and must be checked for readability before use.
1. **Canonical default** — `templates/technical-specification.md` for TS; `templates/functional-specification.md` for FSD. `templates/product-requirement-document.md` is archived, not selectable.
2. **Project override** — the approved template under `Projects/<PROJECT>/doc-template/` when `project.yaml` has `doc_template: project-default`; confirm exactly one readable template in that folder.
3. **Another file under `templates/`** — the file the user names.
4. **A user-supplied template** — a path, an attachment, or pasted structure.
5. **Their own section list** — the user dictates sections directly.

Before using any non-default template, confirm the artifact exists and can be read. If it is unreadable, missing, or only partially supplied, say what failed and ask; never reconstruct the missing structure from memory or from a similar earlier document.

A template controls section order, headings, numbering, and section-level formatting. It cannot remove or override: read-only safety, canonical full-name preservation, evidence IDs and provenance, evidence classes, limitation/evidence-gap reporting, structural versus semantic completion, count hygiene, or final acceptance. If the supplied template has no place for required content, keep that content in an added, clearly-labelled section and record the deviation in Document Control. Never drop required content to match a template.

Record the template identity and provenance (path, or `USER_SUPPLIED`/`PASTED`, plus a version or hash when available) in Document Control.

## Q4. Which output language?
Infer from the request language when clear. Ask only when it is genuinely ambiguous, or when a bilingual deliverable was requested without saying which language leads.
1. `EN` — English prose.
2. `TH` — Thai prose, following `thai-output-rules.md`.
3. `EN+TH` — two separately validated authored files for Markdown-family outputs, carrying identical facts, counts, evidence, and statuses. With `HTML`, `EN+TH` is one combined `.html` with `data-lang` panels per language; the authored `.md` files remain separate sources.

SAP identifiers, code, status labels, and evidence classes keep their original form in every language. For `EN+TH`, confirm filenames that distinguish each language.

## Q5. Which output format and how many files?
File modes only. Default to `MARKDOWN` with one file per selected document when the user expresses no preference. State the resulting file count explicitly in the question so the user is not surprised.

| Choice | Documents selected | Files produced |
|---|---|---|
| `MARKDOWN` | `TS_ONLY` or `FSD_ONLY` | one `.md` |
| `MARKDOWN` | `TS_FSD` | two `.md` files (TS + FSD), validated separately |
| `MARKDOWN_WORD_READY` | as above | same count, Word-safe syntax in each |
| `DOCX` | as above | same count, only after converter verification |
| `HTML` | `TS_ONLY`, `TS_FSD`, or `FSD_ONLY` | **one** `.html` only — the sole reader-facing deliverable. Switchable panels (`data-doc="ts|fsd"`, `data-lang="th|en"`), one shared evidence model, canonical sample shell with `langToggle`/`shell-js`; never one HTML per document and never ship the `.md` build sources beside it |

Apply `output-packaging.md` for syntax constraints, font choice, converter verification, and Mermaid handling. `HTML` is a derived rendition of the same analysis; it never becomes a second authored source and never changes evidence classification. Never promise `DOCX` before verifying the converter. If it is unavailable, report that plainly and offer `MARKDOWN_WORD_READY` plus the conversion command instead of substituting silently.

## Q5b. Word design source (ask only when a Word format was selected)
1. **Central default** — `templates/word/reference.docx` — recommended; Thai-capable styles, no project branding.
2. **Project override** — `<project>/.agents/word/brand.docx` or an explicit path the user supplies. Confirm the file exists and is readable before using it. If absent, ask; never silently fall back to a project file that does not exist.
3. **No preference** → central default.

The choice controls styles/branding only. It must not change section order, evidence classes, counts, or source content. Record the chosen path in Document Control. Markdown→Word conversion uses `tools/export_docx.py` (python-docx) or `pandoc --reference-doc=<chosen .docx>`; both read the same Markdown source.

## Internal step. Inventory dependency evidence
This is an internal evidence inventory, not a question for the user. Check current authorized native providers and supplied/attached artifacts. If available, reconcile them; if not, proceed with discoverable safe reads and record provider limits. Never ask the user to select an evidence category or delay discovery to provide a baseline.

## Q6. Confirm file destination and existing-file handling
File modes only. Do not create or save a file until the user has either specified or explicitly approved **all three**: (a) destination directory, (b) exact filename, and (c) what to do if that exact file already exists. A suggested name/path is only a proposal; it is not consent. Do not infer the destination from the current working directory, editor file, previous deliverables, desktop, or a remembered path unless the user explicitly established that location as the default for this task or session.

If any of the three decisions is missing or ambiguous, ask one concise preflight question before writing. Present the exact proposed directory, filename(s), full path(s), and resulting file count, plus one of: create only if absent / overwrite / create versioned copy / choose another path / switch to chat-only. Allow a freeform answer (`allowFreeformInput: true` in the VS Code questions tool): the user may type a different directory, filename, or overwrite policy than the offered options. A typed path is consent only for what it states; re-check existence and validate all three decisions before writing. If existence cannot be safely checked, say so and do not claim that the path is new or safe to overwrite. Ask nothing about file paths in `CHAT_ONLY`/`CHAT_ANALYSIS` mode. For `EN+TH`, confirm all paths; for `HTML`, list the single combined path.

Suggested filenames, only when useful and clearly labelled as proposals: `<ROOT>_Technical_Specification.md`, `<ROOT>_Functional_Specification.md`, `<ROOT>_Documentation.html` (single combined HTML with TS/FSD panels). For bilingual Markdown add `_EN`/`_TH`. A suggestion does not set or imply a directory, overwrite policy, or approval. Adjust the extension to the chosen format.

## Advanced Overrides
Ask only when requested or materially necessary:
1. Use recommended companions and root/critical history.
2. Include all readable companions and all readable custom-object history.
3. Dependency/call graph only.
4. Configure manually.
