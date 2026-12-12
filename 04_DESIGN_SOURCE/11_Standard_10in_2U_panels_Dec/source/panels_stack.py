"""1U panels for the December stack (router on top, then the switch, then the Pi):

  U9   router_ups_1u()  TP-Link TL-WR1502X sleeve (left) + Cuzor Mini UPS Pro 12V cradle (right)
  U8   switch_1u()      TP-Link LS105GP sleeve, ports through a front window

Frame as panels10: x across (+x to the RIGHT seen from the front), y up (0 = middle of the panel),
z back from the front face, face at z 0..3. Real sizes used (W x D x H, mm):
  TL-WR1502X  104 x 90 x 28   tp-link.com/in/products/details/tl-wr1502x.html  (older listing 105 x 91.3 x 30 also fits)
  LS105GP     99.8 x 98 x 25  tp-link.com/eg/products/details/ls105gp.html
  Cuzor Mini UPS Pro 12V 3A   about 100-102 x 80 x 28 (Cuzor listing 10 x 8 x 2.8 cm; no official drawing)
"""
import sys
from build123d import *
from panels import box, cyl_y, floor_slot, wall_slot, vslot_xy, FACE_T
from panels10 import std_face, REACH, U

ROUTER = dict(w=104.0, d=90.0, h=28.0)          # official
ROUTER_OLD = dict(w=105.0, d=91.3, h=30.0)      # older listing, also must fit
SWITCH = dict(w=99.8, d=98.0, h=25.0)
UPS = dict(l=102.0, w=80.0, h=28.0)             # long side front-to-back, DC-IN toward the face


def _gusset(x0, t, y0, hgt, z_len):
    """triangle rib standing on y0, against the face, hgt tall, z_len deep"""
    return extrude(Plane.YZ.offset(x0) * make_face(Polyline(
        (y0 - 0.01, FACE_T - 0.01), (y0 + hgt, FACE_T - 0.01), (y0 - 0.01, FACE_T + z_len), close=True)), t)


def router_ups_1u():
    face, h = std_face(1)
    yb, yt = -h / 2, h / 2
    body = face
    # ---- router sleeve (left): 106 x 31 opening, 45 deep, then an open tray to the router's back end
    iw, ih = 106.0, 31.0
    side_t, tb_t = 2.0, 3.0
    sx1 = 0.0
    ix1 = sx1 - side_t
    ix0 = ix1 - iw
    sx0 = ix0 - side_t
    assert -sx0 <= REACH
    iy0, iy1 = yb + tb_t, yb + tb_t + ih
    sy1 = iy1 + tb_t
    assert sy1 <= yt
    S_DEPTH, T_DEPTH = 45.0, 92.0
    body += box(sx0, sx1, yb, sy1, FACE_T - 0.01, FACE_T + S_DEPTH)
    body -= box(ix0, ix1, iy0, iy1, -1, FACE_T + S_DEPTH + 1)
    body += box(sx0, sx1, yb, iy0, FACE_T + S_DEPTH - 0.01, FACE_T + T_DEPTH)            # tray floor
    for x0, x1 in ((sx0, ix0), (ix1, sx1)):
        body += box(x0, x1, yb, iy0 + 8, FACE_T + S_DEPTH - 0.01, FACE_T + T_DEPTH)      # 8 mm tray lips
    # optional M3 x 10 set screws from the top (no heads, so nothing sticks up into the cap)
    screws = []
    for x in (ix0 + iw * 0.3, ix0 + iw * 0.7):
        zc = FACE_T + S_DEPTH - 8
        body += cyl_y(x, zc, sy1 - 0.01, 4.01, 7.0)
        body -= cyl_y(x, zc, iy1 - 1, tb_t + 6, 2.5)
        screws.append((x, zc))
    for i in range(9):                                   # top vents
        body -= floor_slot(ix0 + 10 + i * 10.5, FACE_T + 26, 16, 4.0, iy1, tb_t)
    for i in range(4):                                   # tray floor vents
        body -= box(ix0 + 12 + i * 24, ix0 + 26 + i * 24, yb - 1, iy0 + 1, FACE_T + 52, FACE_T + 84)
    g_h = yt - sy1 - 0.3
    for x0 in (sx0, ix1):
        body += _gusset(x0, side_t, sy1, g_h, 30)

    # ---- UPS cradle (right)
    wall_t, FT = 3.0, 3.0
    x_out, x_in = 0.0, REACH
    wall_h = 32.0
    U_DEPTH = 125.0
    assert yb + FT + wall_h <= yt
    body += box(x_out, x_in, yb, yb + FT, FACE_T - 0.01, FACE_T + U_DEPTH)
    body += box(x_out, x_out + wall_t, yb, yb + FT + wall_h, FACE_T - 0.01, FACE_T + U_DEPTH)
    body += box(x_in - wall_t, x_in, yb, yb + FT + wall_h, FACE_T - 0.01, FACE_T + U_DEPTH)
    body += box(x_out, x_in, yb, yb + FT + 6, FACE_T + U_DEPTH - 3, FACE_T + U_DEPTH)    # rear lip
    body += _gusset(x_in - wall_t, wall_t, yb + FT + wall_h, yt - (yb + FT + wall_h) - 0.3, 25)
    win = (x_out + wall_t + 4, x_in - wall_t - 4, yb + FT + 2, yb + FT + 26)
    body -= box(win[0], win[1], win[2], win[3], -1, FACE_T + 1)                             # DC-IN window
    for zc in (FACE_T + 25, FACE_T + 62, FACE_T + 99):                                      # strap slots
        for xc in (x_out + wall_t + 4.5, x_in - wall_t - 4.5):
            body -= box(xc - 2.0, xc + 2.0, yb - 1, yb + FT + 1, zc - 11, zc + 11)
    body -= box((x_out + x_in) / 2 - 15, (x_out + x_in) / 2 + 15, yb + FT, yb + FT + 7,
                FACE_T + U_DEPTH - 4, FACE_T + U_DEPTH + 1)                                 # cable notch
    for i in range(8):
        zc = FACE_T + 16 + i * 14.0
        if zc > FACE_T + T_DEPTH + 6:
            body -= wall_slot(x_out + wall_t / 2, yb + FT + 16, zc, 20, 5.0, wall_t)
        body -= wall_slot(x_in - wall_t / 2, yb + FT + 16, zc, 20, 5.0, wall_t)
    return body, dict(h=h, yb=yb, router_inner=(ix0, ix1, iy0, iy1), router_depth=(S_DEPTH, T_DEPTH),
                      router_screws=screws, ups_inner=(x_out + wall_t, x_in - wall_t, yb + FT), ups_depth=U_DEPTH,
                      ups_window=win)


def switch_1u():
    face, h = std_face(1)
    yb, yt = -h / 2, h / 2
    body = face
    iw, ih = 101.0, 26.5                   # 0.6 mm play each side on 99.8, 0.75 above on 25
    side_t, tb_t = 2.5, 3.0
    ix0, ix1 = -iw / 2, iw / 2
    sx0, sx1 = ix0 - side_t, ix1 + side_t
    iy0, iy1 = yb + tb_t, yb + tb_t + ih
    sy1 = iy1 + tb_t
    DEPTH = 100.0                          # switch is 98 deep: it loads from the back and stops on the face
    body += box(sx0, sx1, yb, sy1, FACE_T - 0.01, FACE_T + DEPTH)
    body -= box(ix0, ix1, iy0, iy1, FACE_T, FACE_T + DEPTH + 1)
    win = (-48.0, 48.0, iy0 + 2.0, iy1 - 2.0)                  # ports + LEDs, 1.9 mm stop each side
    body -= box(win[0], win[1], win[2], win[3], -1, FACE_T + 1)
    screws = []
    for x in (-25.0, 25.0):
        zc = FACE_T + 60
        body += cyl_y(x, zc, sy1 - 0.01, 4.01, 7.0)
        body -= cyl_y(x, zc, iy1 - 1, tb_t + 6, 2.5)
        screws.append((x, zc))
    for i in range(8):                                        # top vents (metal case runs warm with PoE)
        x = -42 + i * 12.0
        if abs(x + 25) < 6 or abs(x - 25) < 6:
            continue
        body -= floor_slot(x, FACE_T + 40, 40, 4.0, iy1, tb_t)
    for i in range(3):                                        # floor vents
        body -= box(-40 + i * 30, -20 + i * 30, yb - 1, iy0 + 1, FACE_T + 20, FACE_T + 80)
    for x0 in (sx0, ix1):
        body += _gusset(x0, side_t, sy1, yt - sy1 - 0.3, 35)
    vy0, vy1 = yb + 6, yt - 6                                 # face vents beside the sleeve
    for s in (1, -1):
        for i in range(6):
            x = s * (62 + i * 8.0)
            body -= vslot_xy(x, (vy0 + vy1) / 2, vy1 - vy0, 4.0)
    return body, dict(h=h, yb=yb, inner=(ix0, ix1, iy0, iy1), depth=DEPTH, window=win, screws=screws,
                      outer_x=(sx0, sx1))


PARTS = (('U09_Router-UPS-Panel_1U', router_ups_1u, 'TL-WR1502X + Cuzor UPS - 10in 1U'),
         ('U08_Switch-Panel_1U', switch_1u, 'LS105GP switch - 10in 1U'))

if __name__ == '__main__':
    import json
    for name, fn, title in PARTS:
        part, info = fn()
        bb = part.bounding_box()
        print(name, 'valid', part.is_valid, 'bbox', [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)])
        print('  ', json.dumps(info, default=str))
