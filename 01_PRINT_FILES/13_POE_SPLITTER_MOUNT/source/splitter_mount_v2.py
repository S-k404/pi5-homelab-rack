# Mount v2 for the Waveshare Industrial Gigabit PoE Splitter 25W, USB-C version (28 Dec 2026): it powers the TL-WR1502X V2 router at U9.
# The splitter lies across, just under the router: leads to the left seen from behind, then up to the router; network jack to the right, towards the switch.
# Run:  RACK_OUT=<the folder above this one> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd splitter_mount_v2.py
# Frame: x across (+x is LEFT seen from the front), y up from the bottom of U1, z back from the front posts (back of the frame: 140).
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
BL, BD, BH = 102.5, 29.6, 24.8                # the splitter, from Waveshare's drawing: long (across the rack), front to back, up
X0, ZC, YB = -68.0, 108.0, 298.0              # its lead end; its middle front to back; underside of the mount (1.1 above the back cover's screw tower)
X1 = X0 + BL; Y0 = YB + 5.5                   # its jack end; its underside, on ribs so air gets under it
PW, PL = .4, 1.0                              # play: front and back, each end
z0, z1 = ZC - BD / 2 - PW, ZC + BD / 2 + PW   # inside of the cradle
TF, TL, TE, FL = 3.0, 2.6, 3.0, 3.0           # front wall, back lip, end stops, floor
xs0, xs1 = X0 - PL, X1 + PL                   # inside faces of the end stops
HX, HY = -236.525 / 2, (304.8, 333.375)       # two free M5 insert holes of the back rail, right side seen from the front
AX0, AX1, YT = -111.6, -107.6, 341.0          # arm along the inside of the post; top of the arm and the ear
def bx(x0, x1, y0, y1, a, b): return Part.makeBox(x1 - x0, y1 - y0, b - a, V(x0, y0, a))
def _pr(p, d): return Part.Face(Part.makePolygon(p + [p[0]])).extrude(d)
def p_xy(pts, a, b): return _pr([V(x, y, a) for x, y in pts], V(0, 0, b - a))

def mount():
    ear = bx(-134.0, AX1, YB, YT, 140.0, 145.0)
    add = [bx(xs0 - TE, xs1 + TE, YB, YB + FL, z0 - TF, z1 + TL),                                                        # floor under the splitter
           p_xy([(AX0, YB), (xs1 + TE, YB), (xs1 + TE, Y0 + 14.5), (-88.0, Y0 + 14.5), (AX1, YT), (AX0, YT)], z0 - TF, z0),      # front wall, out to the arm
           p_xy([(AX0, YB), (xs1 + TE, YB), (xs1 + TE, Y0 + 6.5), (-93.0, Y0 + 6.5), (AX1, Y0 + 21), (AX0, Y0 + 21)], z1, z1 + TL),      # back lip, low: the splitter goes in over it
           bx(AX0, AX1, YB, YT, z0 - TF, 145.0),                                                                         # arm
           ear.makeFillet(3, [e for e in ear.Edges if abs(e.Vertexes[0].Z - e.Vertexes[1].Z) > 1 and e.Vertexes[0].X < -130 and e.Vertexes[0].Y > YT - 1])]     # ear on the post
    for a, b in ((xs0 - TE, xs0), (xs1, xs1 + TE)):                                                                      # end stops: corners only, leads and jack stay free
        add += [bx(a, b, YB, Y0 + 9.5, z0 - .1, z0 + 5), bx(a, b, YB, Y0 + 9.5, z1 - 5, z1 + .1)]
    n = 7; step = (BL - 6) / (n - 1); rib = [X0 + 3 + i * step for i in range(n)]
    for x in rib: add.append(bx(x - 1.5, x + 1.5, YB, Y0, z0 - .1, z1 + .1))
    cut = [bx(a + 3.5, b - 3.5, YB - 1, YB + FL + 1, z0 + 3, z1 - 3) for a, b in zip(rib, rib[1:])]                      # air through the floor
    for y in HY: cut += [Part.makeCylinder(2.75, 7, V(HX, y, 139)), p_xy([(HX - 1.95, y + 1.94), (HX + 1.95, y + 1.94), (HX, y + 3.89)], 139, 146)]       # screw holes, pointed at the top for printing
    for x in ((rib[1] + rib[2]) / 2, (rib[4] + rib[5]) / 2): cut += [bx(x - 3, x + 3, YB - 1, YT, z0 - TF - 1, z0 - TF + 1.2), bx(x - 3, x + 3, YB - 1, YT, z1 + TL - 1.2, z1 + TL + 1)]   # grooves for two zip ties
    return add[0].multiFuse(add[1:]).cut(cut).removeSplitter()

s = mount(); assert s.isValid() and len(s.Solids) == 1, (s.isValid(), len(s.Solids))
OUT = os.environ["RACK_OUT"]; name = "U07-08_PoE-Splitter-Mount_v2"
s.exportStep(os.path.join(OUT, "source", name + "_in-rack-position.step"))
p = s.copy(); p.rotate(V(0, 0, 0), V(1, 0, 0), 90)            # floor on the bed
m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox
m.write(os.path.join(OUT, name + "__x1__PETG.stl"))
t = "%s  %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, s.Volume / 1000)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write(t + "\n"); print("CHK", t, "solid mesh:", m.isSolid())
