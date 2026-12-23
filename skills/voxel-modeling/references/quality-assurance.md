# Quality Assurance and Release Gate

An asset is not "game-ready" merely because a model file exists.

## Visual gate

- [ ] Recognizable silhouette at gameplay distance.
- [ ] Required features from the brief are present.
- [ ] Proportions and orientation are correct.
- [ ] No distracting voxel noise or accidental gaps.
- [ ] Palette is coherent and readable under game lighting.
- [ ] No visible floating pieces, z-fighting, or broken faces.
- [ ] Reference match is assessed honestly where a reference was supplied.

## Geometry gate

- [ ] Dimensions match the modeling brief.
- [ ] Pivot/origin is intentional.
- [ ] Normals and face orientation are correct.
- [ ] No unintended disconnected components.
- [ ] Hidden/internal geometry is removed when safe.
- [ ] Modular connection points and snap grid align.
- [ ] Collision is simple and appropriate for gameplay.

## Technical gate

- [ ] Source/generator is included and reproducible.
- [ ] Export file exists and is non-empty.
- [ ] File extension matches the intended format.
- [ ] Materials and texture dependencies are present.
- [ ] Scale and axis conversion are documented.
- [ ] Naming and folder layout follow project conventions.
- [ ] Triangle/voxel/material/texture budgets are measured where possible.
- [ ] LOD and collision requirements are satisfied.

## Engine gate

- [ ] Asset imports into the target engine/version.
- [ ] Correct scale, orientation, pivot, and materials after import.
- [ ] Lighting/shadows look correct in a representative scene.
- [ ] Collision behaves as intended.
- [ ] Animation/attachments work where applicable.
- [ ] Runtime cost is acceptable or measured.

## Handoff statuses

Use explicit statuses:
- **PASS:** checked and evidence exists.
- **FAIL:** checked and a defect exists.
- **NOT CHECKED:** not executed or not observable.
- **NOT APPLICABLE:** requirement does not apply.

Never turn NOT CHECKED into PASS.
