# Procedural Voxel Assets

Install by extracting the ZIP into `~/.agents/skills/`.
The archive contains `procedural-voxel-assets/SKILL.md`.

## Example prompt

Create a detailed voxel blacksmith shop for my Three.js game. Keep its
world dimensions fixed. Use a target resolution of 128 along the longest
axis and selectively refine roof tiles, stonework, window frames and
hinges with smaller aligned boxes. Preserve the silhouette and use
surface meshing rather than one mesh per voxel. Render at the gameplay
camera and compare before and after refinement. Report geometry costs.

## Configuration

`voxelSize` overrides `density`, which overrides `targetResolution`.
The default is the existing medium preset. `minimumVoxelSize` is an
optional lower bound for adaptive refinement; implement and validate it
in the project's generator. The skill describes requirements, not a
ready-made generator. See SKILL.md for validation and quality gates.
