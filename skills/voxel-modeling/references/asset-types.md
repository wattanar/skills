# Asset Type Modeling Notes

## Props

Prioritize recognizable silhouette, believable contact with the ground, correct scale, and a useful pivot. Add collision only if gameplay needs it.

## Weapons

Separate the major functional forms: stock, receiver, barrel, handguard, magazine, grip, sights, and attachments. For first-person assets, inspect the aiming view and camera clipping. Define attachment sockets and animation pivots where required. Keep tiny markings subordinate.

## Characters

Establish body proportions and pose before facial detail. Confirm whether the character is static, skeletal, or made from rigid voxel parts. Define joint pivots and deformation strategy early. Keep hands, feet, head, and equipment readable at gameplay scale.

## Creatures

Prioritize species-defining silhouette: head shape, body posture, tail, wings, horns, or other signature features. Avoid noisy scales unless they survive at camera distance. Check the silhouette from gameplay and profile views.

## Buildings

Use a clear foundation, wall masses, roofline, openings, and focal feature. For modular buildings, standardize wall height, floor height, door/window dimensions, roof connections, and snap increments. Avoid placing tiny props that merge into noise at the isometric camera.

## Vehicles

Make wheel/track placement, cabin, chassis, and direction readable. Check ground contact and wheel clearance. Define wheel pivots and steering/animation requirements. Ensure vehicle dimensions fit gameplay collision and navigation.

## Environments and modular kits

Define grid unit, tile dimensions, edge/corner variants, walkable surfaces, collision, and adjacency rules. Test a small assembled layout early to catch seams, gaps, and scale mismatch.
