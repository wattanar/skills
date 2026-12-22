# Quality assurance

## Inspect actual output
Render or open the produced images; do not infer visual quality from code alone. Review at native size, integer zoom and in the target scene. Compare against the request, references and existing art. Check silhouette, contrast, palette, lighting, cluster coherence, readability and consistency.

## Automated checks
Where practical, verify file existence, dimensions, alpha, frame bounds, frame count, duration, atlas bounds and metadata consistency. Test tile seams and animation loops visually as well as structurally. Avoid treating a successful export as proof of artistic quality.

## Iterate
List concrete defects, fix the highest-impact ones, regenerate and inspect again. Compare before/after at the same scale. Preserve editable sources and reproducible generation steps. Report checks actually performed, unresolved issues and limitations honestly.
