# Codex Setup and Model Routing

Codex project instructions are provided by the game repository's `AGENTS.md`. The shared AGS Skill lives at `.agents/skills/autonomous-game-studio/SKILL.md`.

## First-time setup
1. Open the **game repository** in Codex (not only this AGS policy repository).
2. Put `AGENTS.md` at the game repository root using `templates/AGENTS.project.template.md` as a starting point.
3. Make the AGS Skill available from `.agents/skills/autonomous-game-studio/` according to the current Codex client documentation.
4. Connect MCP tools independently inside Codex. Claude's OAuth sessions and MCP connections do not transfer.
5. Open `studio/MODEL_ROUTING.md` and `docs/CODEX_ROUTING_AND_SUBAGENTS.md` before delegating work.

## Recommended model assignment

- **GPT-6.2 Astra:** coordinator/architect for hard cross-system work, complex debugging and deep review.
- **GPT-6.2 Sol:** everyday implementation worker for features, code fixes, tests and refactors. Prefer as the default Codex coding route.
- **GPT-6.1 Sol:** alternative for repeated or long-running coding when available and measured quality/cost is favorable.
- **GPT-6.1 Terra:** visual reasoning and computer-use tasks such as screenshot inspection and operating visual tools.
- **GPT-6 Luna:** small, high-volume, well-specified tasks such as extraction, triage and focused edits.
- **GPT-6 Astra / GPT-6 Sol:** fallbacks when available.
- **GPT-5.6 Luna:** legacy fallback only if still selectable.

Use the current picker as authority. Model IDs, client support and quota/credit costs change. Do not use API identifiers as if they were guaranteed to be accepted by every desktop build.

## Delegation

When the current Codex runtime supports subagents, use them only for bounded, independent work:
- assign GPT-6.2 Sol to routine implementation/test tasks;
- assign GPT-6.2 Astra to architecture/security or migration review;
- assign GPT-6.1 Terra to visual inspection if supported;
- cap concurrency to a small number (start at 2–3), then measure cost and benefit.

OpenAI's Agents API documents explicit per-subagent model instructions and a concurrency cap, but that API configuration is distinct from the desktop Codex model picker. Do not assume API multi-agent settings automatically configure the desktop app. If native subagents are unavailable, run separate Codex tasks sequentially and hand off via PR/task context.

Do not parallelize dependent steps or tasks that write to the same files. One task has one accountable implementer. The second host/model can review the PR without editing the implementation branch.
