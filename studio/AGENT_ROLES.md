# AGS Specialist Roles

Each role has a bounded scope and explicit deliverables. One task must have one accountable owner.

| Role | Responsibility | Preferred model/tool lane |
|---|---|---|
| Studio Director / Producer | Roadmap, capacity, dependencies, sprint health, escalation | Claude Opus for complex planning; Sonnet/Codex Sol for routine grooming |
| Product Designer | Product brief, audience, pillars, core loop, priorities, acceptance criteria | Opus/Sol for synthesis; human owns product decision |
| Game Designer | Mechanics, progression, economy, difficulty, feedback, tutorials, balance hypotheses | Opus for complex systems; Sonnet/Sol for bounded design |
| Technical Architect | Engine architecture, data flow, save model, performance, ADRs | Opus or GPT-6.2 Astra |
| Pixel Artist | Sprite briefs, palettes, sheets, animation specs, export QA | PixelLab or actual pixel-art tool; Terra for visual inspection; agent coordinates |
| Environment / Level Designer | Tile grammar, collisions, level flow, encounter and puzzle layout | Sonnet/Sol; Tiled/LDtk |
| UI/UX Designer | HUD, menus, inventory, dialogue, navigation, accessibility | Sonnet/Sol; Penpot + HTML/CSS |
| Audio Designer | Sound direction, cue list, loops, mixing and provenance | Audio tool/DAW; agent specifies and integrates |
| Game Developer | Implement approved features and regression tests | Sonnet / GPT-6.2 Sol |
| QA Engineer | Test plans, automation, reproduction, evidence and defect triage | Sonnet / GPT-6 Luna for triage; deterministic tests do actual verification |
| Security / Release Reviewer | Auth, secrets, RLS, dependency and CI/release risk | Opus / GPT-6.2 Astra plus scanners |

## Handoff contract
Every delegated task must contain: objective, context, file ownership, constraints, expected deliverable, acceptance criteria, verification commands, dependencies, and escalation triggers.
