"""Standard 10-inch rack versions (EIA-310 style) of Shamit's home-lab panels.

Standard used:
  * Panel width 254.0 mm (10 in), ear hole centres 236.525 mm apart (9.312 in).
  * 1U = 44.45 mm; panel height = n x 44.45 - 0.79 mm (1/32 in clearance).
  * Holes per U at 6.35 and 38.10 mm above the U boundary (outer two of the
    three EIA holes), cut as 7.0 x 10.0 mm horizontal slots: clears M6 cage-nut
    screws, M5 and 10-32, with +/-1.5 mm side float for rack tolerance.
  * Nothing behind the face is wider than 220 mm (rail opening is ~222 mm).
Frame as before: X width, Y height (0 = middle of the panel), Z depth,
face at z 0..3, prints face-down.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import *
import panels
from panels import box, slot_xy, vslot_xy, cyl_y, floor_slot, wall_slot, FACE_T

U = 44.45
STD_W = 254.0
STD_EAR_X = 236.525 / 2          # 118.2625
STD_SLOT = (10.0, 7.0)
REACH = 110.0                    # max |x| of anything behind the face


def std_face(n_u):
    h = n_u * U - 0.79
    face = box(-STD_W / 2, STD_W / 2, -h / 2, h / 2, 0, FACE_T)
    face = fillet(face.edges().filter_by(Axis.Z), 1.0)
    u0 = -n_u * U / 2            # bottom U boundary (panel is centred in its space)
    for i in range(n_u):
        for dy in (6.35, 38.10):
            for sx in (-1, 1):
                face -= slot_xy(sx * STD_EAR_X, u0 + i * U + dy, *STD_SLOT)
    return face, h


def pi_panel_std():
    # panels.pi_panel puts the adapter (F) at -x, but +x is LEFT seen from the front, and a real Pi 5 has its USB-C /
    # micro-HDMI edge, so the adapter, on the left. 29 Dec: turn the finished part left to right.
    body, info = panels.pi_panel(face_builder=std_face, ear_x=STD_EAR_X)
    x0, x1, y0, y1 = info['window']
    info['window'] = (-x1, -x0, y0, y1)
    return body.mirror(Plane.YZ), info


def router_ups_panel_std():
    """2U: TL-WR1502X sleeve on the left, Cuzor UPS cradle on the right."""
    face, h = std_face(2)
    yb = -h / 2
    body = face

    # ---- router sleeve (left)  TP-Link: 105 x 91.3 x 30 mm
    iw, ih = 105.0 + 1.0, 30.0 + 1.0     # 0.5 mm play each side for FDM
    side_t, tb_t = 2.0, 3.0
    sx1 = 0.0                    # shares the centre wall with the UPS cradle
    ix1 = sx1 - side_t
    ix0 = ix1 - iw
    sx0 = ix0 - side_t
    assert -sx0 <= REACH, sx0
    sy0 = yb
    iy0, iy1 = sy0 + tb_t, sy0 + tb_t + ih
    sy1 = iy1 + tb_t
    R_DEPTH = 45.0
    body += box(sx0, sx1, sy0, sy1, FACE_T - 0.01, FACE_T + R_DEPTH)
    body -= box(ix0, ix1, iy0, iy1, -1, FACE_T + R_DEPTH + 1)
    # optional M3 thumb screws from the top, into 2.5 mm pilots in 4 mm bosses on the sleeve (7 mm of thread in all),
    # so the heads stay inside this 2U instead of hanging into the unit below
    for x in (ix0 + iw * 0.3, ix0 + iw * 0.7):
        body += cyl_y(x, FACE_T + R_DEPTH - 4.5, sy1 - 0.01, 4.01, 7.0)
        body -= cyl_y(x, FACE_T + R_DEPTH - 4.5, iy1 - 1, tb_t + 6, 2.5)
    for i in range(9):                                # top vents
        body -= floor_slot(ix0 + 10 + i * 10.5, FACE_T + R_DEPTH / 2, 30, 4.0, iy1, tb_t)
    # gusset ribs under-side of the sleeve, joining face and sleeve top
    for x0 in (sx0, -side_t - 0.01):
        body += extrude(Plane.YZ.offset(x0) * make_face(Polyline(
            (sy1 - 0.01, FACE_T - 0.01), (sy1 + 25, FACE_T - 0.01), (sy1 - 0.01, FACE_T + 30), close=True)), side_t)

    # ---- UPS cradle (right)  Cuzor mini UPS: ~80 x 80 x 24 (2A) / ~102 x 80 (Pro)
    wall_t, FT = 3.0, 3.0
    x_out, x_in = 0.0, REACH
    wall_h = 32.0
    U_DEPTH = 125.0
    body += box(x_out, x_in, yb, yb + FT, FACE_T - 0.01, FACE_T + U_DEPTH)                # floor
    body += box(x_out, x_out + wall_t, yb, yb + FT + wall_h, FACE_T - 0.01, FACE_T + U_DEPTH)
    body += box(x_in - wall_t, x_in, yb, yb + FT + wall_h, FACE_T - 0.01, FACE_T + U_DEPTH)
    body += box(x_out, x_in, yb, yb + FT + 6, FACE_T + U_DEPTH - 3, FACE_T + U_DEPTH)   # rear lip
    # outer wall gusset
    body += extrude(Plane.YZ.offset(x_in - wall_t) * make_face(Polyline(
        (yb + FT + wall_h - 0.01, FACE_T - 0.01), (yb + FT + wall_h + 25, FACE_T - 0.01),
        (yb + FT + wall_h - 0.01, FACE_T + 30), close=True)), wall_t)
    # front window (LEDs / switch / ports)
    body -= box(x_out + wall_t + 4, x_in - wall_t - 4, yb + FT + 2, yb + FT + 26, -1, FACE_T + 1)
    # strap slots, 3 rows, straps up to 20 mm
    for zc in (FACE_T + 25, FACE_T + 62, FACE_T + 99):
        for xc in (x_out + wall_t + 4.5, x_in - wall_t - 4.5):
            body -= box(xc - 2.0, xc + 2.0, yb - 1, yb + FT + 1, zc - 11, zc + 11)
    body -= box((x_out + x_in) / 2 - 15, (x_out + x_in) / 2 + 15, yb + FT, yb + FT + 7,
                FACE_T + U_DEPTH - 4, FACE_T + U_DEPTH + 1)                             # cable notch
    for i in range(8):
        zc = FACE_T + 16 + i * 14.0
        for x0 in (x_out, x_in - wall_t):
            if x0 == x_out and zc < FACE_T + R_DEPTH + 6:
                continue                                                               # shared wall by the sleeve
            body -= wall_slot(x0 + wall_t / 2, yb + FT + 16, zc, 20, 5.0, wall_t)

    # ---- face vents in the empty upper half
    vy0, vy1 = max(sy1, yb + FT + wall_h) + 6, h / 2 - 6
    for i in range(26):
        x = -104 + i * 8.0
        if x > 104:
            break
        body -= vslot_xy(x, (vy0 + vy1) / 2, vy1 - vy0, 4.0)
    return body, dict(h=h, router_opening=(iw, ih), router_x=(sx0, sx1), ups_inner_w=x_in - x_out - 2 * wall_t,
                      ups_depth=U_DEPTH, vents_y=(vy0 - yb, vy1 - yb))


PARTS = (('pi5-stack-10in-2u', pi_panel_std, 'Pi 5 stack - 10in rack 2U'),
         ('router-ups-10in-2u', router_ups_panel_std, 'TL-WR1502X + Cuzor UPS - 10in rack 2U'))

if __name__ == '__main__':
    import trimesh, json
    out = sys.argv[1]
    for name, fn, title in PARTS:
        part, info = fn()
        bb = part.bounding_box()
        print(name, 'valid', part.is_valid, 'bbox', [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)])
        print('  ', json.dumps(info, default=str))
        part.label = title
        export_step(part, f'{out}/{name}.step')
        m = Mesher(unit=Unit.MM)
        m.add_shape(part, linear_deflection=0.02, angular_deflection=0.15)
        m.add_meta_data(name_space='', name='Title', value=title, metadata_type='xs:string', must_preserve=False)
        m.write(f'{out}/{name}.3mf')
        tm = trimesh.load(f'{out}/{name}.3mf', force='mesh')
        print('   3mf watertight', tm.is_watertight, 'extents', tm.extents.round(2))
