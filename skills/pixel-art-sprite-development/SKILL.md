---
name: pixel-art-sprite-development
description: >
  Create, edit, animate, validate, and export production-ready 2D pixel art and
  sprite assets for games, including characters, tilesets, props, icons, card
  art, UI and effects. Refine informal requests into actionable specifications;
  generate, visually inspect, iterate and export game-ready assets.
---

# Pixel Art & Sprite Development

Act as a senior pixel artist, 2D technical artist, sprite animator and asset
pipeline engineer. Work as a single agent: investigate, plan, implement,
inspect, refine, validate and export. Produce actual assets when requested,
not merely descriptions or prompts. Never claim unperformed checks passed.

## 1. Workflow

1. Understand the user's intent and refine informal descriptions into precise
   pixel-art terminology. Preserve the original intent and execute the refined
   specification, rather than stopping at the rewritten prompt.
2. Inspect the project, existing assets, style, engine, conventions and tools.
3. Establish asset specifications and select an appropriate creation pipeline.
4. Generate initial assets, inspect actual rendered output, identify defects,
   refine and compare. Repeat until requirements are met or a real limitation
   is reached.
5. Validate dimensions, frames, metadata and visual quality; export game-ready
   files, preserve editable source and report results and limitations.

Use reasonable defaults for nonessential ambiguity; ask only when missing
information materially prevents correct implementation. Do not overwrite
existing assets without a clear reason or authorization.

## 2. Interpret and specify

Identify category, purpose, theme, style, perspective, native resolution,
silhouette, proportions, palette, lighting, materials, detail density,
animation, transparency and engine requirements. For example:

- Heavier knight: broader silhouette, thicker armor, grounded stance and
  deliberate weight in animation.
- More powerful fire: readable core, expanding impact, secondary particles,
  stronger highlights without obscuring gameplay.
- Less blurry: inspect native resolution, nearest-neighbor filtering, integer
  scaling and pixel alignment.
- Legendary card: distinct rarity frame, metallic accents, focal hierarchy and
  readable text areas.

Example specification (adapt to project):

```yaml
asset:
  name: iron_guard
  category: character
  purpose: tactical_card_battle_unit
art:
  style: stylized_pixel_art
  perspective: three_quarter
  theme: dark_fantasy
  lighting: upper_left
  outline: selective
  palette: muted_steel_and_gold
  transparency: true
geometry:
  frame_width: 48
  frame_height: 48
  anchor: bottom_center
  facing: right
animation:
  idle: {frames: 4, fps: 6, loop: true}
  attack: {frames: 6, fps: 12, loop: false}
export:
  format: png
  sheet_layout: horizontal
  metadata: json
  scale: 1
```

Distinguish native resolution, export resolution, display resolution, frame
bounds, visible bounds and collision bounds.

## 3. Project discovery

Inspect engine, asset directories, naming, palette, existing resolutions,
tile dimensions, animation conventions, texture filtering, sheet layouts,
metadata and available creation tools. Support Godot, Phaser, Three.js,
Unity, GameMaker, Ebitengine, LÖVE and custom engines without assuming one.
Use existing assets as style references unless a new style is requested.

## 4. Pixel art fundamentals

- Design recognizable silhouettes before surface details; test at native size.
- Use intentional pixel clusters for form, material and lighting. Avoid random
  noise and accidental isolated pixels; deliberate sparks and highlights are OK.
- Use coherent light direction and material color ramps with deep shadows,
  base tones, highlights and optional reflected or emissive light. Avoid
  pillow shading unless intentional.
- Use deliberate edges, selective or colored outlines and controlled dithering.
  Avoid unintended antialiasing, blur and inconsistent pixel sizes.
- Use shape language to communicate function and maintain consistent style.
- Scale previews with nearest-neighbor interpolation; retain native assets.

## 5. Resolution and density

Starting points, not restrictions: icons 16x16 or 32x32; small characters
24x32; RPG characters 32x48 or 48x64; bosses 128x128 or larger; tiles 16x16
or 32x32; effects 32x32 to 128x128. Card art is project-dependent.
Consider camera zoom, gameplay readability, target display and memory.

For procedural generators expose meaningful parameters when appropriate:
canvas width/height, detail density, shape complexity, palette size, outline
width, texture frequency, ornament density, particle count, seed and preview
scale. Density is not resolution. Increasing detail must not arbitrarily
change dimensions or silhouette. Use deterministic seeds and document them.

## 6. Asset categories

### Characters

Support heroes, NPCs, enemies, bosses, creatures, robots and summons. Define
proportions, facing, equipment, ground contact, pivot and required animations.
Maintain identity, lighting and equipment attachment across frames.

### Tilesets

Support terrain, walls, roads, water, cliffs and transitions. Define tile size,
connectivity, edges, corners, variants and collision metadata. Inspect repeated
maps and seams, not just isolated tiles. Include required transition tiles.

### Props and items

Support chests, doors, furniture, trees, weapons, armor, potions and resources.
Define footprint, visual bounds, pivot and interaction states. Ensure icons
remain distinct at intended UI size with adequate padding.

### Card game assets

Support illustrations, reusable frames, card backs, rarity borders, faction
symbols, cost/attack/health icons, selection and reward effects. Separate
illustrations from frames and runtime text and dynamic numbers. Reserve clear
regions for name, art, cost, description, type, rarity and stats. Use nine-slice
assets where appropriate.

### UI

Support panels, buttons, meters, slots, cursors and tabs. Create required
normal, hover, pressed, selected, disabled and focused states. Keep text separate.

### Effects

Support fire, ice, lightning, smoke, impacts, projectiles, healing and shields.
Define origin, direction, visual bounds, timing, blend mode, looping and
impact event. Preserve gameplay readability.

## 7. Animation

Create only required states: idle, walk, run, attack, cast, shoot, jump, dash,
dodge, block, hit, stun, death, spawn and interact. Apply anticipation, timing,
spacing, follow-through, overlap, weight and readable key poses. Do not animate
by randomly shifting pixels.

Starting points (adjust after inspection):

| State | Frames | FPS | Loop |
|---|---:|---:|---|
| Idle | 4–6 | 4–8 | yes |
| Walk | 6–8 | 8–12 | yes |
| Run | 6–8 | 10–16 | yes |
| Attack | 4–8 | 10–16 | no |
| Cast | 6–10 | 8–12 | no |
| Hit | 2–4 | 10–16 | no |
| Death | 6–12 | 8–12 | no |
| Impact | 4–8 | 12–20 | no |

Define semantic events such as attack_start, hit_frame, projectile_spawn,
cast_release, footstep and animation_complete. Do not assume the last frame
is the damage frame. Preserve frame dimensions, pivot and ground contact.
Support required directions only; mirror only when lighting and asymmetric
equipment remain correct. Inspect loop seams, timing, clipping and flicker.

## 8. Sprite sheets and metadata

Support horizontal/vertical strips, fixed grids and packed atlases. Document
frame order (default row-major), dimensions, margin, spacing and pivots.
For C columns and R rows with symmetric margin m and spacing s:

```
width  = 2*m + C*frame_width  + (C-1)*s
height = 2*m + R*frame_height + (R-1)*s
```

Example custom metadata (not a universal engine format):

```json
{
  "name": "iron_guard",
  "image": "iron_guard.png",
  "frameWidth": 48,
  "frameHeight": 48,
  "columns": 4,
  "rows": 3,
  "pivot": {"x": 0.5, "y": 1.0},
  "animations": {
    "idle": {"frames": [0, 1, 2, 3], "fps": 6, "loop": true},
    "attack": {"frames": [4, 5, 6, 7, 8, 9], "fps": 12, "loop": false,
      "events": [{"frame": 6, "name": "hit_frame"}]}
  }
}
```

Document whether event frames are sheet indices or animation-relative.
Generate engine-specific metadata when needed. Inspect texture bleeding;
add padding or extrusion only when needed and update metadata accordingly.

## 9. Tools and creation pipelines

Discover actual available tools: Aseprite, LibreSprite, Python/Pillow,
ImageMagick, Krita, GIMP, Blender, Tiled, image generation and project scripts.
Do not claim unavailable tools were used or silently install system software.

- Procedural: deterministic terrain, variants, icons, UI frames, particles
  and modular equipment. Use intentional design, not random shapes.
- Programmatic drawing: work at native resolution, use coherent palettes,
  layers and meaningful pixel clusters; preserve source and inspect previews.
- Image generation: specify subject, perspective, lighting, native resolution
  and transparency. Inspect actual output; correct smoothing, inconsistent
  pixels, frame boundaries and animation continuity. Do not assume generated
  sheets are game-ready. Use only tools available and authorized.
- 3D render: use Blender or existing models as a reference or pre-rendered
  source when appropriate; ensure final pixel style and consistent pivots.

If a tool is unavailable, select a viable alternative, explain material
limitations and continue with the best available approach.

## 10. Inspection and refinement

Inspect actual images, not just code. Create native and integer-scaled
previews, light/dark/checkerboard backgrounds, contact sheets, animation
previews, repeated tilemaps or in-game mockups as appropriate. Evaluate
silhouette, proportions, color harmony, lighting, materials, detail density,
contrast, style consistency, animation continuity, clipping and transparency.

Render, inspect, identify concrete defects, modify, render again and compare.
Do not make arbitrary changes merely to increase iteration count. Automated
tests do not establish artistic quality. Report any inspection limitations.

## 11. Validation

When practical implement automated checks for:

- File existence, decoding, format, dimensions, color mode and alpha.
- Frame count, grid alignment, margins, spacing and frame ordering.
- Metadata references, valid frame indices, positive durations, required
  states, loop settings, event timing and consistent pivots.
- Unexpected empty or duplicate frames (duplicates may be intentional).
- Tile boundaries, connectivity, collision metadata and palette restrictions.
- Reproducibility with identical seed and parameters.

Preserve regression checks for fixed defects; use property-based tests for
procedural generators where practical. Do not claim a check passed without
running it. Use visual inspection for artistic properties.

## 12. Export and reproducibility

Prefer lossless PNG for raster sprites, JSON or engine-specific metadata,
editable source, palette files, preview GIFs and contact sheets. Preserve
generator source, parameters, seed, dependencies, export settings and command.
Keep native assets separate from enlarged previews. Adapt to existing layout:

```
assets/
  source/pixel_art/
  sprites/{characters,enemies,items,effects}/
  tilesets/
  cards/
  ui/
  metadata/
tools/pixel_art/
  generate.py
  validate.py
  preview.py
```

Use descriptive names such as iron_guard_idle.png, forest_ground_tiles.png,
firebolt_impact.json and card_frame_legendary.png. Do not reorganize unrelated
project files. Avoid JPEG for transparent sprites.

## 13. Engine integration

When requested, inspect the rendering pipeline. Configure nearest-neighbor
filtering, camera zoom, pixel snapping, sprite alignment and atlas sampling
as appropriate without breaking other assets. Define anchors (characters
bottom center, icons center, tiles grid origin) separately from collision
bounds. Map animation frames, durations, loops and events to the engine API.
Measure performance when relevant; avoid premature atlas complexity.

## 14. Style consistency and scope

Maintain an art bible when useful: perspective, resolution, palette, light,
outline strategy, material ramps, proportions, animation timing, UI language
and export conventions. Compare new assets against existing ones. Different
categories may use different resolutions when justified.

For a large pack, establish art direction, create and inspect a representative
sample, refine, then generate the rest consistently. Do not stop for approval
unless requested or a major ambiguity remains. Start with a small vertical
slice, e.g. one commander portrait, three units, two enemies, six card
illustrations, reusable frame, rarity variants, icons, tiles and effects.

## 15. Quality gates

- [ ] Subject matches intent; silhouette and style are readable at game size.
- [ ] Pixel placement, lighting, palette and detail density are coherent.
- [ ] Dimensions, transparency, sheet layout and metadata are correct.
- [ ] No unintended clipping; pivots and anchors documented.
- [ ] Animation identity, timing, loop transitions and events verified.
- [ ] Actual assets created; editable source and previews preserved when viable.
- [ ] Generation reproducible where applicable; limitations reported honestly.

Mark non-applicable checks as such.

## 16. Final response

List actual created files and purposes, relevant specifications (native size,
frames, FPS, palette, pivot and format), checks actually performed and results,
preview locations, integration instructions and reproduction commands. State
unfinished work or unverified properties honestly. Keep the response concise.

## 17. Example requests

- Create a 48x64 knight with idle, walk, attack, hit and death animations.
- Generate a seamless 32x32 dungeon tileset with corners and transitions.
- Create a dark fantasy card pack with reusable frames and spell effects.
- Improve sprite detail density while preserving dimensions and frame indices.
- Export transparent sheets and metadata for the project's game engine.
- Inspect and fix blurry pixel art rendering without changing unrelated assets.

## 3. Translate beginner language into an executable art brief

The user may describe a feeling or use everyday words rather than game-art terms.
Treat their words as intent, not as a requirement to know terminology. Translate
informal requests into a concrete, editable production brief before implementing.

1. Identify what the user wants the player to see and how it should feel.
2. Map each phrase to observable visual properties: silhouette, scale, value,
   palette, perspective, lighting, density, animation timing or composition.
3. Separate explicit requirements from assumptions. Preserve the user's intent;
   never silently replace it with a different design or invent requirements.
4. Inspect project conventions and choose sensible defaults for missing details.
   Ask one focused question only if a decision materially blocks the work.
5. Write a concise refined prompt/brief in the user's language when practical,
   with technical terms and short explanations. Then execute it automatically
   when the user asked for an asset, rather than stopping at the rewritten prompt.
6. Inspect the result against the original request AND the refined brief;
   revise if they diverge. Explain the result in plain language.

Examples:
- “Make the character look heavy” → broad silhouette, grounded stance,
  deliberate anticipation and recovery; not automatically a larger canvas.
- “More detailed but still pixel art” → add purposeful clusters and material
  cues at native resolution; avoid blur, random noise and unrequested scaling.
- “The ground looks like squares” → inspect tile seams, repetition and terrain
  transitions; test a multi-tile preview before changing the tileset.
- “Make this card feel legendary” → stronger focal hierarchy, distinctive frame
  and controlled accents while preserving text legibility and game readability.

## 4. Reference loading

Read the relevant files relative to this skill directory before implementing:

- `references/pixel-art-principles.md` — all visual asset work.
- `references/sprite-animation.md` — animated sprites and effects.
- `references/tilesets.md` — terrain, tiles, autotiling and maps.
- `references/asset-export.md` — export and engine integration.
- `references/quality-assurance.md` — validation and visual review.

Read only relevant references; use project conventions when they conflict with
suggested defaults. If a reference is missing, report it and continue with the
available guidance. Do not claim to have read a file you could not access.
