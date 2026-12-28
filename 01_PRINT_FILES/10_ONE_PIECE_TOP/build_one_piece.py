"""Rebuilds the one-piece cap and both handles from slim_rack.py."""
import os, sys
import cadquery as cq, trimesh
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, "../../04_DESIGN_SOURCE/10_Slim_Cargo_Rack_140mm/source"))
import slim_rack as sr
NOTCH_W, NOTCH_H = 8.0, 8.0          # cable notch, open at the bottom edge of one band
sr.SEAM = 0.0
sr.SLOT_Z = [z + (sr.D - (sr.SLOT_Z[0] + sr.SLOT_Z[-1])) / 2 for z in sr.SLOT_Z]   # centre the vents
# push both dovetail solids far away: no tab, no socket
sr.dovetail = lambda *a, **k: sr.box(900, 901, 900, 901, 900, 901)
sr.SEAM_W = 8.0
sr.SLOT_X = [11.5] + list(sr.SLOT_X)
h = sr.cap_half()
h = h.newObject([max(h.solids().vals(), key=lambda s: s.Volume())])
cap = h.union(sr.mirror_lr(h)).clean()
y0 = sr.H
r = NOTCH_W/2
notch = sr.box(-r, r, y0-1, y0+NOTCH_H-r, sr.D-sr.BAND_T-1, sr.D+1).union(
        sr.cyl_z(0, y0+NOTCH_H-r, sr.D-sr.BAND_T-1, sr.D+1, NOTCH_W))
cap = cap.cut(notch)
print("solids", len(cap.solids().vals()), "valid", cap.val().isValid())
p = cap.rotate((0,0,0),(1,0,0),-90); bb = p.val().BoundingBox()
p = p.translate((-bb.xmin,-bb.ymin,-bb.zmin)); bb=p.val().BoundingBox()
print("size", round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1))
top = sr.H + sr.CAP_H
X, zc = sr.HANDLE_X, sr.D/2
CLEAR, BAR_H, BAR_W, LEG_W = 30.0, 14.0, 22.0, 16.0
Z0, Z1 = sr.JOINT_Z[0]-8, sr.JOINT_Z[2]+8       # feet now cover the cap screws too
y1 = top + CLEAR + BAR_H
def yz(pts, x0, w):                              # pts are (z, y)
    return cq.Workplane("YZ").polyline([(y, z) for z, y in pts]).close().extrude(w).translate((x0, 0, 0))
def handle(off, half):
    g = zc + off
    bar = sr.box(-X+LEG_W/2-0.5, X-LEG_W/2+0.5, top+CLEAR, y1, g-BAR_W/2, g+BAR_W/2)
    bar = bar.faces("<Y").edges("|X").fillet(6.0)          # finger side
    bar = bar.faces(">Y").edges("|X").chamfer(2.0)         # print-friendly on the bed
    h = bar
    for s in (1, -1):
        a = s*X - LEG_W/2
        leg = yz([(Z0, top), (Z1, top), (Z1, top+sr.FOOT_T), (g+half, y1), (g-half, y1), (Z0, top+sr.FOOT_T)], a, LEG_W)
        h = h.union(leg)
    h = h.edges("|Z and >Y").edges(cq.selectors.BoxSelector((-X-LEG_W, y1-1, 0), (-X-LEG_W/2+1, y1+1, sr.D))).fillet(6.0)
    h = h.edges("|Z and >Y").edges(cq.selectors.BoxSelector((X+LEG_W/2-1, y1-1, 0), (X+LEG_W, y1+1, sr.D))).fillet(6.0)
    for s in (1, -1):
        for fz in list(sr.FOOT_Z) + [sr.JOINT_Z[0], sr.JOINT_Z[2]]:
            h = h.cut(sr.cyl_y(s*X, fz, top-0.1, top+sr.FOOT_T+0.1, sr.CLR))
            h = h.cut(sr.cyl_y(s*X, fz, top+sr.FOOT_T-3.0, y1+1, sr.CB_D))
    return h.clean()
def out(shape, name):
    p = shape.rotate((0,0,0),(1,0,0),-90)            # rack top goes down on the bed: cap plate down, grip down
    bb = p.val().BoundingBox(); p = p.translate((-bb.xmin,-bb.ymin,-bb.zmin)); bb = p.val().BoundingBox()
    cq.exporters.export(p, name+".stl", tolerance=0.05, angularTolerance=0.1); cq.exporters.export(shape, name+".step")
    m = trimesh.load(name+".stl")
    print(name, "size", [round(v,1) for v in (bb.xlen,bb.ylen,bb.zlen)], "watertight", m.is_watertight, "bodies", len(m.split()))
out(cap, "SlimCargo_Cap_OnePiece")
for off, half, name in ((0, 22, "SlimCargo_Handle_OnePiece"), (10, 28, "SlimCargo_Handle_Offset10mm")):
    h = handle(off, half)
    print("overlap", round(sum(v.Volume() for v in h.intersect(cap).solids().vals()),2), "solids", len(h.solids().vals()), h.val().isValid())
    out(h, name)
