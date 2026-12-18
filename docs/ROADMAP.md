# FHHS ToolGrid: Scope, Sequence and Rollout (Draft)

Status: draft for review, December 2026
Builder for v1: Sam Garson. Student involvement comes later, after v1 is proven.
Anything in [brackets] is unverified and needs a measurement or a decision.

## 1. Scope

### In scope for v1
- Organize the full DEWALT DWMT72165 Mechanics Tool Set (204 pieces) in Gridfinity drawer inserts.
- One kit goes into the cabinet. The school has a second DWMT72165 that stays in its case in reserve (decided Dec 16, 2026): a complete reference set to check sizes against, and a source of replacements.
- A parametric CadQuery script for each module type, so sizes can change without redrawing.
- Print files (STL, 3MF, STEP) and tested print profiles for the Bambu X1C and H2D in Bambu PLA (decided Dec 4, 2026).
- Size labels on everything, with SAE and metric visually separated.

### Out of scope for v1 (later)
- Specialty tools and other kits. After the DEWALT kit is done, Phase 5b covers the loose older tools on the cart (decided Dec 16, 2026).
- Student build process and curriculum materials (Phase 7).

## 2. Drawer measurements

Read from the photos. Measure at the drawer floor, not the top lip, because the walls flange inward.

The green cabinet is the Kobalt 5-Drawer Mobile Cabinet (box label: 36 in W x 18.1 in D x 37.8 in H). The label appears to list (4) 5 in drawers [confirm the drawer heights]. The blue Kobalt is a top chest sitting on it.

| Drawer | Inside width | Inside depth | Clear height (floor to whatever is above) |
|---|---|---|---|
| Green, top two drawers | about 31.75 to 32 in | about 16 in | top drawer about 2.9 in (73 mm) to the cabinet's top frame; second drawer also shallow [measure] |
| Green, 5 in drawers | same | same | about 5.25 to 5.5 in (133 to 140 mm) to the drawer above [verify with a straightedge] |
| Green, bottom deep drawer | same | same | about 10 in [verify] |
| Blue top chest drawer | about 14.5 to 15 in | about 13 to 15.5 in [photos unclear] | rim about 3 in, clear height [measure] |

### Grid fit (42 mm Gridfinity unit)
- Green: 32 in = 813 mm. 19 units = 798 mm, which leaves about 8 to 15 mm side to side. 16 in = 406 mm. 9 units = 378 mm, which leaves about 28 mm front to back (use a printed spacer strip at the back). Result: 19 x 9 fits, which matches the README.
- Blue top chest: about 8 x 7 to 8 x 9 units, depending on the confirmed depth [verify]. Not part of v1 unless decided otherwise.

### Height decides the layout
The stack is baseplate (about 5 mm) + holder floor (about 3 to 5 mm) + tool, plus a few mm of clearance.
- Top drawer (73 mm): shallow sockets and 1/4 in deep sockets can stand. 3/8 and 1/2 in deep sockets [about 63 and 76 mm long, verify with calipers] must lie flat.
- A 5 in drawer (about 133 mm clear): every socket in the kit can stand upright, including 1/2 in deeps, which roughly halves the socket footprint.

## 3. Kit inventory mapped to modules

Counts are from DEWALT's published contents. Footprints are rough estimates in grid units (1 unit = 42 x 42 mm) and will be firmed up during design.

| Module | Contents | Pieces | Holder style | Est. units |
|---|---|---|---|---|
| S-14 | 1/4 in shallow sockets (11 SAE, 11 metric) | 22 | Standing on posts | 9 |
| D-14 | 1/4 in deep sockets (9 SAE, 11 metric) | 20 | Lying flat, cradles | 16 |
| S-38 | 3/8 in shallow sockets (11 SAE, 11 metric) | 22 | Standing on posts | 13 |
| D-38 | 3/8 in deep sockets (11 SAE, 11 metric) | 22 | Lying flat | 26 |
| B-38 | 3/8 in hex and Torx bit sockets | 17 | Lying flat | 16 |
| SP-38 | 3/8 in spark plug sockets | 3 | Lying flat | 4 |
| S-12 | 1/2 in shallow sockets (10 SAE, 10 metric) | 20 | Standing [height check] | 14 |
| D-12 | 1/2 in deep sockets (10 SAE, 10 metric) | 20 | Lying flat | 30 |
| RAT | Ratchets, 1/4, 3/8 and 1/2 in | 3 | Cutout tray | 30 |
| EXT | Extensions, 3 per drive | 9 | Cutout tray | 18 |
| ADP | Universal joints (3) and adapters (3) | 6 | Small cutout bin | 4 |
| WR | Combination wrenches (6 SAE, 6 metric) | 12 | Angled rack | 15 |
| HEX | Hex keys, in the kit's two yellow holders | 28 | Bin that fits the holders | 12 |
| | Total | 204 | | about 207 |

### Drawer plan
The table above assumes deep and bit sockets lie flat (about 207 units), which is more than one 19 x 9 drawer holds (171 units). Recommended plan, now that the 5 in drawers measure about 133 mm clear:
- Drawer A, sockets, in a middle 5 in drawer with every socket standing (decided Dec 12, 2026; Sam test-fit the black tiled plate there): about 84 units (S-14 9, D-14 8, S-38 13, D-38 13, B-38 8, SP-38 4, S-12 14, D-12 15). About half the drawer stays free for future sockets.
- Drawer A layout (agreed Dec 15, 2026; adjust as it gets used). The grid is 19 squares across and 9 deep, counted from the front-left corner:
  - Left to right by drive: 1/4 in, then 3/8 in, then 1/2 in. Free space at the right end.
  - Front to back within each drive: shallow SAE, shallow metric, deep SAE, deep metric. Short sockets in front, tall ones behind, so the deep sockets don't block the view.
  - As built (Dec 15, 2026): S-14 SAE and metric side by side across the front, SAE in columns 1 to 2 against the left wall, metric in columns 3 to 4, both in rows 1 to 2. So the 1/4 in band is 4 columns wide: shallow in front, D-14 deep sockets behind (SAE behind SAE, metric behind metric).
  - 3/8 in and 1/2 in: next columns to the right; widths set when those modules are designed [about 5 columns for 3/8 including bit and spark plug sockets, about 4 for 1/2].
- Drawer B, drivers and hand tools: ratchets, extensions, adapters, wrenches and hex keys, about 80 units, on the blue 19 x 9 lite baseplate. Flat tools fit in 73 mm, so this can be a top drawer or another middle drawer [decide which].

## 4. Design standards (lock these in Phase 0)
- Gridfinity: 42 mm grid, 7 mm height units, standard baseplate profile.
- Magnets: [yes or no]. Without magnets, the baseplate is thinner and cheaper.
- Baseplate tiles sized to the bed. X1C bed is 256 mm (6 x 6 units max). H2D allows about 7 units [verify H2D single-nozzle print area].
  - Tiled plate on the H2D: columns 7 + 6 + 6, rows 5 + 4 = 6 tiles.
  - Tiled plate on the X1C: columns 5 + 5 + 5 + 4, rows 5 + 4 = 8 tiles.
- Color code: [SAE color] and [metric color]. Stick with one PETG color for bodies and use a second color for labels, or color the whole module.
- Labels: embossed or multicolor size text on every position.
- Socket holders are sized from the drive square plus each socket's outside diameter, so the main measurement job is the outside diameter and length of each socket.

## Print workflow (decided Dec 17, 2026)
- The X1C is the main printer. Bins are designed to fit it (5 x 5 grid squares at most), and the H2D takes anything bigger.
- `scripts/plate_pack.py` packs a set of finished bins onto as few X1C plates as possible, rotating bins when that helps, and sends bins too big for the X1C to H2D plates. For each plate it writes the bodies split by color group (SAE, metric, mixed) and a labels STL, already arranged, plus a `plates.md` list, so SAE and metric bins on the same plate can still print in their own colors.
- The X1C has an 18 x 28 mm no-print corner at the front left (the filament cutter area). Bambu Studio centers an imported object, so plate_pack keeps each plate's layout narrow or short enough that, once centered, it clears that corner (fixed Dec 17, 2026, after the first plate was flagged). Each plate gets its own folder so plates can't be loaded together by mistake.
- In Bambu Studio: load ONE plate folder at a time, all its files together, Yes to one object with multiple parts, then set each part's filament (SAE white/silver, metric blue, labels orange, mixed your choice). Needs an AMS (or several filaments loaded) on the X1C. Don't re-arrange.
- 3/8 in set (Dec 17, 2026): `stl/plates/three_eighths/`, 2 X1C plates for all six 3/8 in bins.
- The post fit (-0.2) was tested on the H2D. Print one small fit coupon on the X1C before the first full plate to confirm it holds there too.

## 5. Sequence

Each phase has a deliverable and a "done when" test.

### Phase 0: Measure and lock standards
- Confirm the floor dimensions of each drawer and the clear height to the drawer above.
- Caliper every socket: outside diameter at the drive end and the wrench end, plus overall length. Log them in a spreadsheet in `reference/`.
- Print a fit test: a 2 x 2 baseplate and a 1 x 1 bin on each printer. Save the working settings in `print-profiles/`.
- Fit test result (Dec 4, 2026): PASSED. The 1 x 1 and 2 x 1 test bins seat cleanly in both the new 2 x 2 plate and the existing blue baseplate. [Record which printer and slicer settings were used.]
- Done when: the measurement table is complete and the fit test seats with no rocking on both printers.

### Phase 1: Baseplates
- Drawer A (sockets, middle 5 in drawer): the new tiled plate, printed in Bambu PLA, black. Print tiles from `cad/cadquery/baseplate.py` (6 tiles plus 30 butterfly clips on the H2D, 8 tiles plus 36 clips on the X1C). Print the connector test in `stl/fit_test/` first. Lay the tiles in, measure the real gaps, then generate the filler strips.
- Connector test result (Dec 4, 2026): PASSED on the H2D in Bambu PLA. The clips hold well, best with a drop of super glue. [If a glue-free press fit is wanted later, reduce CLIP_FIT in gridfinity.py from 0.15 to 0.10 mm.]
- Tiles interlock with butterfly clips from underneath. The clips need a 2.4 mm skirt under the lite profile, so the tiled plate is 7.05 mm tall instead of 4.65 mm. Socket holders sit 2.4 mm higher on it, which the clearance check in socket_holder.py already allows for.
- Drawer B (hand tools): the existing blue 19 x 9 lite baseplate. The test bins seat cleanly in it. Move it to the hand-tool drawer once that's decided.
- Status (Dec 15, 2026): Phase 1 done. The tiled plate fills the full 19 x 9 grid and passed the slam test (doesn't slide), so no filler strips are needed. Sam is moving the plates so the black tiled plate sits under the sockets (Drawer A).
- Done when: both drawers have a full baseplate that doesn't shift when the drawer slams.

### Phase 2: Pilot module, S-14 (1/4 in shallow sockets)
- Started Dec 10, 2026. Script: `cad/cadquery/socket_holder.py`. It gets reused for every standing socket (S-38 and S-12 too).
- S-14 sizes (from DEWALT's contents list): SAE 5/32, 3/16, 7/32, 1/4, 9/32, 5/16, 11/32, 3/8, 7/16, 1/2, 9/16 in; metric 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 mm.
- Design: one bin per system (SAE and metric), so each can be its own color. Square drive posts on a flat Gridfinity platform, a shallow ring around each socket's footprint (an empty spot is easy to see), and a raised size label in front of each post. Labels are a separate part for two-color printing. The script picks the row count that gives the smallest bin.
- Steps:
  1. Print the post fit coupon (`stl/fit_test/fit_post_14in_*.stl`). Find the post that holds a socket with light force and keeps it on upside down. Its number is the `--post-fit` value. Also check that a socket seats fully on the 6 mm post (if it bottoms out, lower `--post-h`).
     - Result (Dec 14, 2026): every post from 0.0 to 0.4 was loose, small and large sockets alike. Next: the oversize coupon (`stl/fit_test/fit_post_14in_over_*.stl`, posts 6.45 to 6.85 mm, labeled -0.1 to -0.5). The label on the best post is the `--post-fit` value.
     - Oversize coupon result (Dec 14, 2026): -0.2 (6.55 mm posts) is the right fit. Set as the default in socket_holder.py. Sockets seat fully on the 6 mm post, so `--post-h` stays at 6.
  2. Caliper all 22 sockets into `reference/sockets.csv`: outside diameter at the drive end (`od_drive_mm`), at the nut end if it's wider (`od_nut_mm`), and overall length (`length_mm`).
  3. Generate: `python socket_holder.py --module S-14 --out ../../stl/s14_quarter_shallow` (post fit -0.2 is now the default)
  4. Print the SAE bin, test, adjust, then print the metric bin.
- Measurements (Dec 15, 2026): all 22 S-14 sockets measured over two sheets (the first sheet's metric row was the deep set). A photo of the kit case showed every 1/4 in slot full. Deep sockets measured along the way are in the CSV as D-14, now complete for all 20. The second sheet asked only for widest OD and length, which is all socket_holder.py uses; prefer that format for future measuring (printable PDF, since Excel turns fraction sizes into dates).
- S-14 generated (Dec 15, 2026): `stl/s14_quarter_shallow/s14_sae_2x2_*` and `s14_metric_2x2_*`, each 2 x 2 units (8 total), 3 rows (4, 4, 3), smallest sizes at the front. Tallest stack about 33 mm, well under the 133 mm drawer. Next: print and test both.
- First prints (Dec 15, 2026): both holders printed with two-color labels and placed in the drawer. The slashes in the SAE labels didn't print: the font's slash is about 0.34 mm wide, under the 0.4 mm nozzle. socket_holder.py now grows every letter outline by 0.15 mm (`LABEL_STROKE`), which makes the slash about 0.65 mm; SAE regenerated. Metric labels have no slashes, so the printed metric holder is fine as is.
- Done when: all 22 sockets press on and pull off cleanly, labels are readable, and it clears the drawer above.

### Phase 3: Socket rollout
- D-14, then S-38, D-38, B-38 and SP-38, then S-12 and D-12.
- No lying-flat cradle is needed in Drawer A: every socket stands on a post in the 5 in drawer. (A cradle may still be useful later for a shallow drawer.)
- Each module gets its own branch off main and is merged once printed and tested.
- D-14 (started Dec 15, 2026, branch `phase3/d14-quarter-deep`): `stl/d14_quarter_deep/d14_sae_2x2_*` (9 sockets) and `d14_metric_2x2_*` (11 sockets), each 2 x 2, 3 rows, generated with `--rows 3` so the SAE bin matches the 2 x 2 footprint in front of it (the smallest bin would have been 1 x 3). Tallest stack about 58 mm, plenty of room in the 133 mm drawer. Placement: D-14 SAE behind S-14 SAE (columns 1 to 2), D-14 metric behind S-14 metric (columns 3 to 4), rows 3 to 4. Same 1/4 in post as S-14. Test: deep sockets are twice as tall, so check they stay put when the drawer slams.
- 3/8 in prep (Dec 16, 2026): oversize post fit coupon `stl/fit_test/fit_post_38in_over_*` (posts 9.62 to 10.03 mm, labeled -0.1 to -0.5), and a 3-page measuring sheet from `scripts/measuring_sheet.py` for all 64 3/8 in sockets (S-38 22, D-38 22, B-38 17 hex and Torx bits, SP-38 3). Sizes are from DEWALT's contents list and are in `reference/sockets.csv` with blank measurements. First step: sort the loose 3/8 and 1/2 in sockets out of the grey bins, DEWALT kit only.
- 3/8 in post fit (Dec 16, 2026): -0.2 (9.73 mm posts) was the best fit, the same as 1/4 in, so the script's default already covers 3/8 in. 3/8 in sockets seat fully on the 6 mm post. Next: measurements.
- 3/8 in measured (Dec 17, 2026): shallow and deep SAE and metric (both on page 1 of the sheet, deep first in each box), Torx bits and spark plug sockets. Page 2 (same day) remeasured the deep sockets to two decimals, including the deep 13 mm, and the 9 hex bit sockets (all about 17.9 x 48.4 mm). The D-38 rows use the page 2 values. All 64 3/8 in sockets are now measured.
- 3/8 in generated (Dec 17, 2026), all with `--post-fit -0.2` (default):
  - `stl/s38_threeeighths_shallow/`: S-38 SAE and metric, each 4 x 2, 2 rows (6 small in front, 5 large behind). `--rows 2`.
  - `stl/d38_threeeighths_deep/`: D-38 SAE and metric, each 4 x 2, same layout. Tallest stack about 72 mm. `--rows 2`.
  - `stl/b38_threeeighths_bit/b38_combined_3x3_*`: all 17 bit sockets in one 3 x 3 bin (`--combine`), one row each for hex SAE and hex metric, two rows of Torx. Replaced three smaller bins (Dec 17, 2026): fewer pieces and 9 grid squares instead of 12. Metric hex labels read 4mm to 8mm so they can't be mistaken for the SAE row.
  - `stl/sp38_threeeighths_sparkplug/`: SP-38, 3 x 1. Tallest stack about 78 mm.
  - Suggested placement, matching the 1/4 in block: columns 5 to 12. SAE in front (S-38 SAE columns 5 to 8, D-38 SAE columns 9 to 12, rows 1 to 2), metric behind (rows 3 to 4). Bit and spark plug bins behind those (rows 5 to 6). 1/2 in goes to the right (columns 13 to 19).
- 3/8 in printed (Dec 18, 2026): both X1C plates printed (the X1C has an AMS, so two-color plates work). First prints on the X1C, so also the first check of the -0.2 post fit on that printer.
- 1/2 in prep (Dec 18, 2026): oversize post fit coupon `stl/fit_test/fit_post_12in_over_*` (posts 12.80 to 13.20 mm, labeled -0.1 to -0.5) and a 2-page measuring sheet for S-12 and D-12 (40 sockets). Sizes from DEWALT's list are in `reference/sockets.csv` with blank measurements. `post_fit_coupon.py` now insets the outer posts so wide 1/2 in posts stay inside the bin.
- Done when: Drawer A holds all 146 sockets (including bit and spark plug sockets).

### Phase 4: Drawer B, drivers
- Blue baseplate into the hand-tool drawer, then RAT, EXT and ADP trays (outline cutouts).
- Done when: ratchets, extensions and adapters each have a single home.

### Phase 5: Wrenches and hex keys, then finish
- WR rack and HEX holder bin.
- Final labels and color pass.
- Done when: all 204 pieces have a labeled home and an empty spot shows what's missing.

### Phase 5b: Loose older tools on the cart (after the kit)
- The Dec 16, 2026 photos show the whole cart: the green Kobalt 5-drawer cabinet with a blue Kobalt 6-drawer chest on top (35.6 x 17.7 x 24 in).
- Not organized yet: mixed-brand loose sockets (Craftsman and others), loose ratchets, extensions, U-joints and adapters, snips and pliers, hammers, and hex key sets (Eklind, Bondhus, DEWALT).
- Already organized and lower priority: GearWrench ratcheting wrenches on racks, GearWrench screwdriver trays, the wrench racks on the chest lid.
- Needs first: blue chest drawer measurements (inside width, depth and clear height).

### Phase 6: v1.0 release
- READMEs for each module, exported STL, 3MF and STEP files, print time and filament per module, and photos.
- Tag v1.0 in GitHub.

### Phase 7: Student rollout (later)
- Students reproduce or extend the system for other kits, using the scripts as a starting template.
- Natural fits: Project Management in the Trades (planning, scheduling, inventory) and 3D Design (CAD, printing). [Pick the course and term.]
- Good student jobs: measuring sockets, fit testing, labeling and photo documentation.

## 6. Starting point
1. Done: tiled plate printed and test-fit in a middle drawer for sockets (Dec 12).
2. Print the post fit coupon (`stl/fit_test/fit_post_14in_*.stl`).
3. Caliper the 22 sockets in the 1/4 in shallow set into `reference/sockets.csv` for the Phase 2 pilot.

## 7. Open questions
- Which drawer holds the hand tools (Drawer B): a top drawer or another middle drawer.
- Is the blue top chest part of v1?
- Magnets or no magnets.
- SAE and metric colors.
- Hex key sizes in the two yellow holders.

## Sources
- DEWALT DWMT72165 contents: https://www.dewalt.com/en-us/product/dwmt72165/mechanics-tool-set-204-pc
