# QA and Release Gates

## L0 — Deterministic checks
Format, lint, typecheck, build, asset manifest/dimension checks, dependency audit, migration diff. No LLM needed.

## L1 — Unit tests
Game rules, damage, inventory, progression, economy, deterministic randomness, save/load, serialization, edge cases.

## L2 — Integration tests
Backend functions, auth/authorization, Supabase RLS, data validation, storage and realtime, migrations against staging.

## L3 — Gameplay/browser automation
Use Playwright or engine-native harness for boot, loading, menu-to-gameplay, core loop, keyboard/mouse/touch, save/load, reconnect, responsive viewports, console/network errors, and screenshots/traces/videos for failures.

## L4 — Human QA
Human judges fun, feel, control response, readability, art coherence, animation, pacing, difficulty, narrative tone, accessibility, comfort, and device-specific experience.

## Gates
- Preview/staging deploy only with approved scoped credentials and safe data.
- Production promotion and publishing require explicit human approval.
- Monetization, payments, ads, purchases and marketplace submissions require explicit approval.
- Verify rollback, backup and restore before production release.
- Do not call release-ready while critical/high issues remain unresolved.

Never delete or weaken tests to obtain green CI. Retry transient failures at most twice and allow three fix/test cycles per bounded defect before escalating with evidence.
