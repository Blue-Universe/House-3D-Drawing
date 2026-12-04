#!/usr/bin/env python3
"""Report a GLB file's size, meshes, triangle count and bounding box.

Pure standard library. Use it before delivery to re-read a generated GLB
and confirm it is the file embedded in the HTML viewer.

Usage:
    python3 glb_info.py model.glb
"""
import json
import struct
import sys


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    data = open(sys.argv[1], "rb").read()
    if data[:4] != b"glTF":
        print("not a GLB file")
        return 1
    json_len = struct.unpack_from("<I", data, 12)[0]
    gltf = json.loads(data[20:20 + json_len])

    tris = 0
    for mesh in gltf.get("meshes", []):
        for prim in mesh.get("primitives", []):
            idx = prim.get("indices")
            if idx is not None:
                tris += gltf["accessors"][idx]["count"] // 3
            else:
                pos = prim["attributes"]["POSITION"]
                tris += gltf["accessors"][pos]["count"] // 3

    lo = [float("inf")] * 3
    hi = [float("-inf")] * 3
    for mesh in gltf.get("meshes", []):
        for prim in mesh.get("primitives", []):
            acc = gltf["accessors"][prim["attributes"]["POSITION"]]
            for i in range(3):
                lo[i] = min(lo[i], acc["min"][i])
                hi[i] = max(hi[i], acc["max"][i])

    print(f"file: {sys.argv[1]}  bytes: {len(data)}")
    print(f"meshes: {len(gltf.get('meshes', []))}  triangles: {tris}")
    print(f"bbox min: {[round(v, 1) for v in lo]}")
    print(f"bbox max: {[round(v, 1) for v in hi]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
