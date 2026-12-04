# Autonomous Game Studio

**Pre-release · Open framework for AI-operated game development**

[Getting started](#start-here) · [Model routing](studio/MODEL_ROUTING.md) · [Asset tools](studio/TOOL_SELECTION.md) · [Documentation](docs/) · [Feedback](https://github.com/0xDuraku/autonomous-game-studio/issues)

A reusable game-development studio for solo developers. You lead the product; AI agents coordinate planning, game design, coding, asset production, testing, and release preparation.

AGS brings **Claude Code** and **OpenAI Codex** together under one workflow, with specialist agents, task-based model selection, dedicated creative tools, and human approval at the points that matter.

## Start here

This repository is the studio blueprint, not a game project. For each game, copy or merge the shared policy folders and use the host-specific project template. Do not overwrite existing project instructions or configuration.

Shared files:
- `AGS.md`, `studio/`, `docs/`, and `prompts/`
- The host-specific Skill and agent files below

### Claude Code

1. Copy `.claude/skills/autonomous-game-studio/` and `.claude/agents/` into the game repository.
2. Create the game's root `CLAUDE.md` from [the Claude project template](templates/CLAUDE.project.template.md).
3. Open the game repository in Claude Code and run `/autonomous-game-studio`.

Claude Code reads `CLAUDE.md`, discovers Skills in `.claude/skills/`, and loads project subagents from `.claude/agents/*.md`.

### OpenAI Codex

1. Copy `.agents/skills/autonomous-game-studio/` and `.codex/` into the game repository.
2. Create the game's root `AGENTS.md` from [the Codex project template](templates/AGENTS.project.template.md).
3. Copy the shared `AGS.md`, `studio/`, `docs/`, and `prompts/` folders.
4. Open the game repository in Codex. It reads `AGENTS.md`, discovers Skills in `.agents/skills/`, and loads custom agents from `.codex/agents/*.toml`.

Use the templates, not this framework repository's own root `CLAUDE.md` or `AGENTS.md`. Merge existing config carefully. Connect GitHub, Linear, Supabase, and Vercel separately in each host; a connection in one app does not transfer to another.

## How the studio works

| Role | Responsibility |
|---|---|
| **You — Product Owner** | Vision, scope, priorities, creative direction, human QA, and release approval |
| **Studio Director / Producer** | Roadmap, sprint planning, dependencies, task ownership, and progress |
| **Game Designer** | Mechanics, progression, balancing, player flow, and feedback |
| **Technical Architect** | Engine architecture, systems, data flow, performance, and technical decisions |
| **Pixel / Environment Artist** | Sprite briefs, animation, tilesets, visual consistency, and asset integration |
| **UI/UX Designer** | Menus, HUD, inventory, dialogue, usability, and accessibility |
| **Game Developer** | Gameplay systems, frontend, backend, tools, and integrations |
| **QA Engineer** | Unit, integration, browser, and gameplay automation |
| **Security / Release Reviewer** | Authentication, secrets, database access, CI, and release risks |

Every task has one accountable owner. Claude and Codex can review each other's work, but they must not edit the same files concurrently.

## Model routing

AGS assigns work by complexity instead of sending every task to the largest model.

| Work | Claude Code | Codex |
|---|---|---|
| Architecture, hard debugging, cross-system decisions | **Opus** | **GPT-6.2 Astra** |
| Main implementation, features, refactoring, tests | **Sonnet** | **GPT-6.2 Sol** |
| Repeated or long-running coding | **Sonnet** | **GPT-6.1 Sol** |
| Visual inspection and computer use | Vision-capable agent/tool | **GPT-6.1 Terra** |
| Small, clear, repetitive tasks | **Haiku** | **GPT-6 Luna** |
| Deterministic checks | Scripts and CI — no LLM | Scripts and CI — no LLM |

Claude uses the model aliases configured in its agent files: `opus`, `sonnet`, and `haiku`; `fable` is reserved for unusually demanding work when available.

Codex custom agents have actual per-agent model settings in `.codex/agents/*.toml`:

- **GPT-6.2 Astra** — complex engineering, architecture, and deep review.
- **GPT-6.2 Sol** — everyday coding and multi-step implementation.
- **GPT-6.1 Sol** — repeated, long-running coding when available.
- **GPT-6.1 Terra** — visual reasoning and computer use.
- **GPT-6 Luna** — focused, repeatable, high-volume tasks; use high reasoning when explicitly selecting Luna for a subagent.
- **GPT-6 Astra / GPT-6 Sol** — fallbacks when available.
- **GPT-5.6 Luna** — legacy option only if it remains in your model picker.

The model picker and plan determine availability. AGS uses GPT-6 Luna for clear triage tasks with high reasoning effort as recommended in the current Codex subagent guidance. Model settings in Codex subagent TOML files control delegated agents; they do not silently change the parent session's model. See [Model Routing](studio/MODEL_ROUTING.md) and [Codex Subagents](docs/CODEX_ROUTING_AND_SUBAGENTS.md).

## Asset workshop

AI models coordinate the pipeline; specialized tools create and edit the assets.

| Job | Suggested tools |
|---|---|
| Pixel character and sprite generation | PixelLab, if the required API access and license are available |
| Pixel cleanup and animation frames | Pixelorama or Aseprite |
| Tilesets and level maps | Tiled or LDtk |
| UI wireframes and design references | Penpot or Figma |
| Complex responsive game UI | HTML/CSS/TypeScript |
| Game-world rendering | The project's existing engine |
| Sound editing and loops | Audacity or a licensed DAW |
| Automated visual/gameplay checks | Playwright and engine-native test tools |

Every asset needs a brief, dimensions, palette/style rules, source and license record, validation, and human visual review. Check API access, price, usage limits, and commercial rights before generating assets in bulk. See [Asset Pipeline](studio/ASSET_PIPELINE.md) and [Tool Selection](studio/TOOL_SELECTION.md).

## Development cycle

1. **Plan** — turn the product goal into epics, stories, acceptance criteria, and a sprint.
2. **Design** — define gameplay, UX, architecture, art direction, and technical risks.
3. **Build** — assign one owner, create a feature branch, and implement in small steps.
4. **Verify** — run formatting, lint, type checks, builds, unit tests, integration tests, and browser/gameplay automation.
5. **Review** — use a second agent for independent review on complex or high-risk work.
6. **Preview** — deploy to a safe preview or staging environment.
7. **Human QA** — you judge fun, pacing, control feel, art, readability, and overall quality.
8. **Release** — production deployment and publishing require your explicit approval.

Suggested task states: **Backlog → Ready → In Progress → Review → QA → Done**. Use **Blocked** with a clear reason when work cannot safely continue.

## Integrations

| Service | Purpose |
|---|---|
| GitHub | Source code, branches, pull requests, reviews, and CI |
| Linear | Product backlog, sprint planning, task status, and acceptance criteria |
| Supabase | Database, authentication, storage, and backend functions |
| Vercel | Preview deployments and production hosting |
| MCP | Gives an active agent access to external tools |
| GitHub Actions | Runs deterministic CI and explicitly configured event-driven jobs |

MCP is tool access, not a background worker. Scheduled or event-triggered agent work needs a runner, its own credentials, logging, and spending limits. See [Integrations](docs/INTEGRATIONS.md) and [Operating Model](docs/OPERATING_MODEL.md).

## Repository map

| Path | Contents |
|---|---|
| `AGS.md` | Studio principles and approval boundaries |
| `AGENTS.md` | Persistent project instructions |
| `.claude/skills/` | Claude Code Skill |
| `.claude/agents/` | Claude specialist agents and model assignments |
| `.agents/skills/` | Shared Agent Skill for Codex |
| `.codex/config.toml` | Codex subagent defaults and concurrency |
| `.codex/agents/` | Codex specialist agents with per-agent models |
| `studio/` | Model routing, roles, tools, asset and QA standards |
| `docs/` | Integrations, security, operations, and Codex setup |
| `prompts/` | Bootstrap and feature-task prompts |
| `templates/` | Game project onboarding templates |
| `.github/workflows/` | AGS repository validation |

## Limits and safety

- AGS does not make Claude or Codex run continuously. A host session or configured automation runner must invoke the work.
- MCP connections, API keys, model access, asset-generation APIs, and hosting credentials must be configured separately.
- A chat subscription does not imply unlimited API usage or third-party tool credits.
- Do not expose Supabase service-role keys or provider secrets in client code.
- Production deployment, purchases, paid usage beyond the approved budget, destructive production database operations, monetization, and publishing require explicit human approval.
- Automated QA cannot judge whether a game is genuinely fun or emotionally right. Human QA remains essential.

## Feedback

Found a problem or have an improvement? [Open an issue](https://github.com/0xDuraku/autonomous-game-studio/issues). Include the host (Claude Code or Codex), relevant model, operating system, and the exact error or steps to reproduce. Never include API keys or other secrets.

## License

The AGS framework is MIT-licensed. This does not grant rights to third-party models, tools, fonts, sounds, generated assets, or game content.
