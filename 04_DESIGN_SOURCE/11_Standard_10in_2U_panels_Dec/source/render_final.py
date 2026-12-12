# All-new renders (13 Dec): to-scale cables with their stiff plug + boot and 25 mm bends, the back cover, and scale bars.
# Usage: python3 render_final.py REPO_ROOT COVER_DIR CABLES_JSON OUT_DIR
# Orthographic views only, so a scale bar in the picture plane is exact; the 3/4 views carry 100 mm bars built in 3D,
# which shrink with the rack exactly as the rack does.
import sys, os, glob, json, math, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
ROOT, CD, CJ, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
SRC = os.path.join(ROOT, '04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source'); sys.path.insert(0, SRC)
import back_cover as BC
P = os.path.join(ROOT, '01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/1_STL_parts')
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE/10_Slim_Cargo_Rack_140mm/STL_for_printing/in_rack_coords')
U, FT = 44.45, 3.0
PLUG, BEND_R, OD = 45.0, 25.0, 6.0
cables = json.load(open(CJ))
def L(f): return trimesh.load(os.path.join(P, f), force='mesh')
def bx(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)]); m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); return m
def panel(m, k, n):
    m = m.copy(); m.apply_transform(np.diag([-1, 1, 1, 1])); m.invert(); m.apply_translation([0, k * U + n * U / 2, -FT]); return m
def unit3(body, k, turn):
    b = L(body)
    if turn:
        T = np.eye(4); T[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]; b.apply_transform(T); b.apply_translation([-107, -65, 95])
    else:
        b.apply_translation([-107, -65, 0])
    e = L('Ear_3U_B1-and-screen__x4__PLA.stl'); e.apply_translation([99, -132.55 / 2, 0])
    e2 = e.copy(); e2.apply_transform(np.diag([-1, 1, 1, 1])); e2.invert()
    out = []
    for m in (b, e, e2):
        m.apply_translation([0, k * U + 1.5 * U, -FT]); out.append(m)
    return out
# ---------------- cables: tube along the to-scale route, plus the stiff plug + boot at every Ethernet end
def tube(pts, r, sections=14):
    segs = []
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = np.array(a, float), np.array(b, float)
        if np.linalg.norm(b - a) < 0.3: continue
        segs.append(trimesh.creation.cylinder(radius=r, segment=[a, b], sections=sections))
    for p in pts[1:-1]:
        s = trimesh.creation.icosphere(1, radius=r); s.apply_translation(p); segs.append(s)
    return trimesh.util.concatenate(segs)
def along(pts, s):   # point at arc length s from the start
    pts = np.array(pts, float); acc = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        l = np.linalg.norm(b - a)
        if acc + l >= s: return a + (b - a) * (s - acc) / l
        acc += l
    return pts[-1]
def cut_route(pts, s0, s1):   # the part of the route between arc lengths s0 and s1
    pts = np.array(pts, float); cum = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    keep = [along(pts, s0)] + [p for p, c in zip(pts, cum) if s0 < c < s1] + [along(pts, s1)]
    return keep
def frame_at(p0, d):
    d = d / np.linalg.norm(d)
    up = np.array([0, 1.0, 0]) if abs(d[1]) < 0.9 else np.array([1.0, 0, 0])
    xa = np.cross(up, d); xa /= np.linalg.norm(xa); ya = np.cross(d, xa)
    T = np.eye(4); T[:3, 0], T[:3, 1], T[:3, 2], T[:3, 3] = xa, ya, d, p0; return T
def rj45(p0, d, col):
    T = frame_at(p0, d); parts = []
    h = trimesh.creation.box(extents=[11.7, 13.5, 8.0]); h.apply_translation([0, 0, 4.0]); h.apply_transform(T); parts.append((h, '#c8ccd0'))   # shielded metal shell (the rest is in the jack)
    for z0, z1, r in ((8, 30, 5.2), (30, 38, 4.4), (38, PLUG, 3.6)):   # moulded boot, tapering to the cable
        c = trimesh.creation.cylinder(radius=r, segment=[[0, 0, z0], [0, 0, z1]], sections=16); c.apply_transform(T); parts.append((c, col))
    return parts
def barrel(p0, d, col):
    T = frame_at(p0, d); c = trimesh.creation.cylinder(radius=4.5, segment=[[0, 0, 0], [0, 0, 28]], sections=16); c.apply_transform(T); return [(c, col)]
COL = {'E1': '#1f6fff', 'E2': '#ffc21a', 'E3': '#ff7a1a', 'P': '#c0262b'}
DARK = lambda c: tuple(0.62 * np.array(to_rgb(c)))
def cable_meshes():
    out = []
    for k, pts in cables.items():
        pts = np.array(pts, float); Ltot = np.sum(np.linalg.norm(np.diff(pts, axis=0), axis=1))
        if k[0] == 'E':
            c = COL[k[:2]]
            out.append((tube(cut_route(pts, PLUG, Ltot - PLUG), OD / 2), c))
            for p0, q in ((pts[0], along(pts, 10)), (pts[-1], along(pts[::-1], 10))):
                out += [(m, DARK(c) if cc == c else cc) for m, cc in rj45(p0, q - p0, c)]
        else:
            out.append((tube(cut_route(pts, 28, Ltot), 2.2), COL['P']))
            out += barrel(pts[0], along(pts, 10) - pts[0], '#333333')
    return out
# ---------------- scale bars: 100 mm, black and white every 10 mm, built in 3D
def bar3(p0, d, n=10, step=10.0, w=4.0):
    d = np.array(d, float) / np.linalg.norm(d); out = []
    for i in range(n):
        a = np.array(p0) + d * step * i; b = a + d * step
        T = frame_at(a, d); m = trimesh.creation.box(extents=[w, w, step]); m.apply_translation([0, 0, step / 2]); m.apply_transform(T)
        out.append((m, '#111111' if i % 2 == 0 else '#f4f4f4'))
    return out
SBS = {'front': [((-150, -30, -10), (0, 1, 0)), ((150, -30, -10), (-1, 0, 0)), ((-150, -30, -10), (0, 0, 1))],   # up, across, back; by the front corner
       'back': [((-150, -30, 195), (0, 1, 0)), ((-150, -30, 195), (1, 0, 0)), ((-150, -30, 195), (0, 0, -1))]}  # by the back corner
SB = SBS['front']
def scalebars(which='front'): return [m for p, d in SBS[which] for m in bar3(p, d)]
# ---------------- scene
frame = [trimesh.load(f, force='mesh') for f in sorted(glob.glob(SLIM + '/*.stl'))]
encl, rsp = L('U04-05_Pi5-UPS-Enclosure_2U__x1__PETG.stl'), L('U09_Router-Switch-Panel_1U__x1__PETG.stl')
from build123d import export_stl
import panels_stack as PS
export_stl(PS.pi_ups_enclosure_2u()[2], '/tmp/_lid_assembly_r14.stl', tolerance=0.02, angular_tolerance=0.15)
lid = trimesh.load('/tmp/_lid_assembly_r14.stl', force='mesh')
hoods = []
for name, y0, y1, bot, top in BC.MODS:
    m = trimesh.load(os.path.join(CD, f'{name}__x1__PETG.stl'), force='mesh')
    T = np.eye(4); T[:3, :3] = [[-1, 0, 0], [0, 1, 0], [0, 0, -1]]   # back from the print pose: 180 deg about y
    m.apply_transform(T); b = m.bounds
    m.apply_translation([-(b[0][0] + b[1][0]) / 2, y0 - b[0][1], BC.Z_OUT - b[1][2]]); hoods.append(m)
rin = (-108.0, -2.0, -18.83); sin_ = (4.0, 105.0, -18.83)
def dev_panel(x0, x1, y0, y1, z0, z1, k, n): return bx(-x1, -x0, y0 + k * U + n * U / 2, y1 + k * U + n * U / 2, z0 - FT, z1 - FT)
def scene(cover=False, explode=0.0, bars=True, cables_on=True, drop=()):
    rc = (rin[0] + rin[1]) / 2; sc = (sin_[0] + sin_[1]) / 2
    S = [(f, '#a7adb4') for i, f in enumerate(frame) if i not in drop]
    S += [(panel(encl, 3, 2), '#4f9fe0'), (panel(lid, 3, 2), '#3d7fb8')]
    S += [(m, '#e8833a') for m in unit3('U01-03_B1-Dock-Body_3U__x1__PLA.stl', 0, True)]
    S += [(m, '#59a14f') for m in unit3('U06-08_Screen-7in-Body_3U__x1__PLA.stl', 5, False)]
    S += [(panel(rsp, 8, 1), '#b07aa1')]
    S += [(dev_panel(rc - 52, rc + 52, rin[2] + 0.1, rin[2] + 28, 3.1, 93, 8, 1), '#f2f2f2'),
          (dev_panel(sc - 49.9, sc + 49.9, sin_[2] + 0.1, sin_[2] + 25, 3.1, 101, 8, 1), '#2b2b2b'),
          (dev_panel(73.75, 101.75, -41.0, 39.0, 3.1, 105, 3, 2), '#202020'),
          (bx(-82.5, 82.5, 6.5 * U - 53.5, 6.5 * U + 53.5, -0.5, 7), '#0c1424'),
          (bx(-66, 66, 1.5 * U - 45.5, 1.5 * U + 45.5, 4, 66), '#f4f4f4')]
    if cables_on: S += cable_meshes()
    if cover:
        for h in hoods:
            h = h.copy(); h.apply_translation([0, 0, explode]); S.append((h, '#59606b'))
    if bars: S += scalebars(bars if isinstance(bars, str) else 'front')
    return S
def Rmat(az, el):
    a, e = math.radians(az), math.radians(el)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]])
    return Rx @ Ry
def proj(p, az, el, T):
    v = trimesh.transform_points(np.atleast_2d(p), T) @ Rmat(az, el).T; return v[:, :2]
def render(ax, S, az, el, T, light=(0.4, 0.8, -0.6)):
    R = Rmat(az, el); mirror = np.linalg.det(np.asarray(T)[:3, :3]) < 0
    lv = np.array(light, float); lv /= np.linalg.norm(lv)
    polys, cols, depth = [], [], []
    for m, c in S:
        vv = trimesh.transform_points(m.vertices, T) @ R.T; tri = vv[m.faces]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= (np.linalg.norm(n, axis=1) + 1e-9)[:, None]
        if mirror: n = -n
        keep = n[:, 2] < 0.0
        sh = 0.45 + 0.55 * np.clip(-(n @ lv), 0, 1)
        polys.append(tri[keep][:, :, :2]); cols.append(np.clip(np.array(to_rgb(c))[None] * sh[keep, None], 0, 1)); depth.append(tri[keep][:, :, 2].mean(1))
    polys = np.concatenate(polys); cols = np.concatenate(cols); depth = np.concatenate(depth)
    o = np.argsort(-depth)
    ax.add_collection(PolyCollection(polys[o], facecolors=cols[o], edgecolors=cols[o], linewidths=0.12))
    ax.set_aspect('equal'); ax.autoscale_view(); ax.axis('off')
def bar_labels(ax, az, el, T, side='front'):
    names = ('100 mm up', '100 mm across', '100 mm deep')
    for i in range(3):
        p, d = SBS[side][i]; mid = np.array(p) + 50 * np.array(d, float)
        xy = proj(mid, az, el, T)[0]
        ax.annotate(names[i], xy, xytext=(6, -12), textcoords='offset points', fontsize=7, color='#111')
def flat_bar(ax, x0, y0, n=10, step=10.0, h=4.0, label='100 mm (true scale)'):   # 2D bar for straight-on views
    for i in range(n):
        ax.add_patch(plt.Rectangle((x0 + i * step, y0), step, h, facecolor='#111' if i % 2 == 0 else '#fff', edgecolor='#111', lw=0.5))
    ax.text(x0 + n * step / 2, y0 - 4, label, ha='center', va='top', fontsize=7)
FLIP = np.diag([-1., 1, 1, 1])
LBL = {'E1': 'E1  router to switch, 0.5 m (spare laid as a flat loop)', 'E2': 'E2  switch PoE+ to Pi adapter (F), 0.5 m: powers the Pi',
       'E3': 'E3  switch to Pi network, 0.5 m', 'P1': 'P1  UPS power in', 'P2': 'P2  switch power', 'P3': 'P3  router power'}
FRAC = {'E1': 0.5, 'E2': 0.62, 'E3': 0.8, 'P1': 0.75, 'P2': 0.85, 'P3': 0.85}
def cable_labels(ax, az, el, T, offs, keys=('E1', 'E2', 'E3', 'P1', 'P2', 'P3')):
    for full, pts in cables.items():
        k = full[:2]
        if k not in keys or k not in offs: continue
        pts = np.array(pts, float); Lt = np.sum(np.linalg.norm(np.diff(pts, axis=0), axis=1))
        xy = proj(along(pts, FRAC[k] * Lt), az, el, T)[0]
        col = COL[k] if k[0] == 'E' else COL['P']
        ax.annotate(LBL[k], xy, xytext=offs[k], textcoords='offset points', fontsize=7.5, color='#111', ha='left' if offs[k][0] >= 0 else 'right',
                    bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=col, lw=1.2), arrowprops=dict(arrowstyle='-', color=col, lw=1.2))
R1OFF = {'E1': (70, -10), 'E2': (-60, 40), 'E3': (-60, -40), 'P1': (60, -10), 'P2': (-40, -30), 'P3': (40, 20)}
R3OFF = dict(R1OFF)
footer = 'Cables to scale at full 0.5 m length: UGREEN Cat 6 shielded, 6 mm, stiff 45 mm plug + boot (darker), bends no tighter than 25 mm radius. Grey bars: 100 mm, black/white every 10 mm.'
# R1 straight-on front and back, 2D bars (exact)
fig, axs = plt.subplots(1, 2, figsize=(14, 8.8))
render(axs[0], scene(bars=False), 0, 0, FLIP); flat_bar(axs[0], -140, -45)
render(axs[1], scene(bars=False), 180, 0, FLIP); flat_bar(axs[1], -140, -45)
cable_labels(axs[1], 180, 0, FLIP, R1OFF)
for a in axs: a.set_ylim(-60, 450); a.set_xlim(-160, 160)
for s_, u in [('U9 router + switch', 8.5), ('U6-8 7-inch screen', 7), ('U4-5 Pi 5 + UPS', 4.5), ('U1-3 NIIMBOT B1', 2)]:
    axs[0].text(-158, u * U, s_, fontsize=7, va='center', ha='left', color='#333')
axs[0].set_title('Front, straight on', fontsize=10); axs[1].set_title('Back, straight on, cover off: plugs and bends stand 31 mm out', fontsize=10)
fig.suptitle('R1  Rack stack, 140 mm Slim Cargo frame (orthographic, true scale)\n' + footer, fontsize=9)
fig.savefig(os.path.join(OUT, 'R1_front-and-back_to-scale.png'), dpi=130, bbox_inches='tight'); plt.close(fig)
# R2 3/4 front
fig, ax = plt.subplots(figsize=(10, 11)); az, el = 32, -20
render(ax, scene(cover=True), az, el, FLIP); bar_labels(ax, az, el, FLIP)
ax.set_title('R2  3/4 front with the back cover on\n' + footer, fontsize=8)
fig.savefig(os.path.join(OUT, 'R2_three-quarter-front.png'), dpi=130, bbox_inches='tight'); plt.close(fig)
# R3 3/4 back, cover off: cables and plugs
fig, ax = plt.subplots(figsize=(10, 11)); az, el = 212, -18
render(ax, scene(bars='back'), az, el, FLIP); bar_labels(ax, az, el, FLIP, 'back'); cable_labels(ax, az, el, FLIP, R3OFF)
ax.set_title('R3  3/4 back, cover off: the three 0.5 m network cables and the three power leads\n' + footer, fontsize=8)
fig.savefig(os.path.join(OUT, 'R3_three-quarter-back_cables.png'), dpi=130, bbox_inches='tight'); plt.close(fig)
# R4 back cover: fitted and pulled back
fig, axs = plt.subplots(1, 2, figsize=(15, 9)); az, el = 212, -18
render(axs[0], scene(cover=True, bars='back'), az, el, FLIP); bar_labels(axs[0], az, el, FLIP, 'back')
axs[0].set_title('Fitted: three hoods, 37.4 mm deep, 12 x M5 x 12 into the rear rail inserts', fontsize=9)
render(axs[1], scene(cover=True, explode=110, bars=False), az, el, FLIP)   # same scale as the left view; the bars would sit behind the pulled-back cover
axs[1].set_title('Pulled 110 mm back: screw towers, ribs, and the notches the power leads drop into', fontsize=9)
fig.suptitle('R4  Back cover for the 140 mm frame\n' + footer, fontsize=9)
fig.savefig(os.path.join(OUT, 'R4_back-cover.png'), dpi=130, bbox_inches='tight'); plt.close(fig)
# R5 side section, true scale, with dimensions: near side of the frame left off, cover cut at the middle
near = [i for i, f in enumerate(frame) if f.bounds[0][0] > 0]   # rack +x = left side; we look from +x
S = scene(cover=False, bars=False, drop=near)
for h in hoods:
    hh = trimesh.intersections.slice_mesh_plane(h, plane_normal=[-1, 0, 0], plane_origin=[0, 0, 0], cap=True); S.append((hh, '#59606b'))
Tside = np.eye(4); fig, ax = plt.subplots(figsize=(9, 12)); az, el = 90, 0
render(ax, S, az, el, Tside)
def P2(p): return proj(p, az, el, Tside)[0]
def dim(z0, z1, y, txt, dy=0):
    a, b = P2((0, y, z0)), P2((0, y, z1))
    ax.annotate('', a, b, arrowprops=dict(arrowstyle='<->', lw=0.8)); ax.text((a[0] + b[0]) / 2, a[1] + 4 + dy, txt, ha='center', fontsize=7)
dim(0, BC.D, 480, 'frame 140'); dim(0, 171, 500, 'deepest cable 171'); dim(0, BC.Z_OUT, 520, f'with cover {BC.Z_OUT:.1f}')
for k in ('E1', 'E2', 'E3'):
    pts = [v for kk, v in cables.items() if kk.startswith(k)][0]
    a, b = P2(pts[0]), P2(along(pts, PLUG))
    ax.plot([a[0], b[0]], [a[1], b[1]], color='k', lw=0.6)
ax.annotate('stiff plug + boot, 45 mm (darker)', P2((0, 372, 120)), xytext=P2((0, 458, -60)), fontsize=7, arrowprops=dict(arrowstyle='->', lw=0.6))
ax.annotate('bend, R 25 mm', P2((0, 345, 165)), xytext=P2((0, 300, 200)), fontsize=7, arrowprops=dict(arrowstyle='->', lw=0.6))
ax.annotate('cover: 4 mm past the deepest cable', P2((0, 250, 176)), xytext=P2((0, 200, 200)), fontsize=7, arrowprops=dict(arrowstyle='->', lw=0.6))
flat_bar(ax, P2((0, 0, 0))[0], -48)
ax.set_ylim(-70, 545); ax.set_title('R5  Side section, true scale (near side of the frame left off, cover cut in half)\n' + footer, fontsize=8)
fig.savefig(os.path.join(OUT, 'R5_side-section_cables-and-cover.png'), dpi=140, bbox_inches='tight'); plt.close(fig)
# R6 suitcase, cover on and cables plugged in
IL, IW, IH, WALL, FOAM = 510.0, 360.0, 210.0, 12.0, 12.0; half = IH / 2
S = scene(cover=True, bars=False)
allv = np.concatenate([m.vertices for m, _ in S]); lo, hi = allv.min(0), allv.max(0); size = hi - lo
T = np.eye(4); T[:3, :3] = [[0, 1, 0], [-1, 0, 0], [0, 0, 1]]
T[:3, 3] = [(IL - size[1]) / 2 - lo[1], (IW - size[0]) / 2 + hi[0], FOAM - lo[2]]
SS = [(bx(-WALL, IL + WALL, -WALL, IW + WALL, -WALL, 0), '#3a4a5c'), (bx(-WALL, 0, -WALL, IW + WALL, 0, half), '#3a4a5c'),
      (bx(IL, IL + WALL, -WALL, IW + WALL, 0, half), '#3a4a5c'), (bx(0, IL, -WALL, 0, 0, 40), '#3a4a5c'),
      (bx(0, IL, IW, IW + WALL, 0, half), '#3a4a5c'), (bx(0, IL, 0, IW, 0, FOAM), '#c9c2b4')]
H = np.eye(4); H[:3, :3] = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]; H[:3, 3] = [0, IW, 2 * half]
Rh = trimesh.transformations.rotation_matrix(math.radians(-105), [1, 0, 0], point=[0, IW + WALL, half])
for m, c in [(bx(-WALL, IL + WALL, -WALL, IW + WALL, -WALL, 0), '#3a4a5c'), (bx(-WALL, 0, -WALL, IW + WALL, 0, half), '#3a4a5c'),
             (bx(IL, IL + WALL, -WALL, IW + WALL, 0, half), '#3a4a5c'), (bx(0, IL, -WALL, 0, 0, half), '#3a4a5c'),
             (bx(0, IL, IW, IW + WALL, 0, half), '#3a4a5c'), (bx(0, IL, 0, IW, 0, FOAM), '#c9c2b4')]:
    m.apply_transform(H); m.apply_transform(Rh); SS.append((m, c))
for m, c in S:
    q = m.copy(); q.apply_transform(T); SS.append((q, c))
SS += bar3((12, 14, FOAM + 2), (1, 0, 0)) + bar3((12, 14, FOAM + 2), (0, 0, 1))
Tv = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)
fig, ax = plt.subplots(figsize=(12, 9)); az, el = 12, -38
render(ax, SS, az, el, Tv)
for p, t in (((62, 14, FOAM + 2), '100 mm'), ((12, 14, FOAM + 52), '100 mm')):
    ax.annotate(t, proj(p, az, el, Tv)[0], xytext=(4, -12), textcoords='offset points', fontsize=7)
ax.set_title(f'R6  Generic carry-on (51 x 36 x 21 cm inside), rack face down on {FOAM:.0f} mm foam, cover on, cables left plugged in\n'
             f'{size[1]:.0f} x {size[0]:.0f} x {size[2]:.0f} mm: {IL - size[1]:.0f} mm spare along, {IW - size[0]:.0f} across, '
             f'{IH - FOAM - size[2]:.0f} mm above the cover. Cover off and cables out: about 45 mm above.', fontsize=8)
fig.savefig(os.path.join(OUT, 'R6_in-carry-on-suitcase.png'), dpi=130, bbox_inches='tight'); plt.close(fig)
print('rack size', size.round(1))
