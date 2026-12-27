# Capability audit and intake

## Live discovery
- Enumerate MCP servers, tool names/schemas, read/write/destructive classification, health, identity, SID/client, authorization, object coverage, source read/edit, activation, ABAP Unit, ATC, trace, diff, lock, and transport capabilities.
- Save `capability-snapshot.yaml`. Refresh after restart, configuration change, unknown-tool response, or resume.
- Record per capability: provider, environment scope (SID/client/release), read or write side effect, preconditions, tested-at and version, invocation, output contract, failure semantics and evidence pointer. An `activate` action is a write and is never used as a pre-approval probe; write capability is never inferred from a tool name.
- Re-check availability per phase (discovery, write, verification, recovery) and keep a client matrix. Load [client-and-tool-reality.md](client-and-tool-reality.md).
- For an API/dependency claim, record the release-state channel used, client, and capture time. A zero-row release-state query is `NOT_REPORTED`, not "not released". See [sap-guardrails.md](sap-guardrails.md).

## Intake order
1. Business outcome, current/expected behavior, work type, ticket/spec, sample input/output, deadline, desired `READY_FOR_UAT` boundary.
2. Read-only target discovery: product/release, ABAP platform, database, language version, current client, object metadata, TADIR, package, original system, active/inactive source, lock, dependencies, test classes, ATC findings, and TR when available.
3. Ask only unresolved landscape mapping: Workbench, unit-test, sandbox, customizing/configuration master, authorization, integration, UAT, and production clients.
4. Resolve package, TR/task, naming, test-data policy, sensitive fields, external destinations, ATC variants, and trace permission.
5. Produce an assignment contract and request approval.

Never store passwords, tokens, tickets, private keys, or client secrets. Store a secure destination alias only.
