# Codex Setup

AGS configures actual Codex project custom agents using TOML files under `.codex/agents/`.

1. Copy `AGENTS.md`, `.agents/skills/autonomous-game-studio/`, and `.codex/` into the game repository.
2. Open that repository in Codex.
3. Codex loads project instructions from `AGENTS.md`, Skills from `.agents/skills/`, project defaults from `.codex/config.toml`, and project custom agents from `.codex/agents/*.toml`.
4. Select the parent model in the Codex picker. The project config sets a default for spawned agents; each TOML agent can override it.
5. Connect MCP servers independently in Codex. Claude sessions and OAuth connections do not transfer.

Default subagent model: GPT-6.2 Sol, medium reasoning. Maximum concurrent subagent threads: 3.

See `studio/MODEL_ROUTING.md` and `docs/CODEX_ROUTING_AND_SUBAGENTS.md` for the task routing policy and safety rules. TOML agent settings do not automatically change the parent session's model.

Codex agent files are executable configuration, not sample Markdown role descriptions. Validate them with `python scripts/validate_framework.py`.
