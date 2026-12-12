# Checks for the Belkin strip holder (A2) and the 4 new insert holes in the 2U base side (F2).
# Usage: python3 check_strip_holder.py HOLDER_DIR OLD_F2_STL COVER_RACK_STL OUT_TXT
import sys, os, math, numpy as np, trimesh
sys.path.insert(0, os.path.dirname(__file__))
import strip_holder as SH
HD, OLD_F2, COVER, OUT = sys.argv[1:5]
lines, npass, nfail = [], 0, 0
def rep(ok, what, detail):
    global npass, nfail
    tag = 'INFO' if ok is None else ('PASS' if ok else 'FAIL')
    npass += tag == 'PASS'; nfail += tag == 'FAIL'
    lines.append(f'[{tag}] {what}: {detail}')
hr = trimesh.load(os.path.join(HD, 'strip_holder_rack_coords.stl'))
hp = trimesh.load(os.path.join(HD, 'A2_Belkin-Strip-Holder_right-side__x1__PETG.stl'))
f2o = trimesh.load(OLD_F2); f2n = trimesh.load(os.path.join(HD, 'F2_Frame-Side-Base-2U__x2__PETG.stl'))
lines += ['Belkin 3-socket strip holder (A2) on the right-hand side of the rack, seen from the front, at the back.',
          'Rack frame: +x right seen from the front, y up (0 = bottom of U1, feet at -18), z back from the front rails (back face 140).',
          f'Strip taken as {SH.S_L:.0f} x {SH.S_W:.0f} x {SH.S_H:.0f} mm (from the listing; the height is not given clearly), {SH.FIT} mm room each side.', '']
# --- F2 holes
cyl_v = math.pi * (SH.INS_D / 2) ** 2 * SH.INS_DEPTH
dv = f2o.volume - f2n.volume
rep(f2n.is_watertight, 'F2 with the new holes is one closed solid', f'watertight, volume {f2n.volume / 1000:.1f} cm3')
rep(abs(dv - 4 * cyl_v) < 0.02 * 4 * cyl_v, 'all 4 insert holes are in solid post (nothing was hollow there)', f'{dv:.0f} mm3 removed, 4 x Ø{SH.INS_D} x {SH.INS_DEPTH:.0f} = {4 * cyl_v:.0f} mm3')
w_in = SH.SCREW_Z - SH.INS_D / 2 - SH.POST_Z0; w_back = SH.D - SH.SCREW_Z - SH.INS_D / 2
rep(min(w_in, w_back) >= 3.0, 'wall round each new insert in the rear post', f'{w_in:.1f} mm to the post inside face, {w_back:.1f} mm to the back face')
rail_x = 236.525 / 2 + SH.INS_D / 2; tip_x = SH.X_FACE - SH.INS_DEPTH
rep(tip_x - SH.INS_D / 2 - rail_x >= 0 and tip_x - rail_x >= 6, 'new insert hole clear of the rear rail insert holes', f'hole ends at x {tip_x:.1f}, rail hole reaches x {rail_x:.1f}: {tip_x - rail_x:.1f} mm of plastic')
rep(max(SH.SCREW_Y) + SH.INS_D / 2 < 2 * 44.45 - 12, 'new holes clear of the top joint bosses of the 2U side', f'highest hole edge y {max(SH.SCREW_Y) + SH.INS_D / 2:.1f}, bosses start at y {2 * 44.45 - 12:.1f}')
rep(min(SH.SCREW_Y) - SH.INS_D / 2 > -11 + 3, 'new holes clear of the base-bar ledges and the feet', f'lowest hole edge y {min(SH.SCREW_Y) - SH.INS_D / 2:.1f}, ledges and feet end at y -8')
# --- holder solid and print
rep(hr.is_watertight and hp.is_watertight, 'holder is one closed solid', f'print pose {hp.extents[0]:.1f} x {hp.extents[1]:.1f} x {hp.extents[2]:.1f} mm')
rep(abs(hp.bounds[0][2]) < 1e-6 and max(hp.extents[:2]) <= 310, 'holder prints flat on its frame-side face on the 320 mm bed', 'no supports: the counterbores open upward, the tie holes bridge 2 mm')
# --- fits on the rack
b = hr.bounds
rep(b[0][0] >= SH.X_FACE - 1e-3, 'holder stays outside the frame side (nothing goes into the frame)', f'x {b[0][0]:.1f} .. {b[1][0]:.1f}, frame face at {SH.X_FACE:.0f}')
rep(b[1][2] <= SH.D + 1e-3, 'holder ends flush with the back of the frame', f'z {b[0][2]:.1f} .. {b[1][2]:.1f}')
rep(SH.Y_FOOT < b[0][1] <= SH.Y_FOOT + 0.5, 'the rack still stands on its own feet', f'holder bottom {b[0][1] - SH.Y_FOOT:.1f} mm above the desk, top at y {b[1][1]:.1f} (rack top about 422)')
cov = trimesh.load(COVER)
cov_xmax = max(abs(cov.bounds[0][0]), abs(cov.bounds[1][0]))
rep(cov_xmax <= SH.X_FACE + 1e-3, 'no clash with the back cover (it stays inside x ±140)', f'cover reaches |x| {cov_xmax:.1f}, holder starts at {b[0][0]:.1f}')
# --- strip fits
strip = trimesh.creation.box(extents=[SH.S_W, SH.S_L, SH.S_H])
strip.apply_translation([(SH.CH_X0 + SH.CH_X1) / 2, SH.Y_FL + SH.S_L / 2, (SH.CH_Z0 + SH.CH_Z1) / 2])
inter = hr.intersection(strip, engine='manifold')
rep(inter.volume < 1.0, 'the strip fits the channel without touching', f'{SH.FIT} mm each side; overlap {inter.volume:.2f} mm3')
face = hr.slice_plane([0, 0, SH.D - 0.05], [0, 0, 1]); face = face.slice_plane([0, 0, SH.D + 0.05], [0, 0, -1])
inside = [v for v in face.vertices if SH.CH_X0 + 0.01 < v[0] < SH.CH_X1 - 0.01 and SH.Y_FL + 0.01 < v[1]] if len(face.vertices) else []
rep(len(inside) == 0, 'socket face fully open at the back, so a wide adapter sits right on it', f'no wall or lip over the {SH.S_W + 2 * SH.FIT:.0f} mm channel at the back face')
rep(SH.Y1 < SH.Y_FL + SH.S_L, 'strip slides in from the top and its top end stands proud to grab', f'walls stop {SH.Y_FL + SH.S_L - SH.Y1:.0f} mm below the strip top')
tie_gap = SH.TIE_T - SH.FIT
rep(tie_gap >= 1.2, 'zip-tie path round the strip (for travel)', f'2 holes in the front wall and {SH.TIE_T:.0f} mm grooves in both side walls at y {SH.TIE_Y[0]:.0f} and {SH.TIE_Y[1]:.0f}; a 1.2 mm tie has {tie_gap:.1f} mm beside the strip')
rep(None, 'if the strip is a little smaller than 41 x 41', 'it still stands on the floor; the zip ties pull it against the front wall')
# --- screws
head_h = 2.75
rep(SH.CB_DEPTH >= head_h, 'M5 x 12 button head sits flush in the channel', f'counterbore {SH.CB_DEPTH:.1f} mm, head {head_h} mm')
eng = 12 - (SH.T_IN - SH.CB_DEPTH)
rep(8 <= eng <= SH.INS_DEPTH - 0.5, 'M5 x 12 thread length in the insert', f'{eng:.1f} mm in a {SH.INS_DEPTH:.0f} mm insert, tip short of the hole bottom')
rep(SH.CB_D <= SH.S_W + 2 * SH.FIT and SH.SCREW_Z - SH.CB_D / 2 > SH.CH_Z0, 'hex key reaches both screws from inside the empty channel', f'channel {SH.S_W + 2 * SH.FIT:.0f} x {SH.S_H + 2 * SH.FIT:.0f} mm')
load_n = (0.372 + 0.8) * 9.81
rep(None, 'load', f'strip 372 g + three adapters (about 0.8 kg, estimate) = {load_n:.0f} N, mostly on the desk through the holder floor; the 2 screws only hold it upright')
# --- room
rep(None, 'width with the holder', f'280 + {b[1][0] - SH.X_FACE:.0f} = {280 + b[1][0] - SH.X_FACE:.0f} mm across; unplug the adapters for the suitcase')
rep(None, 'power leads', 'P1 (UPS) and P2 (switch) leave the bottom hood on this side, next to the holder; P3 (router) leaves on the other side and runs along the back of the bottom hood, about 0.35 m')
lines += ['', f'{npass} PASS, {nfail} FAIL']
open(OUT, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
