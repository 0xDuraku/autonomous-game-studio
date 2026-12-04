# CLAUDE.md — AGS framework repository

Read `README.md`, `AGS.md`, and `.claude/skills/autonomous-game-studio/SKILL.md` before substantial changes.

This repository maintains the reusable Autonomous Game Studio framework. Keep shared policy in `studio/`, Claude-specific configuration in `.claude/`, Codex-specific configuration in `.codex/`, and onboarding guidance in `docs/` and `templates/`.

- Keep `.agents/skills/autonomous-game-studio/SKILL.md` and `.claude/skills/autonomous-game-studio/SKILL.md` identical.
- Codex custom agents must be valid TOML files under `.codex/agents/`.
- Validate framework structure and Codex agent TOML with `python scripts/validate_framework.py`.
- Prefer atomic commits for related framework changes; do not make one commit per file.
- Verify official vendor docs before changing model IDs, host schemas, and integrations.
- Do not claim an integration or automation is active unless it has been tested.
- Keep the README concise and styled consistently with a practical open-source project README.
