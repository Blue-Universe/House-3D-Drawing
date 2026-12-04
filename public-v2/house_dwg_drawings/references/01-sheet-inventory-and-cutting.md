# Sheet inventory, conversion and cutting

## Inventory

- Read the title block on each sheet and list only the sheets the file actually holds.
- Treat a mention in the drawing directory table as a pointer only, never as proof that the sheet exists in the file.
- Call a sheet architectural only when its title block says so, never because it shows furniture or door and window openings.
- Never present a structural sheet as accurate for walls. Say which sheet governs wall thickness when the user asks.
- Ask for the architectural plan file when wall thickness or openings are the question and the file holds structural sheets only.
- Correct an earlier list or file name as soon as it is found wrong, and tell the user which sheets remain possible.

## Conversion

- Say which proprietary objects the converter dropped or approximated, and how that limits the result.
- Ask the user to export a PDF from CAD when conversion drops too much detail, and use that PDF to check the converted result.

## Cutting one unit from a shared sheet

- Cut one sheet as a sample first, then show it for checking before cutting the rest.
- For a floor plan, find the party wall or the paired axes between the units and cut at their midpoint. Keep the cut unit's own axes, labels, stairs and walls complete.
- Explode only the blocks that span the cut line, and keep their geometry unchanged when you do.
- Verify the cut by overlaying it on the matching half of the original and report how closely the lines match.
- Put the sheet name and the cut line on the delivered PDF so the user can check what was cut.

## Elevations and sections

- Never crop an elevation or section with one straight line. Judge first which parts belong to which drawing and which unit.
- Cut one elevation or section as a sample first when the sheet type is new.
- Find the full extent of the dimension strings, level marks and title that belong to the kept unit before setting the crop, and widen the crop until every one of them is inside it.
- Identify fragments that show the far unit in a side elevation and remove them, so only the near unit remains.
- Drop a sheet entirely when its main subject is the other unit, even when the kept unit appears faintly in the background, and tell the user why.
- Render every DIMENSION entity from the source into the PDF, and check the finished PDF for the full dimension chains before sending it.
- When several sheets overlap in one area, render only the target sheet's own layers and say which layers were kept and which were filtered out.
