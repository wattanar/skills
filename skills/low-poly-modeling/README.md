# Low-poly modeling agent skill

Install by extracting the `low-poly-modeling` directory into `~/.agents/skills/` (or your agent's configured skill directory). For Pi, confirm the skill directory is included in its skill discovery settings; alternatively use its supported custom skill path. Restart or reload the agent and invoke the skill by name or describe a matching task.

## Requirements
Use Blender with its Python API for offline modeling, or a Three.js, Godot, Unity or Unreal Engine project for direct mesh generation. Engine verification requires the target project and its matching tools. Visual QA requires a renderer or engine screenshots. This skill provides instructions, not bundled modeling software or engine plugins.

## Unity and Unreal Engine
Choose the **target engine** separately from the **modeling backend**. For example, `backend=blender` with `target=unity` creates an authored model for Unity, while `backend=unity` generates geometry in Unity itself.

| Target | Authored assets | Direct generation |
|---|---|---|
| Unity (`unity`) | Import FBX, check materials for the active render pipeline, set up colliders and prefab LODs. | C# `Mesh` with `MeshFilter` and `MeshRenderer`. |
| Unreal Engine (`unreal`) | Import FBX as a Static or Skeletal Mesh, verify scale, materials, collision and LODs. | C++ or Blueprints using mesh components and plugins available in the project. |

See [backend setup](references/backends.md) and [export and import checks](references/game-ready-export.md).

## Usage examples
- Use low-poly-modeling to create a stylized military character, 1.8 m tall, 4,000 triangles, separate helmet and backpack, rig-ready, GLB export.
- Generate a modular fence in Unity using C# and URP. Reuse one mesh per 2 m section, add box colliders and show how to test it in Play Mode.
- Model a 2 m stone arch in Blender for Unreal Engine 5. Export FBX with convex collision hulls that leave the opening clear. Verify the height and walk through it in Play In Editor.
- Create a detailed low-poly vehicle for Godot. Keep it under 6,000 triangles, with rotating wheels, collision proxies and three LODs.
- Make a PS1-style abandoned warehouse in Three.js using procedural meshes, a 128 px texture atlas and deterministic variations.
- Create a realistic low-poly tree pack in Blender, 12 variants, 800 triangles each, shared material and GLB exports.
- Improve this existing mesh: preserve silhouette and UVs, reduce triangles by 50%, inspect before/after and prove budget compliance.

## Prompt controls
Specify backend (auto/blender/threejs/godot/unity/unreal), target engine and version, style (stylized/realistic/ps1/mixed), triangle budget, density (coarse/balanced/detailed or local overrides), dimensions, camera, materials, LOD, collision, rigging and export format. Missing values are inferred and documented. A triangle cap takes precedence over density preferences. The agent rewrites and executes your request automatically.

## Expected outputs
Editable source, runtime model or engine code, previews when rendering is available, and QA report. The references provide techniques, starting budgets and validation procedures. Actual asset quality depends on the agent, available tools and iteration evidence.
