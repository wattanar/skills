# Procedural Voxel Assets

A coding agent skill for designing, implementing, animating, previewing, and optimizing Minecraft-inspired voxel game assets using Three.js.

The skill supports original characters, monsters, vegetation, buildings, interactive objects, and inventory items.

## Installation

Place the skill in your agent's skills directory:

```text
~/.agents/skills/
└── procedural-voxel-assets/
    └── SKILL.md
```

Alternatively, install it within your project if your coding agent supports project-level skills:

```text
.agents/
└── skills/
    └── procedural-voxel-assets/
        └── SKILL.md
```

## Usage

Explicitly reference the skill in your coding agent prompt:

```text
Use the procedural-voxel-assets skill to create a Minecraft-inspired
voxel character using Three.js.
```

The agent should:

1. Inspect the existing project and asset architecture.
2. Define the asset's proportions, palette, geometry, and hierarchy.
3. Implement a reusable procedural asset factory.
4. Add animation and collision metadata when relevant.
5. Create or extend the existing asset preview.
6. Measure rendering performance.
7. Run available tests and build commands.
8. Review and fix implementation issues.

## Prompt Template

Copy and customize this template when creating a new asset.

```markdown
Use the procedural-voxel-assets skill.

## Asset

- Name: <asset name>
- Category: <character | creature | environment | building | object | item>
- Style: Minecraft-inspired voxel
- Theme: <medieval fantasy | sci-fi | nature | etc.>
- Dimensions: <width, height, depth in world units>
- Facing: +Z
- Origin: Bottom center

## Appearance

- <primary silhouette>
- <colors and materials>
- <distinctive features>
- <secondary details>

## Animations

- <animation name>
- <animation name>

## Configuration

- <configurable property>
- <configurable property>

## Performance

- Expected visible instances: <number>
- Optimize draw calls.
- Reuse geometry and materials.

## Verification

- Inspect the existing project first.
- Reuse existing asset infrastructure.
- Implement a reusable factory.
- Include a preview.
- Build, test, and self-review.
```

Omit sections that do not apply. The agent should use reasonable defaults for unspecified details.

## Examples

### 1. Playable Warrior

Create an animated humanoid character for a voxel RPG.

```markdown
Use the procedural-voxel-assets skill.

Create a playable medieval warrior.

## Asset

- Name: Iron Vanguard
- Category: Character
- Height: 2 world units
- Facing: +Z
- Origin: Bottom center

## Appearance

- Broad shoulders
- Iron chest armor
- Red scarf
- Brown leather belt
- Dark trousers
- Heavy boots
- Short brown hair

## Animations

- Idle
- Walk
- Run
- Attack
- Hit
- Death

## Configuration

- Skin color
- Hair color
- Armor color
- Scarf color
- Height

## Requirements

- Use hierarchical joint pivots.
- Use frame-rate-independent animation.
- Provide a reusable TypeScript factory.
- Include an interactive preview.
- Optimize draw calls.
- Build, test, and self-review.
```

### 2. Forest Goblin

Create a reusable enemy with deterministic visual variations.

```markdown
Use the procedural-voxel-assets skill.

Create a forest goblin enemy for my Three.js RPG.

## Appearance

- Height: 1.2 world units
- Oversized head
- Green skin
- Pointed blocky ears
- Yellow eyes
- Brown leather clothing
- Small backpack
- Hunched posture

## Animations

- Idle
- Walk
- Run
- Attack
- Hit
- Death

## Requirements

- Generate 5 deterministic visual variations.
- Expose a seed and color palette.
- Support 100 simultaneously visible enemies.
- Share geometry and materials.
- Measure draw calls and animation update time.
- Include a preview of all variations.
```

### 3. Giant Stone Golem

Create a large boss character with an exaggerated silhouette.

```markdown
Use the procedural-voxel-assets skill.

Create a giant stone golem boss.

## Appearance

- Height: 6 world units
- Massive shoulders
- Oversized stone fists
- Layered rock armor
- Small glowing cyan eyes
- Cyan crystal core in the chest
- Cracks and moss on stone surfaces

## Animations

- Idle
- Heavy walk
- Ground slam
- Hit
- Death

## Requirements

- Use articulated hierarchical groups.
- Give attacks anticipation, impact, and recovery phases.
- Support configurable stone and crystal colors.
- Expose a ground-slam impact point.
- Provide simple collision bounds.
- Include animation controls in the preview.
- Verify animation transitions.
```

### 4. Procedural Oak Tree

Create a deterministic environment asset suitable for large forests.

```markdown
Use the procedural-voxel-assets skill.

Create a procedural voxel oak tree.

## Appearance

- Thick brown trunk
- Visible branches
- Irregular green canopy
- Multiple shades of green
- Small exposed roots

## Configuration

- Seed: 42
- Height: 5
- Canopy radius: 2
- Voxel size: 0.25
- Foliage density: 0.8

## Requirements

- Identical seeds and options must produce identical geometry.
- Support at least 5 visual variations.
- Provide simple collision bounds.
- Optimize for 500 visible trees.
- Use instancing or batching where appropriate.
- Include a forest performance preview.
```

### 5. Interactive Treasure Chest

Create an object with an animated lid and interaction states.

```markdown
Use the procedural-voxel-assets skill.

Create an interactive medieval treasure chest.

## Appearance

- Dark oak wood
- Gold metal bands
- Central lock
- Rounded blocky lid
- Decorative details

## States

- Closed
- Opening
- Open
- Closing

## Requirements

- Place the lid pivot at the rear hinge.
- Use smooth time-based animation.
- Support configurable wood and metal colors.
- Expose a front interaction point.
- Provide simple collision bounds.
- Test all state transitions.
- Do not use external models or textures.
```

### 6. Medieval Cottage

Create a reusable building with procedural variations.

```markdown
Use the procedural-voxel-assets skill.

Create a medieval voxel cottage.

## Appearance

- Stone foundation
- Timber-framed walls
- Warm plaster
- Steep brown roof
- Wooden door
- Two windows
- Stone chimney
- Small flower boxes

## Configuration

- Seed
- Building width
- Building depth
- Roof color
- Wall color
- Foundation color

## Requirements

- Use reusable procedural geometry.
- Animate the door using a hinge pivot.
- Provide collision bounds for the structure.
- Expose the entrance position.
- Optimize for repeated buildings.
- Preview 3 building variations.
```

### 7. Inventory Potion

Create a small, readable inventory item.

```markdown
Use the procedural-voxel-assets skill.

Create a voxel health potion.

## Appearance

- Small square glass bottle
- Red liquid
- Brown cork
- Bright highlights
- Clear silhouette at inventory scale

## Configuration

- Liquid color
- Bottle shape
- Scale

## Requirements

- Use procedural geometry.
- Keep the triangle count low.
- Avoid unnecessary transparency.
- Support inventory and world rendering.
- Include a preview at inventory scale.
```

### 8. Build the Shared Asset Toolkit

Use this prompt when starting a new Three.js game without an existing asset pipeline.

```markdown
Use the procedural-voxel-assets skill.

Build a reusable procedural voxel asset toolkit for my Three.js game.

## Core

- VoxelBuilder
- MaterialLibrary
- Palette
- SeededRandom
- AssetFactory
- AnimationController
- Collision metadata
- Resource lifecycle management

## Initial Assets

1. Humanoid warrior
2. Forest goblin
3. Oak tree
4. Pine tree
5. Rock
6. Treasure chest
7. Torch
8. Medieval cottage

## Asset Viewer

- Asset selection
- Orbit camera
- Animation playback
- Seed selection
- Palette selection
- Wireframe toggle
- Collision bounds toggle
- Draw call and triangle statistics

## Verification

- Build successfully.
- Test deterministic generation.
- Test animation pivots.
- Test resource disposal.
- Measure repeated asset rendering.
- Visually inspect each asset.

Inspect the existing project first.
Reuse existing infrastructure.
Implement, test, and self-review.
```

## Quick Prompts

Once the shared asset system is established, use shorter prompts for everyday tasks.

### Character

```text
Use the procedural-voxel-assets skill to create a voxel archer
with a green hood, leather armor, and idle, walk, and attack animations.
```

### Monster

```text
Use the procedural-voxel-assets skill to create a giant ice
elemental boss with glowing blue crystals and heavy attack animations.
```

### Environment

```text
Use the procedural-voxel-assets skill to create a procedural
pine tree with 10 deterministic variations optimized for forests.
```

### Interactive Object

```text
Use the procedural-voxel-assets skill to create a wooden barrel
with configurable colors and a destruction animation.
```

### Asset Improvement

```text
Use the procedural-voxel-assets skill to improve the existing
warrior asset's silhouette, proportions, palette, and animation.
Preserve its public API and verify the result.
```

### Performance Optimization

```text
Use the procedural-voxel-assets skill to optimize the existing
forest assets for 1,000 visible trees.

Measure the baseline, implement optimizations, and compare
draw calls, triangle count, and frame time.
Preserve visual quality.
```

### Visual Consistency

```text
Use the procedural-voxel-assets skill to create a blacksmith
character that matches the proportions, palette, voxel resolution,
and visual style of the existing warrior.
```

## Recommended Workflow

1. Build the shared asset toolkit.
2. Create a reference character, environment asset, and object.
3. Establish consistent proportions, palettes, and voxel resolution.
4. Generate individual assets using short prompts.
5. Inspect assets in the preview from multiple angles.
6. Verify animations and collision bounds.
7. Measure performance with realistic instance counts.
8. Integrate assets into gameplay.

## Best Practices

- Specify the asset's silhouette before adding small details.
- Define world dimensions and facing direction.
- Specify the expected number of visible instances.
- Use deterministic seeds for procedural variations.
- Request animation pivots for articulated objects.
- Reuse existing materials and geometry.
- Keep asset factories independent of scene rendering.
- Require empirical performance measurements.
- Request visual verification when a renderer is available.
- Avoid building an entire toolkit for a single simple asset.
- Require the agent to implement, test, and self-review.