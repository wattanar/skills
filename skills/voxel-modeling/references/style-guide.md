# Voxel Art Style Guide

## Silhouette first

- Read the asset as a flat black shape before adding material detail.
- Make category-defining features obvious: a rifle needs a barrel/stock/receiver relationship; a tree needs a distinct crown/trunk; a building needs a readable roofline and entrance.
- Avoid tangencies where separate forms barely touch in the camera view.
- Check the outline from the actual gameplay angle.

## Shape hierarchy

Build in this order:
1. Primary masses: overall volume and silhouette.
2. Secondary masses: functional parts, panels, limbs, roof sections, wheels.
3. Tertiary accents: bolts, seams, trims, labels, small highlights.

A tertiary detail must not compete with the primary silhouette.

## Voxel rhythm

- Keep a deliberate step size and avoid accidental one-voxel noise.
- Use repeated increments for bevels, stairs, armor plates, and trim.
- Vary shape rhythm intentionally; avoid every edge having the same repeated pattern.
- Remove hidden/internal geometry when it is not needed for animation or modular assembly.
- Avoid z-fighting and coplanar surfaces.

## Palette

Organize colors by material roles:
- base;
- shadow;
- highlight;
- accent;
- emissive (only when required).

Use value separation before hue variation. Keep accent colors sparse and purposeful. Avoid assigning a unique color to every small part.

## Readability and lighting

- Important parts need contrast against adjacent parts and the environment.
- Do not rely on tiny texture details to communicate function.
- Verify under the game's actual lighting and tone mapping.
- If a dark object disappears against a dark environment, change value grouping or silhouette rather than adding random bright pixels.

## Consistency across an asset set

- Reuse palette roles, edge-step conventions, dimensions, and material language.
- Keep modular assets aligned to a shared grid.
- Compare new assets beside approved assets, not only in isolation.
