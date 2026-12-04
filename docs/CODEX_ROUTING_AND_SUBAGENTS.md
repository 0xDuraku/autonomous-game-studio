# Codex Model Routing and Custom Agents

Codex supports project-level custom agents. AGS uses this feature directly rather than treating Markdown role descriptions as executable configuration.

## Where the configuration lives

- `.codex/config.toml` sets multi-agent defaults and a concurrency cap.
- `.codex/agents/*.toml` defines each project-scoped custom agent.
- Each TOML file must include `name`, `description`, and `developer_instructions`.
- Optional `model` and `model_reasoning_effort` fields set that agent's model and effort.
- Codex reads project-level instructions from `AGENTS.md`.
- The shared Skill is in `.agents/skills/autonomous-game-studio/`.

These are the documented Codex configuration files, not merely example prompts.

## AGS agent assignments

| Agent | Model | Reasoning | Scope |
|---|---|---|---|
| architect | GPT-6.2 Astra | High | Architecture and cross-system decisions |
| implementer | GPT-6.2 Sol | Medium | Feature implementation and fixes |
| reviewer | GPT-6.2 Astra | High | Independent review and complex defects |
| visual-inspector | GPT-6.1 Terra | Medium | Screenshots, sprites, visual QA |
| triage | GPT-6 Luna | Low | Issue/log classification and extraction |
| game-designer | GPT-6.2 Sol | Medium | Mechanics, progression, balancing |
| qa-engineer | GPT-6.2 Sol | Medium | Test strategy and defect reproduction |
| security-reviewer | GPT-6.2 Astra | High | Auth, secrets, RLS, CI and release risk |

A configured model is a default for that agent. An explicit model passed when spawning it can take precedence. The child agent inherits the parent session's permissions, provider, and MCP servers; the TOML cannot grant itself broader permissions.

## In Codex Desktop

1. Open the game repository.
2. Confirm its root `AGENTS.md`, `.codex/config.toml`, and `.codex/agents/` are present.
3. Choose the parent model in the Codex model picker. Recommended default: GPT-6.2 Sol.
4. Ask Codex to delegate independent tasks to named agents, for example: “Use architect to outline the system change, implementer to make the approved change, and reviewer to inspect the final diff.”
5. For high-risk work, use GPT-6.2 Astra as the parent or reviewer.

The custom agent TOMLs select each subagent's model; they do not automatically change the model selected for the parent conversation.

## In Codex CLI

The same project-level agent files are used by supported Codex CLI versions. The selected model can be set with `-m`:

```bash
codex -m gpt-6.2-sol
codex -m gpt-6.2-astra
codex -m gpt-6.1-terra
```

Check the installed Codex version and the current model catalog before scripting model IDs. GPT-6.2 models require a recent Codex CLI; see the official help page.

## Concurrency and efficiency

AGS starts with a maximum of **3 concurrent subagent threads**. Raise this only when tasks are independent and the usage benefit is worth the extra model/tool work.

Good parallel work:
- read-only architecture exploration in separate parts of the codebase;
- independent review areas (security, test gaps, maintainability);
- isolated tasks with explicit file ownership.

Do not parallelize:
- dependent steps;
- multiple writers editing the same files;
- small tasks whose coordination costs more than doing them directly.

## Example delegation prompt

```text
Classify this task using studio/MODEL_ROUTING.md.
Use only the smallest set of agents needed.
Have architect inspect and propose a plan first.
After I approve the plan, assign implementer to one branch.
Then have reviewer inspect the diff without editing the implementer's files.
Run automated tests and report exact evidence.
Do not touch production or paid services.
```

## Official references

- Models: https://learn.chatgpt.com/docs/models
- Codex custom subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex project instructions: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Codex configuration reference: https://learn.chatgpt.com/docs/config-file/config-reference
