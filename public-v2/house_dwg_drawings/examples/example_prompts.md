# Example prompts

Prompts a user can give an agent equipped with this skill, and what the
skill produces for each.

## 1. Cut one unit out of a shared DWG

> Here is our house DWG — the building has a left and a right unit. Extract
> the right-hand unit only.

Expected: a sheet inventory first, then one sample sheet cut at the party
wall midpoint and shown as PDF for checking, before the remaining sheets
are cut the same way. Elevations and sections are judged individually, with
all dimension chains kept.

## 2. Build one floor

> Build a 3D model of the first floor from these plans and elevations.

Expected: an annotation or wall-outline check first if anything is
ambiguous, then an open dollhouse model of that floor only, delivered as an
HTML viewer with the plan's own room labels, a GLB and a layered 3DFACE
DXF. Simplifications are stated at delivery.

## 3. Splice the floors

> Add the second floor to the basement and first floor model, and add the
> stairs.

Expected: only the splice file changes. The splice is rebuilt in one
writer, stairs are built in the shared stairwell with slab openings cut,
windows are aligned to the plans, and exterior faces are trimmed flush.

## 4. Check a detail

> Show me what is in the area south of the family room, and label everything.

Expected: a labelled top view of the current 3D model itself, not a crop of
the CAD plan.

## Sample data

`boxes_sample.json` is a one-wall, one-door box model in the format used by
`scripts/probe_openings.py` and `scripts/boxes_to_dxf.py`:

```bash
python3 ../scripts/probe_openings.py boxes_sample.json
python3 ../scripts/boxes_to_dxf.py boxes_sample.json sample.dxf
```
