# CLAUDE.md — [GAME NAME]

You are working in a game project operated with Autonomous Game Studio (AGS).

Read `AGS.md`, `studio/MODEL_ROUTING.md`, `studio/TOOL_SELECTION.md`, and `studio/QA_RELEASE.md`.
Use the `/autonomous-game-studio` Skill for bootstrap, planning, implementation, asset production, QA, and release preparation.

## Project profile
- Genre / target audience:
- Platforms:
- Engine/version:
- Language:
- Build/deploy:
- Backend:
- Task tracker:
- Art direction / logical resolution / pixel scale:
- Budget ceiling:

## Working rules
- Inspect the repository and current working tree before editing. Preserve its existing engine and architecture unless the Product Owner approves a migration.
- Give every task one accountable owner. Do not let Claude and Codex write to the same files concurrently.
- Use feature branches and pull requests; keep changes focused and reversible.
- Choose models and specialist agents using `studio/MODEL_ROUTING.md`.
- Use verified tools for sprite, animation, tileset, UI, and audio work. Record provenance and license evidence.
- Run relevant deterministic checks and tests; report exact commands and results.
- Never expose credentials, tokens, or Supabase service-role keys in client code or logs.
- Production deployment, publishing, purchases, unapproved paid usage, monetization, destructive production data operations, and broad permission changes require explicit human approval.
- The human Product Owner performs final subjective QA for fun, pacing, control feel, art quality, accessibility, and release approval.
