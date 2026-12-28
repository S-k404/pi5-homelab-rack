# Next version (28 Dec 2026): Pi box as a shell with a pull-out drawer, UPS clip, and a router + switch panel with clips.
# Run:  RACK_OUT=<9_next_version folder> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd rack_parts_v4.py
# Frame: x across (+x is LEFT seen from the front), h up from the underside of the panel, z back from the front face.
# Shell and panel print face down. The drawer and the adapter carrier print floor down.
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
LOG = []
OUT = os.environ["RACK_OUT"]
U, FACE = 44.45, 3.0
ROUTER = dict(w=(104.0, 105.0), d=(90.0, 91.3), h=(28.0, 30.0))   # TP-Link's two listings of the TL-WR1502X
SWITCH = dict(w=99.8, d=98.0, h=25.0)                              # TP-Link LS105GP

def bx(x0, x1, h0, h1, z0, z1): return Part.makeBox(x1 - x0, h1 - h0, z1 - z0, V(x0, h0, z0))
def cy(x, z, h0, h1, d): return Part.makeCylinder(d / 2, h1 - h0, V(x, h0, z), V(0, 1, 0))
def cone(x, z, h0, h1, d0, d1): return Part.makeCone(d0 / 2, d1 / 2, h1 - h0, V(x, h0, z), V(0, 1, 0))
def _pr(p, d): return Part.Face(Part.makePolygon(p + [p[0]])).extrude(d)
def p_hz(pts, x0, x1): return _pr([V(x0, h, z) for h, z in pts], V(x1 - x0, 0, 0))      # profile (h, z)
def p_xz(pts, h0, h1): return _pr([V(x, h0, z) for x, z in pts], V(0, h1 - h0, 0))      # profile (x, z)
def vent_wall(x0, x1, h0, h1, z0, z1):      # opening in a side wall, long way up in the print, pointed top: no bridge
    m = (h1 - h0) / 2
    return p_hz([(h0, z0), (h1, z0), (h1, z1 - m), (h0 + m, z1), (h0, z1 - m)], x0 - 1, x1 + 1)
def vent_flat(xc, w, h0, h1, z0, z1):       # the same in a floor or roof
    m = w / 2
    return p_xz([(xc - m, z0), (xc + m, z0), (xc + m, z1 - m), (xc, z1), (xc - m, z1 - m)], h0 - 1, h1 + 1)
TIE = 5.0                                     # long openings are split in two by a 5 mm tie
def wall2(x0, x1, h0, h1, z0, z1): m = (z0 + z1 - TIE) / 2; return [vent_wall(x0, x1, h0, h1, z0, m), vent_wall(x0, x1, h0, h1, m + TIE, z1)]
def flat2(xc, w, h0, h1, z0, z1): m = (z0 + z1 - TIE) / 2; return [vent_flat(xc, w, h0, h1, z0, m), vent_flat(xc, w, h0, h1, m + TIE, z1)]
def stad(xc, hc, w, hh, z0, z1):            # rounded-end opening through the face
    r = hh / 2
    s = bx(xc - w / 2 + r, xc + w / 2 - r, hc - r, hc + r, z0, z1)
    for e in (-1, 1): s = s.fuse(Part.makeCylinder(r, z1 - z0, V(xc + e * (w / 2 - r), hc, z0), V(0, 0, 1)))
    return s
def vslot(xc, w, h0, h1):
    r = w / 2; s = bx(xc - r, xc + r, h0 + r, h1 - r, -1, FACE + 1)
    for h in (h0 + r, h1 - r): s = s.fuse(Part.makeCylinder(r, FACE + 2, V(xc, h, -1), V(0, 0, 1)))
    return s
def face(n):                                 # as the printed panels: 254 wide, n x 44.45 - 0.79 high, 10 x 7 ear slots
    H = n * U - .79
    f = bx(-127, 127, 0, H, 0, FACE)
    f = f.makeFillet(1.0, [e for e in f.Edges if abs(e.Vertexes[0].Z - e.Vertexes[1].Z) > 1])
    c = [stad(s * 236.525 / 2, H / 2 - n * U / 2 + i * U + d, 10, 7, -1, FACE + 1) for i in range(n) for d in (6.35, 38.10) for s in (-1, 1)]
    return f, c, H
def build(adds, cuts):
    s = adds[0].multiFuse(adds[1:]) if len(adds) > 1 else adds[0]
    return s.cut(cuts).removeSplitter()

T_ROOT, T_TIP = 4.0, 2.8                      # sprung arms: thick where they bend most
def roof_arm(root_h, root_z, rest_h, catch_z, step, dz, tab_h, t=T_TIP):
    """Sprung arm along the top of a device. rest_h: height of its underside at the catch when nothing is in (below the
    device's top, so it presses down). Two catches, dz apart, so a slightly longer device is held as well."""
    a, s = .26, step                                    # a: catch faces lean 15 degrees, so they print without support
    r2 = rest_h - 2 * s
    zt = catch_z + dz + a * s + 1.2                     # end of the flat tip; then a 45 degree lead-in for sliding in
    up = root_h + .5
    return [(root_h, 8), (root_h, root_z), (rest_h, catch_z), (rest_h - s, catch_z + a * s), (rest_h - s, catch_z + dz),
            (r2, catch_z + dz + a * s), (r2, zt), (up, zt + up - r2), (tab_h, zt + tab_h - r2 + .5), (tab_h, zt + tab_h - r2 - 3.6),
            (rest_h + t, zt - r2 + rest_h + t - 3.6), (rest_h + t, catch_z), (root_h + T_ROOT, root_z), (root_h + T_ROOT, 8)]

# ------------------------------------------------------------------ U9: router + switch panel
def panel():
    f, cuts, H = face(1); adds = [f]
    F = 3.0                                             # floors, as printed: the ports stay at the same height
    # router: 105.6 wide opening
    WO, WM, RT = 2.8, 2.6, 2.8                          # outer walls, middle walls, roofs
    rx0, rx1 = -110 + WO, -110 + WO + 105.6; rc = (rx0 + rx1) / 2; RZ, RR = 95.0, 32.0; ri = F + 31.0
    adds += [bx(rx0 - WO, rx1 + WM, 0, F, 2.9, RZ), bx(rx0 - WO, rx1 + WM, ri, ri + RT, 2.9, RR)]
    for x, q in ((rx0 - WO, WO), (rx1, WM)): adds.append(p_hz([(0, 2.9), (ri + RT, 2.9), (ri + RT, RR), (F + 23, RR + 14), (F + 23, RZ), (0, RZ)], x, x + q))
    cuts.append(stad(rc, F + 15.0, 98, 22.5, -1, FACE + 1))
    # switch: 100.8 wide opening
    sx0, sx1 = 110 - WO - 100.8, 110 - WO; sc = (sx0 + sx1) / 2; SZ, SR = 95.0, 38.0; si = F + 26.5
    adds += [bx(sx0 - WM, sx1 + WO, 0, F, 2.9, SZ), bx(sx0 - WM, sx1 + WO, si, si + RT, 2.9, SR)]
    for x, q in ((sx0 - WM, WM), (sx1, WO)): adds.append(bx(x, x + q, 0, si + RT, 2.9, SZ))
    # roof to face: a sloped fillet across the whole width
    for a, b, h in ((rx0 - WO, rx1 + WM, ri + RT), (sx0 - WM, sx1 + WO, si + RT)): adds.append(p_hz([(h - .1, 2.9), (h + 5, 2.9), (h - .1, 8)], a, b))
    cuts.append(bx(sc - 48, sc + 48, F + 2, si - 2, -1, FACE + 1))
    adds.append(bx(rx1, sx0, 0, F, 2.9, SZ))           # floor between the two, open above: air for the router's side vent
    # router arms, stiff strip between them
    ra = [(rc - 36, rc - 18), (rc + 18, rc + 36)]
    prof = roof_arm(ri, RR, F + 27.2, FACE + 90.0 + .4, 1.7, 1.4, 37.0)
    for a, b in ra: adds.append(p_hz(prof, a, b))
    for x, e in ((ra[0][0], -1), (ra[1][1], 1)): adds.append(p_xz([(x, RR - .1), (x + e * 5, RR - .1), (x, RR + 7)], ri, ri + RT))    # wider arm roots
    for x in (rc - 17.25, rc + 17.25): cuts.append(cy(x, RR, ri - 1, ri + 6, 2.2))                                           # slits end round
    adds.append(bx(rc - 16.5, rc + 16.5, ri, ri + RT, 2.9, 90))
    for x in (rc - 16.5, rc + 14.3): adds.append(p_hz([(ri, 2.9), (H - .6, 2.9), (H - .6, 40), (ri + 4.5, 90), (ri, 90)], x, x + 2.2))
    # switch arms, strip with a lane for the power lead
    jack = sx1 - .5 - 72.8                              # the switch's power jack faces the front window
    prof = roof_arm(si, SR, F + 24.2, FACE + 98.0 + .3, 1.7, 1.2, 34.0)
    sa = [(sx0 + 1.0, sx0 + 18.0), (sx1 - 18.0, sx1 - 1.0)]
    for a, b in sa: adds.append(p_hz(prof, a, b))
    l0, l1 = jack - 6.3, jack + 6.3                     # lane 12.6 wide: a 5.5 mm barrel plug passes
    q0, q1 = l0 - 2.2, sx1 - 19.5
    adds.append(bx(q0, q1, si, si + RT, 2.9, 92))
    for x in (l0 - 2.2, l1, q1 - 2.2): adds.append(p_hz([(si, 2.9), (H - .6, 2.9), (H - .6, 40), (si + RT + 4.5, 92), (si, 92)], x, x + 2.2))
    cuts.append(bx(l0, l1, si + RT, H + 1, -1, 9))                 # notch in the top edge of the face
    for z in (50, 80): cuts += [bx(l0 + .6, l0 + 2.6, si - 1, si + RT + 1, z, z + 4.5), bx(l1 - 2.6, l1 - .6, si - 1, si + RT + 1, z, z + 4.5)]   # zip-tie holes
    # vents
    for i in range(9): cuts += flat2(rc - 44 + i * 11, 6, 0, F, 12, 86) + flat2(sc - 42 + i * 10.5, 5.5, 0, F, 12, 86)
    for x in (rc - 9, rc, rc + 9): cuts += flat2(x, 5, ri, ri + RT, 11, 84)
    for x in (l1 + 7.5, l1 + 16.5, l1 + 25.5, l1 + 34.5):
        if x + 3 < q1 - 2.6: cuts += flat2(x, 5, si, si + RT, 11, 86)
    cuts += wall2(rx1, rx1 + WM, F + 8, F + 18, 8, 86) + wall2(rx0 - WO, rx0, F + 5, F + 10, 10, 86) + wall2(rx0 - WO, rx0, F + 14, F + 19, 10, 86)
    for x, q in ((sx0 - WM, WM), (sx1, WO)):
        for h in (F + 3, F + 11, F + 19): cuts += wall2(x, x + q, h, h + 5, 10, 86)
    return build(adds, cuts), dict(H=H, router=(rx0, rx1, F, ri), switch=(sx0, sx1, F, si), jack=jack, lane=(l0, l1), arms_r=ra, arms_s=sa)

# ------------------------------------------------------------------ U4-5: shell, UPS channel with clip, drawer
HW, SH, TT = 62.0, 2.0, 2.5                   # inner half width; shell floor; drawer floor (as the old box floor: same screws)
ZB = 101.0                                    # back of the shell = the ports, as printed
PI = [(x, z) for x in (2.75, 51.75) for z in (15.2, 73.2)]
C_NOM, TRAVEL = 8.5, 1.5
XN = 2.75 - C_NOM; XF = XN - 46.5
LOCK = [(x, z) for x in (XN - .75, XF + .75) for z in (30.3, 55.0)]
def shell():
    f, cuts, H = face(2); adds = [f]
    W, TOP = 2.6, 64.0
    adds += [bx(-HW - W, HW + W, 0, TOP + W, 2.9, ZB)]
    hollow = bx(-HW, HW, SH, TOP, FACE, ZB + 1)
    rails = []
    for s in (-1, 1): rails.append(p_xz([(s * (HW + .5), 2.8), (s * (HW - 1.8), 2.8), (s * (HW - 1.8), 40), (s * (HW + .5), 42.3)], SH + TT + .4, SH + TT + 2.6))
    # latch windows, and a lead-in at the back edge
    for s in (-1, 1):
        a, b = sorted((s * (HW - 1), s * (HW + W + 1))); cuts.append(bx(a, b, SH, SH + 6.5, 82.0, 90.3))
        cuts.append(p_xz([(s * (HW - .1), ZB - 1.6), (s * (HW + 1.1), ZB + .1), (s * (HW - .1), ZB + .1)], SH, TOP))
    # vents: all of them run up the print
    for x in (45.25, 36.25, 27.25, 18.25, 9.25, -16.75, -26.75, -36.75): cuts += flat2(x, 6, 0, SH, 14, 90)
    for i in range(12): cuts += flat2(-53.9 + i * 9.8, 5.5, TOP, TOP + W, 11, 92)
    for x in (-HW - W, HW):
        for h in (14, 24, 34, 44, 54): cuts += wall2(x, x + W, h, h + 5.5, 10, 92)
    for i in range(13): cuts.append(vslot(-54 + i * 9, 4, 17, 60))
    cuts.append(stad(27.25, 8.8, 19, 6.5, -1, FACE + 1))                    # microSD card
    for x in (-75, -83, -91, -99): cuts.append(vslot(x, 4, 13, H - 13))
    for x in (-HW - W, -20.6, 20.2, HW): adds.append(p_hz([(TOP + W - .1, 2.9), (H - .1, 2.9), (TOP + W - .1, 48)], x, x + 2.6))   # ribs, top to face
    for h in (0, 31, TOP): adds.append(p_xz([(-HW - W + .1, 2.9), (-HW - W + .1, 34), (-HW - W - 7, 2.9)], h, h + 2.6))               # ribs, side to face
    adds += [p_hz([(TOP + W - .1, 2.9), (TOP + W + 5, 2.9), (TOP + W - .1, 8)], -HW - W, HW + W), bx(-109, 70.1, H - 2.6, H, 2.9, 9), bx(-109, -106.4, 0, H, 2.9, 9)]
    # UPS channel: the printed sizes, so the UPS and the blank still fit
    x0, cx0, cx1, x1, fl, top, cd = 70.0, 73.0, 102.5, 105.5, 3.0, 84.5, 103.0
    adds += [bx(x0, x1, 0, fl, 2.9, cd), bx(x0, cx0, 0, top + 2, 2.9, cd), bx(cx1, x1, 0, top + 2, 2.9, cd),
             bx(x0, x1, top, top + 2, 2.9, cd), bx(HW + W - .1, x0 + .1, 0, 6, 2.9, 80), bx(HW + W - .1, x0 + .1, TOP - 1, TOP + W, 2.9, 80)]
    for h in (12, 80): adds.append(p_xz([(x1 - .1, 2.9), (109.5, 2.9), (x1 - .1, 24)], h, h + 2.6))
    cuts.append(bx(cx0 + 3, cx1 - 3, fl + 4, top - 4, -1, FACE + 1))
    a0, a1, zr = 28.0, 58.0, 42.0                       # sprung arm in the outer wall
    cuts.append(bx(cx1 - .5, x1 + 1, a0 - 1, a1 + 1, zr, cd + 1))
    r, s, a = cx1 - 2.0, 1.2, .26; zc = [103.3, 104.4, 105.5]; tip = r - 2 * s - 1.8; zt = zc[2] + a * s + 1.0
    arm = [(cx1, zr), (r, zc[0]), (r - s, zc[0] + a * s), (r - s, zc[1]), (r - 2 * s, zc[1] + a * s), (r - 2 * s, zc[2]),
           (tip, zc[2] + a * 1.8), (tip, zt), (106.5, zt + 106.5 - tip), (106.5, zt + 106.5 - tip - 4.0), (r + T_TIP, zt + r + T_TIP - tip - 4.0), (r + T_TIP, zc[0]), (x1 + .7, zr), (x1 + .7, zr - 6), (x1 - .1, zr - 14), (cx1, zr - 14)]
    for h in (9, 21, 33, 45, 57, 69): cuts += wall2(x0, cx0, h, h + 7, 12, 94)
    for h in (6, 17): cuts += wall2(cx1, x1, h, h + 5, 28, 94)
    for h in (63, 72): cuts += wall2(cx1, x1, h, h + 6, 12, 94)
    cuts += flat2((cx0 + cx1) / 2, 14, top, top + 2, 10, 92)
    cuts += [Part.makeCylinder(1.5, 5, V(cx1 - 1, h, zr), V(1, 0, 0)) for h in (a0 - .5, a1 + .5)]     # slits end round
    cuts += flat2(80.5, 7, 0, fl, 12, 94) + flat2(95, 7, 0, fl, 12, 94)
    b = adds[0].multiFuse(adds[1:]).cut([hollow] + cuts)
    b = b.multiFuse(rails + [p_xz(arm, a0, a1)]).removeSplitter()
    return b, dict(H=H, top=TOP, ups=(cx0, cx1, fl, top))

def slot_csk(x, z, t=TRAVEL):                 # countersunk slot, open below, along x (as v3), in drawer heights
    s = bx(x - t, x + t, -1, TT + 1, z - 1.45, z + 1.45)
    for e in (-t, t): s = s.fuse(cy(x + e, z, -1, TT + 1, 2.9))
    s = s.fuse(_pr([V(x - t, -.01, z - 2.75), V(x - t, -.01, z + 2.75), V(x - t, 1.3, z + 1.45), V(x - t, 1.3, z - 1.45)], V(2 * t, 0, 0)))
    for e in (-t, t): s = s.fuse(cone(x + e, z, -.01, 1.3, 5.5, 2.9))
    return s
def drawer():                                 # heights from the drawer's own underside
    E, B, z0, SL = HW - .4, 55.6, FACE + .3, 56.0        # SL: where the latch slits start
    adds = [p_xz([(-E + 2, z0), (E - 2, z0), (E, z0 + 2), (E, SL), (B, SL), (B, ZB), (-B, ZB), (-B, SL), (-E, SL), (-E, z0 + 2)], 0, TT),
            bx(-B, B, 0, 8.0, ZB - 3.0, ZB), bx(-E + 2, 15, 0, TT + 2.5, z0, z0 + 3), bx(39.5, E - 2, 0, TT + 2.5, z0, z0 + 3)]    # sill at the back, rib at the front (open at the microSD card)
    for s in (-1, 1):
        o = HW - .6
        adds.append(p_xz([(s * x, z) for x, z in [(o - 2.6 - .8, 43), (o, 43), (o, 82.5), (o + 2.6, 87.7), (o + 2.6, 90), (o, 90), (o, 102.5), (o + 2.2, 104.7), (o + 2.2, 113), (o - 2.6, 113), (o - 2.6, SL), (o - 2.6 - .8, SL)]], 0, 6.0))
    for x, z in PI: adds.append(cy(x, z, 0, TT + 6.0, 6.5))
    cuts = [slot_csk(x, z) for x, z in LOCK] + [cy(e * (B + 1.6), SL, -1, 7, 3.2) for e in (-1, 1)]     # slits end round
    for x, z in PI: cuts += [cy(x, z, -1, 10, 2.9), cone(x, z, -.01, 1.5, 5.8, 2.9)]
    for x in (45.25, 36.25, 27.25, 18.25, 9.25): cuts.append(vent_flat(x, 5, 0, TT, 22, 67))
    for x in (-16.75, -26.75, -36.75): cuts += flat2(x, 6, 0, TT, 14, 90)
    return build(adds, cuts), {}

STEP_A = 2.8                                  # the adapter's underside sits 2.8 mm above the Pi's (measured)
INS_D, INS_IN = 3.3, 3.9                      # hole for an M2.5 x 4 insert 3.5 mm wide; lead-in so it starts straight
def carrier():                                # heights from the drawer's underside
    A, BAR, TIE_H, EDGE = TT + 6.0 + STEP_A, 4.5, 4.0, 3.5
    c = [bx(XN - 5, XN + EDGE, TT, TT + BAR, 11.2, 77.2), bx(XF - EDGE, XF + 5, TT, TT + BAR, 11.2, 77.2)]
    for z in (15.2, 73.2):
        c.append(bx(XF, XN, TT, TT + TIE_H, z - 4, z + 4))
        for x in (XN, XF): c += [cy(x, z, TT, A - 1, 8.4), cone(x, z, A - 1.001, A, 8.4, 7.0)]
    c = c[0].multiFuse(c[1:]).common(bx(XF - EDGE, XN + EDGE, 0, 20, 0, 100)); k = []
    for x in (XN, XF):
        for z in (15.2, 73.2): k += [cy(x, z, A - 7, A + 1, INS_D), cone(x, z, A - .6, A + .001, INS_D, INS_IN)]
    for x, z in LOCK: t = TT + BAR; k += [cy(x, z, 0, t + 1, INS_D), cone(x, z, t - .6, t + .001, INS_D, INS_IN)]
    return c.cut(k).removeSplitter(), {}

def out(shape, name, info, floor_down=False):
    assert shape.isValid() and len(shape.Solids) == 1, (name, shape.isValid(), len(shape.Solids))
    p = shape.copy()
    if floor_down: p.rotate(V(0, 0, 0), V(1, 0, 0), 90); q = p.BoundBox; p.translate(V(-q.XMin, -q.YMin, -q.ZMin))
    else: p.translate(V(0, -info["H"] / 2, 0))
    MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False).write(os.path.join(OUT, "STL_to_reprint", name + ".stl"))
    shape.exportStep(os.path.join(OUT, "source", name.split("__")[0] + "_in-rack-position.step"))
    q = p.BoundBox; LOG.append("%-44s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, shape.Volume / 1000))
for fn, name, fd in ((panel, "U09_Router-Switch-Panel_v2__x1__PETG", 0), (shell, "U04-05_Pi-UPS-Shell_v4__x1__PETG", 0), (drawer, "U04-05_Pi-Drawer_v4__x1__PETG", 1), (carrier, "U04-05_Adapter-Carrier_v4__x1__PETG", 1)):
    s, i = fn(); out(s, name, i, fd)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write("\n".join(LOG) + "\n")
