# Integrations

Each host must authenticate independently. A GitHub/Linear/Supabase/Vercel connection in ChatGPT does not automatically transfer into Claude or Codex.

## GitHub
Use least-privilege access, feature branches, PRs and protected default branch. Store CI credentials in GitHub Actions secrets/environments. Never commit PATs or private keys.

## Linear
Use Linear as task source of truth when connected. Statuses: Backlog → Ready → In Progress → Review → QA → Done; Blocked with explanation. Each task needs outcome, acceptance criteria, dependency, priority and test plan.

## Supabase
Separate development/staging and production projects. Store migrations in version control. Apply RLS to client-accessible tables. Prefer project-scoped and read-only access for audits. Keep service-role keys server-side only. No routine agents receive destructive production privileges.

## Vercel
Connect repository and configure framework, build command, output directory, environment variables and SPA routing. Use Preview deployments for PRs. Protect Production environment and require human approval before promotion.

## Claude Code MCP examples
Verify current official provider docs before use:
```bash
claude mcp add --transport http linear https://mcp.linear.app/mcp
claude mcp add --transport http vercel https://mcp.vercel.com
claude mcp add --transport http supabase https://mcp.supabase.com/mcp
```
GitHub may use the supported GitHub app/MCP integration. Do not put secrets in tracked `.mcp.json`.

## Codex
Use project `AGENTS.md` and install the shared Skill in `.agents/skills/`. Configure each MCP using the current Codex app/CLI documentation. Codex does not inherit Claude's OAuth session or local tool permissions.

## Automation reality
MCP exposes tools to an active agent; it does not keep Claude or Codex running. Use GitHub Actions, webhooks or a scheduler for event-driven jobs, with their own credentials, cost controls and permission boundaries.
