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

M = rd(os.path.join(OUT, "source", "U07-08_PoE-Splitter-Mount_v2_in-rack-position.step")).Solids[0]
X0, X1, ZC, Y0 = -68.0, 34.5, 108.0, 303.5
BODY = bx(X0, X1, Y0, Y0 + 24.8, ZC - 14.8, ZC + 14.8)
JY = Y0 + 13.4                                        # middle of the network jack and of the lead end, from Waveshare's picture
PLUG = bx(X1, X1 + 45, JY - 7.5, JY + 7.5, ZC - 7.5, ZC + 7.5)      # straight shielded plug with its boot: 45 long (the project's figure), 15 x 15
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
S["switch"] = bx(6.9, 106.7, 358.6, 383.6, 13.0, 111.0); S["router V2"] = bx(-106.9, -1.9, 358.6, 388.6, 0.0, 91.3)
# sockets of the router V2, seen from behind left to right: USB-C power, USB, LAN, WAN (order from TP-Link's picture; places scaled from it, about 4 mm either way)
RY, RZ, RX = 372.6, 91.3, {"USB-C": -89.4, "LAN": -44.4}
PORT = {1: 13.0, 2: 32.0, 3: 51.0, 4: 70.0}           # PoE ports of the switch, from behind left to right (spacing 19)
W = {"USB-C lead": path([(X0, JY, ZC - 3), (X0 - 23, JY, ZC - 3), (RX["USB-C"], RY, RZ + 46), (RX["USB-C"], RY, RZ)], 15) + (4.5,),
     "RJ45 lead": path([(X0, JY, ZC + 3), (X0 - 20, JY, ZC + 3), (RX["LAN"], RY, RZ + 62), (RX["LAN"], RY, RZ)], 15) + (5.5,),
     "cable from switch port 4": path([(X1, JY, ZC), (X1 + 70, JY, ZC), (PORT[4], 371, 181), (PORT[4], 371, 111)], 25) + (6.0,),
     "switch's power lead": path([(-85.6, 183.5, 117.4), (-85.6, 280, 117.4), (-85.6, 280, 146), (30, 280, 146), (30, 370, 146)], 14) + (4.0,),
     "cable switch port 1 to adapter (F)": path([(PORT[1], 357, 136), (PORT[1], 230, 136), (-30, 190, 150)], 25) + (6.0,),
     "cable switch port 2 to the Pi": path([(PORT[2], 357, 136), (PORT[2], 230, 136), (9.5, 190, 150)], 25) + (6.0,)}
bb = S["Pi box as printed"].BoundBox; bv = S["Pi box shell v4"].BoundBox
say("Pi box as printed: y %.1f..%.1f, back z %.1f; v4 shell: y %.1f..%.1f, back z %.1f; dock v8: y up to %.1f, z up to %.1f" % (bb.YMin, bb.YMax, bb.ZMax, bv.YMin, bv.YMax, bv.ZMax, d.BoundBox.YMax, d.BoundBox.ZMax))
say(""); say("1. The mount with the splitter in it")
rep(vol(M, BODY) < .01, "splitter 102.5 x 29.6 x 24.8 sits in the cradle: overlap %.2f mm3" % vol(M, BODY))
big = bx(X0 - .9, X1 + .9, Y0, Y0 + 26, ZC - 15.1, ZC + 15.1); rep(vol(M, big) < .01, "a splitter 0.6 wider and 1.8 longer still fits: overlap %.2f mm3" % vol(M, big))
rep(vol(M, PLUG) < .01, "network plug (15 x 15 x 45) clear of the cradle: gap %.1f" % gap(M, PLUG))
rep(BODY.BoundBox.XMin - (-107.6) >= 35, "room for the leads beside the splitter: %.1f wide, 30.4 front to back, open above and below" % (BODY.BoundBox.XMin - 3 - 1 + 107.6))
rep(355.6 - BODY.BoundBox.YMax > 20, "room above the splitter, to the router's panel: %.1f" % (355.6 - BODY.BoundBox.YMax))
rep(112 - (X1 + 45 + 25 + 3) > 2, "straight plug and its bend end %.1f before the left post" % (112 - (X1 + 73)))
say(""); say("2. Everything around it: overlap in mm3 / smallest gap in mm")
for n, s in S.items():
    if n.startswith("frame") and gap(M, s) > 30: continue
    v = vol(M, s); b = vol(BODY, s); g = gap(M, s); gb = gap(BODY, s); gp = gap(PLUG, s)
    rep(v < .05 and b < .05 and vol(PLUG, s) < .05, "%-38s mount %.2f / %.1f   splitter %.2f / %.1f   plug gap %.1f" % (n, v, g, b, gb, gp))
say(""); say("3. Screws")
for y in (304.8, 333.375):
    e = [f for f in M.Faces if f.Surface.TypeId == "Part::GeomCylinder" and abs(f.Surface.Center.y - y) < .05 and abs(f.Surface.Center.x + 118.2625) < .05]
    h = [f for s in ms[:8] for f in s.Faces if f.Surface.TypeId == "Part::GeomCylinder" and abs(f.Surface.Axis.z) > .99 and abs(f.Surface.Radius - 3.2) < .01 and f.BoundBox.ZMax > 139 and math.hypot(f.Surface.Center.x + 118.2625, f.Surface.Center.y - y) < .1]
    rep(bool(e) and bool(h), "hole at y %.2f lies over a free M5 insert hole of the back rail" % y)
    head = Part.makeCylinder(5.9, 3.3, V(-118.2625, y, 145)); key = Part.makeCylinder(3, 60, V(-118.2625, y, 145))
    rep(vol(head, S["back cover C3"]) < .01, "M5 x 12 head up to 11.8 wide clear of the back cover: gap %.1f" % gap(head, S["back cover C3"]))
    rep(vol(key, M) < .01 and vol(key, BODY) < .01, "hex key reaches it straight from behind")
say(""); say("4. Getting things in and out (moved in 5 mm steps)")
def sweep(shape, vec, n, others): return max(vol(shape.translated(vec * k), o) for k in range(n) for o in others)
near = [S[k] for k in S if k.startswith("frame")] + [S["Pi box shell v4"], S["Pi box as printed"], S["router + switch panel v3"], S["switch's power adapter"]]
rep(sweep(M, V(0, 0, 5), 24, near) < .05, "the mount goes on straight from behind, back cover off")
rep(sweep(BODY, V(0, 0, 5), 14, [M]) > 1, "(control) the splitter can't slide out over the lip by itself")
up = BODY.translated(V(0, 7, 0)); rep(sweep(BODY, V(0, 1, 0), 8, [M] + near) < .05 and sweep(up, V(0, 0, 5), 20, [M] + near) < .05, "the splitter goes in and out from behind with the mount in place: 7 up, then back")
rep(sweep(S["router V2"], V(0, 0, 5), 24, [M, BODY, PLUG]) < .05 and sweep(S["switch"], V(0, 0, 5), 24, [M, BODY, PLUG]) < .05, "router and switch still slide out of their panel")
sc = Part.makeCompound([S[k] for k in ("screen body", "7 inch screen")]); rep(sweep(sc, V(0, 0, -5), 10, [M, BODY]) < .05, "the screen still comes out of the front")
rep(sweep(bx(-62, 62, 135.35, 197.35, 0, 100), V(0, 0, 5), 24, [M, BODY]) < .05 and sweep(S["switch's power adapter"], V(0, 0, 5), 16, [M, BODY]) < .05, "Pi drawer and the switch's power adapter still slide out")
say(""); say("5. Control: must overlap")
rep(vol(M.translated(V(-5, 0, 0)), S["frame 5"]) > 1, "mount moved 5 mm towards the post does hit it")
rep(vol(M.translated(V(0, -5, 0)), S["back cover C3"]) > 1, "mount moved 5 mm down does hit the back cover's screw tower")
say(""); say("6. Cables, each as a solid at its real thickness. Lengths from end to end, with the plugs")
Q = {n: pipe(w[0], w[3]) for n, w in W.items()}
for n, w in W.items(): say("      %-36s %.0f mm, smallest bend %.0f" % (n, w[1], w[2]))
solid = ["screen body", "7 inch screen", "Pi box shell v4", "Pi drawer v4", "router + switch panel v3", "router + switch panel as printed", "back cover C2", "back cover C3", "frame 3", "frame 5", "frame 7", "frame 2", "frame 4", "frame 6"]
for n, p in Q.items():
    g = sorted((gap(p, S[k]), k) for k in solid if p.BoundBox.isValid()); gm = gap(p, M)
    own = n in ("USB-C lead", "RJ45 lead", "cable from switch port 4"); gb = None if own else gap(p, BODY)
    rep(g[0][0] > 0 and gm > 0 and (own or gb > 0), "%-36s to the mount %.1f%s; nearest other part: %s %.1f" % (n, gm, "" if own else ", to the splitter %.1f" % gb, g[0][1], g[0][0]))
ns = list(Q)
for i in range(len(ns)):
    for j in range(i + 1, len(ns)):
        g = gap(Q[ns[i]], Q[ns[j]])
        if g < 12: rep(g > 0, "%s and %s: %.1f apart" % (ns[i], ns[j], g))
for n, r in (("USB-C lead", 183), ("RJ45 lead", 200)): rep(W[n][1] < r - 20, "%s: needs %.0f, I estimate it is about %d long (from the photo), so about %.0f to spare" % (n, W[n][1], r, r - W[n][1]))
say(""); say("7. The same leads at about their full estimated length: the spare bows out behind, under the back cover")
LONG = {"USB-C lead": path([(X0, JY, ZC - 3), (X0 - 25, JY, ZC - 3), (X0 - 25, 330, 165), (RX["USB-C"], RY, 165), (RX["USB-C"], RY, RZ)], 15) + (4.5,),
        "RJ45 lead": path([(X0, JY, ZC + 3), (X0 - 29, JY, ZC + 3), (X0 - 29, 322, 140), (RX["LAN"], RY, 165), (RX["LAN"], RY, RZ)], 15) + (5.5,)}
QL = {n: pipe(w[0], w[3]) for n, w in LONG.items()}
for n, p in QL.items():
    g = sorted((gap(p, S[k]), k) for k in solid); rep(g[0][0] > 0 and gap(p, M) > 0, "%s, %.0f mm long: to the mount %.1f; nearest other part: %s %.1f; back cover C3 %.1f" % (n, LONG[n][1], gap(p, M), g[0][1], g[0][0], gap(p, S["back cover C3"])))
say(""); say("8. The plugs in the router")
K = {"USB-C plug (12 x 7 x 28)": bx(RX["USB-C"] - 6, RX["USB-C"] + 6, RY - 3.5, RY + 3.5, RZ + .1, RZ + 28), "network plug (15 x 15 x 45)": bx(RX["LAN"] - 7.5, RX["LAN"] + 7.5, RY - 7.5, RY + 7.5, RZ + .1, RZ + 45)}
for n, p in K.items():
    for k in ("router + switch panel v3", "router + switch panel as printed", "back cover C3"): rep(gap(p, S[k]) > 0, "%s to the %s: %.1f" % (n, k, gap(p, S[k])))
    rep(gap(p, M) > 0 and gap(p, BODY) > 0, "%s to the mount and splitter: %.1f" % (n, min(gap(p, M), gap(p, BODY))))
say(""); say("9. Back cover on: 90 degree plugs in the switch")
pw = path([(X1, JY, ZC), (X1 + 66, JY, ZC), (X1 + 66, 272, ZC + 8), (PORT[4], 272, 138), (PORT[4], 357, 136)], 13); pt = pipe(pw[0], 6.0)
near2 = lambda o: sorted((gap(o, S[k]), k) for k in solid)[0]
g = near2(pt); rep(g[0] > 0 and gap(pt, M) > 0, "cable from port 4 with a 90 degree plug, %.0f mm: to the mount %.1f; back cover C3 %.1f; nearest other part: %s %.1f" % (pw[1], gap(pt, M), gap(pt, S["back cover C3"]), g[1], g[0]))
for n in (1, 2, 4):
    p = bx(PORT[n] - 7.5, PORT[n] + 7.5, 357, 379, 111.1, 143); g = near2(p); rep(g[0] > 0, "90 degree plug (15 x 22 x 32) in port %d: back cover C3 %.1f; nearest other part: %s %.1f" % (n, gap(p, S["back cover C3"]), g[1], g[0]))
say("NOTE  a straight 45 mm plug in the switch ends %.1f from the back cover: no room to bend the cable" % gap(bx(PORT[4] - 7.5, PORT[4] + 7.5, 364, 379, 111.1, 156), S["back cover C3"]))
say(""); say("%d checks failed" % bad)
open(os.path.join(OUT, "source", "VERIFICATION_fit.txt"), "w").write("Fit check on the design models (calculated, nothing printed or measured on real parts), 28 Dec 2026\n\n" + "\n".join(L) + "\n")
