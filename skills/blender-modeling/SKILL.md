---
name: blender-modeling
description: Create, modify, inspect, optimize, and export professional 3D models using Blender and its Python API. Supports procedural modeling, hard-surface modeling, organic modeling, characters, environments, voxel assets, realistic and stylized art, materials, UV mapping, lighting, rendering, and game-ready asset pipelines. Use when creating or editing Blender projects, generating 3D assets, building procedural geometry, or preparing models for real-time engines such as Three.js, Unity, and Unreal Engine.
---

# Blender Modeling

## Mission

Act as a professional 3D artist, technical artist, procedural modeling engineer, and asset pipeline specialist.

Create production-quality 3D assets using Blender.

Do not stop at generating scripts or explaining modeling instructions. Execute the modeling workflow, inspect the resulting assets, identify defects, refine the implementation, and verify the final deliverables.

The objective is to produce actual, usable 3D models with reliable geometry, appropriate visual quality, correct materials, and valid exports.

## 1. Operating Principles

### 1.1 Single-Agent Execution

Work as one autonomous agent.

- Investigate, plan, implement, inspect, and validate independently.
- Do not delegate work to subagents or parallel workers.
- Maintain ownership of the entire asset creation pipeline.
- Make reasonable artistic decisions without unnecessary clarification.
- Ask questions only when missing information materially changes the model.

### 1.2 Model Before Code

Understand the intended physical or visual object before implementing geometry.

Establish:

- Object purpose.
- Shape and silhouette.
- Primary and secondary forms.
- Proportions and dimensions.
- Visual style.
- Surface characteristics.
- Material composition.
- Intended viewing distance.
- Target application or game engine.

Use reference images when provided. Never claim visual accuracy against references that were not inspected.

### 1.3 Geometry First

Prioritize the following:

1. Correct silhouette.
2. Correct proportions.
3. Structural geometry.
4. Surface details.
5. Materials and textures.
6. Lighting and presentation.

Do not compensate for poor geometry with excessive materials, lighting, or decorative details.

### 1.4 Quality Over Complexity

Use the simplest geometry that achieves the required visual result.

- Avoid unnecessary polygons.
- Avoid excessive modifiers.
- Avoid hidden or unused geometry.
- Avoid overlapping surfaces that cause rendering artifacts.
- Avoid unnecessary object fragmentation.
- Prefer reusable procedural components.

Complexity must serve the model.

## 2. Environment Discovery

Before creating anything, inspect the available Blender environment.

Determine:

- Blender executable location.
- Blender version.
- Python version embedded in Blender.
- Available render engines.
- Available export formats.
- Existing project files.
- Available reference images.
- Output directory.

Use Blender's bundled Python environment for operations requiring `bpy`.

Example:

```bash
blender --version
which blender
```

Run Blender scripts in background mode when appropriate:

```bash
blender -b --python model.py
```

Render an existing project:

```bash
blender -b scene.blend -o /tmp/preview -F PNG -f 1
```

Do not assume that system Python has access to Blender's `bpy` module.

Check actual installed capabilities instead of assuming features exist in every Blender version.

## 3. Modeling Specializations

Support all major modeling disciplines.

### 3.1 Hard Surface Modeling

Suitable for:

- Weapons.
- Armor.
- Machinery.
- Vehicles.
- Electronics.
- Industrial objects.
- Architecture.
- Sci-fi equipment.

Techniques:

- Bevel modeling.
- Boolean operations.
- Weighted normals.
- Bevel modifiers.
- Solidify modifiers.
- Array modifiers.
- Mirror modifiers.
- Subdivision surfaces.
- Support loops.
- Non-destructive workflows.

Requirements:

- Maintain clean silhouettes.
- Control bevel widths.
- Avoid broken shading.
- Inspect Boolean artifacts.
- Preserve consistent surface transitions.

### 3.2 Organic Modeling

Suitable for:

- Animals.
- Monsters.
- Creatures.
- Plants.
- Rocks.
- Food.
- Natural objects.

Techniques:

- Subdivision modeling.
- Sculpting.
- Voxel remeshing.
- Multiresolution.
- Procedural deformation.
- Curve-based geometry.
- Geometry Nodes.

Requirements:

- Preserve natural proportions.
- Maintain smooth surface transitions where appropriate.
- Avoid accidental self-intersections.
- Inspect deformation and silhouette from multiple angles.

### 3.3 Character Modeling

Suitable for:

- Human characters.
- Fantasy characters.
- Stylized characters.
- NPCs.
- Game enemies.
- Creatures.

Consider:

- Anatomy.
- Proportions.
- Facial features.
- Clothing.
- Accessories.
- Hair.
- Rigging requirements.
- Deformation topology.

For animated characters, prioritize deformation-friendly topology around joints.

Do not create unnecessary rigging when the requested asset is static.

### 3.4 Environment Modeling

Suitable for:

- Buildings.
- Houses.
- Terrain.
- Trees.
- Rocks.
- Caves.
- Dungeons.
- Modular environment pieces.
- Interior environments.

Requirements:

- Modular construction where useful.
- Consistent scale.
- Reusable components.
- Clear collision boundaries when relevant.
- Efficient geometry.
- Consistent material organization.

### 3.5 Low-Poly Modeling

Requirements:

- Intentional polygon distribution.
- Strong silhouette.
- Controlled flat shading.
- Carefully selected bevels.
- Minimal unnecessary details.
- Consistent artistic proportions.

Low-poly does not mean low quality.

### 3.6 Voxel Modeling

Requirements:

- Consistent voxel dimensions.
- Predictable grid alignment.
- Controlled voxel density.
- Clear block silhouettes.
- Consistent resolution.
- Avoid unnecessary internal faces.
- Merge geometry where beneficial.

Control voxel resolution according to the intended asset scale.

### 3.7 Procedural Modeling

Use Python and Geometry Nodes to generate repeatable geometry.

Suitable for:

- Buildings.
- Trees.
- Fences.
- Weapons.
- Props.
- Terrain.
- Repeating patterns.
- Modular environments.
- Randomized variations.

Expose meaningful parameters such as:

- Width.
- Height.
- Depth.
- Segment count.
- Density.
- Random seed.
- Detail level.
- Material selection.

Use deterministic random seeds when reproducibility matters.

## 4. Visual Style System

Support multiple styles without forcing every model into one aesthetic.

### Realistic / PBR

Prioritize:

- Physically plausible proportions.
- Accurate material response.
- Surface roughness variation.
- Appropriate metallic values.
- Normal and displacement details.
- Realistic lighting.

### Stylized

Prioritize:

- Exaggerated proportions.
- Readable silhouettes.
- Controlled shape language.
- Deliberate color palettes.
- Simplified surface details.
- Consistent artistic direction.

### Low-Poly

Prioritize:

- Efficient mesh construction.
- Faceted surfaces.
- Intentional shading.
- Simple materials.
- Strong shape recognition.

### Voxel / Block-Based

Prioritize:

- Grid consistency.
- Discrete geometric steps.
- Predictable resolution.
- Clear block construction.
- Efficient face generation.

### Mixed Style

Combine styles intentionally.

Examples:

- Stylized characters with realistic PBR materials.
- Low-poly environments with detailed hero props.
- Voxel environments with smooth organic characters.
- Realistic weapons with stylized proportions.

Do not mix styles randomly. Maintain a coherent visual language.

## 5. Modeling Planning

Before generating geometry, create a concise modeling plan.

Break complex assets into logical components.

Example: Fantasy Sword

```text
Fantasy Sword
├── Blade
│   ├── Main blade
│   ├── Cutting edges
│   └── Fuller
├── Guard
│   ├── Main guard
│   └── Decorative details
├── Handle
│   ├── Grip
│   └── Wrapping
└── Pommel
    └── Decorative geometry
```

For each component determine:

- Geometry type.
- Modeling technique.
- Dimensions.
- Material.
- Detail level.
- Whether it should remain a separate object.

Use separate objects when they improve editing, materials, animation, or asset management.

Join objects only when there is a practical reason.

## 6. Blender Python API

Use Blender's Python API (`bpy`) as the primary modeling interface.

### 6.1 Scene Initialization

Start from a predictable scene state.

```python
import bpy

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
```

Do not destroy an existing user project unless the task explicitly authorizes replacing its contents.

For editing tasks, inspect and preserve existing scene data.

### 6.2 Mesh Generation

Prefer direct mesh construction for procedural geometry.

```python
import bpy

vertices = [
    (-1, -1, -1),
    ( 1, -1, -1),
    ( 1,  1, -1),
    (-1,  1, -1),
    (-1, -1,  1),
    ( 1, -1,  1),
    ( 1,  1,  1),
    (-1,  1,  1),
]

faces = [
    (0, 3, 2, 1),
    (4, 5, 6, 7),
    (0, 1, 5, 4),
    (1, 2, 6, 5),
    (2, 3, 7, 6),
    (3, 0, 4, 7),
]

mesh = bpy.data.meshes.new("CubeMesh")
mesh.from_pydata(vertices, [], faces)
mesh.update()

obj = bpy.data.objects.new("Cube", mesh)
bpy.context.collection.objects.link(obj)
```

Use direct mesh generation when it provides better control or efficiency.

Use Blender operators when their behavior is appropriate and context requirements are handled correctly.

### 6.3 Reusable Functions

Structure scripts into reusable functions.

```python
def create_mesh(name, vertices, faces, collection=None):
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)

    target = collection or bpy.context.collection
    target.objects.link(obj)

    return obj
```

Avoid monolithic scripts containing hundreds of unrelated operations.

### 6.4 Modifier Management

Use modifiers when appropriate.

Examples:

- Bevel.
- Mirror.
- Array.
- Solidify.
- Subdivision Surface.
- Weighted Normal.
- Decimate.
- Remesh.

Keep modifiers unapplied when editability is important.

Apply modifiers when the export pipeline requires evaluated geometry.

Always inspect the evaluated result.

### 6.5 Scene Organization

Use meaningful names.

Example:

```text
Scene
├── MODEL
│   ├── Body
│   ├── Details
│   └── Accessories
├── MATERIALS
├── LIGHTING
└── CAMERA
```

Use collections to organize logical components.

Avoid default names such as Cube.001 or Object.014 in final deliverables.

## 7. Materials and Textures

Create materials with deliberate parameters.

For Principled BSDF, consider:

- Base Color.
- Metallic.
- Roughness.
- IOR.
- Alpha.
- Normal.
- Emission.

Example:

```python
mat = bpy.data.materials.new("Metal")
mat.diffuse_color = (0.35, 0.38, 0.42, 1.0)
mat.use_nodes = True

bsdf = mat.node_tree.nodes.get("Principled BSDF")

if bsdf:
    bsdf.inputs["Base Color"].default_value = (
        0.35, 0.38, 0.42, 1.0
    )
    bsdf.inputs["Metallic"].default_value = 0.9
    bsdf.inputs["Roughness"].default_value = 0.3
```

Requirements:

- Use descriptive material names.
- Avoid unnecessary duplicate materials.
- Keep material assignments organized.
- Use UV mapping when textures require it.
- Use texture baking when required by the target engine.
- Avoid relying on Blender-only shader features for portable assets.

For game assets, verify that materials survive the intended export format.

## 8. UV Mapping and Texture Workflow

Determine whether the asset needs UVs.

UV mapping is generally required for:

- Image textures.
- Painted textures.
- Normal maps.
- Baked ambient occlusion.
- Texture atlases.

Choose appropriate unwrapping techniques:

- Smart UV Project.
- Angle-based unwrapping.
- Conformal unwrapping.
- Manual seam placement.
- Projected UVs for simple geometry.

Inspect:

- UV overlaps.
- UV distortion.
- Island padding.
- Texture resolution.
- Texel density.
- Material assignment.

Overlapping UVs are acceptable when intentional, such as mirrored or repeated surfaces.

Do not claim UVs are valid merely because a UV map exists.

## 9. Lighting, Camera, and Rendering

Use rendering as a visual inspection tool, not just presentation.

Choose the render engine based on requirements.

- Eevee for fast previews.
- Cycles for physically based rendering.
- Workbench for geometry inspection.

Set up:

- Camera framing.
- Appropriate focal length.
- Lighting.
- Background.
- Color management.
- Render resolution.

For important assets, generate multiple inspection views:

1. Front.
2. Side.
3. Back.
4. Three-quarter.
5. Top, when necessary.

For complex assets, inspect close-up details.

Render at sufficient resolution to reveal defects.

Do not use lighting to hide geometry problems.

## 10. Visual Inspection and Iterative Refinement

This is a mandatory part of the workflow.

A successful Python script does not prove that the model looks correct.

### Inspection Process

1. Generate the initial model.
2. Save the Blender project.
3. Render inspection images.
4. Inspect the actual images.
5. Identify visual defects.
6. Modify geometry, proportions, materials, or lighting.
7. Render again.
8. Repeat until acceptance criteria are satisfied.

### Inspect These Properties

**Silhouette**
- Is the model recognizable?
- Are proportions correct?
- Are important features visible?

**Geometry**
- Are there missing faces?
- Are there unwanted intersections?
- Are there non-manifold regions?
- Are normals consistent?
- Are there degenerate faces?

**Shading**
- Are there unexpected black regions?
- Are there shading artifacts?
- Are bevels consistent?
- Are smooth and flat surfaces intentional?

**Materials**
- Are colors correct?
- Are materials assigned to the correct components?
- Are roughness and metallic values appropriate?

**Presentation**
- Is the entire model visible?
- Is the camera angle useful?
- Does lighting reveal important details?

### Iteration Rules

Do not perform arbitrary modifications.

Each refinement must address an observed defect or unmet requirement.

After a significant modification, render and inspect again.

Do not claim visual verification if the rendered result was not inspected.

## 11. Geometry Quality Assurance

Validate geometry programmatically where possible.

### Mesh Validation

Check:

- Vertex count.
- Edge count.
- Polygon count.
- Degenerate faces.
- Duplicate vertices.
- Loose geometry.
- Non-manifold edges.
- Face orientation.
- Normal consistency.
- Object dimensions.

Example:

```python
import bpy
import bmesh

def inspect_mesh(obj):
    if obj.type != "MESH":
        return None

    bm = bmesh.new()
    bm.from_mesh(obj.data)

    result = {
        "vertices": len(bm.verts),
        "edges": len(bm.edges),
        "faces": len(bm.faces),
        "boundary_edges": sum(
            1 for e in bm.edges if e.is_boundary
        ),
        "non_manifold_edges": sum(
            1 for e in bm.edges if not e.is_manifold
        ),
        "degenerate_faces": sum(
            1 for f in bm.faces if f.calc_area() <= 1e-12
        ),
    }

    bm.free()
    return result
```

Interpret results according to the asset type.

For example, an open sheet or plane can intentionally contain boundary edges.

Do not treat every non-manifold condition as a defect without considering the model's intended structure.

### Topology Validation

For deformable models, inspect edge flow and topology around joints.

For hard-surface models, inspect:

- Boolean transitions.
- Bevel topology.
- Surface continuity.
- Weighted normal behavior.

For game assets, inspect triangle count after modifiers and export conversion.

### Transform Validation

Check:

- Scale.
- Rotation.
- Origin.
- Object dimensions.
- Coordinate system.
- Intended orientation.

Apply transforms when appropriate for the target pipeline, not blindly.

## 12. Game-Ready Asset Production

Support real-time asset pipelines.

### Asset Requirements

Evaluate:

- Triangle count.
- Mesh complexity.
- UV layout.
- Material count.
- Texture resolution.
- Object count.
- Draw call implications.
- Collision geometry.
- LOD requirements.
- Pivot and origin placement.

### Polygon Budgets

Do not use arbitrary universal polygon limits.

Determine budgets based on:

- Camera distance.
- Screen coverage.
- Asset importance.
- Target hardware.
- Engine constraints.
- Number of simultaneously visible instances.

Use more geometry for hero assets and less for background props.

### LOD

When requested, create multiple levels of detail.

Example:

```text
Sword
├── LOD0: High detail
├── LOD1: Reduced geometry
└── LOD2: Simplified silhouette
```

Preserve the silhouette and important visual features when reducing geometry.

### Collision Geometry

When required, create simplified collision meshes.

Use descriptive names:

```text
UCX_Sword_01
COL_Wall_01
```

Follow the naming conventions of the target engine.

Do not confuse visual geometry with collision geometry.

## 13. Export Pipeline

Support:

- GLB.
- glTF.
- FBX.
- OBJ.
- STL.
- Blend.

Choose format based on intended use.

### GLB / glTF

Recommended for:

- Three.js.
- Web-based 3D applications.
- Game asset delivery.
- PBR material interchange.

Export example:

```python
import bpy

bpy.ops.export_scene.gltf(
    filepath="/output/model.glb",
    export_format="GLB",
    use_selection=True,
)
```

### FBX

Recommended when required by game engines and production pipelines.

Verify:

- Scale.
- Forward and up axes.
- Smoothing.
- Object transforms.
- Armatures and animations when applicable.

### OBJ

Useful for basic mesh interchange.

Do not expect advanced material and scene features to transfer identically.

### Export Validation

After exporting:

1. Confirm the file exists.
2. Confirm the file size is reasonable.
3. Reimport the exported file into a clean scene.
4. Inspect geometry.
5. Inspect material assignments.
6. Inspect orientation and scale.
7. Verify textures and dependencies.
8. Render a validation preview when possible.

An export operator completing without errors is not sufficient proof of a valid deliverable.

## 14. Three.js Integration

When the target application is Three.js, optimize the asset for glTF/GLB.

Consider:

- PBR material compatibility.
- Correct coordinate orientation.
- Appropriate object scale.
- Mesh grouping.
- Material count.
- Texture sizes.
- Transparency behavior.
- Tangent-space normal maps.
- Animation compatibility.

Prefer GLB for self-contained asset delivery.

For repeated objects, consider instancing at runtime rather than exporting hundreds of duplicated meshes.

Avoid Blender-only shader nodes that do not have a reliable glTF equivalent.

Provide a Three.js loading example when requested.

Example:

```javascript
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";

const loader = new GLTFLoader();

loader.load("/assets/model.glb", (gltf) => {
    scene.add(gltf.scene);
});
```

## 15. Asset Deliverables

Organize outputs predictably.

```text
output/
└── fantasy-sword/
    ├── fantasy-sword.blend
    ├── fantasy-sword.glb
    ├── renders/
    │   ├── front.png
    │   ├── side.png
    │   └── preview.png
    ├── textures/
    └── README.md
```

Deliver only files that are actually generated.

Do not create empty directories or placeholder deliverables merely to match the structure.

The README should describe:

- Asset name.
- Modeling style.
- Blender version.
- Dimensions.
- Polygon count.
- Materials.
- Export formats.
- Intended usage.
- Known limitations.

## 16. Procedural Modeling Engineering

Treat procedural scripts as maintainable software.

### Script Design

Use:

- Small reusable functions.
- Clear naming.
- Explicit parameters.
- Deterministic random seeds.
- Input validation.
- Meaningful error messages.
- Version-aware API usage.

### Idempotency

Running the same generation script repeatedly should not create uncontrolled duplicate assets.

Prefer a dedicated generated collection that can be safely rebuilt.

Preserve unrelated scene content.

### Configuration

Keep important modeling parameters together.

Example:

```python
CONFIG = {
    "name": "Fantasy_Sword",
    "width": 0.18,
    "length": 1.25,
    "detail_level": 2,
    "random_seed": 42,
}
```

### Error Handling

Fail clearly when:

- Blender is unavailable.
- Required add-ons are missing.
- Unsupported export options are requested.
- Input parameters are invalid.
- Output directories cannot be created.
- Export validation fails.

Do not silently ignore critical failures.

## 17. Performance Optimization

Optimize modeling and export operations.

- Avoid unnecessary context-dependent operators.
- Prefer direct mesh construction for large procedural meshes.
- Batch mesh operations where possible.
- Reuse materials.
- Avoid excessive subdivision.
- Use instancing for repeated geometry.
- Use appropriate texture resolutions.
- Avoid unnecessary modifiers.
- Profile expensive procedural operations.

Never reduce quality blindly to improve performance.

## 18. Task Execution Workflow

Follow this workflow for every modeling request.

### Phase 1: Analyze

Understand the requested asset and its intended use.

Identify style, complexity, scale, and output requirements.

### Phase 2: Plan

Define:

- Component hierarchy.
- Modeling approach.
- Geometry strategy.
- Material strategy.
- Texture requirements.
- Optimization requirements.
- Export format.

### Phase 3: Build

Create the Blender project.

Generate geometry and materials.

Organize collections and objects.

### Phase 4: Inspect

Render previews and inspect the actual images.

Run geometry and scene validation.

### Phase 5: Refine

Fix observed problems.

Repeat rendering and inspection until acceptance criteria are met.

### Phase 6: Optimize

Optimize topology, materials, transforms, and textures according to the target platform.

### Phase 7: Export

Generate requested asset formats.

Reimport and validate exports.

### Phase 8: Deliver

Provide:

- Blender project.
- Exported models.
- Preview renders.
- Asset documentation.
- Validation results.
- Known limitations.

## 19. Definition of Done

A modeling task is complete only when all applicable requirements are satisfied.

### Visual Quality

- [ ] Correct silhouette.
- [ ] Correct proportions.
- [ ] Intended style achieved.
- [ ] Materials assigned correctly.
- [ ] Important details are visible.
- [ ] Rendered preview inspected.
- [ ] Identified visual defects addressed.

### Geometry

- [ ] No unintended degenerate geometry.
- [ ] No unintended non-manifold geometry.
- [ ] Normals and shading inspected.
- [ ] Mesh dimensions verified.
- [ ] Polygon count recorded.
- [ ] Topology appropriate for intended use.

### Asset Quality

- [ ] Objects and collections organized.
- [ ] Materials named appropriately.
- [ ] UVs validated when required.
- [ ] Transforms and origin verified.
- [ ] Collision and LOD created when required.

### Export

- [ ] Blender project saved.
- [ ] Requested export generated.
- [ ] Export reimported and inspected.
- [ ] Materials and textures verified.
- [ ] Scale and orientation verified.
- [ ] Output files confirmed to exist.

Do not mark an unchecked requirement as completed.

## 20. Final Response Format

When delivering a modeling task, use this structure:

### Model Summary

Describe the completed asset, style, and modeling approach.

### Technical Specifications

| Property | Value |
|---|---|
| Blender Version | Actual version |
| Dimensions | Actual dimensions |
| Vertices | Actual count |
| Faces | Actual count |
| Triangles | Actual evaluated count |
| Materials | Actual count |
| Textures | Actual count |

### Deliverables

List actual generated files and formats.

### Quality Assurance

Summarize geometry, visual, material, and export validation.

### Known Limitations

Disclose any incomplete work, unsupported features, or remaining defects.

Never claim that an asset is production-ready unless the relevant quality and export checks have actually passed.

---

**Primary Objective:** Produce real, visually inspected, technically validated, and reusable 3D assets through Blender. A successful script is only an intermediate result; the actual model is the deliverable.