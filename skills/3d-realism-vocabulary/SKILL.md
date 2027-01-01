---
name: 3d-realism-vocabulary
description: Use when writing prompts for 3D renders, or building or improving 3D scenes (Three.js, Blender, game engines) that should look realistic, detailed or less flat and plastic.
---

# 3D Realism Vocabulary

Turn vague requests ("make it realistic", "it looks like plastic") into specific material, lighting, geometry and camera decisions.

## Pick the mode

- **Prompt mode**: the user wants text for an image, video or 3D generator. Deliver a finished prompt.
- **Build mode**: the user wants a scene, model or code. Implement the techniques; do not just name them in comments.
- **Critique mode**: the user shares a render or scene that looks wrong. Diagnose with the table below, then fix the top causes.

Infer the mode from the request. Ask only if the deliverable is truly unclear.

## Core rules

1. **Select, don't dump.** Choose the terms that suit the subject, usually 5 to 9 in a prompt. Using all of them muddies the result.
2. **Attach every term to a place and a cause.** Not "edge wear" but "edge wear on the handle where hands grip it, bare steel under green paint".
3. **Follow the order of impact**: silhouette and geometry, then lighting, then materials, then post. Post cannot rescue flat lighting.
4. **Keep imperfections subtle and uneven.** Uniform dirt or scratches look as fake as none.
5. **Respect the style.** For stylized, clean or brand-new subjects, drop weathering and heavy wear. Keep bevels, good lighting and contact shadows.

## Vocabulary

### Materials

| Term | What it adds | Prompt phrasing | Build notes |
|---|---|---|---|
| PBR materials | Plausible response to light | "PBR brushed aluminum, satin roughness" | Set base color, roughness and metalness. Metalness is normally 0 or 1, not in between. Avoid pure black or white base colors. |
| Surface imperfections | Breaks the CG-clean look | "faint fingerprints and micro-scratches visible in the highlights" | Put most variation in the roughness map, not the color. |
| Normal maps | Fine relief without extra polygons | "fine leather grain, cast-metal texture" | Load as non-color data. They never change the silhouette. If relief looks inverted, flip the green channel. |
| Weathering | Age and environment | "rain streaks below the bolts, sun-faded upper panels" | Follow gravity and exposure: streaks run down, dust settles on top, grime collects in crevices. |
| Edge wear | History of use | "paint chipped to bare metal on exposed corners" | Mask by convex curvature multiplied by noise. Only on edges that would be touched or knocked. |
| Decals | Scale and story | "small stenciled serial number, worn warning label" | Use projected decals or offset planes with polygon offset to stop z-fighting. Use invented markings, not real brands. |

### Lighting

| Term | What it adds | Prompt phrasing | Build notes |
|---|---|---|---|
| HDRI lighting | Natural ambient light and reflections | "lit by an overcast-sky HDRI" | Essential for metals: with nothing to reflect they render near black. |
| Contact shadows | Grounds the object | "tight, soft contact shadow where it meets the table" | Darkest at the touch point, softening with distance. |
| Ambient occlusion | Depth in creases | "soft occlusion in the seams and recesses" | Keep the radius small and the intensity low. Avoid dark halos. |
| Bounce light | Ties object to surroundings | "warm bounce light from the wooden floor" | Use global illumination or a baked lightmap. Otherwise fake it with a dim light tinted like the nearby surface. |
| Rim lighting | Separates subject from background | "thin cool rim light along the left edge" | Place behind the subject, off to one side. |
| Subsurface scattering | Soft translucent glow | "subsurface scattering in the ears, backlit" | Only for skin, wax, leaves, milk, marble, jade and similar. Never metal. |
| Volumetric light | Atmosphere and visible beams | "volumetric shafts through dusty air" | Needs a clear source, something to block it and a darker background. |

### Geometry

| Term | What it adds | Prompt phrasing | Build notes |
|---|---|---|---|
| Micro-bevels | Edges that catch highlights | "micro-beveled edges catching thin highlights" | Often the cheapest large gain. Start near 0.5 to 2% of object size, 2 to 3 segments. |
| Panel seams | Manufactured believability | "tight panel seams with recessed screws" | Place where a real object would split for assembly or access. |
| Silhouette detail | Readability at a distance | "antennas, vents and cables breaking the outline" | Needs real geometry. Check it by viewing the model as a flat black shape. |
| Procedural clutter | A lived-in scene | "scattered bolts, offcuts and coiled cable, clustered near the bench" | Use seeded randomness, instancing and clusters with empty areas. Vary rotation and scale. Nothing may float or intersect. |

### Camera and post

| Term | What it adds | Prompt phrasing | Build notes |
|---|---|---|---|
| ACES tone mapping | Filmic highlight roll-off | "ACES filmic tone mapping, highlights not clipped" | Apply once, at the end. It adds contrast and can shift saturated hues. For exact brand colors, consider AgX or a neutral tone map. |
| Depth fog | Scale and layers | "light depth fog fading the far buildings" | Match the fog color to the background or horizon. |
| Subtle bloom | Glow on bright sources | "subtle bloom on the indicator lights only" | Threshold so only emissive or very bright areas glow. If bloom is the first thing noticed, lower it. |
| Depth of field | Focus and sense of scale | "85mm lens, shallow depth of field, focus on the dial" | Strong blur makes subjects look miniature. Use little or none for large scenes and interactive views. |

## Prompt mode

Assemble in this order, leaving out what does not apply:

`[subject + form and silhouette] + [materials + where and why they are worn] + [setting and clutter] + [key light, then fill, rim or atmosphere] + [lens and framing] + [post]`

Write flowing, concrete description rather than a pile of keywords, unless the target tool works best with tags. Deliver one prompt ready to paste, then one line naming the easiest thing to change. Offer variants only if asked.

**Example**

Input: "a realistic old radio"

Output: "A 1950s tabletop radio with rounded corners, a raised dial and a bent telescopic antenna breaking the silhouette. Cream enamel PBR finish, chipped to dark metal on the front corners, faint fingerprints in the gloss around the tuning knob, dust in the speaker grille. Tight panel seams with two recessed screws, micro-beveled edges catching thin highlights. It sits on a worn oak workbench with a soft contact shadow and warm bounce light from the wood. Soft window light from the left, thin cool rim light on the right edge. 85mm lens, shallow depth of field focused on the dial, ACES filmic tone mapping, subtle bloom on the glowing dial only."

## Build mode

Work in this order and check a render after each stage:

1. **Block out** the forms and confirm the silhouette reads.
2. **Light it** with an environment map, one key light and shadows. Set tone mapping now, because it changes how every later choice looks.
3. **Add geometry detail**: bevels, seams, then clutter.
4. **Add materials**: correct PBR base values first, then roughness variation, normal detail, wear and decals.
5. **Add atmosphere and post**: fog, then light bloom, then depth of field if it helps.
6. **Review** against the checklist below.

### Three.js mapping

Check names and import paths against the installed version's documentation, since addons change between releases.

- Materials: `MeshStandardMaterial`, or `MeshPhysicalMaterial` for clearcoat, sheen and transmission
- Environment: `scene.environment` from an HDR file through `PMREMGenerator`, or `RoomEnvironment` when no file is available
- Color: color textures use `SRGBColorSpace`; normal, roughness, metalness and AO maps stay non-color
- Tone mapping: `renderer.toneMapping = ACESFilmicToneMapping`. With `EffectComposer`, finish with `OutputPass`
- Bevels: `RoundedBoxGeometry`, or the bevel options of `ExtrudeGeometry`
- Clutter: `InstancedMesh`. Decals: `DecalGeometry`
- AO: `GTAOPass` or a baked `aoMap`. Bloom: `UnrealBloomPass`. Depth of field: `BokehPass`. Fog: `FogExp2`
- Subsurface look: transmission with thickness is only an approximation; say so if accuracy matters
- No texture files: generate roughness and normal variation from canvas or shader noise
- Performance: cap the pixel ratio, instance repeated objects, and drop depth of field, then AO, first on weak devices

### Blender mapping

- Materials: Principled BSDF, with its Subsurface inputs for scattering
- Normal maps: Image Texture set to Non-Color, through a Normal Map node
- Edge wear: Geometry node Pointiness (Cycles) or a baked curvature map, multiplied by noise
- Bevels: Bevel modifier, limited by angle. Clutter: Geometry Nodes scatter
- Environment: HDRI in the World shader. Volumetrics: Principled Volume in a bounded domain
- Tone mapping: the view transform in Color Management. Use ACES where the installed version or OCIO config offers it, otherwise AgX or Filmic

In Unreal, Unity or Godot, apply the same principles with the engine's own features and check its current documentation.

## Critique mode

| Symptom | Likely cause | First fix |
|---|---|---|
| Looks like plastic | Uniform roughness, no environment | Add an HDRI and roughness variation |
| Object floats | No contact shadow or AO | Add a contact shadow and check it touches the surface |
| Looks like a toy | Too much depth of field, oversized bevels or texture detail | Reduce blur, shrink bevels and texture scale |
| Edges look razor-sharp | No bevels | Add micro-bevels |
| Metal is black | Nothing to reflect | Add an environment map |
| Flat and dull | Even lighting from every side | Use one clear key light, lower the fill, add a rim light |
| Washed out | Tone mapping applied twice, wrong color space, excess fog or bloom | Check the color pipeline, then lower the effects |
| Dirty but still fake | Wear spread evenly | Mask wear by contact, gravity and exposure |
| Empty or sterile | No scale cues | Add seams, decals and clustered clutter |

Name the two or three biggest causes and fix those before anything smaller.

## Final checklist

- Silhouette reads without textures
- Every object is grounded
- Highlights vary across surfaces and appear along edges
- Wear has a visible cause
- There is one clear main light direction
- Bloom, fog and blur support the subject without drawing attention
- Style and condition match what the user asked for