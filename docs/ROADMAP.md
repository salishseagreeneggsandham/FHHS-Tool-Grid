# FHHS ToolGrid: Scope, Sequence and Rollout (Draft)

Status: draft for review, December 2026
Builder for v1: Sam Garson. Student involvement comes later, after v1 is proven.
Anything in [brackets] is unverified and needs a measurement or a decision.

## 1. Scope

### In scope for v1
- Organize the full DEWALT DWMT72165 Mechanics Tool Set (204 pieces) in Gridfinity drawer inserts.
- A parametric CadQuery script for each module type, so sizes can change without redrawing.
- Print files (STL, 3MF, STEP) and tested print profiles for the Bambu X1C and H2D in SUNLU PETG.
- Size labels on everything, with SAE and metric visually separated.

### Out of scope for v1 (later)
- Specialty tools and other kits.
- Student build process and curriculum materials (Phase 7).

## 2. Drawer measurements

Read from the photos. Measure at the drawer floor, not the top lip, because the walls flange inward.

| Cabinet | Inside width | Inside depth | Rim height above mat | Clear height to drawer above |
|---|---|---|---|---|
| Green cabinet [brand/model] | about 31.75 to 32 in | about 16 in | about 2 in | [measure] |
| Blue Kobalt | about 14.5 to 15 in | about 13 to 15.5 in [photos unclear] | [measure] | [measure] |

### Grid fit (42 mm Gridfinity unit)
- Green: 32 in = 813 mm. 19 units = 798 mm, which leaves about 8 to 15 mm side to side. 16 in = 406 mm. 9 units = 378 mm, which leaves about 28 mm front to back (use a printed spacer strip at the back). Result: 19 x 9 fits, which matches the README.
- Blue Kobalt: about 8 x 7 to 8 x 9 units, depending on the confirmed depth [verify].

### Height is the tightest limit
With a rim of about 2 in (51 mm), the stack has to fit: baseplate (about 5 mm) + bin floor + tool.
- Deep sockets, bit sockets, ratchets and extensions lie flat.
- Shallow sockets stand on drive-size posts only if they clear. 1/2 in shallow sockets may be right at the limit [check after measuring the clear height to the drawer above].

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
About 207 units of holders will not fit in one 19 x 9 drawer (171 units). Plan on two drawers:
- Drawer A, sockets: all socket modules, about 128 units.
- Drawer B, drivers and hand tools: ratchets, extensions, adapters, wrenches and hex keys, about 80 units, which leaves room for future tools.
- [Decide which physical drawers these are, and whether the blue Kobalt is part of this project.]

## 4. Design standards (lock these in Phase 0)
- Gridfinity: 42 mm grid, 7 mm height units, standard baseplate profile.
- Magnets: [yes or no]. Without magnets, the baseplate is thinner and cheaper.
- Baseplate tiles sized to the bed. X1C bed is 256 mm (6 x 6 units max). H2D allows about 7 units [verify H2D single-nozzle print area].
  - Drawer A on the H2D: columns 7 + 6 + 6, rows 5 + 4 = 6 tiles.
  - Drawer A on the X1C: columns 5 + 5 + 5 + 4, rows 5 + 4 = 8 tiles.
- Color code: [SAE color] and [metric color]. Stick with one PETG color for bodies and use a second color for labels, or color the whole module.
- Labels: embossed or multicolor size text on every position.
- Socket holders are sized from the drive square plus each socket's outside diameter, so the main measurement job is the outside diameter and length of each socket.

## 5. Sequence

Each phase has a deliverable and a "done when" test.

### Phase 0: Measure and lock standards
- Confirm the floor dimensions of each drawer and the clear height to the drawer above.
- Caliper every socket: outside diameter at the drive end and the wrench end, plus overall length. Log them in a spreadsheet in `reference/`.
- Print a fit test: a 2 x 2 baseplate and a 1 x 1 bin on each printer. Save the working settings in `print-profiles/`.
- Done when: the measurement table is complete and the fit test seats with no rocking on both printers.

### Phase 1: Baseplate for Drawer A
- CadQuery script: drawer size in, bed-sized tiles plus edge spacers out.
- Done when: Drawer A has a full baseplate that does not shift when the drawer slams.

### Phase 2: Pilot module, S-14 (1/4 in shallow sockets)
- Build the socket-post script. It gets reused for every standing socket.
- Done when: all 22 sockets press on and pull off cleanly, labels are readable, and it clears the drawer above.

### Phase 3: Socket rollout
- D-14, then S-38, D-38, B-38 and SP-38, then S-12 and D-12.
- Build the lying-flat cradle script during D-14 and reuse it for the rest.
- Done when: Drawer A holds all 146 sockets (including bit and spark plug sockets).

### Phase 4: Drawer B, drivers
- Baseplate for Drawer B, then RAT, EXT and ADP trays (outline cutouts).
- Done when: ratchets, extensions and adapters each have a single home.

### Phase 5: Wrenches and hex keys, then finish
- WR rack and HEX holder bin.
- Final labels and color pass.
- Done when: all 204 pieces have a labeled home and an empty spot shows what's missing.

### Phase 6: v1.0 release
- READMEs for each module, exported STL, 3MF and STEP files, print time and filament per module, and photos.
- Tag v1.0 in GitHub.

### Phase 7: Student rollout (later)
- Students reproduce or extend the system for other kits, using the scripts as a starting template.
- Natural fits: Project Management in the Trades (planning, scheduling, inventory) and 3D Design (CAD, printing). [Pick the course and term.]
- Good student jobs: measuring sockets, fit testing, labeling and photo documentation.

## 6. Starting point
1. Confirm the measurements marked [measure] in Section 2.
2. Generate and print the Phase 0 fit test.
3. Write the baseplate tile script for Drawer A (Phase 1).

## 7. Open questions
- Brand and model of the green cabinet, and which drawers are A and B.
- Is the blue Kobalt cabinet part of v1?
- Clear height from the drawer floor to the underside of the drawer above.
- Magnets or no magnets.
- SAE and metric colors.
- Hex key sizes in the two yellow holders.

## Sources
- DEWALT DWMT72165 contents: https://www.dewalt.com/en-us/product/dwmt72165/mechanics-tool-set-204-pc
