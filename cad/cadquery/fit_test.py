"""Phase 0 fit test: a 2 x 2 baseplate, a 1 x 1 bin and a 2 x 1 bin.
Connector test: two 1 x 2 tiles with the connector skirt, joined by one butterfly clip.

Print all three in the production filament on each printer. Pass means:
the bins drop in without force, sit flat with no rocking, and lift out cleanly;
the 2 x 1 bin seats across two cells (this checks the 42 mm pitch).
Connector pass means: the clip presses into both pockets from underneath, the
two tiles sit flush with no step at the joint, and the 2 x 1 bin seats across it.

    python fit_test.py --out ../../stl/fit_test
"""
import argparse
from pathlib import Path

import cadquery as cq

import gridfinity as gf

ap = argparse.ArgumentParser()
ap.add_argument("--out", type=Path, default=Path("out"))
a = ap.parse_args()
a.out.mkdir(parents=True, exist_ok=True)

for name, shape in {
    "fit_baseplate_2x2": gf.baseplate(2, 2),
    "fit_bin_1x1x3": gf.simple_bin(1, 1, 3),
    "fit_bin_2x1x3": gf.simple_bin(2, 1, 3),
    "fit_joint_left_1x2": gf.baseplate(1, 2, skirt=True, joints=["right"]),
    "fit_joint_right_1x2": gf.baseplate(1, 2, skirt=True, joints=["left"]),
    "fit_clip_butterfly": gf.clip(),
}.items():
    cq.exporters.export(shape, str(a.out / f"{name}.stl"))
    cq.exporters.export(shape, str(a.out / f"{name}.step"))
    bb = shape.val().BoundingBox()
    print(f"{name}: {bb.xlen:.2f} x {bb.ylen:.2f} x {bb.zlen:.2f} mm, volume {shape.val().Volume()/1000:.1f} cm3")
