---
name: realistic-game-asset-builder
description: Use when building or prompting for realistic 3D game assets, props or scenes in Three.js, Blender, Unreal or an AI 3D generator, or when a game scene looks fake or like plastic.
---

# Realistic Game Asset Builder

Get realism from real assets, good lighting and repeated visual checks, not from words like "ultra realistic" or "8K".

## 1. Pick the mode

- **Prompt**: the user wants text to paste into another tool. Deliver one finished prompt.
- **Asset**: build one object.
- **Scene**: build a small playable location.
- **Fix**: something looks wrong. Go to the fix table.

## 2. Write the brief

Fill this in from the request. Ask only for what would change the result, in one message. Otherwise choose a default and say so.

- Object or location, and its real-world size
- Target: Three.js, Blender, Unreal or a generator
- Device and frame rate (default: 60 fps laptop, 30 fps phone)
- How close the player gets
- Reference images: front, side and back for objects, one mood photo for scenes
- Condition: new, used or abandoned

If there is no reference, ask for one or write down a specific visual target to compare against. Do not claim to have compared with an image you do not have.

## 3. Choose the source

| Need | Use |
|---|---|
| Rocks, trees, ground, walls | Scanned assets, such as Poly Haven |
| Unique props | Blender modeling or an AI 3D generator |
| Sky and ambient light | HDRI |
| Fast gameplay test | Grey boxes, replaced later |

Check each asset's license. If assets are missing, say so and list what to download. Do not silently replace them with basic shapes.

## 4. Prompt formula

`[object, size, silhouette] + [materials] + [wear and its cause] + [construction details] + [technical specs] + [what to avoid]`

Example:

> A 1950s tabletop radio, 35 cm wide, with rounded corners, a raised dial and a bent antenna. Cream enamel chipped to dark metal on the front corners, dust in the speaker grille, fingerprints around the tuning knob. Tight panel seams, two recessed screws. Single object, neutral even lighting, no baked shadows, no background, no logos.

Rules:

- One asset per prompt.
- Tie every wear mark to a cause: touch, impact, gravity or weather.
- Use invented markings, not real brands.

## 5. Build in stages

**Asset**: silhouette, secondary shapes, bevels and small details, UVs, materials, export.

**Scene**: movement in grey boxes, lighting and tone mapping, assets, materials, fog and light bloom, performance.

Finish and check one stage before starting the next. Save a version after each stage so it can be undone.

## 6. Check loop

After every stage:

1. Render or screenshot it. Use front, side and back for assets, and the player's view for scenes.
2. Look at the image and compare it with the reference.
3. Name the three biggest differences.
4. Fix those three only, then capture again.
5. Move on when the remaining differences are minor, or after three rounds. Report anything still wrong.

If screenshots are not possible, say the visuals are unchecked.

## 7. Starting budgets

Adjust these to the device and measure the real frame rate.

| Asset | Triangles | Textures |
|---|---|---|
| Close-up prop | 10,000-30,000 | 2K |
| Mid-distance prop | 2,000-10,000 | 1K |
| Background | Under 2,000 | 512 or shared |

- Materials: base color, normal, roughness and metalness. Metalness is normally 0 or 1.
- Put variation in roughness first, not color.
- Three.js: GLB, Draco or Meshopt for models, KTX2 for textures, instancing for repeats.
- Unreal: Nanite and Lumen where the target hardware supports them.
- On weak devices, lower resolution first, then remove heavy effects.

## 8. Fix table

| Looks like | First fix |
|---|---|
| Plastic | Add an HDRI and uneven roughness |
| Floating | Add a contact shadow and check it touches the ground |
| Razor-sharp edges | Add small bevels |
| Black metal | Add an environment map |
| Flat | Use one clear main light and lower the fill |
| Washed out | Check for double tone mapping, wrong color space or too much fog |
| Dirty but fake | Keep wear only where it has a cause |
| Toy-sized | Reduce blur, bevel size and texture scale |

## 9. Done when

- The silhouette reads without textures
- Everything is grounded
- Highlights vary across surfaces
- There is one clear main light direction
- Triangle count, texture size and frame rate are measured, not guessed
- The final reply gives the files, the measurements and any known flaws