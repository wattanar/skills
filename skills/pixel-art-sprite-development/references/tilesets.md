# Tilesets

## Contract
Determine tile size, grid, terrain types, camera perspective and engine tile format. Specify which edges and corners must connect. Separate ground, decoration and collision layers when appropriate.

## Construction
Build repeatable base tiles and test in a large grid. Match edge pixels across neighbors; create transitions, inner and outer corners, and variations for the chosen autotile scheme. Do not assume a particular bitmask: inspect the engine or existing map format. Keep variation subtle enough to avoid obvious repetition.

## Validation
Test every supported adjacency, corners, isolated tiles and narrow paths. Inspect seams at native and scaled sizes. Export tile IDs, atlas coordinates and any collision metadata in the project's expected format. Visualize a sample map and check placement in the engine if available.
