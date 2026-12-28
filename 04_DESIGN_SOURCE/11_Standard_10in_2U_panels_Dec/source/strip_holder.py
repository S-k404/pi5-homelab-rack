# Holder for the Belkin 3-socket strip (Economy Series F9E300), on the outside of the rack's
# right-hand side (seen from the front), at the back, standing upright with its sockets facing back.
# Also adds 4 M5 insert holes to the 2U base side (F2), 2 in each post, so either copy of F2 can carry it.
# Usage: python3 strip_holder.py PARTS_DIR OUT_DIR
#   reads  PARTS_DIR/F2_Frame-Side-Base-2U__x2__PETG.stl (the round-15 file, without the holes)
#   writes OUT_DIR/F2_Frame-Side-Base-2U__x2__PETG.stl (with the holes), OUT_DIR/A2_...stl (print pose),
#          OUT_DIR/A2_...step, OUT_DIR/strip_holder_rack_coords.stl and the check file
# Rack frame here: +x right seen from the front, y up (0 = bottom of U1, feet at -18), z = 0 at the front rails, z grows to the back.
import sys, os
import numpy as np, trimesh
from build123d import Box, Cylinder, Pos, Rot, Compound, export_stl, export_step

# The strip, from the listing you sent (Belkin doesn't publish it): about 135 long, 41 wide; the height
# is not clear, so the section is taken as 41 x 41 and the zip-tie slots hold anything a little smaller.
S_L, S_W, S_H = 135.0, 41.0, 41.0
FIT = 0.5                         # room on each side of the strip
X_FACE, D = 140.0, 140.0          # outside face of the frame side, back face of the frame
Y_FOOT = -18.0                    # underside of the rack's feet (plinth)
POST_Z0 = D - 14.0                # rear post: z 126..140, x 112..140, solid
INS_D, INS_DEPTH = 6.4, 10.0      # M5 heat-set insert hole, as the rack's own
CLR, CB_D, CB_DEPTH = 5.5, 10.5, 3.0
SCREW_Z = 133.0                   # middle of the rear post, 3.8 mm from its inside face
SCREW_Y = (15.0, 70.0)            # both in the 2U base side (y -18..88.9), clear of its joint bosses (y >= 76.9)
T_IN, T_OUT, T_FRONT, T_FLOOR = 6.0, 3.5, 3.0, 3.0
Y0 = Y_FOOT + 0.3                 # 0.3 mm above the desk, so the rack stands on its own feet
CH_X0 = X_FACE + T_IN             # channel 146 .. 188
CH_X1 = CH_X0 + S_W + 2 * FIT
X1 = CH_X1 + T_OUT                # 191: 51 mm out from the frame side
CH_Z1 = D                         # the open side (sockets) is flush with the frame's back
CH_Z0 = CH_Z1 - (S_H + 2 * FIT)   # 98
Z0 = CH_Z0 - T_FRONT              # 95
Y_FL = Y0 + T_FLOOR               # strip stands on the floor from here
Y1 = Y_FL + S_L - 12.0            # walls stop 12 mm below the strip's top end, so you can grab it
TIE_W, TIE_T = 5.6, 2.0           # zip-tie path (up to 4.8 mm wide ties), for travel
TIE_Y = (Y_FL + 5.0, Y1 - 5.0)    # near both ends of the strip
TIE_X = (CH_X0 - TIE_T / 2, CH_X1 + TIE_T / 2)   # front-wall holes, in line with the side-wall grooves
CORD_W = 16.0                     # slot in the floor for the cord, open at the back

def B(x0, x1, y0, y1, z0, z1): return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
def Cx(y, z, x0, x1, d): return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cylinder(d / 2, x1 - x0)

def holder():
    s = B(X_FACE, X1, Y0, Y1, Z0, CH_Z0)                    # front wall
    s += B(X_FACE, CH_X0, Y0, Y1, Z0, D)                    # inner wall, against the frame side
    s += B(CH_X1, X1, Y0, Y1, Z0, D)                        # outer wall
    s += B(X_FACE, X1, Y0, Y_FL, Z0, D)                     # floor
    # No lips at the back: a wide plug body must sit right on the socket face.
    cut = []
    for y in SCREW_Y:
        cut.append(Cx(y, SCREW_Z, X_FACE - 0.1, CH_X0 + 0.1, CLR))
        cut.append(Cx(y, SCREW_Z, CH_X0 - CB_DEPTH, CH_X0 + 0.1, CB_D))   # head sits flush inside the channel
    cx = (CH_X0 + CH_X1) / 2
    cut.append(B(cx - CORD_W / 2, cx + CORD_W / 2, Y0 - 0.1, Y_FL + 0.1, CH_Z0 + 8.0, D + 0.1))
    for y in TIE_Y:   # a zip tie goes in through the front wall, back along a groove in each side wall,
        for x in TIE_X:   # across the socket face and out again: it closes round the strip, at the front
            cut.append(B(x - TIE_T / 2, x + TIE_T / 2, y - TIE_W / 2, y + TIE_W / 2, Z0 - 0.1, CH_Z0 + 0.1))
        cut.append(B(CH_X0 - TIE_T, CH_X0 + 0.1, y - TIE_W / 2, y + TIE_W / 2, CH_Z0 - 0.1, D + 0.1))
        cut.append(B(CH_X1 - 0.1, CH_X1 + TIE_T, y - TIE_W / 2, y + TIE_W / 2, CH_Z0 - 0.1, D + 0.1))
    # 1 mm chamfer-ish relief on the outer back corner
    cut.append(Pos(X1, (Y0 + Y1) / 2, D) * Rot(0, 45, 0) * Box(1.41, Y1 - Y0 + 2, 1.41))
    return s - Compound(cut)

def to_print(part):   # inner wall's flat face on the bed: z_print = x_rack - 140
    return Pos(0, 0, 0) * Rot(0, -90, 0) * Pos(-X_FACE, 0, 0) * part

def f2_with_holes(f2):
    # F2 print pose: x_print = z_rack, y_print = y_rack + 18, z_print = 140 - x_rack (outer skin on the bed).
    # The part is used on both sides turned round, so the holes go in both posts (z 133 and z 7).
    cyls = []
    for zr in (SCREW_Z, D - SCREW_Z):
        for y in SCREW_Y:
            c = trimesh.creation.cylinder(radius=INS_D / 2, height=INS_DEPTH + 0.1, sections=48)
            c.apply_translation([zr, y - Y_FOOT, (INS_DEPTH + 0.1) / 2 - 0.1])
            cyls.append(c)
    return f2.difference(trimesh.util.concatenate(cyls), engine='manifold')

if __name__ == '__main__':
    PA, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
    h = holder()
    export_stl(h, os.path.join(OUT, 'strip_holder_rack_coords.stl'))
    hp = to_print(h)
    export_stl(hp, os.path.join(OUT, '_tmp_holder.stl'))
    m = trimesh.load(os.path.join(OUT, '_tmp_holder.stl')); m.apply_translation(-m.bounds[0])
    m.export(os.path.join(OUT, 'A2_Belkin-Strip-Holder_right-side__x1__PETG.stl'))
    os.remove(os.path.join(OUT, '_tmp_holder.stl'))
    export_step(h, os.path.join(OUT, 'A2_Belkin-Strip-Holder_right-side__rack-coords.step'))
    f2 = trimesh.load(os.path.join(PA, 'F2_Frame-Side-Base-2U__x2__PETG.stl'))
    f2n = f2_with_holes(f2)
    f2n.export(os.path.join(OUT, 'F2_Frame-Side-Base-2U__x2__PETG.stl'))
    print('holder', m.extents.round(1), m.is_watertight, 'F2', f2n.is_watertight, round(f2.volume - f2n.volume, 1))
