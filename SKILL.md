# Build 3D models from house DWG drawings

## Inventory the file before you promise anything

- Read the title block on each sheet and list only the sheets the file actually holds.

- Treat a mention in the drawing directory table as a pointer only, and never as proof that the sheet exists in the file.

- Call a sheet architectural only when its title block says so, and never because it shows furniture or door and window openings.

- Correct an earlier list or file name as soon as you find it wrong, and tell the user which sheets remain possible.

- Ask the user for the architectural plan file when wall thickness or door and window openings are the question and this file holds structural sheets only.

- Never present a structural sheet as accurate for walls, and say which sheet governs wall thickness when the user asks.

## Convert and cut one sample first

- Cut one sheet as a sample first, then show it for checking before you cut the rest.

- For a floor plan, find the party wall or the paired axes between the units and cut at their midpoint, then keep the cut unit's own axes, labels, stairs and walls complete.

- Explode only the blocks that span the cut line, and keep their geometry unchanged when you do.

- Say which proprietary objects the converter dropped or approximated, and say how that limits the result.

- Verify the cut by overlaying it on the matching half of the original and report how closely the lines match.

- Show the user a PDF for viewing, and keep the DXF or DWG file as the working and source file.

- Put the sheet name and the cut line on the PDF so the user can check what was cut.

## Judge each elevation and section before you cut it

- Never crop an elevation or section with one straight line, and judge first which parts belong to which drawing and which unit.

- Cut one elevation or section as a sample first when the sheet type is new, and show it for checking before you cut the rest.

- Find the full extent of the dimension strings, level marks and title that belong to the kept unit before you set the crop, and widen the crop until every one of them is inside it.

- Identify the fragments that show the far unit in a side elevation and remove them, so only the near unit remains.

- Drop a sheet entirely when its main subject is the other unit, even when the kept unit appears faintly in the background, and tell the user why you dropped it.

- Render every DIMENSION entity from the source into the PDF, and check the finished PDF for the full dimension chains before you send it.

- When several sheets overlap in one area, render only the target sheet's own layers and say which layers you kept and which you filtered out.

## Annotate before you model a floor

- Work step by step from a selected-layer image when the user asks for annotation, marking walls and openings on that image and confirming the annotation before moving to the next step.

- Do not change the model until the annotation is agreed.

- Read the label and leader for a drawn band before you interpret it as a building part, and do not copy a feature to another segment without drawn evidence there.

- Distinguish wall face lines from insulation pattern, finish skin and pattern tiles, and never extend a wall footprint beyond the drawn face lines because of them.

- Treat small user screenshots as ambiguous between similar blanks, and confirm which blank, gap or opening they mean before you act.

- When the user asks what is in an area, show the current 3D model itself, such as its top view with names labelled, and not a crop of the CAD plan.

## Build one floor at a time

- Build one floor at a time as an open dollhouse with walls, windows and columns only, and show that floor for checking before you start the next floor.

- Split floors by finished slab levels from the plans and elevations, and never by the lowest point drawn on a floor plan.

- Treat a sunken courtyard, sunken bathroom or outside yard as local ground inside its own floor, and keep its level separate from the floor main level.

- Take floor levels, eaves height and ridge height from the labels on the section and elevation drawings, and never from an assumed roof slope.

- Align the floor plans by axis label positions and wall correlation, and report the alignment tolerance you reached.

- Classify plan lines by layer and colour before you build, and show a wall outline sheet with walls, railings, openings and arches in different colours for the user to check.

- Exclude furniture, cabinets, sanitary fixtures and other plan symbols from the wall model, and never draw them as walls.

- Expand INSERT blocks when you hunt plan geometry, including mirrored blocks, because stairs, windows, doors and railing profiles can sit inside a block.

- Check for doors in the plan's door-library INSERT blocks as well as in wall-line gaps, because the export keeps wall lines continuous under door blocks and a raster mask alone misses those doors.

- Clear door-leaf linework at mask level, and probe the finished opening to prove no leaf fragment remains in the doorway.

- Use a square closing element when you rasterise wall bands, and never a disk, so drawn right angle corners stay sharp.

- Include window block frame linework in the wall raster when a floor needs it, or window spans erode away.

- Build the model as coordinate boxes on a 10mm grid snapped to the drawn face lines, and probe every carved opening afterwards to prove it is open with its header in place.

- Build finish skin and insulation as their own layers when the user asks for them, and do not drop them or merge them into wall thickness.

- Clip floor slabs, finish skins and procedural runs to the drawn face lines, and split a run wherever the underlying wall line stops.

- Lay each floor so it extends under every wall and wall bottoms are embedded, so no wall hangs and no gap shows between slab and wall.

## Place openings by plan position and elevation height

- Follow the standing rule where plan and elevation disagree, with position from the plan and height from the elevation, unless the user gives a floor-specific override and you record that override.

- Measure each window and door opening on the elevation opening and frame layers, and never on moulding or facade band lines.

- Place a window or door taken from an elevation only on an exterior wall unless the plan draws that opening in an interior wall.

- Model no glass panes until each window's position and height has been verified one by one, and leave openings empty meanwhile.

- Make every door and window header exactly the thickness of its own wall, flush on both faces, and draw a header thickness plan when the user asks to check them.

- Treat interior doors as openings only with no leaves, unless the user asks for leaves.

- Change only the scope the user named, so an instruction about interior doors never changes terrace doors, exterior doors or windows.

- Check arch bands, balusters and other triangle-list geometry against the box frame after a build, because that geometry can sit offset from the boxes even when the boxes are correct.

- Verify pier, baluster and handrail counts by zoomed renders of each elevation band, and lay balusters at the drawn pitch instead of spreading them evenly.

- End every handrail at the wall's or pier's outer face, never inside the wall, and outline each railing run by its outer contours, where the long strip is the handrail and the concentric squares between are the piers.

- Keep a railing or pier the user explicitly told you to keep, even when the drawing does not show it, and note that choice in the model record.

## Splice floors into a whole-house model

- Change only the splice file when the user asks for splice-only work, and leave the per-floor files untouched.

- Rebuild the splice in one writer so every floor gets the same materials, outward normals and lighting, and verify signed volumes and top-face shading are consistent across floors.

- Check the winding of each source before you flip normals, because box geometry and model-space triangles can already face opposite ways.

- Take slab thickness from the section floor band and state it as approximate when finishes are included, then restack each floor so walls meet slab faces with no inter-floor overlap.

- Build stairs in the shared stairwell drawn on all floors, cut the floor openings over the well in each slab, and match riser count, tread depth and landing level to the plans.

- Trim exterior faces in the splice to the plan wall lines, because the plans are flush across floors even when separately measured wall bands bulge by different amounts.

- Check every facade against the elevations after splicing, listing mouldings and decorative lines that are present in the drawings and saying which ones the model has and which it does not.

- Build an annotated side elevation sheet from the side elevation plus the floor plans when asked, with dashed level lines, leader labels for each part and a relative-height table.

## Present, verify and report

- Deliver each floor as three files with fixed names, a self-contained HTML viewer with the plan's own room labels, a GLB, and a 3DFACE DXF layered WALL, SLAB and RAIL.

- Re-read the GLB before sending, confirm its bytes are the ones embedded in the viewer, and check the coordinate range of each layer against the drawing coordinates.

- Check that each named level in the model matches the labelled level on the source drawing, and fix any mismatch before delivery.

- State the simplifications before delivery, such as dormers, stairs and door leaves you did not model.

- Make a slim viewer by merging duplicate vertices when the full viewer is too large to open in the app, keeping the same triangles, and offer the slim file first.

- When you find an error in a delivered file, send the corrected file, say what changed, and say which earlier file to discard.

- Restore the earlier build exactly when the user orders a revert, do not reapply the rejected change, and ask what to change instead.

- Say up front when a build or conversion will take minutes, report real counts as the work runs, and tell the user when you switch to a faster approach.

- Check the finished PDF the way [Documents](/opt/muse/skills/documents/SKILL.md) describes, by reading its rendered pages before you send it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to export a PDF from CAD when the conversion drops too much detail, and use that PDF to check the converted result.

- Cut only the sheets the user names when the full set is still pending approval, and keep the rest as a named list for later.

- Offer a furnished architectural plan as the comparison sheet when the user questions wall accuracy, instead of rechecking the structural sheet alone.
