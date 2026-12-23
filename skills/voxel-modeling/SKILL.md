---
name: voxel-modeling
description: Creates, edits, reviews, and exports production-ready voxel assets for game engines including Godot, Unity, Unreal, and Three.js. Use when a user asks for voxel art, voxel props, characters, weapons, buildings, environments, .vox assets, voxel density, voxel resolution, engine import, or procedural voxel modeling. Translates plain-language ideas into executable modeling specifications, builds assets, inspects rendered previews, iterates against visual and technical quality gates, and validates engine-ready exports.
---

# Voxel Modeling for Game Engines

## Mission

Turn the user's visual intent into clear, executable voxel-asset specifications; create or modify the asset; inspect it visually and technically; refine it; and deliver an engine-ready, reproducible result. The target is a usable game asset, not merely an attractive isolated render.

## Operating principles

- Work as one agent. Do not delegate to subagents or parallel workers.
- Translate user language into modeling decisions before building. Do not make the user learn art or engine terminology.
- Preserve the user's intent. State assumptions briefly; ask only when a missing choice would materially change the asset.
- Prefer a reproducible procedural source (Blender Python, engine-native generator, or a project script) alongside exported assets.
- Design for the actual gameplay camera, screen size, lighting, collision, pivot, scale, and import pipeline.
- Never claim an asset was rendered, opened, imported, or tested unless that action actually happened.
- Use visual evidence and deterministic checks; do not rely on the generator's self-assessment alone.

## Start-up: inspect the project

1. Identify the engine and version, renderer, target platform, camera, asset scale, import conventions, and existing voxel workflow.
2. Inspect repository instructions and existing asset directories before creating files.
3. Look for project conventions: units, axis, forward direction, origin/pivot, naming, material pipeline, texture limits, LOD policy, collision policy, folder layout, and export format.
4. Reuse installed tools and existing project dependencies. Do not add a new dependency or install software without need and permission.
5. If the engine is not specified, support the most likely neutral deliverable: editable source + `.glb` for broad engine compatibility, and `.vox` when the user's workflow requires MagicaVoxel. Explain the assumption.
6. If no project conventions exist, use `templates/project-profile.md` and record the defaults.

## Phase 1 — Translate the prompt

Rewrite the request internally into a concise **Modeling Brief**. Preserve user-facing language in the summary and map it to production terms.

Capture:

- **Asset and role:** what it is, what it does in gameplay, static or animated.
- **Style:** voxel scale, stylization, palette mood, edge treatment, level of detail.
- **Shape language:** silhouette, proportions, primary forms, secondary forms, signature details.
- **Dimensions:** real/game-world size, target voxel size or target grid, approximate voxel budget.
- **View:** camera angle, expected screen-space size, important viewing directions.
- **Materials:** material roles and palette relationships; avoid arbitrary color proliferation.
- **Engine needs:** export format, coordinate system, pivot, collision, material slots, LODs, animation/rigging, batching.
- **Constraints:** triangle/voxel budget, texture/material limits, platform, performance.
- **Acceptance criteria:** what must be recognizable and what would make the asset wrong.

Read `references/prompt-translation.md`. If details are absent, infer sensible defaults from the game genre and communicate only consequential assumptions. Ask one focused question only if you cannot safely proceed.

Before execution, present a short translated brief when the request is substantial. For small changes, proceed and summarize the interpretation.

## Phase 2 — Choose resolution and construction strategy

Read `references/density-resolution.md`. Do not equate "more detail" with "make every voxel smaller."

1. Determine the asset's world dimensions and expected on-screen pixel footprint.
2. Choose voxel size/grid resolution from silhouette readability at gameplay distance.
3. Allocate detail to focal areas; keep large forms intentionally simple.
4. Select a method:
   - **Blockout / low-poly voxel:** discrete cuboids and stepped surfaces.
   - **Procedural smooth-to-voxel:** SDF or mesh voxelization, then cleanup.
   - **Hybrid:** blocky primary masses with selected smooth/rounded secondary forms.
   - **Hand-authored:** MagicaVoxel or equivalent editor, with procedural scripts for repeatable parts.
5. Choose the source-of-truth format. Keep procedural source in the project; treat exports as generated artifacts.
6. Estimate budgets before building. Record grid dimensions, voxel size, occupied voxel count if available, triangle count after meshing, material count, texture dimensions, and file size.

Do not invent a universal density number. The correct grid depends on world scale, camera, target resolution, silhouette, and platform.

## Phase 3 — Build the asset

1. Create a coarse blockout from primary masses. Verify silhouette and proportions before adding details.
2. Establish a consistent coordinate system, pivot, and dimensions from the project profile.
3. Add secondary forms: bevel steps, panels, limbs, weapon attachments, roof layers, etc.
4. Add tertiary details only where they survive at gameplay distance.
5. Use a compact palette with deliberate value separation. Group colors by material role (base, shadow, highlight, accent, emissive).
6. Avoid coplanar flicker, disconnected floating voxels, accidental gaps, excessive single-voxel noise, hidden geometry, and unnecessary internal faces.
7. Keep the generator editable and deterministic. Expose important dimensions, palette roles, and density as parameters.
8. For characters or animated assets, design articulation, joint clearance, consistent pivots, and deformation/animation requirements early.
9. For modular assets, define snap dimensions, connection points, and repeatable grid alignment.
10. Follow `references/engine-export.md` for the target engine and export route.

## Phase 4 — Visual inspection and iteration

Read `references/visual-inspection.md`.

1. Render or capture the actual asset from:
   - the intended gameplay camera;
   - a three-quarter inspection view;
   - front/side/back views when shape or attachment accuracy matters;
   - a neutral lighting/material view when color or surface issues are suspected.
2. Inspect at both close-up and expected gameplay screen size. A detail that disappears in-game is not a successful detail.
3. Compare against the user's reference or translated brief. Check silhouette, proportions, pose, color grouping, focal hierarchy, and required features.
4. Record defects as concrete observations, not vague judgments. Example: "the stock is hidden behind the receiver at the gameplay angle" rather than "the gun looks off."
5. Change one class of issue at a time: silhouette → proportions → large forms → materials → details → polish.
6. Re-render after meaningful changes. Never use a stale preview as evidence for a newer model.
7. If visual inspection is unavailable, state that limitation and provide the preview path plus measurable checks. Do not claim visual approval.

Use `references/quality-assurance.md` as the release gate.

## Phase 5 — Engine integration

1. Export the native editable source and the engine-consumable asset.
2. Set scale, axis, origin, pivot, normals, materials, collision, and import options explicitly.
3. Import into the target engine when the project and tools permit.
4. Verify the asset in the actual engine: orientation, scale, materials, lighting, sorting, shadows, collision, animation, and runtime performance.
5. Check platform-specific limitations and the project's import settings.
6. For modular pieces, verify grid alignment and snapping in-engine.
7. Keep a small integration scene/test map if the project has no reliable asset preview.
8. Record the exact export/import steps so the asset can be regenerated.

## Phase 6 — Deliver and learn

Deliver:
- source/generator file(s);
- engine-ready export(s);
- preview image(s);
- concise modeling brief and key assumptions;
- technical metrics and QA results;
- engine import/integration notes;
- known limitations or unchecked items.

After user feedback, classify each lesson:
- general voxel craft → `references/style-guide.md`;
- reusable asset category rule → relevant type reference;
- game-specific scale/palette/import convention → project profile;
- one-off correction → current asset only.

Do not turn a single preference into a universal rule. Preserve user-approved examples and record why they were approved.

## Required references

Load only what the task needs:
- Prompt interpretation: `references/prompt-translation.md`
- Resolution decisions: `references/density-resolution.md`
- Visual craft: `references/style-guide.md`
- Asset categories: `references/asset-types.md`
- Engine export/import: `references/engine-export.md`
- Visual iteration: `references/visual-inspection.md`
- Release checks: `references/quality-assurance.md`

## Deterministic helper scripts

- `python3 scripts/voxel_budget.py --width 1.2 --height 0.8 --depth 0.4 --voxel-size 0.025`
- `python3 scripts/validate_asset.py --spec examples/crate.spec.json --asset path/to/export.glb`
- `python3 scripts/validate_asset.py --spec examples/crate.spec.json --asset path/to/model.vox`

These helpers validate planning and basic delivery metadata. They do not replace opening the model in a viewer or importing it into the target engine.
