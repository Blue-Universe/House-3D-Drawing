#!/usr/bin/env python3
"""Turn a JSON list of axis-aligned model boxes into a layered 3DFACE DXF.

Input JSON: a list of boxes, each
    {"min": [x, y, z], "max": [x, y, z], "layer": "WALL"}
Coordinates are millimetres. Faces are written as 3DFACE entities on the
box's layer (default WALL), matching the skill's DXF deliverable format
(WALL / SLAB / RAIL layers, units mm).

Usage:
    python3 boxes_to_dxf.py boxes.json out.dxf
"""
import json
import sys

# Six faces of a box, as index quads into the 8 corners below.
FACES = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1),
         (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]


def corners(b):
    (x1, y1, z1), (x2, y2, z2) = b["min"], b["max"]
    return [(x1, y1, z1), (x2, y1, z1), (x2, y2, z1), (x1, y2, z1),
            (x1, y1, z2), (x2, y1, z2), (x2, y2, z2), (x1, y2, z2)]


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    boxes = data["boxes"] if isinstance(data, dict) else data
    out = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4",
           "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    n = 0
    for b in boxes:
        cs = corners(b)
        layer = str(b.get("layer", "WALL"))
        for f in FACES:
            pts = [cs[i] for i in f]
            out += ["0", "3DFACE", "8", layer]
            for i, (x, y, z) in enumerate(pts):
                out += [f"1{i}", f"{x:g}", f"2{i}", f"{y:g}", f"3{i}", f"{z:g}"]
            n += 1
    out += ["0", "ENDSEC", "0", "EOF"]
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"wrote {n} faces from {len(boxes)} boxes to {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
