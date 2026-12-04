# CadQuery scripts

Parametric generators for FHHS ToolGrid. All dimensions are in millimetres.

## Setup

    pip install cadquery

## Scripts

- `gridfinity.py`: shared Gridfinity geometry (42 mm grid, 7 mm height units, standard baseplate and bin-foot profiles).
- `fit_test.py`: Phase 0 fit test, a 2 x 2 baseplate plus 1 x 1 and 2 x 1 bins. Output goes to `stl/fit_test/`.
- `baseplate.py`: splits a drawer into bed-sized baseplate tiles plus filler strips. Output goes to `stl/<name>/<printer>/` with a `parts.json` listing quantities.

## Baseplate design choices

- Open-bottom ("lite") tiles: fast to print and light on filament. Bins sit on the drawer mat.
- Tiles are pure grid with no padding. Filler strips take up the gap to the drawer walls, so the grid can't slide and the tiles don't need clips.
- A wrong drawer measurement only means reprinting a cheap strip. Best practice: print and place the tiles first, measure the real gaps with calipers, then generate the strips.

## Kobalt 5-drawer cabinet (current numbers)

    python baseplate.py --drawer-w 806 --drawer-d 406 --printer h2d --out ../../stl/baseplate_kobalt_5drawer
    python baseplate.py --drawer-w 806 --drawer-d 406 --printer x1c --out ../../stl/baseplate_kobalt_5drawer

806 x 406 mm (31.75 x 16 in) is read from photos [verify with a tape at the drawer floor].
This gives a 19 x 9 grid, a 3 mm strip on each side and a 26 mm strip along the back.

| Printer | Tiles |
|---|---|
| H2D | 7x5, 7x4, 2 x 6x5, 2 x 6x4 (6 tiles) |
| X1C | 3 x 5x5, 3 x 5x4, 4x5, 4x4 (8 tiles) |

The H2D tile limit assumes about 300 mm of usable bed [verify H2D print area].
