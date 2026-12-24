# Game-ready export and import

Use the project's established importer and presets. Preserve `.blend` or procedural source. Package textures with portable paths; verify material assignments after import rather than assuming shader graphs transfer. For direct-engine generation, apply the same scene checks without requiring an interchange file.

| Target | Default scene convention | Typical interchange |
|---|---|---|
| Three.js / Godot | Y-up, usually meters; verify model forward in the project | GLB |
| Unity | Y-up, +Z forward, 1 unit per meter | FBX |
| Unreal Engine | Z-up, +X forward, 1 unit per centimeter | FBX |

Blender is Z-up; glTF is Y-up. Start with real-world dimensions and convert units and axes once across the exporter and importer. Test a known dimension and an asymmetric forward marker. A 2 m door should measure 2 Unity units or 200 Unreal units at default scale. Check for mirrored faces and unintended negative scale. Keep functional pivots (feet, hinge, wheel axle) and moving parts intact.

GLB supports meshes, materials, skins and animations; confirm importer support for the required features before choosing it for Unity or Unreal. OBJ is geometry-focused and does not preserve rigs or full PBR. Do not assume any file alone configures collision or LOD switching.

## Unity

1. Import under the project's `Assets/` convention. Inspect Model Importer unit conversion, scale factor, axis conversion, normals and tangents. Check rig type and animation clips for skinned assets. Preserve existing `.meta` files on updates.
2. Check material slots and textures against the active render pipeline. Verify the prefab at unit scale, including child pivots. Use primitive or compound colliders where possible; use a convex `MeshCollider` when required for dynamic rigidbodies.
3. Check `LODGroup` renderer assignments and screen-relative transitions. Test collisions and moving parts in Play Mode.

## Unreal Engine

1. Use the project's FBX or Interchange settings. Import fixed geometry as a Static Mesh and skinned geometry as a Skeletal Mesh with the intended skeleton. Preserve separate parts when their pivots must move independently.
2. Inspect normals, tangents, material slots and texture assignments. Verify lightmap UVs and channel selection if using baked lighting. For custom convex FBX collision on a Static Mesh, name hulls `UCX_<RenderMeshName>_00`, `_01`, etc. and verify simple collision in the Static Mesh Editor. Use a Physics Asset for skeletal collision when needed.
3. Check LOD screen sizes and test transitions, collision and orientation in Play In Editor. For runtime-generated geometry, check component collision directly rather than relying on FBX naming.

## Verification

Use simplified primitive or convex collision for moving objects; reserve concave collision for supported static cases. For rigs, validate normalized weights, joint indices, influence limits and representative poses. Re-import or instantiate the asset and compare bounds, triangle counts per LOD, transforms and materials with the specification. Record format, engine and importer versions, settings, output paths and evidence. Mark unavailable engine or visual checks `UNVERIFIED`; a successful Blender round trip is not an engine test.
