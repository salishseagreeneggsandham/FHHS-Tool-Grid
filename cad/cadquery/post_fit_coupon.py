"""Drive post fit coupon: find the post size that holds a socket before printing a full holder.

A 2 x 1 Gridfinity bin with five drive posts, each a little smaller than the
nominal drive square. The number in front of each post is its undersize in mm
(the value to pass to socket_holder.py as --post-fit).

How to read it: try one small and one large socket on every post.
- Too tight: the socket needs real force or won't seat fully.
- Too loose: the socket falls off when the coupon is turned upside down.
- Pick the post where the socket presses on with light force and stays on
  when the coupon is shaken upside down.

    python post_fit_coupon.py --drive 1/4 --out ../../stl/fit_test

Negative values make posts larger than nominal. The first 1/4 in coupon
(0.0 to 0.4) was loose on every post in Bambu PLA on the H2D (Dec 14, 2026),
so the oversize coupon covers -0.1 to -0.5:

    python post_fit_coupon.py --drive 1/4 --fits=-0.1,-0.2,-0.3,-0.4,-0.5 --suffix over --out ../../stl/fit_test
"""
import argparse
from pathlib import Path

import cadquery as cq

import gridfinity as gf
from socket_holder import DRIVES, POST_H, TOP, drive_post, label_solid, LABEL_H, FONT

FITS = [0.0, 0.1, 0.2, 0.3, 0.4]


def coupon(drive, post_h=POST_H, fits=FITS):
    nx, ny = 2, 1
    w = nx * gf.GRID
    x0 = max(6.0, (DRIVES[drive] - min(fits)) / 2 + 2.5)   # keep the largest post inside the bin
    pitch = (w - 2 * x0) / (len(fits) - 1)
    body = gf.platform(nx, ny, TOP)
    posts, labels = [], []
    for i, fit in enumerate(fits):
        x = x0 + i * pitch
        posts.append(drive_post(drive, fit, post_h).translate((x, gf.GRID / 2 + 5, TOP)).val())
        labels.append(label_solid(f"{fit:.1f}").translate((x, gf.GRID / 2 - 9, TOP)).val())
    body = body.union(cq.Workplane("XY").add(posts).combine())
    return body, cq.Workplane("XY").add(labels).combine()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--drive", choices=DRIVES, default="1/4")
    ap.add_argument("--post-h", type=float, default=POST_H)
    ap.add_argument("--fits", default=",".join(str(f) for f in FITS),
                    help="comma-separated undersize values, mm (negative = larger than nominal)")
    ap.add_argument("--suffix", default="", help="added to the file name, e.g. over")
    ap.add_argument("--out", type=Path, default=Path("out"))
    a = ap.parse_args()
    fits = [float(f) for f in a.fits.split(",")]
    a.out.mkdir(parents=True, exist_ok=True)
    body, labels = coupon(a.drive, a.post_h, fits)
    tag = a.drive.replace("/", "") + "in" + (f"_{a.suffix}" if a.suffix else "")
    for part, shape in (("body", body), ("labels", labels)):
        cq.exporters.export(shape, str(a.out / f"fit_post_{tag}_{part}.stl"))
    sizes = ", ".join(f"{DRIVES[a.drive] - f:.2f}" for f in fits)
    print(f"fit_post_{tag}: posts {sizes} mm square, {a.post_h} mm tall")


if __name__ == "__main__":
    main()
