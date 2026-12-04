# AGENTS.md — Autonomous Game Studio

Read `AGS.md`, `README.md`, and `.agents/skills/autonomous-game-studio/SKILL.md` before changing this framework.

## Repository rules
- Keep shared studio policy in `studio/` and host-specific configuration in `.claude/` or `.codex/`.
- Keep Claude Code agent definitions in `.claude/agents/*.md` with YAML frontmatter.
- Keep Codex custom agent definitions in `.codex/agents/*.toml`; validate them with `tomllib`.
- Keep the Claude and Codex Skill copies in sync.
- Verify current official vendor documentation before changing model IDs, agent schemas, or tool integration instructions.
- Never claim a tool, API, MCP connection, or automation is active unless verified.
- Never commit credentials, tokens, or private user data.
- Prefer one atomic commit for a coordinated framework change. Avoid one commit per file when updating a group of related files.
- Update README and the relevant docs whenever behavior, paths, models, or configuration changes.

This is a public framework repository, not a game project. Keep examples generic and safe for public release.
