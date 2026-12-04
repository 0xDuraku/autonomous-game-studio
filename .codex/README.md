# Codex Setup

Codex project instructions are provided by `AGENTS.md`; the shared AGS Skill lives at `.agents/skills/autonomous-game-studio/SKILL.md`.

1. Open a game project in Codex.
2. Ensure `AGENTS.md` is at the project root and points to AGS policies.
3. Enable/install the shared Skill according to the current Codex client documentation.
4. Configure MCP integrations independently in Codex; Claude sessions/credentials do not transfer.
5. Use model routing in `studio/MODEL_ROUTING.md`.
6. For L3 work, assign one host as implementer and the other as independent reviewer. Do not concurrently edit the same files.

Codex custom subagent config schemas and capabilities can vary by client/version. The role files in `.codex/agents/` are portable role contracts; adapt them to the exact supported schema rather than assuming they are automatically discovered.
