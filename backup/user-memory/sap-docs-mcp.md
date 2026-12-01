# sap-abap-docs MCP - public SAP documentation

Server key: `sap-abap-docs` in VS Code user `mcp.json` (HTTP, public, read-only, no login/key). Use
the prefix this session exposes; `docs.*` in agent/skill files is a logical alias, not callable.
`search` first, then `fetch(id=...)`; English queries; `includeOnline=true` adds SAP Help/Community/
Software Heroes, `sources` narrows offline libraries. `ui5_version_diff` retired → `@ui5/mcp-server`
if enabled, else `web`. Full tool list and selection table: `docs/reference/sap-docs-mcp.md`.

This server reads public documentation, not SAP system data. It does not replace the confirmed
system/client rule or live SAP metadata checks.

Live-tested 2026-11-18: `search` (k=30) + `fetch(id=...)` work through the Copilot harness; the
reference list and full usage are in `docs/reference/sap-docs-mcp.md`.

Knowledge-source precedence (live SAP > public docs > web > model knowledge) and the task table live
in `docs/tool-routing.md` and the ABAP Developer agent (kit root: see `memory-setup.md`).
