# Autonomous Game Studio (AGS)

**An open, reusable operating system for a human-directed, AI-operated game studio.**

AGS coordinates **Claude Code / Claude Desktop** and **OpenAI Codex** through shared instructions, Agent Skills, specialist role contracts, model routing, tool-selection rules, art production, automated QA, and controlled release operations.

- **Human:** Product Owner, creative director, final human QA, production/release approver.
- **AI studio:** planning, game design, architecture, implementation, asset pipeline coordination, testing, debugging, documentation, preview preparation.
- **Shared source of truth:** Linear for tasks (or the project's chosen tracker), GitHub for code/reviews/CI, and each service for its own runtime state.

> AGS is a framework, not an always-on agent and not a promise of zero-cost autonomy. Agents run when invoked by a host session or an explicitly configured automation runner. External services, model APIs, asset generators and CI runners require their own authentication, permissions, quotas and sometimes payment.

## Quick start

1. Read [AGS Constitution](AGS.md) and [Operating Model](docs/OPERATING_MODEL.md).
2. Install the shared Skill from `.agents/skills/autonomous-game-studio/SKILL.md`.
3. Copy [project AGENTS template](templates/AGENTS.project.template.md) into each game repository as `AGENTS.md`.
4. Follow [Model Routing](studio/MODEL_ROUTING.md) for Claude and Codex, plus [Codex-specific model/subagent setup](docs/CODEX_ROUTING_AND_SUBAGENTS.md).
5. Follow [Tool Selection](studio/TOOL_SELECTION.md) before choosing sprite, animation, tileset, UI, audio or testing tools.
6. Connect GitHub, Linear, Supabase and Vercel independently in each host. See [Integrations](docs/INTEGRATIONS.md).
7. Run [Bootstrap Prompt](prompts/BOOTSTRAP.md) in the game repository. Review the read-only audit before approving modifications.

## Claude + Codex: workload routing

AGS does not send every task to the biggest model. The router classifies work by risk, complexity, ambiguity, need for visual/computer use, measured quality, cost and availability.

| Workload | Default owner | Typical task |
|---|---|---|
| Complex product/technical trade-offs | Claude Opus or Codex GPT-6.2 Astra | Architecture, major systems, hard debugging, cross-service review |
| Routine implementation | Claude Sonnet or Codex GPT-6.2 Sol | Features, refactors, tests, game logic, UI integration |
| Repeated long-running code work | Codex GPT-6.1 Sol or GPT-6.2 Sol | Maintenance, routine multi-file tasks, test-driven iterations |
| Screenshot/UI/asset inspection and computer use | Codex GPT-6.1 Terra (when available) | Inspect sprite sheets, compare screenshots, operate visual tools |
| Small high-volume chores | Codex GPT-6 Luna or Claude Haiku (when available) | Extraction, classification, small edits, triage, summaries |
| Actual sprite/tileset/audio creation | Dedicated asset tool/editor | PixelLab (if API entitlement exists), Pixelorama, Tiled/LDtk, audio editor |
| Deterministic checks | Scripts and CI, no LLM | Format, lint, typecheck, build, unit tests, Playwright, asset validation |
| Fun, feel, pacing, art coherence, release decision | Human Product Owner | Final subjective game QA and approval |

### Codex models shown in the supplied model picker

The supplied screenshot shows **GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, GPT-5.6 Luna**, and **Default**.

Recommended routing follows the current OpenAI model guide:

| Model | AGS assignment |
|---|---|
| **GPT-6.2 Astra** | Hardest engineering and analysis: trace bugs across services, plan cross-system changes, challenge architecture, independent deep review. |
| **GPT-6.2 Sol** | Everyday coding and multi-step implementation: features, bug fixes, refactors, tests and technical plans. Usually the default Codex worker. |
| **GPT-6.1 Sol** | Repeated/long-running coding when available and cost/quality evaluation supports it. |
| **GPT-6.1 Terra** | Visual reasoning and computer use: screenshots, desktop workflows, visual inspection, narrow UI fixes. |
| **GPT-6 Astra / GPT-6 Sol** | Fallback model choices when currently available; select by task and measured quality. |
| **GPT-6 Luna** | Small, clear, high-volume repeatable tasks such as extraction, triage and focused edits. |
| **GPT-5.6 Luna** | Legacy/fallback only if it remains selectable; prefer the current supported Luna family. |
| **Default** | Host-managed selection. Record the actual selected model if the host exposes it. |

Do not infer model capabilities from names alone. Availability depends on the account, plan, client and workspace. Model IDs and CLI support change. Check the live Codex picker and current documentation before scripting model selection.

### Claude Code routing

| Model class | AGS assignment |
|---|---|
| **Opus** | Complex architecture, difficult debugging, large cross-cutting refactors, high-impact reasoning/review. Use selectively because usage is higher. |
| **Sonnet** | Most coding, feature implementation, ordinary refactors, tests, docs and high-volume specialist agents. |
| **Haiku** | Quick lookups, classification, extraction and simple repeatable edits, when available. |
| **Fable / highest reasoning tier** | The hardest long-horizon reasoning if available and evaluation shows Opus is insufficient; not for routine work. |

The current Claude Code guidance describes Sonnet as the choice for most coding, Opus for harder architecture/debugging/refactors, and Haiku for simple high-volume tasks. Exact model IDs and account availability change; use `/model` in Claude Code as the source of truth.

### Complexity levels

- **L0 — deterministic:** format, lint, typecheck, build, asset checks, migration diff. No model needed.
- **L1 — bounded:** isolated component, small bug, simple test or documentation. Sonnet / GPT-6 Luna / Haiku.
- **L2 — multi-file:** gameplay feature, inventory, save/load, menu flow or medium refactor. Sonnet / GPT-6.2 Sol / GPT-6.1 Sol.
- **L3 — cross-system/high-risk:** auth, economy, multiplayer, architecture, persistence migration, security or hard debugging. Opus / GPT-6.2 Astra, with independent review by the other host and explicit human approval for production risk.
- **V — visual/computer use:** GPT-6.1 Terra when available, or another vision-capable host. Use actual art tools for asset generation.

### Collaboration rules

- One task has one accountable implementer and one owned branch.
- Never let Claude and Codex edit the same files concurrently.
- For L3 work, one host implements and the other performs independent review.
- Transfer context through task links, PRs, design docs, changed-file lists and test evidence — not hidden chat memory.
- Log host, actual model, effort setting (when visible), complexity level and reason for routing.
- Choose the lowest-cost model that reliably meets acceptance criteria; escalate only when the task requires it.

## Repository map

- `AGS.md` — studio constitution and human approval boundaries.
- `AGENTS.md` — repo-level entry point for compatible coding agents.
- `.agents/skills/` — shared Agent Skill.
- `.claude/agents/` — Claude specialist profiles.
- `.codex/agents/` — Codex role contracts/adaptation notes.
- `studio/` — model routing, tool selection, agent roles, engineering, assets and QA.
- `docs/` — integrations, security, operating cadence and operating model.
- `prompts/` — bootstrap and feature task prompts.
- `templates/` — project onboarding templates.
- `.github/workflows/` — example CI workflow; adapt it to the actual game's scripts and package manager.

## Human approval required

Production deployment/promotion; marketplace/app-store publishing; purchases, subscriptions or paid API usage beyond an approved budget; enabling payments, ads or other monetization; destructive production database operations; credential rotation; broad permission changes; and public announcements.

## Costs and licensing

Verify API access, plan entitlement, quotas, prices, license, attribution and commercial-use rights before relying on any external tool. A website feature does not prove API access exists. A chat subscription does not automatically provide unlimited API usage, CI agent runs or third-party credits. Never commit credentials or private keys.

## References for model routing

- OpenAI model guide: https://learn.chatgpt.com/docs/models
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- OpenAI ChatGPT Work and Codex: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
- Anthropic Claude model overview: https://platform.claude.com/docs/en/models/overview
- Claude Code model usage and limits: https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code

## License

The AGS framework files are MIT-licensed. That license does not grant rights to third-party models, tools, fonts, audio, generated assets or game content.
