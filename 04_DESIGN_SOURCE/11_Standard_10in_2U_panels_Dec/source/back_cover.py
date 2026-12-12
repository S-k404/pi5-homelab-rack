# Back cover for the 140 mm Slim Cargo rack: three 3U hoods that screw into the free REAR rail inserts
# and stand 37.4 mm out of the back, so the straight shielded RJ45 plugs (deepest point 171 mm) stay covered.
# Usage: python3 back_cover.py OUT_DIR      -> STL (print pose), 3MF, STEP, and hood_rack_coords.stl for the checks
# Rack frame: +x left (seen from the front), y up from the bottom rail hole datum, z = 0 at the front rails, z grows to the back.
import sys, os
from build123d import Box, Cylinder, Pos, Rot, Compound, export_stl, export_step, Mesher
U = 44.45
D = 140.0                    # frame depth (rear face of the rear posts)
X_OUT, X_IN = 140.0, 112.0   # frame outer face, inner face of the posts
HOLE_X = 236.525 / 2         # EIA-310 10-inch rail hole pitch, M5 inserts at the rear face of the posts too
EIA_MID = 22.225             # middle hole of each U
CABLE_DEEPEST = 171.0        # from cable_scale.py: jack 98 + plug 45 + bend 25 + half the 6 mm cable
CLEAR = 4.0                  # room behind the deepest cable
T_BACK = 2.4                 # same skin as the rack walls
Z_IN = CABLE_DEEPEST + CLEAR # inside of the back plate: 175
Z_OUT = Z_IN + T_BACK        # outside of the back plate: 177.4
T_SIDE = 3.0                 # side wall x 137..140 (lands on the post next to its 1.5 mm corner chamfer)
TOWER_D, BORE_D, CLR_D, PAD = 16.0, 11.0, 5.5, 5.0   # screw tower: M5 x 12 button head sits on a 5 mm floor
RIB_X, RIB_T, RIB_Z0 = 70.0, 2.4, 160.0              # two stiffening ribs, kept clear of the cables
GAP = 0.4                    # between neighbouring hoods
NOTCH_X = ((-114.0, -78.0), (80.0, 110.0))   # P2 (x -100.5) + P1 (x -87.8) on one side, P3 (x 95) on the other
NOTCH_Z = 160.0              # leads run at z 150, so 10 mm of room past them
MODS = [  # name, y0, y1, bottom wall, top wall
    ('C1_Back-Cover-Lower_U01-03', 0.0, 3 * U - GAP / 2, True, False),
    ('C2_Back-Cover-Middle_U04-06', 3 * U + GAP / 2, 6 * U - GAP / 2, False, False),
    ('C3_Back-Cover-Upper_U07-09', 6 * U + GAP / 2, 9 * U, False, True),
]
def B(x0, x1, y0, y1, z0, z1): return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
def Cz(x, y, z0, z1, d): return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)
def slot_z(x, yc, L, w, z0, z1):   # rounded slot through a plate normal to z, long along y
    return [B(x - w / 2, x + w / 2, yc - (L - w) / 2, yc + (L - w) / 2, z0, z1), Cz(x, yc - (L - w) / 2, z0, z1, w), Cz(x, yc + (L - w) / 2, z0, z1, w)]
def slot_y(x, zc, L, w, y0, y1):   # rounded slot through a wall normal to y, long along x
    out = [B(x - (L - w) / 2, x + (L - w) / 2, y0, y1, zc - w / 2, zc + w / 2)]
    for xx in (x - (L - w) / 2, x + (L - w) / 2):
        out.append(Pos(xx, (y0 + y1) / 2, zc) * Rot(90, 0, 0) * Cylinder(w / 2, y1 - y0))
    return out
def screws_y(y0, y1):   # middle rail hole of the bottom U and the top U of this hood
    k0 = round(y0 / U); k1 = round(y1 / U) - 1
    return [k0 * U + EIA_MID, k1 * U + EIA_MID]
def hood(y0, y1, bottom, top):
    s = B(-X_OUT, X_OUT, y0, y1, Z_IN, Z_OUT)                          # back plate
    for sg in (1, -1):
        s += B(sg * (X_OUT - T_SIDE), sg * X_OUT, y0, y1, D, Z_OUT)     # side walls
        s += B(sg * RIB_X - RIB_T / 2, sg * RIB_X + RIB_T / 2, y0, y1, RIB_Z0, Z_IN + 0.01)   # ribs
        for ys in screws_y(y0, y1):
            s += Cz(sg * HOLE_X, ys, D, Z_IN + 0.01, TOWER_D)            # screw tower
            s += B(sg * HOLE_X, sg * (X_OUT - T_SIDE / 2), ys - 1.5, ys + 1.5, D, Z_IN + 0.01)   # web to the side wall
    if bottom:
        s += B(-X_OUT, X_OUT, y0, y0 + T_BACK, D, Z_OUT)
    if top:
        s += B(-X_OUT, X_OUT, y1 - T_BACK, y1, D, Z_OUT)
    cut = []
    for sg in (1, -1):
        for ys in screws_y(y0, y1):
            cut.append(Cz(sg * HOLE_X, ys, D + PAD, Z_OUT + 1, BORE_D))     # hex key + head bore, open at the back
            cut.append(Cz(sg * HOLE_X, ys, D - 1, D + PAD + 0.01, CLR_D))   # M5 clearance through the 5 mm floor
        # outer back corner chamfer, 2 mm, like the rack's corners
        cut.append(Pos(sg * X_OUT, (y0 + y1) / 2, Z_OUT) * Rot(0, 45, 0) * Box(2.83, y1 - y0 + 2, 2.83))
        cut.append(Pos(sg * X_OUT, (y0 + y1) / 2, D) * Rot(0, 45, 0) * Box(2.12, y1 - y0 + 2, 2.12))   # 1.5 mm, matches the post
    # vents in the back plate: 5 mm slots, two rows, columns every 10 mm, none at the ribs
    H = y1 - y0; L = (H - 3 * 12.0) / 2
    for i in range(-10, 11):
        x = 10.0 * i
        if abs(abs(x) - RIB_X) < 6: continue
        for yc in (y0 + 12 + L / 2, y1 - 12 - L / 2):
            cut += slot_z(x, yc, L, 5.0, Z_IN - 1, Z_OUT + 1)
    if bottom:   # notches for the three power leads, open at the rim so the hood drops over leads already plugged in
        for xa, xb in NOTCH_X:
            cut.append(B(xa, xb, y0 - 1, y0 + T_BACK + 1, D - 1, NOTCH_Z))
    if top:      # warm air out of the top
        for x in range(-100, 101, 25):
            if abs(abs(x) - RIB_X) < 8: continue
            cut += slot_y(x, 158.0, 18.0, 5.0, y1 - T_BACK - 1, y1 + 1)
    return s - Compound(cut)
def to_print(part):     # back plate down on the bed: turn 180 deg about y, so z_print = Z_OUT - z_rack
    return Pos(0, 0, Z_OUT) * Rot(0, 180, 0) * part
if __name__ == '__main__':
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    rack = []
    for name, y0, y1, bot, top in MODS:
        h = hood(y0, y1, bot, top); rack.append(h)
        p = to_print(Pos(0, -y0, 0) * h)
        bb = p.bounding_box(); p = Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * p
        export_stl(p, os.path.join(OUT, f'{name}__x1__PETG.stl'), tolerance=0.02, angular_tolerance=0.15)
        export_step(p, os.path.join(OUT, f'{name}.step'))
        m = Mesher(); m.add_shape(p); m.write(os.path.join(OUT, f'{name}__x1__PETG.3mf'))
        print(name, round(bb.size.X, 1), round(bb.size.Y, 1), round(bb.size.Z, 1), 'vol cm3', round(h.volume / 1000, 1))
    export_stl(Compound(rack), os.path.join(OUT, 'hood_rack_coords.stl'), tolerance=0.02, angular_tolerance=0.15)
