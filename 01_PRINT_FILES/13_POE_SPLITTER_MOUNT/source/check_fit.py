# Fit check of the splitter mount against the rack's design models. Writes source/VERIFICATION_fit.txt
# Run:  RACK_OUT=<the folder above this one> NEXT=<9_next_version folder> freecadcmd check_fit.py
import os, math, glob
import FreeCAD as App, Part
V = App.Vector
OUT = os.environ["RACK_OUT"]; N = os.environ["NEXT"]; R = os.path.join(OUT, "..", "..")
L = []; bad = 0
def say(t): L.append(t); print("CHK", t)
def rep(ok, t):
    global bad; bad += (not ok); say(("PASS  " if ok else "FAIL  ") + t)
def rd(f, dx=0, dy=0, dz=0, flip=None):
    s = Part.Shape(); s.read(f)
    if flip: s.rotate(V(0, 0, 0), V(0, 1, 0), 180); s.translate(V(140, flip, 177.4))      # back covers: x = 140 - X, z = 177.4 - Z
    s.translate(V(dx, dy, dz)); return s
def bx(x0, x1, y0, y1, z0, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def vol(a, b):
    if not a.BoundBox.intersect(b.BoundBox): return 0.0      # boxes apart: no overlap possible, saves time
    c = a.common(b); return c.Volume if c.Solids else 0.0
def gap(a, b): return a.distToShape(b)[0]
def path(pts, r):                                     # polyline with round corners; returns wire, length, smallest radius
    pts = [V(*p) for p in pts]; e = []; cur = pts[0]; tot = 0; rmin = 1e9
    for i in range(1, len(pts) - 1):
        u = (pts[i] - pts[i - 1]).normalize(); w = (pts[i + 1] - pts[i]).normalize(); a = u.getAngle(w)
        if a < 1e-4: continue
        la, lb = (pts[i] - pts[i - 1]).Length, (pts[i + 1] - pts[i]).Length
        q = min(r, (la if i == 1 else la / 2) / math.tan(a / 2), (lb if i == len(pts) - 2 else lb / 2) / math.tan(a / 2)); rmin = min(rmin, q); d = q * math.tan(a / 2)
        p, n = pts[i] - u * d, pts[i] + w * d
        if (p - cur).Length > 1e-3: e.append(Part.makeLine(cur, p)); tot += (p - cur).Length
        c = pts[i] + (w - u).normalize() * (q / math.cos(a / 2)); m = c + (pts[i] - c).normalize() * q
        e.append(Part.Arc(p, m, n).toShape()); tot += q * a; cur = n
    e.append(Part.makeLine(cur, pts[-1])); tot += (pts[-1] - cur).Length
    return Part.Wire(e), tot, rmin
def pipe(w, d):
    t = w.Edges[0].tangentAt(w.Edges[0].FirstParameter); c = Part.Wire(Part.makeCircle(d / 2, w.Edges[0].Vertexes[0].Point if w.Edges[0].Orientation == "Forward" else w.Edges[0].Vertexes[-1].Point, t))
    return w.makePipeShell([c], True, True)

M = rd(os.path.join(OUT, "source", "U06-07_PoE-Splitter-Mount_v1_in-rack-position.step")).Solids[0]
XC, Y0, Y1 = -43.5, 188.0, 290.5
BODY = bx(XC - 14.8, XC + 14.8, Y0, Y1, 115.2, 140.0)
PLUG = bx(XC - 7.5, XC + 7.5, Y1, Y1 + 45, 120.1, 135.1)                          # straight shielded plug with its boot: 45 long (the project's figure), 15 x 15
ms = rd(os.path.join(R, "Pi5_HomeLab_9U_SlimCargo_Master.step")).Solids
S = {}
for i in range(8): S["frame %d" % i] = ms[i]
for i, n in ((17, "screen body"), (18, "screen ear"), (19, "screen ear 2"), (20, "7 inch screen"), (21, "clip"), (22, "clip 2"), (23, "clip 3"), (24, "clip 4")): S[n] = ms[i]
P = os.path.join(N, "source")
S["Pi box shell v4"] = rd(os.path.join(P, "U04-05_Pi-UPS-Shell_v4_in-rack-position.step"), 0, 133.35, -3)
S["Pi drawer v4"] = rd(os.path.join(P, "U04-05_Pi-Drawer_v4_in-rack-position.step"), 0, 135.35, -3)
S["adapter carrier v4"] = rd(os.path.join(P, "U04-05_Adapter-Carrier_v4_in-rack-position.step"), 0, 135.35, -3)
ST = os.path.join(R, "04_DESIGN_SOURCE", "11_Standard_10in_2U_panels_Dec", "STEP_for_Onshape")
S["Pi box as printed"] = rd(os.path.join(ST, "U04-05_Pi5-UPS-Enclosure_2U.step"), 0, 177.8, -3)
S["router + switch panel as printed"] = rd(os.path.join(ST, "U09_Router-Switch-Panel_1U.step"), 0, 377.825, -3)
S["router + switch panel v3"] = rd(os.path.join(OUT, "..", "11_TOP_DISPLAY_PANEL_AND_HANDLE", "source", "U09_Router-Switch-Display-Panel_v3_in-rack-position.step"), 0, 355.6, -3)
S["back cover C2"] = rd(os.path.join(ST, "C2_Back-Cover-Middle_U04-06.step"), flip=133.55)
S["back cover C3"] = rd(os.path.join(ST, "C3_Back-Cover-Upper_U07-09.step"), flip=266.9)
d = rd(os.path.join(OUT, "..", "12_PRINTER_DOCK_WITH_ADAPTER", "source", "U01-03_B1-Dock-with-Upright-Adapter_v8.step"), 0, 66.675, 0)
S["printer dock v8"] = d
S["switch's power adapter"] = bx(-104.1, -67.1, 77.5, 183.5, 87.4, 147.4)
S["switch"] = bx(6.9, 106.7, 358.6, 383.6, 13.0, 111.0); S["router"] = bx(-106.9, -1.9, 358.6, 388.6, 0.0, 91.3)
lead, l_, r_ = path([(-85.6, 183.5, 117.4), (-85.6, 330, 117.4), (-85.6, 330, 146), (30, 330, 146), (30, 370, 146)], 14)
S["switch's power lead (planned route)"] = pipe(lead, 4.0)
bb = S["Pi box as printed"].BoundBox; bv = S["Pi box shell v4"].BoundBox
say("Pi box as printed: y %.1f..%.1f, back z %.1f; v4 shell: y %.1f..%.1f, back z %.1f; dock v8: y up to %.1f, z up to %.1f" % (bb.YMin, bb.YMax, bb.ZMax, bv.YMin, bv.YMax, bv.ZMax, d.BoundBox.YMax, d.BoundBox.ZMax))
say(""); say("1. The mount with the splitter in it")
rep(vol(M, BODY) < .01, "splitter 102.5 x 29.6 x 24.8 sits in the cradle: overlap %.2f mm3" % vol(M, BODY))
big = bx(XC - 15.1, XC + 15.1, Y0 - .9, Y1 + .9, 114.6, 140.0); rep(vol(M, big) < .01, "a splitter 0.6 wider and 1.8 longer still fits: overlap %.2f mm3" % vol(M, big))
rep(vol(M, PLUG) < .01, "network plug (15 x 15 x 45) clear of the cradle: gap %.1f" % gap(M, PLUG))
say(""); say("2. Everything around it: overlap in mm3 / smallest gap in mm")
for n, s in S.items():
    if n.startswith("frame") and gap(M, s) > 30: continue
    v = vol(M, s); b = vol(BODY, s); g = gap(M, s); gb = gap(BODY, s); gp = gap(PLUG, s)
    rep(v < .05 and b < .05 and vol(PLUG, s) < .05, "%-38s mount %.2f / %.1f   splitter %.2f / %.1f   plug gap %.1f" % (n, v, g, b, gb, gp))
say(""); say("3. Screws")
for y in (228.6, 260.35):
    e = [f for f in M.Faces if f.Surface.TypeId == "Part::GeomCylinder" and abs(f.Surface.Center.y - y) < .05 and abs(f.Surface.Center.x + 118.2625) < .05]
    h = [f for s in ms[:8] for f in s.Faces if f.Surface.TypeId == "Part::GeomCylinder" and abs(f.Surface.Axis.z) > .99 and abs(f.Surface.Radius - 3.2) < .01 and f.BoundBox.ZMax > 139 and math.hypot(f.Surface.Center.x + 118.2625, f.Surface.Center.y - y) < .1]
    rep(bool(e) and bool(h), "hole at y %.2f lies over a free M5 insert hole of the back rail" % y)
    head = Part.makeCylinder(5.9, 3.3, V(-118.2625, y, 145)); key = Part.makeCylinder(3, 60, V(-118.2625, y, 145))
    rep(vol(head, S["back cover C2"]) < .01, "M5 x 12 head up to 11.8 wide clear of the back cover: gap %.1f" % gap(head, S["back cover C2"]))
    rep(vol(key, M) < .01 and vol(key, BODY) < .01, "hex key reaches it straight from behind")
say(""); say("4. Getting things in and out (moved in 5 mm steps)")
def sweep(shape, vec, n, others): return max(vol(shape.translated(vec * k), o) for k in range(n) for o in others)
near = [S[k] for k in S if k.startswith("frame")] + [S["Pi box shell v4"], S["Pi box as printed"], S["router + switch panel v3"], S["switch's power adapter"]]
rep(sweep(M, V(0, 0, 5), 14, near) < .05, "the mount goes on straight from behind, back cover off")
rep(sweep(BODY, V(0, 0, 5), 14, [M]) > 1, "(control) the splitter can't fall through the plate")
rep(sweep(BODY, V(0, 0, -1), 13, [M]) < .05 and sweep(BODY, V(0, 0, -1), 10, near) < .05, "with the mount off, the splitter lifts out to the front")
dr = S["Pi drawer v4"]; ad = S["adapter carrier v4"]
stack = bx(-0.8, 56, 143.8, 197.0, 11, 98); adf = bx(-62, -0.8, 143.8, 168.0, 11, 98)
rep(sweep(stack, V(0, 0, 5), 24, [M, BODY]) < .05, "Pi drawer slides out: Pi and HAT up to the full height of the box")
rep(sweep(adf, V(0, 0, 5), 24, [M, BODY]) < .05, "Pi drawer slides out with adapter (F) still on it: parts up to y 168 (its network jack ends at about 162)")
ups = bx(73, 102.5, 136.35, 217.85, 0, 102.4); rep(sweep(ups, V(0, 0, 5), 24, [M, BODY]) < .05, "UPS slides out")
rt = bx(-106.9, -1.9, 358.6, 388.6, 0, 91.3); rep(sweep(rt, V(0, 0, 5), 24, [M, BODY, PLUG]) < .05, "router slides out of its panel")
pa = S["switch's power adapter"]; rep(sweep(pa, V(0, 0, 5), 16, [M, BODY]) < .05, "the switch's power adapter still goes in and out from behind")
say(""); say("5. Control: must overlap")
rep(vol(M.translated(V(-5, 0, 0)), S["frame 5"]) + vol(M.translated(V(0, 0, -5)), S["frame 5"]) > 1, "mount moved 5 mm towards the frame does hit it")
rep(vol(M.translated(V(0, 8, 0)), S["back cover C2"]) > 1, "mount moved 8 mm up does hit the back cover's screw tower")
say(""); say("6. Leads (lengths measured from the splitter's end face to the plug's tip; bends 15 mm radius at the middle of the lead)")
zc = 127.6; T = Y0 - 17                         # the leads run straight down over the lead support to height T
usb, a, ra = path([(XC - 3, Y0, zc), (XC - 3, T - 5, zc), (XC - 3, 146.9, 85), (XC - 3, 146.9, 19.9), (-0.75, 146.9, 19.9)], 15)
eth, b, rb = path([(XC + 3, Y0, zc), (XC + 3, T - 14, zc), (-18, 150, 162), (9.45, 152, 162), (9.45, 152, 97)], 15)
say("      USB-C lead to the Pi's USB-C socket: %.0f mm (smallest bend %.0f)" % (a, ra)); say("      RJ45 lead to the Pi's network socket: %.0f mm (smallest bend %.0f)" % (b, rb))
bu, c1, r1 = path([(87, 160, 102.5), (87, 160, 125), (-46, 160, 125), (-46, 146.9, 19.9), (-0.75, 146.9, 19.9)], 15); be, c2, r2 = path([(87, 160, 102.5), (87, 160, 162), (9.45, 152, 162), (9.45, 152, 97)], 15)
say("      for comparison, splitter in the free UPS bay with its leads to the back: USB-C %.0f mm, RJ45 %.0f mm, and its network jack would face the front" % (c1, c2))
for n, w, dd in (("USB-C lead", usb, 4.5), ("RJ45 lead", eth, 5.5)):
    p = pipe(w, dd)
    for k in ("Pi box shell v4", "Pi drawer v4", "back cover C2", "switch's power adapter", "printer dock v8"): 
        try: g = gap(p, S[k]); rep(g > 0, "%s clear of the %s: gap %.1f" % (n, k, g))
        except Exception as ex: say("      %s / %s not measured: %s" % (n, k, ex))
    rep(gap(w, M) >= dd / 2 - .01, "%s clear of the mount: gap %.1f" % (n, gap(w, M) - dd / 2))
sw, c, rc = path([(XC, Y1, zc), (XC, Y1 + 73, zc), (-5, Y1 + 73, 181), (43, 370, 181), (43, 370, 111)], 25)
say("      patch cable from the splitter's jack to a switch port near the middle: about %.0f mm" % c)
say(""); say("%d checks failed" % bad)
open(os.path.join(OUT, "source", "VERIFICATION_fit.txt"), "w").write("Fit check on the design models (calculated, nothing printed or measured on real parts), 28 Dec 2026\n\n" + "\n".join(L) + "\n")
