# Top of the rack (28 Dec 2026): router + switch panel v3 with a display, the display's holder, the handle (260 mm front to back) and the top plate it screws to (270 mm: 130 mm longer at the back).
# Run:  RACK_OUT=<this folder's parent> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd top_parts_v6.py
# Frame: x across (+x is LEFT seen from the front), h up from the underside of the panel, z back from the front face.
# The panel prints face down. The holder prints flat. The handle prints with its grip on the bed.
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
LOG = []
OUT = os.environ["RACK_OUT"]
CAP = os.environ.get("RACK_CAP", os.path.join(OUT, "..", "10_ONE_PIECE_TOP", "SlimCargo_Cap_OnePiece.step"))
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

# ------------------------------------------------------------------ display: Waveshare 2.42 inch OLED Module (sizes from its 3D model)
IN = 13.0                                     # the switch sits this much further in than on v2
BX1, BH0, ZG = 103.4, 3.2, 3.3                # board: left edge (seen from the front), underside, front of its glass
BW, BT = 61.5, 39.5
ZP = ZG + 4.0 + 3.0                           # back of its four threaded posts: the holder's front
PL = 2.8                                      # holder thickness
HOLES = [(BX1 - x, BH0 + h) for x in (3.0, 58.5) for h in (3.5, 36.0)]
VIEW = (BX1 - 58.26, BX1 - 3.25, BH0 + 8.68, BH0 + 36.17)          # the lit area
POST = (37.4, 27.3)                           # screw post for the holder
TAP_D = 2.1                                   # the M2.5 x 6 screw cuts its own thread here
def hz(x, h, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, h, z0), V(0, 0, 1))
def rect(x0, x1, h0, h1, z): return Part.makePolygon([V(x0, h0, z), V(x1, h0, z), V(x1, h1, z), V(x0, h1, z), V(x0, h0, z)])
def holder():
    z0, z1 = ZP, ZP + PL; x0 = BX1 - BW
    s = bx(x0, BX1, 4.2, 42.2, z0, z1).fuse([bx(POST[0] - 4, x0 + 1, 24.2, 31.4, z0, z1), bx(BX1 - 1, 109.6, 4.2, 14.0, z0, z1)])
    k = [bx(51.0, 83.5, 12.5, 34.0, z0 - 1, z1 + 1), bx(91.5, 111, 14.0, 33.0, z0 - 1, z1 + 1)]           # middle; room for the cable plug
    k += [hz(x, h, z0 - 1, z1 + 1, 2.9) for x, h in HOLES] + [hz(*POST, z0 - 1, z1 + 1, 3.2)]
    s = s.cut(k).removeSplitter()
    return s, {}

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
    sx0, sx1 = 110 - WO - 100.8, 110 - WO; sc = (sx0 + sx1) / 2; SZ, SR = 95.0 + IN, 38.0 + IN; si = F + 26.5
    adds += [bx(sx0 - WM, sx1 + WO, 0, F, 2.9, SZ)]; roof = [bx(sx0 - WM, sx1 + WO, si, si + RT, 2.9, SR)]
    for x, q in ((sx0 - WM, WM), (sx1, WO)): adds.append(bx(x, x + q, 0, si + RT, 2.9, SZ))
    # roof to face: a sloped fillet across the whole width
    for a, b, h in ((rx0 - WO, rx1 + WM, ri + RT), (sx0 - WM, 30.0, si + RT)): adds.append(p_hz([(h - .1, 2.9), (h + 5, 2.9), (h - .1, 8)], a, b))
    cuts.append(bx(10.0, 40.4, F + 2.4, 23.8, -1, FACE + 1))                      # window for the power plug
    a, b, c, d = VIEW[0] - .4, VIEW[1] + .4, VIEW[2] - .4, VIEW[3] + .4
    cuts.append(bx(a, b, c, d, -1, FACE + 1))
    cuts.append(Part.makeLoft([rect(a - 1.1, b + 1.1, c - 1.1, d + 1.1, -.1), rect(a, b, c, d, 1.0)], True, True))      # bevel
    adds.append(bx(rx1, sx0, 0, F, 2.9, RZ))           # floor between the two, open above: air for the router's side vent
    # router arms, stiff strip between them
    ra = [(rc - 36, rc - 18), (rc + 18, rc + 36)]
    prof = roof_arm(ri, RR, F + 27.2, FACE + 90.0 + .4, 1.7, 1.4, 37.0)
    for a, b in ra: adds.append(p_hz(prof, a, b))
    for x, e in ((ra[0][0], -1), (ra[1][1], 1)): adds.append(p_xz([(x, RR - .1), (x + e * 5, RR - .1), (x, RR + 7)], ri, ri + RT))    # wider arm roots
    for x in (rc - 17.25, rc + 17.25): cuts.append(cy(x, RR, ri - 1, ri + 6, 2.2))                                           # slits end round
    adds.append(bx(rc - 16.5, rc + 16.5, ri, ri + RT, 2.9, 90))
    for x in (rc - 16.5, rc + 14.3): adds.append(p_hz([(ri, 2.9), (H - .6, 2.9), (H - .6, 40), (ri + 4.5, 90), (ri, 90)], x, x + 2.2))
    # switch arms, strip with a lane for the power lead. Over the display the roof is open; it closes behind it at 45 degrees
    jack = sx1 - .5 - 73.0                              # the switch's power socket faces the front window
    prof = [(h, z + IN) for h, z in roof_arm(si, SR - IN, F + 24.2, FACE + 98.0 + .3, 1.7, 1.2, 34.0)]
    sa = [(sx0 + 1.0, 20.7), (sx1 - 18.0, sx1 - 3.0)]
    l0, l1 = 23.9, 36.5                                 # lane 12.6 wide: a 5.5 mm barrel plug passes
    q0, q1 = l0 - 2.2, sx1 - 19.5
    VR, VL = 24.0, FACE + IN + .2                       # where the roof starts to close: right edge, left wall
    XR = 30.0; za = (sx1 + VL + VR - XR) / 2
    opening = p_xz([(XR, FACE), (XR, VR), (XR + za - VR, za), (sx1, VL), (sx1, FACE)], si - .01, H + 5)
    adds.append(p_hz(prof, *sa[0]))
    over = [p_hz(prof, *sa[1]), bx(q0, q1, si, si + RT, 2.9, SZ - 3)]
    adds.append(p_hz([(si, 2.9), (H - .6, 2.9), (H - .6, 40 + IN), (si + RT + 4.5, SZ - 3), (si, SZ - 3)], l0 - 2.2, l0))
    for x, zs in ((l1, VR + l1 + 2.2 - XR), (q1 - 2.2, VL + sx1 - q1 + 2.2)):
        adds.append(p_hz([(si, zs), (si + RT, zs), (H - .6, zs + H - .6 - si - RT), (H - .6, zs + H + 4 - si - RT), (si + RT + 4.5, SZ - 3), (si, SZ - 3)], x, x + 2.2))
    cuts.append(bx(l0, l1, si + RT, H + 1, -1, 9))                 # notch in the top edge of the face
    for z in (62, 92): cuts += [bx(l0 + .6, l0 + 2.6, si - 1, si + RT + 1, z, z + 4.5), bx(l1 - 2.6, l1 - .6, si - 1, si + RT + 1, z, z + 4.5)]   # zip-tie holes
    for x, d in ((sx0 + .5, 2.2), (21.2, 2.2), (88.45, 2.2), (sx1 - 1.5, 3.0)): cuts.append(cy(x, SR, si - 1, si + 4.1, d))      # slits end round
    for a, b, d in ((40.9, 104.0, .4), (62.0, 83.0, 1.0)): cuts.append(p_hz([(F - d, FACE), (F + .1, FACE), (F + .1, 9.6 + d), (F - d, 9.6)], a, b))      # room under the display's board and ribbon
    # what stops the switch at the front: ramps on both walls and on the floor
    zs = FACE + IN
    late = [p_xz([(sx1 + .1, zs - 2.7), (sx1 + .1, zs), (sx1 - 2.6, zs)], 17.5, 27.5), p_xz([(sx0 - .1, zs - 3.1), (sx0 - .1, zs), (sx0 + 3.0, zs)], F, 26),
            p_hz([(F - .1, zs - 2.5), (F - .1, zs), (F + 2.4, zs)], 10, 29)]
    # the holder: a post with a screw hole on the right, a slot in the outer wall on the left
    late.append(bx(POST[0] - 4, BX1 - BW - .6, 24.0, 31.6, 2.9, ZP))
    late_cuts = [hz(*POST, FACE + .3, ZP + 1, TAP_D), Part.makeCone(TAP_D / 2, 1.4, .401, V(*POST, ZP - .4), V(0, 0, 1)),
                 p_hz([(3.7, ZP - .2), (14.5, ZP - .2), (14.5, ZP + 3.3), (12.0, ZP + 5.8), (6.2, ZP + 5.8), (3.7, ZP + 3.3)], sx1 - .5, sx1 + WO + 1)]
    # vents
    for i in range(9): cuts += flat2(rc - 44 + i * 11, 6, 0, F, 12, 86) + flat2(sc - 42 + i * 10.5, 5.5, 0, F, 20, 98)
    for x in (rc - 9, rc, rc + 9): cuts += flat2(x, 5, ri, ri + RT, 11, 84)
    for x in (l1 + 9.5, l1 + 18.5, l1 + 27.5, l1 + 36.5): cuts.append(vent_flat(x, 5, si, si + RT, 66, 99))
    cuts += wall2(rx1, rx1 + WM, F + 8, F + 18, 8, 86) + wall2(rx0 - WO, rx0, F + 5, F + 10, 10, 86) + wall2(rx0 - WO, rx0, F + 14, F + 19, 10, 86)
    for x, q in ((sx0 - WM, WM), (sx1, WO)):
        for h in (F + 3, F + 11, F + 19): cuts += wall2(x, x + q, h, h + 5, 22, 98)
    top = roof[0].multiFuse(roof[1:] + over).cut(opening)
    s = adds[0].multiFuse(adds[1:] + [top] + late).cut(cuts + late_cuts).removeSplitter()
    return s, dict(H=H, router=(rx0, rx1, F, ri), switch=(sx0, sx1, F, si), jack=jack, lane=(l0, l1), arms_r=ra, arms_s=sa)

# ------------------------------------------------------------------ handle and top plate: 130 mm longer at the back than the 140 mm rack
MORE = float(os.environ.get("RACK_MORE", 130))            # 0 gives the suitcase size: plate 140, handle 130
REAR = [z for z in (185.0, 250.0) if MORE]                # extra handle screws, into inserts in the plate
def steps(x, z, h, up):
    """Screw pocket ceiling as the printer sees it: a slot, then a square, then the round hole, 0.2 mm each. So every
    layer has something to hold on to and no ring is printed in mid-air. h: the ceiling, up: the way the print grows."""
    r = 10.5 / 2; w = 5.5 / 2; a, b = sorted((h, h + up * .2)); c, d = sorted((h + up * .19, h + up * .4))
    return [bx(x - r, x + r, a - .01, b + .01, z - w, z + w).common(cy(x, z, a - 1, b + 1, 10.5)), bx(x - w, x + w, c, d, z - w, z + w)]
def top_plate():                              # the one-piece cap from 10_ONE_PIECE_TOP with stepped pockets, and the longer back
    s = Part.Shape(); s.read(CAP); s = s.Solids[0]; k = []
    for x in (-128.0, 128.0):
        for z in (20.0, 120.0): k += steps(x, z, 400.05 + 5.0, -1)
    if MORE:
        B, T, Z = 400.05 + .8, 422.05, 140.0 + MORE       # underside .8 higher: the top back cover slides in below it
        w = bx(-140, 140, B, T, 137.5, Z); e = [q for q in w.Edges if abs(q.Vertexes[0].Y - q.Vertexes[-1].Y) > 1 and q.Vertexes[0].Z > Z - .01]
        w = w.makeChamfer(1.5, e).cut(bx(-137.5, 137.5, B - 1, T - 2, 140, Z - 2.5))
        a = [bx(-8, 8, T - 6, T - 1, 139, Z - 1)]           # middle rib, as in front
        for x in (-128.0, 128.0):
            q = 1 if x > 0 else -1; a += [bx(*sorted((q * 116.0, q * 118.5)), B, T - 1, 139, Z - 1)]      # long ribs under the handle's inner side
            for z in REAR: a += [cy(x, z, 409.05, T - 1, 12.4), bx(*sorted((q * 117.0, q * 139.0)), 409.05, T - 1, z - 1.5, z + 1.5)]
        for x in (-128.0, 128.0): k += [cy(x, z, 412.05, T + 1, 6.4) for z in REAR]
        n = int((MORE - 25) / 13.06); z0 = 140 + MORE / 2 - (n * 13.06 - 2.62) / 2
        k += [bx(q * (8.95 + 7 * i + 2.5) - 2.5, q * (8.95 + 7 * i + 2.5) + 2.5, T - 3, T + 1, z0 + 13.06 * j, z0 + 13.06 * j + 10.44) for q in (-1, 1) for i in range(14) for j in range(n)]
        k += [bx(-4, 4, B - 1, 404.05, 137, 141), Part.makeCylinder(4, 4, V(0, 404.05, 137), V(0, 0, 1))]      # the cable notch stays open
        s = s.multiFuse([w] + a)
    return s.cut(k).removeSplitter(), {}
def handle():                                 # rack frame here: h from the top of the plate, z over the depth
    X, LEG, RISE, BAR_H, BAR_W, FOOT, Z0, Z1 = 128.0, 16.0, 30.0, 14.0, 22.0, 8.0, 5.0, 135.0 + MORE
    top = RISE + BAR_H; g = 70.0; t0, t1 = Z0 + top - FOOT, Z1 - top + FOOT       # g: the bar stays over the rack's weight. Legs lean 45 degrees
    bar = bx(-X + LEG / 2 - .5, X - LEG / 2 + .5, RISE, top, g - BAR_W / 2, g + BAR_W / 2)
    al = [e for e in bar.Edges if abs(e.Vertexes[0].X - e.Vertexes[1].X) > 1]
    bar = bar.makeFillet(6.0, [e for e in al if e.Vertexes[0].Y < RISE + 1]); al = [e for e in bar.Edges if abs(e.Vertexes[0].X - e.Vertexes[-1].X) > 1 and min(v.Y for v in e.Vertexes) > top - .01]
    bar = bar.makeChamfer(2.0, al); parts = [bar]
    for s in (-1, 1):
        a = s * X - LEG / 2; leg = p_hz([(0, Z0), (FOOT, Z0), (top, t0), (top, t1), (FOOT, Z1), (0, Z1)], a, a + LEG)
        end = max(bar.Faces, key=lambda q: s * q.CenterOfMass.x).copy(); end.translate(V(-s * 7.5, 0, 0)); parts.append(end.extrude(V(s * 8, -8, 0)))      # the bar's own rounded shape, led down into the leg at 45 degrees
        xo = s * (X + LEG / 2); e = [e for e in leg.Edges if all(abs(v.X - xo) < .01 and abs(v.Y - top) < .01 for v in e.Vertexes)]
        parts.append(leg.makeChamfer(4.0, e))                     # flat 45 degree corners: they stand on the bed
    k = []
    for x in (-X, X):
        for z in [20.0, 36.0, 104.0, 120.0] + REAR: k += [cy(x, z, -1, FOOT + 1, 5.5), cy(x, z, FOOT - 3.0, top + 1, 10.5)] + steps(x, z, FOOT - 3.0, -1)
        if MORE:                                                  # openings behind the grip, pointed towards the plate: they print without support
            for z0, z1 in ((134.0, 174.0), (196.0, 226.0)): m = (z1 - z0) / 2; k.append(p_hz([(top - 8, z0), (top - 8, z1), (8 + m, z1), (8, z0 + m), (8 + m, z0)], x - LEG, x + LEG))
    return parts[0].multiFuse(parts[1:]).cut(k).removeSplitter(), {}

def out(shape, name, info, how):
    assert shape.isValid() and len(shape.Solids) == 1, (name, shape.isValid(), len(shape.Solids))
    p = shape.copy()
    if how in ("grip down", "top down"): p.rotate(V(0, 0, 0), V(1, 0, 0), -90)
    m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
    q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox; m.write(os.path.join(OUT, name + ".stl"))      # flat on the bed
    shape.exportStep(os.path.join(OUT, "source", name.split("__")[0] + "_in-rack-position.step"))
    LOG.append("%-46s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, shape.Volume / 1000))
for fn, name, how in ((panel, "U09_Router-Switch-Display-Panel_v3__x1__PETG", "face down"), (holder, "U09_Display-Holder_v3__x1__PETG", "flat"), (handle, "Frame-Handle_260mm__x1__PETG" if MORE else "Frame-Handle_130mm__x1__PETG", "grip down"), (top_plate, "Frame-Top-Plate_270mm__x1__PETG" if MORE else "Frame-Top-Plate_OnePiece__x1__PETG", "top down")):
    s, i = fn(); out(s, name, i, how)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write("\n".join(LOG) + "\n")
