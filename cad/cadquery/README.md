# CadQuery scripts

Parametric generators for FHHS ToolGrid. All dimensions are in millimetres.

## Setup

    pip install cadquery

## Scripts

- `gridfinity.py`: shared Gridfinity geometry (42 mm grid, 7 mm height units, standard baseplate and bin-foot profiles).
- `fit_test.py`: Phase 0 fit test (2 x 2 baseplate plus 1 x 1 and 2 x 1 bins) and a connector test (two 1 x 2 skirt tiles plus one clip). Output goes to `stl/fit_test/`.
- `baseplate.py`: splits a drawer into bed-sized baseplate tiles plus filler strips. Output goes to `stl/<name>/<printer>/` with a `parts.json` listing quantities.

## Baseplate design choices

- Lite tiles with a connector skirt (default). The standard Gridfinity profile sits on a 2.4 mm skirt that is solid under the walls and has a 4 mm ledge into each cell; the cell centres stay open to save filament. Bins rest on the ledge. Plate height is 7.05 mm.
- Butterfly clips join neighbouring tiles from underneath. Each joint gets a clip at every grid line along it (30 clips for the H2D layout, 36 for the X1C). The plain lite profile is too thin at the tile edges to hold a clip, which is why the skirt is there.
- `--no-connectors` gives plain 4.65 mm lite tiles with no skirt or clips, like the blue baseplate in Drawer A.
- Tiles are named by position: `tile_r1c1` is front-left (row 1 is the front of the drawer).
- Tiles are pure grid with no padding. Filler strips take up the gap to the drawer walls, so the grid can't slide.
- A wrong drawer measurement only means reprinting a cheap strip. Best practice: print and place the tiles first, measure the real gaps with calipers, then generate the strips.

## Kobalt 5-drawer cabinet (current numbers)

    python baseplate.py --drawer-w 806 --drawer-d 406 --printer h2d --out ../../stl/baseplate_kobalt_5drawer
    python baseplate.py --drawer-w 806 --drawer-d 406 --printer x1c --out ../../stl/baseplate_kobalt_5drawer

806 x 406 mm (31.75 x 16 in) is read from photos [verify with a tape at the drawer floor].
This gives a 19 x 9 grid, a 3 mm strip on each side and a 26 mm strip along the back.

| Printer | Tiles |
|---|---|
| H2D | 6 tiles (columns 7, 6, 6; rows 5, 4) + 30 clips |
| X1C | 8 tiles (columns 5, 5, 5, 4; rows 5, 4) + 36 clips |

The H2D tile limit assumes about 300 mm of usable bed [verify H2D print area].
