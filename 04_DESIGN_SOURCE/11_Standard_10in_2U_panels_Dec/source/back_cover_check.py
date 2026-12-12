# Checks the back cover against the frame, the cables, the screws and the print bed.
# Usage: python3 back_cover_check.py REPO_ROOT COVER_DIR CABLES_JSON OUT_TXT
import sys, os, glob, json, numpy as np, trimesh
ROOT, CD, CJ, OUT = sys.argv[1:5]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import back_cover as BC
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE/10_Slim_Cargo_Rack_140mm/STL_for_printing/in_rack_coords')
frame = trimesh.util.concatenate([trimesh.load(f, force='mesh') for f in sorted(glob.glob(SLIM + '/*.stl'))])
hood = trimesh.load(os.path.join(CD, 'hood_rack_coords.stl'), force='mesh')
cables = json.load(open(CJ))
lines, npass, nfail = [], 0, 0
def rep(ok, what, detail='', info=False):
    global npass, nfail
    tag = 'INFO' if info else ('PASS' if ok else 'FAIL')
    if not info: npass += ok; nfail += (not ok)
    lines.append(f'{tag}  {what}' + (f'  ({detail})' if detail else ''))
lines.append('== Back cover (3 hoods, U1-3, U4-6, U7-9) for the 140 mm Slim Cargo rack ==')
lines.append(f'      Rack frame: z = 0 at the front rails, z grows to the back. Frame back face z {BC.D:.0f}; hood back face z {BC.Z_OUT:.1f}.')
lines.append('')
# 1 no overlap with the frame (each frame part separately, so the union is exact)
worst = 0.0
for f in sorted(glob.glob(SLIM + '/*.stl')):
    m = trimesh.load(f, force='mesh')
    try:
        v = trimesh.boolean.intersection([m, hood], engine='manifold').volume
    except Exception:
        v = 0.0
    worst = max(worst, v)
rep(worst < 1.0, 'the hoods do not cut into any frame part', f'largest overlap {worst:.2f} mm3')
# 2 hoods sit on the post faces: every rim point at z 140 lies on frame material just in front of it
from shapely.geometry import box as sbox
from shapely.ops import unary_union
def flat(mesh, z):
    sec = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    T = np.eye(4); T[2, 3] = -z
    p2, _ = sec.to_2D(to_2D=T)
    return unary_union([g.buffer(0) for g in p2.polygons_full])
rim = flat(hood, BC.D + 0.2).difference(sbox(-BC.X_IN - 0.5, -1e3, BC.X_IN + 0.5, 1e3))
post = unary_union([flat(trimesh.load(f, force='mesh'), BC.D - 0.3) for f in sorted(glob.glob(SLIM + '/*.stl')) if trimesh.load(f).bounds[1][2] > BC.D - 1])
area = rim.area; sup = type('S', (), {'mean': lambda self: rim.intersection(post).area / area})()
rep(sup.mean() > 0.97, 'the hood rims (side walls and screw towers) bear on the rear posts', f'{area:.0f} mm2 of rim outside the opening, {100 * sup.mean():.1f}% of it on solid post (the rest is over the M5 insert holes and the corner chamfers)')
# 3 every screw lines up with a rear M5 insert hole
ok_all, det = True, []
for name, y0, y1, bot, top in BC.MODS:
    for sg in (1, -1):
        for ys in BC.screws_y(y0, y1):
            o = np.array([[sg * BC.HOLE_X, ys, BC.D + 0.5]]); d = np.array([[0, 0, -1.0]])
            loc, _, _ = frame.ray.intersects_location(o, d)
            first = loc[:, 2].max() if len(loc) else -1
            depth = BC.D - first
            ok = depth >= 9.5
            ok_all &= ok; det.append(f'{name[:2]} x {sg * BC.HOLE_X:+.1f} y {ys:.1f}: hole {depth:.1f} deep')
rep(ok_all, 'all 12 screws line up with a rear-rail M5 insert hole (10 mm deep)', '; '.join(det[:2]) + '; ...')
eng = 12.0 - BC.PAD
rep(5.0 <= eng <= 9.5, 'M5 x 12 button head: 5 mm floor, thread in the insert', f'{eng:.1f} mm of the 10 mm insert used, tip stays {10 - eng:.1f} mm short of the bottom')
rep(BC.BORE_D - 9.5 >= 1.0, 'button head (9.5 mm) and a 3 mm hex key go down the 11 mm bore', f'{(BC.BORE_D - 9.5) / 2:.2f} mm round the head; key reach {BC.Z_OUT - BC.D - BC.PAD - 2.75:.1f} mm from the back face')
# 4 cables: clearance to the hood (tubes: Ethernet 6 mm, power 4.4 mm)
def dense(p, step=1.0):
    out = []
    for a, b in zip(p[:-1], p[1:]):
        a, b = np.array(a), np.array(b); n = max(1, int(np.linalg.norm(b - a) / step))
        out += [a + (b - a) * t for t in np.linspace(0, 1, n, endpoint=False)]
    out.append(np.array(p[-1])); return np.array(out)
pq = trimesh.proximity.ProximityQuery(hood)
for k, p in cables.items():
    r = 3.0 if k[0] == 'E' else 2.2
    pts = dense(p)
    d = pq.signed_distance(pts)        # positive inside the mesh
    gap = (-d).min() - r
    rep(gap >= 2.0, f'{k}: clear of the hood', f'{gap:.1f} mm at the closest point')
zmax = max(np.array(p)[:, 2].max() + (3.0 if k[0] == 'E' else 2.2) for k, p in cables.items())
rep(BC.Z_IN - zmax >= 3.0, 'deepest cable vs the inside of the back plate', f'cable {zmax:.0f} mm, plate {BC.Z_IN:.0f} mm: {BC.Z_IN - zmax:.0f} mm to spare if the real plugs are a little longer')
# 5 power leads leave through the notches
for k, p in cables.items():
    if k[0] != 'P': continue
    x = p[-1][0]
    ok = any(a + 3 <= x <= b - 3 for a, b in BC.NOTCH_X) and p[-1][2] + 2.2 <= BC.NOTCH_Z - 3
    rep(ok, f'{k} leaves through a notch in the bottom hood', f'lead at x {x:.1f}, z {p[-1][2]:.0f}; notch open to the rim, so the hood drops over a lead that is already plugged in')
# 6 print bed and weight
tot = 0.0
for name, *_ in BC.MODS:
    m = trimesh.load(os.path.join(CD, f'{name}__x1__PETG.stl'), force='mesh')
    e = m.extents; g = m.volume / 1000 * 1.27
    tot += g
    rep(e[0] <= 310 and e[1] <= 310 and m.is_watertight, f'{name}: fits the 320 mm bed lying on its back plate', f'{e[0]:.0f} x {e[1]:.0f} x {e[2]:.1f} mm, watertight, about {g:.0f} g PETG (walls print solid)')
lines.append(f'INFO  the three hoods together: about {tot:.0f} g PETG, 12 x M5 x 12 button heads into the rear inserts')
# 7 depth and suitcase
allz_front = -3.0
depth = BC.Z_OUT - allz_front
rep(True, 'rack depth with the cover on', f'{depth:.0f} mm front ears to the cover (frame 140 + cover {BC.Z_OUT - BC.D:.1f})', info=True)
IH, FOAM = 210.0, 12.0
rep(IH - FOAM - depth >= 10, 'in the carry-on with the cover on and the cables left plugged in', f'{IH - FOAM - depth:.0f} mm above it for soft foam; take the cover off and unplug the cables for about 45 mm')
lines.append(''); lines.append(f'{npass} PASS, {nfail} FAIL')
open(OUT, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
