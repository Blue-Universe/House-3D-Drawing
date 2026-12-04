# Openings, headers, arches and railings

## Position and height

- Follow the standing rule where plan and elevation disagree: position follows the plan and height follows the elevation, unless the user gives a floor-specific override. Record any override in the project record.
- Measure each window and door opening on the elevation opening and frame layers, never on moulding or facade band lines.
- Place a window or door taken from an elevation only on an exterior wall unless the plan draws that opening in an interior wall.
- Probe every carved opening afterwards to prove it is open, with its header in place. `scripts/probe_openings.py` automates this check for box models.

## Headers

- Make every door and window header exactly the thickness of its own wall, flush on both faces.
- When a wall changes thickness beside a doorway, ask which side the header should match instead of guessing.
- Draw a header thickness plan, labelling every door and window header, when the user asks to check them.
- Change only the scope the user named. An instruction about interior door headers never changes terrace doors, exterior doors or windows.

## Arches and triangle-list geometry

- Check arch bands, balusters and other triangle-list geometry against the box frame after a build. That geometry can sit offset from the boxes, for example by one storey band, even when the boxes are correct.
- Verify arch springing and crown levels against the elevation, and that arch tops do not pass the wall top.

## Railings, piers and balusters

- Verify pier, baluster and handrail counts by zoomed renders of each elevation band.
- Lay balusters at the drawn pitch instead of spreading them evenly.
- End every handrail at the wall's or pier's outer face, never inside the wall.
- Outline each railing run by its outer contours: the long strip is the handrail and the concentric squares between are the piers.
- Check sloped railings separately. A sloped fence follows its stringer continuously and is not a stepped copy of a level railing.
- Keep a railing or pier the user explicitly told you to keep, even when the drawing does not show it, and note that choice in the project record.
