# AGS Operating Model

AGS is a reusable studio handbook and skill layer. Claude Code and Codex are separate execution hosts that follow shared project rules, not a single always-running multi-model process.

## System of record
- GitHub: code, branches, PRs, CI and source history.
- Linear: backlog, sprint, owner, status, acceptance criteria and blockers.
- Supabase: application backend state and migrations.
- Vercel: preview/production hosting and deployment state.
- AGS repo: reusable policies, Skills, role contracts and templates.

## Execution pattern
Human sets product intent → Producer breaks work into tasks → specialist agent owns a task → deterministic tools verify → other host independently reviews risky work → PR/preview → human QA → human approval for production release.

## Autonomy limits
An MCP is tool access, not a persistent worker. A desktop session is not always-on. Scheduled or event-triggered execution needs a runner (for example GitHub Actions or a scheduler), secure credentials, budget limits, logs, and stop conditions. Cloud runners do not inherit local desktop OAuth sessions by default.

## Guardrails
No paid usage beyond approved budget, destructive production operations, production deploy, publishing or monetization activation without explicit human approval.
