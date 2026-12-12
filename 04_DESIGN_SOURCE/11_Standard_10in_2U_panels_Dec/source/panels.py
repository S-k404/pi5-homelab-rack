"""Rack panels for Shamit's 10-inch home-lab rack.

Conventions copied from his two reference files (not modified):
  * tp-linkpoe.3mf (full width): face 248 x 44.6 x 3 mm, ear holes are
    7.2 x 6.2 mm stadium slots at x = +/-119.0, y = +/-15.85 about the U centre.
  * netgear-panel-mount-v2.3mf (half width): face 126.875 x 44.5 x 3 mm,
    ear slots 11.96 x 7.0 mm at 7.94 mm from the outer edge, y = 6.75 / 37.75,
    sleeve behind the face stays inside 110 mm from the rack centre line.

Frame: X = width, Y = height, Z = depth. Face occupies z 0..3, everything else
is behind it (z > 3), so every part prints face-down with no supports for the
face. Units: mm.
"""
from build123d import *
import math, sys

FACE_T = 3.0
U = 44.45

# ---------------------------------------------------------------- helpers
def slot_xy(cx, cy, length, width, z0=-1, depth=FACE_T + 2):
    """Horizontal stadium slot through the face (along Z)."""
    if length < width:
        length = width
    sk = Pos(cx, cy) * SlotOverall(length, width)
    return extrude(Plane.XY.offset(z0) * sk, depth)


def vslot_xy(cx, cy, length, width, z0=-1, depth=FACE_T + 2):
    sk = Pos(cx, cy) * Rot(0, 0, 90) * SlotOverall(length, width)
    return extrude(Plane.XY.offset(z0) * sk, depth)


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cyl_y(cx, cz, y0, h, d):
    """Cylinder standing on the floor, axis along +Y."""
    return Pos(cx, y0 + h / 2, cz) * Rot(90, 0, 0) * Cylinder(d / 2, h)


def floor_slot(cx, cz, length, width, y0, t):
    """Slot through a floor plate (along Y), long axis along Z."""
    return Pos(cx, y0 + t / 2, cz) * Rot(90, 0, 0) * extrude(Rot(0, 0, 90) * SlotOverall(length, width), t + 2, both=True)


def wall_slot(cx, cy, cz, length, width, t):
    """Slot through a side wall (along X), long axis along Z."""
    return Pos(cx, cy, cz) * Rot(0, 90, 0) * extrude(Rot(0, 0, 90) * SlotOverall(length, width), t + 2, both=True)


# ------------------------------------------------- full-width face (TP-Link)
FULL_W = 248.0
EAR_X = 119.0
EAR_DY = 15.85
EAR_SLOT = (7.2, 6.2)


def full_face(n_u):
    h = n_u * U + (0.15 if n_u == 1 else 0.0)  # 1U = 44.6 like his TP-Link file
    face = box(-FULL_W / 2, FULL_W / 2, -h / 2, h / 2, 0, FACE_T)
    face = fillet(face.edges().filter_by(Axis.Z), 1.0)
    for i in range(n_u):
        yc = -h / 2 + U / 2 + i * U if n_u > 1 else 0.0
        for sx in (-1, 1):
            for sy in (-1, 1):
                face -= slot_xy(sx * EAR_X, yc + sy * EAR_DY, *EAR_SLOT)
    return face, h


# ------------------------------------------------ half-width face (Netgear)
HALF_W = 126.875
HALF_H = 44.5
H_EAR_X = 7.9375
H_EAR_Y = (6.75, 37.75)
H_EAR_SLOT = (11.961, 7.0)
H_MAX_REACH = 110.0  # nothing behind the face further than this from centre


def half_face(ear_side, taper_to):
    """ear_side='left' -> ear at x=0 (left half of rack, centre line at x=W)
    ear_side='right' -> ear at x=W (right half, centre line at x=0)."""
    W, H = HALF_W, HALF_H
    # Netgear outline: full height over the ear, sloping down to taper_to.
    pts_left = [(0, 0), (W, 0), (W, taper_to), (71.5, taper_to), (17.2, H), (0, H)]
    if ear_side == 'right':
        pts = [(W - x, y) for x, y in pts_left][::-1]
    else:
        pts = pts_left
    face = extrude(make_face(Polyline(*pts, close=True)), FACE_T)
    ex = H_EAR_X if ear_side == 'left' else W - H_EAR_X
    for ey in H_EAR_Y:
        face -= slot_xy(ex, ey, *H_EAR_SLOT)
    return face


# =================================================================== PANEL 1
def pi_panel(face_builder=None, ear_x=None):
    """2U full-width panel + tray for Raspberry Pi 5 + Waveshare Pi5 Connector
    Adapter (F) side by side, AI HAT+ 2 stacked on the Pi."""
    face, h = (face_builder or full_face)(2)
    ear_x = EAR_X if ear_x is None else ear_x
    yb = -h / 2                    # panel bottom
    FT = 3.0                       # floor thickness
    yf = yb + FT                   # floor top
    DEPTH = 112.0
    STAND = 6.0                    # standoff height (PCB underside above floor)
    pcb_top = yf + STAND + 1.6

    # board placement (x): Waveshare adapter on the left, Pi to its right
    ad_w, ad_l = 52.5, 86.0        # Waveshare drawing 86 x 52.5
    pi_w, pi_l = 56.0, 85.0        # Raspberry Pi 5
    gap = 3.0                      # PCB edge gap; plugs set it, adapter floats
    ad_x0 = -96.0
    ad_x1 = ad_x0 + ad_w
    pi_x0 = ad_x1 + gap
    pi_x1 = pi_x0 + pi_w
    pi_z0 = FACE_T + 3.0           # Pi front PCB edge (ports overhang ~2-3 mm)
    ad_z0 = FACE_T + 4.0           # adapter ports overhang ~3.8 mm per drawing

    wall_t = 3.0
    lw0, lw1 = ad_x0 - 2.0 - wall_t, ad_x0 - 2.0
    rw0, rw1 = pi_x1 + 3.0, pi_x1 + 3.0 + wall_t
    wall_top = yb + 62.0

    body = face
    body += box(lw0, rw1, yb, yf, FACE_T - 0.01, DEPTH)          # floor
    body += box(lw0, lw1, yb, wall_top, FACE_T - 0.01, DEPTH)    # left wall
    body += box(rw0, rw1, yb, wall_top, FACE_T - 0.01, DEPTH)    # right wall
    # gussets: wall-to-face triangles on the outside of each wall
    for x0 in (lw0 - 3.0, rw1):
        rib = extrude(Plane.YZ.offset(x0) * make_face(Polyline(
            (yb, FACE_T - 0.01), (yb + 40, FACE_T - 0.01), (yb, FACE_T + 30), close=True)), 3.0)
        body += rib
    # floor/face fillet strip
    body += box(lw1, rw0, yf, yf + 4, FACE_T - 0.01, FACE_T + 4) - \
        Pos(0, yf + 4, FACE_T + 4) * Rot(0, 90, 0) * Cylinder(4, rw0 - lw1 + 2)

    # Pi 5 standoffs: holes 58 x 49, 3.5 mm in from GPIO side and 23.5 mm back from port edge
    pi_holes = [(pi_x0 + 3.5 + dx, pi_z0 + 23.5 + dz) for dx in (0, 49) for dz in (0, 58)]
    for hx, hz in pi_holes:
        body += cyl_y(hx, hz, yf - 0.01, STAND + 0.01, 6.5)
    # Adapter rails (board floats, located by its plugs in the Pi): two rails under its long edges
    for rx in (ad_x0 + 0.5, ad_x1 - 3.5):
        body += box(rx, rx + 3.0, yf - 0.01, yf + STAND, ad_z0 + 2, ad_z0 + ad_l - 4)

    # ---- cut-outs
    # front port window covering both boards' port edges
    win_y0, win_y1 = pcb_top - 1.2, pcb_top + 17.5
    win = box(ad_x0 - 1.0, pi_x1 + 1.0, win_y0, win_y1, -1, FACE_T + 1.5)
    body -= win
    # Pi screw pilot holes (M2.5 self-tapping into plastic) through the boss and floor
    for hx, hz in pi_holes:
        body -= cyl_y(hx, hz, yb - 1, STAND + FT + 2, 2.3)
    # face vents above the port window (stack / fan intake)
    for i in range(14):
        x = ad_x0 + 4 + i * 8.0
        if x > pi_x1 - 2:
            break
        body -= vslot_xy(x, (win_y1 + 6 + h / 2 - 8) / 2, (h / 2 - 8) - (win_y1 + 6), 4.0)
    # face vents on the empty right side
    for i in range(11):
        x = rw1 + 12 + i * 8.0
        if x > ear_x - 13:
            break
        body -= vslot_xy(x, 0, h - 26, 4.0)
    # floor vents under the Pi (between bosses) and under the adapter
    for i in range(5):
        x = pi_x0 + 10 + i * 9.0
        body -= floor_slot(x, pi_z0 + 52.5, 40, 4.0, yb, FT)
    for i in range(3):
        x = ad_x0 + 13 + i * 10.0
        body -= floor_slot(x, ad_z0 + 45, 50, 4.0, yb, FT)
    # zip-tie slot pairs to hold the adapter down (strap over the board)
    for zc in (ad_z0 + 18, ad_z0 + 72):
        body -= box(ad_x0 + 4.0, ad_x0 + 7.5, yb - 1, yf + 1, zc - 4, zc + 4)
        body -= box(ad_x1 - 7.5, ad_x1 - 4.0, yb - 1, yf + 1, zc - 4, zc + 4)
    # side wall vents
    for i in range(7):
        zc = 22 + i * 12.5
        for x0 in (lw0, rw0):
            body -= wall_slot(x0 + wall_t / 2, yf + 30, zc, 34, 6.0, wall_t)

    info = dict(h=h, depth=DEPTH, pcb_top_above_floor=STAND + 1.6,
                window=(ad_x0 - 1.0, pi_x1 + 1.0, win_y0 - yb, win_y1 - yb),
                clear_above_floor=h - FT)
    return body, info


# =================================================================== PANEL 2
def router_panel():
    """Right-half 1U sleeve for TP-Link TL-WR1502X (mirror of the Netgear part,
    so it pairs with it in one row). Router slides in from the front; its port
    panel faces the back of the rack."""
    W = HALF_W
    dev_w, dev_h = 105.0, 30.0     # TP-Link support page: 105 x 91.3 x 30 mm
    clr = 0.5
    iw, ih = dev_w + clr, dev_h + clr
    side_t, tb_t = 2.0, 3.0
    # rack centre line is at x = 0 for a right-half part
    sx0 = 0.4                      # sleeve outer, centre side
    ix0 = sx0 + side_t
    ix1 = ix0 + iw
    sx1 = ix1 + side_t             # must stay <= 110 (same reach as Netgear sleeve)
    assert sx1 <= H_MAX_REACH, sx1
    sy0, iy0 = 0.0, tb_t
    iy1 = iy0 + ih
    sy1 = iy1 + tb_t
    DEPTH = 32.0

    face = half_face('right', taper_to=sy1)
    body = face + box(sx0, sx1, sy0, sy1, FACE_T - 0.01, FACE_T + DEPTH)
    body -= box(ix0, ix1, iy0, iy1, -1, FACE_T + DEPTH + 1)
    # light-pipe / LED view is the open window itself; add 2 pilot holes in the
    # bottom wall for optional M3 thumb screws (as on the Netgear part)
    for x in (ix0 + iw * 0.3, ix0 + iw * 0.7):
        body -= cyl_y(x, FACE_T + DEPTH / 2 + 4, -1, tb_t + 2, 2.8)
    # top-wall vents
    for i in range(9):
        x = ix0 + 10 + i * 10.5
        body -= floor_slot(x, FACE_T + DEPTH / 2 + 1.5, 20, 4.0, iy1, tb_t)
    return body, dict(opening=(iw, ih), sleeve_outer=(sx1 - sx0, sy1 - sy0), reach=sx1, depth=DEPTH)


# =================================================================== PANEL 3
def ups_panel():
    """Left-half 1U cradle for the Cuzor mini UPS. Open-top tray with strap
    slots, so it fits whichever Cuzor model he has (2A ~80 x 80 x 24 mm,
    Pro ~102 x 80 mm footprint per listings)."""
    W, H = HALF_W, HALF_H
    wall_t, FT = 3.0, 3.0
    # rack centre line is at x = W for a left-half part; reach limit 110 from it
    x_out = W - H_MAX_REACH        # 16.875, same as the Netgear sleeve
    x_in = W - 0.4
    inner_w = (x_in - wall_t) - (x_out + wall_t)
    wall_h = 30.0
    DEPTH = 125.0

    face = half_face('left', taper_to=36.0)
    body = face
    body += box(x_out, x_in, 0, FT, FACE_T - 0.01, FACE_T + DEPTH)                 # floor
    body += box(x_out, x_out + wall_t, 0, FT + wall_h, FACE_T - 0.01, FACE_T + DEPTH)  # walls
    body += box(x_in - wall_t, x_in, 0, FT + wall_h, FACE_T - 0.01, FACE_T + DEPTH)
    # rear stop lip (low, so DC cables can pass over/around it)
    body += box(x_out, x_in, 0, FT + 6, FACE_T + DEPTH - 3, FACE_T + DEPTH)
    # front window: see LEDs, reach switch/ports if they face front
    body -= box(x_out + wall_t + 4, x_in - wall_t - 4, FT + 2, FT + 24, -1, FACE_T + 1)
    # strap slots (velcro / zip tie up to 20 mm wide) through the floor, 3 rows
    for zc in (FACE_T + 25, FACE_T + 62, FACE_T + 99):
        for xc in (x_out + wall_t + 4.5, x_in - wall_t - 4.5):
            body -= box(xc - 2.0, xc + 2.0, -1, FT + 1, zc - 11, zc + 11)
    # cable notches in the rear lip
    body -= box((x_out + x_in) / 2 - 15, (x_out + x_in) / 2 + 15, FT, FT + 7, FACE_T + DEPTH - 4, FACE_T + DEPTH + 1)
    # wall vents
    for i in range(8):
        zc = FACE_T + 16 + i * 14.0
        for x0 in (x_out, x_in - wall_t):
            body -= wall_slot(x0 + wall_t / 2, FT + 15, zc, 18, 5.0, wall_t)
    return body, dict(inner_w=inner_w, wall_h=wall_h, depth=DEPTH)


if __name__ == '__main__':
    import json
    out = sys.argv[1]
    for name, fn in (('pi5-stack-2u-panel', pi_panel), ('tl-wr1502x-router-half-panel', router_panel),
                     ('cuzor-ups-half-panel', ups_panel)):
        part, info = fn()
        part = part.clean() if hasattr(part, 'clean') else part
        bb = part.bounding_box()
        print(name, 'valid', part.is_valid, 'bbox', [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)],
              'vol', round(part.volume), json.dumps({k: (round(v, 2) if isinstance(v, float) else v) for k, v in info.items()}))
        export_step(part, f'{out}/{name}.step')
        export_stl(part, f'{out}/{name}.stl', tolerance=0.02, angular_tolerance=0.15)
