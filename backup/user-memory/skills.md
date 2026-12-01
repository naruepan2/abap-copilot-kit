# Skills environment (VS Code + Copilot)

**Two loader roots, and both load**: `~/.agents/skills/` and `~/.copilot/skills/`. A skill must
be a TOP-LEVEL folder containing `SKILL.md` with `name` and `description` frontmatter; nested
subfolders are not loaded, and a new skill never loads in the session where it was added. Any
count drifts whenever an installer runs — regenerate it instead of quoting one.

**`~/.copilot/skills-disabled/` is deliberate, not a mistake.** Eleven non-ABAP skills were parked
there on 2026-11-14: their descriptions cost ~750 tokens in **every** request. To use one, move its
folder back into `~/.copilot/skills/` and start a new chat. A reinstall may recreate them — move
them out again rather than deleting.

**`~/.claude/skills/` is not a Copilot loader root.** It looks like one and holds real skills, but
Copilot ignores it. A skill that exists only there is unreachable — copy it into one of the two
roots above. Check this first whenever a skill "exists but never activates".

Most of `~/.copilot/skills/` is **not** lock-tracked; toolkit skills refresh only by reinstalling
`sap-ai-dev-toolkit`, and edits to lock-tracked skills are overwritten — copy to a new folder name.
Family table, update coverage and recount commands: `<kit-root>/docs/reference/skills.md` (kit root:
see `memory-setup.md`).


## Tool surface

**Do not pin a `tools:` list in custom agents unless there is a hard reason.** The user wants new
and removed MCP tools (including the public docs server `sap-abap-docs`) to become available
without editing agent files.
Omit `tools:` so the session picker supplies the current surface; keep deterministic gates in
`hooks.PreToolUse` instead of a static tool allowlist. Runtime tool names are observations, never
assumptions.
