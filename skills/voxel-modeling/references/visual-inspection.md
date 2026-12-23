# Visual Inspection and Iteration

## Required views

Capture the view that represents actual play first. Add supporting views:
- gameplay camera;
- three-quarter view;
- front, side, and rear for complex assets;
- top view for layout/footprint;
- neutral material/lighting view for geometry and palette inspection.

## Review order

1. **Recognition:** Can the asset be identified instantly?
2. **Silhouette:** Does the outline match the brief?
3. **Proportion:** Are relative dimensions and focal features correct?
4. **Construction:** Are parts connected and plausible?
5. **Readability:** Do important features survive at gameplay size?
6. **Palette:** Are material roles and contrast clear?
7. **Occlusion:** Are key parts hidden from the main camera?
8. **Artifacts:** Are there holes, floating voxels, z-fighting, broken normals, or unwanted seams?
9. **Engine appearance:** Does the imported asset still look correct under real lighting?

## Iteration loop

For each pass:
1. Capture a fresh preview.
2. Compare it with the brief/reference and the previous accepted preview.
3. Write a short defect list ordered by impact.
4. Fix the highest-impact issue first.
5. Re-render and verify that the fix worked and did not damage another feature.
6. Stop when acceptance criteria pass or remaining defects are explicitly accepted.

Do not change many unrelated variables in one pass. This makes cause and effect difficult to evaluate.

## Evidence discipline

- Include preview paths and capture timestamps or build identifiers when useful.
- Distinguish "script completed" from "preview inspected."
- Distinguish "export file exists" from "export imported successfully."
- If the agent cannot view images, say so. Provide objective metadata and request human visual review.
