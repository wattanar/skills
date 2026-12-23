#!/usr/bin/env python3
"""Basic handoff validator for a voxel asset spec and exported file.

Checks metadata and file presence only. It does not parse .vox/.glb/.fbx,
render the model, or verify import into an engine.
"""
import argparse
import json
import os
import sys
from pathlib import Path

REQUIRED = ("name", "category", "engine", "export_format", "dimensions_m", "pivot")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spec", required=True, help="Path to asset spec JSON")
    p.add_argument("--asset", required=True, help="Path to exported asset")
    args = p.parse_args()

    errors = []
    spec_path = Path(args.spec)
    asset_path = Path(args.asset)

    try:
        data = json.loads(spec_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: cannot read spec JSON: {exc}")
        return 1

    asset = data.get("asset")
    if not isinstance(asset, dict):
        errors.append("spec must contain an 'asset' object")
        asset = {}

    for key in REQUIRED:
        if key not in asset:
            errors.append(f"missing required spec field: asset.{key}")

    dims = asset.get("dimensions_m")
    if isinstance(dims, dict):
        for axis in ("width", "height", "depth"):
            value = dims.get(axis)
            if not isinstance(value, (int, float)) or value <= 0:
                errors.append(f"dimensions_m.{axis} must be a positive number")
    else:
        errors.append("asset.dimensions_m must be an object with width/height/depth")

    expected = str(asset.get("export_format", "")).lower()
    actual = asset_path.suffix.lower()
    if expected and actual and expected != actual:
        errors.append(f"extension mismatch: spec expects {expected}, file is {actual}")

    if not asset_path.is_file():
        errors.append(f"asset file does not exist: {asset_path}")
    elif asset_path.stat().st_size <= 0:
        errors.append("asset file is empty")
    else:
        print(f"Asset file: {asset_path} ({asset_path.stat().st_size:,} bytes)")

    if errors:
        print("FAIL")
        for item in errors:
            print(f" - {item}")
        return 1

    print("PASS: basic spec and file-presence checks")
    print("NOT CHECKED: file parsing, visual quality, engine import, materials, collision, runtime cost")
    return 0


if __name__ == "__main__":
    sys.exit(main())
