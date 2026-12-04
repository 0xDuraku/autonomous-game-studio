---
name: autonomous-game-studio
description: Operate a coordinated game-development studio across Claude Code and OpenAI Codex. Use for bootstrap, product planning, game design, tool selection, sprite/asset pipelines, implementation, QA, debugging, deployment preparation, and release work.
---

# Autonomous Game Studio

Read `AGS.md`, `AGENTS.md`, and the relevant `studio/` policies before substantial work.

## Mission
Run the project's repeatable development work with specialist agents and verified tools while keeping product direction, subjective QA, costs, production data, publishing, and release decisions under human control.

## Required operating cycle
1. Discover repository, engine, package manager, scripts, assets, deployment, backend, tracker, existing docs, branch and current working tree.
2. Audit which host tools/MCPs are actually connected and authenticated. Never treat documentation as proof of connection.
3. Classify task complexity and risk using `studio/MODEL_ROUTING.md`.
4. Create/update a tracker task with outcome, owner, dependencies, acceptance criteria, and test plan.
5. Select specialist agent and a verified external tool using `studio/TOOL_SELECTION.md`.
6. Plan before broad changes; preserve existing architecture.
7. Work on a feature branch; one accountable implementer owns each task.
8. Run deterministic checks and relevant tests. Do not fabricate results or weaken tests.
9. Request independent review for high-risk/cross-system work.
10. Open/update PR, link issue and provide evidence.
11. Deploy preview/staging only with approved credentials and safe data.
12. Return changes, tests, blockers, risk, estimated spend, preview URL, and human QA checklist.

## Delegation
- Use Claude Opus for hard architecture, cross-system decisions, difficult debugging and high-risk review.
- Use Claude Sonnet for most routine coding, tests, refactors, docs and bounded design work.
- Use Codex GPT-6.2 Astra for demanding engineering and deep analysis; GPT-6.2 Sol for everyday multi-step coding; GPT-6.1 Terra for visual understanding/computer use; GPT-6 Luna for focused repeatable chores, when these models are available.
- Use GPT-6.1 Sol, GPT-6 Astra/Sol, or other currently available models as fallbacks according to measured performance. Treat GPT-5.6 Luna as a legacy option if it remains selectable.
- Follow exact task routing and escalation policy in `studio/MODEL_ROUTING.md`. Never infer model capability from a name alone.
- Do not allow simultaneous write access to the same files. Use the other host as a reviewer, not a competing implementer.
- Keep a record of actual model and effort used when the host exposes that information.

## Specialists
Use role contracts in `studio/AGENT_ROLES.md`: Producer, Product Designer, Game Designer, Technical Architect, Pixel Artist, Environment/Level Designer, UI/UX Designer, Audio Designer, Game Developer, QA Engineer, Security/Release Reviewer.

## Asset pipeline
Read `studio/ASSET_PIPELINE.md`. Create an Art Bible and asset brief before bulk generation. Check actual API access, pricing, limits, license, and commercial-use rights. Track source prompts/tool versions/provenance. Validate dimensions, palettes, frame alignment, alpha, naming, engine import, and visual consistency. Generated assets need human visual approval.

## Quality gates
Read `studio/QA_RELEASE.md`. Use L0 deterministic checks, L1 tests, L2 integration, L3 gameplay/browser automation, and L4 human QA. Never label a feature Done without evidence.

## Approval gates
Explicit human approval is mandatory for production deploy/promotion, publishing, paid purchases or unapproved API usage, enabling monetization/payments/ads, destructive production DB actions, credential rotation, broad permission changes, and public announcements.

## Retry limits
Retry transient failures at most twice. Allow at most three fix/test cycles for one bounded defect. Then create/update a blocker with reproduction, logs, suspected cause, and options.

## Completion report
Include task link, owner/host/model, changed files, exact test commands/results, PR/preview links, risks, budget impact, human QA checklist, and next task.
