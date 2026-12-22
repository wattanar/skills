# Asset export

## Inspect the consumer
Check engine import settings, asset naming, coordinate origin, atlas layout, transparency and filtering. Preserve source files separately from generated exports. Do not overwrite existing assets without authorization.

## Export contract
Use lossless PNG for raster pixel art unless the project requires another format. Preserve alpha, native dimensions and intentional pixel edges. Record frame rectangles, pivots, durations and naming in the format the engine actually supports. Use padding or extrusion when needed to prevent atlas bleeding; test the importer.

## Integration
Configure nearest-neighbor sampling and appropriate pixel alignment when supported. Verify the sprite at runtime, including scaling, animation and placement. Check for clipping, texture bleeding and unexpected compression. Provide a manifest of files and instructions to import them; distinguish verified integration from untested assumptions.
