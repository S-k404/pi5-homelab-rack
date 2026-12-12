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
from build123d import Pos, Rot, Cylinder, RectangleRounded, extrude
from panels import box, cyl_y, floor_slot, wall_slot, vslot_xy, FACE_T
from panels10 import std_face, REACH, U, STD_EAR_X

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


def router_switch_1u(rear_cables=True):
    """U9, 1U: TL-WR1502X sleeve on the left, LS105GP sleeve on the right (side by side frees 3U for the screen).

    rear_cables (12 Dec, second change): every cable leaves at the back. The router's ports are on its back already;
    the switch goes in turned round, ports to the back, and its sleeve is shorter so its port end stands 6 mm proud."""
    face, h = std_face(1)
    yb, yt = -h / 2, h / 2
    body = face
    # ---- router (left), as router_ups_1u
    iw, ih = 106.0, 31.0
    side_t, tb_t = 2.0, 3.0
    sx1 = 0.0
    ix1 = sx1 - side_t
    ix0 = ix1 - iw
    sx0 = ix0 - side_t
    iy0, iy1 = yb + tb_t, yb + tb_t + ih
    sy1 = iy1 + tb_t
    S_DEPTH, T_DEPTH = 45.0, 92.0
    body += box(sx0, sx1, yb, sy1, FACE_T - 0.01, FACE_T + S_DEPTH)
    body -= box(ix0, ix1, iy0, iy1, FACE_T, FACE_T + S_DEPTH + 1)
    # the router's ports are on its back: it loads from the back and stops on a 2 mm lip round a rounded window
    # (its edges are curved, so the window corners are r 6) that shows its front LEDs
    rcx = (ix0 + ix1) / 2
    r_win = (rcx - 50.0, rcx + 50.0, iy0 + 2.0, iy0 + 26.0)
    body -= Pos(rcx, (r_win[2] + r_win[3]) / 2, -1) * extrude(RectangleRounded(100.0, 24.0, 6.0), FACE_T + 2)
    body += box(sx0, sx1, yb, iy0, FACE_T + S_DEPTH - 0.01, FACE_T + T_DEPTH)
    for x0, x1 in ((sx0, ix0), (ix1, sx1)):
        body += box(x0, x1, yb, iy0 + 8, FACE_T + S_DEPTH - 0.01, FACE_T + T_DEPTH)
    r_scr = []
    for x in (ix0 + iw * 0.3, ix0 + iw * 0.7):
        zc = FACE_T + S_DEPTH - 8
        body += cyl_y(x, zc, sy1 - 0.01, 4.01, 7.0)
        body -= cyl_y(x, zc, iy1 - 1, tb_t + 6, 2.5)
        r_scr.append((x, zc))
    for i in range(9):
        body -= floor_slot(ix0 + 10 + i * 10.5, FACE_T + 26, 16, 4.0, iy1, tb_t)
    for i in range(4):
        body -= box(ix0 + 12 + i * 24, ix0 + 26 + i * 24, yb - 1, iy0 + 1, FACE_T + 52, FACE_T + 84)
    # round 15: the TL-WR1502X has its vent, mode switch and reset on its left side (seen from the front), and the vent
    # sits in its front half, behind this wall. Four slots let it breathe; the rest of that side is over the open tray.
    for yy in (iy0 + 7.0, iy0 + 13.0, iy0 + 19.0, iy0 + 25.0):
        body -= wall_slot(sx0 + side_t / 2, yy, FACE_T + 24.0, 32.0, 3.5, side_t)
    body += _gusset(sx0, side_t, sy1, yt - sy1 - 0.3, 30)
    r_info = dict(inner=(ix0, ix1, iy0, iy1), depth=(S_DEPTH, T_DEPTH), screws=r_scr, window=r_win, side_vents=True)
    # ---- switch (right): left wall 0..4 joins the router's wall, ports through a front window
    jw, jh = 101.0, 26.5
    jx0, jx1 = 4.0, 4.0 + jw
    wx1 = jx1 + 2.5
    assert wx1 <= REACH
    jy0, jy1 = yb + tb_t, yb + tb_t + jh
    wy1 = jy1 + tb_t
    DEPTH = 92.0 if rear_cables else 100.0
    body += box(sx1 - 0.01, wx1, yb, wy1, FACE_T - 0.01, FACE_T + DEPTH)
    body -= box(jx0, jx1, jy0, jy1, FACE_T, FACE_T + DEPTH + 1)
    cx = (jx0 + jx1) / 2
    win = (cx - 48.0, cx + 48.0, jy0 + 2.0, jy1 - 2.0)
    body -= box(win[0], win[1], win[2], win[3], -1, FACE_T + 1)
    s_scr = []
    for x in (cx - 25.0, cx + 25.0):
        zc = FACE_T + 60
        body += cyl_y(x, zc, wy1 - 0.01, 4.01, 7.0)
        body -= cyl_y(x, zc, jy1 - 1, tb_t + 6, 2.5)
        s_scr.append((x, zc))
    for i in range(8):
        x = cx - 42 + i * 12.0
        if abs(x - (cx - 25)) < 6 or abs(x - (cx + 25)) < 6:
            continue
        body -= floor_slot(x, FACE_T + 40, 40, 4.0, jy1, tb_t)
    for i in range(3):
        body -= box(cx - 40 + i * 30, cx - 20 + i * 30, yb - 1, jy0 + 1, FACE_T + 20, FACE_T + 80)
    body += _gusset(jx1, 2.5, wy1, yt - wy1 - 0.3, 35)
    # cable notch, open at the top edge of the face, for the router's patch cable to come over the switch sleeve
    notch = None
    if not rear_cables:
        notch = (jx1 - 17.0, jx1 - 1.0, wy1 + 1.0)
        body -= box(notch[0], notch[1], notch[2], yt + 1, -1, FACE_T + 1)
    s_info = dict(inner=(jx0, jx1, jy0, jy1), depth=DEPTH, window=win, screws=s_scr, notch=notch, top=wy1)
    return body, dict(h=h, yb=yb, router=r_info, switch=s_info)


def pi_enclosure_rear_2u():
    """The Pi 5 + AI HAT+ 2 + adapter (F) enclosure from case_ai_hat2, turned round 180 degrees about the vertical axis so
    its port wall (Pi USB + Ethernet, adapter USB-C + RJ45 + HDMI) is at the back and every cable leaves at the back.
    The boards, bosses, screws and window are exactly the checked ones, just turned. The old rear wall (vents and the
    microSD slot) now faces the front, with matching slots through the face, so the microSD card is reachable."""
    import case_ai_hat2 as C
    C.configure(C.RACK_HEATSINK_ROOM)
    face, h = std_face(2)
    yb = -h / 2
    turn = Pos(0, 0, C.D) * Rot(0, 180, 0)               # (x, y, z) -> (-x, y, D - z)
    base = turn * C.case_base(tabs=False)
    body = face + Pos(0, yb, C.ZO) * base
    # through the face: the vents and the microSD slot of the (now front) wall
    for i in range(12):
        x = C.XI0 + 9 + i * 9.0
        if x > C.XI1 - 6:
            break
        body -= box(-x - 2, -x + 2, yb + C.PCB_TOP + 4, yb + C.YI1 - 6, -1, C.ZO + C.T + 0.5)
    pc = -(C.PI_X0 + C.PI_X1) / 2
    sd = (pc - 8, pc + 8, yb + C.T + C.STAND - 4.0, yb + C.T + C.STAND + 0.5)
    body -= box(sd[0], sd[1], sd[2], sd[3], -1, C.ZO + C.T + 0.5)
    for side in (-1, 1):
        for i in range(4):
            x = side * (C.XI1 + C.T + 9 + i * 8.0)
            if abs(x) > STD_EAR_X - 11:
                break
            body -= vslot_xy(x, 0, h - 26, 4.0)
    for gx in (C.XI0 - C.T - 3, C.XI1 + C.T):
        body += extrude(Plane.YZ.offset(gx) * make_face(Polyline(
            (yb, FACE_T - 0.01), (yb + C.YI1 - 6, FACE_T - 0.01), (yb, FACE_T + 35), close=True)), 3.0)
    lid = turn * C.case_lid()
    lid -= box(-200, 200, -20, 20, -1, (FACE_T - C.ZO) + 0.3)
    lid = Pos(0, yb + C.H_BASE, C.ZO) * lid
    win = (-C.WIN[1], -C.WIN[0], yb + C.WIN[2], yb + C.WIN[3])     # port window, now in the back wall
    back_z = C.ZO + C.D                                              # outside of the back wall
    jy = yb + C.PCB_TOP + 6.75                                       # Pi Ethernet jack centre height
    info = dict(h=h, yb=yb, back_window=win, back_z=back_z, sd_slot=sd, place=(0, yb, C.ZO),
                pi_eth=[(-(C.PI_X1 - 10.25), jy)], jack_face_z=back_z - (C.PI_Z0 - 2.0),
                # round 15: on a Pi 5 the Ethernet jack is the end of the port row next to the adapter (your photo)
                pi_x=(-C.PI_X1, -C.PI_X0), ad_x=(-C.AD_X1, -C.AD_X0))
    return body, lid, base, info


def pi_ups_enclosure_2u(rear_cables=True):
    """U1-2: the Pi 5 + AI HAT+ 2 enclosure, with the Cuzor UPS standing on its long edge in a channel to the right.

    The UPS (about 102 long x 80 tall x 28 thick on edge) slides in from the back, DC-IN end against the face window,
    held by 2 mm top ledges and two optional M3 set screws through the outer wall. Its OUT end is at the back,
    next to the enclosure's rear, for a short lead to the adapter (F) screw terminal."""
    import case_ai_hat2 as C
    if rear_cables:
        encl, lid, _base, info = pi_enclosure_rear_2u()
    else:
        encl, lid, off, info = C.rack_assembly()
    h, yb = info['h'], info['yb']
    yt = h / 2
    body = encl
    # channel: 0.75 mm each side of 28, 1.5 mm over 80; with rear cables 100 deep, so the UPS's back end
    # (its sockets) stands 2 mm proud of the channel
    cw, ch, cd = 29.5, 81.5, (100.0 if rear_cables else 106.0)
    t, FT = 3.0, 3.0
    x0 = 70.0                                  # clear of the enclosure wall (60.75) and its gusset (64.25)
    cx0, cx1 = x0 + t, x0 + t + cw
    x1 = cx1 + t
    assert x1 <= REACH
    fy = yb + FT
    top = fy + ch
    assert top + 2.0 <= yt, (top, yt)
    z0, z1 = FACE_T - 0.01, FACE_T + cd
    body += box(x0, x1, yb, fy, z0, z1)                                  # floor
    body += box(x0, cx0, yb, top + 2.0, z0, z1)                          # inner wall
    body += box(cx1, x1, yb, top + 2.0, z0, z1)                          # outer wall
    body += box(x0, cx0 + 2.0, top, top + 2.0, z0, z1)                   # top ledges (2 mm in)
    body += box(cx1 - 2.0, x1, top, top + 2.0, z0, z1)
    # face: one window for the DC-IN end (the old face vents there are inside it)
    win = (cx0 + 3.0, cx1 - 3.0, fy + 4.0, top - 4.0)
    body -= box(win[0], win[1], win[2], win[3], -1, FACE_T + 1)
    # walls: vent slots, and 2 set-screw bosses on the outer wall
    for i in range(6):
        zc = FACE_T + 18 + i * 15.0
        for xw in (x0, cx1):
            body -= box(xw - 1, xw + t + 1, fy + 15, fy + 65, zc - 2.5, zc + 2.5)
    scr = []
    for zc in (FACE_T + 30, FACE_T + 80):
        yc = fy + 40
        b = Pos(x1 + 2.0 - 0.01, yc, zc) * Rot(0, 90, 0) * Cylinder(3.5, 4.0)
        body += b
        body -= Pos(cx1 + 2.5, yc, zc) * Rot(0, 90, 0) * Cylinder(1.25, 12.0)
        scr.append((yc, zc))
    # floor rib joining the channel to the enclosure wall (stiffness)
    body += box(60.0, x0 + 0.01, yb, yb + 6.0, z0, FACE_T + 60)
    out = dict(h=h, yb=yb, channel=(cx0, cx1, fy, top), depth=cd, window=win, screws=scr, x_out=x1)
    if rear_cables:
        out['encl'] = info
    return body, out, lid



def ups_blank(ch=None):
    """Slot-in blank for the UPS bay of U4-5, for when the Cuzor UPS is out. It slides into the channel from the back
    exactly like the UPS (28 x 80 outline, the same 0.75 mm play each side), a plug fills the face window flush with
    the face (0.25 mm gap all round) and carries vent slots like the other faces, and the 2 mm top ledges keep it down.
    Open box: front flange + face plug, back plate with a finger slot to pull it out, top and bottom rails, and a full
    side plate on the outer side where the two optional M3 set screws press. Returns (part in assembly position, info).
    Print it lying on that side plate: no supports (the face plug bridges 2.25 mm)."""
    if ch is None:
        ch = pi_ups_enclosure_2u()[1]
    cx0, cx1, fy, top = ch['channel']
    w0, w1, wy0, wy1 = ch['window']
    cd = ch['depth']
    PLAY, WGAP, t, tf = 0.75, 0.25, 1.6, 2.5
    x0, x1 = cx0 + PLAY, cx1 - PLAY                     # 28.0 wide
    y0, y1 = fy, fy + UPS['h'] * 0 + 80.0               # sits on the channel floor, 80 tall like the UPS
    z0, z1 = FACE_T, FACE_T + cd                        # face back to the channel's back end
    b = box(x0, x1, y0, y1, z0, z0 + tf)                                      # front flange (bears on the 3 mm face lip)
    b += box(w0 + WGAP, w1 - WGAP, wy0 + WGAP, wy1 - WGAP, 0.0, z0 + 0.01)     # face plug, flush with the face
    b += box(x0, x1, y0, y1, z1 - t, z1)                                      # back plate
    b += box(x0, x1, y0, y0 + t, z0, z1)                                      # bottom rail
    b += box(x0, x1, y1 - t, y1, z0, z1)                                      # top rail (under the 2 mm ledges)
    b += box(x1 - t, x1, y0, y1, z0, z1)                                      # outer side plate (set screws press here)
    # vents through the plug and flange, 4 mm like the other faces
    xs = [(w0 + w1) / 2 + d for d in (-6.0, 0.0, 6.0)]
    for xc in xs:
        b -= box(xc - 2.0, xc + 2.0, wy0 + 10.0, wy1 - 10.0, -1.0, z0 + tf + 1.0)
    # finger slot in the back plate
    b -= box((x0 + x1) / 2 - 7.0, (x0 + x1) / 2 + 7.0, y0 + 30.0, y0 + 50.0, z1 - t - 1.0, z1 + 1.0)
    info = dict(outline=(x0, x1, y0, y1, 0.0, z1), plug=(w0 + WGAP, w1 - WGAP, wy0 + WGAP, wy1 - WGAP), play=PLAY, gap=WGAP,
                side_plate_x=(x1 - t, x1), vents=xs)
    return b, info


def ups_blank_print(ch=None):
    """The blank turned to print: outer side plate on the bed (z = 0), long side along x."""
    b, info = ups_blank(ch)
    x0, x1, y0, y1, _, z1 = info['outline']
    p = Rot(0, 90, 0) * Pos(-x1, -(y0 + y1) / 2, -z1 / 2) * b      # outer side (x1) -> bed
    bb = p.bounding_box()
    return Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * p, info

PARTS = (('U09_Router-Switch-Panel_1U', router_switch_1u, 'TL-WR1502X + LS105GP side by side - 10in 1U'),
         ('U04-05_Pi5-UPS-Enclosure_2U', lambda: pi_ups_enclosure_2u()[:2], 'Pi 5 AI HAT+ 2 enclosure + Cuzor UPS, ports at the back - 10in 2U'))
OLD_PARTS = (('U09_Router-UPS-Panel_1U', router_ups_1u), ('U08_Switch-Panel_1U', switch_1u))   # 12 Dec first stack, not used now

if __name__ == '__main__':
    import json
    for name, fn, title in PARTS:
        part, info = fn()
        bb = part.bounding_box()
        print(name, 'valid', part.is_valid, 'bbox', [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)])
        print('  ', json.dumps(info, default=str))
