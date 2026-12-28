# Printer dock v8 (28 Dec 2026): the NIIMBOT B1 dock as printed (v5), with the switch's power adapter standing upright beside the printer, MAINS PLUG DOWN.
# Run:  RACK_OUT=<the folder above this one> /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd dock_v8.py
# Frame, as in b1_dock.py: x across (+x is LEFT seen from the front), y up (0 = middle of the 3U unit, 66.675 above the bottom of U1), z back from the front face.
import os
import FreeCAD as App, Part, MeshPart
V = App.Vector
OUT = os.environ["RACK_OUT"]
BODY = os.environ.get("RACK_DOCK", os.path.join(OUT, "..", "..", "04_DESIGN_SOURCE", "2_B1_Dock_3U", "STEP_for_Onshape", "B1_Dock_3U_Body.step"))
W, D, H = 37.0, 60.0, 106.0                   # the adapter, measured by the user: across, front to back, up
MAINS, BEND = 52.0, 25.5                      # under it: the mains plug, then the cable's bend down to the bottom of U1
HW, T, YB = 107.0, 2.4, -65.0; FL = YB + T    # dock: half width, skin, underside; top of the floor
PLAY = .5
AX0 = -HW + T + PLAY; AX1 = AX0 + W           # right side of the rack seen from the front
AY0 = -66.675 + BEND + MAINS; AY1 = AY0 + H   # up into the empty space beside the Pi box
ZW = 84.5                                     # front wall of the bay: just behind the lid's swing
AZ0 = ZW + T + PLAY; AZ1 = AZ0 + D
ZB = 138.5                                    # back of the floor and walls (rack 140); the adapter and the hook reach further, into the back cover
XA = AX1 + PLAY; XO = XA + 2.4                # inner and outer face of the sprung arm
XC = (AX0 + AX1) / 2; ARM = 55.0              # middle of the adapter; top of the arm (under the Pi box)
XT = AX1 - .4                                 # above U3 nothing may stand further left: the Pi box is there
TOP = AY1 + 3.6
def bx(x0, x1, y0, y1, z0, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def _pr(p, d): return Part.Face(Part.makePolygon(p + [p[0]])).extrude(d)
def p_yz(pts, x0, x1): return _pr([V(x0, y, z) for y, z in pts], V(x1 - x0, 0, 0))
def p_xz(pts, y0, y1): return _pr([V(x, y0, z) for x, z in pts], V(0, y1 - y0, 0))
def p_xy(pts, z0, z1): return _pr([V(x, y, z0) for x, y in pts], V(0, 0, z1 - z0))
def win_yz(zc, w, y0, y1, x0, x1): return p_yz([(y0, zc - w / 2), (y0, zc + w / 2), (y1 - w / 2, zc + w / 2), (y1, zc), (y1 - w / 2, zc - w / 2)], x0, x1)   # window in a side wall, pointed top
def win_xy(xc, w, y0, y1, z0, z1): return p_xy([(xc - w / 2, y0), (xc + w / 2, y0), (xc + w / 2, y1 - w / 2), (xc, y1), (xc - w / 2, y1 - w / 2)], z0, z1)

def dock():
    s = Part.Shape(); s.read(BODY); s = s.Solids[0]
    s = s.cut(bx(XA - 1.0, XO + 9.0, YB - 1, FL + 1, ZW + T, 96.0))                   # the arm stands loose from the floor: 1 mm slot
    LED, zr = 4.5, ZW + T - .1
    add = [bx(-HW, XA - 1.0, YB, FL, 94.9, ZB),                                       # floor of the bay
           p_yz([(YB, ZW), (YB, ZB), (AY0 + 30, ZB), (AY0 + 30 + 1.5 * (ZB - 102), 102.0), (TOP, 102.0), (TOP, ZW)], -HW, -HW + T),      # outer wall
           bx(-HW + .1, XO + 1.4, YB, 65.0, ZW, ZW + T), bx(-HW + .1, XT, 64.9, TOP, ZW, ZW + T),        # front wall: the adapter stops here
           p_yz([(AY1 + .6, zr), (AY1 + 2.8, ZW + T + 2.2), (TOP, ZW + T + 2.2), (TOP, zr)], -HW + .1, XT),            # lip over the adapter's top front edge
           p_xy([(-HW + T - .1, AY0 - LED - .1), (-HW + T + LED, AY0), (-HW + T - .1, AY0)], ZW + .1, ZB),             # ledges the adapter stands on: right,
           p_yz([(AY0 - LED - .1, zr), (AY0, zr + LED), (AY0, zr)], -HW + .1, AX1 - 1.2),                              # front,
           bx(AX1 - 3.6, AX1 - 1.2, YB, AY0, zr, ZB)]                                                                  # and left: a wall of its own beside the arm
    # sprung arm: fixed to the front wall only, printed from the bed, bends along the layers. Its hook runs its full height
    hz = AZ1 + PLAY; ze = hz + 4.6; yh = YB + ze - ZB + .6
    a = p_xz([(XA, ZW), (XA, hz), (XA - 3.5, hz), (XA - 3.5, hz + .8), (XA, ze), (XO + 6.0, ze), (XO + 6.0, ze - 2.2), (XO, ze - 2.2), (XO, 116.0), (XO + 1.4, ZW)], YB, ARM)
    add.append(a.cut([p_yz([(YB - 1, ZB - 1.6), (YB - 1, ze + 9), (yh + 9, ze + 9)], XA - 9, XO + 9),                  # its end rises at 45 degrees, clear of the back cover's floor
               p_xy([(XA, yh - 20), (XA, yh), (XA - 5, yh + 5), (XA - 5, yh - 20)], hz - .1, hz + 9), p_xy([(XO, yh - 20), (XO, yh), (XO + 8, yh + 8), (XO + 8, yh - 20)], hz - .1, hz + 9)]))
    cut = [bx(XC - 10.5, XC + 10.5, YB - 1, FL + 1, 92.0, ZB + 1)]                    # slot for the mains cable, open at the back; air from below
    for z in (104.0, 124.0):
        cut += [win_yz(z, 13.0, -40.0, -2.0, -HW - 1, -HW + T + .05), win_yz(z, 13.0, AY0 + 5, AY0 + 40, -HW - 1, -HW + T + .05)]     # air: outer wall
        cut += [win_yz(z - 1, 13.0, -40.0, 4.0, AX1 - 4, AX1 - 1), win_yz(z - 1, 13.0, -52.0, -4.0, XA - .05, XO + 1.5), win_yz(z - 1, 13.0, 6.0, 44.0, XA - .05, XO + 1.5)]    # left wall, arm
    for y0, y1 in ((-45.0, -5.0), (AY0 + 6, AY0 + 40), (AY0 + 48, AY0 + 88)): cut += [win_xy(XC - 9.0, 12.0, y0, y1, ZW - 1, ZW + T + .05), win_xy(XC + 7.5, 12.0, y0, y1, ZW - 1, ZW + T + .05)]   # front wall
    for z in (122.0, 131.0): cut.append(p_yz([(-55.0, z - 2), (-55.0, z + 2), (-51.0, z + 2), (-49.0, z), (-51.0, z - 2)], AX1 - 4, AX1 - 1))        # two holes for the zip tie that holds the mains cable
    return s.multiFuse(add).cut(cut).removeSplitter()

s = dock(); assert s.isValid() and len(s.Solids) == 1, (s.isValid(), len(s.Solids))
name = "U01-03_B1-Dock-with-Upright-Adapter_v8"
s.exportStep(os.path.join(OUT, "source", name + ".step"))
p = s.copy(); p.rotate(V(0, 0, 0), V(1, 0, 0), 90)            # floor on the bed
m = MeshPart.meshFromShape(Shape=p, LinearDeflection=.03, AngularDeflection=.2, Relative=False)
q = m.BoundBox; m.translate(-q.XMin, -q.YMin, -q.ZMin); q = m.BoundBox; m.write(os.path.join(OUT, name + "__x1__PETG.stl"))
t = "%-46s %.1f x %.1f x %.1f mm, %.1f cm3 (v5: 115.8); adapter x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f" % (name, q.XLength, q.YLength, q.ZLength, s.Volume / 1000, AX0, AX1, AY0, AY1, AZ0, AZ1); print("CHK", t)
open(os.path.join(OUT, "source", "sizes.txt"), "w").write(t + "\n")
