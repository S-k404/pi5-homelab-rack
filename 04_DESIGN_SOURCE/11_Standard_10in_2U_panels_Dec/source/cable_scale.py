# To-scale check of Shamit's 0.5 m UGREEN Cat 6 shielded cables (straight RJ45 plugs) in the 10-inch rack stack.
# Usage: python3 cable_scale.py REPO_ROOT CABLES_JSON OUT_DIR [RACK_DEPTH ...]
#
# Cable model (estimates, see CABLE below): a straight shielded RJ45 plug plus its moulded boot is stiff for PLUG mm
# straight out of the jack, then the cable bends no tighter than BEND_R (centre line), OD thick. Every data cable leaves
# its jack along +z (backwards), so the deepest part of the rack is: jack face + PLUG + BEND_R + OD/2.
# The routes are rebuilt from the jack points that check_screen_stack.py writes (cables.json), with real fillets.
import sys, os, glob, json, math, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Polygon as MPoly, Rectangle
from shapely.geometry import LineString
ROOT, CJ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
DEPTHS = [float(a) for a in sys.argv[4:]] or [140.0]
os.makedirs(OUT, exist_ok=True)
U, FT = 44.45, 3.0
CABLE = dict(name='UGREEN Cat 6 shielded (STP), 0.5 m, straight RJ45 plugs', length=500.0, PLUG=45.0, OD=6.0, BEND_R=25.0,
             note='UGREEN publishes no plug or bend figures for this cable. Estimates: shielded RJ45 plug about 21 mm plus a moulded '
                  'boot about 20 mm, stiff for 45 mm out of the jack (the jack also swallows about 15 mm of the 21 mm plug, which '
                  'is already counted in the jack face position); cable about 6 mm across; bend no tighter than 4 x OD = 24 mm '
                  '(the TIA-568 limit for patch cords), taken as 25.')
PLUG, OD, R = CABLE['PLUG'], CABLE['OD'], CABLE['BEND_R']
raw = json.load(open(CJ))
lines, counts = [], {'PASS': 0, 'FAIL': 0, 'INFO': 0}
def rep(s, what, detail=''):
    counts[s] += 1; lines.append(f"{s:5} {what}" + (f"  ({detail})" if detail else ''))

def fillet(pts, r, n=12):
    """Round each corner of a polyline with radius r (clamped to half the shorter neighbouring leg). Returns
    the sampled points and the smallest radius actually used."""
    pts = [np.array(p, float) for p in pts]
    def turn(i):
        if i <= 0 or i >= len(pts) - 1: return 0.0
        u, v = pts[i] - pts[i - 1], pts[i + 1] - pts[i]
        if np.linalg.norm(u) < 1e-6 or np.linalg.norm(v) < 1e-6: return 0.0
        return math.acos(max(-1, min(1, float(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))))
    out, rmin = [pts[0]], 1e9
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        u, v = b - a, c - b
        lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        if lu < 1e-6 or lv < 1e-6: continue
        u, v = u / lu, v / lv
        ang = math.acos(max(-1, min(1, float(u @ v))))
        if ang < 1e-3: out.append(b); continue
        t = math.tan(ang / 2)
        ru = min(r, (lu / 2 if turn(i - 1) > 1e-3 else lu) / t, (lv / 2 if turn(i + 1) > 1e-3 else lv) / t)
        rmin = min(rmin, ru)
        d = ru * t
        p0, p1 = b - u * d, b + v * d
        nrm = v - u; nrm /= np.linalg.norm(nrm)
        ctr = b + nrm * (ru / math.cos(ang / 2))
        e0, e1 = p0 - ctr, p1 - ctr
        for k in range(n + 1):
            s = k / n
            w = (math.sin((1 - s) * ang) * e0 + math.sin(s * ang) * e1) / math.sin(ang)
            out.append(ctr + w)
    out.append(pts[-1])
    return out, rmin
def length(p): return sum(float(np.linalg.norm(np.array(p[i + 1]) - np.array(p[i]))) for i in range(len(p) - 1))

# jack points (start = switch or router jack, end = the other jack); every jack faces +z
J = {}
for k, v in raw.items():
    if k.startswith('E'): J[k] = (np.array(v[0]), np.array(v[-1]))
deepest_face = max(max(a[2], b[2]) for a, b in J.values())
Z_RUN = deepest_face + PLUG + R                       # one run plane for all three data cables (neat and enough)
NEED = Z_RUN + OD / 2
lines.append(f'== To-scale check: {CABLE["name"]} ==')
lines.append('      ' + CABLE['note'])
lines.append(f'      Used: plug + boot {PLUG:.0f} mm straight, bend radius {R:.0f} mm (centre line), cable {OD:.0f} mm, length {CABLE["length"] / 1000:.1f} m.')
lines.append(f'      Rack frame: z = 0 at the front rails, z grows to the back. Jack faces (from the panels): router {J["E1_router-to-switch"][0][2]:.0f}, '
             f'switch {J["E1_router-to-switch"][1][2]:.0f}, Pi / adapter (F) {J["E2_switch-PoE-to-adapter-F"][1][2]:.0f}.')
lines.append('')
routes = {}
for k, (a, b) in J.items():
    if k.startswith('E1'):
        poly = [a, a + [0, 0, PLUG], (a[0], a[1], Z_RUN), (b[0], b[1], Z_RUN), b + [0, 0, PLUG], b]
    else:
        raw_dip = b[1] - raw[k][3][1] if len(raw[k]) == 7 else 0.0
        if abs(a[0] - b[0]) < 2 * R + 1 and abs(raw_dip) < 0.5:   # nearly straight down: no sideways jog, the cable just leans a little
            poly = [a, a + [0, 0, PLUG], (a[0], a[1], Z_RUN), (b[0], b[1], Z_RUN), b + [0, 0, PLUG], b]
        else:
            dip = raw_dip                       # keep the low (or high) point the stack routing chose
            poly = [a, a + [0, 0, PLUG], (a[0], a[1], Z_RUN), (a[0], b[1] - dip, Z_RUN), (b[0], b[1], Z_RUN), b + [0, 0, PLUG], b]
    pts, rmin = fillet(poly, R)
    routes[k] = pts
    L = length(pts)
    slack = CABLE['length'] - L
    rep('PASS' if rmin >= R - 0.5 else 'FAIL', f'{k}: every bend at least {R:.0f} mm radius', f'tightest {rmin:.1f} mm')
    rep('PASS' if slack >= 0 else 'FAIL', f'{k}: 0.5 m is long enough with real plugs and bends',
        f'route {L:.0f} mm, {slack:.0f} mm spare to tuck in a loop (a loop needs about {2 * R:.0f} mm across)')
from shapely.geometry import LineString as LS3
def mind(p, q):
    A = np.array(p); B = np.array(q); best = 1e9
    for i in range(0, len(A), 1):
        best = min(best, float(np.min(np.linalg.norm(B - A[i], axis=1))))
    return best
def dense(p, step=1.0):
    out = []
    for i in range(len(p) - 1):
        a, b = np.array(p[i]), np.array(p[i + 1]); n = max(1, int(np.linalg.norm(b - a) / step))
        out += [a + (b - a) * t / n for t in range(n)]
    return out + [np.array(p[-1])]
ks = list(routes)
for i, k1 in enumerate(ks):
    for k2 in ks[i + 1:]:
        d = mind(dense(routes[k1][2:-2]), dense(routes[k2][2:-2])) - OD
        rep('PASS' if d >= 0.5 else 'FAIL', f'{k1[:2]} and {k2[:2]} keep apart behind the plugs', f'{d:.1f} mm between the cable surfaces at the closest point')
lines.append('')
lines.append(f'      Deepest point of the data cables: {NEED:.0f} mm behind the front rails '
             f'(jack {deepest_face:.0f} + plug {PLUG:.0f} + bend {R:.0f} + half the cable {OD / 2:.0f}).')
for D in DEPTHS:
    proud = NEED - D
    rep('PASS' if proud <= 0 else 'INFO', f'rack {D:.0f} mm deep: straight shielded plugs stay inside',
        'yes' if proud <= 0 else f'no: the plug boots and bends stand {proud:.0f} mm out of the back of the frame')
# the screen: is it in the way?
SCREEN_Z = (-3.0, 27.0); SCREEN_Y = (5 * U, 8 * U)
gap = min(min(p[2] for p in routes[k] if SCREEN_Y[0] <= p[1] <= SCREEN_Y[1]) for k in routes if any(SCREEN_Y[0] <= p[1] <= SCREEN_Y[1] for p in routes[k])) - OD / 2 - SCREEN_Z[1]
rep('PASS' if gap > 0 else 'FAIL', 'the screen (U6-8, 30 mm deep at the front) is not in the way of the cables that pass behind it',
    f'{gap:.0f} mm between the back of the screen module and the nearest cable')
# angled-plug alternative (a purchase): 90-degree up/down plugs stand about 25 mm out of the jack, cable runs flat on the back
ANG = 25.0
rep('INFO', 'if the cables had 90-degree (up or down angled) plugs instead', f'deepest point about {deepest_face + ANG + OD / 2:.0f} mm: inside a 140 mm rack')
json.dump({k: [list(map(float, p)) for p in v] for k, v in routes.items()}, open(os.path.join(OUT, 'cables_to_scale.json'), 'w'), indent=1)

# ------------------------------------------------------------------ to-scale drawings
P = os.path.join(ROOT, '01_PRINT_FILES/9_RACK_STACK_SCREEN_12DEC/1_STL_parts')
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE/10_Slim_Cargo_Rack_140mm/STL_for_printing/in_rack_coords')
def Lm(f): return trimesh.load(os.path.join(P, f), force='mesh')
def panel(m, k, n):
    m = m.copy(); m.apply_transform(np.diag([-1, 1, 1, 1])); m.apply_translation([0, k * U + n * U / 2, -FT]); return m
def unit3(body, k, turn):
    b = Lm(body)
    if turn:
        T = np.eye(4); T[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]; b.apply_transform(T); b.apply_translation([-107, -65, 95])
    else:
        b.apply_translation([-107, -65, 0])
    b.apply_translation([0, k * U + 1.5 * U, -FT]); return b
def bx(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)]); m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); return m
frame = trimesh.util.concatenate([trimesh.load(f, force='mesh') for f in sorted(glob.glob(SLIM + '/*.stl'))])
rin = (-108.0, -2.0, -18.83); sin_ = (4.0, 105.0, -18.83)
def dev(x0, x1, y0, y1, z0, z1, k, n): return bx(-x1, -x0, y0 + k * U + n * U / 2, y1 + k * U + n * U / 2, z0 - FT, z1 - FT)
rc, sc = (rin[0] + rin[1]) / 2, (sin_[0] + sin_[1]) / 2
OBJ = [('rack frame (140 mm)', frame, '#c4c9cf'),
       ('Pi enclosure + UPS', panel(Lm('U04-05_Pi5-UPS-Enclosure_2U__x1__PETG.stl'), 3, 2), '#4f9fe0'),
       ('B1 dock', unit3('U01-03_B1-Dock-Body_3U__x1__PLA.stl', 0, True), '#e8833a'),
       ('7-inch screen module', unit3('U06-08_Screen-7in-Body_3U__x1__PLA.stl', 5, False), '#59a14f'),
       ('router + switch panel', panel(Lm('U09_Router-Switch-Panel_1U__x1__PETG.stl'), 8, 1), '#b07aa1'),
       ('router', dev(rc - 52, rc + 52, rin[2] + 0.1, rin[2] + 28, 3.1, 93, 8, 1), '#dddddd'),
       ('switch', dev(sc - 49.9, sc + 49.9, sin_[2] + 0.1, sin_[2] + 25, 3.1, 101, 8, 1), '#444444'),
       ('UPS', dev(73.75, 101.75, -41.0, 39.0, 3.1, 105, 3, 2), '#303030')]
COL = {'E1': '#1f6fff', 'E2': '#e0a800', 'E3': '#ff7a1a'}
def silhouette(ax, m, c, i, j, alpha=0.55, z=1):
    tri = m.vertices[m.faces][:, :, [i, j]]
    ax.add_collection(PolyCollection(tri, facecolors=c, edgecolors=c, linewidths=0.05, alpha=alpha, zorder=z))
def band(ax, pts, i, j, c, z=5):
    ls = LineString([(p[i], p[j]) for p in pts])
    poly = ls.buffer(OD / 2, cap_style=2, join_style=1)
    for g in getattr(poly, 'geoms', [poly]):
        ax.add_patch(MPoly(np.array(g.exterior.coords), closed=True, fc=c, ec='k', lw=0.4, zorder=z))
def plugs(ax, a, i, j, c, sgn=1):
    """plug + boot as a 12 x PLUG block straight out of the jack, drawn in the (i, j) plane with z one of them"""
    if i == 2:  # z horizontal
        ax.add_patch(Rectangle((a[2], a[j] - 6), PLUG, 12, fc=c, ec='k', lw=0.6, alpha=0.95, zorder=6))
    else:
        ax.add_patch(Rectangle((a[i] - 6, a[2]), 12, PLUG, fc=c, ec='k', lw=0.6, alpha=0.95, zorder=6))

fig = plt.figure(figsize=(17, 11))
g = fig.add_gridspec(2, 2, width_ratios=[1.05, 1], height_ratios=[1, 0.62])
# 1) side view, looking at the rack's right side: z (front -> back) across, y up
ax = fig.add_subplot(g[:, 0])
for nm, m, c in OBJ: silhouette(ax, m, c, 2, 1, alpha=0.35 if nm.startswith('rack') else 0.6)
for k, pts in routes.items():
    band(ax, pts, 2, 1, COL[k[:2]])
    for jck in J[k]: plugs(ax, jck, 2, 1, COL[k[:2]])
for D, ls_ in zip(DEPTHS, ('-', '--', ':')):
    ax.axvline(D, color='k', ls=ls_, lw=1.2); ax.text(D + 1, 455, f'{D:.0f} mm', fontsize=9, rotation=90, va='top')
ax.axvline(NEED, color='#c00000', lw=1.6); ax.text(NEED + 2, 120, f'straight cables need {NEED:.0f} mm', color='#c00000', fontsize=9, rotation=90, va='top')
ax.add_patch(Rectangle((SCREEN_Z[0], SCREEN_Y[0]), 30, SCREEN_Y[1] - SCREEN_Y[0], fill=False, ec='#2d7d2d', lw=1.5, ls='--', zorder=7))
ax.text(30, SCREEN_Y[1] - 8, 'screen module\n30 mm deep', color='#2d7d2d', fontsize=9, va='top')
for s_, u in (('U9 router + switch', 8.5), ('U6-8 screen', 7), ('U4-5 Pi + UPS', 4.5), ('U1-3 B1', 1.5)):
    ax.text(-58, u * U, s_, fontsize=9, va='center')
ax.set_xlim(-60, 200); ax.set_ylim(-5, 460); ax.set_aspect('equal'); ax.grid(True, lw=0.3, alpha=0.5)
ax.set_xlabel('mm from the front rails (front on the left, back on the right)'); ax.set_ylabel('mm from the bottom of U1')
ax.set_title('Side view, true scale. Coloured blocks = plug + boot (45 mm), then a 25 mm bend', fontsize=10)
# 2) back view: x across (seen from the back), y up; the screen outline dashed
ax = fig.add_subplot(g[0, 1])
for nm, m, c in OBJ:
    if not nm.startswith('rack'): silhouette(ax, m, c, 0, 1, alpha=0.45)
silhouette(ax, frame, '#c4c9cf', 0, 1, alpha=0.25)
for k, pts in routes.items(): band(ax, pts, 0, 1, COL[k[:2]])
ax.add_patch(Rectangle((-107, SCREEN_Y[0] + 3), 214, SCREEN_Y[1] - SCREEN_Y[0] - 6, fill=False, ec='#2d7d2d', lw=1.5, ls='--', zorder=7))
ax.text(0, 6.5 * U, 'screen is at the FRONT,\nthe cables pass about 140 mm behind it', ha='center', va='center', fontsize=9, color='#2d7d2d', zorder=8,
        bbox=dict(fc='white', ec='none', alpha=0.8))
ax.set_xlim(150, -150); ax.set_ylim(-5, 460); ax.set_aspect('equal'); ax.grid(True, lw=0.3, alpha=0.5)
ax.set_title('Back view, true scale: blue router-switch, yellow PoE to adapter (F), orange Pi network', fontsize=10)
# 3) top view of U9: router and switch jacks and E1's U-turn
ax = fig.add_subplot(g[1, 1])
for nm, m, c in OBJ:
    if nm in ('router', 'switch', 'router + switch panel'): silhouette(ax, m, c, 0, 2, alpha=0.5)
for k, pts in routes.items():
    sel = [p for p in pts if p[1] > 300]
    if len(sel) > 1: band(ax, sel, 0, 2, COL[k[:2]])
    for jck in J[k]:
        if jck[1] > 300: plugs(ax, jck, 0, 2, COL[k[:2]])
for D, ls_ in zip(DEPTHS, ('-', '--', ':')): ax.axhline(D, color='k', ls=ls_, lw=1.2)
ax.axhline(NEED, color='#c00000', lw=1.6)
ax.set_xlim(130, -130); ax.set_ylim(-10, 190); ax.set_aspect('equal'); ax.grid(True, lw=0.3, alpha=0.5)
ax.set_title('Top view of U9 (back at the top): the short router-switch cable turns round in a 25 mm U', fontsize=10)
fig.suptitle(f'Your 0.5 m UGREEN Cat 6 shielded cables to scale: they reach, and they pass the screen easily, '
             f'but straight plugs + bends need {NEED:.0f} mm of depth', fontsize=12)
fig.savefig(os.path.join(OUT, 'R5_cables-to-scale.png'), dpi=110, bbox_inches='tight'); plt.close(fig)
lines.append('')
lines.append(f"{counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['INFO']} INFO")
open(os.path.join(OUT, 'VERIFICATION_cables-to-scale_12Dec.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
