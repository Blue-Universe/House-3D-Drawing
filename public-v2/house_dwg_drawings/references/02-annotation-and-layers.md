# Annotation and layer reading

## Annotate before modelling

- Work step by step from a selected-layer image when the user asks for annotation, marking walls and openings on that image and confirming the annotation before moving to the next step.
- Do not change the model until the annotation is agreed.
- Treat small user screenshots as ambiguous between similar blanks. Confirm which blank, gap or opening they mean before acting.

## Read labels before geometry

- Read the label and leader for a drawn band before interpreting it as a building part.
- Do not copy a feature to another segment without drawn evidence there. A drainage channel drawn at one terrace is not a step, and does not appear at another terrace unless drawn there.
- Check room names, columns and openings against the plan labels and layers. Do not place a room, column or window from a guessed position.

## Layers are different materials

- Classify plan lines by layer and colour before building.
- Distinguish wall face lines from insulation pattern, finish skin and pattern tiles. Never extend a wall footprint beyond the drawn face lines because of them.
- Build finish skin and insulation as their own layers when the user asks for them. Do not drop them and do not merge them into wall thickness.
- Clip floor slabs, finish skins and procedural runs to the drawn face lines, and split a run wherever the underlying wall line stops.

## Blocks hide geometry

- Expand INSERT blocks when hunting plan geometry, including mirrored blocks. Stairs, windows, doors and railing profiles can sit inside a block.
- Check for doors in the plan's door-library INSERT blocks as well as in wall-line gaps, because an export can keep wall lines continuous under door blocks and a raster mask alone misses those doors.
- Include window block frame linework in the wall raster when a floor needs it, or window spans erode away.
- Clear door-leaf linework at mask level, and probe the finished opening to prove no leaf fragment remains in the doorway.
