from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]

required = [
    "README.md",
    "AGS.md",
    "AGENTS.md",
    "CLAUDE.md",
    "templates/CLAUDE.project.template.md",
    ".agents/skills/autonomous-game-studio/SKILL.md",
    ".claude/skills/autonomous-game-studio/SKILL.md",
    ".codex/config.toml",
    "studio/MODEL_ROUTING.md",
    "studio/TOOL_SELECTION.md",
    "studio/ASSET_PIPELINE.md",
    "studio/QA_RELEASE.md",
    "docs/CODEX_ROUTING_AND_SUBAGENTS.md",
    "prompts/BOOTSTRAP.md",
]

missing = [item for item in required if not (ROOT / item).is_file()]
if missing:
    raise SystemExit("Missing required files: " + ", ".join(missing))

shared_skill = (ROOT / ".agents/skills/autonomous-game-studio/SKILL.md").read_text(encoding="utf-8")
claude_skill = (ROOT / ".claude/skills/autonomous-game-studio/SKILL.md").read_text(encoding="utf-8")
if shared_skill != claude_skill:
    raise SystemExit("Claude and Codex Skill copies are out of sync.")

agent_dir = ROOT / ".codex/agents"
agent_files = sorted(agent_dir.glob("*.toml"))
if not agent_files:
    raise SystemExit("No Codex custom agent TOML files found.")

for path in agent_files:
    with path.open("rb") as handle:
        config = tomllib.load(handle)
    for field in ("name", "description", "developer_instructions", "model"):
        if not isinstance(config.get(field), str) or not config[field].strip():
            raise SystemExit(f"{path.relative_to(ROOT)}: missing or invalid {field}")

print(f"AGS validation passed: {len(required)} required paths and {len(agent_files)} Codex agent configs.")
