# Mount for the Amazon Echo Dot (2nd generation) on the 177 mm top plate, behind the handle's grip bar (29 Dec 2026).
# Four pads with a post each, on a flat cross. It is screwed on from below through the plate's vent slots, so the plate stays as it is.
# Run:  RACK_OUT=<the folder above this one> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd echo_dot_mount_v1.py
# Frame: x across (+x is LEFT seen from the front), h up from the top of the plate, z back from the front of the rack.
import os, math
import FreeCAD as App, Part, MeshPart
V = App.Vector
DOT_D, DOT_H = 84.0, 32.0             # Echo Dot 2: 8.4 cm across, 3.2 cm high (dimensions.com). Measure yours
CX, CZ = -74.45, 133.5                # its middle: right side seen from the front, behind the grip bar with room for fingers
SX, SZ = 21.0, 27.5                   # screws from the middle: they meet the slots 7 apart across, and the rows at 109 and 158.7 behind the front
RI = DOT_D / 2 + .6                   # inside of the posts: takes a Dot up to 85 wide
PAD, BAR, LEDGE = 8.5, 3.0, 2.0       # height of the pads, thickness of the cross, plastic under the insert
W, T, UP = 14.0, 3.6, 16.0            # posts: width, thickness, height above the pads
INS, CLR = 4.0, 3.4                   # hole for an M3 insert (as in the printer dock), hole for the screw
ANG = 57.0                            # direction of the arms: posts stay out of the way of the hand, wide opening for the plug towards the middle
def cyl(r, h0, h1, x=0, z=0): return Part.makeCylinder(r, h1 - h0, V(x, h0, z), V(0, 1, 0))
def arm(a):                           # one arm along +x, then turned by a
    R, B = RI + T, W / 2              # outline of pad and post from above, outer corners cut 3.2
    o = lambda x0, h: Part.Face(Part.makePolygon([V(x, 0, z) for x, z in ((x0, -B), (R - 3.2, -B), (R, 3.2 - B), (R, B - 3.2), (R - 3.2, B), (x0, B), (x0, -B))])).extrude(V(0, h, 0))
    s = o(28.0, PAD).fuse(Part.makeBox(30.0, BAR, W, V(0, 0, -W / 2)))
    s = s.fuse(Part.Face(Part.makePolygon([V(*p) for p in ((22.5, BAR - .01, -W / 2), (28.1, BAR - .01, -W / 2), (28.1, PAD, -W / 2), (28.0, PAD, -W / 2), (22.5, BAR - .01, -W / 2))])).extrude(V(0, 0, W)))
    p = o(R - 12, PAD + UP)
    s = s.fuse(p).common(cyl(RI + T, -1, 99))                                           # round outside
    s = s.cut([cyl(RI, PAD, 99), Part.makeCone(RI, RI + 1.6, 1.61, V(0, PAD + UP - 1.6, 0), V(0, 1, 0))])      # room for the Dot, wider at the top to guide it in
    s.rotate(V(0, 0, 0), V(0, 1, 0), a); return s
def mount():
    a = [arm(q) for q in (ANG, 180 - ANG, 180 + ANG, -ANG)]
    s = a[0].multiFuse(a[1:] + [cyl(9, 0, BAR)]); k = []
    for x in (-SX, SX):
        for z in (-SZ, SZ): k += [cyl(CLR / 2, -1, PAD + 1, x, z), cyl(INS / 2, LEDGE, PAD + 1, x, z), Part.makeCone(INS / 2, INS / 2 + .4, .41, V(x, PAD - .4, z), V(0, 1, 0))]
    return s.cut(k).removeSplitter()
s = mount(); assert s.isValid() and len(s.Solids) == 1, (s.isValid(), len(s.Solids))
OUT = os.environ["RACK_OUT"]; name = "TOP_Echo-Dot-2-Mount_v1"
r = s.copy(); r.translate(V(CX, 0, CZ)); r.exportStep(os.path.join(OUT, "source", name + "_in-rack-position.step"))
p = s.copy(); p.rotate(V(0, 0, 0), V(1, 0, 0), 90)            # cross on the bed, posts up
m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox
m.write(os.path.join(OUT, name + "__x1__PETG.stl"))
t = "%s  %.1f x %.1f x %.1f mm, %.1f cm3" % (name, q.XLength, q.YLength, q.ZLength, s.Volume / 1000)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write(t + "\n"); print("CHK", t, "solid mesh:", m.isSolid())
