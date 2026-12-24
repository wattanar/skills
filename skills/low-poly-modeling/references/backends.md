# Backend implementation
Blender: inspect version with blender --version. Run scripts with `blender -b -t 4 --python build.py` (use project-specific paths). Use bpy mesh.from_pydata or bmesh for custom geometry, modifiers for controlled bevel/mirror, explicit transforms and object names. Evaluate via depsgraph and call calc_loop_triangles on evaluated meshes; clear temporary meshes. Use `bpy.ops.export_scene.gltf` for GLB or `bpy.ops.export_scene.fbx` for FBX. Check exporter availability and version-specific arguments against the target [import pipeline](game-ready-export.md). Save .blend separately. Render with cameras and lights in a reproducible script. Avoid context-sensitive operators where direct data API works.

Three.js: create BufferGeometry with position, index, normal and UV attributes; ensure consistent winding and valid indices. Use computeVertexNormals only when its smoothing behavior is intended; duplicate vertices at hard edges or use non-indexed geometry for per-face normals. Compute bounds, use MeshStandardMaterial or style-appropriate materials, Group for pivots, InstancedMesh for repeated assets. Use project-compatible GLTFExporter for offline export where available; test in a browser with the actual renderer. Dispose unused geometry/materials.

Godot 4: use SurfaceTool or ArrayMesh with vertex, normal, UV and index arrays. Godot uses clockwise front-face winding; verify culling rather than blindly copying Three.js indices. Use MeshInstance3D, Node3D pivots, StandardMaterial3D and MultiMesh for repeated assets. Save scenes/resources with ResourceSaver where appropriate; provide scripts and integration steps. Use headless engine checks for import and runtime errors, but rendered inspection requires a working renderer. Check actual version APIs before writing.

## Unity (C#)

- Check `ProjectSettings/ProjectVersion.txt`, `Packages/manifest.json` and the active render pipeline. Use materials compatible with Built-in, URP or HDRP as configured.
- For procedural geometry, build a `Mesh` with positions, UVs, normals and clockwise front faces. Split vertices at hard edges and UV seams. Set `indexFormat` before assigning indices if 32-bit indices are needed and supported; otherwise split large meshes. Set submeshes to match material slots, calculate tangents for normal maps and update bounds after vertex changes.
- Assign the mesh through `MeshFilter` and `MeshRenderer`. Reuse shared meshes for identical instances; never mutate imported shared assets unintentionally. Release owned runtime meshes when replaced or destroyed. Keep `UnityEditor` asset and prefab creation code out of player builds.
- Provide a component and example GameObject or prefab setup. Test in Play Mode, including regeneration and cleanup for dynamic meshes.

## Unreal Engine (C++ or Blueprints)

- Check the `.uproject`, engine version, enabled plugins and module dependencies. Prefer imported Static Mesh assets for fixed geometry. For runtime generation, use the project's existing mesh API; do not silently enable plugins.
- If the Procedural Mesh Component plugin is available, use `UProceduralMeshComponent` in C++ or **Create Mesh Section** in Blueprints. For C++, declare the `ProceduralMeshComponent` module dependency. Supply local-space vertices, triangle index triples and matching per-vertex normals, UVs and tangents. Use a section per material and assign materials by section index. Verify face culling in the engine.
- With an existing Geometry Script workflow, check that the required `UDynamicMesh` operations support the target build. Do not depend on editor-only asset creation at runtime. Avoid rebuilding collision every frame.
- Provide an Actor or Blueprint setup. Test in Play In Editor and, for runtime features, a packaged build when available. Report each result separately.

For all backends: deterministic generation, named parts, explicit dimensions, no hidden dependencies, and reproducible commands. Choose one primary backend per task unless parity is requested.
