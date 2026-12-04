# Asset Production Pipeline

## Art Bible
Record logical resolution, pixel scale/grid, palette, outline/shading, perspective, light direction, character proportions, materials, UI typography/icon rules, animation timing, and accessibility/readability.

## Asset brief
Every request contains asset ID, purpose, type, references and permitted use, dimensions/cell size, frame count/directions/pivot, palette/style constraints, transparency, output format/path, timing/loop behavior, license/provenance requirements and acceptance checklist.

## Pipeline
1. Create written brief and placeholder.
2. Produce one representative sample.
3. Human reviews style and silhouette before batch generation.
4. Lock art direction/specifications.
5. Generate or author in small batches using a verified tool.
6. Validate dimensions, alpha, palette, frame alignment, naming and file format by script.
7. Import into engine and inspect at gameplay scale.
8. Human reviews consistency, readability, movement and animation.
9. Record provenance, editable masters, source prompts, model/tool version and rights evidence.

## Manifest example
```json
{
  "id": "hero_idle_down",
  "path": "public/assets/characters/hero/idle-down.png",
  "source_tool": "tool-and-version",
  "source_job_id": "provider-job-or-manual",
  "prompt_version": "v1",
  "license_reference": "URL-or-local-evidence",
  "dimensions": [128, 32],
  "frame_size": [32, 32],
  "frames": 4,
  "fps": 8,
  "palette": "art-bible-v1",
  "review_status": "pending"
}
```

Generated assets are drafts until checked. Do not assume generator output is exclusive or unrestricted for commercial use. Never use ripped commercial-game assets or unlicensed references.
