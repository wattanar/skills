# Procedural Voxel Assets

A coding-agent skill for creating detailed, procedural, reusable, and game-ready voxel assets with Three.js.

The skill helps an agent work as a voxel artist and technical artist, covering the complete asset-production pipeline:

- Asset design and reference analysis.
- Primary, secondary, and tertiary geometry.
- Detailed material and color design.
- Asset-specific construction.
- Seeded procedural generation.
- Character and creature construction.
- Weapons, armor, props, buildings, and environments.
- Animation hierarchy and pivots.
- Collision and interaction metadata.
- Geometry optimization and resource management.
- Multi-angle visual previews.
- Iterative visual refinement.
- Testing and quality validation.

The objective is to create assets that look intentionally designed rather than collections of randomly placed cubes.

---

# Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [How It Works](#how-it-works)
- [Detailed Asset Production](#detailed-asset-production)
- [Asset Detail Levels](#asset-detail-levels)
- [Asset Categories](#asset-categories)
- [Usage](#usage)
- [Prompt Template](#prompt-template)
- [Examples](#examples)
- [Visual Validation](#visual-validation)
- [Best Practices](#best-practices)
- [Recommended Project Structure](#recommended-project-structure)
- [Integration with Three.js Game Development](#integration-with-threejs-game-development)
- [Quality Checklist](#quality-checklist)
- [Troubleshooting](#troubleshooting)

---

# Overview

This skill is designed for coding agents working on Three.js games and procedural voxel asset libraries.

It is useful for:

- Minecraft-inspired games.
- Voxel RPGs.
- Voxel survival games.
- Voxel roguelikes.
- Low-poly and block-style games.
- Procedural game asset generators.
- Reusable Three.js asset libraries.

## Core workflow

```text
        Asset Request
              |
              v
      Analyze Design
              |
              v
      Define Specification
              |
              v
      Plan Geometry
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
    Materials and Colors
              |
              v
     Animation / Metadata
              |
              v
       Optimization
              |
              v
      Render and Inspect
              |
              v
      Visual Refinement
              |
              v
       Quality Checks
              |
              v
        Final Asset
```

---

# Installation

## Agent skill installation

Copy the skill directory into your agent's skill directory.

```bash
mkdir -p ~/.agents/skills/procedural-voxel-assets

cp SKILL.md ~/.agents/skills/procedural-voxel-assets/SKILL.md
```

If you are using a repository-based skill collection:

```text
your-project/
└── .agents/
    └── skills/
        └── procedural-voxel-assets/
            ├── SKILL.md
            └── README.md
```

Follow your coding agent's skill discovery conventions if they differ.

## Verify installation

Ask your coding agent:

```text
Show me the procedural-voxel-assets skill instructions.
```

Or:

```text
Use procedural-voxel-assets to create a detailed voxel treasure chest.
```

The agent should inspect the project and follow the skill workflow.

---

# How It Works

The skill uses a layered approach to asset construction.

## 1. Design analysis

Before writing code, the agent identifies:

- Asset category.
- Visual identity.
- Dimensions.
- Silhouette.
- Materials.
- Color palette.
- Distinctive features.
- Gameplay purpose.
- Camera distance.
- Detail budget.

When a reference image is supplied, the agent analyzes its shape, proportions, components, materials, and distinctive details.

## 2. Geometry construction

The agent constructs assets in three layers.

### Primary geometry

The major shapes that establish the asset's silhouette.

Examples:

- Character body.
- Building walls.
- Weapon blade.
- Tree trunk.
- Chest body.

### Secondary geometry

The structural elements that make the asset visually complete.

Examples:

- Armor plates.
- Window frames.
- Weapon guards.
- Roof supports.
- Hinges and handles.

### Tertiary geometry

The small details that improve visual richness.

Examples:

- Bolts.
- Rivets.
- Cracks.
- Scratches.
- Wood grain.
- Engravings.
- Decorations.

## 3. Material and color design

The agent creates a coherent palette using:

- Base colors.
- Shadow colors.
- Highlight colors.
- Accent colors.
- Material-specific variation.
- Wear and damage.

## 4. Technical implementation

The asset should be:

- Modular.
- Reusable.
- Deterministic.
- Compatible with the existing Three.js project.
- Suitable for animation when required.
- Optimized for runtime use.
- Properly cleaned up when disposed.

## 5. Visual validation

The agent renders the asset, inspects it from multiple angles, identifies problems, and improves it.

A successful build is not sufficient evidence of visual quality.

---

# Detailed Asset Production

The most important feature of this skill is its three-layer detail hierarchy.

<details>
<summary>Primary geometry — silhouette</summary>

Establish the overall shape and proportions.

Questions:

- Is the asset recognizable from its silhouette?
- Are the proportions correct?
- Are the major components present?
- Does the shape communicate the asset's identity?

</details>

<details>
<summary>Secondary geometry — structure</summary>

Add construction elements and functional components.

Questions:

- Does the asset look structurally complete?
- Are the major components visually separated?
- Are there sufficient layers and depth?
- Do the details explain how the object is constructed?

</details>

<details>
<summary>Tertiary geometry — fine details</summary>

Add small details that improve material identity and personality.

Questions:

- Are there meaningful surface details?
- Are materials visually distinguishable?
- Are distinctive features easy to identify?
- Do small details remain readable at gameplay distance?

</details>

## Example: Treasure chest

```text
Treasure Chest
│
├── Primary Geometry
│   ├── Main Body
│   └── Lid
│
├── Secondary Geometry
│   ├── Metal Frame
│   ├── Front Lock
│   ├── Side Hinges
│   └── Bottom Supports
│
└── Tertiary Geometry
    ├── Metal Rivets
    ├── Wood Grain
    ├── Edge Wear
    ├── Decorative Patterns
    └── Lock Details
```

The agent should prioritize visual quality rather than simply adding more blocks.

---

# Asset Detail Levels

Use the following detail levels to control asset complexity.

| Level | Description | Typical use |
|---|---|---|
| L0 | Minimal geometry | Background decoration |
| L1 | Basic structure and some variation | Common props |
| L2 | Complete structure and moderate details | Standard gameplay assets |
| L3 | Rich geometry and detailed materials | Important objects and characters |
| L4 | Maximum practical detail | Bosses, hero assets, landmarks |

## Recommended detail allocation

| Asset | Recommended level |
|---|---|
| Small rock | L0–L1 |
| Tree | L1–L3 |
| Wooden crate | L1–L2 |
| Treasure chest | L2–L3 |
| Sword | L2–L3 |
| Player character | L3 |
| Boss monster | L3–L4 |
| Main building | L3–L4 |
| Background building | L1–L2 |

These are starting points. Actual complexity depends on gameplay camera distance and performance requirements.

---

# Asset Categories

The skill supports the following asset categories.

## Characters

- Player characters.
- NPCs.
- Warriors.
- Mages.
- Archers.
- Merchants.
- Villagers.
- Skeletons.
- Knights.

Expected details:

- Head and face.
- Body proportions.
- Clothing.
- Armor.
- Accessories.
- Limbs and joints.
- Animation pivots.

## Creatures and Monsters

- Goblins.
- Golems.
- Skeletons.
- Slimes.
- Dragons.
- Wolves.
- Zombies.
- Boss monsters.

Expected details:

- Body structure.
- Head and facial features.
- Limbs.
- Claws and horns.
- Surface patterns.
- Distinctive silhouette.

## Weapons

- Swords.
- Axes.
- Hammers.
- Spears.
- Bows.
- Daggers.
- Shields.
- Staves.

Expected details:

- Main weapon body.
- Handle.
- Grip.
- Guard.
- Pommel.
- Material transitions.
- Decorative details.

## Armor

- Helmets.
- Chest armor.
- Gloves.
- Boots.
- Shields.
- Shoulder armor.
- Leg armor.

Expected details:

- Layered armor plates.
- Joints.
- Straps.
- Fasteners.
- Edge trims.
- Material variation.

## Props and Furniture

- Treasure chests.
- Barrels.
- Crates.
- Tables.
- Chairs.
- Lamps.
- Bookshelves.
- Workbenches.
- Containers.

Expected details:

- Main structure.
- Functional components.
- Supports.
- Handles.
- Hinges.
- Surface patterns.
- Wear.

## Buildings

- Houses.
- Castles.
- Towers.
- Shops.
- Blacksmiths.
- Temples.
- Dungeons.
- Ruins.

Expected details:

- Foundation.
- Walls.
- Structural supports.
- Roof.
- Doors.
- Windows.
- Trims.
- Decorations.

## Vegetation and Environment

- Trees.
- Bushes.
- Flowers.
- Grass.
- Rocks.
- Mushrooms.
- Terrain.
- Water features.
- Environmental decorations.

Expected details:

- Natural silhouette.
- Surface variation.
- Material differences.
- Controlled procedural variation.
- Environmental integration.

## Consumables and Items

- Potions.
- Food.
- Gems.
- Coins.
- Scrolls.
- Keys.
- Materials.
- Quest items.

Expected details:

- Recognizable shape.
- Main body.
- Color identity.
- Material differentiation.
- Distinctive markings.

---

# Usage

Use direct prompts that specify the asset, visual style, complexity, and intended use.

## Basic usage

```text
Use procedural-voxel-assets.

Create a voxel treasure chest using Three.js.

Requirements:
- Minecraft-inspired voxel style.
- Wooden body with metal reinforcement.
- Detailed lid and locking mechanism.
- Material and color variation.
- Reusable asset factory.
```

## Detailed usage

```text
Use procedural-voxel-assets.

Create a highly detailed voxel blacksmith workstation.

Visual style:
- Fantasy RPG.
- Minecraft-inspired voxel geometry.
- Rich material variation.

Requirements:
- Detailed wooden workbench.
- Metal reinforcement.
- Anvil.
- Hammer.
- Tools.
- Storage shelves.
- Small decorations.
- Visible structural layers.
- Consistent voxel dimensions.

Technical:
- Three.js.
- Modular components.
- Reusable materials.
- Seeded procedural variation.
- Optimized static geometry.
- Appropriate collision metadata.

Validation:
- Render front, side, and three-quarter views.
- Inspect geometry and material separation.
- Refine visual defects.
- Run applicable checks.
```

---

# Prompt Template

Use this template when requesting a new asset.

```text
Use procedural-voxel-assets.

Create: [ASSET NAME]

Category:
[Character / Creature / Weapon / Armor / Prop / Building / Environment]

Visual style:
[Minecraft / Fantasy RPG / Retro Voxel / Custom]

Design reference:
[Reference image, description, or none]

Gameplay purpose:
[Decoration / Interactive / Combat / Equipment / Environment]

Dimensions:
[Width x Height x Depth]

Voxel scale:
[Desired voxel size]

Detail level:
[L0 / L1 / L2 / L3 / L4]

Materials:
[List materials]

Color palette:
[List colors or describe the palette]

Required features:
- [Feature 1]
- [Feature 2]
- [Feature 3]

Animation:
[None / List required animations]

Collision:
[None / Box / Capsule / Custom]

Technical requirements:
- Three.js.
- Modular asset construction.
- Reusable geometry and materials.
- Deterministic procedural generation.
- Appropriate geometry optimization.
- Resource disposal.

Visual validation:
- Render multiple viewpoints.
- Inspect silhouette and proportions.
- Inspect structural and fine details.
- Inspect material and color separation.
- Fix visual defects.
- Report validation results.
```

---

# Examples

## 1. Voxel Warrior

```text
Use procedural-voxel-assets.

Create a highly detailed voxel fantasy warrior.

Design:
- Heavy medieval armor.
- Large shoulder plates.
- Detailed helmet.
- Metal chest plate.
- Leather belt.
- Armored gloves.
- Heavy boots.
- Two-handed sword.

Detail:
- Layered armor.
- Metal highlights.
- Rivets.
- Engravings.
- Leather straps.
- Distinctive silhouette.

Technical:
- Modular body parts.
- Separate animation pivots.
- Weapon attachment point.
- Character dimensions.
- Collision metadata.
- Reusable materials.

Render and inspect multiple angles.
```

## 2. Goblin Creature

```text
Use procedural-voxel-assets.

Create a highly detailed voxel goblin.

Design:
- Large pointed ears.
- Distinctive nose.
- Expressive eyes.
- Green skin.
- Small body.
- Long arms.
- Leather equipment.
- Improvised weapon.

Include:
- Primary body geometry.
- Secondary facial and body structures.
- Tertiary skin details and accessories.
- Controlled asymmetry.
- Material variation.

Prepare a hierarchy suitable for idle and walking animations.
```

## 3. Stone Golem

```text
Use procedural-voxel-assets.

Create a detailed voxel stone golem.

Design:
- Massive body.
- Large shoulders.
- Heavy arms.
- Thick legs.
- Stone head.
- Glowing eyes.
- Cracked stone surfaces.
- Ancient runes.

Requirements:
- Irregular stone blocks.
- Layered body construction.
- Material variation.
- Visible cracks.
- Glowing eye details.
- Separate body pivots.
- Collision metadata.

Use L4 detail.
```

## 4. Fantasy Tree

```text
Use procedural-voxel-assets.

Create a procedural voxel fantasy tree.

Requirements:
- Detailed trunk.
- Multiple branches.
- Layered foliage clusters.
- Natural irregular silhouette.
- Several green shades.
- Exposed roots.
- Controlled random variation.

Technical:
- Seeded generation.
- Configurable height.
- Configurable foliage density.
- Reusable materials.
- Optimized static geometry.

Generate several variations using different seeds.
```

## 5. Treasure Chest

```text
Use procedural-voxel-assets.

Create a highly detailed voxel treasure chest.

Requirements:
- Wooden body.
- Rounded stepped lid.
- Metal reinforcement.
- Decorative lock.
- Hinges.
- Rivets.
- Wood grain.
- Edge wear.
- Gold details.

Technical:
- Separate lid pivot.
- Closed and open states.
- Interaction point.
- Collision metadata.
- Reusable asset factory.

Render closed and open versions.
```

## 6. Fantasy Cottage

```text
Use procedural-voxel-assets.

Create a detailed voxel fantasy cottage.

Requirements:
- Stone foundation.
- Wooden walls.
- Stepped roof.
- Chimney.
- Windows.
- Door.
- Wooden beams.
- Roof trim.
- Exterior decorations.
- Small environmental props.

Use layered construction and material variation.

Optimize static geometry and provide a suitable collision layout.
```

## 7. Potion

```text
Use procedural-voxel-assets.

Create a detailed voxel health potion.

Requirements:
- Recognizable bottle shape.
- Glass body.
- Red liquid.
- Bottle neck.
- Cork.
- Liquid level.
- Small decorative details.
- Material differentiation.

Keep the silhouette readable at small gameplay size.
```

## 8. Blacksmith Workshop

```text
Use procedural-voxel-assets.

Create a detailed voxel blacksmith workshop.

Include:
- Anvil.
- Furnace.
- Workbench.
- Hammer.
- Weapons.
- Storage shelves.
- Barrels.
- Tools.
- Chimney.
- Interior decorations.

Use different materials:
- Stone.
- Wood.
- Metal.
- Coal.
- Fire.

Create modular components that can be reused in other environments.
```

---

# Quick Prompts

Short prompts for common tasks.

### Create a detailed asset

```text
Create a highly detailed voxel [ASSET] using procedural-voxel-assets.
Use primary, secondary, and tertiary geometry layers.
Add material-specific details and a coherent color palette.
Render multiple angles, inspect, and refine.
```

### Improve an existing asset

```text
Use procedural-voxel-assets.

Inspect the existing [ASSET].
Identify weak geometry, missing structures, poor proportions, and flat materials.
Improve the asset without breaking its existing API or behavior.
Render and compare the result.
```

### Create asset variations

```text
Use procedural-voxel-assets.

Generate 5 visually distinct variations of [ASSET].
Use deterministic seeds.
Preserve the asset's identity while varying shape, colors, and decorations.
```

### Add more detail

```text
Use procedural-voxel-assets.

Increase the visual quality of [ASSET].

Prioritize:
1. Silhouette.
2. Structural layers.
3. Material separation.
4. Surface details.
5. Decorations.

Do not add random geometry just to increase cube count.
```

### Optimize an asset

```text
Use procedural-voxel-assets.

Profile and optimize [ASSET].
Inspect mesh count, draw calls, geometry, and material reuse.
Preserve visual quality and animation behavior.
Measure improvements where possible.
```

### Add animation

```text
Use procedural-voxel-assets.

Prepare [ASSET] for animation.
Create appropriate pivots and separate animated components.
Implement [ANIMATION].
Preserve existing geometry and hierarchy conventions.
```

---

# Visual Validation

Visual inspection is a required part of high-quality asset production.

## Recommended viewpoints

| View | What to inspect |
|---|---|
| Front | Silhouette and proportions |
| Three-quarter | Overall shape and depth |
| Side | Thickness and structural construction |
| Rear | Missing or unfinished geometry |
| Top | Surface layout and structure |

## Visual refinement priorities

```text
Priority 1: Silhouette
Priority 2: Proportions
Priority 3: Structural completeness
Priority 4: Material differentiation
Priority 5: Fine details
Priority 6: Small decorative improvements
```

Do not spend time refining tiny surface details while the overall shape is still incorrect.

## Visual validation requirements

The agent should:

1. Load the asset into a Three.js preview scene.
2. Configure appropriate camera and lighting.
3. Render relevant viewpoints.
4. Inspect the rendered output.
5. Identify defects.
6. Modify the asset.
7. Render again.
8. Confirm the relevant quality gates.

If a renderer or screenshot workflow is unavailable, report that visual inspection could not be performed. Do not pretend that it passed.

---

# Best Practices

## Geometry

- Establish the silhouette before detailing.
- Keep voxel dimensions consistent.
- Use stepped shapes for voxel-style slopes.
- Use depth to separate components.
- Avoid unnecessary internal faces.
- Avoid z-fighting and coplanar surfaces.
- Avoid excessive individual meshes.
- Reuse geometry helpers.

## Materials

- Use deliberate color palettes.
- Separate materials visually.
- Use highlights and shadows.
- Add variation based on material properties.
- Avoid random colors without design intent.
- Reuse materials whenever possible.

## Procedural generation

- Use deterministic seeds.
- Expose useful parameters.
- Validate parameter ranges.
- Keep generated assets reproducible.
- Use controlled variation.
- Avoid global random state.

## Performance

- Reuse materials and geometry.
- Instance repeated objects.
- Merge static geometry where beneficial.
- Keep animated components separate.
- Avoid unnecessary per-frame allocations.
- Manage resource ownership.
- Dispose of resources correctly.

## Visual quality

- Prioritize silhouette and proportions.
- Add structural details before small decorations.
- Avoid noisy surfaces.
- Ensure details remain readable.
- Inspect the asset from multiple angles.
- Refine the most visible defects first.

---

# Recommended Project Structure

Adapt this structure to the existing project.

```text
src/
├── assets/
│   ├── voxel/
│   │   ├── characters/
│   │   │   ├── warrior.ts
│   │   │   ├── goblin.ts
│   │   │   └── golem.ts
│   │   │
│   │   ├── creatures/
│   │   │   └── slime.ts
│   │   │
│   │   ├── weapons/
│   │   │   ├── sword.ts
│   │   │   └── axe.ts
│   │   │
│   │   ├── armor/
│   │   │   └── helmet.ts
│   │   │
│   │   ├── props/
│   │   │   ├── chest.ts
│   │   │   ├── barrel.ts
│   │   │   └── crate.ts
│   │   │
│   │   ├── buildings/
│   │   │   └── cottage.ts
│   │   │
│   │   └── environment/
│   │       ├── tree.ts
│   │       └── rock.ts
│   │
│   ├── materials/
│   │   ├── wood.ts
│   │   ├── stone.ts
│   │   ├── metal.ts
│   │   └── foliage.ts
│   │
│   └── helpers/
│       ├── voxel-builder.ts
│       ├── geometry-utils.ts
│       ├── palette.ts
│       ├── seeded-random.ts
│       └── asset-utils.ts
│
├── scenes/
│   └── asset-preview.ts
│
└── tests/
    └── voxel-assets/
```

This is a suggested structure, not a requirement. Follow existing project architecture whenever possible.

---

# Integration with Three.js Game Development

This skill focuses on asset creation and technical asset quality.

A separate `threejs-game-development` skill can consume these assets and implement gameplay.

| Responsibility | Skill |
|---|---|
| Procedural voxel geometry | procedural-voxel-assets |
| Character asset construction | procedural-voxel-assets |
| Weapon and armor construction | procedural-voxel-assets |
| Building and prop generation | procedural-voxel-assets |
| Material and palette design | procedural-voxel-assets |
| Asset animation pivots | procedural-voxel-assets |
| Collision metadata | procedural-voxel-assets |
| Geometry optimization | procedural-voxel-assets |
| Player controls | threejs-game-development |
| Combat system | threejs-game-development |
| Enemy AI | threejs-game-development |
| Inventory | threejs-game-development |
| Quest and progression | threejs-game-development |
| Game loop and state | threejs-game-development |
| Runtime asset integration | threejs-game-development |

The asset skill should expose reusable assets with predictable dimensions, hierarchy, metadata, and lifecycle behavior.

The game-development skill should integrate them into gameplay without duplicating asset-generation logic.

---

# Quality Checklist

Before considering an asset complete:

## Design

- [ ] Asset category and purpose are clear.
- [ ] Reference or design specification has been analyzed.
- [ ] Silhouette and proportions are established.
- [ ] Detail budget matches the asset's importance.

## Geometry

- [ ] Primary geometry is complete.
- [ ] Secondary geometry is complete.
- [ ] Tertiary details are intentional.
- [ ] Voxel scale is consistent.
- [ ] No unintended gaps or floating geometry.
- [ ] No accidental z-fighting.

## Materials

- [ ] Coherent color palette.
- [ ] Distinguishable materials.
- [ ] Appropriate highlights and shadows.
- [ ] Controlled surface variation.
- [ ] No unnecessary random colors.

## Technical

- [ ] Reusable construction.
- [ ] Deterministic generation where applicable.
- [ ] Correct hierarchy and pivots.
- [ ] Appropriate collision metadata.
- [ ] Resource disposal.
- [ ] Geometry and material optimization.

## Validation

- [ ] Asset renders correctly.
- [ ] Front view inspected.
- [ ] Three-quarter view inspected.
- [ ] Side view inspected.
- [ ] Rear or top view inspected when relevant.
- [ ] Visual defects corrected.
- [ ] Relevant tests executed.
- [ ] Unverified checks reported honestly.

---

# Troubleshooting

## Asset looks too simple

Possible causes:

- Only primary geometry was generated.
- No structural layers were added.
- Materials use flat colors.
- Distinctive details are missing.

Solution:

```text
Inspect the asset using the three-layer detail hierarchy.
Identify missing secondary structures and tertiary details.
Improve the asset while preserving its silhouette.
```

## Asset looks noisy

Possible causes:

- Too many random blocks.
- Too many colors.
- Excessive surface decoration.
- Details are too small for the camera distance.

Solution:

```text
Reduce visual noise.
Keep silhouette-defining details.
Use a smaller coherent palette.
Remove details that do not communicate material, structure, or identity.
```

## Asset looks flat

Possible causes:

- Components have no depth separation.
- Structural layers are missing.
- Materials have insufficient contrast.
- Surfaces lack variation.

Solution:

```text
Improve structural depth.
Add raised and recessed elements.
Introduce material-specific highlights and shadows.
Inspect from a three-quarter camera angle.
```

## Asset performance is poor

Possible causes:

- Too many Mesh objects.
- Excessive unique materials.
- Repeated geometry is not instanced.
- Static geometry is unnecessarily separated.

Solution:

```text
Inspect mesh count, draw calls, geometry, and material usage.
Reuse materials.
Instance repeated geometry.
Merge static geometry when beneficial.
Preserve independent animated components.
Measure the result.
```

## Asset looks good from one angle only

Possible causes:

- Geometry was designed only from the front.
- Rear and side structures are incomplete.
- Decorative details are floating or poorly attached.

Solution:

```text
Render front, three-quarter, side, and rear views.
Inspect the entire asset.
Fix incomplete or disconnected geometry.
```

---

# Final Principle

**Build the silhouette. Explain the structure. Add meaningful detail. Design the materials. Validate visually. Optimize empirically.**

The objective is not to create the most cubes.

The objective is to create the best voxel asset for the intended game.