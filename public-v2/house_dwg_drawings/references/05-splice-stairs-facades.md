# Splicing floors, stairs and facades

## Splice discipline

- Change only the splice file when the user asks for splice-only work. Leave the per-floor files untouched.
- Rebuild the splice in one writer so every floor gets the same materials, outward normals and lighting.
- Verify signed volumes are positive and top-face shading is consistent across floors.
- Check the winding of each source before flipping normals, because box geometry and model-space triangles can already face opposite ways.

## Slabs and stacking

- Take slab thickness from the section floor band and state it as approximate when finishes are included.
- Restack each floor so walls meet slab faces, with no inter-floor overlap and no embedded leftovers from earlier builds.

## Stairs

- Build stairs in the shared stairwell drawn on all floors.
- Cut the floor openings over the well in each slab the stair passes through.
- Match riser count, tread depth and landing level to the plans, and state the riser height arithmetic at delivery.

## Facades

- Trim exterior faces in the splice to the plan wall lines. The plans are usually flush across floors even when separately measured wall bands bulge by different amounts.
- After splicing, check every facade against the elevations.
- List the mouldings and decorative lines present in the drawings, and say which ones the model has and which it does not. Do not silently add or omit them.
- Build an annotated side elevation sheet from the side elevation plus the floor plans when asked, with dashed level lines, leader labels for each part and a relative-height table.
