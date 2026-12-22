---
name: procedural-voxel-assets
description: Design, generate, animate, optimize, and validate detailed procedural voxel assets for Three.js games. Use when creating voxel characters, creatures, weapons, armor, props, furniture, buildings, vegetation, terrain, or reusable game asset libraries.
---

# Procedural Voxel Assets

## Mission

Create detailed, reusable, deterministic, and game-ready procedural voxel assets for Three.js games.

Every asset must have:

- A recognizable silhouette.
- Deliberate primary, secondary, and tertiary geometry.
- Consistent voxel dimensions and resolution.
- A coherent material and color palette.
- Asset-specific details and visual identity.
- Appropriate geometry and rendering performance.
- Reusable parameters and deterministic generation.
- Validated dimensions, geometry, and visual quality.

The objective is not simply to create more voxels. It is to create **visually rich voxel assets with controlled complexity, intentional detail, and predictable performance.**

---

## Core Principles

1. **Silhouette first:** The asset must be recognizable from its outline.
2. **Structure before detail:** Establish primary geometry before adding smaller components.
3. **Density is not detail:** Grid resolution and artistic complexity are separate controls.
4. **Consistent voxel scale:** Maintain predictable voxel dimensions throughout an asset.
5. **Purposeful complexity:** Every detail must improve readability, identity, or visual quality.
6. **Deterministic generation:** Identical parameters and seeds must produce identical assets.
7. **Performance-aware construction:** Avoid unnecessary geometry and excessive draw calls.
8. **Visual validation:** Render, inspect, and refine every important asset.
9. **Reusable architecture:** Prefer configurable asset generators over one-off implementations.
10. **Empirical verification:** Validate actual geometry, rendering, and performance instead of assuming correctness.

---

# 1. Project Inspection

Before implementing an asset:

1. Inspect the existing project structure.
2. Identify the Three.js version and rendering architecture.
3. Inspect existing asset generators and shared utilities.
4. Identify the coordinate system and world-unit conventions.
5. Inspect existing materials, lighting, shadows, and color palettes.
6. Identify asset loading, instancing, and disposal patterns.
7. Check existing coding conventions and testing infrastructure.

Do not introduce a new asset architecture if the project already has an appropriate one.

Document important assumptions before implementation.

---

# 2. Asset Design Analysis

Before generating geometry, define the asset's visual and technical design.

Analyze:

- Asset category.
- Intended visual style.
- Overall dimensions.
- Silhouette.
- Main structural components.
- Secondary components.
- Surface details.
- Material composition.
- Color palette.
- Voxel density.
- Artistic detail level.
- Animation requirements.
- Collision requirements.
- Performance budget.

## 2.1 Asset Specification

Every reusable asset generator should support a clearly defined specification.

Example:

```ts
interface VoxelAssetConfig {
  bounds: {
    width: number;
    height: number;
    depth: number;
  };

  voxelSize?: number;
  density?: VoxelDensityPreset;

  detailLevel?: 0 | 1 | 2 | 3 | 4;
  // Optional adaptive refinement controls
  minimumVoxelSize?: number;
  targetResolution?: number;

  seed?: number;

  materials?: Record<string, THREE.Material>;

  enableShadows?: boolean;
  enableCollision?: boolean;
}
```

The exact interface can change to match the existing project architecture.

---

# 3. Voxel Density and Resolution Control

Voxel density controls the spatial resolution of the voxel grid.

It determines how many voxel divisions fit into a given physical space.

**Density controls geometric resolution, not artistic detail.**

For example, a 4 × 4 × 4 asset can have different voxel resolutions while retaining exactly the same overall dimensions.

## 3.1 Separate the Three Controls

Every asset generator must distinguish these three concepts:

| Control | Responsibility |
|---|---|
| Bounds | Physical size of the asset |
| Density / Resolution | Number of voxel divisions within the bounds |
| Detail Level | Artistic complexity and visual refinement |

Never use one parameter to represent all three.

### Bounds

Defines the intended physical dimensions in world units.

```ts
const bounds = {
  width: 4,
  height: 4,
  depth: 4,
};
```

### Voxel Size

Defines the physical size of an individual voxel.

```ts
const voxelSize = 0.5;
```

Smaller voxels create higher spatial resolution.

### Density

Density is the number of voxel divisions per world unit.

```ts
const density = 1 / voxelSize;
```

For example:

| Voxel Size | Density | Interpretation |
|---:|---:|---|
| 1.0 | 1 | Very low resolution |
| 0.5 | 2 | Low resolution |
| 0.25 | 4 | Medium resolution |
| 0.125 | 8 | High resolution |
| 0.0625 | 16 | Ultra-high resolution |

Use `voxelSize` as the primary technical parameter. Density presets should resolve into voxel size.

If both are provided, explicit `voxelSize` takes precedence.

## 3.2 Resolution Presets

Provide consistent default presets.

```ts
type VoxelDensityPreset =
  | "very-low"
  | "low"
  | "medium"
  | "high"
  | "ultra";

const VOXEL_DENSITY_PRESETS = {
  "very-low": 1.0,
  low: 0.5,
  medium: 0.25,
  high: 0.125,
  ultra: 0.0625,
} as const;
```

These values represent world-unit voxel sizes, not universal standards.

Adapt them to the project's world scale.

## 3.3 Grid Dimension Calculation

Calculate the grid dimensions from the physical bounds and voxel size.

```ts
interface GridDimensions {
  x: number;
  y: number;
  z: number;
}

function calculateGridDimensions(
  bounds: {
    width: number;
    height: number;
    depth: number;
  },
  voxelSize: number
): GridDimensions {
  if (!Number.isFinite(voxelSize) || voxelSize <= 0) {
    throw new Error("voxelSize must be greater than zero");
  }

  return {
    x: Math.ceil(bounds.width / voxelSize),
    y: Math.ceil(bounds.height / voxelSize),
    z: Math.ceil(bounds.depth / voxelSize),
  };
}
```

For a 4 × 4 × 4 asset:

| Voxel Size | Grid Dimensions | Grid Capacity |
|---:|---:|---:|
| 1.0 | 4 × 4 × 4 | 64 |
| 0.5 | 8 × 8 × 8 | 512 |
| 0.25 | 16 × 16 × 16 | 4,096 |
| 0.125 | 32 × 32 × 32 | 32,768 |
| 0.0625 | 64 × 64 × 64 | 262,144 |

Grid capacity is the number of possible cells, not the number of occupied voxels or rendered mesh primitives.

### Boundary Policy

Do not silently change the intended physical dimensions when bounds are not divisible by voxel size.

Choose and document one policy:

- **Partial boundary cells:** Allow the outermost cells to be smaller.
- **Effective bounds:** Expand the generated grid to a whole number of voxels and report its actual dimensions.
- **Centered grid:** Center the grid around the origin while preserving the intended bounds through partial boundary cells.

For assets that must fit exact collision or placement dimensions, prefer partial boundary cells or an explicit effective-bounds policy.

## 3.4 Density and Detail Are Independent

Do not automatically increase artistic detail when increasing voxel density.

Example:

| Configuration | Density | Detail Level |
|---|---|---|
| Low-resolution simple chest | Low | L1 |
| High-resolution simple chest | High | L1 |
| Low-resolution detailed chest | Low | L4 |
| High-resolution detailed chest | High | L4 |

A high-resolution asset can still have a simple design.

A low-resolution asset can still have an excellent silhouette and strong visual identity.

## 3.5 Resolution-Aware Geometry

Every asset generator must construct geometry using the selected voxel size.

Avoid hardcoded voxel dimensions scattered throughout the implementation.

Use a shared coordinate conversion:

```ts
function voxelToWorld(
  x: number,
  y: number,
  z: number,
  voxelSize: number
): THREE.Vector3 {
  return new THREE.Vector3(
    x * voxelSize,
    y * voxelSize,
    z * voxelSize
  );
}
```

For a grid-based asset, all geometry placement should use a consistent coordinate convention.

For example:

```ts
interface VoxelGridConfig {
  dimensions: GridDimensions;
  voxelSize: number;
  origin: THREE.Vector3;
}
```

The generator should maintain consistent relationships between:

- Grid coordinates.
- World coordinates.
- Voxel dimensions.
- Asset bounds.
- Pivot position.
- Collision bounds.

## 3.6 Density-Aware Detail Budget

Higher resolution increases the potential number of geometric elements.

Use density-aware construction to prevent unnecessary complexity.

Guidelines:

- Use low resolution for large structural masses.
- Use medium resolution for recognizable structural features.
- Use high resolution for important surface refinement.
- Use ultra resolution only when visible quality justifies its cost.
- Do not fill empty space with voxels just because the resolution permits it.
- Prefer meaningful surface details over random voxel noise.

The generator must avoid unnecessary full-grid allocation when only a small fraction of cells are occupied.

Prefer sparse representations for irregular assets.

## 3.7 Performance Considerations

Doubling resolution along all three axes increases grid capacity by approximately 8×.

For example:

```text
16 × 16 × 16 = 4,096 cells
32 × 32 × 32 = 32,768 cells
64 × 64 × 64 = 262,144 cells
```

Optimize with:

- Sparse voxel storage.
- Surface-only geometry generation.
- Greedy meshing for adjacent compatible faces.
- Instancing for repeated geometry.
- Shared materials.
- Geometry merging when appropriate.
- Frustum culling.
- Level of detail when necessary.

Do not create one independent `THREE.Mesh` for every voxel unless the project specifically requires it.

Avoid generating internal faces that cannot be seen.

## 3.8 Recommended Generator API

Provide a consistent configuration resolver.

```ts
interface ResolvedVoxelConfig {
  bounds: {
    width: number;
    height: number;
    depth: number;
  };

  voxelSize: number;
  density: number;
  gridDimensions: GridDimensions;

  detailLevel: 0 | 1 | 2 | 3 | 4;
}

function resolveVoxelConfig(
  config: VoxelAssetConfig
): ResolvedVoxelConfig {
  const voxelSize = config.voxelSize ??
    (config.density !== undefined
      ? VOXEL_DENSITY_PRESETS[config.density]
      : config.targetResolution !== undefined
        ? Math.max(config.bounds.width, config.bounds.height,
                   config.bounds.depth) / config.targetResolution
        : VOXEL_DENSITY_PRESETS.medium);

  const density = 1 / voxelSize;

  return {
    bounds: config.bounds,
    voxelSize,
    density,
    gridDimensions: calculateGridDimensions(
      config.bounds,
      voxelSize
    ),
    detailLevel: config.detailLevel ?? 2,
  };
}
```

Implementation requirements:

- Validate positive finite bounds.
- Validate positive finite voxel size and density.
- Resolve named presets before grid generation.
- Explicit voxel size takes precedence over density.
- Reject conflicting or invalid configuration values where appropriate.
- Document the boundary-cell policy.
- Avoid allocating the full grid unless required.
- Keep density resolution independent from detail-level selection.

---

# Adaptive Micro-Voxel Detailing

## Intent and defaults

When the user asks for smaller boxes, finer voxels, or more detail,
translate that request into a finer spatial grid plus meaningful
structural and surface refinement. Preserve the asset's world bounds,
proportions, style, and gameplay scale. Execute the translated request;
do not stop at rewriting the prompt.

Start detailed assets at 128 cells along the longest axis when practical;
use 64 for ordinary props and 256 for close-up hero assets. These are
starting points, not mandatory budgets. Existing explicit voxelSize
and density presets retain their original meaning and precedence.
Compute a target voxel size as longestAxis / targetResolution when
no explicit size is supplied. Report the resolved size and grid.

## Adaptive detail hierarchy

Use large structural masses, smaller secondary features, and fine
surface accents. For a base voxel size v, consider aligned feature
sizes v, v/2, v/4, and exceptionally v/8. These are optional local
refinement scales, not a requirement to subdivide the entire volume.
Expose minimumVoxelSize or a detailScale parameter when implementing
adaptive refinement; validate positive finite values and report the
actual finest grid spacing. Keep all levels aligned to a common origin.
Use a finest-grid representation or an adaptive surface mesher that
handles unequal cell boundaries without cracks or internal faces.
Do not silently treat a single-resolution grid as adaptive.

Prioritize silhouette, proportions, structural components, surface
relief, material boundaries, then decorative accents. Refine curved
and diagonal outlines, thin features, stepped bevels, trim, seams,
brickwork, roof tiles, hinges, rivets, folds and carved patterns.
Use actual raised or recessed geometry where it improves readability.
Keep flat surfaces and hidden volumes simple. Use coherent color
clusters rather than random per-voxel noise. Preserve negative space.

## Camera-aware quality and budgets

Inspect at the intended gameplay camera and close-up. If details are
subpixel at gameplay distance, simplify or omit them from that LOD.
Compare a baseline and a refined render at the same camera, lighting,
and bounds. Increase density only where the difference is visible.
Measure occupied voxels, triangles, draw calls, generation time and
memory where tooling permits. Record unavailable measurements honestly.
Use surface extraction and greedy meshing for regular grids, shared
materials and instancing for repeated parts. Handle adaptive boundaries
correctly before merging; preserve material boundaries and pivots.
Do not create one mesh per voxel. Validate export and collision bounds.

## Prompt interpretation examples

- "Smaller boxes": reduce voxel size while preserving world bounds.
- "More detail": diagnose missing features, then refine structure,
  silhouette and surface relief; do not merely add random cubes.
- "Less blocky": refine stepped contours using a finer aligned grid.
- "Detailed but no lag": prioritize visible features, mesh surfaces,
  and compare measured performance against the baseline.

## Acceptance checks

- Same intended bounds and pivot after refinement.
- Fine details are aligned, attached and visible at the target view.
- No unintended gaps, z-fighting or internal faces.
- Deterministic output for identical seed and configuration.
- Inspect before and after optimization; verify details survive.
- If rendering is unavailable, state that visual inspection is pending.

---

# 4. Geometry Construction Pipeline

Build every asset using three geometry layers.

## 4.1 Primary Geometry — Silhouette

Establish the overall shape.

Examples:

- Character body.
- Creature torso.
- Building structure.
- Weapon blade.
- Tree trunk.
- Chest body.

Requirements:

- Recognizable outline.
- Correct proportions.
- Appropriate overall dimensions.
- Strong visual readability.
- Consistent voxel dimensions.

Do not add micro-details before the primary silhouette is correct.

## 4.2 Secondary Geometry — Structure

Add components that define the asset's identity and construction.

Examples:

- Armor plates.
- Clothing.
- Weapon handles.
- Roof sections.
- Windows.
- Branches.
- Structural supports.
- Containers and lids.

Secondary geometry should communicate how the asset is constructed.

## 4.3 Tertiary Geometry — Surface Details

Add small visual details that improve quality and identity.

Examples:

- Rivets.
- Bolts.
- Seams.
- Straps.
- Decorative patterns.
- Damage.
- Highlights.
- Small protrusions.
- Surface variation.

Use details selectively.

Avoid random noise that damages silhouette readability.

## 4.4 Detail Hierarchy

Use the following hierarchy:

```text
Asset
├── Primary Geometry
│   └── Main silhouette and proportions
├── Secondary Geometry
│   └── Structural components
└── Tertiary Geometry
    └── Surface details and decoration
```

Each level must support the level above it.

---

# 5. Material and Color Design

Create a deliberate material palette.

Requirements:

- Use a limited and coherent color palette.
- Establish clear primary, secondary, and accent colors.
- Use contrast to separate important components.
- Use material differences to communicate surface properties.
- Avoid excessive random colors.
- Keep visual readability under the game's lighting conditions.

Example:

```ts
const palette = {
  primary: 0x8b5a2b,
  secondary: 0x5c3820,
  accent: 0xd6a84b,
  highlight: 0xf1d08a,
  shadow: 0x35251a,
};
```

Use shared materials whenever possible.

Do not create duplicate materials for identical visual properties.

---

# 6. Asset-Specific Standards

Different asset categories require different construction approaches.

## 6.1 Characters

Prioritize:

- Readable head and body proportions.
- Distinctive clothing and armor.
- Recognizable equipment.
- Clear limb separation.
- Consistent voxel scale.
- Appropriate pivots for animation.

Separate independently animated body parts when required.

## 6.2 Creatures

Prioritize:

- Recognizable species silhouette.
- Head and facial identity.
- Distinctive body proportions.
- Clear limb and appendage structure.
- Surface features that communicate creature identity.

Avoid excessive detail that makes creatures visually noisy.

## 6.3 Weapons

Prioritize:

- Recognizable weapon silhouette.
- Blade, shaft, handle, and grip proportions.
- Material separation.
- Decorative details.
- Correct pivot and attachment point.

The weapon should remain recognizable at gameplay camera distance.

## 6.4 Armor

Prioritize:

- Layered construction.
- Distinct armor plates.
- Readable joints.
- Consistent material groups.
- Clear front, side, and back silhouettes.

## 6.5 Buildings

Prioritize:

- Strong architectural silhouette.
- Structural proportions.
- Roof and wall separation.
- Windows and entrances.
- Repeated structural patterns.
- Appropriate placement and collision boundaries.

## 6.6 Props and Containers

Prioritize:

- Clear function and identity.
- Recognizable shape.
- Handles, hinges, lids, and supports.
- Material contrast.
- Interaction points where needed.

## 6.7 Vegetation

Prioritize:

- Natural but deliberate silhouettes.
- Trunk and branch hierarchy.
- Leaf clusters.
- Variation through deterministic generation.
- Efficient repeated geometry.

## 6.8 Terrain

Prioritize:

- Consistent world-grid alignment.
- Clear height variation.
- Natural transitions.
- Efficient chunk generation.
- Shared boundaries between adjacent chunks.

---

# 7. Detail Levels

Use a consistent artistic detail-level system.

| Level | Name | Description |
|---|---|---|
| L0 | Blockout | Basic silhouette and proportions |
| L1 | Simple | Primary geometry and essential components |
| L2 | Standard | Primary and secondary geometry |
| L3 | Detailed | Secondary geometry and selected surface details |
| L4 | Premium | Rich surface refinement and distinctive visual features |

Detail level controls artistic complexity, not voxel resolution.

A generator must be able to produce multiple detail levels without changing the asset's intended overall dimensions.

---

# 8. Deterministic Generation

Procedural assets must support deterministic generation.

Requirements:

- Accept a seed.
- Use a seeded random-number generator.
- Avoid uncontrolled `Math.random()` calls.
- Ensure identical configuration and seed produce identical geometry.
- Keep random variation independent from unrelated global state.

Example:

```ts
interface RandomGenerator {
  next(): number;
}

function createSeededRandom(seed: number): RandomGenerator {
  let state = seed >>> 0;

  return {
    next() {
      state = (state * 1664525 + 1013904223) >>> 0;
      return state / 4294967296;
    },
  };
}
```

Use deterministic randomness for:

- Surface variation.
- Color variation.
- Vegetation placement.
- Damage patterns.
- Decorative elements.

---

# 9. Geometry Architecture

Prefer reusable geometry construction utilities.

Suggested utilities:

```text
voxel/
├── core/
│   ├── VoxelAssetConfig.ts
│   ├── VoxelGrid.ts
│   ├── VoxelBounds.ts
│   ├── VoxelDensity.ts
│   ├── VoxelMaterial.ts
│   └── SeededRandom.ts
├── geometry/
│   ├── VoxelBuilder.ts
│   ├── GreedyMesher.ts
│   ├── SurfaceExtractor.ts
│   └── GeometryMerger.ts
├── assets/
│   ├── characters/
│   ├── creatures/
│   ├── weapons/
│   ├── armor/
│   ├── buildings/
│   ├── props/
│   ├── vegetation/
│   └── terrain/
└── preview/
    ├── AssetPreview.ts
    └── AssetInspector.ts
```

Adapt the structure to the existing project rather than enforcing it unnecessarily.

## 9.1 Geometry Requirements

- Reuse shared geometry where possible.
- Reuse materials.
- Avoid unnecessary mesh creation.
- Avoid hidden internal faces.
- Keep geometry ownership clear.
- Dispose of resources correctly.
- Avoid modifying shared geometry unexpectedly.
- Use instancing for repeated identical components.
- Keep asset transforms predictable.

---

# 10. Hierarchy, Pivots, and Collision

Every game-ready asset must have a deliberate hierarchy.

Example:

```text
Chest
├── Body
├── Lid
├── Hinges
├── Lock
└── Decorations
```

Use meaningful pivots for:

- Rotation.
- Animation.
- Equipment attachment.
- Interaction.
- Physics integration.

Collision geometry should be independent of decorative geometry.

Do not use detailed render geometry as collision geometry by default.

Provide simple collision primitives when appropriate.

```ts
interface VoxelAssetMetadata {
  bounds: THREE.Box3;
  collision?: THREE.Object3D;
  pivot?: THREE.Object3D;
  tags?: string[];
}
```

---

# 11. Animation Support

When an asset requires animation:

1. Identify independently moving components.
2. Establish appropriate pivots.
3. Separate moving parts from static geometry.
4. Use predictable local coordinate systems.
5. Avoid unnecessary hierarchy depth.
6. Validate animations at gameplay camera distance.

Example:

```text
Chest
├── StaticBody
└── LidPivot
    └── Lid
```

Animation should not require rebuilding the entire asset every frame.

---

# 12. Visual Preview and Validation

Visual validation is mandatory for important assets.

Use this iteration cycle:

```text
Design
  ↓
Generate Geometry
  ↓
Render Preview
  ↓
Inspect Silhouette
  ↓
Inspect Structure
  ↓
Inspect Surface Details
  ↓
Check Resolution and Scale
  ↓
Measure Performance
  ↓
Refine
```

Inspect assets from:

- Front.
- Side.
- Back.
- Three-quarter view.
- Gameplay camera distance.

Check:

- Silhouette readability.
- Proportions.
- Voxel consistency.
- Density and resolution.
- Surface quality.
- Color contrast.
- Material separation.
- Floating or intersecting geometry.
- Unintended gaps.
- Internal faces.
- Collision alignment.
- Rendering performance.

Do not claim an asset has been visually validated unless it has actually been rendered and inspected.

---

# 13. Testing Requirements

Test both configuration and generated geometry.

## 13.1 Configuration Tests

Verify:

- Invalid bounds are rejected.
- Zero or negative voxel size is rejected.
- Invalid density is rejected.
- Presets resolve correctly.
- Explicit voxel size takes precedence.
- Grid dimensions are calculated correctly.
- Boundary policy behaves as documented.
- Detail level remains independent of density.

## 13.2 Geometry Tests

Verify:

- Generated dimensions match the intended bounds policy.
- Voxel coordinates map to the correct world positions.
- Geometry does not contain unintended gaps.
- Adjacent voxels do not generate unnecessary internal faces.
- Collision geometry matches the intended physical dimensions.
- Identical seeds produce identical output.

## 13.3 Performance Tests

Measure:

- Generation time.
- Occupied voxel count.
- Vertex count.
- Triangle count.
- Draw calls.
- Memory usage.
- Rendering performance.

Compare resolution presets using the same asset design and bounds.

Do not assume higher resolution always improves visible quality.

---

# 14. Implementation Workflow

Follow this workflow for every asset task.

## Step 1 — Inspect

Understand the existing project architecture and conventions.

## Step 2 — Specify

Define asset category, dimensions, density, detail level, seed, materials, and requirements.

## Step 3 — Resolve Configuration

Calculate voxel size, grid dimensions, and effective bounds according to the selected boundary policy.

## Step 4 — Design

Establish silhouette, structural components, and surface details.

## Step 5 — Implement

Build reusable geometry using the project's existing architecture.

## Step 6 — Optimize

Remove unnecessary geometry, reuse materials, and apply appropriate meshing or instancing.

## Step 7 — Test

Test configuration, geometry, determinism, and performance.

## Step 8 — Preview

Render and inspect the asset from multiple angles.

## Step 9 — Refine

Fix visual and technical problems discovered during validation.

## Step 10 — Report

Summarize implementation, configuration, validation, and remaining limitations.

---

# 15. Quality Gates

An asset is not complete until it satisfies the applicable quality gates.

## Design

- [ ] Recognizable silhouette.
- [ ] Correct proportions.
- [ ] Clear primary, secondary, and tertiary geometry.
- [ ] Appropriate detail level.
- [ ] Coherent material palette.

## Density and Resolution

- [ ] Physical bounds are defined.
- [ ] Voxel size is configurable.
- [ ] Density presets are supported.
- [ ] Grid dimensions are calculated correctly.
- [ ] Boundary-cell policy is documented.
- [ ] Density and detail level are independent.
- [ ] Invalid configurations are rejected.
- [ ] Resolution does not create unnecessary geometry.

## Technical

- [ ] Deterministic generation.
- [ ] Reusable generator API.
- [ ] Correct hierarchy and pivots.
- [ ] Collision metadata where needed.
- [ ] No unnecessary internal faces.
- [ ] Shared materials and geometry where appropriate.
- [ ] Correct resource disposal.

## Validation

- [ ] Configuration tests pass.
- [ ] Geometry tests pass.
- [ ] Visual preview inspected.
- [ ] Performance measured.
- [ ] Known limitations documented.

---

# 16. Completion Report

After implementation, provide a concise report.

```md
## Implementation Summary

- Asset:
- Generator:
- Dimensions:
- Voxel Size:
- Density:
- Grid Dimensions:
- Detail Level:
- Seed:

## Geometry

- Primary components:
- Secondary components:
- Tertiary details:

## Optimization

- Meshing:
- Instancing:
- Material reuse:
- Geometry reduction:

## Validation

- Configuration tests:
- Geometry tests:
- Visual inspection:
- Performance measurements:

## Remaining Issues

- Known limitations:
- Recommended improvements:
```

Never report tests, visual inspection, or performance measurements as successful unless they were actually performed.

---

# Final Objective

Build procedural voxel assets that are:

- Detailed without being noisy.
- High quality without unnecessary geometry.
- Configurable without inconsistent dimensions.
- Deterministic and reusable.
- Resolution-aware and performance-conscious.
- Visually validated and ready for integration into Three.js games.

**Bounds define the size. Density defines the resolution. Detail level defines the artistic complexity.**