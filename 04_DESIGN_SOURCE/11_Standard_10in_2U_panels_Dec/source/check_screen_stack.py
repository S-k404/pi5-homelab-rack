"""12 Dec, second stack: router + switch side by side at U9, the 7-inch screen kept, the UPS beside the Pi.

Usage: python3 check_screen_stack.py REPO_ROOT OUT_PARTS_DIR
Layout A (as asked):  U9 router + switch, U6-8 screen, U3-5 B1 dock, U1-2 Pi enclosure + UPS
Layout B (cables):    U9 router + switch, U6-8 screen, U4-5 Pi enclosure + UPS, U1-3 B1 dock
Builds the two new parts (panels_stack.py), writes STL + 3MF + STEP into OUT_PARTS_DIR, checks the parts against the
real device sizes, the Slim Cargo rack, U spans, screws, the 320 mm bed and the 0.5 m patch cables, and writes
03_CHECKS/VERIFICATION_screen-stack_12Dec.txt. It also writes cables.json (cable paths in rack coordinates) for the renders.
"""
import os, sys, glob, json, tempfile, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from build123d import *
import trimesh, numpy as np
from manifold3d import Manifold, Mesh
import panels_stack as PS
import case_ai_hat2 as C
from panels import box, cyl_y, FACE_T
from panels10 import STD_EAR_X, U

ROOT, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
DS = os.path.join(ROOT, '04_DESIGN_SOURCE', '11_Standard_10in_2U_panels_Dec')
lines, counts = [], {'PASS': 0, 'FAIL': 0, 'INFO': 0}
def rep(s, what, detail=''):
    counts[s] += 1; lines.append(f"{s:5} {what}" + (f"  ({detail})" if detail else ''))
def vol(a, b):
    try:
        i = a & b; return sum(s.volume for s in i.solids()) if i else 0.0
    except Exception:
        return 0.0
def to_mesh(p):
    f = tempfile.mktemp(suffix='.stl'); export_stl(p, f, tolerance=0.05, angular_tolerance=0.2)
    m = trimesh.load(f, force='mesh'); os.remove(f); return m
def man(tm):
    return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))

lines += ['Rack stack with the screen, 12 Dec: router + switch side by side at the top, screen, B1 printer, Pi + UPS',
          'Slim Cargo 140 mm rack, 9U. Panel frame: x across (+x right seen from the front), y up, z back from the face.', '',
          '== Real device sizes used (W x D x H, mm) ==']
for t in ('TP-Link TL-WR1502X router: 104 x 90 x 28, curved edges, ports on the back (tp-link.com; ports on the back per Shamit). Older listing 105 x 91.3 x 30 checked too',
          'TP-Link LS105GP switch: 99.8 x 98 x 25, ports at the front as in Shamit\'s tp-linkpoe panel, 53.5 V adapter (tp-link.com, quick start guide)',
          'Cuzor Mini UPS Pro 12V 3A: about 102 x 80 x 28, here standing on its long edge (Cuzor listing 10 x 8 x 2.8 cm; no official drawing)',
          'Waveshare 7inch HDMI LCD (C) module: unchanged October part, checked against Waveshare\'s own 3D model (3_Display_7in_3U)',
          'Raspberry Pi 5, AI HAT+ 2, Waveshare adapter (F), NIIMBOT B1: as in VERIFICATION_rack-stack_12Dec.txt'):
    lines.append('      ' + t)
lines.append('')

# ------------------------------------------------------------------ parts
R, ri = PS.router_switch_1u()
E, ei, LID = PS.pi_ups_enclosure_2u()
parts = {'U09_Router-Switch-Panel_1U': (R, 'TL-WR1502X + LS105GP side by side - 10in 1U'),
         'U04-05_Pi5-UPS-Enclosure_2U': (E, 'Pi 5 + AI HAT+ 2 enclosure with the Cuzor UPS beside it - 10in 2U')}
for name, (p, title) in parts.items():
    rep('PASS' if p.is_valid and len(p.solids()) == 1 else 'FAIL', f'{name}: one valid solid')
    f = os.path.join(OUT, f'{name}__x1__PETG.stl'); export_stl(p, f, tolerance=0.02, angular_tolerance=0.15)
    m = Mesher(unit=Unit.MM); m.add_shape(p, linear_deflection=0.02, angular_deflection=0.15)
    m.add_meta_data(name_space='', name='Title', value=title, metadata_type='xs:string', must_preserve=False)
    m.write(os.path.join(OUT, f'{name}__x1__PETG.3mf'))
    p.label = title; export_step(p, os.path.join(DS, 'STEP_for_Onshape', f'{name}.step'))
    tm = trimesh.load(f, force='mesh')
    rep('PASS' if tm.is_watertight else 'FAIL', f'{name}: STL watertight', f'{tm.extents.round(1).tolist()} mm, {tm.volume / 1000:.0f} cm3')
lines.append('')
lines.append('== Faces and rack holes ==')
for name, (p, _), n in (('U09_Router-Switch-Panel_1U', parts['U09_Router-Switch-Panel_1U'], 1), ('U04-05_Pi5-UPS-Enclosure_2U', parts['U04-05_Pi5-UPS-Enclosure_2U'], 2)):
    bb = p.bounding_box(); h = n * U - 0.79; yb = -h / 2
    rep('PASS' if abs(bb.size.X - 254) < 0.05 and abs(bb.size.Y - h) < 0.05 else 'FAIL', f'{name}: face 254 x {h:.2f}', f'{bb.size.X:.2f} x {bb.size.Y:.2f}')
    miss = [(sx, i, dy) for sx in (-1, 1) for i in range(n) for dy in (6.35, 38.10)
            if vol(p, box(sx * STD_EAR_X - 3, sx * STD_EAR_X + 3, -n * U / 2 + i * U + dy - 2, -n * U / 2 + i * U + dy + 2, 0.2, FACE_T - 0.2)) > 0.01]
    rep('PASS' if not miss else 'FAIL', f'{name}: rack slots 10 x 7 at 236.525 mm, EIA 6.35 / 38.10 in each U', str(miss) if miss else 'all clear')
    v = to_mesh(p).vertices; v = v[v[:, 2] > FACE_T + 0.5]
    rep('PASS' if np.abs(v[:, 0]).max() <= 110.01 else 'FAIL', f'{name}: nothing behind the face past x = +/-110 (rails at 112)', f'{np.abs(v[:, 0]).max():.1f}')
lines.append('')

lines.append('== Devices in their holders (a box of the real size where the device sits; any overlap fails) ==')
r = ri['router']; ix0, ix1, iy0, iy1 = r['inner']; rcx = (ix0 + ix1) / 2
for lab, d in (('104 x 90 x 28 (official)', PS.ROUTER), ('105 x 91.3 x 30 (older listing)', PS.ROUTER_OLD)):
    dev = box(rcx - d['w'] / 2, rcx + d['w'] / 2, iy0 + 0.05, iy0 + 0.05 + d['h'], FACE_T + 0.05, FACE_T + 0.05 + d['d'])
    rep('PASS' if vol(R, dev) < 0.01 else 'FAIL', f'router sleeve holds the TL-WR1502X {lab}',
        f'opening {ix1 - ix0:.0f} x {iy1 - iy0:.0f}, router loads from the back; its back (ports) ends at z {FACE_T + d["d"]:.0f}, the tray at z {FACE_T + r["depth"][1]:.0f}')
w = r['window']
rep('PASS' if (w[1] - w[0]) <= PS.ROUTER['w'] - 3 and (w[3] - w[2]) <= PS.ROUTER['h'] - 3 else 'FAIL', 'router stops on a 2 mm lip round its front window (rounded r 6 for its curved edges)', f'window {w[1] - w[0]:.0f} x {w[3] - w[2]:.0f}')
rep('PASS' if vol(R, box(w[0] + 7, w[1] - 7, w[2] + 1, w[3] - 1, -0.5, FACE_T + 0.5)) < 0.01 else 'FAIL', 'router window open (LEDs visible)')
rep('PASS' if FACE_T + PS.ROUTER['d'] >= FACE_T + r['depth'][0] + 20 else 'FAIL', 'router back with its ports sits past the closed sleeve, over the open tray', f'sleeve walls end at z {FACE_T + r["depth"][0]:.0f}; ports at z {FACE_T + PS.ROUTER["d"]:.0f}, tray lips only 8 mm tall')
s = ri['switch']; jx0, jx1, jy0, jy1 = s['inner']; scx = (jx0 + jx1) / 2; d = PS.SWITCH
dev = box(scx - d['w'] / 2, scx + d['w'] / 2, jy0 + 0.05, jy0 + 0.05 + d['h'], FACE_T + 0.05, FACE_T + 0.05 + d['d'])
rep('PASS' if vol(R, dev) < 0.01 else 'FAIL', 'switch sleeve holds the LS105GP 99.8 x 98 x 25', f'opening {jx1 - jx0:.1f} x {jy1 - jy0:.1f}, loads from the back, ends at z {FACE_T + d["d"]:.0f}')
w = s['window']
rep('PASS' if (w[1] - w[0]) < d['w'] - 1 and vol(R, box(w[0] + 1, w[1] - 1, w[2] + 1, w[3] - 1, -0.5, FACE_T + 0.5)) < 0.01 else 'FAIL', 'switch port window open, switch stops on the face', f'{w[1] - w[0]:.0f} x {w[3] - w[2]:.1f}')
nt = s['notch']
rep('PASS' if vol(R, box(nt[0] + 0.5, nt[1] - 0.5, nt[2] + 0.5, 30, -0.5, FACE_T + 0.5)) < 0.01 and (nt[1] - nt[0]) >= 10 else 'FAIL', 'cable notch at the top of the face, above the switch, for the router cable', f'{nt[1] - nt[0]:.0f} mm wide, {ri["h"] / 2 - nt[2]:.1f} mm deep, open at the top')
for nm, scr, ytop in (('router', r['screws'], iy1), ('switch', s['screws'], jy1)):
    bad = [1 for x, zc in scr if vol(R, cyl_y(x, zc, ytop - 0.5, 8.0, 2.0)) > 0.01]
    rep('PASS' if not bad else 'FAIL', f'{nm}: 2 set-screw pilots clear (M3 x 10, optional)')
cx0, cx1, fy, top = ei['channel']; d = PS.UPS
dev = box(cx0 + 0.75, cx0 + 0.75 + d['h'], fy + 0.05, fy + 0.05 + d['w'], FACE_T + 0.05, FACE_T + 0.05 + d['l'])
rep('PASS' if vol(E, dev) < 0.01 else 'FAIL', 'UPS channel holds the Cuzor UPS on its long edge (28 thick x 80 tall x 102 long)',
    f'channel {cx1 - cx0:.1f} x {top - fy:.1f}, {ei["depth"]:.0f} deep: {(cx1 - cx0 - d["h"]) / 2:.2f} mm each side, {top - fy - d["w"]:.1f} mm above')
dev2 = box(cx0 + 0.75, cx0 + 0.75 + d['h'], fy + 0.05, fy + 0.05 + d['w'] + 1.4, FACE_T + 0.05, FACE_T + 0.05 + d['l'])
rep('PASS' if vol(E, dev2) < 0.01 else 'FAIL', 'UPS up to 81.4 mm tall still fits', 'if yours is taller than about 81 mm on edge, tell me before printing')
lift = box(cx0 + 0.75, cx0 + 0.75 + d['h'], top + 0.05, top + 2.5, FACE_T + 10, FACE_T + 90)
rep('PASS' if vol(E, lift) > 50 else 'FAIL', 'top ledges stop the UPS lifting out in transit')
w = ei['window']
rep('PASS' if vol(E, box(w[0] + 0.5, w[1] - 0.5, w[2] + 0.5, w[3] - 0.5, -0.5, FACE_T + 0.5)) < 0.01 else 'FAIL', 'UPS DC-IN window open in the face', f'{w[1] - w[0]:.1f} x {w[3] - w[2]:.1f}')
bad = []
for yc, zc in ei['screws']:
    probe = Pos(cx1 + 3.5, yc, zc) * Rot(0, 90, 0) * Cylinder(1.0, 6.0)
    if vol(E, probe) > 0.01: bad.append(zc)
rep('PASS' if not bad else 'FAIL', 'UPS: 2 set-screw pilots through the outer wall clear (M3 x 10, optional)')
encl0, _ = C.rack_enclosure_std()
keep = box(-130, 66.0, -60, 60, -5, 140)          # everything left of the UPS channel: the Pi side, as checked in VERIFICATION_standard-10in-2U-panels
a, b_ = encl0 & keep, E & keep
v0 = sum(s_.volume for s_ in a.solids()); v = vol(b_, a); vb = sum(s_.volume for s_ in b_.solids())
rep('PASS' if abs(v - v0) < 1.0 and 0 <= vb - v0 < 1500 else 'FAIL', 'the Pi side of the enclosure is unchanged (screws, bosses, windows as in VERIFICATION_standard-10in-2U-panels)',
    f'{v:.0f} of {v0:.0f} mm3 kept; {vb - v0:.0f} mm3 added there (the floor rib to the UPS channel); right of x 66 the old face vents gave way to the UPS window')
rep('PASS' if vol(E, LID) < 0.5 else 'FAIL', 'lid still clears the enclosure and the UPS channel')
lines.append('')

# ------------------------------------------------------------------ rack placement, both layouts
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE', '10_Slim_Cargo_Rack_140mm', 'STL_for_printing', 'in_rack_coords')
rack = {os.path.basename(f)[:-4]: man(trimesh.load(f, force='mesh')) for f in sorted(glob.glob(os.path.join(SLIM, '*.stl')))}
def place_panel(tm, k, n):
    q = tm.copy(); q.apply_transform(np.diag([-1, 1, 1, 1])); q.apply_translation([0, k * U + n * U / 2, -FACE_T]); return q
def unit3(body_stl, k, turn):
    b = trimesh.load(body_stl, force='mesh')
    if turn:
        T = np.eye(4); T[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]; b.apply_transform(T); b.apply_translation([-107, -65, b.extents[2] if False else 95])
    else:
        b.apply_translation([-107, -65, 0])
    ear = trimesh.load(os.path.join(ROOT, '04_DESIGN_SOURCE/2_B1_Dock_3U/STL_for_printing/B1_Dock_3U_Ear_x2.stl'), force='mesh'); ear.apply_translation([99, -132.55 / 2, 0])
    e2 = ear.copy(); e2.apply_transform(np.diag([-1, 1, 1, 1])); e2.invert()
    out = []
    for m in (b, ear, e2):
        m = m.copy(); m.apply_translation([0, k * U + 1.5 * U, -FACE_T]); out.append(m)
    return out
DOCK = os.path.join(ROOT, '04_DESIGN_SOURCE/2_B1_Dock_3U/STL_for_printing/B1_Dock_3U_Body.stl')
SCREEN = os.path.join(ROOT, '04_DESIGN_SOURCE/3_Display_7in_3U/STL_for_printing/Display7C_3U_Body.stl')
em, lm, rm = to_mesh(E), to_mesh(LID), to_mesh(R)
LAYOUTS = {'A': dict(pi=0, b1=2, screen=5, top=8, title='Layout A (as asked): U9 router + switch, U6-8 screen, U3-5 B1, U1-2 Pi + UPS'),
           'B': dict(pi=3, b1=0, screen=5, top=8, title='Layout B: U9 router + switch, U6-8 screen, U4-5 Pi + UPS, U1-3 B1')}
def units_for(L):
    return [(f'U{L["pi"] + 1}-{L["pi"] + 2}  Pi enclosure + UPS + lid', [place_panel(em, L['pi'], 2), place_panel(lm, L['pi'], 2)], L['pi'], 2),
            (f'U{L["b1"] + 1}-{L["b1"] + 3}  B1 dock + 2 ears', unit3(DOCK, L['b1'], True), L['b1'], 3),
            (f'U{L["screen"] + 1}-{L["screen"] + 3}  7-inch screen module + 2 ears', unit3(SCREEN, L['screen'], False), L['screen'], 3),
            ('U9    router + switch panel', [place_panel(rm, 8, 1)], 8, 1)]
b = unit3(SCREEN, 5, False)[0].bounds
rep('PASS' if abs(b[1][0] - b[0][0] - 214) < 0.1 and abs(b[0][2] + 3) < 0.1 and abs(b[1][2] - 27) < 0.1 else 'FAIL', 'screen body put in its rack frame: bezel at the rails, 214 wide, 30 deep', f'z {b[0][2]:.1f}..{b[1][2]:.1f}')
for key, L in LAYOUTS.items():
    lines.append(''); lines.append(f'== {L["title"]}: in the Slim Cargo rack ==')
    us = units_for(L)
    for label, qs, k, n in us:
        bad = [f'{nm} {sum((man(q) ^ rr).volume() for q in qs):.0f} mm3' for nm, rr in rack.items() if sum((man(q) ^ rr).volume() for q in qs) > 0.5]
        rep('PASS' if not bad else 'FAIL', f'{key} {label}: no clash with the rack', '; '.join(bad) or f'deepest z {max(q.bounds[1][2] for q in qs):.0f} of 140')
        y0 = min(q.bounds[0][1] for q in qs); y1 = max(q.bounds[1][1] for q in qs)
        rep('PASS' if y0 >= k * U - 0.01 and y1 <= (k + n) * U + 0.01 else 'FAIL', f'{key} {label}: inside its U span', f'y {y0:.1f}..{y1:.1f} in {k * U:.1f}..{(k + n) * U:.1f}')
    allq = [(l, man(trimesh.util.concatenate(qs))) for l, qs, k, n in us]
    bad = [f'{a} / {c}' for i, (a, ma) in enumerate(allq) for c, mb in allq[i + 1:] if (ma ^ mb).volume() > 0.5]
    rep('PASS' if not bad else 'FAIL', f'{key}: no two units touch', '; '.join(bad) or 'all clear')
lines.append('')

# ------------------------------------------------------------------ 0.5 m patch cables
lines.append('== 0.5 m patch cables (estimates: port positions from the product photos, 38 mm per plug + boot, sharp corners) ==')
def rk(p, k, n):   # panel -> rack
    return (-p[0], p[1] + k * U + n * U / 2, p[2] - FACE_T)
def length(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
port_x = [scx + dx for dx in (-38.4, -19.2, 0, 19.2, 38.4)]          # switch ports 1..5 across its window
py = jy0 + 13.0
rp = (rcx + 15.0, iy0 + 10.0, FACE_T + PS.ROUTER['d'])               # router LAN on its back, right of centre
over = s['top'] + 4.0
xn = (nt[0] + nt[1]) / 2
router_cable = [rk(q, 8, 1) for q in (rp, (rp[0], rp[1], rp[2] + 38), (xn, over, rp[2] + 38), (xn, over, -40),
                                      (port_x[4], py, -40), (port_x[4], py, FACE_T - 35), (port_x[4], py, FACE_T))]
Lr = length(router_cable)
rep('PASS' if Lr <= 480 else 'FAIL', 'router LAN (back) -> switch port 5: out the back, behind the switch, over its sleeve, through the notch',
    f'about {Lr / 1000:.2f} m of your 0.5 m; the router\'s back is at z {rp[2] - FACE_T:.0f}, its plug ends at z {rp[2] + 38 - FACE_T:.0f} of 140')
JY = C.PCB_TOP + 6.75 - 44.055                                        # Pi Ethernet centre, panel y (enclosure floor at yb)
pi_jacks = {'near end': C.PI_X1 - 10.25, 'far end': C.PI_X0 + 10.25}
edge_x = 98.0                                                         # down the right edge: over the screen bezel and the dock collar, not the glass
cables = dict(router=router_cable)
for key, L in LAYOUTS.items():
    best = None
    for jn, jx in pi_jacks.items():
        jack = rk((jx, JY, 2.0), L['pi'], 2)
        p0 = rk((port_x[3], py, FACE_T), 8, 1); p1 = rk((port_x[3], py, FACE_T - 35), 8, 1)
        p2 = rk((edge_x, py, FACE_T - 35), 8, 1)
        p3 = (p2[0], jack[1], p2[2]); p4 = (jack[0], jack[1], jack[2] - 38)
        pts = [p0, p1, p2, p3, p4, jack]
        Ln = length(pts)
        straight = 76 + math.dist(p1, p4)
        rep(('PASS' if Ln <= 480 else 'FAIL') if key == 'B' else 'INFO', f'{key}: switch port 4 -> Pi Ethernet ({jn} of its port row), neat route down the right edge',
            f'about {Ln / 1000:.2f} m needed' + (' - TOO LONG for 0.5 m' if Ln > 480 else '') + f'; straight down across the screen and printer faces {straight / 1000:.2f} m')
        if best is None or Ln > best[0]: best = (Ln, pts)
    cables[f'pi_{key}'] = best[1]
rep('INFO', 'Pi Ethernet side', 'the Pi 5 Ethernet jack sits about 10 mm from one end of its port row; both ends are checked above, use the longer figure until you look at yours in the enclosure')
rep('INFO', 'screen touch + power', 'its own 1 m micro-USB cable to a Pi USB port, as in October')
json.dump({k: [list(map(float, p)) for p in v] for k, v in cables.items()}, open(os.path.join(OUT, 'cables.json'), 'w'), indent=1)
lines.append('')
lines.append('== 320 x 320 bed ==')
for name, (p, _) in parts.items():
    bb = p.bounding_box()
    rep('PASS' if max(bb.size.X, bb.size.Y) <= 310 and min(bb.size.X, bb.size.Y) <= 310 else 'FAIL', f'{name} fits the 310 x 310 printable area', f'{bb.size.X:.0f} x {bb.size.Y:.1f} x {bb.size.Z:.0f}')
lines.append('')
lines.append(f"{counts['PASS']} PASS, {counts['FAIL']} FAIL")
txt = '\n'.join(lines) + '\n'
for pth in (os.path.join(ROOT, '03_CHECKS', 'VERIFICATION_screen-stack_12Dec.txt'), os.path.join(DS, 'checks', 'VERIFICATION_screen-stack_12Dec.txt')):
    open(pth, 'w').write(txt)
print(txt)
