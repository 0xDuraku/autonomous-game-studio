# Codex Model Routing and Custom Agents

Codex supports project-level custom agents. AGS uses the native TOML custom-agent format, not Markdown files pretending to be executable configuration.

## Where configuration lives

- `.codex/config.toml` sets multi-agent defaults and a concurrency cap.
- `.codex/agents/*.toml` defines project-scoped custom agents.
- Every standalone TOML agent defines `name`, `description`, and `developer_instructions`.
- Optional `model` and `model_reasoning_effort` choose the agent's model and effort.
- Codex reads project instructions from `AGENTS.md`.
- The shared Skill is in `.agents/skills/autonomous-game-studio/`.

Codex loads project-scoped config when the user trusts the project. Custom agents inherit the parent session's permissions, provider, and MCP servers; they cannot grant themselves broader permissions. An explicit model selected at spawn time can override the agent's default.

## AGS agent assignments

| Agent | Model | Reasoning | Scope |
|---|---|---|---|
| architect | GPT-6.2 Astra | High | Architecture and cross-system decisions |
| implementer | GPT-6.2 Sol | Medium | Feature implementation and fixes |
| reviewer | GPT-6.2 Astra | High | Independent review and complex defects |
| visual-inspector | GPT-6.1 Terra | Medium | Screenshots, sprites, visual QA |
| triage | GPT-6 Luna | High | Issue/log classification and extraction |
| game-designer | GPT-6.2 Sol | Medium | Mechanics, progression, balancing |
| asset-coordinator | GPT-6.2 Sol | Medium | Asset briefs and tool coordination |
| level-designer | GPT-6.2 Sol | Medium | Maps, tile grammar, collisions, pacing |
| ui-ux-designer | GPT-6.2 Sol | Medium | HUD, menus, responsive UI, accessibility |
| qa-engineer | GPT-6.2 Sol | Medium | Test strategy and defect reproduction |
| security-reviewer | GPT-6.2 Astra | High | Auth, secrets, RLS, CI and release risk |
| audio-designer | GPT-6.2 Sol | Medium | Audio briefs, loops and integration planning |
| producer | GPT-6.2 Sol | Medium | Sprint planning, coordination and status |

## In Codex Desktop

1. Open the **game repository** (not only this framework repository).
2. Trust the project when Codex asks; project-scoped configuration is loaded only for trusted projects.
3. Confirm the game's root `AGENTS.md`, `.codex/config.toml`, and `.codex/agents/*.toml` exist.
4. Choose the parent model in the picker. Recommended default: GPT-6.2 Sol for everyday coding.
5. Ask Codex to delegate independent work to named agents. For example: “Use architect to plan the cross-system change, implementer to make the approved change, and reviewer to inspect the diff independently.”
6. For high-risk work, use GPT-6.2 Astra for planning or review.

The custom agent TOMLs select the model for spawned agents. They do not silently switch the parent conversation model.

## In Codex CLI

Recent Codex CLI versions use the same project-level agent files. Choose the parent model with `-m`:

```bash
codex -m gpt-6.2-sol
codex -m gpt-6.2-astra
codex -m gpt-6.1-terra
```

Check the installed CLI and model catalog before scripting model IDs. Use the current picker as the authority for account availability.

## Concurrency and efficiency

AGS starts with **3 maximum concurrent subagent threads**. This is a limit, not a target. Start with one or two agents and add parallel workers only when tasks are genuinely independent and usage benefit justifies the cost.

Good parallel work:
- read-only architecture exploration in separate systems;
- independent review areas such as security, test gaps, and maintainability;
- isolated changes with explicit file ownership.

Do not parallelize dependent steps or multiple writers editing the same files. The main agent owns integration. Subagent workflows use additional model tokens and tools.

## Reasoning effort

- GPT-6.2 Sol: medium for everyday implementation; raise to high for complex feature work and edge cases.
- GPT-6.2 Astra: high for difficult architecture, complex debugging, and deep review.
- GPT-6.1 Terra: medium for visual inspection/computer-use tasks.
- GPT-6 Luna: high for narrowly scoped fast agents when explicitly selected; use it for focused, repeatable work, not architecture.
- Higher reasoning effort increases usage/time. Use the lowest effort that reliably satisfies the acceptance criteria.

## Example delegation prompt

```text
Classify the task using studio/MODEL_ROUTING.md.
Use the smallest set of agents needed.
Have architect inspect and propose a plan first.
After I approve the plan, assign implementer to one branch.
Then have reviewer inspect the diff without editing the implementer's files.
Run automated tests and report exact evidence.
Do not touch production or paid services.
```

## Official references

- Codex custom subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex configuration reference: https://learn.chatgpt.com/docs/config-file/config-reference
- Codex model guide: https://learn.chatgpt.com/docs/models
- Codex project instructions: https://learn.chatgpt.com/docs/agent-configuration/agents-md
