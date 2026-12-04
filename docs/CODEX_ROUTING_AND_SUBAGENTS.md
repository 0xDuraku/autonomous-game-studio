# Codex Model Routing and Subagents

This document separates three things that are easy to confuse: the Codex desktop model picker, Codex CLI model selection, and programmatic multi-agent orchestration via OpenAI's Agents/Responses APIs.

## Model routing by work

| Model | Assign to | Do not waste it on |
|---|---|---|
| GPT-6.2 Astra | Difficult engineering, cross-service bugs, complex architecture, migration/security review | Trivial edits |
| GPT-6.2 Sol | Default everyday coding, feature implementation, test-driven bug fixes, multi-step repository work | Simple extraction if Luna is available |
| GPT-6.1 Sol | Repeated/long-running coding and work across apps/docs when availability and measured cost-quality are favorable | High-risk security decisions without review |
| GPT-6.1 Terra | Screenshots, visual understanding, computer-use and narrow UI/visual inspection | Large code refactors |
| GPT-6 Astra | Reasoning fallback if current and available | Routine chores |
| GPT-6 Sol | General coding fallback if current and available | Hardest cross-system tasks when Astra is available |
| GPT-6 Luna | Small, high-volume repeatable work: extraction, triage, classification, narrow edits | Architecture and ambiguous feature work |
| GPT-5.6 Luna | Legacy fallback only when still selectable | New default configuration |

For each task choose the lowest-cost option that reliably passes the task's acceptance criteria. OpenAI recommends GPT-6.2 Astra for demanding work, GPT-6.2 Sol for everyday coding, GPT-6.1 Terra for visual reasoning/computer use, and GPT-6 Luna for focused repeatable tasks. GPT-6.1 Sol is positioned for repeated, long-running work with performance close to GPT-6 Astra at lower cost. Exact availability and credit consumption depend on the account, client and workspace.

## In Codex Desktop

- The model picker selection applies to the current Codex interaction/session as provided by the client.
- Use the table above to select the model before assigning a task.
- AGS role files are instructions and routing guidance. They do **not** force the desktop model picker to switch models automatically unless the installed Codex runtime explicitly supports that behavior.
- If a task needs a different model, switch via the model picker or open a separate task/session with the appropriate model. Hand off using the GitHub PR/task, not hidden context.

## In Codex CLI

For recent Codex CLI versions, select a model with `--model` or `-m`. Examples:

```bash
codex --model gpt-6.2-sol
codex --model gpt-6.2-astra
codex --model gpt-6.1-terra
codex --model gpt-6.1-sol
codex --model gpt-6-luna
```

The GPT-6.2 Astra/Sol models require a sufficiently recent Codex CLI version (OpenAI currently documents 0.166.0 or later). Confirm the current minimum version and available IDs in the official docs before automation.

## Multi-agent / subagent use

Use subagents only when the task can be split into independent, bounded workstreams (for example, separate codebase exploration, isolated modules, independent test suites, or a second review). Avoid them for dependent chains, tiny tasks, and shared-file writes. Parallel agents can increase usage.

For the OpenAI Agents API multi-agent runtime:
- Set the root agent's model in the session configuration.
- Request a subagent model explicitly in the root agent's instructions, e.g. use `gpt-6.2-sol` for implementation subagents and `gpt-6.2-astra` for migration/security reviewers.
- Start with a small concurrency cap (2–3) and measure quality, latency and cost.
- Model names in instructions guide routing; they are not a guaranteed allowlist or enforcement mechanism. Use supported project models and validate the actual model in traces.

**Important:** Agents API / Responses API multi-agent configuration is not the same thing as choosing a model in the Codex desktop picker. Do not assume API settings automatically configure desktop sessions. If the current desktop runtime has no per-subagent model controls, route by separate Codex sessions/tasks and explicit handoffs.

## Practical AGS pattern

1. Producer classifies task L0/L1/L2/L3/V using `studio/MODEL_ROUTING.md`.
2. L0 uses deterministic tools only.
3. L1–L2 uses GPT-6.2 Sol or GPT-6.1 Sol, or Claude Sonnet.
4. L3 uses GPT-6.2 Astra or Claude Opus for planning/implementation; the other host performs an independent review.
5. Visual inspection uses GPT-6.1 Terra if selectable; actual sprite generation uses an approved pixel-art tool.
6. The task owner records model, reasoning effort (if visible), exact tests, and cost impact.

## References

- Models: https://learn.chatgpt.com/docs/models
- Model selection: https://developers.openai.com/api/docs/guides/model-selection
- Codex help: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
- Agents API multi-agent: https://developers.openai.com/api/docs/guides/agents-api/multi-agent
- Responses API multi-agent: https://developers.openai.com/api/docs/guides/responses-multi-agent
