# Model Routing

AGS routes tasks by complexity, not by habit. Use the smallest capable model that meets the acceptance criteria, and escalate only when evidence shows the task needs more reasoning.

## Claude Code

| Model | Assign | Examples |
|---|---|---|
| **Opus** | Highest-complexity reasoning | Architecture, difficult debugging, cross-system changes, economy/multiplayer/security design |
| **Sonnet** | Default implementation model | Features, game logic, refactoring, tests, docs, bounded game design |
| **Haiku** | Small and repetitive work | Extraction, triage, simple edits, quick lookups |
| **Fable** | Exceptional long-horizon reasoning, only when available and justified | Hard unresolved design or reasoning work that warrants a premium model |

Claude agent files use model aliases such as `opus`, `sonnet`, `haiku`, or `fable`. Aliases resolve to the newest model family version available to the account and organization policy. Avoid hardcoding dated model IDs unless a project has a specific compatibility requirement.

## OpenAI Codex

| Model | Assign | Examples |
|---|---|---|
| **GPT-6.2 Astra** | Demanding engineering and analysis | Complex cross-service bugs, architecture, risky migrations, deep security review |
| **GPT-6.2 Sol** | Default coding and multi-step work | Feature implementation, bug fixes, refactoring, test-driven changes |
| **GPT-6.1 Sol** | Repeated, long-running work when available | Maintenance, sustained coding workflows, repeated multi-file work |
| **GPT-6.1 Terra** | Visual reasoning and computer use | Screenshot inspection, visual tool workflows, focused UI debugging |
| **GPT-6 Luna** | Focused, repeatable, high-volume tasks | Extraction, classification, triage, narrow edits |
| **GPT-6 Astra / GPT-6 Sol** | Fallbacks when available | Use only after confirming availability in the active picker |
| **GPT-5.6 Luna** | Legacy fallback if still selectable | Small bounded tasks only; do not make it the default |

The supplied Codex picker also showed the legacy GPT-5.6 Luna choice. Model availability, CLI support, reasoning controls, and usage limits depend on the user's plan and client version. The active picker and official model documentation are authoritative.

## Complexity levels

| Level | Task | Routing |
|---|---|---|
| **L0 — deterministic** | Formatting, lint, typecheck, builds, asset validation, migration diff | No LLM; use scripts and CI |
| **L1 — bounded** | Small bug, isolated UI change, simple test, documentation | Sonnet, GPT-6 Luna, or Haiku |
| **L2 — multi-file** | Gameplay feature, inventory, save/load, menu flow, medium refactor | Sonnet or GPT-6.2 Sol; GPT-6.1 Sol for sustained work |
| **L3 — high-risk** | Architecture, auth, economy, multiplayer, persistence migrations, security, difficult debugging | Opus or GPT-6.2 Astra; independent review by the other host |
| **V — visual** | Screenshot/visual inspection, desktop app workflow | GPT-6.1 Terra or another available vision-capable model; use an actual art tool for asset creation |

## Cross-host rules

1. Every task has one accountable implementer and one owned branch.
2. Never let Claude and Codex edit the same files at the same time.
3. For L3 tasks, one host implements and the other independently reviews the diff.
4. Transfer context through the issue, PR, design docs, changed-file list, and test evidence.
5. Record host, actual model, reasoning effort (if visible), task level, and reason for the routing choice.
6. If a model is unavailable, use a verified fallback and report the substitution.
7. Do not spawn subagents for trivial or dependent work. Parallel agents consume additional usage.

## Reasoning and cost

- Start with the default/medium reasoning effort for ordinary work.
- Raise reasoning effort for ambiguous bugs, edge cases, architecture, or security-sensitive tasks.
- Prefer deterministic scripts over models for formatting, validation, builds, and tests.
- Benchmark model choices on actual tasks and compare accepted output, latency, and usage.
- Never launch an unbounded loop or a large paid asset-generation batch without a budget limit.

## Official references

- OpenAI models: https://learn.chatgpt.com/docs/models
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- Codex custom subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex project instructions: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Claude Code subagents: https://code.claude.com/docs/en/sub-agents
- Claude models: https://docs.anthropic.com/en/docs/about-claude/models/overview
