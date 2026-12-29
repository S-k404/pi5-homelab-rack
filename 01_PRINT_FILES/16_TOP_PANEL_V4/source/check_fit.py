# Fit check of the top panel v4 on the design models. Writes source/VERIFICATION_fit.txt
# Parts can run side by side: SEC=12, SEC=3, SEC=45, SEC=6, SEC=7, SEC=89 (all of them if SEC is not set). Each writes source/fit_<SEC>.txt.
# Run:  RACK_OUT=<the folder above this one> REPO=<repo> OLED=<Waveshare's .stp> freecadcmd check_fit.py
import os, math, time
import FreeCAD as App, Part
V = App.Vector; OUT, R = os.environ["RACK_OUT"], os.environ["REPO"]; SRC = os.path.join(OUT, "source")
L = []; bad = 0
def say(t): L.append(t); print("CHK", t)
def rep(ok, t):
    global bad; bad += (not ok); say(("PASS  " if ok else "FAIL  ") + t)
def bx(x0, x1, y0, y1, z0, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def cz(x, y, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0), V(0, 0, 1))
def vol(a, b):
    if not a.BoundBox.intersect(b.BoundBox): return 0.0
    c = a.common(b); return c.Volume if c.Solids else 0.0
def gap(a, b): return a.distToShape(b)[0]
def rd(f, d=(0, 0, 0), flip=None):
    s = Part.Shape(); s.read(f)
    if flip is not None: s.rotate(V(0, 0, 0), V(0, 1, 0), 180); s.translate(V(140, flip, 177.4))      # back covers
    s.translate(V(*d)); return s
PY, PZ = 355.995, -3.0                       # panel frame (x, h, z) to rack frame (x, y, z)
def loc(s): return s.translated(V(0, PY, PZ))
def mine(n): return rd(os.path.join(SRC, n + "_v4_in-rack-position.step"), (0, PY, PZ)).Solids[0]
P, HO, CO, KR, KS = [mine(n) for n in ("U09_Router-Switch-Display-Panel", "U09_Display-Holder", "U09_Plug-Cover", "U09_Router-Keeper", "U09_Switch-Keeper")]
o = Part.Shape(); o.read(os.environ["OLED"]); o.rotate(V(0, 0, 0), V(1, 0, 0), 180); o.translate(V(105.9 - 61.5, 3.0 + 39.5, 3.3 + 3.59)); OL = sorted((q for q in loc(o).Solids if q.Volume > .3), key=lambda q: -q.Volume)      # without the solder joints
ST = os.path.join(R, "04_DESIGN_SOURCE", "11_Standard_10in_2U_panels_Dec", "STEP_for_Onshape"); T11 = os.path.join(R, "01_PRINT_FILES", "11_TOP_DISPLAY_PANEL_AND_HANDLE", "source")
ms = rd(os.path.join(R, "Pi5_HomeLab_9U_SlimCargo_Master.step")).Solids
E = {"frame %d" % i: ms[i] for i in range(8)}
for i, n in ((17, "screen body"), (18, "screen ear"), (19, "screen ear 2"), (20, "7 inch screen")): E[n] = ms[i]
E["top plate 177"] = rd(os.path.join(T11, "Frame-Top-Plate_177mm_in-rack-position.step"))
E["back cover C3"] = rd(os.path.join(ST, "C3_Back-Cover-Upper_U07-09.step"), flip=266.9)
E["PoE splitter mount v2"] = rd(os.path.join(R, "01_PRINT_FILES", "13_POE_SPLITTER_MOUNT", "source", "U07-08_PoE-Splitter-Mount_v2_in-rack-position.step"))
E["PoE splitter"] = bx(-68, 34.5, 303.5, 328.3, 93.2, 122.8)
FR = [E["frame %d" % i] for i in range(8)]; TOP, C3, MO = E["top plate 177"], E["back cover C3"], E["PoE splitter mount v2"]
RB = loc(bx(-106.9, -1.9, 3, 33, 3, 94.5)); RS = loc(bx(-106.4, -2.4, 3, 31, 3, 93.0))              # router, largest and smallest
SB = loc(bx(6.65, 106.95, 3, 29, 19, 117.8)); SM = loc(bx(6.9, 106.7, 3, 28, 19, 116.5))           # switch, largest and smallest
ZR, ZE = 94.8 + PZ, 118.1 + PZ
PF = P.common(bx(8, 115, 340, 410, -10, 25)); PC = P.common(bx(8, 46, 340, 410, -10, 25))      # front corner and plug opening of the panel: enough for the moves there, and faster
def sweep(s, d, n, others): return max(vol(s.translated(V(*d) * k), q) for k in range(n) for q in others)

sc = [cz(38.3, PY + 39.8, PZ + 13.1, PZ + 15.1, 5.0)] + [cz(x, PY + h, PZ + 13.1, PZ + 15.1, 5.0) for x in (47.4, 102.9) for h in (6.5, 39.0)]
def plug(a, dz=0.0):
    q = bx(33.7 - 6.5, 33.7 + 6.5, 15.5 - 6.5, 15.5 + 17.5, 3, 19); q.rotate(V(33.7, 15.5, 0), V(0, 0, 1), a); return loc(q.translated(V(0, 0, dz)))
def path(pts, r):                            # polyline with round corners
    pts = [V(*p) for p in pts]; e = []; cur = pts[0]; rmin = 1e9
    for i in range(1, len(pts) - 1):
        u = (pts[i] - pts[i - 1]).normalize(); w = (pts[i + 1] - pts[i]).normalize(); a = u.getAngle(w)
        if a < 1e-4: continue
        la, lb = (pts[i] - pts[i - 1]).Length, (pts[i + 1] - pts[i]).Length
        q = min(r, (la if i == 1 else la / 2) / math.tan(a / 2), (lb if i == len(pts) - 2 else lb / 2) / math.tan(a / 2)); rmin = min(rmin, q); d = q * math.tan(a / 2); p, n = pts[i] - u * d, pts[i] + w * d
        if (p - cur).Length > 1e-3: e.append(Part.makeLine(cur, p))
        c = pts[i] + (w - u).normalize() * (q / math.cos(a / 2)); e.append(Part.Arc(p, c + (pts[i] - c).normalize() * q, n).toShape()); cur = n
    e.append(Part.makeLine(cur, pts[-1])); return Part.Wire(e), rmin

def s1():
    say("1. The devices in the panel")
    for n, big, small, k, lip, roof in (("router", RB, RS, KR, 27.3, 34.0), ("switch", SB, SM, KS, 25.0, 29.5)):
        rep(vol(big, P) < .01 and vol(big, k) < .01, "largest %s fits with its keeper on: overlap %.2f mm3, %.1f before the keeper" % (n, vol(big, P), gap(big, k)))
        rep(sweep(big, (0, 0, 4), 32, [P]) < .01, "%s slides in from behind with the keeper off" % n)
        rep(vol(small.translated(V(0, 0, 6)), k) > 50, "keeper on: even the smallest %s can't slide out, it is caught %.1f high" % (n, small.BoundBox.YMax - PY - lip))
        rep(vol(big.translated(V(0, 0, -1)), P) > 1, "(control) pushed 1 forward the %s hits the front stop" % n)
        say("      play front to back: %.1f to %.1f; play upwards: %.1f to %.1f" % (gap(big, k), gap(small, k), roof + PY - big.BoundBox.YMax, roof + PY - small.BoundBox.YMax))
def s2():
    say("2. Keepers")
    for x, z, k in ((-98.4, ZR, KR), (-10.4, ZR, KR), (12.0, ZE, KS), (101.5, ZE, KS)):
        y = PY + 38.7
        rep(vol(cz(x, y, z - 5.5, z, 4.0), P) < .5 and vol(cz(x, y, z - 5.5, z, 7.6), P) > 100, "insert M3 at x %.1f: hole 4.0 x 7 deep, open to the back, %.0f %% plastic in the ring round it" % (x, 100 * vol(cz(x, y, z - 5.5, z - .5, 7.6).cut(cz(x, y, z - 6, z, 4.02)), P) / (math.pi / 4 * (7.6 ** 2 - 4.02 ** 2) * 5)))
        hd = cz(x, y, z + 4.5, z + 6.4, 5.7); key = cz(x, y, z + 6.4, z + 80, 4.0)
        rep(vol(cz(x, y, z - 3.4, z + 4.5, 3.0), k) < .01 and vol(hd, k) < .01 and vol(key, P) + vol(key, TOP) < .01, "  M3 x 8 goes through the keeper, 3.5 into the insert; hex key straight from behind; head to back cover C3: %.1f" % gap(hd, C3))
    rep(vol(KR, P) < .01 and vol(KS, P) < .01 and gap(KR, P) < .02 and gap(KS, P) < .02, "both keepers lie flat on the panel: overlap 0, gap 0")
def s3():
    say("3. Display, turned upside down (Waveshare's own 3D model)")
    for n, s in (("panel", PF), ("plug cover", CO)): rep(sum(vol(q, s) for q in OL) < .01, "display to the %s: overlap 0, gap %.2f" % (n, min(gap(q, s) for q in OL)))
    v = sum(vol(q, HO) for q in OL); rep(v < .05, "display to its holder: overlap %.2f mm3 (its 4 posts stand on it)" % v); rep(vol(HO, P) < .01, "holder in the panel: overlap 0")
    g = max(OL, key=lambda q: q.Volume).BoundBox; say("      glass x %.1f..%.1f, h %.1f..%.1f, %.2f behind the back of the face" % (g.XMin, g.XMax, g.YMin - PY, g.YMax - PY, g.ZMin))
    ray = loc(bx(47.64, 102.66, 6.33, 33.82, -1, 3.2)); rep(vol(ray, P) < .01 and vol(ray, CO) < .01, "nothing covers the lit area")
    rib = loc(bx(66.5, 83.8, 42.4, 43.7, 3.3, 9.5)); rep(vol(rib, P) < .01 and gap(rib, TOP) > 0, "its ribbon, now at the top: 1.2 of room above the board, then %.2f to the top plate" % gap(rib, TOP))
    asm = OL + [HO]
    rep(max(vol(q.translated(V(-2.3, 2 * k, 0)), PF) for q in asm for k in range(23)) < .01, "display on its holder goes straight down from above, 2.3 beside its place")
    rep(max(vol(q.translated(V(-.46 * k, 0, 0)), PF) for q in asm for k in range(6)) < .01, "then it slides 2.3 to the left into the slot"); rep(vol(HO.translated(V(0, 3, 0)), P) > .5, "(control) in place it can't be lifted out")
    drv = cz(38.3, PY + 39.8, PZ + 15.1, PZ + 170, 4.0); rep(vol(drv, P) < .01 and vol(drv, KS) < .01, "a screwdriver 4 thick reaches the holder's screw straight from behind")
    rep(all(vol(q, P) < .01 for q in sc) and min(gap(q, SB) for q in sc) > .5, "screw heads: %.1f to the switch" % min(gap(q, SB) for q in sc))
def s45():
    say("4. The power plug: 13 wide, 16 deep, 24 long, turned up and leaning to the right")
    ok = []
    for a in (0, 5, 10, 15, 18, 20, 25, 30):
        q = plug(a); w = {"panel": vol(q, P), "cover": vol(q, CO), "holder": vol(q, HO), "display": sum(vol(z, q) for z in OL), "screws": sum(vol(z, q) for z in sc)}; t = [n for n in w if w[n] > .05]
        say("      leaning %2d degrees: %s" % (a, "free" if not t else "hits " + ", ".join("%s %.1f mm3" % (n, w[n]) for n in t))); ok += [a] if not t else []
    rep(len(ok) >= 3, "the largest plug fits behind the closed front, leaning %s degrees" % ok)
    A = 15 if 15 in ok or not ok else ok[len(ok) // 2]; bar = loc(cz(33.7, 15.5, 19, 28.5, 5.5)); say("      used below: %d degrees" % A)
    rep(max(vol(plug(0, -2 * k), P) for k in range(15)) < .05 and max(vol(bar.translated(V(0, 0, -2 * k)), P) for k in range(15)) < .05, "cover off: the plug goes in from the front, upright, straight through the opening")
    rep(max(vol(plug(a), P) + vol(plug(a), HO) + sum(vol(q, plug(a)) for q in OL) for a in range(0, A + 1, 3)) < .05, "then it turns to %d degrees without touching anything" % A)
    rep(vol(plug(A, -.5), CO) > .1, "(control) a plug 0.5 deeper touches the cover")
    say("")
    say("5. Its lead, 4.2 thick, all the way behind the front")
    ca, sa = math.cos(math.radians(A)), math.sin(math.radians(A)); tip = (33.7 - 17.5 * sa, 15.5 + 17.5 * ca)
    hh = 41.6; k = (hh - tip[1]) / ca; w, rm = path([(tip[0], tip[1], 11), (tip[0] - k * sa, hh, 11), (tip[0] - k * sa, hh, 32), (30, 36.5, 52), (30, 36.5, 124), (30, 36.5, 150)], 9)
    LD = loc(w.makePipeShell([Part.Wire(Part.makeCircle(2.1, V(tip[0], tip[1], 11), V(-sa, ca, 0)))], True, True))
    for n, s in (("panel", P), ("cover", CO), ("holder", HO), ("holder's screw", sc[0]), ("switch keeper", KS), ("top plate", TOP), ("switch", SB)): rep(vol(LD, s) < .05, "lead to the %s: %.1f" % (n, gap(LD, s)))
    say("      tightest bend: radius %.0f, to the middle of the lead" % rm)
    rep(LD.BoundBox.ZMin >= 0 and plug(A).BoundBox.ZMin >= PZ + 3 - .01, "nothing in front of the panel: the plug starts %.1f and the lead %.1f behind the front face" % (plug(A).BoundBox.ZMin - PZ, LD.BoundBox.ZMin - PZ))
    see = loc(bx(19.0, 36.0, 4.2, 35.9, 2.3, 2.9)); open_ = see.cut(CO).Volume; rep(open_ < .01, "the cover's slots are closed behind: open area %.2f mm2" % (open_ / .6))
def s6():
    say("6. The plug cover")
    v = vol(CO, P); rep(0 < v < 3, "it touches only with its 4 small press ribs: overlap %.2f mm3" % v)
    rep(abs(CO.BoundBox.ZMin - P.BoundBox.ZMin) < .01, "its front is level with the panel's")
    rep(vol(CO.translated(V(0, 0, 1)), P) > 5, "(control) it can't be pushed through to the inside"); rep(vol(CO.translated(V(0, 0, -2.0)), P) > .5, "(control) its hook holds the upper edge")
    def tilt(a, dy, dz): s = CO.copy(); s.rotate(V(29, PY + 36.6, PZ + 3), V(1, 0, 0), a); return s.translated(V(0, dy, dz))
    for a in (4, 8, 12, 16, 20, 25):      # lower edge towards you
        b = min((vol(tilt(a, dy, dz), PC), dy, dz) for dy in (-2.4, -2, -1.6, -1.2, -.8, -.4, 0) for dz in (-2, -1.5, -1, -.5, 0, .5))
        rep(b[0] < .3, "swinging in, top edge first, at %d degrees: smallest overlap %.2f mm3 (%.1f lower, %.1f to the front)" % (a, b[0], -b[1], -b[2]))
def s7():
    say("7. Everything around it: overlap in mm3 / smallest gap")
    for n, s in E.items():
        if min(gap(P, s), gap(KR, s), gap(KS, s)) > 30: continue
        vs = [vol(q, s) for q in (P, KR, KS)]; rep(max(vs) < .05, "%-22s panel %.2f / %.1f   router keeper %.1f   switch keeper %.1f" % (n, vs[0], gap(P, s), gap(KR, s), gap(KS, s)))
    rep(sweep(P, (0, 0, -5), 28, FR + [TOP, E["screen body"]]) < .05, "the panel slides into the rack from the front")
    rep(max(sweep(q, (0, 0, -5), 28, FR + [TOP, E["screen body"], MO, E["PoE splitter"]]) for q in (KR, KS)) < .05, "and with both keepers on")
def s8():
    say("8. Network and power plugs at the back")
    RY = PY + 17
    for n, q in (("router USB-C plug (12 x 7 x 28)", bx(-95.4, -83.4, RY - 3.5, RY + 3.5, 91.6, 119.5)), ("router network plug (15 x 15 x 45)", bx(-51.9, -36.9, RY - 7.5, RY + 7.5, 91.6, 136.5))): rep(vol(q, KR) < .01 and vol(q, P) < .01 and gap(q, KR) > 0, "%s: %.1f to the keeper, %.1f to back cover C3" % (n, gap(q, KR), gap(q, C3)))
    for p, x in ((1, 20.6), (2, 36.3), (3, 52.0), (4, 67.8), (5, 83.8), (1, 13.0), (4, 70.0)):      # from TP-Link's picture; the last two: places assumed in earlier checks
        q = bx(x - 7.5, x + 7.5, PY + 1.4, PY + 23.4, 114.9, 146.8); rep(gap(q, KS) > 0 and vol(q, C3) < .01 and vol(q, P) < .01, "switch port %d at x %.1f, 90 degree plug (15 x 22 x 32): %.1f to the keeper, %.1f to back cover C3" % (p, x, gap(q, KS), gap(q, C3)))
    for p, x in ((1, 13.0), (1, 20.6), (5, 83.8)): rep(vol(loc(bx(x - 7.5, x + 7.5, 1.4, 23.4, 116.6, 140)), P) < .01, "  the same in the smallest switch, port %d" % p)
    w4, r4 = path([(34.5, 316.9, 108), (100.5, 316.9, 108), (100.5, 272, 116), (70, 272, 141), (70, 357, 139)], 13); c4 = w4.makePipeShell([Part.Wire(Part.makeCircle(3, V(34.5, 316.9, 108), V(1, 0, 0)))], True, True)
    rep(max(vol(c4, s) for s in (P, C3, MO)) < .05, "splitter's cable from port 4, now 3 further back: %.1f to the panel, %.1f to back cover C3, %.1f to the splitter mount" % (gap(c4, P), gap(c4, C3), gap(c4, MO)))
def s9():
    say("9. Strength of the keepers (calculated, solid PETG; it gives way at about 45 MPa)")
    for n, m, span, h in (("router keeper", .25, 88.0, 15.9), ("switch keeper, at the lane", .35, 89.5, 8.0)):
        for gs in (3, 30):
            f = m * 9.81 * gs; s = f * span / 8 / (h * 6.0 ** 2 / 6); say("      %-27s device %.2f kg (my estimate) thrown back at %2d times its weight: %3.0f N, %.1f MPa" % (n, m, gs, f, s))
        rep(s < 30, "%s: below its limit even at 30 times" % n)
    say("      The v3 clips: 13 to 16 MPa every time they click in, pulling the printed layers apart (those hold about 25 to 30, assumed). The keepers don't bend to go on.")

SEC = os.environ.get("SEC", "123456789")
RUN = {"1": s1, "2": s2, "3": s3, "4": s45, "6": s6, "7": s7, "8": s8, "9": s9}
for c in SEC:
    if c in RUN: t0 = time.time(); RUN[c](); say(""); print("CHK   (%s: %.0f s)" % (c, time.time() - t0))
print("CHK %d checks failed" % bad)
open(os.path.join(SRC, "fit_%s.txt" % SEC), "w").write("\n".join(L) + "\n")
