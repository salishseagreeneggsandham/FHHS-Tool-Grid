# H2D, standard PLA (known good)

Status: passed the Phase 0 fit test on Dec 4, 2026. The 1 x 1 and 2 x 1 test bins seated cleanly in the 2 x 2 test plate and in the existing blue baseplate.

| Setting | Value |
|---|---|
| Printer | Bambu H2D |
| Slicer | Bambu Studio |
| Process preset | Bambu Studio standard preset for the H2D, unchanged [record preset name and layer height] |
| Filament | Bambu PLA, black (tiled baseplate) |
| Changes from preset | None |

## Notes
- v1 uses Bambu PLA (decided Dec 4, 2026). If you switch to PETG later, reprint the fit test first, because PETG shrinks differently.
- 1/4 in socket drive posts: 6.55 mm square (`--post-fit -0.2`) gives the right press fit in Bambu PLA (Dec 14, 2026). Nominal 6.35 mm and smaller were loose.
- 3/8 in socket drive posts: 9.73 mm square (`--post-fit -0.2`) was the best fit on the oversize coupon (Dec 16, 2026). Same setting as 1/4 in, so the default covers both. 1/2 in not tested yet.
- X1C: main printer from Dec 17, 2026 (plates packed with scripts/plate_pack.py). The X1C has an AMS (two-color plates work). First X1C prints: the 3/8 in plates, Dec 18, 2026; confirm the -0.2 post fit holds there.
