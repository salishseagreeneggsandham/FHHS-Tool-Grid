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


def cell_cutter():
    """Solid that cuts one open-bottom baseplate cell, centred on the origin."""
    return _lofted(BP_SECTIONS, extend_bottom=1.0, extend_top=1.0)


def bin_foot():
    """One bin foot, centred on the origin, z = 0 at the bottom."""
    return _lofted(FOOT_SECTIONS)


def baseplate(nx, ny):
    """Open-bottom ("lite") baseplate, nx by ny cells, corner at the origin."""
    plate = cq.Workplane("XY").box(nx * GRID, ny * GRID, BP_H, centered=False)
    cutters = [
        cell_cutter().translate(cq.Vector((i + 0.5) * GRID, (j + 0.5) * GRID, 0))
        for i in range(nx) for j in range(ny)
    ]
    return plate.cut(cq.Workplane("XY").add(cutters).combine())


def spacer(length, width, height=BP_H):
    """Plain filler strip that takes up the gap between the grid and the drawer wall."""
    return cq.Workplane("XY").box(length, width, height, centered=False)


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
