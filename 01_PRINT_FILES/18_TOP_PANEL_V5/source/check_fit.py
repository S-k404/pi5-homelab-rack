# Fit check of the top panel v5 on the design models. Prints the result; VERIFICATION_fit.txt is a copy of it.
# Parts can run side by side: SEC=1, 2, 3 or 4 (all of them if SEC is not set).
# Run:  REPO=<repo> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd <full path>/check_fit.py | grep CHK
import os, FreeCAD as App, Part
V = App.Vector; HERE = os.path.dirname(os.path.abspath(__file__)); R = os.environ["REPO"]; PF = os.path.join(R, "01_PRINT_FILES"); S4 = os.path.join(PF, "16_TOP_PANEL_V4", "source")
SEC = os.environ.get("SEC", "1234"); bad = n = 0
def say(t): print("CHK", t)
def rep(ok, t):
    global bad, n; n += 1; bad += (not ok); say(("PASS  " if ok else "FAIL  ") + t)
def rd(f): s = Part.Shape(); s.read(f); return s
def bx(x0, x1, h0, h1, z0, z1): return Part.makeBox(x1 - x0, h1 - h0, z1 - z0, V(x0, h0, z0))
def cz(x, h, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, h, z0))
def cy(x, z, h0, h1, d): return Part.makeCylinder(d / 2, h1 - h0, V(x, h0, z), V(0, 1, 0))
def vol(a, b):
    if not a.BoundBox.intersect(b.BoundBox): return 0.0
    c = a.common(b); return c.Volume if c.Solids else 0.0
def gap(a, b): return a.distToShape(b)[0]
def at(s, x=0, h=0, z=0): return s.translated(V(x, h, z))
def sweep(s, d, steps, others): return max(vol(at(s, *[q * k for q in d]), o) for k in range(steps + 1) for o in others)
U9, PY, PZ = "U09_", 355.995, -3.0            # panel frame (x, h, z) to rack frame (x, y, z)
P, KR = [rd(os.path.join(HERE, U9 + k + "_v5_in-rack-position.step")) for k in ("Router-Switch-Display-Panel", "Router-Keeper")]
P4, K4, HO, CO, KS = [rd(os.path.join(S4, U9 + k + "_v4_in-rack-position.step")) for k in ("Router-Switch-Display-Panel", "Router-Keeper", "Display-Holder", "Plug-Cover", "Switch-Keeper")]
C, FR, Z = -54.4, 5.2, 3.0                    # middle of the router, floor under it, its front
def router(w, h, ft, dp):                     # round ends, on its feet
    m = FR + ft + h / 2; r = h / 2 - .01; a, b = C - w / 2, C + w / 2
    e = [Part.makeLine(V(a + r, m - r, 0), V(b - r, m - r, 0)), Part.Arc(V(b - r, m - r, 0), V(b, m, 0), V(b - r, m + r, 0)).toShape(), Part.makeLine(V(b - r, m + r, 0), V(a + r, m + r, 0)), Part.Arc(V(a + r, m + r, 0), V(a, m, 0), V(a + r, m - r, 0)).toShape()]
    return at(Part.Face(Part.Wire(Part.__sortEdges__(e))).extrude(V(0, 0, dp)), z=Z)
SIZES = ((104, 26.5, 1.5, 90), (104, 27, 1.4, 90), (105, 28, 2, 91.5)); BIG = router(*SIZES[2])
def s1():
    say("1. The parts, and what is the same as v4")
    rep(all(s.isValid() and len(s.Solids) == 1 for s in (P, KR)), "panel and router keeper are one valid solid each")
    half = bx(7.5, 130, -1, 50, -1, 130); a, b = P4.common(half), P.common(half); d = a.cut(b).Volume + b.cut(a).Volume
    rep(d < .5, "the panel from x 7.5 to its left edge (display, plug, switch) is the same as v4, difference %.3f mm3: v4's checks still count there" % d)
    for t, s in (("display holder", HO), ("plug cover", CO), ("switch keeper", KS)): x, y = vol(s, P), vol(s, P4); rep(abs(x - y) < .01, "%s v4 sits in the panel as before: overlap %.2f mm3, in v4 %.2f%s" % (t, x, y, " (its 4 press ribs)" if x > .1 else ""))
    f = vol(P, bx(-130, 130, -1, 50, -1, 0)); rep(f < .001, "nothing sticks out of the front face: %.4f mm3" % f)
    b, q = P.BoundBox, P4.BoundBox; rep(b.YMax <= q.YMax + .001 and b.YMin >= q.YMin - .001 and b.ZMax <= q.ZMax + .001, "not larger than v4: %.1f x %.1f x %.1f" % (b.XLength, b.YLength, b.ZLength))
def s2():
    say("2. The router, smallest to largest")
    for w, h, ft, dp in SIZES:
        q = router(w, h, ft, dp); a, b = vol(q, P), vol(q, KR)
        rep(a < .05 and b < .05, "%g x %g + %g feet x %g fits: overlap %.2f and %.2f mm3, %.1f before the keeper, %.1f of room above" % (w, h, ft, dp, a, b, gap(q, KR), 35.6 - q.BoundBox.YMax))
        rep(sweep(q, (0, 0, 6), 16, [P]) < .05, "  slides in from behind"); rep(vol(at(q, z=4), KR) > 20, "  the keeper holds it in, %.1f high" % (q.BoundBox.YMax - KR.BoundBox.YMin))
        f = vol(at(q, z=-1), P); rep(f > 20, "  the window's two ends stop it at the front (%.0f mm3 at 1 forward)" % f)
    say("      push on those two ends: about 5 MPa at 50 N (a hard push on a network plug), by hand. PETG takes about 45")
def s3():
    say("3. Keeper, inserts, plugs at the back")
    rep(vol(KR, P) < .01 and gap(KR, P) < .02, "the keeper lies flat on the panel"); rep(sweep(KR, (0, 0, 3), 15, [P]) < .01, "and comes off to the back")
    ZR = 94.8
    for x in (C - 44, C + 44):
        ring = cz(x, 38.7, ZR - 5.5, ZR - .5, 7.6).cut(cz(x, 38.7, ZR - 6, ZR, 4.02)); f = 100 * vol(ring, P) / ring.Volume
        rep(vol(cz(x, 38.7, ZR - 5.5, ZR, 4), P) < .5 and f > 85, "insert at x %.1f: hole free, %.0f %% plastic round it" % (x, f)); rep(vol(cz(x, 38.7, ZR - 3.4, ZR + 4.5, 3), KR) < .01, "  its screw goes through the keeper")
    m = FR + 1.4 + 13.5
    for t, q in (("USB-C plug (12 x 7 x 28)", bx(-95.4, -83.4, m - 3.5, m + 3.5, Z + 91.6, Z + 119.5)), ("network plug (15 x 15 x 45)", bx(-51.9, -36.9, m - 7.5, m + 7.5, Z + 91.6, Z + 136.5))): rep(vol(q, KR) + vol(q, P) + vol(q, C3) < .02 and gap(q, KR) > 0, "%s: %.1f to the keeper, %.1f to back cover C3" % (t, gap(q, KR), gap(q, C3)))
def s4():
    say("4. In the rack")
    A = [P, KR, HO, CO, KS]
    for t, s in (("top plate", TOP), ("back cover C3", C3), ("splitter mount", MO)): rep(vol(P, s) + vol(KR, s) < .05, "%s: overlap 0, gap %.1f to the panel, %.1f to the router keeper" % (t, gap(P, s), gap(KR, s)))
    rep(max(vol(at(P, z=-3 * k), s) + vol(at(KR, z=-3 * k), s) for k in range(42) for s in (TOP, MO)) < .05, "goes in from the front under the top plate, past the splitter mount")
    rep(sweep(BIG, (0, 0, 6), 24, [P, TOP, MO]) < .05, "in the rack, without cover C3 and the keeper: the router comes out of the back")
    rep(max(vol(at(s, h=.5 * k), q) for k in range(41) for s in (TOP, SC) for q in A) < .05, "top plate with the Echo Dot mount's screws goes down onto it, %.1f to the nearest screw head" % min(gap(SC, q) for q in (P, KR)))
    say("Controls, all must cross")
    for t, x in (("panel 2 too high into the top plate", vol(at(P, h=2), TOP)), ("router pulled back 5 into the keeper", vol(at(BIG, z=5), KR)), ("router 2 to the right into the wall", vol(at(BIG, x=-2), P)), ("v4's router keeper with v5: in the way of the network plug", vol(bx(-51.9, -36.9, 12.6, 27.6, Z + 91.6, Z + 136.5), K4))): rep(x > 1, "%s: %.0f mm3" % (t, x))
if "3" in SEC or "4" in SEC:
    C3 = rd(os.path.join(R, "04_DESIGN_SOURCE", "11_Standard_10in_2U_panels_Dec", "STEP_for_Onshape", "C3_Back-Cover-Upper_U07-09.step")); C3.rotate(V(0, 0, 0), V(0, 1, 0), 180); C3.translate(V(140, 266.9 - PY, 177.4 - PZ))
if "4" in SEC:
    TOP = at(rd(os.path.join(PF, "11_TOP_DISPLAY_PANEL_AND_HANDLE", "source", "Frame-Top-Plate_177mm_in-rack-position.step")), h=-PY, z=-PZ); MO = at(rd(os.path.join(PF, "13_POE_SPLITTER_MOUNT", "source", "U07-08_PoE-Splitter-Mount_v2_in-rack-position.step")), h=-PY, z=-PZ)
    SC = Part.makeCompound([cy(-74.45 + x, 133.5 + z - PZ, 417.85 - PY, 420.05 - PY, 7) for x in (-21, 21) for z in (-27.5, 27.5)])     # washers and screw heads under the plate
for k, f in zip("1234", (s1, s2, s3, s4)):
    if k in SEC: f()
say("%d of %d failed" % (bad, n))
