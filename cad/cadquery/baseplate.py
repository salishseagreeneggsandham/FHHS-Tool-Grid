"""Generate a drawer's Gridfinity baseplate as bed-sized tiles plus filler strips.

The tiles are pure grid. The gap between the grid and the drawer walls is taken
up by separate filler strips, so a wrong drawer measurement only means
reprinting a cheap strip, not a tile.

Example (Kobalt 5-drawer cabinet, about 32 x 16 in inside):
    python baseplate.py --drawer-w 806 --drawer-d 406 --printer h2d --out ../../stl/baseplate
"""
import argparse
import json
import math
from pathlib import Path

import cadquery as cq

import gridfinity as gf

# Usable bed size in mm, with a margin left for the brim and the purge area.
PRINTERS = {
    "x1c": 256 - 6,   # Bambu X1C: 256 x 256 mm bed
    "h2d": 300 - 6,   # Bambu H2D: [verify] about 325 x 320 single nozzle, 300 x 320 with both nozzles
}


def split(n_cells, max_cells):
    """Split n_cells into the fewest near-equal runs that each fit on the bed."""
    parts = math.ceil(n_cells / max_cells)
    base, extra = divmod(n_cells, parts)
    return [base + 1] * extra + [base] * (parts - extra)


def strips(total_len, width, max_len):
    """Cut a long filler strip into lengths that fit on the bed."""
    parts = math.ceil(total_len / max_len)
    return [total_len / parts] * parts if width > 0.5 else []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--drawer-w", type=float, required=True, help="inside width at the floor, mm")
    ap.add_argument("--drawer-d", type=float, required=True, help="inside depth at the floor, mm")
    ap.add_argument("--clearance", type=float, default=2.0, help="total slack left in each direction, mm")
    ap.add_argument("--printer", choices=PRINTERS, default="x1c")
    ap.add_argument("--out", type=Path, default=Path("out"))
    ap.add_argument("--step", action="store_true", help="also write STEP files")
    ap.add_argument("--no-connectors", dest="connectors", action="store_false",
                    help="plain lite tiles with no skirt or butterfly clips")
    a = ap.parse_args()

    bed = PRINTERS[a.printer]
    nx = int((a.drawer_w - a.clearance) // gf.GRID)
    ny = int((a.drawer_d - a.clearance) // gf.GRID)
    side_gap = (a.drawer_w - a.clearance - nx * gf.GRID) / 2   # one strip on each side
    back_gap = a.drawer_d - a.clearance - ny * gf.GRID          # one strip along the back

    cols = split(nx, int(bed // gf.GRID))
    rows = split(ny, int(bed // gf.GRID))
    out = a.out / a.printer
    out.mkdir(parents=True, exist_ok=True)

    parts = []
    height = gf.BP_H + (gf.SKIRT_H if a.connectors else 0.0)
    n_clips = 0
    # Tiles are named by position: row 1 is the front of the drawer, column 1 is the left.
    for ri, r in enumerate(rows):
        for ci, c in enumerate(cols):
            joints = []
            if a.connectors:
                if ci > 0: joints.append("left")
                if ci < len(cols) - 1: joints.append("right")
                if ri > 0: joints.append("front")
                if ri < len(rows) - 1: joints.append("back")
            shape = gf.baseplate(c, r, skirt=a.connectors, joints=joints)
            name = f"tile_r{ri + 1}c{ci + 1}_{c}x{r}"
            cq.exporters.export(shape, str(out / f"{name}.stl"))
            if a.step:
                cq.exporters.export(shape, str(out / f"{name}.step"))
            parts.append({"file": f"{name}.stl", "qty": 1, "size_mm": [c * gf.GRID, r * gf.GRID, round(height, 2)]})
            # Count each joint once: from the left and front side of every joint.
            n_clips += (r - 1) * ("right" in joints) + (c - 1) * ("back" in joints)
    if n_clips:
        cq.exporters.export(gf.clip(), str(out / "clip_butterfly.stl"))
        parts.append({"file": "clip_butterfly.stl", "qty": n_clips, "size_mm": [gf.CLIP_LEN, gf.CLIP_WING, gf.CLIP_T]})

    # Filler strips. Side strips run the depth of the grid; the back strip runs the full width.
    for label, length, width, qty in [
        ("side", ny * gf.GRID, side_gap, 2),
        ("back", a.drawer_w - a.clearance, back_gap, 1),
    ]:
        pieces = strips(length, width, bed)
        if not pieces:
            continue
        seg = round(pieces[0], 1)
        name = f"spacer_{label}_{seg:.0f}x{width:.1f}"
        cq.exporters.export(gf.spacer(seg, width, height), str(out / f"{name}.stl"))
        parts.append({"file": f"{name}.stl", "qty": qty * len(pieces), "size_mm": [seg, round(width, 1)]})

    summary = {
        "drawer_mm": [a.drawer_w, a.drawer_d],
        "grid_cells": [nx, ny],
        "columns": cols,
        "rows": rows,
        "side_gap_each_mm": round(side_gap, 1),
        "back_gap_mm": round(back_gap, 1),
        "printer": a.printer,
        "connectors": a.connectors,
        "plate_height_mm": round(height, 2),
        "parts": parts,
    }
    (out / "parts.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
