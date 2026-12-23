# Voxel Density and Resolution Control

## The governing rule

Choose the coarsest voxel grid that preserves the required silhouette and gameplay-visible features. Increase resolution only when a specific defect cannot be solved with shape design, palette separation, or camera-aware presentation.

## Inputs

1. World dimensions (width, height, depth).
2. Desired voxel size or grid dimensions.
3. Gameplay camera and expected screen-space asset size.
4. Smallest feature that must remain visible.
5. Platform and asset budgets.
6. Whether the asset is hero, mid-ground, or background content.

## Planning formulas

For world dimension `D` and voxel edge length `s`:

`grid_dimension = ceil(D / s)`

Approximate grid cells:

`Nx × Ny × Nz`

This is the volume of the grid, not the number of occupied voxels. Occupancy depends on the model's shape.

If a feature has world width `f`, it spans approximately `f / s` voxels. Features narrower than one voxel cannot be represented reliably; features only one voxel wide may flicker or disappear at distance.

## Detail tiers

Use these as descriptive starting points, not fixed standards:

| Tier | Typical intent | Construction |
|---|---|---|
| Coarse | distant props, blockout, stylized icons | few large masses, broad steps |
| Medium | ordinary gameplay props | readable secondary forms |
| Fine | hero props, close-up weapons | more edge control and selected small details |
| Very fine | close inspection / special showcase | only when budget and camera justify it |

Always report actual grid dimensions and voxel size rather than only saying "high detail."

## Screen-space test

Estimate how many pixels the asset occupies at its expected gameplay distance. If a feature projects to less than roughly 1–2 pixels, it is unlikely to read consistently. Do not spend geometry budget on invisible details. The exact threshold depends on anti-aliasing, motion, contrast, and display resolution.

## Resolution decision sequence

1. Block out at coarse resolution.
2. Render at the gameplay camera and intended output resolution.
3. Identify the smallest important feature that fails.
4. Determine whether the failure is caused by:
   - insufficient grid resolution;
   - poor silhouette or proportions;
   - weak value/color contrast;
   - occlusion from the gameplay angle;
   - bad lighting/material response.
5. Increase resolution only for resolution-caused failures.
6. Rebuild or resample, then re-inspect. Avoid repeatedly subdividing the entire model when only one region needs refinement.

## Budget reporting

Report:
- voxel size in world units;
- grid dimensions;
- total grid cells;
- occupied voxels, if measurable;
- triangle count after surface meshing, if measurable;
- material slots and texture dimensions;
- source/export file sizes;
- LODs and collision complexity.

Never infer occupied voxel count from total grid cells. Never equate voxel count with triangle count or runtime memory.
