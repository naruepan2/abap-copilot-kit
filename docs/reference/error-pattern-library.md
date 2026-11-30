# Error Pattern Library — RAP Activation Chain

Status: skeleton, 2026-11-30. This is a **pattern library**, not a governance rule. It is maintained by the Scribe Agent during Review/Audit phase. Patterns are added when a real RAP activation error is encountered and resolved. Confidence scores are calibrated from successful fix repetitions.

## Structure

Each pattern entry follows this schema:

```yaml
- pattern_id: <LAYER>-<CODE>          # e.g., RAP-CDS-001, RAP-BDEF-004
  layer: <layer_name>                 # cds_basic | composition | projection | bdef | behavior_impl | service_binding
  error_regex: <regex>                # regex to match the error message
  root_cause: <description>           # likely root cause
  fix_action: <action_id>             # reference to fix action
  confidence: <0.0-1.0>               # calibrated from successful fix repetitions
  seen_count: <int>                   # how many times observed
  last_updated: <YYYY-MM-DD>
```

## 9.1 CDS Basic / Interface View Layer

```yaml
- pattern_id: RAP-CDS-001
  layer: cds_basic
  error_regex: "Column .* cannot be found|Field .* is unknown"
  root_cause: "Referencing a field that does not exist in base table or case mismatch"
  fix_action: "compare_field_list_with_ddic"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-CDS-002
  layer: cds_basic
  error_regex: "Key fields must be unique|Duplicate key definition"
  root_cause: "Duplicate key annotation in association or union"
  fix_action: "review_key_elements"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-CDS-003
  layer: cds_basic
  error_regex: "Data type of element .* is not compatible"
  root_cause: "Cast/conversion mismatch between CDS type and ABAP type (e.g., abap.cuky vs quantity)"
  fix_action: "add_explicit_cast_with_reference_field"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-CDS-004
  layer: cds_basic
  error_regex: "Circular dependency detected"
  root_cause: "View A references View B and View B references View A (common when AI generates multiple composite views simultaneously)"
  fix_action: "restructure_dependency_graph_to_dag"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## 9.2 Composition / Association Layer

```yaml
- pattern_id: RAP-COMP-001
  layer: composition
  error_regex: "Association .* requires ON condition|Cardinality not specified"
  root_cause: "Missing cardinality ([1..1], [0..*]) or incomplete ON condition"
  fix_action: "define_cardinality_and_on_condition"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-COMP-002
  layer: composition
  error_regex: "Composition target must have cardinality \\[1..1\\] or \\[0..1\\] from parent"
  root_cause: "Using composition instead of association in wrong context (e.g., many-to-many)"
  fix_action: "change_to_association_or_add_intermediate_entity"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-COMP-003
  layer: composition
  error_regex: "Published association .* not exposed in projection"
  root_cause: "Composite view references association not redirected/exposed in projection"
  fix_action: "add_redirected_to_or_expose_in_projection"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## 9.3 Projection View / Service Definition Layer

```yaml
- pattern_id: RAP-PROJ-001
  layer: projection
  error_regex: "Field .* is used in behavior but not exposed in projection"
  root_cause: "BDEF projection references field not in @Projection view"
  fix_action: "sync_field_list_interface_projection"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-PROJ-002
  layer: projection
  error_regex: "Entity .* not part of service definition"
  root_cause: "Missing entity in expose of Service Definition"
  fix_action: "add_expose_entity_to_service_definition"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-PROJ-003
  layer: projection
  error_regex: "Annotation @ObjectModel\\..* conflicts with"
  root_cause: "Annotation conflicts between interface and projection layer"
  fix_action: "separate_annotations_interface_vs_projection"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## 9.4 Behavior Definition (BDEF) Layer

```yaml
- pattern_id: RAP-BDEF-001
  layer: bdef
  error_regex: "Managed/Unmanaged mismatch|Implementation type does not match CDS entity"
  root_cause: "BDEF type (managed/unmanaged/abstract) does not match draft/persistence design"
  fix_action: "verify_bdef_type_matches_design"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BDEF-002
  layer: bdef
  error_regex: "Action/Function .* not implemented"
  root_cause: "Action declared in BDEF but no METHOD in Behavior Implementation class"
  fix_action: "generate_method_stubs_in_handler_class"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BDEF-003
  layer: bdef
  error_regex: "Draft table .* does not match structure"
  root_cause: "Draft-enabled entity but draft table not generated/synced with persistent table"
  fix_action: "regenerate_draft_table_from_template"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BDEF-004
  layer: bdef
  error_regex: "Authorization control .* missing implementation"
  root_cause: "Declared authorization master/dependent but no CHECK method"
  fix_action: "add_authorization_check_methods"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## 9.5 Behavior Implementation (ABAP Class) Layer

```yaml
- pattern_id: RAP-BIMPL-001
  layer: behavior_impl
  error_regex: "Method .* of interface IF_GENERIC_.* not implemented"
  root_cause: "Missing method implementation for interface required by BDEF (e.g., GET_INSTANCE_FEATURES, VALIDATE_X)"
  fix_action: "implement_missing_interface_methods"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BIMPL-002
  layer: behavior_impl
  error_regex: "Response parameter .* not filled|Reported entities missing"
  root_cause: "Missing reported parameter when raising message/failed"
  fix_action: "append_reported_entities_on_failed"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BIMPL-003
  layer: behavior_impl
  error_regex: "CX_RAP_BDEF: action .* not found|sync error with BDEF"
  root_cause: "BDEF regenerated/changed after Behavior Impl written (two files out of sync)"
  fix_action: "reactivate_bdef_then_regen_handler_stub"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-BIMPL-005
  layer: behavior_impl
  error_regex: "Lock object .* not found/active"
  root_cause: "Managed BDEF requires lock object not yet created/activated"
  fix_action: "create_lock_object_before_bdef_activation"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## 9.6 Service Binding Layer

```yaml
- pattern_id: RAP-SB-001
  layer: service_binding
  error_regex: "Entity .* cannot be published|Binding generation failed"
  root_cause: "Service Definition exposes field/entity not in projection metadata"
  fix_action: "activate_projection_chain_before_binding"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-SB-002
  layer: service_binding
  error_regex: "OData metadata inconsistent|\\$metadata generation error"
  root_cause: "UI annotation conflicts with field type"
  fix_action: "fix_ui_annotation_field_type_mismatch"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30

- pattern_id: RAP-SB-003
  layer: service_binding
  error_regex: "Binding activate successful but runtime error on call"
  root_cause: "Logic error in Behavior Impl, not compile-time"
  fix_action: "log_as_known_issue_for_uat"
  confidence: 0.0
  seen_count: 0
  last_updated: 2026-11-30
```

## Fix Action Catalog

```yaml
- action_id: compare_field_list_with_ddic
  description: "Compare field list with DDIC structure; fix field name/alias to match"

- action_id: review_key_elements
  description: "Review key elements of every entity in chain; ensure single key set"

- action_id: add_explicit_cast_with_reference_field
  description: "Add explicit cast() with reference field for currency/unit"

- action_id: restructure_dependency_graph_to_dag
  description: "Restructure dependency graph to DAG; extract shared logic to base view"

- action_id: define_cardinality_and_on_condition
  description: "Compare parent/child keys; define cardinality matching business rule"

- action_id: change_to_association_or_add_intermediate_entity
  description: "Change composition to association or add intermediate entity"

- action_id: add_redirected_to_or_expose_in_projection
  description: "Add redirected to or expose association in CDS projection"

- action_id: sync_field_list_interface_projection
  description: "Sync field list between interface view and projection view"

- action_id: add_expose_entity_to_service_definition
  description: "Add expose <entity> as <alias> for all entities in chain"

- action_id: separate_annotations_interface_vs_projection
  description: "Keep business-semantic annotations in interface; UI/behavior in projection"

- action_id: verify_bdef_type_matches_design
  description: "Confirm managed/unmanaged/abstract matches draft/persistence design"

- action_id: generate_method_stubs_in_handler_class
  description: "Generate method stubs for all declared actions/determinations/validations"

- action_id: regenerate_draft_table_from_template
  description: "Generate draft table from template or sync fields with persistent table"

- action_id: add_authorization_check_methods
  description: "Add authorization check methods in handler class"

- action_id: implement_missing_interface_methods
  description: "Implement all declared interface methods 1:1 with BDEF"

- action_id: append_reported_entities_on_failed
  description: "Add APPEND VALUE #( ... ) TO reported-<entity> at every raise failed"

- action_id: reactivate_bdef_then_regen_handler_stub
  description: "Activate BDEF first, then regenerate handler class stub"

- action_id: create_lock_object_before_bdef_activation
  description: "Create lock object (SE11/ELO) before BDEF activation"

- action_id: compare_field_list_with_ddic
  description: "Compare field list with DDIC structure; fix field name/alias"

- action_id: activate_projection_chain_before_binding
  description: "Activate CDS base -> projection -> service def -> binding in order"

- action_id: fix_ui_annotation_field_type_mismatch
  description: "Remove/fix UI annotations incompatible with field data type"

- action_id: log_as_known_issue_for_uat
  description: "Record as known-issue for UAT; not a full-chain activation failure"
```

## Governance

- **Owner**: Scribe Agent (adds patterns during Review/Audit phase)
- **Confidence calibration**: +0.05 per successful fix_action reuse, capped at 0.95
- **Never auto-apply at 1.0** — human review required
- **Source of truth**: This file only; Scribe Agent updates during Review/Audit
- **Version control**: Each pattern has `last_updated` and `seen_count`
- **Confidence never reaches 1.0** — prevents blind trust

## Trigger for Promotion

This library remains a **skeleton** (`IDEA` status in register) until:
- A real RAP activation error not in library causes >2hr debug → pattern added
- Fix action reused successfully → confidence calibrated
- Gate test passes → promoted to `APPLIED (<hash>)`