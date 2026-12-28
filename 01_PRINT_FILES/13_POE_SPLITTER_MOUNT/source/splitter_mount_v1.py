# Mount for the Waveshare Industrial Gigabit PoE Splitter 25W, USB-C version (28 Dec 2026).
# It stands upright behind the Pi box: leads down to the Pi, network jack up to the switch.
# Run:  RACK_OUT=<the folder above this one> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd splitter_mount_v1.py
# Frame: x across (+x is LEFT seen from the front), y up from the bottom of U1, z back from the front posts (back of the frame: 140).
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
BL, BW, BH = 102.5, 29.6, 24.8                # the splitter, from Waveshare's drawing: long (up), wide (across), deep
PW, PL = .4, 1.0                              # play: each side, each end
XC, Y0 = -43.5, 188.0                         # middle of the splitter; its lower end (the leads)
Y1 = Y0 + BL
ZF, ZB = 140.0, 145.0                         # the plate lies on the back of the frame, 5 thick like the back cover's screw floors
HX, HY = -236.525 / 2, (228.6, 260.35)        # two free M5 insert holes of the back rail, right side seen from the front
TOWER = (244.475, 8.0)                        # screw tower of the back cover (C2) between them: height, radius
W, WH = 2.8, 12.0                             # side walls: thickness, height from the plate
E, EH, EIN = 3.0, 10.0, 5.0                   # end stops: thickness, height, how far they reach in from each side
xi0, xi1 = XC - BW / 2 - PW, XC + BW / 2 + PW # inside of the cradle
xo0, xo1 = xi0 - W, xi1 + W
ys0, ys1 = Y0 - PL, Y1 + PL                   # inside faces of the end stops
TIES = (212.0, 279.0)                         # zip ties round the splitter
SL, SH = 2.6, 6.0                             # tie slots
AY0, AY1 = 217.0, 272.0                       # the arm to the post
def bx(x0, x1, y0, y1, z0, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def cz(x, y, z0, z1, d): return Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0), V(0, 0, 1))
def rr(x0, x1, y0, y1, r, z0=ZF - 1, z1=ZB + 1):       # box with round corners
    s = bx(x0, x1, y0, y1, z0, z1)
    return s.makeFillet(r, [e for e in s.Edges if abs(e.Vertexes[0].Z - e.Vertexes[1].Z) > 1e-3])

def mount():
    lo, hi = TOWER[0] - TOWER[1] - 1.1, TOWER[0] + TOWER[1] + 1.1
    plate = [rr(xo0, xo1 + 5.5, Y0 - 4, Y1 + 4, 4, ZF, ZB), rr(xo0 - 5.5, xo0 + 9, 206.0, Y1 + 4, 4, ZF, ZB),      # behind the splitter; narrower at the bottom, beside the switch's power adapter
             bx(-108.5, xo0, AY0, AY1, ZF, ZB),                                  # arm
             rr(-134, -104, AY0, lo, 3, ZF, ZB), rr(-134, -104, hi, AY1, 3, ZF, ZB),      # two ears, the cover's tower between them
             rr(XC - 13, XC + 13, Y0 - 19, Y0, 3, ZF, ZB)]                       # tongue that carries the leads
    up = [bx(xo0, xi0, ys0 - E, ys1 + E, ZF - WH, ZF + .1), bx(xi1, xo1, ys0 - E, ys1 + E, ZF - WH, ZF + .1)]      # side walls
    for a, b in ((ys0 - E, ys0), (ys1, ys1 + E)):                                 # end stops: corners only, jack and leads stay free
        up += [bx(xi0 - .1, xi0 + EIN, a, b, ZF - EH, ZF + .1), bx(xi1 - EIN, xi1 + .1, a, b, ZF - EH, ZF + .1)]
    for y in (AY0, AY1 - 3): up.append(bx(-111.5, xo0 + .1, y, y + 3, ZF - 7, ZF + .1))    # ribs; their ends sit against the post
    up.append(rr(XC - 6, XC + 6, Y0 - 17, Y0 - 6, 1.5, ZF - 8, ZF + .1))         # pad under the two leads
    cut = [cz(HX, y, ZF - 1, ZB + 1, 5.5) for y in HY]
    for y in TIES: cut += [bx(xo0 - SL, xo0, y - SH / 2, y + SH / 2, ZF - 9, ZB + 1), bx(xo1, xo1 + SL, y - SH / 2, y + SH / 2, ZF - 9, ZB + 1)]
    for s in (-1, 1): a, b = sorted((XC + s * 6.4, XC + s * 9.0)); cut.append(bx(a, b, Y0 - 14.5, Y0 - 8.5, ZF - 1, ZB + 1))
    for a, b in ((Y0 + 2, 206.0), (218.0, 243.5), (247.5, 273.0), (285.0, Y1 - 2)): cut.append(rr(XC - 11, XC + 11, a, b, min(4, (b - a) / 2 - .1)))   # air
    cut.append(rr(-100, xo0 - 8, 226, 263, 4))                                   # opening in the arm
    return plate[0].multiFuse(plate[1:] + up).cut(cut).removeSplitter()

s = mount(); assert s.isValid() and len(s.Solids) == 1, (s.isValid(), len(s.Solids))
OUT = os.environ["RACK_OUT"]; name = "U06-07_PoE-Splitter-Mount_v1"
s.exportStep(os.path.join(OUT, "source", name + "_in-rack-position.step"))
p = s.copy(); p.rotate(V(0, 0, 0), V(0, 1, 0), 180)           # back of the plate on the bed
m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox
m.write(os.path.join(OUT, name + "__x1__PETG.stl"))
t = "%s  %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, s.Volume / 1000)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write(t + "\n"); print("CHK", t, "solid mesh:", m.isSolid())
