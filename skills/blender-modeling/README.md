# Blender Modeling Skill

A general-purpose AI agent skill for creating, modifying, inspecting, optimizing, and exporting 3D models using Blender and the Blender Python API.

Supports procedural modeling, hard-surface modeling, organic modeling, characters, environments, voxel assets, low-poly assets, realistic PBR assets, and stylized models.

## Features

- **General-purpose modeling:** Create almost any 3D object.
- **Procedural modeling:** Generate geometry programmatically using Python.
- **Hard-surface modeling:** Weapons, machinery, armor, vehicles, and architecture.
- **Organic modeling:** Creatures, plants, rocks, and natural objects.
- **Character modeling:** Characters, NPCs, enemies, and accessories.
- **Environment modeling:** Buildings, terrain, props, and modular environments.
- **Voxel modeling:** Grid-based and block-based assets.
- **Mixed visual styles:** Realistic, stylized, low-poly, voxel, and hybrid.
- **Materials and textures:** PBR materials, UV mapping, and texture workflows.
- **Visual inspection:** Render previews and iteratively refine geometry.
- **Quality assurance:** Validate meshes, topology, normals, dimensions, and transforms.
- **Game-ready production:** Optimize geometry and prepare LODs and collision meshes.
- **Export pipeline:** GLB, glTF, FBX, OBJ, STL, and Blender projects.

## Requirements

- Blender installed and accessible from the command line.
- Blender version compatible with the Python API used by the scripts.
- Python knowledge is not required from the user.
- Sufficient CPU, GPU, and memory for the requested model complexity.
- Image viewing capability for visual inspection and iterative refinement.

Optional:

- Reference images.
- Existing Blender projects.
- Target game engine or rendering application.
- Texture resources.

## Installation

Install the skill in your agent's skill directory.

For Pi and compatible agents:

```bash
mkdir -p ~/.agents/skills/blender-modeling
```

Place the following files inside:

```text
~/.agents/skills/blender-modeling/
├── SKILL.md
├── README.md
├── references/
├── templates/
└── examples/
```

The minimum required installation is:

```text
~/.agents/skills/blender-modeling/
└── SKILL.md
```

The agent should load the skill when a task involves creating, editing, inspecting, or exporting Blender models.

## Environment Setup

Verify Blender installation:

```bash
blender --version
```

Verify executable location:

```bash
which blender
```

Run a Blender Python script:

```bash
blender -b --python model.py
```

Open an existing project in background mode:

```bash
blender -b project.blend --python inspect.py
```

Render an existing project:

```bash
blender -b project.blend \
    -o /tmp/preview \
    -F PNG \
    -f 1
```

**Important:** Blender's `bpy` module is provided by Blender's bundled Python environment. Ordinary system Python generally cannot import it directly.

## Usage

Describe the model you want to create in natural language.

The agent should:

1. Analyze the requirements.
2. Determine the visual style and dimensions.
3. Plan the model components.
4. Generate geometry using Blender Python API.
5. Create materials and textures.
6. Save the Blender project.
7. Render inspection previews.
8. Inspect and refine the model.
9. Run geometry quality checks.
10. Export and validate the final assets.

The user does not need to write Blender Python scripts manually.

## Example Prompts

### General 3D Modeling

```text
Create a detailed medieval wooden treasure chest in Blender.

Requirements:
- Stylized fantasy art direction.
- Wooden body.
- Metal reinforcement.
- Decorative lock.
- Separate materials.
- Clean geometry.
- Render a three-quarter preview.
- Export as GLB.
```

### Realistic Modeling

```text
Create a realistic mechanical keyboard.

Requirements:
- Accurate proportions.
- Individual keycaps.
- Mechanical switches.
- PBR materials.
- Detailed surface geometry.
- Proper UV mapping.
- High-quality lighting.
- Export as GLB.
```

### Character Modeling

```text
Create a stylized fantasy warrior character.

Requirements:
- Exaggerated proportions.
- Detailed armor.
- Helmet and weapon.
- Separate body and equipment components.
- Consistent materials.
- Prepare topology for future rigging.
- Render front, side, and three-quarter views.
```

### Hard Surface Modeling

```text
Create a futuristic sci-fi rifle.

Requirements:
- Strong silhouette.
- Detailed mechanical components.
- Non-destructive bevel workflow.
- Metallic and polymer materials.
- Separate major components.
- Clean shading.
- Game-ready topology.
- Export as GLB and FBX.
```

### Organic Modeling

```text
Create a fantasy dragon egg.

Requirements:
- Organic shape.
- Layered scales.
- Surface imperfections.
- Stylized PBR materials.
- Controlled polygon density.
- Render multiple inspection angles.
```

### Environment Modeling

```text
Create a medieval fantasy village environment.

Requirements:
- Modular wooden houses.
- Stone pathways.
- Trees and vegetation.
- Reusable environment assets.
- Consistent scale.
- Optimized materials.
- Export individual assets as GLB.
```

### Low-Poly Modeling

```text
Create a low-poly fantasy tree.

Requirements:
- Stylized trunk.
- Geometric foliage.
- Flat shading.
- Limited polygon count.
- Three color variations.
- Export as GLB.
```

### Voxel Modeling

```text
Create a voxel-style fantasy house.

Requirements:
- Consistent voxel grid.
- Block-based walls.
- Wooden roof.
- Windows and doors.
- Controlled voxel density.
- Consistent dimensions.
- Optimized mesh.
- Export as GLB.
```

### Procedural Modeling

```text
Create a procedural medieval castle generator.

Requirements:
- Adjustable castle width and height.
- Configurable towers.
- Procedural walls.
- Randomized decorative details.
- Deterministic random seed.
- Reusable Python functions.
- Generate multiple variations.
```

### Editing an Existing Model

```text
Inspect my existing Blender project.

Requirements:
- Analyze the current geometry.
- Identify topology and shading problems.
- Improve the model without destroying its original design.
- Preserve existing materials where possible.
- Render before and after previews.
- Save the improved project.
```

### Game-Ready Asset

```text
Create a game-ready fantasy sword.

Target:
- Three.js.
- GLB format.

Requirements:
- Stylized realistic appearance.
- Efficient topology.
- PBR materials.
- Proper UV mapping.
- Correct scale and origin.
- Optimized material count.
- Validate the exported GLB by reimporting it.
- Provide a Three.js loading example.
```

## Supported Export Formats

| Format | Recommended Usage |
|---|---|
| BLEND | Editable Blender project |
| GLB | Three.js and game assets |
| glTF | Web and real-time 3D |
| FBX | Unity and Unreal Engine pipelines |
| OBJ | Basic mesh interchange |
| STL | 3D printing |

Export compatibility depends on the features used by the model.

## Output Structure

A typical asset delivery:

```text
output/
└── asset-name/
    ├── asset-name.blend
    ├── asset-name.glb
    ├── renders/
    │   ├── preview.png
    │   ├── front.png
    │   └── side.png
    ├── textures/
    └── README.md
```

Only generate files that are relevant to the task.

## Quality Assurance

Every modeling task should include appropriate checks.

### Visual Quality
- Silhouette and proportions.
- Surface details.
- Material appearance.
- Shading quality.
- Camera and lighting.
- Render inspection.

### Geometry Quality
- Degenerate faces.
- Non-manifold geometry.
- Face normals.
- Loose geometry.
- Polygon count.
- Mesh dimensions.

### Game Asset Quality
- Triangle count.
- UV mapping.
- Material compatibility.
- Texture requirements.
- Object transforms.
- Pivot placement.
- LOD and collision requirements.

### Export Quality
- File existence.
- Successful reimport.
- Correct scale.
- Correct orientation.
- Material preservation.
- Texture compatibility.

Not every asset needs every check. Apply checks according to the intended use.

## Modeling Principles

1. Model the silhouette before adding details.
2. Use geometry appropriate to the visual style.
3. Prefer reusable procedural components.
4. Use deterministic generation when reproducibility matters.
5. Avoid unnecessary geometry and materials.
6. Inspect actual rendered images.
7. Refine based on observed defects.
8. Validate exports independently.
9. Preserve existing projects when editing.
10. Never claim unverified quality.

## Definition of Done

A completed asset should include:

- Actual Blender model.
- Correct geometry and proportions.
- Appropriate materials.
- Inspected preview render.
- Geometry validation.
- Requested export formats.
- Export validation.
- Documentation of technical specifications.
- Known limitations when applicable.

## Related Skills

This skill can be combined with other asset-production skills:

- Three.js game implementation.
- Voxel asset generation.
- Game environment design.
- Game character design.
- Procedural content generation.
- Game asset optimization.

Use Blender Modeling to create the assets and the relevant game-development skill to integrate them into the application.

## License

This skill is intended for personal and professional AI-assisted 3D modeling workflows.

Blender and third-party dependencies remain subject to their respective licenses.