"""Shared Gridfinity geometry for FHHS ToolGrid.

Dimensions follow the standard Gridfinity spec (42 mm grid, 7 mm height units).
All units are millimetres.
"""
import cadquery as cq

GRID = 42.0          # cell pitch
HEIGHT_UNIT = 7.0    # bin height unit

# Baseplate cell opening, bottom to top: 0.7 chamfer, 1.8 vertical, 2.15 chamfer.
BP_H = 4.65
BP_SECTIONS = [  # (z, opening width, corner radius)
    (0.0, 36.3, 1.15),
    (0.7, 37.7, 1.85),
    (2.5, 37.7, 1.85),
    (BP_H, 42.0, 4.0),
]

# Bin foot, bottom to top: 0.8 chamfer, 1.8 vertical, 2.15 chamfer.
BIN_CLEAR = 0.5      # bin is 0.5 mm smaller than the grid (0.25 per side)
FOOT_H = 4.75
FOOT_SECTIONS = [
    (0.0, 35.6, 0.8),
    (0.8, 37.2, 1.6),
    (2.6, 37.2, 1.6),
    (FOOT_H, GRID - BIN_CLEAR, 3.75),
]


def _rrect_wire(size, radius, z):
    return (
        cq.Workplane("XY", origin=(0, 0, z))
        .sketch().rect(size, size).vertices().fillet(radius).finalize()
        ._getFaces()[0].outerWire()
    )


def _lofted(sections, extend_bottom=0.0, extend_top=0.0):
    """Loft a solid through rounded squares, optionally extended straight up or down."""
    wires = []
    if extend_bottom:
        z0, s0, r0 = sections[0]
        wires.append(_rrect_wire(s0, r0, z0 - extend_bottom))
    wires += [_rrect_wire(s, r, z) for z, s, r in sections]
    if extend_top:
        zt, st, rt = sections[-1]
        wires.append(_rrect_wire(st, rt, zt + extend_top))
    return cq.Solid.makeLoft(wires, True)


def cell_cutter(through=True):
    """Solid that cuts one baseplate cell, centred on the origin.

    through=True extends it below z = 0 so it cuts an open-bottom cell; use
    through=False when a skirt sits underneath and must keep its ledge.
    """
    return _lofted(BP_SECTIONS, extend_bottom=1.0 if through else 0.0, extend_top=1.0)


def bin_foot():
    """One bin foot, centred on the origin, z = 0 at the bottom."""
    return _lofted(FOOT_SECTIONS)


# Connector skirt: a thin layer under the grid that is solid under the walls and
# a ledge into each cell, leaving the cell centres open. It gives the butterfly
# clips enough material; the lite profile alone is too thin at tile edges.
SKIRT_H = 2.4          # skirt thickness; bins rest on the ledge, 2.4 mm higher than a lite plate
SKIRT_LEDGE = 4.0      # how far the skirt reaches into each cell from the profile bottom
SKIRT_OPENING = 36.3 - 2 * SKIRT_LEDGE

# Butterfly (bowtie) clip that bridges two tiles, cut from the underside.
CLIP_LEN = 20.0        # total length across the joint (10 mm into each tile)
CLIP_WING = 10.0       # width at the ends
CLIP_NECK = 5.0        # width at the joint
CLIP_POCKET_D = 1.6    # pocket depth from the bottom face
CLIP_FIT = 0.15        # clearance per side between clip and pocket
CLIP_T = CLIP_POCKET_D - 0.1


def _butterfly(length, wing, neck, height, inset=0.0):
    hl, hw, hn = length / 2 - inset, wing / 2 - inset, neck / 2 - inset
    pts = [(-hl, -hw), (0, -hn), (hl, -hw), (hl, hw), (0, hn), (-hl, hw)]
    return cq.Workplane("XY").polyline(pts).close().extrude(height)


def clip():
    """Loose butterfly clip, printed flat. Joins two neighbouring tiles from underneath."""
    return _butterfly(CLIP_LEN, CLIP_WING, CLIP_NECK, CLIP_T, inset=CLIP_FIT)


def baseplate(nx, ny, skirt=False, joints=()):
    """Gridfinity baseplate, nx by ny cells, corner at the origin.

    skirt=False gives an open-bottom "lite" plate (4.65 mm tall).
    skirt=True adds the connector skirt (7.05 mm tall) and cuts half a butterfly
    pocket at every interior grid line along each edge named in `joints`
    ("left", "right", "front", "back").
    """
    z0 = SKIRT_H if skirt else 0.0
    w, d = nx * GRID, ny * GRID
    plate = cq.Workplane("XY").box(w, d, BP_H + z0, centered=False)
    centres = [((i + 0.5) * GRID, (j + 0.5) * GRID) for i in range(nx) for j in range(ny)]
    cutters = [cell_cutter(through=not skirt).translate(cq.Vector(x, y, z0)) for x, y in centres]
    plate = plate.cut(cq.Workplane("XY").add(cutters).combine())
    if not skirt:
        return plate

    holes = (
        cq.Workplane("XY").pushPoints(centres)
        .sketch().rect(SKIRT_OPENING, SKIRT_OPENING).vertices().fillet(2.0).finalize()
        .extrude(SKIRT_H + 0.1).translate((0, 0, -0.05))  # opens 0.05 mm into the profile, which is already open there
    )
    plate = plate.cut(holes)

    pockets = []
    for edge in joints:
        if edge in ("left", "right"):
            x = 0.0 if edge == "left" else w
            pts = [(x, k * GRID) for k in range(1, ny)]
            angle = 0
        else:
            y = 0.0 if edge == "front" else d
            pts = [(k * GRID, y) for k in range(1, nx)]
            angle = 90
        for px, py in pts:
            pockets.append(
                _butterfly(CLIP_LEN, CLIP_WING, CLIP_NECK, CLIP_POCKET_D + 0.05)
                .rotate((0, 0, 0), (0, 0, 1), angle)
                .translate((px, py, -0.05)).val()
            )
    if pockets:
        plate = plate.cut(cq.Workplane("XY").add(pockets).combine())
    return plate


def spacer(length, width, height=BP_H):
    """Plain filler strip that takes up the gap between the grid and the drawer wall."""
    return cq.Workplane("XY").box(length, width, height, centered=False)


def platform(nx, ny, top):
    """Solid bin with standard feet and a flat top at height `top` (mm).

    Used as the base for tool holders (socket posts, cradles) that sit on top.
    """
    w, d = nx * GRID - BIN_CLEAR, ny * GRID - BIN_CLEAR
    body = (
        cq.Workplane("XY", origin=(nx * GRID / 2, ny * GRID / 2, FOOT_H))
        .sketch().rect(w, d).vertices().fillet(3.75).finalize()
        .extrude(top - FOOT_H)
    )
    feet = [
        bin_foot().translate(cq.Vector((i + 0.5) * GRID, (j + 0.5) * GRID, 0))
        for i in range(nx) for j in range(ny)
    ]
    return body.union(cq.Workplane("XY").add(feet).combine())


def simple_bin(nx, ny, units, wall=1.2, floor=1.0):
    """Hollow bin used for fit tests. Height = units x 7 mm, no stacking lip."""
    height = units * HEIGHT_UNIT
    w, d = nx * GRID - BIN_CLEAR, ny * GRID - BIN_CLEAR
    body = (
        cq.Workplane("XY", origin=(nx * GRID / 2, ny * GRID / 2, FOOT_H))
        .sketch().rect(w, d).vertices().fillet(3.75).finalize()
        .extrude(height - FOOT_H)
    )
    feet = [
        bin_foot().translate(cq.Vector((i + 0.5) * GRID, (j + 0.5) * GRID, 0))
        for i in range(nx) for j in range(ny)
    ]
    solid = body.union(cq.Workplane("XY").add(feet).combine())
    pocket = (
        cq.Workplane("XY", origin=(nx * GRID / 2, ny * GRID / 2, FOOT_H + floor))
        .sketch().rect(w - 2 * wall, d - 2 * wall).vertices().fillet(max(3.75 - wall, 0.5)).finalize()
        .extrude(height)
    )
    return solid.cut(pocket)
