# Model Routing — Claude + Codex

This policy is deliberately task-based. Model names and availability change; the active host model picker and official vendor docs are authoritative. Never infer a model's capability from its name alone.

## 1. Claude Code routing

| Model class | Assign | Avoid |
|---|---|---|
| **Opus** (use latest account-supported Opus; current docs identify Opus 5.5) | Architecture, difficult debugging, large cross-cutting refactors, ambiguous multi-step tasks, design trade-offs, final reasoning review | Routine CRUD, small edits, mechanical transformations |
| **Sonnet** (use latest account-supported Sonnet; current docs identify Sonnet 5.5) | Most coding, feature implementation, unit/integration tests, ordinary refactors, docs, bounded game design, frequent subagents | Deep unresolved cross-system problems when Sonnet has already exhausted context and tests |
| **Haiku** (when available) | Quick lookup, classification, extraction, simple edits, repeated low-risk tasks | Architecture and high-risk security decisions |
| **Fable / higher-reasoning tier** (when available) | Hardest long-horizon reasoning when Opus at high effort is insufficient | Routine tasks; use only when the quality uplift justifies its higher usage |

Practical pattern: Opus plans/reviews high-risk work; Sonnet implements and tests the bounded plan; Haiku handles simple high-volume chores. Switch upward only when the problem warrants it. Exact account availability: run `/model` in Claude Code and inspect current selection with `/status`.

## 2. Codex routing — models visible in the supplied picker

OpenAI's current model guide recommends GPT-6.2 Astra for demanding engineering and complex work; GPT-6.2 Sol for everyday coding and multi-step work; GPT-6.1 Terra for visual reasoning/computer use; and GPT-6 Luna for frequent, bounded tasks. Reasoning effort increases work depth, time, and token usage. These are product recommendations, not a guarantee that every workspace has every model.

| Codex model | Default assignment | Example AGS tasks |
|---|---|---|
| **GPT-6.2 Astra** | High-complexity reasoning and engineering | Trace bugs across frontend/backend, complex architecture critique, risky refactor plan, independent deep review |
| **GPT-6.2 Sol** | Primary everyday coding and multi-step implementation | Implement features, write tests, fix bugs, refactor modules, draft technical plans |
| **GPT-6.1 Sol** | Efficient repeated coding/long-running work when available | Routine implementation, tests, docs, recurring repo work |
| **GPT-6.1 Terra** | Visual understanding and computer-use work | Inspect sprite sheet/screenshots, navigate desktop tools, compare UI screenshots, narrow UI fixes |
| **GPT-6 Astra** | Strong reasoning fallback when 6.2 Astra is unavailable | Complex review/analysis after checking current picker |
| **GPT-6 Sol** | General coding fallback | Bounded coding or maintenance work |
| **GPT-6 Luna** | High-volume, focused, repeatable work | Small edits, extraction, classification, issue triage, narrow coding tasks |
| **GPT-5.6 Luna** | Legacy/fallback only if still offered in this account | Small bounded tasks only; prefer current supported Luna after verifying picker |
| **Default** | Host-managed routing | Suitable when the client selects a supported model; log actual model when exposed |

The names above are the choices visible in the Product Owner's screenshot. Availability may differ by plan, app version, workspace, and date. GPT-6.2 CLI model IDs require an up-to-date Codex CLI; the current OpenAI help page says Codex CLI 0.166.0+ is required for GPT-6.2 Astra/Sol. Check current docs before scripting model selection.

## 3. AGS task complexity levels

| Level | Examples | Routing |
|---|---|---|
| **L0 — deterministic** | format, lint, typecheck, build, asset metadata checks, migration diff | No LLM. Run scripts/CI. |
| **L1 — bounded** | typo, isolated UI tweak, small bug with known cause, simple test, doc update | Claude Sonnet or GPT-6 Luna. Choose the cheapest/fastest that meets acceptance criteria. |
| **L2 — multi-file** | gameplay feature, inventory, save/load, menu flow, medium refactor | Claude Sonnet or GPT-6.2 Sol / GPT-6.1 Sol. Use one implementer and tests. |
| **L3 — cross-system / high risk** | auth, economy, multiplayer, architecture, persistence migration, security, difficult debugging | Claude Opus or GPT-6.2 Astra. Require plan, tests, independent review by the other host, and human approval for production risk. |
| **V — visual inspection** | screenshot comparison, asset audit, desktop-tool operation | GPT-6.1 Terra where available, or a vision-capable host/model. Pixel-art creation itself should use an actual image tool/editor, not a coding model alone. |

## 4. Cross-host delegation rules

- One task has one accountable implementer and one owned branch.
- Never allow Claude and Codex to edit the same files concurrently.
- For L3 work, one host implements; the other performs an independent review without editing the same branch.
- Share context through the issue/PR, design doc, changed-file list, and test evidence — not hidden chat memory.
- The orchestrator must record host, selected model, reasoning effort if visible, task level, and reason for the choice.
- If the intended model is unavailable, choose a supported fallback and report it.
- If model usage/price is unknown, do not launch a large batch or loop. Use a small benchmark or ask for approval.

## 5. Model selection algorithm

1. Classify task L0/L1/L2/L3/V.
2. Determine if deterministic tools can do the work.
3. Estimate ambiguity, blast radius, context size, and need for visual/computer-use capability.
4. Select the lowest-cost model that reliably meets the acceptance criteria.
5. Increase reasoning effort before escalating model tier if the model is already appropriate and more careful verification is needed.
6. Escalate to a stronger model when tests fail repeatedly, uncertainty remains material, or cross-system reasoning is required.
7. Use an independent reviewer for L3 and security-sensitive changes.
8. Record actual usage and compare cost-to-accepted-output over time.

## 6. Official references

- OpenAI model guide: https://learn.chatgpt.com/docs/models
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- OpenAI Codex / Work help: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
- Anthropic Claude models: https://platform.claude.com/docs/en/models/overview
- Claude Code model guidance: https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code
