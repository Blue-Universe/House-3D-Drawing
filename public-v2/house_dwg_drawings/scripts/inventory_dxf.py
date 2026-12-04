#!/usr/bin/env python3
"""Inventory a DXF file: layers, entity counts, block names and texts.

Usage:
    python3 inventory_dxf.py <file.dxf> [--json]

Requires ezdxf (pip install ezdxf). This is the first step of the skill:
list only what the file actually holds before promising any sheet.
"""
import argparse
import collections
import json
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dxf")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args()

    try:
        import ezdxf
    except ImportError:
        print("ezdxf is required: pip install ezdxf", file=sys.stderr)
        return 2

    doc = ezdxf.readfile(args.dxf)
    msp = doc.modelspace()

    by_type = collections.Counter()
    by_layer = collections.Counter()
    texts = []
    for e in msp:
        by_type[e.dxftype()] += 1
        by_layer[e.dxf.layer] += 1
        if e.dxftype() in ("TEXT", "MTEXT"):
            t = e.text if e.dxftype() == "MTEXT" else e.dxf.text
            t = (t or "").strip()
            if t:
                texts.append(t)

    report = {
        "file": args.dxf,
        "dxf_version": doc.dxfversion,
        "layers": sorted(doc.layers.entries.keys()) if hasattr(doc.layers, "entries") else [l.dxf.name for l in doc.layers],
        "blocks": sorted(b.name for b in doc.blocks if not b.name.startswith("*")),
        "entities_total": sum(by_type.values()),
        "entities_by_type": dict(by_type.most_common()),
        "entities_by_layer": dict(by_layer.most_common()),
        "insert_blocks": sorted({e.dxf.name for e in msp if e.dxftype() == "INSERT"}),
        "dimension_count": by_type.get("DIMENSION", 0),
        "texts": texts,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"file: {report['file']}  DXF {report['dxf_version']}")
        print(f"entities: {report['entities_total']}  dimensions: {report['dimension_count']}")
        print("by type:", report["entities_by_type"])
        print("layers:", ", ".join(report["layers"]))
        print("insert blocks:", ", ".join(report["insert_blocks"]) or "(none)")
        print(f"texts ({len(texts)}):")
        for t in texts:
            print("  ", t)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
