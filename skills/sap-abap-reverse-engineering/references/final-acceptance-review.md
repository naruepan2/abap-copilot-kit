# Final Acceptance Review
Pass A recomputes object, occurrence, edge, path, terminal, boundary, unresolved, output-field, evidence and cleanup counts. Pass B challenges wrapper stops, naming-based inference, missing set branches, ambiguous labels, unclassified fields, conflicting completion claims, and native under-expansion. Pass C verifies presentation integrity: every behavior/calculation claim carries a locatable source position or is downgraded; `EV-...` labels stay in evidence locators/registers and are not scattered through narrative prose; the requested language rules hold (see `thai-output-rules.md` final language check); derived renditions (Word, Word-ready) carry the same sections, evidence, and counts as the Markdown source; any Mermaid block is either rendered or explicitly labelled as unrendered; and diagram coverage is satisfied.

Diagram coverage is a gate, not a preference. Count the distinct interacting components in the delivered scope and compare that number with the diagrams actually present in the architecture and processing sections. When the component count exceeds four and `diagram_count` is zero, reopen the gap: produce the diagram, or record a valid exemption — four or fewer interacting components, or a named structural limitation — together with the count in Appendix G. A layer table, a numbered flow, or a "linear pipeline" description does not satisfy the trigger, and an "omitted by design" sentence without a count and a valid exemption is itself the defect.

Correct resolvable gaps and rerun both passes, maximum 3 cycles. Then return:

```yaml
final_acceptance:
  review_cycles: 0
  reopened_gaps: 0
  artifact_status: VALIDATED | PARTIAL | FAILED | NOT_APPLICABLE
  evidence_locatability: COMPLETE | PARTIAL | NOT_APPLICABLE
  language_check: PASSED | CORRECTED | MANUAL | NOT_APPLICABLE
  rendition_parity: MATCHED | DIVERGED | NOT_APPLICABLE
  diagram_coverage: SATISFIED | EXEMPT | NOT_APPLICABLE
  diagram_count: 0
  max_component_count: 0
  scratchpad_status: NOT_USED | DELETED | DELETE_FAILED
  final_outcome: ACCEPTED | ACCEPTED_WITH_LIMITATIONS | NOT_COMPLETE
```
