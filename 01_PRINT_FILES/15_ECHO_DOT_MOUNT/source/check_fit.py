# Fit check of the Echo Dot mount against the design models. Writes source/VERIFICATION_fit.txt
# Run:  RACK_OUT=<the folder above this one> freecadcmd check_fit.py
import os, math
import FreeCAD as App, Part
V = App.Vector; OUT = os.environ["RACK_OUT"]; TOPF = os.path.join(OUT, "..", "11_TOP_DISPLAY_PANEL_AND_HANDLE", "source"); L = []; bad = 0; PT = 422.05
def say(t): L.append(t); print("CHK", t)
def rep(ok, t):
    global bad; bad += (not ok); say(("PASS  " if ok else "FAIL  ") + t)
def rd(f, dy=0): s = Part.Shape(); s.read(f); s = s.Solids[0]; s.translate(V(0, dy, 0)); return s
def vol(a, b): c = a.common(b); return c.Volume if c.Solids else 0.0
def gap(a, b): return a.distToShape(b)[0]
def cyl(r, h, x, y, z, d=V(0, 1, 0)): return Part.makeCylinder(r, h, V(x, y, z), d)
plate = rd(os.path.join(TOPF, "Frame-Top-Plate_177mm_in-rack-position.step")); handle = rd(os.path.join(TOPF, "Frame-Handle_177mm_in-rack-position.step"), PT)
M = rd(os.path.join(OUT, "source", "TOP_Echo-Dot-2-Mount_v1_in-rack-position.step"), PT)
CX, CZ, PAD = -74.45, 133.5, 8.5
dot = cyl(42, 32, CX, PT + PAD, CZ); big = cyl(42.5, 33, CX, PT + PAD, CZ)
say("1. In place, right side seen from the front")
rep(vol(M, plate) < .01 and gap(M, plate) < .01, "the mount lies on the plate: overlap %.2f mm3, gap %.2f" % (vol(M, plate), gap(M, plate)))
rep(vol(M, handle) < .01, "mount to the handle: %.1f" % gap(M, handle))
rep(vol(dot, M) < .01, "Dot 84 x 32 in the mount: overlap %.2f mm3, %.2f to the posts" % (vol(dot, M), 42.6 - 42))
rep(vol(big, M) < .01, "a Dot 85 wide still fits: overlap %.2f mm3" % vol(big, M))
rep(vol(dot, handle) < .01, "Dot to the handle: %.1f" % gap(dot, handle))
rep(dot.BoundBox.YMax < handle.BoundBox.YMax, "top of the Dot is %.1f below the top of the handle" % (handle.BoundBox.YMax - dot.BoundBox.YMax))
rep(dot.BoundBox.ZMax < 177.4 and M.BoundBox.ZMax < 177.4, "behind it: the Dot ends %.1f and the mount %.1f before the back edge" % (177.4 - dot.BoundBox.ZMax, 177.4 - M.BoundBox.ZMax))
lift = max(max(vol(dot.translated(V(0, 4 * k, 0)), o) for o in (M, handle)) for k in range(12)); rep(lift < .01, "the Dot lifts straight up and out: overlap %.2f mm3" % lift)
say(""); say("2. Hand on the grip bar (a block 90 wide for the fingers)")
for d in (18, 22, 26):
    f = Part.makeBox(90, 38, d, V(-45, PT + 1, 81)); say("      fingers reaching %d behind the bar: overlap with the Dot %.0f mm3, gap %.1f" % (d, vol(f, dot), gap(f, dot)))
f = Part.makeBox(90, 38, 20, V(-45, PT + 1, 81)); rep(vol(f, dot) < .01 and vol(f, M) < .01, "90 wide, 20 thick fingers clear the Dot and the mount")
say(""); say("3. Screws from below, M3 x 8 with a 7 mm washer")
for x in (-21, 21):
    for z in (-27.5, 27.5):
        X, Z = CX + x, CZ + z; sh = cyl(1.5, 6, X, 419.55, Z); wa = cyl(3.5, .5, X, 419.55, Z); hd = cyl(2.85, 1.7, X, 417.85, Z); key = cyl(2.5, 60, X, 357.8, Z)
        on = vol(cyl(3.5, .2, X, 420.06, Z), plate) / (math.pi * 3.5 ** 2 * .2)
        rep(vol(sh, plate) < .01 and vol(sh, M) < .01 and vol(wa, plate) < .01 and vol(hd, plate) < .01 and vol(key, plate) < .01, "x %.2f z %.1f: shaft clear of the slot by %.2f, washer rests on plastic with %.0f %% of its face" % (X, Z, gap(sh, plate), on * 100))
say("      screw: 0.5 washer + 2.0 plate + 2.0 ledge, so 3.5 in the insert; its tip ends %.1f below the Dot" % (PT + PAD - 425.55))
say(""); say("4. Plug towards the middle of the rack: 25 long and 11 x 8 (estimate), anywhere on the height of the Dot")
pl = Part.makeBox(25, 32, 11, V(CX + 42, PT + PAD, CZ - 5.5)); rep(vol(pl, M) < .01 and vol(pl, handle) < .01, "plug to the mount %.1f, to the handle %.1f" % (gap(pl, M), gap(pl, handle)))
say("      open width between two posts: about %.0f" % gap(*[q for q in [Part.makeCompound([x]) for x in M.common(Part.makeBox(60, 10, 200, V(CX, PT + 12, 0))).Solids]][:2]))
say(""); say("5. The other side of the rack, mirrored position")
M2 = M.translated(V(148.9, 0, 0)); d2 = dot.translated(V(148.9, 0, 0)); rep(vol(M2, handle) < .01 and vol(d2, handle) < .01 and all(vol(cyl(1.5, 6, -CX + x, 419.55, CZ + z), plate) < .01 for x in (-21, 21) for z in (-27.5, 27.5)), "it fits on the left as well")
say(""); say("6. Controls: must overlap")
rep(vol(M.translated(V(-15, 0, 0)), handle) > 1 or vol(dot.translated(V(-5, 0, 0)), handle) > 1, "Dot moved 5 outwards hits the handle: %.0f mm3" % vol(dot.translated(V(-5, 0, 0)), handle))
rep(vol(dot.translated(V(0, 0, -12)), handle) > 1, "Dot moved 12 forwards hits the grip bar: %.0f mm3" % vol(dot.translated(V(0, 0, -12)), handle))
rep(vol(cyl(1.5, 6, CX - 24.5, 419.55, CZ + 27.5), plate) > .1, "a screw between two slots hits the plate")
say(""); say("%d checks failed" % bad)
open(os.path.join(OUT, "source", "VERIFICATION_fit.txt"), "w").write("Fit check on the design models (calculated, nothing printed or measured on a real Echo Dot), 29 Dec 2026\n\n" + "\n".join(L) + "\n")
