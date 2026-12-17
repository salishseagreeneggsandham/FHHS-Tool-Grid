# CadQuery scripts

Parametric generators for FHHS ToolGrid. All dimensions are in millimetres.

## Setup

    pip install cadquery

## Scripts

- `gridfinity.py`: shared Gridfinity geometry (42 mm grid, 7 mm height units, standard baseplate and bin-foot profiles).
- `fit_test.py`: Phase 0 fit test (2 x 2 baseplate plus 1 x 1 and 2 x 1 bins) and a connector test (two 1 x 2 skirt tiles plus one clip). Output goes to `stl/fit_test/`.
- `baseplate.py`: splits a drawer into bed-sized baseplate tiles plus filler strips. Output goes to `stl/<name>/<printer>/` with a `parts.json` listing quantities.
- `socket_holder.py`: standing socket holder (square drive posts on a Gridfinity platform bin), one bin per system, built from `reference/sockets.csv`. Writes a body STL and a labels STL for each bin.
- `post_fit_coupon.py`: 2 x 1 coupon with five drive posts, 0.0 to 0.4 mm undersize. Print it first to pick `--post-fit` for `socket_holder.py`. Output goes to `stl/fit_test/`.

## Socket holders

Pack finished bins onto X1C plates (H2D for overflow):

    python ../../scripts/plate_pack.py ../../stl/s38_threeeighths_shallow ../../stl/d38_threeeighths_deep --out ../../stl/plates/my_set

Combine every system of a module into one bin, each system on its own rows: `--combine`. One system only: `--system "hex SAE"`.

Measuring sheet for any modules in the CSV (needs reportlab):

    python ../../scripts/measuring_sheet.py --modules S-38 D-38 B-38 SP-38 --title "3/8 in Sockets" --out sheet.pdf

    python post_fit_coupon.py --drive 1/4 --out ../../stl/fit_test
    python socket_holder.py --module S-14 --out ../../stl/s14_quarter_shallow

- The script stops if any socket in the module has no `od_drive_mm`. To preview the layout before measuring, add `--placeholder-od 20`; preview files go to a `PREVIEW` folder and are not the real module.
- Spacing uses the larger of `od_drive_mm` and `od_nut_mm`, plus a 3 mm finger gap. `length_mm` is used for the drawer clearance check (`--clear-height`, default 133 mm for a 5 in drawer).
- Two-color labels in Bambu Studio: load the body and labels STLs together and answer Yes to "load as a single object with multiple parts", then set the labels part to the second filament. For one color, leave both parts on the same filament.
- Settings to verify: post height (6 mm default; 1/4 in sockets seat fully on it, tested Dec 14, 2026) and post fit. The default `--post-fit` is -0.2 (posts 0.2 mm larger than nominal), tested on 1/4 in sockets in Bambu PLA on the H2D. Run the coupon again for 3/8 and 1/2 in drives or a new filament.

## Baseplate design choices

- Lite tiles with a connector skirt (default). The standard Gridfinity profile sits on a 2.4 mm skirt that is solid under the walls and has a 4 mm ledge into each cell; the cell centres stay open to save filament. Bins rest on the ledge. Plate height is 7.05 mm.
- Butterfly clips join neighbouring tiles from underneath. Each joint gets a clip at every grid line along it (30 clips for the H2D layout, 36 for the X1C). The plain lite profile is too thin at the tile edges to hold a clip, which is why the skirt is there.
- `--no-connectors` gives plain 4.65 mm lite tiles with no skirt or clips, like the blue baseplate.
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

## Assembling the tiled plate (H2D layout, now in Drawer A for sockets)

![Tiled plate layout](../../docs/drawer_b_layout.png)

Tiles are named by position: `r1` is the front row, `c1` is the left column, seen from above with the drawer handle toward you. The clip pockets are on the underside, half in each tile, at every grid line along a joint. Corners where four tiles meet have no clip.

Build it in place, front row first, working left to right:

1. Turn `tile_r1c1` face down. Put a small drop of super glue in each pocket along its right and back edges and press a clip in. Half of each clip sticks out past the edge.
2. Turn it face up and set it in the front-left corner of the drawer. The clips that stick out rest flat on the mat.
3. Glue clips into the right and back edges of `tile_r1c2` the same way. Then lower it straight down next to `r1c1`, so the clips sticking out of `r1c1` slide up into its left-edge pockets. Press along the joint until the two tiles are flush.
4. Do the same with `tile_r1c3`. It only needs clips on its back edge.
5. Back row: glue clips into the right edge of `tile_r2c1` and `tile_r2c2`, then lower each back-row tile straight down so it picks up the clips from the tile in front and the tile to its left. `tile_r2c3` needs no clips of its own.
6. Measure the gaps at the left, right and back, then generate and fit the filler strips.

If you glue each clip into only one tile, the neighbor presses on without glue. The grid stays stiff, and you can still lift out a single tile later. Glue both halves only if you want one permanent sheet.

If you assemble the whole sheet face down on a bench instead, remember it is mirrored: face down, `r1c1` goes at the front-right.
