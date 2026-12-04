# Building one floor

## Scope

- Build one floor at a time as an open dollhouse with walls, windows and columns only, and show that floor for checking before starting the next floor.
- Exclude furniture, cabinets, sanitary fixtures and other plan symbols from the wall model, and never draw them as walls.

## Levels

- Split floors by finished slab levels from the plans and elevations, never by the lowest point drawn on a floor plan.
- Treat a sunken courtyard, sunken bathroom or outside yard as local ground inside its own floor, and keep its level separate from the floor's main level.
- Take floor levels, eaves height and ridge height from the labels on the section and elevation drawings, never from an assumed roof slope.
- Align floor plans by axis label positions and wall correlation, and report the alignment tolerance reached.

## Geometry method

- Build the model as coordinate boxes on a 10mm grid snapped to the drawn face lines.
- Use a square closing element when rasterising wall bands, never a disk, so drawn right-angle corners stay sharp.
- Lay each floor slab so it extends under every wall and wall bottoms are embedded, so no wall hangs and no gap shows between slab and wall.
- Show a wall outline sheet with walls, railings, openings and arches in different colours for the user to check, before or alongside the first build of a floor.

## What is not modelled by default

- No glass panes, until each window is verified one by one.
- Interior doors are openings only, with no leaves, unless the user asks for leaves.
- State remaining simplifications, such as dormers or stairs not modelled, before delivery.
