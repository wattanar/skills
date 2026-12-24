# Prompt translation examples
"Make it more detailed" -> preserve silhouette and style; add secondary geometry at recognizable joints, edges and components; increase local density only within triangle cap; compare gameplay renders.
"Make it less blocky" -> refine curved cross-sections, taper forms, use selective bevels and appropriate normals; do not globally subdivide.
"Make it look like PS1" -> coarse mesh, intentional facets, low-resolution textures and optional renderer effects; specify which effects are required.
"Make it game ready" -> target-engine units, pivot, triangle budget, materials, UVs, collision, export and import verification; rig/LOD only as appropriate.
"Make a military truck" -> identify cab, chassis, cargo bed, wheel assemblies and readable silhouette; choose dimensions and style, separate wheel pivots, specify collision and budget; execute.

"Make it for Unity" or "Make it for Unreal Engine" -> identify the target project and import settings. Use an authored asset unless the request or project calls for procedural generation. For runtime meshes, confirm available APIs, plugins and build targets first.

Specification template: subject / usage / modeling backend / target engine and version / style / dimensions / camera / primary-secondary-tertiary forms / triangle cap / local density / materials / UV / pivot / rig / collision / LOD / export / acceptance tests / assumptions. Keep it concise; do not require user approval for ordinary reversible choices. Ask before destructive edits or materially ambiguous requirements. Execute after rewriting.
