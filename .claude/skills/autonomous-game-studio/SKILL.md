---
name: autonomous-game-studio
description: Run a coordinated AI game-development studio with Claude Code and Codex. Use for project bootstrap, game design, architecture, implementation, asset production, testing, and release preparation.
---

# Autonomous Game Studio

Read `AGS.md`, `AGENTS.md`, and relevant files in `studio/` before substantial work.

## Operating cycle
1. Inspect the project, engine, scripts, assets, tests, backend, deployment, tracker, branch, and working tree.
2. Confirm which tools and MCP servers are actually connected and authenticated.
3. Classify complexity and risk using `studio/MODEL_ROUTING.md`.
4. Create/update a task with outcome, owner, dependencies, acceptance criteria, and verification plan.
5. Select specialist agents and verified external tools.
6. Plan before broad changes; preserve the existing architecture.
7. Implement on a feature branch. One task has one accountable writer.
8. Run deterministic checks and relevant tests. Never fabricate results or weaken tests.
9. Request independent review for high-risk and cross-system changes.
10. Open/update a PR and link the task.
11. Deploy preview/staging only with approved scoped credentials and safe data.
12. Report changes, tests, blockers, risks, spend, preview URL, and the human QA checklist.

## Model routing
Follow `studio/MODEL_ROUTING.md`.
- Claude Opus: complex architecture, cross-system reasoning, hard debugging, high-risk reviews.
- Claude Sonnet: default implementation, tests, refactoring, docs, and bounded design work.
- Claude Haiku: small, repeatable, low-risk tasks.
- Codex GPT-6.2 Astra: demanding engineering, architecture, and deep review.
- Codex GPT-6.2 Sol: everyday implementation and multi-step coding.
- Codex GPT-6.1 Sol: repeated/long-running coding when available.
- Codex GPT-6.1 Terra: visual reasoning and computer use.
- Codex GPT-6 Luna: focused, repeatable, high-volume tasks.
Use the lowest-cost model that reliably meets acceptance criteria. Do not infer model capability from its name alone.

## Delegation
- Use the host's actual custom-agent configuration; Claude uses `.claude/agents/*.md`, Codex uses `.codex/agents/*.toml`.
- Do not assume a role file changes the parent model.
- Never allow Claude and Codex to edit the same files concurrently.
- For high-risk work, one host implements and the other independently reviews.

## Assets
Follow `studio/ASSET_PIPELINE.md` and `studio/TOOL_SELECTION.md`. Verify API access, price, rate limits, licensing, and commercial-use rights before using generators. Keep asset provenance. Generated assets need human visual review.

## Quality gates
Follow `studio/QA_RELEASE.md`. Use deterministic tools for formatting, lint, typecheck, builds, asset validation, and tests. Retry transient failures at most twice and allow at most three fix/test cycles before escalating with evidence.

## Human approval
Explicit approval is required for production deployments, publishing, purchases or paid usage beyond the approved budget, monetization activation, destructive production database operations, credential rotation, broad permission changes, and public announcements.

## Completion report
Include the task link, accountable owner, host and actual model, changed files, exact commands and test results, PR/preview links, risks, budget impact, human QA checklist, and next task.
