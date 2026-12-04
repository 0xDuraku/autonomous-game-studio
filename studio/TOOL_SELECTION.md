# Tool Selection Matrix

Treat tools below as candidates. Verify real access, API/CLI support, current price, quotas, terms, and commercial rights before depending on them.

| Work | Candidate tool | Best fit | Fallback / check |
|---|---|---|---|
| Pixel character/object sprite generation | PixelLab (if the account has the required API entitlement) | Pixel sprites, directional poses, animation frames | Pixelorama/manual pixel art; verify API pricing and commercial terms |
| Pixel cleanup and frame editing | Pixelorama; Aseprite if licensed | Palette cleanup, sprite sheet slicing, manual polish | Existing editor or script-based export |
| Tilemap and level authoring | Tiled or LDtk | Tile layers, entities, collision metadata, maps | Existing engine-native map editor |
| UI wireframes and collaboration | Penpot or Figma | Layout flow, component/state review, design tokens | HTML/CSS prototype |
| Complex game UI | HTML/CSS/TypeScript | Menus, forms, inventory, responsive panels | Engine UI system if DOM UI is unsuitable |
| Game-world visuals | Existing engine renderer | Camera, sprites, tilemaps, effects | Never duplicate renderer without architectural need |
| Audio editing | Audacity or licensed DAW | Cleanup, loops, normalization, mixing | Engine-native audio pipeline |
| Audio generation | Approved generation service | Temp concepts or licensed final audio | Commissioned/original audio |
| Testing | Vitest/Jest, Playwright, engine-native harness | Unit, integration, gameplay/browser tests | Manual QA for subjective feel |
| CI | GitHub Actions | Repeatable quality gates | Local scripts for offline dev |
| Hosting/backend | Vercel/Supabase if appropriate | Web preview/hosting and backend services | Keep current services if fit |

## Selection algorithm
1. Define required output format, dimensions, editability, timing, target runtime, and commercial rights.
2. Inspect the existing project pipeline and reuse it.
3. Determine whether the candidate exposes a local application, CLI, API, MCP, or only a website.
4. Verify authentication, plan entitlement, quotas, cost, and current documentation.
5. Verify license, attribution, redistribution, and commercial usage rights.
6. Run one small proof-of-capability before batch work.
7. Evaluate quality against acceptance criteria.
8. Record tool/version, prompts, settings, output paths, source IDs, and license evidence.
9. If unavailable, use an approved fallback or report a blocker. Never invent API availability.

## Pixel-specific constraints
Define logical resolution, pixel scale, grid, palette, perspective, outline/shading rules, frame dimensions, origin/pivot, animation fps and loop before generating assets. Use nearest-neighbor scaling. Import assets into the actual engine and inspect them at gameplay scale. Do not mix inconsistent style or scale.
