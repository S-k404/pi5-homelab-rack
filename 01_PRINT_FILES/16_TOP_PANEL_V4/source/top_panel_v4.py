# U9 router + switch panel v4 (29 Dec 2026): a calmer front, and rigid screwed keepers instead of sprung clips.
# Parts: panel, display holder, plug cover for the front, one keeper behind the router and one behind the switch.
# Run:  RACK_OUT=<this folder's parent> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd top_panel_v4.py
# Frame: x across (+x is LEFT seen from the front), h up from the underside of the panel, z back from the front face.
# Panel and cover print face down, holder and keepers print flat. No supports.
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
LOG = []
OUT = os.environ["RACK_OUT"]
U, FACE = 44.45, 3.0
H = U - .79
ROUTER = dict(w=(104.0, 105.0), d=(90.0, 91.5), h=(28.0, 30.0))    # TP-Link TL-WR1502X
SWITCH = dict(w=99.8, d=(97.5, 98.8), h=(25.0, 26.0))              # TP-Link LS105GP

def bx(x0, x1, h0, h1, z0, z1): return Part.makeBox(x1 - x0, h1 - h0, z1 - z0, V(x0, h0, z0))
def hz(x, h, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, h, z0), V(0, 0, 1))
def _pr(p, d): return Part.Face(Part.makePolygon(p + [p[0]])).extrude(d)
def p_hz(pts, x0, x1): return _pr([V(x0, h, z) for h, z in pts], V(x1 - x0, 0, 0))      # profile (h, z)
def p_xz(pts, h0, h1): return _pr([V(x, h0, z) for x, z in pts], V(0, h1 - h0, 0))      # profile (x, z)
def vent_wall(x0, x1, h0, h1, z0, z1):      # opening in a side wall, long way up in the print, pointed top: no bridge
    m = (h1 - h0) / 2
    return p_hz([(h0, z0), (h1, z0), (h1, z1 - m), (h0 + m, z1), (h0, z1 - m)], x0 - 1, x1 + 1)
def vent_flat(xc, w, h0, h1, z0, z1):       # the same in a floor or roof
    m = w / 2
    return p_xz([(xc - m, z0), (xc + m, z0), (xc + m, z1 - m), (xc, z1), (xc - m, z1 - m)], h0 - 1, h1 + 1)
TIE = 5.0                                   # long openings are split in two by a 5 mm tie
def wall2(x0, x1, h0, h1, z0, z1): m = (z0 + z1 - TIE) / 2; return [vent_wall(x0, x1, h0, h1, z0, m), vent_wall(x0, x1, h0, h1, m + TIE, z1)]
def flat2(xc, w, h0, h1, z0, z1): m = (z0 + z1 - TIE) / 2; return [vent_flat(xc, w, h0, h1, z0, m), vent_flat(xc, w, h0, h1, m + TIE, z1)]
def rr(x0, x1, h0, h1, r, z):               # rounded rectangle, as a wire at depth z
    k = r * (1 - 2 ** -.5); e = []
    P = [(x0 + r, h0), (x1 - r, h0), (x1, h0 + r), (x1, h1 - r), (x1 - r, h1), (x0 + r, h1), (x0, h1 - r), (x0, h0 + r)]
    M = [(x1 - k, h0 + k), (x1 - k, h1 - k), (x0 + k, h1 - k), (x0 + k, h0 + k)]
    for i in range(4):
        a, b, c = P[2 * i], P[2 * i + 1], P[(2 * i + 2) % 8]
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) > 1e-6: e.append(Part.makeLine(V(*a, z), V(*b, z)))
        e.append(Part.Arc(V(*b, z), V(*M[i], z), V(*c, z)).toShape())
    return Part.Wire(e)
def prism(box, r, z0, z1): return Part.Face(rr(*box, r, z0)).extrude(V(0, 0, z1 - z0))
def grow(b, d): return (b[0] - d, b[1] + d, b[2] - d, b[3] + d)
def funnel(box, r, d, z0, z1):              # box at z1, d larger all round at z0
    return Part.makeLoft([rr(*grow(box, d), r + d, z0), rr(*box, r, z1)], True, True)

# ------------------------------------------------------------------ display: Waveshare 2.42 inch OLED Module, mounted UPSIDE DOWN
# (its picture isn't in the middle of its board: turned round, it sits in the middle of the panel. The software turns it back)
IN = 16.0                                     # front of the switch to the back of the face: a 90 degree plug fits in behind the face
BX1, BH0, ZG = 105.9, 3.0, 3.3                # board: left edge (seen from the front), lower edge, front of its glass
BW, BT = 61.5, 39.5
def brd(mx, my): return BX1 - BW + mx, BH0 + BT - my       # from the maker's model (mx from its left, my from its lower edge)
ZP = ZG + 4.0 + 3.0                           # back of its four threaded posts: the holder's front
PL = 2.8                                      # holder thickness
HOLES = [brd(x, y) for x in (3.0, 58.5) for y in (3.5, 36.0)]
VIEW = (brd(3.24, 0)[0], brd(58.26, 0)[0], brd(0, 36.17)[1], brd(0, 8.68)[1])      # the lit area
POST = (38.3, 39.8)                           # screw post for the holder
TAP_D = 2.1                                   # the M2.5 x 6 screw cuts its own thread here
def holder():
    z0, z1 = ZP, ZP + PL; x0 = BX1 - BW
    s = bx(x0, BX1, 4.0, 42.2, z0, z1).fuse([bx(POST[0] - 3.8, x0 + 1, 36.8, 42.2, z0, z1), bx(BX1 - 1, 109.2, 4.2, 14.0, z0, z1)])
    k = [bx(64.3, 96.8, 11.7, 33.2, z0 - 1, z1 + 1), bx(x0 - 1, 57.0, 12.0, 33.2, z0 - 1, z1 + 1)]           # middle; room for the cable plug
    k += [hz(x, h, z0 - 1, z1 + 1, 2.9) for x, h in HOLES] + [hz(*POST, z0 - 1, z1 + 1, 3.2)]
    return s.cut(k).removeSplitter()

# ------------------------------------------------------------------ front: one band, everything in it has the same top and bottom
WIN = (VIEW[0] - .4, VIEW[1] + .4, VIEW[2] - .4, VIEW[3] + .4)                       # display window
BEV = 1.5                                     # its bevel
LED = -54.4                                   # middle of the router: its light bar shines through a slot
SW, PITCH, CH = 5.0, 9.6, .5                  # slots, their spacing, their chamfer
B0, B1 = WIN[2] - BEV + CH, WIN[3] + BEV - CH                                        # slots end level with the outside of the bevel
SLOTS = [LED + PITCH * k for k in range(-5, 10)]
COVER = SLOTS[13:]                            # these two are in the cover
def slot(xc, z1=FACE):
    b = (xc - SW / 2, xc + SW / 2, B0, B1); r = SW / 2 - .001
    return prism(b, r, -.5, z1).fuse(funnel(b, r, CH + .01, -.01, CH))
# opening for the plug, closed by a cover that lies flush. Its edge leans 45 degrees, so both print clean and the cover can't fall in
OP = (17.0, 41.3, B0 - CH - 2.0, B1 + CH + 2.0); OD, OR, G = 1.0, 2.5, .25
def opening(): i = grow(OP, -OD); return prism(OP, OR, -1, .6).fuse([funnel(i, OR - OD, OD, .6, 1.6), prism(i, OR - OD, 1.59, FACE + .01)])
def cover():
    o = grow(OP, -G); i = grow(o, -OD); a = .6 + G - .05
    s = prism(o, OR - G, 0, a).fuse([funnel(i, OR - OD - G, OD, a, a + OD), prism(i, OR - OD - G, a + OD - .01, FACE)])
    e = [q for q in s.Edges if all(abs(v.Z) < .001 for v in q.Vertexes)]; s = s.makeChamfer(.2, e)
    top, z = i[3], FACE
    hook = p_hz([(top - 1.05, z - .1), (top, z - .1), (top, z + .3), (top + 1.3, z + 1.6), (top + 1.3, z + 2.4), (top - 1.05, z + 2.4)], 20.0, 33.0)     # rigid, goes behind the upper edge
    ribs = [Part.makeCylinder(.6, 1.1, V(x, h, 1.85), V(0, 0, 1)) for x in (i[0] + .6 - G - .1, i[1] - .6 + G + .1) for h in (9.0, 31.0)]       # 4 small ribs press it in
    return s.multiFuse([hook] + ribs).cut([slot(x, 2.2) for x in COVER]).removeSplitter()      # its slots are closed behind (0.8): the plug and its lead don't show

# ------------------------------------------------------------------ U9: router + switch panel
F = 3.0                                                 # floors, as printed: the ports stay at the same height
WO, WM, RT = 2.8, 2.6, 2.8                              # outer walls, middle walls, roofs
rx0, rx1 = -110 + WO, -110 + WO + 105.6; rc = (rx0 + rx1) / 2; ri = F + 31.0
sx0, sx1 = 110 - WO - 100.8, 110 - WO; sc = (sx0 + sx1) / 2; si = F + 26.5; ZS = FACE + IN
ZR, ZE = FACE + ROUTER["d"][1] + .3, ZS + SWITCH["d"][1] + .3                        # where the keepers sit
JACK = (sx1 - .5 - 73.0, F + 12.5)                      # the switch's power socket, from TP-Link's picture
KH, KT, KTOP, KD = 38.7, 6.0, 43.2, 1.5                 # keepers: height of their screws, thickness, top edge, screw heads sunk by
KS_R, KS_S = (rc - 44, rc + 44), (12.0, 101.5)          # screws
L0, L1 = 24.2, 43.5                                     # lane for the power lead, on top of the switch
def boss(x, z1, h0): return p_hz([(h0, z1 - 8.5 - (KTOP - h0)), (KTOP, z1 - 8.5), (KTOP, z1), (h0, z1)], x - 5, x + 5).cut([hz(x, KH, z1 - 7.0, z1 + 1, 4.0), Part.makeCone(2.0, 2.4, .41, V(x, KH, z1 - .4), V(0, 0, 1))])
def panel():
    f = bx(-127, 127, 0, H, 0, FACE)
    f = f.makeFillet(1.0, [e for e in f.Edges if abs(e.Vertexes[0].Z - e.Vertexes[1].Z) > 1])
    f = f.makeChamfer(.6, [e for e in f.Edges if all(abs(v.Z) < .001 for v in e.Vertexes)])
    cuts = [prism((s * 236.525 / 2 - 5, s * 236.525 / 2 + 5, H / 2 - U / 2 + d - 3.5, H / 2 - U / 2 + d + 3.5), 3.499, -1, FACE + 1) for d in (6.35, 38.10) for s in (-1, 1)]
    adds = [f]
    # sleeves: floor, two walls, roof, as long as the device
    adds += [bx(rx0 - WO, rx1 + WM, 0, F, 2.9, ZR), bx(rx0 - WO, rx1 + WM, ri, ri + RT, 2.9, ZR), bx(rx0 - WO, rx0, 0, ri + RT, 2.9, ZR), bx(rx1, rx1 + WM, 0, ri + RT, 2.9, ZR)]
    adds += [bx(sx0 - WM, sx1 + WO, 0, F, 2.9, ZE), p_xz([(5.9, 2.9), (8.6, 2.9), (sx0, 5.1), (sx0, ZE), (sx0 - WM, ZE), (sx0 - WM, 5.0)], 0, si + RT), bx(sx1, sx1 + WO, 0, si + RT, 2.9, ZE)]
    adds.append(bx(rx1, sx0, 0, F, 2.9, ZR))            # floor between the two, open above: air for the router's side vent
    for a, b, h in ((rx0 - WO, rx1 + WM, ri + RT), (sx0 - WM, 17.8, si + RT)): adds.append(p_hz([(h - .1, 2.9), (h + 5, 2.9), (h - .1, 8)], a, b))       # roof to face
    # (the switch's inner wall starts behind the next bar and leans over at 45 degrees: the slot beside it stays open)
    # switch roof: open over the display and the plug, closes behind them at 45 degrees
    XR, VR, VL = 17.8, 23.0, ZS + .2; za = (sx1 + VL + VR - XR) / 2
    adds.append(bx(sx0 - WM, sx1 + WO, si, si + RT, 2.9, ZE).cut(p_xz([(XR, 2), (XR, VR), (XR + za - VR, za), (sx1, VL), (sx1, 2)], si - 1, H + 5)))
    for x, zs in ((L0 - 2.2, VR + L0 - XR), (L1, VR + L1 + 2.2 - XR)):                # ribs beside the lane
        adds.append(p_hz([(si, zs), (si + RT, zs), (41.0, zs + 41.0 - si - RT), (41.0, ZE), (si, ZE)], x, x + 2.2))
    adds += [boss(x, ZR, ri + RT - .1) for x in KS_R] + [boss(x, ZE, si + RT - .1) for x in KS_S]
    # what stops the switch at the front: ramps on both walls and on the floor
    late = [p_xz([(sx1 + .1, ZS - 2.7), (sx1 + .1, ZS), (sx1 - 2.6, ZS)], 17.5, 27.5), p_xz([(sx0 - .1, ZS - 3.1), (sx0 - .1, ZS), (sx0 + 3.0, ZS)], F, 26),
            p_hz([(F - .1, ZS - 2.5), (F - .1, ZS), (F + 2.4, ZS)], 10, 29)]
    late.append(bx(POST[0] - 3.6, POST[0] + 3.6, 36.9, 42.9, 2.9, ZP))                # the holder's post
    cuts += [slot(x) for x in SLOTS if x not in COVER] + [opening()]
    cuts += [prism(WIN, 1.3, -1, FACE + 1), funnel(WIN, 1.3, BEV + .01, -.01, BEV)]
    cuts.append(bx(sx0 - WM - 1, sx1 + WO + 1, -1, 24.5, ZE - 8, ZE + 1))              # room for the network plugs: only the upper part goes on to the keeper
    cuts.append(p_hz([(F - .4, FACE), (F + .1, FACE), (F + .1, 10.0), (F - .4, 9.6)], 43.9, sx1))      # room under the display's board
    cuts += [hz(*POST, FACE + .3, ZP + 1, TAP_D), Part.makeCone(TAP_D / 2, 1.4, .401, V(*POST, ZP - .4), V(0, 0, 1)),
             p_hz([(3.7, ZP - .2), (14.5, ZP - .2), (14.5, ZP + 3.3), (12.0, ZP + 5.8), (6.2, ZP + 5.8), (3.7, ZP + 3.3)], sx1 - .5, sx1 + WO + 1)]
    for z in (62, 98):
        for a in (.8, 10.0): cuts.append(bx(L0 + a, L0 + a + 2.0, si - 1, si + RT + 1, z, z + 4.5))      # zip-tie holes for the lead
    # vents
    for i in range(9): cuts += flat2(rc - 44 + i * 11, 6, 0, F, 12, 86) + flat2(sc - 42 + i * 10.5, 5.5, 0, F, 23, 104)
    for i in range(6): cuts += flat2(rc - 30 + i * 12, 7, ri, ri + RT, 12, 86)
    for x in (53.0, 62.5, 72.0, 81.5): cuts.append(vent_flat(x, 6, si, si + RT, 75, 109))
    cuts += wall2(rx1, rx1 + WM, F + 8, F + 18, 8, 86) + wall2(rx0 - WO, rx0, F + 5, F + 10, 10, 86) + wall2(rx0 - WO, rx0, F + 14, F + 19, 10, 86)
    for x, q in ((sx0 - WM, WM), (sx1, WO)):
        for h in (F + 3, F + 11, F + 19): cuts += wall2(x, x + q, h, h + 5, 25, 108)
    return adds[0].multiFuse(adds[1:] + late).cut(cuts).removeSplitter()

# ------------------------------------------------------------------ keepers: one stiff bar behind each device, 2 screws. Nothing bends
def keeper(x0, x1, h0, z, screws, lane=None):
    s = prism((x0, x1, h0, KTOP), 3.0, z, z + KT); k = [hz(x, KH, z - 1, z + KT + 1, 3.4) for x in screws] + [hz(x, KH, z + KT - KD, z + KT + 1, 6.6) for x in screws]
    if lane: k.append(prism((lane[0], lane[1], 33.0, KTOP + 9), 3.0, z - 1, z + KT + 1))
    s = s.cut(k); e = [q for q in s.Edges if all(abs(v.Z - z - KT) < .001 for v in q.Vertexes) and not (q.Curve.TypeId == "Part::GeomCircle" and abs(q.Curve.Radius - 3.3) < .01)]
    return s.makeChamfer(.6, e).removeSplitter()
def keeper_r(): return keeper(rc - 51, rc + 51, 27.3, ZR, KS_R)
def keeper_s(): return keeper(sc - 50, sc + 50, 25.0, ZE, KS_S, (L0, L1))

def out(shape, name, turn=0):
    assert shape.isValid() and len(shape.Solids) == 1, (name, shape.isValid(), len(shape.Solids))
    p = shape.copy()
    if turn: p.rotate(V(0, 0, 0), V(1, 0, 0), turn)
    m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
    q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox; m.write(os.path.join(OUT, name + ".stl"))      # flat on the bed
    shape.exportStep(os.path.join(OUT, "source", name.split("__")[0] + "_in-rack-position.step"))
    LOG.append("%-46s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, shape.Volume / 1000))
if __name__ in ("__main__", "top_panel_v4"):
    for fn, name in ((panel, "U09_Router-Switch-Display-Panel_v4__x1__PETG"), (holder, "U09_Display-Holder_v4__x1__PETG"), (cover, "U09_Plug-Cover_v4__x1__PETG"),
                     (keeper_r, "U09_Router-Keeper_v4__x1__PETG"), (keeper_s, "U09_Switch-Keeper_v4__x1__PETG")): out(fn(), name)
    open(os.path.join(OUT, "source", "sizes.txt"), "w").write("\n".join(LOG) + "\n"); print("\n".join(LOG))
