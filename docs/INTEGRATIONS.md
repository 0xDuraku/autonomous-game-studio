# Integrations

Each coding host must authenticate independently. A GitHub, Linear, Supabase, or Vercel connection in ChatGPT does not automatically transfer to Claude Code or Codex.

## GitHub
Use least-privilege access, feature branches, pull requests, and a protected default branch. Store CI credentials in GitHub Actions secrets/environments. Never commit PATs or private keys.

## Linear
Use Linear as the task source of truth when connected. Suggested statuses: Backlog → Ready → In Progress → Review → QA → Done; use Blocked with an explanation. Each task needs an outcome, acceptance criteria, dependencies, priority, and test plan.

## Supabase
Use separate development/staging and production projects. Keep migrations in version control. Apply RLS to client-accessible tables. Prefer project-scoped and read-only access for audits. Keep service-role keys server-side and out of routine agent permissions.

## Vercel
Connect the game repository and configure its actual framework, build command, output directory, environment variables, and SPA routing. Use Preview deployments for PRs. Protect Production and require human approval before promotion.

## Claude Code MCP examples
Verify current provider docs and authenticate within Claude Code:
```bash
claude mcp add --transport http linear https://mcp.linear.app/mcp
claude mcp add --transport http vercel https://mcp.vercel.com
claude mcp add --transport http supabase https://mcp.supabase.com/mcp
```
Configure GitHub using the supported integration/MCP. Never put tokens in tracked `.mcp.json` files.

## Codex
Configure MCP servers in Codex settings or its supported `config.toml` format. Codex does not inherit Claude's local OAuth session. Follow the provider's current setup guide.

## Automation reality
MCP exposes tools to an active agent; it does not keep Claude or Codex running. Use GitHub Actions, webhooks, or a scheduler for event-driven work, with their own credentials, spending limits, logs, and stop conditions.
