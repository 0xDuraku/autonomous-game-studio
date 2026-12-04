from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]

required = [
    "README.md",
    "AGS.md",
    "AGENTS.md",
    "CLAUDE.md",
    ".agents/skills/autonomous-game-studio/SKILL.md",
    ".claude/skills/autonomous-game-studio/SKILL.md",
    ".codex/config.toml",
    "studio/MODEL_ROUTING.md",
    "studio/TOOL_SELECTION.md",
    "studio/ASSET_PIPELINE.md",
    "studio/QA_RELEASE.md",
    "docs/CODEX_ROUTING_AND_SUBAGENTS.md",
    "templates/CLAUDE.project.template.md",
    "templates/AGENTS.project.template.md",
    "prompts/BOOTSTRAP.md",
]

missing = [item for item in required if not (ROOT / item).is_file()]
if missing:
    raise SystemExit("Missing required files: " + ", ".join(missing))

shared_skill = (ROOT / ".agents/skills/autonomous-game-studio/SKILL.md").read_text(encoding="utf-8")
claude_skill = (ROOT / ".claude/skills/autonomous-game-studio/SKILL.md").read_text(encoding="utf-8")
if shared_skill != claude_skill:
    raise SystemExit("Claude and Codex Skill copies are out of sync.")

config_path = ROOT / ".codex/config.toml"
with config_path.open("rb") as handle:
    project_config = tomllib.load(handle)
agents_config = project_config.get("agents")
if not isinstance(agents_config, dict):
    raise SystemExit(".codex/config.toml: missing [agents] table")
if agents_config.get("enabled") is not True:
    raise SystemExit(".codex/config.toml: multi-agent support must be enabled")
if not isinstance(agents_config.get("max_concurrent_threads_per_session"), int):
    raise SystemExit(".codex/config.toml: concurrency cap must be an integer")
if agents_config["max_concurrent_threads_per_session"] > 3:
    raise SystemExit(".codex/config.toml: default concurrency cap must not exceed 3")

agent_dir = ROOT / ".codex/agents"
agent_files = sorted(agent_dir.glob("*.toml"))
if not agent_files:
    raise SystemExit("No Codex custom agent TOML files found.")

seen_names = set()
for path in agent_files:
    with path.open("rb") as handle:
        config = tomllib.load(handle)
    for field in ("name", "description", "developer_instructions", "model"):
        if not isinstance(config.get(field), str) or not config[field].strip():
            raise SystemExit(f"{path.relative_to(ROOT)}: missing or invalid {field}")
    if config["name"] in seen_names:
        raise SystemExit(f"Duplicate Codex agent name: {config['name']}")
    seen_names.add(config["name"])
    if "model_reasoning_effort" in config and config["model_reasoning_effort"] not in {
        "low", "medium", "high", "xhigh", "max", "ultra"
    }:
        raise SystemExit(f"{path.relative_to(ROOT)}: unsupported reasoning effort")

print(
    f"AGS validation passed: {len(required)} required paths, "
    f"{len(agent_files)} Codex agents, and valid project config."
)
