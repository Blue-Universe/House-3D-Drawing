#!/usr/bin/env python3
"""Probe carved openings in a box model.

Input JSON:
    {"boxes":    [{"min": [x,y,z], "max": [x,y,z], "layer": "WALL"}, ...],
     "openings": [{"name": "D1", "min": [x,y,z], "max": [x,y,z],
                   "header_above": true}, ...]}

For each opening this checks, at the opening's centre point:
  - no box fills the opening volume at mid height (the opening is open), and
  - when header_above is true, a box does cover the point just above the
    opening's top (the header is in place).

Exits non-zero and prints FAIL lines when a check fails, so it can gate a
delivery. Coordinates are millimetres.

Usage:
    python3 probe_openings.py model.json
"""
import json
import sys


def contains(box, x, y, z):
    return (box["min"][0] <= x <= box["max"][0]
            and box["min"][1] <= y <= box["max"][1]
            and box["min"][2] <= z <= box["max"][2])


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    boxes = data["boxes"]
    failures = 0
    for o in data["openings"]:
        cx = (o["min"][0] + o["max"][0]) / 2
        cy = (o["min"][1] + o["max"][1]) / 2
        mid_z = (o["min"][2] + o["max"][2]) / 2
        if any(contains(b, cx, cy, mid_z) for b in boxes):
            print(f"FAIL {o['name']}: opening is blocked at its centre")
            failures += 1
            continue
        if o.get("header_above", True):
            hz = o["max"][2] + 1
            if not any(contains(b, cx, cy, hz) for b in boxes):
                print(f"FAIL {o['name']}: no header above the opening")
                failures += 1
                continue
        print(f"OK   {o['name']}")
    print(f"{len(data['openings']) - failures}/{len(data['openings'])} openings pass")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
