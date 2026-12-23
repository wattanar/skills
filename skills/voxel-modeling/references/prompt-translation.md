# Prompt Translation and Modeling Specification

## Purpose

Convert everyday language into modeling instructions without requiring the user to know 3D terminology.

## Translation table

| User says | Translate into |
|---|---|
| "chunky" | Large primary masses, broad steps, low-frequency detail |
| "cute" | Exaggerated proportions, rounded/soft silhouette, simplified features |
| "realistic" | Plausible construction, functional part relationships, restrained stylization |
| "detailed" | Add purposeful secondary/tertiary forms; do not blindly increase resolution |
| "readable from far away" | Strong silhouette, high-value separation, remove tiny features |
| "make it fit in my game" | Match engine scale, camera, pivot, collision, import conventions |
| "like this image" | Extract silhouette, proportions, palette, key features, and view direction |
| "modular" | Shared dimensions, snap increments, repeatable connection points |
| "low poly voxel" | Low grid resolution, discrete stepped surfaces, limited palette |
| "smooth voxel" | Smooth source geometry voxelized at chosen resolution, then cleaned |
| "game ready" | Source, export, materials, pivot, scale, collision, preview, import verification |

## Modeling brief template

```yaml
asset:
  name: [short-name]
  category: [prop|weapon|character|creature|building|vehicle|environment|modular]
  gameplay_role: [purpose]
  static_or_animated: [static|animated]
style:
  direction: [visual style]
  voxel_language: [chunky|medium|fine|hybrid]
  palette_mood: [description]
  edge_treatment: [stepped|beveled|rounded|mixed]
shape:
  silhouette: [dominant outline]
  proportions: [relative dimensions]
  primary_forms: [large masses]
  secondary_forms: [functional features]
  signature_details: [must-read details]
scale:
  world_dimensions: [width, height, depth]
  voxel_size_or_grid: [value or inferred]
camera:
  type: [isometric|top-down|side|first-person|third-person]
  important_views: [angles]
engine:
  target: [engine and version]
  export: [format]
  pivot: [location]
  collision: [required shape]
  animation: [requirements]
constraints:
  budgets: [voxel/triangle/material/texture/performance]
acceptance:
  must_have: [observable requirements]
  must_not_have: [failure conditions]
```

## Ambiguity policy

Infer non-critical details. Ask one question only when the answer changes the modeling approach materially, such as:
- static prop versus articulated/animated character;
- first-person weapon view versus world pickup;
- a specific engine/export pipeline that has incompatible requirements;
- whether the reference must be matched closely or only used as inspiration.

Do not ask the user to choose voxel dimensions if they have not specified them. Estimate from scale and camera, then show the chosen values and why.

## Example translation

User: "Make a cool voxel assault rifle for my FPS. Detailed but readable."

Translate:
- Category: weapon / first-person hero asset.
- Camera: first-person; prioritize left/right 3/4 and aiming view.
- Primary silhouette: stock, receiver, handguard, barrel, magazine.
- Secondary forms: optic, rail, grip, trigger guard, muzzle device.
- Tertiary details: screws, grooves, markings only if visible at normal FOV.
- Style: medium-density voxel with crisp stepped edges.
- Materials: dark receiver, slightly lighter furniture, restrained metal highlights, one accent.
- Technical: separate moving parts only if animation requires them; pivot at grip/weapon origin; muzzle and magazine attachment points; collision proxy only if used as a world pickup.
- Acceptance: weapon reads instantly at gameplay size; no tiny noise; attachments align; no floating geometry.
