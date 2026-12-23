# Voxel Modeling Agent Skill — Engine Edition

A reusable agent skill for creating, reviewing, refining, and exporting voxel assets for **Godot, Unity, Unreal Engine, Three.js, and other game engines**.

It is based on the workflow and design of [Festus26/voxel-modeling-agent-skill](https://github.com/Festus26/voxel-modeling-agent-skill), expanded from a MagicaVoxel-centered workflow into an engine-oriented asset pipeline.

## What it does

- Translates casual descriptions into clear modeling briefs and executable specifications.
- Controls voxel density and resolution using world scale, camera distance, screen-space readability, and performance budgets.
- Guides procedural, hybrid, and hand-authored voxel modeling.
- Supports props, weapons, characters, creatures, buildings, vehicles, modular kits, and environments.
- Requires iterative preview rendering and visual inspection.
- Checks geometry, palette, silhouette, pivots, scale, collision, export settings, and engine integration.
- Encourages reproducible source files and clean handoff packages.

## Package contents

```text
voxel-modeling/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── prompt-translation.md
│   ├── density-resolution.md
│   ├── style-guide.md
│   ├── asset-types.md
│   ├── engine-export.md
│   ├── visual-inspection.md
│   └── quality-assurance.md
├── scripts/
│   ├── voxel_budget.py
│   └── validate_asset.py
├── templates/
│   └── project-profile.md
└── examples/
    └── crate.spec.json
```

## Install

Copy the `voxel-modeling` folder into the skills directory used by your agent.

### Pi coding agent / shared agents directory

```bash
mkdir -p ~/.agents/skills
unzip voxel-modeling-engine-skill.zip
cp -r voxel-modeling ~/.agents/skills/
```

If your Pi setup uses a different skill discovery path, use that configured path instead. Restart or reload the agent if it does not discover the new skill automatically.

### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r voxel-modeling ~/.claude/skills/
```

### Project-local installation

```text
your-game/
└── .agents/
    └── skills/
        └── voxel-modeling/
            ├── SKILL.md
            └── ...
```

For agents that do not support automatic skill discovery, add this instruction to the project's agent instructions:

> For voxel asset creation, editing, review, density planning, visual inspection, and engine export, follow `path/to/voxel-modeling/SKILL.md`.

## How to use

You can describe what you want in ordinary language. You do not need to know terms such as bevel, topology, texel density, pivot, or SDF.

### Example: weapon

> Create a voxel SMG for my third-person shooter. It should look chunky and readable from a 3/4 camera, with a compact receiver, short barrel, magazine, stock, iron sights, and a few orange accents. Export it for Godot.

The skill should translate that into a modeling brief, define approximate world dimensions and voxel resolution, build the model, render inspection views, refine the silhouette, and validate the Godot export.

### Example: environment prop

> Make a detailed medieval blacksmith shop for an isometric RPG. Stone base, timber walls, roof, chimney, forge, tools, and a readable entrance. It should fit beside other modular buildings.

### Example: improve an existing asset

> This voxel crate looks too noisy and too small in-game. Keep its overall shape, simplify the surface, make the corners more readable, and check that it snaps to my 1-meter grid.

### Example: reference image

> Recreate the attached image as a voxel asset. Prioritize the silhouette and proportions. Use the image as a visual reference, but make the result suitable for the game's isometric camera.

## Recommended prompt pattern

Use this when you want more control, but it is optional:

```text
Create: [what the asset is]
Used in: [game genre / gameplay purpose]
Engine: [Godot / Unity / Unreal / Three.js]
Camera: [isometric / top-down / side / third-person / first-person]
Style: [chunky / stylized / realistic / cute / dark fantasy]
Must include: [important features]
Must avoid: [undesired features]
Approximate size: [optional]
Reference: [attached image or description]
Deliver: [source + export + previews]
```

If you omit details, the agent should infer reasonable defaults and explain consequential assumptions rather than interrogating you with a long form.

## Density and resolution

Do not choose resolution based on the word "detailed" alone. A good model is one whose important features remain legible at the expected gameplay camera distance.

Run the planning helper:

```bash
python3 scripts/voxel_budget.py \
  --width 1.2 \
  --height 0.8 \
  --depth 0.4 \
  --voxel-size 0.025
```

It reports the approximate grid dimensions and total grid-cell count. This is a planning estimate, not a prediction of final triangle count or memory use.

## Validate a handoff

Create a spec based on `examples/crate.spec.json`, then run:

```bash
python3 scripts/validate_asset.py \
  --spec examples/crate.spec.json \
  --asset build/crate.glb
```

The validator checks required spec fields, file existence, file size, and expected extension. It does not parse every engine format or prove that the asset looks correct. Visual review and an engine import test are still required.

## Engine guidance

- **Godot:** Prefer `.glb` for general 3D assets; use `.vox` through an appropriate importer or convert through a supported toolchain. Verify import scale, materials, collision, and scene ownership.
- **Unity:** `.fbx` and `.glb` are common interchange options depending on pipeline; verify materials, pivots, colliders, and prefab setup.
- **Unreal:** `.fbx` is a common static-mesh interchange path; verify scale, collision, material slots, Nanite/project constraints, and LOD policy.
- **Three.js:** `.glb`/glTF is usually the simplest runtime delivery. Verify material appearance, texture paths, origin, and loader behavior.
- **MagicaVoxel:** `.vox` is useful as an editable voxel source. It is not automatically a complete engine asset pipeline.

Actual importer support depends on engine version, plugins, and project configuration. Inspect the target project rather than assuming.

## Important limitations

This skill is a set of instructions, references, and lightweight validation helpers. It does not include a complete 3D modeling engine, a renderer, or engine SDKs. The agent must use available tools such as Blender Python, MagicaVoxel, engine APIs, or project-specific scripts to create and inspect geometry. It must not claim an import or render test that it did not run.

## Source and attribution

The workflow is adapted from the public [Festus26/voxel-modeling-agent-skill](https://github.com/Festus26/voxel-modeling-agent-skill), which describes code-generated `.vox` models, procedural primitives and recipes, preview rendering, style checks, reference tracing, and feedback-driven refinement. This edition changes the primary target to game-engine delivery and adds prompt translation, explicit density planning, camera-aware iteration, and engine integration QA.

The upstream repository identifies its license as MIT. This package includes an MIT license notice for this adaptation; consult the upstream repository for its original license and attribution details.
