# Renders for the screen stack. Usage: python3 render_screen_stack.py REPO_ROOT OUT_DIR [cables.json]
import sys, os, glob, json, math, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
ROOT, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(ROOT, '04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source'))
P = os.path.join(ROOT, '01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/1_STL_parts')
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE/10_Slim_Cargo_Rack_140mm/STL_for_printing/in_rack_coords')
U, FT = 44.45, 3.0
import panels_stack as PS
cables = json.load(open(sys.argv[3] if len(sys.argv) > 3 else '/tmp/work/r11/parts/cables.json'))  # written by check_screen_stack.py
def L(f): return trimesh.load(os.path.join(P, f), force='mesh')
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
def bx(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)]); m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); return m
def tube(pts, r=3.0):
    segs = []
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = np.array(a), np.array(b)
        if np.linalg.norm(b - a) < 0.5: continue
        segs.append(trimesh.creation.cylinder(radius=r, segment=[a, b], sections=10))
    for p in pts[1:-1]:
        s = trimesh.creation.icosphere(1, radius=r); s.apply_translation(p); segs.append(s)
    return trimesh.util.concatenate(segs)
frame = trimesh.util.concatenate([trimesh.load(f, force='mesh') for f in sorted(glob.glob(SLIM + '/*.stl'))])
encl, rsp = L('U04-05_Pi5-UPS-Enclosure_2U__x1__PETG.stl'), L('U09_Router-Switch-Panel_1U__x1__PETG.stl')
from build123d import export_stl
export_stl(PS.pi_ups_enclosure_2u()[2], '/tmp/_lid_assembly.stl', tolerance=0.02, angular_tolerance=0.15)
lid = trimesh.load('/tmp/_lid_assembly.stl', force='mesh')   # the lid where it sits on the enclosure
# device boxes in panel coords (from panels_stack), placed like their panel
rin = (-108.0, -2.0, -18.83); sin_ = (4.0, 105.0, -18.83)
def dev_panel(x0, x1, y0, y1, z0, z1, k, n): return bx(-x1, -x0, y0 + k * U + n * U / 2, y1 + k * U + n * U / 2, z0 - FT, z1 - FT)
def scene(layout='B'):
    pi, b1 = 3, 0          # Pi + UPS at U4-5, B1 at U1-3
    rc = (rin[0] + rin[1]) / 2; sc = (sin_[0] + sin_[1]) / 2
    S = [(frame, '#a7adb4')]
    S += [(panel(encl, pi, 2), '#4f9fe0'), (panel(lid, pi, 2), '#3d7fb8')]
    S += [(m, '#e8833a') for m in unit3('U01-03_B1-Dock-Body_3U__x1__PLA.stl', b1, True)]
    S += [(m, '#59a14f') for m in unit3('U06-08_Screen-7in-Body_3U__x1__PLA.stl', 5, False)]
    S += [(panel(rsp, 8, 1), '#b07aa1')]
    S += [(dev_panel(rc - 52, rc + 52, rin[2] + 0.1, rin[2] + 28, 3.1, 93, 8, 1), '#f2f2f2'),     # router, white
          (dev_panel(sc - 49.9, sc + 49.9, sin_[2] + 0.1, sin_[2] + 25, 3.1, 101, 8, 1), '#2b2b2b'),  # switch, turned round: ports at the back
          (dev_panel(73.75, 101.75, -41.0, 39.0, 3.1, 105, pi, 2), '#202020'),                      # UPS on edge, sockets at the back
          (bx(-82.5, 82.5, 6.5 * U - 53.5, 6.5 * U + 53.5, -0.5, 7), '#0c1424'),    # screen glass
          (bx(-66, 66, b1 * U + 1.5 * U - 45.5, b1 * U + 1.5 * U + 45.5, 4, 66), '#f4f4f4')]        # B1 printer
    COL = {'E1': '#1f6fff', 'E2': '#ffc21a', 'E3': '#ff7a1a', 'P1': '#d62728', 'P2': '#d62728', 'P3': '#d62728'}
    for k, pts in cables.items():
        S += [(tube(pts, 3.0 if k[0] == 'E' else 2.2), COL.get(k[:2], '#888888'))]
    return S
def render(ax, S, az, el, T=None, light=(0.4, 0.8, -0.6), alpha=1.0):
    a, e = math.radians(az), math.radians(el)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]])
    R = Rx @ Ry
    mirror = T is not None and np.linalg.det(np.asarray(T)[:3, :3]) < 0
    lv = np.array(light, float); lv /= np.linalg.norm(lv)
    polys, cols, depth = [], [], []
    for m, c in S:
        v = m.vertices if T is None else trimesh.transform_points(m.vertices, T)
        vv = v @ R.T
        tri = vv[m.faces]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nl = np.linalg.norm(n, axis=1) + 1e-9; n /= nl[:, None]
        if mirror: n = -n
        keep = n[:, 2] < 0.0   # facing the camera (camera looks along +z)
        sh = 0.45 + 0.55 * np.clip(-(n @ lv), 0, 1)
        base = np.array(to_rgb(c))
        polys.append(tri[keep][:, :, :2] * [1, 1]); cols.append(np.clip(base[None] * sh[keep, None], 0, 1)); depth.append(tri[keep][:, :, 2].mean(1))
    polys = np.concatenate(polys); cols = np.concatenate(cols); depth = np.concatenate(depth)
    o = np.argsort(-depth)
    ax.add_collection(PolyCollection(polys[o], facecolors=cols[o], edgecolors=cols[o], linewidths=0.15))
    ax.set_aspect('equal'); ax.autoscale_view(); ax.axis('off')
# camera: looks along +z of the view frame. Rack front faces -z, so az=180 looks at the front; flip x for a non-mirrored picture
FLIP = np.diag([-1, 1, 1, 1])    # rack +x is LEFT seen from the front; the screen frame is (right, up, away)
labels = [('U9  router + switch, ports at the back', 8.5), ('U6-8  7-inch screen', 7), ('U4-5  Pi 5 + AI HAT+ 2, UPS beside it', 4.5), ('U1-3  NIIMBOT B1 dock', 2)]
fig, axs = plt.subplots(1, 2, figsize=(13, 8.5))
render(axs[0], scene(), 0, 0, T=FLIP)
for s_, u in labels: axs[0].text(150, u * U, s_, fontsize=8, va='center')
axs[0].set_xlim(-150, 360); axs[0].set_title('Front: no cables, only the faces, lights and the microSD slot', fontsize=10)
render(axs[1], scene(), 180, 0, T=FLIP)
axs[1].set_title('Back: blue router-switch, yellow PoE to adapter (F), orange Pi network, red power', fontsize=10)
fig.suptitle('10-inch Slim Cargo rack with every cable at the back. Pi in the middle so the 0.5 m cables reach; the Pi runs on PoE.', fontsize=11)
fig.savefig(os.path.join(OUT, 'R1_front-and-back.png'), dpi=120, bbox_inches='tight'); plt.close(fig)
fig, ax = plt.subplots(figsize=(10, 11))
render(ax, scene(), 32, -20, T=FLIP)
ax.set_title('Rack stack with the screen, 3/4 front view: clean front, cables all behind', fontsize=11)
fig.savefig(os.path.join(OUT, 'R2_three-quarter.png'), dpi=120, bbox_inches='tight'); plt.close(fig)
fig, ax = plt.subplots(figsize=(10, 11))
render(ax, scene(), 212, -18, T=FLIP)
ax.set_title('From the back: 3 Ethernet cables (blue, yellow PoE, orange) and 3 power leads (red) down the back corners', fontsize=11)
fig.savefig(os.path.join(OUT, 'R3_back-three-quarter.png'), dpi=120, bbox_inches='tight'); plt.close(fig)
# ---------------- suitcase: generic 55 x 40 x 23 cm carry-on, inside 51 x 36 x 21, clamshell (two halves of 10.5 cm)
IL, IW, IH, WALL = 510.0, 360.0, 210.0, 12.0
half = IH / 2
S = scene()
allv = np.concatenate([m.vertices for m, _ in S]); lo, hi = allv.min(0), allv.max(0)
FOAM = 12.0
# rack on its FRONT (the back has the plugs): rack y -> suitcase X (length), rack x -> -Y, rack z (back = +z) -> up
T = np.eye(4); T[:3, :3] = [[0, 1, 0], [-1, 0, 0], [0, 0, 1]]
cx = (IL - (hi[1] - lo[1])) / 2 - lo[1]; cy = (IW - (hi[0] - lo[0])) / 2 + hi[0]; cz = FOAM - lo[2]
T[:3, 3] = [cx, cy, cz]
size = hi - lo
shell = [bx(-WALL, IL + WALL, -WALL, IW + WALL, -WALL, 0), bx(-WALL, 0, -WALL, IW + WALL, 0, half), bx(IL, IL + WALL, -WALL, IW + WALL, 0, half),
         bx(0, IL, -WALL, 0, 0, half)]   # near long wall left low so you can see in; it is drawn cut down below
nearwall = bx(0, IL, -WALL, 0, 0, 40)
backwall = bx(0, IL, IW, IW + WALL, 0, half)
foam = [bx(0, IL, 0, IW, 0, FOAM)]
# lid: other half, hinged on the back edge (Y = IW + WALL, Z = half), opened 105 deg
lidp = [bx(-WALL, IL + WALL, -WALL, IW + WALL, -WALL, 0), bx(-WALL, 0, -WALL, IW + WALL, 0, half), bx(IL, IL + WALL, -WALL, IW + WALL, 0, half), bx(0, IL, -WALL, 0, 0, half), bx(0, IL, IW, IW + WALL, 0, half)]
H = np.eye(4); H[:3, :3] = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]; H[:3, 3] = [0, IW, 2 * half]   # lid closed over the base
ang = math.radians(-105)
Rh = trimesh.transformations.rotation_matrix(ang, [1, 0, 0], point=[0, IW + WALL, half])
lidm = []
for m in lidp:
    m = m.copy(); m.apply_transform(H); m.apply_transform(Rh); lidm.append(m)
lidfoam = bx(0, IL, 0, IW, 0, FOAM); lidfoam.apply_transform(H); lidfoam.apply_transform(Rh)
SS = [(m, '#3a4a5c') for m in shell[:3]] + [(nearwall, '#3a4a5c'), (backwall, '#3a4a5c')] + [(f, '#c9c2b4') for f in foam] + \
     [(m, '#3a4a5c') for m in lidm] + [(lidfoam, '#c9c2b4')]
for m, c in S:
    q = m.copy(); q.apply_transform(T); SS.append((q, c))
fig, ax = plt.subplots(figsize=(12, 9))
render(ax, SS, 12, -38, T=np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float))
rack_h = size[2] + 0  # depth incl. back plugs
txt = (f'Generic carry-on clamshell (about 55 x 40 x 23 cm outside, 51 x 36 x 21 cm inside). '
       f'The rack lies face down on {FOAM:.0f} mm foam: {size[1]:.0f} x {size[0]:.0f} mm, {size[2]:.0f} mm tall with the back plugs and cable loops.\n'
       f'Room left: {IL - size[1]:.0f} mm along the length, {IW - size[0]:.0f} mm across, and {IH - size[2] - FOAM:.0f} mm between the back plugs and the shut lid for soft foam.')
ax.set_title('Slim rack packed in a carry-on suitcase (lid open, near wall cut low to see in)\n' + txt, fontsize=9)
fig.savefig(os.path.join(OUT, 'R4_in-carry-on-suitcase.png'), dpi=120, bbox_inches='tight'); plt.close(fig)
print('rack size x,y,z', size.round(1), 'lo', lo.round(1), 'hi', hi.round(1))
