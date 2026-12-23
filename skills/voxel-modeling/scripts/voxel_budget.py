#!/usr/bin/env python3
"""Estimate a voxel grid from world dimensions and voxel edge length.

This is a planning helper only. Grid cells are not occupied voxel count,
triangle count, GPU memory, or a performance guarantee.
"""
import argparse
import math


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--width", type=float, required=True, help="World width")
    p.add_argument("--height", type=float, required=True, help="World height")
    p.add_argument("--depth", type=float, required=True, help="World depth")
    p.add_argument("--voxel-size", type=float, required=True, help="Voxel edge length in same units")
    args = p.parse_args()

    values = (args.width, args.height, args.depth, args.voxel_size)
    if any(v <= 0 for v in values):
        p.error("All dimensions and voxel size must be greater than zero.")

    dims = tuple(math.ceil(v / args.voxel_size) for v in values[:3])
    cells = math.prod(dims)
    print("Voxel grid estimate")
    print(f"  world dimensions : {args.width:g} × {args.height:g} × {args.depth:g}")
    print(f"  voxel edge       : {args.voxel_size:g}")
    print(f"  grid dimensions  : {dims[0]} × {dims[1]} × {dims[2]}")
    print(f"  total grid cells : {cells:,}")
    print("  occupied voxels  : unknown (depends on shape)")
    print("  triangle count   : unknown (depends on meshing/export)")
    print("Note: choose resolution by gameplay-camera readability, not this count alone.")


if __name__ == "__main__":
    main()
