# Autonomous Game Studio (AGS)

**An open, reusable operating system for a human-directed, AI-operated game studio.**

AGS coordinates **Claude Code / Claude Desktop** and **OpenAI Codex** through a shared Skill, project instructions, specialist roles, model-routing policies, tool-selection rules, production asset workflow, automated QA, and guarded release operations.

- **Human:** Product Owner, creative director, and final human QA.
- **AI studio:** planning, game design, architecture, implementation, asset pipeline coordination, debugging, testing, documentation, and preview preparation.
- **Shared source of truth:** project requirements and tasks in Linear (or the chosen tracker); code and reviews in GitHub; technical runtime state in the relevant services.

> AGS is a framework, not an always-on agent or a promise of zero-cost autonomy. Agents run when invoked by Claude/Codex sessions or explicitly configured automation runners. External services and model APIs require separate authentication, permissions, quotas, and sometimes payment.

## Start here

1. Read [AGS Constitution](AGS.md) and [Operating Model](docs/OPERATING_MODEL.md).
2. Install the shared Skill in `.agents/skills/autonomous-game-studio/SKILL.md`.
3. Copy [project AGENTS template](templates/AGENTS.project.template.md) into each game's repository as `AGENTS.md`.
4. Follow [Model Routing](studio/MODEL_ROUTING.md) to decide whether Claude or Codex owns each task.
5. Follow [Tool Selection](studio/TOOL_SELECTION.md) before choosing sprite, animation, level, UI, audio, or testing tools.
6. Connect GitHub, Linear, Supabase, and Vercel independently in each host. See [Integrations](docs/INTEGRATIONS.md).
7. Run [Bootstrap Prompt](prompts/BOOTSTRAP.md) in the game repository and review its read-only audit before approving changes.

## Claude + Codex: who does what?

AGS does **not** force every task through Claude or every task through Codex. The task is assigned by complexity, tool strengths, cost, latency, and available host capabilities.

| Workload | Default owner | Reason |
|---|---|---|
| Product vision, game pillars, story/experience trade-offs | Claude Opus-class or strongest available reasoning model | Long-context synthesis and high-impact design decisions |
| Cross-system architecture, security-sensitive design, difficult root-cause analysis | Claude Opus-class; Codex may independently review | High reasoning depth; independent second opinion reduces blind spots |
| Bounded feature implementation and routine refactoring | Claude Sonnet-class **or** Codex efficient coding model | Choose the fastest/lowest-cost model that meets quality gates |
| Repository-wide coding, multi-file changes, test-driven implementation | Codex coding model or Claude Code, selected per task | Both can own implementation; never concurrently edit the same files |
| Independent code review and bug hunt | The other host/model from the implementer | Different-model review can catch different failure modes |
| Sprite, pixel animation, tilesets, UI mockups, sound | Specialist asset tools, coordinated by an agent | Do not spend coding-model tokens pretending to be a pixel editor |
| Lint, typecheck, build, unit/browser tests, asset validation | Deterministic local/CI tools | Repeatable work should not require an LLM |
| Subjective fun, pacing, art coherence, feel, commercial release decision | Human Product Owner | AI cannot replace human acceptance |

### Codex model picker shown in the setup screenshot

The screenshot shows these selectable names: **GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, and GPT-5.6 Luna**, plus **Default**.

AGS records these as UI-visible choices, not as guaranteed API model identifiers or stable capability guarantees. Model labels, availability, reasoning settings, and client behavior can change. Re-check the live Codex UI and official model documentation before hard-coding a model ID into scripts.

Recommended *role-based* routing for those visible choices:

| Visible Codex choice | Suggested workload when available | Routing rule |
|---|---|---|
| **GPT-6.2 Astra** | Highest-complexity Codex reasoning, architecture critique, difficult debugging, multi-system review | Use selectively for L3/high-risk tasks; compare quality and cost/latency |
| **GPT-6.2 Sol** | Strong general coding/reasoning, implementation planning, non-trivial code review | Default high-quality Codex worker when task needs substantial reasoning |
| **GPT-6.1 Terra** | Specialized or alternative reasoning route | Benchmark on relevant task before assigning a permanent role; do not assume what “Terra” means from its name |
| **GPT-6.1 Sol** | General coding and implementation | Use for medium-complexity coding if it meets the quality bar |
| **GPT-6 Astra** | Higher-complexity reasoning fallback | Use when newer Astra option is unavailable or when measured results favor it |
| **GPT-6 Sol** | General coding fallback | Use for bounded multi-file work after benchmark |
| **GPT-6 Luna** | Lightweight/fast tasks if measured performance and availability suit | Use for small changes, tests, docs, or summaries only if quality is sufficient |
| **GPT-5.6 Luna** | Compatibility/low-cost fallback if available and benchmarked | Use for simple bounded tasks; do not route high-risk design solely to it |
| **Default** | Host-managed model selection | Good starting option; AGS must record the actual selected model when host metadata exposes it |

**Important:** The role mapping above is a starting policy inferred from the labels and a practical tiering strategy, not a claim about unpublished model internals. Run a small benchmark suite on your actual coding tasks and adjust the table from evidence. Never rely on model name alone.

### Practical division between Claude and Codex

- **Claude Opus:** product/technical direction, architecture, cross-system reasoning, difficult trade-offs, high-risk review.
- **Claude Sonnet:** routine implementation, game-system work, test authoring, documentation, task grooming.
- **Codex GPT-6.2 Astra:** optional deep independent analysis and challenging implementation/review tasks, when it demonstrates better results on your workload.
- **Codex GPT-6.2 Sol:** primary Codex implementation and code-review route for substantial coding work.
- **Codex GPT-6.1 / GPT-6 Sol:** efficient alternate implementation routes, selected by benchmark and availability.
- **Codex GPT-6 Luna / GPT-5.6 Luna:** simple bounded tasks only after quality is verified.
- **Deterministic tools:** always handle routine formatting, typechecking, builds, tests, validation and CI.

The model names in Claude and Codex are not interchangeable. Configure each host separately; do not put a Codex model label into Claude's config or vice versa.

## Repository map

- `AGS.md` — studio constitution and human approval boundaries.
- `AGENTS.md` — project instruction entry point (Codex and other compatible agents).
- `.agents/skills/` — shared cross-host Agent Skill.
- `.claude/agents/` — Claude Code specialist role profiles.
- `.codex/agents/` — Codex role contracts and adaptation notes.
- `studio/` — model routing, tool selection, agent roles, engineering, asset and QA standards.
- `docs/` — integration, security, operating cadence, release guidance.
- `prompts/` — bootstrap and feature task prompts.
- `templates/` — project onboarding templates.
- `.github/workflows/` — example deterministic CI workflow. Adapt it to the actual game's package manager and scripts.

## Human approval is always required for

- Production deployment or promotion.
- Publishing or submitting to a game marketplace/app store.
- Purchases, subscriptions, paid API usage beyond an approved budget, and cloud resource upgrades.
- Activating payments, ads, token sales, or other monetization.
- Destructive production database operations, data deletion, credential rotation, or broad permission changes.
- Public announcements and legal/licensing claims.

## Cost and licensing

Use local/free deterministic tools where practical. Verify current pricing, API availability, quotas, license and commercial-use rights before depending on any asset generator or paid service. Chat subscriptions do not automatically include API credits, unlimited CI agent runs, or unlimited third-party API access. Never commit credentials or private keys.

## License

The AGS framework files are MIT-licensed. That license does not grant rights to third-party models, tools, fonts, sounds, generated assets, or game content.
