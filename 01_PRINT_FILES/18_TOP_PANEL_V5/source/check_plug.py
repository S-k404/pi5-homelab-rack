# Fit check of the switch's power plug and its cable in the top panel v5, on the design models. Prints the result; VERIFICATION_plug.txt is a copy of it.
# The plug is a full block without its taper, so a real one has more room. Sizes as in MEASURE_power-plug.png: A deep, B long, C middle of the tip to the bare cable, D wide.
# The way of the cable from the back of the panel to its adapter, and the wires of the display, are not in it.
# Parts can run side by side: SEC=1 to 5 (all of them if SEC is not set).
# Run:  REPO=<repo> OLED=<Waveshare's .stp> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd <full path>/check_plug.py | grep CHK
import os, math, FreeCAD as App, Part
V = App.Vector; PF = os.path.join(os.environ["REPO"], "01_PRINT_FILES"); SEC = os.environ.get("SEC", "12345"); bad = n = 0
def say(t): print("CHK", t, flush=True)
def rep(ok, t):
    global bad, n; n += 1; bad += (not ok); say(("PASS  " if ok else "FAIL  ") + t)
def rd(*f): s = Part.Shape(); s.read(os.path.join(PF, *f)); return s
def bx(x0, x1, h0, h1, z0, z1): return Part.makeBox(x1 - x0, h1 - h0, z1 - z0, V(x0, h0, z0))
def cz(x, h, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, h, z0))
def vol(a, b):
    if not a.BoundBox.intersect(b.BoundBox): return 0.0
    c = a.common(b); return c.Volume if c.Solids else 0.0
def gap(a, b): return a.distToShape(b)[0]
def v4(k): return rd("16_TOP_PANEL_V4", "source", "U09_%s_v4_in-rack-position.step" % k)
PY, PZ, TX, TH = 355.995, -3.0, 33.7, 15.5           # panel frame to rack frame; the switch's socket
P = rd("18_TOP_PANEL_V5", "source", "U09_Router-Switch-Display-Panel_v5_in-rack-position.step"); HO, CO, KS = v4("Display-Holder"), v4("Plug-Cover"), v4("Switch-Keeper")
TOP = rd("11_TOP_DISPLAY_PANEL_AND_HANDLE", "source", "Frame-Top-Plate_177mm_in-rack-position.step").translated(V(0, -PY, -PZ))
o = Part.Shape(); o.read(os.environ["OLED"]); o.rotate(V(0, 0, 0), V(1, 0, 0), 180); o.translate(V(105.9 - 61.5, 3.0 + 39.5, 3.3 + 3.59)); OL = Part.makeCompound([q for q in o.Solids if q.Volume > .3])
SW = bx(6.65, 106.95, 3, 28, 19, 117)                # switch, 25 high as TP-Link lists it, touching the front stop
SCR = Part.makeCompound([cz(38.3, 39.8, 13.1, 15.1, 5.0)] + [cz(47.4, h, 13.1, 15.1, 5.0) for h in (6.5, 39.0)])
PC, TC = P.common(bx(0, 62, -1, 50, -1, 170)), TOP.common(bx(0, 62, 40, 75, -5, 170))     # only the corner with the plug: enough here, and faster
OPEN = {"panel": PC, "holder": HO, "display": OL, "screws": SCR}; SHUT = dict(OPEN, cover=CO); ALL = dict(SHUT, switch=SW, keeper=KS, plate=TC)
def hits(s, f): return ", ".join("%s %.1f mm3" % (k, vol(s, q)) for k, q in f.items() if vol(s, q) > .05)
def plug(A, B, C, D, lean=0, out=0):
    q = bx(TX - D / 2, TX + D / 2, TH - (B - C), TH + C, 19 - A, 19); q.rotate(V(TX, TH, 0), V(0, 0, 1), lean); return q.translated(V(0, 0, -out))
def leans(*s, top=30): return [a for a in range(0, top + 1) if not hits(plug(*s, lean=a), SHUT)]      # every degree
def span(ok): return "nowhere" if not ok else "at every degree from %d to %d" % (ok[0], ok[-1]) if len(ok) == ok[-1] - ok[0] + 1 else "only at " + ", ".join(map(str, ok))
FREE = list(range(31)); TIP = cz(TX, TH, 19, 28.5, 5.5)
def cable(A, C, lean, top, r, d):                       # up out of the plug, back over the switch, down into the lane on top of it
    a = math.radians(lean); x0, h0 = TX - C * math.sin(a), TH + C * math.cos(a); k = (top - h0) / math.cos(a); z = 19 - A / 2
    if k <= 0: return None
    x1 = x0 - k * math.sin(a); x2 = max(26.6, min(33.4, x1)); pts = [V(x0, h0, z), V(x1, top, z), V(x1, top, z + 21), V(x2, 36.5, z + 44), V(x2, 36.5, 150)]
    e, cur = [], pts[0]
    for i in range(1, 4):
        u, w = (pts[i] - pts[i - 1]).normalize(), (pts[i + 1] - pts[i]).normalize(); t = u.getAngle(w)
        if t < 1e-4: continue
        c = r * math.tan(t / 2); room = (pts[i] - cur).Length, (pts[i + 1] - pts[i]).Length
        if c > room[0] + 1e-6 or c > room[1] + 1e-6: return None          # the bend doesn't fit between its neighbours
        p, q = pts[i] - u * c, pts[i] + w * c; m = pts[i] + (w - u).normalize() * (r / math.cos(t / 2))
        if (p - cur).Length > 1e-3: e.append(Part.makeLine(cur, p))
        e.append(Part.Arc(p, m + (pts[i] - m).normalize() * r, q).toShape()); cur = q
    e.append(Part.makeLine(cur, pts[-1])); ring = Part.Wire([Part.makeCircle(d / 2, V(x0, h0, z), V(-math.sin(a), math.cos(a), 0))])
    s = Part.Wire(e).makePipeShell([ring], True, True); return s if s.isValid() else None
def route(s, d):                                     # the widest bend that touches nothing: radius, lean, highest point, cable
    A, B, C, D = s; ok = [a for a in leans(*s) if a % 5 == 0]
    for r in range(12, 3, -1):
        for top in (41.6, 43.0, 44.5, 46.0):
            for a in ok:
                q = cable(A, C, a, top, r, d)
                if q and not hits(q, ALL): return r, a, top + d / 2, q
    return None
MINE, FULL = (13, 25, 20, 9.5), (16, 24, 17.5, 13); name = lambda s: "%g deep, %g long, %g to the cable, %g wide" % s
def s1():
    say("1. The measured plug: " + name(MINE)); ok = leans(*MINE); rep(ok == FREE, "fits behind the closed front, leaning %s" % span(ok))
    q = plug(*MINE, lean=10); g = [gap(q, k) for k in (CO, PC, HO, OL, SCR)]; rep(min(g) > 0, "leaning 10: %.1f to the cover, %.1f to the panel, %.1f to the display's holder, %.1f to the display, %.1f to the nearest screw head" % tuple(g))
    rep(not any(hits(plug(*MINE, out=k).fuse(TIP.translated(V(0, 0, -k))), OPEN) for k in range(0, 31)), "cover off: goes in from the front with its metal tip, upright"); rep(not any(hits(plug(*MINE, lean=a), OPEN) for a in FREE), "then turns to 30 degrees without touching anything")
    say("Controls, all must cross")
    for t, p in (("4 deeper", (17, 25, 20, 9.5)), ("7 longer upwards", (13, 32, 27, 9.5))): h = hits(plug(*p), SHUT); rep(bool(h), "%s: %s" % (t, h or "nothing"))
def lead(d):
    r = route(MINE, d); rep(bool(r), "%g thick: %s" % (d, "bend radius up to %d to its middle, plug leaning %d, highest point %.1f above the panel, %.1f to the top plate" % (r[0], r[1], r[2] - P.BoundBox.YMax, gap(r[3], TC)) if r else "no way through"))
    rep(bool(r) and max(vol(r[3], TOP.translated(V(0, k, 0))) for k in range(0, 31, 2)) < .05, "  the top plate comes down over it without touching it"); return r
def s2():
    say("2. Its cable, up out of the plug and back over the switch"); lead(3.5); r = lead(4.2)
    h = max(vol(r[3].translated(V(0, 0, -3 * k)), TOP) for k in range(1, 42)); rep(h > .05, "(control) panel pushed in from the front with the top plate already on: the cable hits the plate, %.0f mm3. So the panel goes in first" % h)
def s3(): say("3. Thicker cables"); lead(5.0); lead(6.0)
def s4():
    say("4. The largest plug"); ok = leans(*FULL); r = route(FULL, 4.2); rep(ok == FREE and bool(r), "%s: free leaning %s, cable 4.2 thick: %s" % (name(FULL), span(ok), "bend radius up to %d" % r[0] if r else "no way through"))
def s5():
    say("5. A slim plug, up to 13 deep and 9.5 wide, may be longer")
    for C in (20.5, 21):
        p = (13, C + 5, C, 9.5); ok = leans(*p); t = "%s: free leaning %s" % (name(p), span(ok))
        if C == 20.5: r = route(p, 4.2); rep(ok == FREE and r and r[0] >= 8, t + ", cable 4.2 thick: " + ("bend radius up to %d" % r[0] if r else "no way through"))
        else: say("      too long: " + t); say("      leaning 10 it hits: " + (hits(plug(*p, lean=10), SHUT) or "nothing"))
for k, f in zip("12345", (s1, s2, s3, s4, s5)):
    if k in SEC: f()
say("%d of %d failed" % (bad, n))
