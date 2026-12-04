# AGENTS.md — AGS repository instructions

Read `README.md`, `AGS.md`, and `.agents/skills/autonomous-game-studio/SKILL.md` before substantial work.

## Working rules
- This repository defines reusable studio policies. Do not confuse it with an individual game's source repository.
- Keep Claude and Codex aligned through shared policies in `studio/`.
- Use `studio/MODEL_ROUTING.md` for host/model selection; do not hard-code a model name into shared role logic.
- Keep host-specific instructions in `.claude/` and `.codex/`; shared role contracts belong in `studio/AGENT_ROLES.md`.
- When changing model guidance, verify current official vendor documentation and retain dated/source links.
- Do not claim a tool is connected just because it is documented.
- Keep API keys, personal tokens and secrets out of this repository.
- Use small commits and PRs for meaningful policy changes.
- Update README and the relevant docs when changing paths, responsibilities, model routes or safety rules.

## Project-specific facts
This is a public, reusable framework repository. Examples and templates must not contain private project credentials or user data.
