"""Standing socket holder: square drive posts on a Gridfinity platform bin.

Reads socket measurements from reference/sockets.csv and builds one bin per
system (SAE and metric) for the chosen module. Each socket gets a post sized to
the drive square, a shallow ring that shows its footprint (so an empty spot is
easy to see), and a raised size label in front of it.

Post spacing comes from each socket's outside diameter, so measure first:
od_drive_mm and length_mm are required; od_nut_mm is optional (the larger of
the two ODs is used). A system (SAE or metric) with any blank OD is skipped.

    python socket_holder.py --module S-14 --out ../../stl/s14_quarter_shallow

Before the measurements are in, --placeholder-od fills every blank OD with one
value so you can preview the layout. Preview files go to <out>/PREVIEW/ and
must not be printed as the real module.

Each bin is written as two STLs: <name>_body.stl and <name>_labels.stl. Load
both into Bambu Studio at once and answer "Yes" to loading them as one object
with multiple parts. Give the labels part a second filament for two-color
labels, or leave both on one filament for a single-color print.
"""
import argparse
import csv
import math
from pathlib import Path

import cadquery as cq

import gridfinity as gf
from baseplate import PRINTERS

REPO = Path(__file__).resolve().parents[2]

# Nominal drive square sizes, mm.
DRIVES = {"1/4": 6.35, "3/8": 9.525, "1/2": 12.7}

POST_FIT = -0.2     # post undersize vs nominal drive, mm; negative = larger. -0.2 (6.55 mm for 1/4 in)
                    # tested best on the oversize coupon, Bambu PLA on the H2D, Dec 14, 2026. 3/8 in also
                    # tested best at -0.2 (9.73 mm), Dec 16, 2026. Retest for 1/2 in.
POST_H = 6.0        # post height above the platform [verify: must be shorter than the socket's drive recess]
POST_R = 0.5        # vertical corner radius; drive squares have relieved corners
POST_CHAMFER = 0.8  # lead-in at the top of the post

TOP = 8.0           # platform top, mm above the bottom of the feet
GAP = 3.0           # finger gap between neighbouring sockets
EDGE = 2.5          # margin from the bin edge to the nearest socket or label
FONT = 5.0          # label text size
LABEL_H = 0.6       # label height above the platform (3 layers at 0.2 mm)
LABEL_GAP = 1.5     # space between a socket's edge and its label
LABEL_STROKE = 0.15 # grow every letter outline by this much, mm. The font's "/" is only about 0.34 mm
                    # wide, so it vanished at a 0.4 mm nozzle (Dec 15, 2026); this makes it about 0.65.
RING_W = 0.8        # footprint ring width
RING_D = 0.4        # footprint ring depth
RING_CLEAR = 0.5    # ring sits this far outside the socket OD


def drive_post(drive, fit=POST_FIT, height=POST_H):
    """Square drive post, centred on the origin, z = 0 at its base."""
    s = DRIVES[drive] - fit
    c = POST_CHAMFER
    sections = [(0.0, s, POST_R), (height - c, s, POST_R), (height, s - 2 * c, POST_R)]
    return cq.Workplane("XY").add(gf._lofted(sections))


def label_solid(text, stroke=LABEL_STROKE):
    """Raised label, centred on the origin, with letter outlines grown by `stroke` so thin
    strokes (like the slash in 7/16) are wide enough to print."""
    t = cq.Workplane("XY").text(text, FONT, LABEL_H, kind="bold", halign="center", valign="center")
    if stroke <= 0:
        return t
    solids = []
    for f in t.faces("<Z").vals():
        outer = f.outerWire().offset2D(stroke, "arc")[0]
        inners = [w2 for w in f.innerWires() for w2 in w.offset2D(-stroke, "arc")]
        solids.append(cq.Solid.extrudeLinear(cq.Face.makeFromWires(outer, inners), cq.Vector(0, 0, LABEL_H)))
    return cq.Workplane("XY").add(solids).combine()


def label_width(text):
    return label_solid(text).val().BoundingBox().xlen


def read_sockets(path, module, placeholder_od=None):
    with open(path, newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["module"].strip() == module]
    if not rows:
        raise SystemExit(f"No rows for module {module} in {path}")
    sockets = []
    for r in rows:
        ods = [float(v) for v in (r["od_drive_mm"], r["od_nut_mm"]) if v.strip()]
        od = max(ods) if ods else None
        length = float(r["length_mm"]) if r["length_mm"].strip() else None
        sockets.append({
            "system": r["system"].strip(), "drive": r["drive"].strip(), "size": r["size"].strip(),
            "label": r["label"].strip() or r["size"].strip(), "od": od, "length": length,
        })
    return sockets


def _chunks(items, k):
    """Split items into k consecutive runs, as even as possible."""
    base, extra = divmod(len(items), k)
    out, i = [], 0
    for r in range(k):
        n = base + (1 if r < extra else 0)
        out.append(items[i:i + n])
        i += n
    return out


def _row_length(row):
    pitches = [
        max((a["od"] + b["od"]) / 2 + GAP, (a["lw"] + b["lw"]) / 2 + 2.0)
        for a, b in zip(row, row[1:])
    ]
    ends = max(row[0]["od"], row[0]["lw"]) / 2 + max(row[-1]["od"], row[-1]["lw"]) / 2
    return pitches, sum(pitches) + ends + 2 * EDGE


def _row_depth(row):
    return max(s["od"] for s in row) + LABEL_GAP + FONT


def _system_chunks(sockets):
    """Row options that never mix systems: each system gets its own row(s)."""
    groups = {}
    for s in sockets:
        groups.setdefault(s["system"], []).append(s)
    groups = list(groups.values())
    for per_row in range(max(len(g) for g in groups), 0, -1):
        yield [c for g in groups for c in _chunks(g, math.ceil(len(g) / per_row))]


def plan(sockets, max_nx, rows=None, by_system=False):
    """Pick the row count that gives the smallest bin that fits on the bed.
    With by_system, rows never mix systems (for a combined bin)."""
    best = None
    if by_system:
        options = list(_system_chunks(sockets))
    else:
        options = [_chunks(sockets, k) for k in ([min(rows, len(sockets))] if rows else range(1, len(sockets) + 1))]
    for chunks in options:
        k = len(chunks)
        length = max(_row_length(c)[1] for c in chunks)
        depth = sum(_row_depth(c) for c in chunks) + GAP * (k - 1) + 2 * EDGE
        nx = math.ceil((length + gf.BIN_CLEAR) / gf.GRID)
        ny = math.ceil((depth + gf.BIN_CLEAR) / gf.GRID)
        if nx > max_nx:
            continue
        key = (nx * ny, k)
        if best is None or key < best[0]:
            best = (key, k, nx, ny, chunks)
    if best is None:
        raise SystemExit("These sockets don't fit on one bin on this printer; try --rows or split the module.")
    return best[1:]


def build(sockets, max_nx, rows=None, fit=POST_FIT, post_h=POST_H, rings=True, by_system=False):
    for s in sockets:
        s["lw"] = label_width(s["label"])
    k, nx, ny, chunks = plan(sockets, max_nx, rows, by_system)
    w, d = nx * gf.GRID - gf.BIN_CLEAR, ny * gf.GRID - gf.BIN_CLEAR
    x0, y0 = gf.BIN_CLEAR / 2, gf.BIN_CLEAR / 2

    depths = [_row_depth(c) for c in chunks]
    spare_y = d - 2 * EDGE - sum(depths) - GAP * (k - 1)
    row_gap = GAP + spare_y / (k + 1) if k else GAP

    body = gf.platform(nx, ny, TOP)
    posts, ring_cuts, labels = [], [], []
    y = y0 + EDGE + spare_y / (k + 1)
    for row, depth in zip(chunks, depths):     # row 1 is the front of the bin
        pitches, length = _row_length(row)
        spare_x = w - length
        if len(row) > 1:
            pitches = [p + spare_x / (len(row) - 1) for p in pitches]
            x = x0 + EDGE + max(row[0]["od"], row[0]["lw"]) / 2
        else:
            x = x0 + w / 2
        max_od = max(s["od"] for s in row)
        label_y = y + FONT / 2
        post_y = y + FONT + LABEL_GAP + max_od / 2
        for i, s in enumerate(row):
            posts.append(drive_post(s["drive"], fit, post_h).translate((x, post_y, TOP)).val())
            if rings:
                r_out = s["od"] / 2 + RING_CLEAR + RING_W
                ring = (
                    cq.Workplane("XY").circle(r_out).circle(r_out - RING_W)
                    .extrude(RING_D + 0.05).translate((x, post_y, TOP - RING_D))
                )
                ring_cuts.append(ring.val())
            labels.append(label_solid(s["label"]).translate((x, label_y, TOP)).val())
            s["x"], s["y"] = x, post_y
            if i < len(pitches):
                x += pitches[i]
        y += depth + row_gap

    if ring_cuts:
        body = body.cut(cq.Workplane("XY").add(ring_cuts).combine())
    body = body.union(cq.Workplane("XY").add(posts).combine())
    label_part = cq.Workplane("XY").add(labels).combine()
    return body, label_part, (nx, ny, k)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--module", default="S-14")
    ap.add_argument("--csv", type=Path, default=REPO / "reference" / "sockets.csv")
    ap.add_argument("--printer", choices=PRINTERS, default="x1c",
                    help="largest bin allowed: x1c (5 x 5, default) or h2d (7 x 7)")
    ap.add_argument("--rows", type=int, help="force a row count (default: smallest bin)")
    ap.add_argument("--system", help="only build this system (e.g. SAE, metric, 'hex SAE')")
    ap.add_argument("--combine", action="store_true",
                    help="one bin for every system in the module, each system on its own row(s)")
    ap.add_argument("--post-fit", type=float, default=POST_FIT, help="post undersize vs nominal drive, mm")
    ap.add_argument("--post-h", type=float, default=POST_H)
    ap.add_argument("--no-rings", dest="rings", action="store_false")
    ap.add_argument("--clear-height", type=float, default=133.0,
                    help="floor to drawer above, mm (Drawer A, 5 in drawer: about 133)")
    ap.add_argument("--placeholder-od", type=float, help="preview only: OD used for every blank measurement")
    ap.add_argument("--out", type=Path, default=Path("out"))
    ap.add_argument("--step", action="store_true", help="also write STEP files")
    a = ap.parse_args()

    sockets = read_sockets(a.csv, a.module)
    max_nx = int(PRINTERS[a.printer] // gf.GRID)

    systems = list(dict.fromkeys(s["system"] for s in sockets))
    if a.system:
        systems = [x for x in systems if x.lower() == a.system.lower()]
        if not systems:
            raise SystemExit(f"No system {a.system!r} in {a.module}")
    jobs = [(x, [s for s in sockets if s["system"] == x]) for x in systems]
    if a.combine:
        jobs = [("combined", [s for s in sockets if s["system"] in systems])]
    for system, group in jobs:
        missing = [s["size"] for s in group if s["od"] is None]
        out = a.out
        if missing:
            if a.placeholder_od is None:
                print(f"{a.module} {system}: skipped, no od_drive_mm yet for {', '.join(missing)}. "
                      "Fill in reference/sockets.csv, or use --placeholder-od to preview.")
                continue
            for s in group:
                s["od"] = s["od"] or a.placeholder_od
            out = a.out / "PREVIEW"
            print(f"{a.module} {system}: PREVIEW, blank ODs filled with {a.placeholder_od} mm. Do not print as the real module.")
        out.mkdir(parents=True, exist_ok=True)
        body, labels, (nx, ny, k) = build(group, max_nx, a.rows, a.post_fit, a.post_h, a.rings, a.combine)
        name = f"{a.module.lower().replace('-', '')}_{system.lower().replace(' ', '_')}_{nx}x{ny}"
        for part, shape in (("body", body), ("labels", labels)):
            cq.exporters.export(shape, str(out / f"{name}_{part}.stl"))
            if a.step:
                cq.exporters.export(shape, str(out / f"{name}_{part}.step"))
        lengths = [s["length"] for s in group if s["length"]]
        print(f"{name}: {len(group)} sockets, {k} row(s), {nx} x {ny} units, "
              f"body {body.val().Volume() / 1000:.1f} cm3")
        if lengths:
            stack = TOP + max(lengths)
            ok = "OK" if stack + 2.4 + 5 < a.clear_height else "CHECK"
            print(f"  tallest stack {stack:.1f} mm (+ up to 2.4 mm baseplate skirt) vs {a.clear_height:.0f} mm clear: {ok}")
        else:
            print("  no lengths yet, clearance not checked")


if __name__ == "__main__":
    main()
