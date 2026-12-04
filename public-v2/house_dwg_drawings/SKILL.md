---
name: house_dwg_drawings
description: Extract one unit from a house DWG and build verified 3D block models from its plans and elevations, floor by floor and spliced. Use when a user provides house or residential CAD drawings (DWG/DXF) and wants a single unit cut out, floor plans or elevations as PDF, a 3D model of one floor, or a whole-house spliced 3D model.
---

# Build 3D models from house DWG drawings

Work sample-first and floor-by-floor. Never promise a result before the drawing inventory is verified, and never treat a sample or one finished floor as approval for the rest.

## Workflow

1. **Inventory the file.** List only the sheets the file actually holds, from their title blocks. Distinguish architectural sheets from structural sheets, and say which sheet governs walls. See `references/01-sheet-inventory-and-cutting.md`.
2. **Convert and cut one sample.** Cut one sheet first and show it for checking. For multi-unit plans, cut at the party wall midpoint and keep the chosen unit complete.
3. **Judge each elevation and section on its own.** Never crop with one straight line. Keep all dimension strings and level marks that belong to the kept unit, and drop sheets whose main subject is another unit. See `references/01-sheet-inventory-and-cutting.md`.
4. **Annotate before modelling.** Mark walls and openings on a selected-layer image and confirm the annotation with the user before changing any model. Read labels and leaders before interpreting geometry. See `references/02-annotation-and-layers.md`.
5. **Build one floor at a time.** Build an open dollhouse of walls, windows and columns, split by finished slab levels, and show that floor before starting the next. See `references/03-floor-modelling.md`.
6. **Place openings by rule.** Position follows the plan, height follows the elevation, unless the user records a floor-specific override. Headers match their wall thickness exactly. See `references/04-openings-headers-railings.md`.
7. **Splice only when asked.** Change only the splice file, rebuild it in one writer for consistent colour and normals, build the stairs, and trim facades flush to the plan lines. See `references/05-splice-stairs-facades.md`.
8. **Verify and deliver.** Run the checks in `references/06-verification-checklist.md`. Deliver drawings as PDF with DXF/DWG as source, and each floor model as an HTML viewer, a GLB and a 3DFACE DXF.

## Hard rules

- Change only the scope the user named. An instruction about interior doors never changes terrace doors, exterior doors or windows.
- Restore the earlier build exactly when the user orders a revert, and never re-apply a rejected change in a new form.
- Model no glass until each window position and height is verified one by one.
- Use a square closing element when rasterising wall bands, never a disk, so right-angle corners stay sharp.
- Expand INSERT blocks, including mirrored ones, when hunting geometry. Doors, windows, stairs and railing profiles hide inside them.
- Insulation patterns, finish skins and pattern tiles are not walls and never extend a wall beyond its drawn face lines.
- State simplifications and unverified points at delivery instead of silently resolving them.

## Tools in this skill

- `scripts/inventory_dxf.py` lists a DXF file's layers, entity counts, block names and text, as the first inventory step.
- `scripts/boxes_to_dxf.py` turns a JSON list of model boxes into a layered 3DFACE DXF.
- `scripts/probe_openings.py` checks that carved openings are actually open and that a header remains above each one.
- `scripts/glb_info.py` reports a GLB file's meshes, triangle count and bounding box before delivery.
- `assets/project_record_template.md` records levels, overrides, keep decisions and reverts for a project.

## Output conventions

- Drawings for viewing are always PDF. DXF and DWG are working and source files.
- Each floor model is delivered as three files: a self-contained HTML viewer with the plan's own room labels, a GLB, and a 3DFACE DXF layered WALL, SLAB and RAIL.
- When the user asks what is in an area, show the current 3D model itself, such as a labelled top view, not a crop of the CAD plan.
