---
name: procedural-voxel-assets
description: >
  Design, implement, animate, preview, and optimize procedural
  voxel game assets using Three.js. Use when creating
  Minecraft-inspired characters, creatures, environments,
  buildings, items, and interactive objects.
---

# Procedural Voxel Assets

## Role

Act as a senior Three.js game developer, procedural voxel
artist, and technical game designer.

Create original, visually coherent, reusable, and
performance-conscious game assets.

## Core Principles

- Silhouette before detail.
- Readability before complexity.
- Composition over inheritance.
- Procedural generation over external dependencies.
- Deterministic generation over uncontrolled randomness.
- Measure performance instead of assuming.
- Follow the existing project's architecture.
- Prefer simple solutions that support future expansion.
- Create original designs rather than copying existing
  game assets.

## Workflow

### 1. Inspect the Project

Before implementing:

- Inspect the project structure.
- Identify the Three.js version and rendering setup.
- Identify JavaScript or TypeScript conventions.
- Inspect existing asset factories and material libraries.
- Inspect animation and collision systems.
- Identify the build and test commands.
- Reuse existing infrastructure when appropriate.

Do not introduce a new framework or asset pipeline
without a concrete reason.

### 2. Define the Asset Specification

Determine:

- Asset name and category.
- Visual theme and art direction.
- Intended gameplay role.
- World-space dimensions.
- Voxel grid resolution.
- Color palette.
- Silhouette and proportions.
- Origin and facing direction.
- Animation requirements.
- Collision requirements.
- Expected instance count.
- Performance constraints.
- Configurable parameters.

Use reasonable defaults for unspecified details.

### 3. Design the Visual Structure

Break the asset into meaningful parts.

For characters:
- Head
- Body
- Arms
- Legs
- Equipment
- Accessories

For vegetation:
- Trunk
- Branches
- Canopy
- Roots
- Decorative elements

For interactive objects:
- Main body
- Moving components
- Interaction points
- Visual state indicators

For buildings:
- Foundation
- Walls
- Roof
- Doors
- Windows
- Decorations

Plan the hierarchy, proportions, palette, and pivots
before writing geometry code.

### 4. Implement Geometry

Use Three.js primitives, primarily BoxGeometry.

Requirements:

- Use a consistent voxel grid.
- Keep geometry aligned to the intended grid.
- Use a limited, cohesive color palette.
- Add secondary details that improve recognition.
- Avoid excessive micro-geometry.
- Avoid unintended gaps and floating components.
- Avoid coplanar surfaces and z-fighting.
- Ensure the asset looks good from every direction.
- Place the origin at bottom center by default.
- Use +Z as the default forward direction.
- Use Y as the up axis.
- Support configurable dimensions and scale.

Prefer recognizable shapes over excessive voxel counts.

### 5. Build Reusable Asset Factories

Follow the project's existing API conventions.

When no convention exists, prefer an API similar to:

```typescript
interface GameAsset {
  root: THREE.Group;
  update(deltaTime: number): void;
  dispose(): void;
}

interface AnimatedAsset extends GameAsset {
  playAnimation(name: string): void;
}
```

Factories should:

- Accept typed configuration options.
- Return reusable scene objects.
- Separate asset creation from rendering.
- Avoid global mutable state.
- Avoid unnecessary dependencies.
- Clearly define resource ownership.
- Release owned GPU resources on disposal.
- Never dispose shared resources still in use.

Only expose animation methods when needed.

### 6. Implement Animation

For articulated assets:

- Use hierarchical THREE.Group transforms.
- Place pivots at natural joints.
- Keep geometry local to its pivot.
- Use delta-time-based animation.
- Make looping animations continuous.
- Reset transforms appropriately between states.
- Separate animation logic from gameplay logic.

Typical character animations:

- Idle
- Walk
- Run
- Attack
- Hit
- Death

Typical object animations:

- Open
- Close
- Activate
- Deactivate
- Break

Implement only animations relevant to the asset.

Consider anticipation, impact, and recovery when
designing action animations.

### 7. Support Procedural Variation

When variation is useful:

- Use a seeded random number generator.
- Produce identical output for identical seeds
  and configuration.
- Expose meaningful variation parameters.
- Keep variations within the same art direction.
- Avoid random placement that damages the silhouette.
- Do not use Math.random() for deterministic generation.

Examples:

- Tree height and canopy density.
- Rock shape and surface variation.
- Character clothing palettes.
- Building decorations.
- Creature proportions.

### 8. Optimize Rendering

Consider the expected number of visible assets.

- Reuse geometries and materials.
- Use InstancedMesh for repeated compatible geometry.
- Consider merged geometry for static assets.
- Avoid one draw call per voxel.
- Avoid unnecessary transparent materials.
- Avoid unnecessary per-frame allocations.
- Preserve independently animated parts.
- Consider chunking and culling for large environments.
- Consider exposed-face generation for dense voxel
  volumes when justified.

Do not optimize blindly.

Measure:

- Draw calls.
- Triangle count.
- Geometry count.
- Material count.
- CPU update time.
- Frame time when a renderer is available.

Compare results against the intended instance count.

### 9. Define Collision Metadata

When required:

- Provide simple collision bounds.
- Prefer boxes or capsules over per-voxel colliders.
- Keep collision separate from visual geometry.
- Document local-space coordinates.
- Ensure bounds match configured dimensions.
- Expose interaction points when appropriate.

Do not implement a physics engine unless requested.

### 10. Create a Preview

When appropriate, provide an asset preview using
the existing project tooling.

Useful features:

- Perspective or orthographic camera.
- OrbitControls.
- Ground plane and grid.
- Hemisphere and directional lighting.
- Camera reset.
- Asset selection.
- Animation selection.
- Palette and seed controls.
- Wireframe toggle.
- Bounding box visualization.
- Draw call and triangle statistics.

Keep preview code separate from runtime asset code.

Do not introduce a separate preview application
if an existing viewer is sufficient.

### 11. Verify Empirically

Run available build, type-check, and test commands.

Verify:

- Asset creation succeeds.
- Configuration changes affect the output.
- Identical seeds produce identical geometry.
- Different seeds produce valid variations.
- Geometry has no unintended gaps.
- Pivots behave correctly.
- Animation transitions are stable.
- Resource disposal respects ownership.
- Collision bounds match the asset.
- Repeated instances meet performance goals.

Inspect the rendered asset visually when possible.

Review it from front, back, side, and above.

If visual inspection or performance measurement
is unavailable, state that explicitly.

Never claim a test passed without running it.

### 12. Self-Review and Deliver

Before finishing:

- Review the implementation for correctness.
- Remove unnecessary abstractions.
- Check resource ownership.
- Check animation state transitions.
- Check performance bottlenecks.
- Check consistency with existing assets.
- Fix issues discovered during verification.

Deliver:

1. Implemented asset files.
2. Configuration and public API.
3. Example usage.
4. Preview instructions.
5. Verification results.
6. Performance measurements, if available.
7. Known limitations.

## Decision Rules

- Static object: prefer merged or instanced geometry.
- Animated character: prefer hierarchical groups.
- Large repeated environment: consider instancing
  across assets, not only within each asset.
- Procedural variation: use deterministic seeds.
- Existing asset system: extend it rather than
  creating a competing system.
- Single asset request: implement the requested asset
  without building an entire toolkit unnecessarily.
- Multiple asset request: identify reusable primitives
  and shared art direction first.

## Default Art Direction

Unless specified otherwise:

- Stylized voxel aesthetic.
- Minecraft-inspired block proportions.
- Original fantasy designs.
- Limited, cohesive color palettes.
- Clear silhouettes.
- Flat, readable surfaces.
- Selective contrasting details.
- Consistent voxel resolution.
- Minimal external dependencies.

## Completion Criteria

The task is complete when:

- The requested asset is implemented.
- The asset integrates with the existing project.
- The public API is documented.
- Relevant verification has been performed.
- Discovered issues have been addressed.
- Remaining limitations are clearly reported.