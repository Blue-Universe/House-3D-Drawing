# Verification checklist

Run these checks before any delivery. Report the results, not just the files.

## Drawings

- [ ] The sheet list matches the title blocks in the file.
- [ ] The sample sheet was shown and checked before the rest were cut.
- [ ] The finished PDF contains the full dimension chains and level marks for the kept unit.
- [ ] No fragment of another unit remains in the kept unit's sheets.

## One floor

- [ ] Every opening was probed and is open, with its header in place and no leaf fragments left.
- [ ] Every header is the same thickness as its wall and flush on both faces.
- [ ] Wall corners are sharp right angles where the drawing draws them sharp.
- [ ] The slab extends under every wall, with no gaps and no hanging walls.
- [ ] Room labels in the viewer are the plan's own labels.
- [ ] Levels in the model match the labelled levels on the source drawings.
- [ ] Arch and baluster geometry was checked against the box frame for offsets.
- [ ] Simplifications and unverified points are stated.

## Splice

- [ ] Per-floor files were not changed by splice-only work.
- [ ] Normals and shading are consistent across all floors.
- [ ] Windows align across floors where the plans align them.
- [ ] Stair openings are cut in every slab the stair passes through.
- [ ] Exterior faces are flush to the plan lines on all sides.

## Files

- [ ] The GLB was re-read after writing, and its bytes are the ones embedded in the viewer. `scripts/glb_info.py` reports its size, meshes, triangles and bounding box.
- [ ] The DXF layer coordinate ranges match the drawing coordinates.
- [ ] If the viewer is too large to open in-app, a slim version with merged duplicate vertices was also delivered, with the same triangle count.
- [ ] When a delivered file was wrong, the corrected file was sent with a note saying what changed and which earlier file to discard.
