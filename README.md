# FHHS ToolGrid

A parametric Gridfinity organizer system developed by the Friday Harbor High School STEM program. It's built around the DEWALT DWMT72165 mechanics tool set (204 pieces) in a Kobalt 5-drawer mobile cabinet, printed on Bambu Lab printers.

Full plan, decisions and progress: [docs/ROADMAP.md](docs/ROADMAP.md)

## Status (December 2026)

Work in progress. v1 is being built and tested one module at a time.

Tested and in use:
- **Baseplate (H2D):** 19 x 9 grid in 6 interlocking tiles joined by butterfly clips. Passed the fit test, clip test and drawer slam test; no filler strips needed.
- **1/4 in drive socket posts:** 6.55 mm square, 6 mm tall (fit picked with a printed coupon).
- **S-14 holders (1/4 in shallow sockets, SAE and metric):** printed and in the drawer. Each is a 2 x 2 bin with a post, footprint ring and raised size label for every socket.

Not tested yet:
- The X1C baseplate tile layout.
- Posts for 3/8 in and 1/2 in drives (each needs its own fit coupon first).
- Everything from Phase 3 on: deep sockets, 3/8 in and 1/2 in sets, ratchets, extensions, adapters, wrenches and hex keys.

## The setup

- **Cabinet:** Kobalt 5-drawer mobile cabinet. Drawer floor about 806 x 406 mm (about 32 x 16 in), which fits a 19 x 9 Gridfinity grid.
- **Drawer A (sockets):** a middle 5 in drawer, every socket standing. Drive size runs left to right (1/4, 3/8, 1/2), shallow sockets in front, deep behind.
- **Drawer B (hand tools):** ratchets, extensions, adapters, wrenches and hex keys.

## What's in the repo

- `cad/cadquery/`: Python (CadQuery) generators for baseplates, fit tests and socket holders. See the [README there](cad/cadquery/README.md) for commands and assembly steps.
- `stl/`: ready-to-print files.
- `reference/sockets.csv`: caliper measurements for every socket measured so far.
- `print-profiles/`: known-good printer and filament settings.
- `docs/`: roadmap and layout diagrams.

## Modules

| Module | Status |
|---|---|
| Baseplate, H2D tiles | Tested |
| S-14: 1/4 in shallow SAE and metric | Printed, in use |
| D-14: 1/4 in deep | Printed, in use |
| 3/8 in sockets: shallow, deep, Torx bit, spark plug | Generated, ready to print |
| 3/8 in hex bit sockets | Waiting on measurements |
| 1/2 in sockets (shallow, deep) | Planned |
| Ratchets, extensions, adapters | Planned |
| Combination wrenches | Planned |
| Hex keys | Planned |

## Printing

- Printers: Bambu Lab H2D (tested) and X1C (not tested yet).
- Material: Bambu PLA (v1).

## License

MIT
