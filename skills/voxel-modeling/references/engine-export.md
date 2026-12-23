# Engine Export and Integration

## Engine-neutral source of truth

Keep a reproducible source:
- Blender `.blend` plus Python generator;
- MagicaVoxel `.vox` plus any generator;
- engine-native procedural scene/script;
- another editable project format already used by the team.

Do not treat a triangulated export as the only source if the asset is expected to be revised.

## Interchange formats

| Format | Useful for | Watch-outs |
|---|---|---|
| `.vox` | Editable voxel model workflows | Importer availability and palette/material mapping vary |
| `.glb` / `.gltf` | Broad engine interchange | Verify materials, texture references, transforms, animation |
| `.fbx` | Common DCC-to-engine pipeline | Axis, scale, smoothing, material and animation settings |
| `.obj` | Simple static geometry | No robust material/animation/scene semantics |
| `.ply` | Geometry/color interchange | Engine support and material behavior vary |

Choose the format supported by the actual project. Do not export every format by default.

## Common integration requirements

- **Units:** use project units; document conversion if DCC and engine differ.
- **Axes:** confirm up axis and forward axis. Do not assume every engine uses the same convention.
- **Origin/pivot:** place at a useful gameplay reference point (ground center, grip, hinge, wheel axle, modular corner).
- **Transforms:** apply or intentionally preserve scale/rotation according to project conventions.
- **Normals:** verify face orientation and shading. Flat voxel faces usually need crisp normals.
- **Materials:** preserve role mapping, material slots, texture paths, and color space.
- **Collision:** create simple collision proxies; do not use detailed render geometry as collision unless appropriate.
- **LODs:** add only when screen size and project performance needs justify them.
- **Animation:** define pivots, hierarchy, naming, and rest pose before export.
- **Naming:** stable, engine-safe names; avoid spaces and ambiguous duplicates.

## Godot

- Inspect the project's Godot version and import settings.
- `.glb` is a practical general-purpose 3D interchange format.
- Verify scale, axis, material import, mesh resource settings, collision generation, and scene placement.
- If using `.vox`, confirm the exact importer/plugin and version; do not assume built-in support.
- Test in a real scene with project lighting and camera.

## Unity

- Inspect Unity version, render pipeline, and asset conventions.
- `.fbx` is common; `.glb` requires a suitable importer/workflow.
- Verify prefab structure, material assignment, scale, pivot, colliders, and LOD setup.
- Test with the project's render pipeline and lighting.

## Unreal Engine

- Inspect engine version and import pipeline.
- `.fbx` is a common static-mesh interchange path.
- Verify import scale, axis conversion, normals, material slots, collision naming/setup, LODs, and project-specific Nanite policy.
- Test in a representative level.

## Three.js

- `.glb`/glTF is usually a practical runtime format.
- Verify loader path, material appearance, color space, transforms, origin, texture loading, and animation clips.
- Use instancing or merged geometry when many repeated voxel parts would otherwise create excessive draw calls.
- Consider mesh merging and LOD only after measuring actual scene cost.

## Export checklist

Record exact tool/version, export settings, output path, and import settings. Re-import the exported file into a clean test scene when possible; do not validate only the source scene.
