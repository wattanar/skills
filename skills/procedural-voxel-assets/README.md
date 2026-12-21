# Procedural Voxel Assets

A procedural asset-generation skill for creating detailed, reusable, deterministic, and game-ready voxel assets for Three.js games.

The skill focuses on producing high-quality voxel models through deliberate geometry construction, configurable voxel resolution, material design, optimization, and visual validation.

## Features

- Procedural voxel asset generation.
- Detailed primary, secondary, and tertiary geometry.
- Configurable asset dimensions and voxel resolution.
- Voxel density presets.
- Independent artistic detail levels.
- Deterministic generation using seeds.
- Reusable geometry and material systems.
- Greedy meshing and geometry optimization.
- Animation-ready hierarchy and pivots.
- Collision metadata.
- Visual preview and validation workflow.
- Performance-aware asset construction.

---

## Installation

Install the skill in your agent's skills directory:

```text
~/.agents/skills/procedural-voxel-assets/
├── SKILL.md
└── README.md
```

If your coding agent uses a different skills directory, install it in the appropriate location.

---

# 1. Core Concepts

The asset generator uses three independent controls.

| Control | Purpose | Example |
|---|---|---|
| Bounds | Physical dimensions | 4 × 4 × 4 units |
| Density | Voxel grid resolution | 0.125 voxel size |
| Detail Level | Artistic complexity | L0–L4 |

These controls must remain independent.

### Bounds

Defines the intended physical size of an asset.

```ts
const bounds = {
  width: 4,
  height: 4,
  depth: 4,
};
```

### Voxel Size

Defines the physical dimensions of each voxel.

```ts
const voxelSize = 0.25;
```

Smaller voxel sizes provide higher spatial resolution.

### Density

Density represents voxel divisions per world unit.

```ts
const density = 1 / voxelSize;
```

For example, a voxel size of `0.25` means a density of `4` voxels per world unit.

### Detail Level

Controls artistic complexity independently from voxel resolution.

| Level | Name | Description |
|---|---|---|
| L0 | Blockout | Basic silhouette |
| L1 | Simple | Primary geometry |
| L2 | Standard | Primary and secondary geometry |
| L3 | Detailed | Additional structural and surface details |
| L4 | Premium | Rich surface refinement and distinctive features |

A high-density asset does not automatically need a high detail level.

---

# 2. Voxel Density and Resolution Presets

The skill provides five default resolution presets.

| Preset | Voxel Size | Density |
|---|---:|---:|
| Very Low | 1.0 | 1 |
| Low | 0.5 | 2 |
| Medium | 0.25 | 4 |
| High | 0.125 | 8 |
| Ultra | 0.0625 | 16 |

Values are expressed in world units and should be adapted to the project's scale.

## Resolution Example

Consider an asset with dimensions of 4 × 4 × 4 world units.

| Voxel Size | Grid Dimensions | Grid Capacity |
|---:|---:|---:|
| 1.0 | 4 × 4 × 4 | 64 |
| 0.5 | 8 × 8 × 8 | 512 |
| 0.25 | 16 × 16 × 16 | 4,096 |
| 0.125 | 32 × 32 × 32 | 32,768 |
| 0.0625 | 64 × 64 × 64 | 262,144 |

<text>Grid capacity is the maximum number of possible cells, not the number of occupied voxels or rendered primitives.</text>

## Choosing a Resolution

| Asset Type | Suggested Resolution |
|---|---|
| Large buildings | Low–Medium |
| Small environmental props | Medium |
| Characters | Medium–High |
| Weapons | Medium–High |
| Armor | High |
| Small decorative objects | High–Ultra |
| Terrain chunks | Project-dependent |

These are starting points, not strict requirements. Choose resolution based on the asset's physical size, gameplay camera distance, and performance budget.

---

# 3. Configuration API

Example TypeScript configuration:

```ts
type VoxelDensityPreset =
  | "very-low"
  | "low"
  | "medium"
  | "high"
  | "ultra";

interface VoxelAssetConfig {
  bounds: {
    width: number;
    height: number;
    depth: number;
  };

  voxelSize?: number;
  density?: VoxelDensityPreset | number;

  detailLevel?: 0 | 1 | 2 | 3 | 4;

  seed?: number;

  materials?: Record<string, THREE.Material>;

  enableShadows?: boolean;
  enableCollision?: boolean;
}
```

The actual implementation may use a different type structure depending on the existing project.

## Configuration Precedence

Resolve configuration in this order:

1. Explicit `voxelSize`.
2. Explicit numeric density.
3. Named density preset.
4. Default medium resolution.

The explicit voxel size takes precedence when both voxel size and density are provided.

Do not accept zero, negative, `NaN`, or infinite values.

## Example: Medium Resolution

```ts
const chestConfig = {
  bounds: {
    width: 4,
    height: 3,
    depth: 3,
  },

  voxelSize: 0.25,
  detailLevel: 3,
  seed: 12345,
};
```

## Example: High Density Preset

```ts
const chestConfig = {
  bounds: {
    width: 4,
    height: 3,
    depth: 3,
  },

  density: "high",
  detailLevel: 4,
  seed: 12345,
};
```

## Example: Custom Density

```ts
const chestConfig = {
  bounds: {
    width: 4,
    height: 3,
    depth: 3,
  },

  density: 10,
  detailLevel: 3,
  seed: 12345,
};
```

Custom numeric density means 10 voxel divisions per world unit.

---

# 4. Asset Construction Pipeline

Every asset should follow this production pipeline.

```text
Design Analysis
      |
      v
Primary Geometry
      |
      v
Secondary Geometry
      |
      v
Tertiary Details
      |
      v
Material and Color Design
      |
      v
Density and Resolution Validation
      |
      v
Geometry Optimization
      |
      v
Visual Preview
      |
      v
Testing and Refinement
      |
      v
Game-Ready Asset
```

## Primary Geometry

Build the silhouette and overall proportions.

Examples:

- Character body.
- Creature torso.
- Building structure.
- Weapon blade.
- Tree trunk.
- Container body.

## Secondary Geometry

Build the structural components.

Examples:

- Armor plates.
- Clothing.
- Weapon handles.
- Roof sections.
- Windows.
- Branches.
- Structural supports.

## Tertiary Geometry

Add deliberate surface details.

Examples:

- Rivets.
- Bolts.
- Seams.
- Straps.
- Decorations.
- Damage.
- Highlights.
- Small protrusions.

Details should improve readability rather than introduce unnecessary visual noise.

---

# 5. Supported Asset Categories

## Characters

- Humanoid characters.
- NPCs.
- Player characters.
- Armor and clothing.
- Equipment and accessories.

## Creatures

- Monsters.
- Animals.
- Bosses.
- Fantasy creatures.
- Mechanical creatures.

## Weapons

- Swords.
- Axes.
- Spears.
- Bows.
- Two-handed weapons.
- Magical weapons.

## Armor

- Helmets.
- Chest armor.
- Gloves.
- Boots.
- Shields.
- Accessories.

## Buildings

- Houses.
- Towers.
- Castles.
- Shops.
- Dungeons.
- Environmental structures.

## Props

- Chests.
- Barrels.
- Crates.
- Furniture.
- Containers.
- Interactive objects.

## Vegetation

- Trees.
- Bushes.
- Grass.
- Flowers.
- Plants.

## Terrain

- Ground.
- Rocks.
- Cliffs.
- Mountains.
- Terrain chunks.
- Environmental decorations.

---

# 6. Geometry and Performance Optimization

Higher resolution increases the potential number of voxel cells.

Doubling resolution along all three axes increases grid capacity by approximately 8×.

Use these techniques:

| Technique | Purpose |
|---|---|
| Sparse voxel storage | Store occupied cells only |
| Surface extraction | Generate visible surfaces |
| Greedy meshing | Merge compatible adjacent faces |
| Instancing | Reuse repeated geometry |
| Shared materials | Reduce material duplication |
| Geometry merging | Reduce unnecessary draw calls |
| Frustum culling | Avoid rendering invisible objects |
| Level of detail | Reduce complexity at distance |

## Important Rules

- Do not create one independent `THREE.Mesh` for every voxel unless required.
- Avoid generating invisible internal faces.
- Avoid allocating a full dense grid for sparse assets.
- Reuse materials and geometry.
- Use appropriate collision primitives.
- Measure performance instead of assuming optimization is effective.

---

# 7. Deterministic Generation

Every procedural generator should support a seed.

```ts
const config = {
  bounds: {
    width: 4,
    height: 3,
    depth: 3,
  },

  voxelSize: 0.25,
  detailLevel: 3,
  seed: 12345,
};
```

Identical configuration and seed should produce identical geometry.

Use deterministic random generation for:

- Surface variation.
- Color variation.
- Vegetation.
- Damage patterns.
- Decorative details.

Avoid uncontrolled global randomness.

---

# 8. Animation and Collision

Game-ready assets should support animation and interaction where appropriate.

Example hierarchy:

```text
Chest
├── StaticBody
├── LidPivot
│   └── Lid
├── Hinges
└── Lock
```

Keep rendering geometry separate from collision geometry.

Use meaningful pivots for:

- Rotation.
- Animation.
- Equipment attachment.
- Interaction.
- Physics integration.

Prefer simple collision shapes rather than detailed render meshes.

---

# 9. Visual Validation

Visual validation is mandatory for important assets.

Inspect:

- Front view.
- Side view.
- Back view.
- Three-quarter view.
- Gameplay camera distance.

Check:

- Silhouette readability.
- Overall proportions.
- Voxel consistency.
- Resolution and physical dimensions.
- Material separation.
- Surface details.
- Unintended gaps.
- Floating geometry.
- Internal faces.
- Collision alignment.
- Rendering performance.

Use this iteration cycle:

```text
Generate
   |
   v
Render
   |
   v
Inspect
   |
   v
Identify Problems
   |
   v
Refine
   |
   v
Validate Again
```

Never claim visual validation has succeeded unless the asset has actually been rendered and inspected.

---

# 10. Suggested Project Structure

```text
voxel/
├── core/
│   ├── VoxelAssetConfig.ts
│   ├── VoxelGrid.ts
│   ├── VoxelBounds.ts
│   ├── VoxelDensity.ts
│   ├── VoxelMaterial.ts
│   └── SeededRandom.ts
│
├── geometry/
│   ├── VoxelBuilder.ts
│   ├── GreedyMesher.ts
│   ├── SurfaceExtractor.ts
│   └── GeometryMerger.ts
│
├── assets/
│   ├── characters/
│   ├── creatures/
│   ├── weapons/
│   ├── armor/
│   ├── buildings/
│   ├── props/
│   ├── vegetation/
│   └── terrain/
│
└── preview/
    ├── AssetPreview.ts
    └── AssetInspector.ts
```

This is a suggested structure. Follow existing project conventions when they differ.

---

# 11. Example Prompts

Use these prompts when working with the skill.

### Detailed Voxel Chest

```text
Create a detailed voxel chest.

Dimensions: 4 × 3 × 3 world units
Density: High
Voxel Size: 0.125
Detail Level: L4
Seed: 12345

Requirements:
- Strong silhouette.
- Layered wooden construction.
- Metal reinforcement.
- Detailed hinges and lock.
- Consistent voxel dimensions.
- Separate lid pivot for animation.
- Collision metadata.
- Optimized geometry.
- Render and inspect from multiple angles.
```

### Voxel Character

```text
Create a game-ready voxel warrior.

Dimensions: 1.5 × 2.5 × 1 world units
Density: Medium
Detail Level: L4
Seed: 12345

Requirements:
- Readable humanoid silhouette.
- Layered armor.
- Detailed helmet.
- Two-handed weapon attachment point.
- Separate animated body parts.
- Consistent materials.
- Optimized geometry.
```

### Voxel Building

```text
Create a detailed voxel medieval blacksmith building.

Dimensions: 12 × 10 × 8 world units
Density: Medium
Detail Level: L3
Seed: 12345

Requirements:
- Recognizable architectural silhouette.
- Layered roof construction.
- Door and windows.
- Chimney.
- Blacksmith decorations.
- Collision boundaries.
- Optimized repeated geometry.
```

---

# 12. Quality Checklist

Before considering an asset complete:

### Design

- [ ] Recognizable silhouette.
- [ ] Correct proportions.
- [ ] Primary geometry established.
- [ ] Secondary geometry added.
- [ ] Tertiary details are purposeful.
- [ ] Coherent material palette.

### Density and Resolution

- [ ] Bounds are configurable.
- [ ] Voxel size is configurable.
- [ ] Density presets are supported.
- [ ] Custom numeric density is supported.
- [ ] Grid dimensions are calculated correctly.
- [ ] Boundary-cell policy is documented.
- [ ] Detail level is independent of density.
- [ ] Invalid configurations are rejected.

### Technical

- [ ] Deterministic generation.
- [ ] Reusable generator API.
- [ ] Consistent world coordinates.
- [ ] Correct hierarchy and pivots.
- [ ] Collision metadata where needed.
- [ ] No unnecessary internal faces.
- [ ] Shared materials and geometry.
- [ ] Correct resource disposal.

### Validation

- [ ] Configuration tests pass.
- [ ] Geometry tests pass.
- [ ] Visual preview inspected.
- [ ] Performance measured.
- [ ] Known limitations documented.

---

# 13. Troubleshooting

| Problem | Likely Cause | Recommended Action |
|---|---|---|
| Asset looks too blocky | Resolution too low | Reduce voxel size |
| Asset looks noisy | Excessive tertiary detail | Reduce detail level or remove unnecessary details |
| Asset dimensions are incorrect | Grid rounding or boundary policy | Inspect effective bounds and partial cells |
| Too many vertices | Unoptimized voxel faces | Use greedy meshing |
| Too many draw calls | Excessive independent meshes | Merge geometry or use instancing |
| High memory usage | Dense grid allocation | Use sparse voxel storage |
| Different results each run | Uncontrolled randomness | Use a seeded random generator |
| Asset looks flat | Weak material contrast | Improve palette and lighting |
| Small details disappear | Detail scale is too small | Increase their dimensions or adjust resolution |

---

# 14. Integration with Three.js Game Development

Use this skill together with `threejs-game-development`.

**Procedural Voxel Assets** is responsible for:

- Asset design.
- Geometry generation.
- Voxel resolution.
- Materials.
- Optimization.
- Animation-ready hierarchy.
- Collision metadata.
- Visual validation.

**Three.js Game Development** is responsible for:

- Game architecture.
- Scene management.
- Gameplay systems.
- Input handling.
- Physics integration.
- Animation systems.
- Rendering pipeline.
- Asset loading and lifecycle.

Recommended workflow:

```text
Procedural Voxel Assets
          |
          v
Generate Game-Ready Asset
          |
          v
Three.js Game Development
          |
          v
Integrate into Game World
          |
          v
Test Gameplay and Performance
```

---

# Final Goal

Create procedural voxel assets that are detailed, recognizable, deterministic, reusable, and ready for real-time Three.js games.

The central design rule:

**Bounds define the size. Density defines the resolution. Detail level defines the artistic complexity.**

Do not sacrifice visual readability or performance simply to increase voxel count.