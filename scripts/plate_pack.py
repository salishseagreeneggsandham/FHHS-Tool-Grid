"""Pack finished bins onto as few print plates as possible: X1C first, H2D for overflow.

Give it the bins' body STLs (or folders of them). Each body's matching labels
STL (same name, _labels instead of _body) moves with it. Bins can be rotated
90 degrees to fit. Any bin too big for the X1C goes on H2D plates.

Bambu Studio centers an imported object on the plate, so each plate's layout
is kept small enough that, once centered, it stays clear of the printer's
excluded corner (X1C: 18 x 28 mm front left, where the filament cutter is).

Each plate gets its own folder. Load ONE folder at a time. In it, the bodies
are split by color group, plus the labels, all already arranged:
    <printer>_plate<N>_bodies_sae.stl      SAE bins (and spark plug)
    <printer>_plate<N>_bodies_metric.stl   metric bins
    <printer>_plate<N>_bodies_mixed.stl    bins that are neither (e.g. combined bits)
    <printer>_plate<N>_labels.stl
In Bambu Studio, load all of a plate's files together and answer Yes to "load
as a single object with multiple parts", then set each part's filament.
Don't re-arrange; the bins are already placed. A plates.md lists what's on each plate.

    python scripts/plate_pack.py stl/s38_threeeighths_shallow stl/d38_threeeighths_deep \\
        stl/b38_threeeighths_bit stl/sp38_threeeighths_sparkplug --out stl/plates/three_eighths

Needs trimesh (pip install trimesh).
"""
import argparse
from pathlib import Path

import numpy as np
import trimesh

# Printable area per plate, mm.
BEDS = {
    "x1c": (256, 256),   # Bambu X1C
    "h2d": (300, 320),   # Bambu H2D, area both nozzles can reach [verify for your setup]
}
# Excluded corner (width, depth) at the front left, mm. X1C: filament cutter area, 18 x 28.
EXCLUDE = {"x1c": (18, 28), "h2d": (0, 0)}   # H2D [verify in Bambu Studio]
MARGIN = 1.0      # each bed edge
CLEAR = 4.0       # extra clearance from the excluded corner
GAP = 2.0         # between bins


def containers(printer):
    """Layout sizes that stay clear of the excluded corner once Bambu Studio centers them."""
    bw, bh = BEDS[printer]
    ex, ey = EXCLUDE[printer]
    full = (bw - 2 * MARGIN, bh - 2 * MARGIN)
    if ex == 0 and ey == 0:
        return [full]
    narrow = (min(full[0], bw - 2 * (ex + CLEAR)), full[1])   # clear the corner in X
    short = (full[0], min(full[1], bh - 2 * (ey + CLEAR)))    # clear the corner in Y
    return [narrow, short]


class Plate:
    """MaxRects packer (best short side fit), one plate."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.free = [(0.0, 0.0, w, h)]
        self.items = []

    def _score(self, iw, ih):
        best = None
        for fx, fy, fw, fh in self.free:
            for rot, (a, b) in ((False, (iw, ih)), (True, (ih, iw))):
                if a <= fw + 1e-6 and b <= fh + 1e-6:
                    s = (min(fw - a, fh - b), max(fw - a, fh - b))
                    if best is None or s < best[0]:
                        best = (s, fx, fy, a, b, rot)
        return best

    def place(self, item, iw, ih):
        best = self._score(iw + GAP, ih + GAP)
        if best is None:
            return False
        _, x, y, a, b, rot = best
        self.items.append((item, x, y, rot))
        used = (x, y, a, b)
        new = []
        for f in self.free:
            new.extend(_split(f, used))
        self.free = [f for f in new if not any(_contains(g, f) for g in new if g is not f)]
        return True


def _split(f, u):
    fx, fy, fw, fh = f
    ux, uy, uw, uh = u
    if ux >= fx + fw or ux + uw <= fx or uy >= fy + fh or uy + uh <= fy:
        return [f]
    out = []
    if ux > fx: out.append((fx, fy, ux - fx, fh))
    if ux + uw < fx + fw: out.append((ux + uw, fy, fx + fw - ux - uw, fh))
    if uy > fy: out.append((fx, fy, fw, uy - fy))
    if uy + uh < fy + fh: out.append((fx, uy + uh, fw, fy + fh - uy - uh))
    return out


def _contains(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a[0] + a[2] >= b[0] + b[2] and a[1] + a[3] >= b[1] + b[3]


def collect(paths):
    bodies = []
    for p in map(Path, paths):
        bodies += sorted(p.glob("*_body.stl")) if p.is_dir() else [p]
    items = []
    for b in bodies:
        lab = b.with_name(b.name.replace("_body.stl", "_labels.stl"))
        body = trimesh.load(b)
        labels = trimesh.load(lab) if lab.exists() else None
        lo, hi = body.bounds
        items.append({"name": b.name.replace("_body.stl", ""), "body": body, "labels": labels,
                      "lo": lo, "w": hi[0] - lo[0], "h": hi[1] - lo[1]})
    return items


def pack(items, printer):
    """Pack into each allowed layout size; keep whichever needs the fewest plates."""
    best = None
    for cw, ch in containers(printer):
        plates, ok = [], True
        for it in sorted(items, key=lambda i: -i["w"] * i["h"]):
            for pl in plates:
                if pl.place(it, it["w"], it["h"]):
                    break
            else:
                pl = Plate(cw + GAP, ch + GAP)
                if not pl.place(it, it["w"], it["h"]):
                    ok = False
                    break
                plates.append(pl)
        if ok and (best is None or len(plates) < len(best)):
            best = plates
    return best


def fits(item, printer):
    return any(pack([item], p) for p in [printer])


def color_group(name):
    n = name.lower()
    if "_sae" in n or "spark" in n:
        return "sae"
    if "_metric" in n:
        return "metric"
    return "mixed"


def place_mesh(m, it, x, y, rot):
    m = m.copy()
    m.apply_translation([-it["lo"][0], -it["lo"][1], 0])
    if rot:   # 90 degrees about Z, then shift back into positive X
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 0, 1]))
        m.apply_translation([it["h"], 0, 0])
    m.apply_translation([x + MARGIN, y + MARGIN, 0])
    return m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="body STLs or folders of them")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--first", choices=BEDS, default="x1c", help="printer to fill first")
    ap.add_argument("--overflow", choices=BEDS, default="h2d", help="printer for bins too big for the first")
    a = ap.parse_args()

    items = collect(a.paths)
    groups = [(a.first, [i for i in items if fits(i, a.first)]), (a.overflow, [i for i in items if not fits(i, a.first)])]
    a.out.mkdir(parents=True, exist_ok=True)
    for old in list(a.out.glob("*_plate*_*.stl")) + list(a.out.glob("*_plate*/*.stl")):
        old.unlink()
    lines = [f"# Plates for {a.out.name}", "", "Each plate has its own folder. Load ONE folder at a time in Bambu Studio: "
             "select all its files, Yes to one object with multiple parts, then set each part's filament "
             "(bodies_sae, bodies_metric, bodies_mixed, labels). Don't re-arrange; if Bambu Studio warns about the "
             "excluded area, drag the object toward the back right until the warning clears.", ""]
    for printer, group in groups:
        if not group:
            continue
        for n, pl in enumerate(pack(group, printer), 1):
            tag = f"{printer}_plate{n}"
            folder = a.out / tag
            folder.mkdir(exist_ok=True)
            placed = [(color_group(it["name"]), place_mesh(it["body"], it, x, y, r)) for it, x, y, r in pl.items]
            for grp in ("sae", "metric", "mixed"):
                meshes = [m for g, m in placed if g == grp]
                if meshes:
                    trimesh.util.concatenate(meshes).export(folder / f"{tag}_bodies_{grp}.stl")
            body = trimesh.util.concatenate([m for _, m in placed])
            labs = [place_mesh(it["labels"], it, x, y, r) for it, x, y, r in pl.items if it["labels"] is not None]
            if labs:
                trimesh.util.concatenate(labs).export(folder / f"{tag}_labels.stl")
            lo, hi = body.bounds
            used = sum(it["w"] * it["h"] for it, *_ in pl.items) / (BEDS[printer][0] * BEDS[printer][1])
            names = ", ".join(f"{it['name']} [{color_group(it['name'])}]{' (rotated)' if r else ''}" for it, x, y, r in pl.items)
            lines.append(f"- **{tag}** ({printer.upper()}, {hi[0] - lo[0]:.0f} x {hi[1] - lo[1]:.0f} mm, {used:.0%} of the bed): {names}")
            print(lines[-1])
    (a.out / "plates.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
