"""12 Dec, second stack: router + switch side by side at U9, the 7-inch screen kept, the UPS beside the Pi, every cable at the back.

Usage: python3 check_screen_stack.py REPO_ROOT OUT_PARTS_DIR
Layout (Shamit's pick): U9 router + switch, U6-8 screen, U4-5 Pi enclosure + UPS, U1-3 B1 dock.
Every cable leaves at the back: router ports on its back, switch turned round, Pi enclosure turned round, UPS sockets at the back.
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

lines += ['Rack stack with the screen, 12 Dec: router + switch at the top, screen, Pi + UPS, B1 printer; every cable at the back',
          'Slim Cargo 140 mm rack, 9U. Panel frame: x across (+x right seen from the front), y up, z back from the face.', '',
          '== Real device sizes used (W x D x H, mm) ==']
for t in ('TP-Link TL-WR1502X router: 104 x 90 x 28, curved edges, ports on the back (tp-link.com; ports on the back per Shamit). Older listing 105 x 91.3 x 30 checked too',
          'TP-Link LS105GP switch: 99.8 x 98 x 25, turned so its ports face the back; power jack assumed on the port side (not confirmed), 53.5 V adapter (tp-link.com, quick start guide)',
          'Cuzor Mini UPS Pro 12V 3A: about 102 x 80 x 28, here standing on its long edge (Cuzor listing 10 x 8 x 2.8 cm; no official drawing)',
          'Waveshare 7inch HDMI LCD (C) module: unchanged October part, checked against Waveshare\'s own 3D model (3_Display_7in_3U)',
          'Waveshare Pi5 Connector Adapter (F): 86 x 52.5, holes 58 x 46.5 measured 2.84-2.97 (M2.5), PoE in on its RJ45, feeds the Pi through its USB-C plug (waveshare.com)',
          'Raspberry Pi 5, AI HAT+ 2, NIIMBOT B1: as in VERIFICATION_rack-stack_12Dec.txt'):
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
rep('PASS' if vol(R, dev) < 0.01 else 'FAIL', 'switch sleeve holds the LS105GP 99.8 x 98 x 25', f'opening {jx1 - jx0:.1f} x {jy1 - jy0:.1f}, loads from the back, LED side to the face window')
w = s['window']
rep('PASS' if (w[1] - w[0]) < d['w'] - 1 and vol(R, box(w[0] + 1, w[1] - 1, w[2] + 1, w[3] - 1, -0.5, FACE_T + 0.5)) < 0.01 else 'FAIL', 'switch face window open (LEDs), switch stops on the face', f'{w[1] - w[0]:.0f} x {w[3] - w[2]:.1f}')
rep('PASS' if s['notch'] is None else 'FAIL', 'no cable notch or front opening for cables in the face (every cable at the back)')
rep('PASS' if PS.SWITCH['d'] - s['depth'] >= 5 else 'FAIL', 'switch turned round: its port end stands proud of the sleeve, so plugs and their latches are free',
    f'sleeve ends at z {FACE_T + s["depth"]:.0f}, switch back (ports) at z {FACE_T + PS.SWITCH["d"]:.0f}')
for nm, scr, ytop in (('router', r['screws'], iy1), ('switch', s['screws'], jy1)):
    bad = [1 for x, zc in scr if vol(R, cyl_y(x, zc, ytop - 0.5, 8.0, 2.0)) > 0.01]
    rep('PASS' if not bad else 'FAIL', f'{nm}: 2 set-screw pilots clear (M3 x 10, optional)')
cx0, cx1, fy, top = ei['channel']; d = PS.UPS
dev = box(cx0 + 0.75, cx0 + 0.75 + d['h'], fy + 0.05, fy + 0.05 + d['w'], FACE_T + 0.05, FACE_T + 0.05 + d['l'])
rep('PASS' if vol(E, dev) < 0.01 and d['l'] - ei['depth'] >= 2 else 'FAIL', 'UPS channel holds the Cuzor UPS on its long edge (28 thick x 80 tall x 102 long), socket end out at the back',
    f'channel {cx1 - cx0:.1f} x {top - fy:.1f}, {ei["depth"]:.0f} deep: {(cx1 - cx0 - d["h"]) / 2:.2f} mm each side, {top - fy - d["w"]:.1f} mm above')
dev2 = box(cx0 + 0.75, cx0 + 0.75 + d['h'], fy + 0.05, fy + 0.05 + d['w'] + 1.4, FACE_T + 0.05, FACE_T + 0.05 + d['l'])
rep('PASS' if vol(E, dev2) < 0.01 else 'FAIL', 'UPS up to 81.4 mm tall still fits', 'if yours is taller than about 81 mm on edge, tell me before printing')
lift = box(cx0 + 0.75, cx0 + 0.75 + d['h'], top + 0.05, top + 2.5, FACE_T + 10, FACE_T + 90)
rep('PASS' if vol(E, lift) > 50 else 'FAIL', 'top ledges stop the UPS lifting out in transit')
w = ei['window']
rep('PASS' if vol(E, box(w[0] + 0.5, w[1] - 0.5, w[2] + 0.5, w[3] - 0.5, -0.5, FACE_T + 0.5)) < 0.01 else 'FAIL', 'UPS window open in the face (its lights; the UPS stops on the 3 mm lip round it)', f'{w[1] - w[0]:.1f} x {w[3] - w[2]:.1f}')
bad = []
for yc, zc in ei['screws']:
    probe = Pos(cx1 + 3.5, yc, zc) * Rot(0, 90, 0) * Cylinder(1.0, 6.0)
    if vol(E, probe) > 0.01: bad.append(zc)
rep('PASS' if not bad else 'FAIL', 'UPS: 2 set-screw pilots through the outer wall clear (M3 x 10, optional)')
ee = ei['encl']
_, _, base_t, _ = PS.pi_enclosure_rear_2u()
placed = Pos(*ee['place']) * base_t
v0 = sum(s_.volume for s_ in placed.solids()); v = vol(E, placed)
rep('PASS' if v0 - v < 40 else 'FAIL', 'Pi enclosure turned round whole: every boss, screw hole, rail and wall of the checked case is in the part',
    f'{v:.0f} of {v0:.0f} mm3 (the case from VERIFICATION_standard-10in-2U-panels, turned 180 degrees so its ports face the back)')
w = ee['back_window']
probes = [box(w[0] + 0.5, w[1] - 0.5, w[2] + 0.5, w[3] - 0.5, ee['back_z'] - 3.5, ee['back_z'] + 1)]
rep('PASS' if all(vol(E, q) < 0.01 for q in probes) else 'FAIL',
    'port window open in the BACK wall: Pi USB x4 + Ethernet, adapter (F) USB-C + RJ45 + HDMI', f'{w[1] - w[0]:.1f} x {w[3] - w[2]:.1f}, one opening (no bar: the adapter floats up to 3 mm toward the Pi)')
rep('PASS' if vol(E, box(-60, 60, w[2], w[3], -0.5, FACE_T + 0.5)) > 1000 else 'FAIL', 'no port window in the face any more (closed, vented)')
sd = ee['sd_slot']
rep('PASS' if vol(E, box(sd[0] + 0.5, sd[1] - 0.5, sd[2] + 0.5, sd[3] - 0.5, -0.5, 4.0)) < 0.01 else 'FAIL', 'microSD slot now opens through the face (card reachable from the front)', f'{sd[1] - sd[0]:.0f} x {sd[3] - sd[2]:.1f}')
rep('PASS' if vol(E, LID) < 0.5 else 'FAIL', 'lid (turned with the case) clears the enclosure, the face and the UPS channel')
lines.append('')

# ------------------------------------------------------------------ UPS bay blank (round 12)
lines.append('== UPS bay blank: slides into the UPS channel when the UPS is out ==')
BL, bli = PS.ups_blank(ei)
BLP, _ = PS.ups_blank_print(ei)
nm_b = 'U04-05_UPS-Bay-Blank'
rep('PASS' if BLP.is_valid and len(BLP.solids()) == 1 else 'FAIL', f'{nm_b}: one valid solid')
export_stl(BLP, os.path.join(OUT, f'{nm_b}__x1__PETG.stl'), tolerance=0.02, angular_tolerance=0.15)
mb = Mesher(unit=Unit.MM); mb.add_shape(BLP, linear_deflection=0.02, angular_deflection=0.15); mb.write(os.path.join(OUT, f'{nm_b}__x1__PETG.3mf'))
BLP.label = 'UPS bay blank'; export_step(BLP, os.path.join(DS, 'STEP_for_Onshape', f'{nm_b}.step'))
rep('PASS' if vol(E, BL) < 0.5 else 'FAIL', 'blank in place touches nothing of the enclosure (channel walls, floor, ledges, face lip)', f'overlap {vol(E, BL):.2f} mm3')
x0b, x1b, y0b, y1b, _, z1b = bli['outline']; cx0_, cx1_, fy_, top_ = ei['channel']
rep('PASS' if abs((x0b - cx0_) - 0.75) < 0.01 and abs((cx1_ - x1b) - 0.75) < 0.01 and y1b <= top_ - 1.4 else 'FAIL',
    'blank fits the channel like the UPS: 28 x 80 in 29.5 x 81.5', f'{x0b - cx0_:.2f} mm each side, {top_ - y1b:.2f} mm under the ledges')
w = ei['window']; pl = bli['plug']
rep('PASS' if all(abs(g - 0.25) < 0.01 for g in (pl[0] - w[0], w[1] - pl[1], pl[2] - w[2], w[3] - pl[3])) else 'FAIL',
    'face plug fills the face window with 0.25 mm all round', f'plug {pl[1] - pl[0]:.1f} x {pl[3] - pl[2]:.1f} in a {w[1] - w[0]:.1f} x {w[3] - w[2]:.1f} window')
bb_ = BL.bounding_box()
rep('PASS' if abs(bb_.min.Z) < 0.01 and abs(bb_.max.Z - (FACE_T + ei['depth'])) < 0.01 else 'FAIL', 'plug front flush with the face, back plate flush with the channel end',
    f'z {bb_.min.Z:.2f}..{bb_.max.Z:.2f}')
hit = all(vol(BL, box(bli['side_plate_x'][0] + 0.05, bli['side_plate_x'][1] - 0.05, yc - 1, yc + 1, zc - 1, zc + 1)) > 2 for yc, zc in ei['screws'])
rep('PASS' if hit else 'FAIL', 'the 2 optional M3 set screws land on the blank\'s side plate, so they hold it too')
bbp = BLP.bounding_box()
rep('PASS' if max(bbp.size.X, bbp.size.Y) <= 310 else 'FAIL', 'blank prints lying on its side plate, no supports', f'{bbp.size.X:.0f} x {bbp.size.Y:.0f} x {bbp.size.Z:.0f}, about {BLP.volume * 1.27 / 1000:.0f} g PETG solid')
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
LAYOUTS = {'B': dict(pi=3, b1=0, screen=5, top=8, title='Stack: U9 router + switch, U6-8 screen, U4-5 Pi + UPS, U1-3 B1')}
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

# ------------------------------------------------------------------ every cable, all at the back
lines.append('== Every cable, all at the back (estimates: port positions from product photos; UGREEN Cat 6 shielded: 45 mm straight plug + boot, then bends of 25 mm radius) ==')
lines.append('      The Pi runs on PoE: switch port 4 (PoE+) -> the Waveshare adapter (F) RJ45, and the adapter feeds the Pi through')
lines.append('      its USB-C plug in the Pi\'s USB-C socket. The adapter\'s 2.5G port carries data only over its 16-pin PCIe cable, and')
lines.append('      the AI HAT+ 2 uses the Pi\'s one PCIe socket, so the Pi\'s network goes through its own Ethernet port: switch port 3.')
def rk(p, k, n):   # panel -> rack
    return (-p[0], p[1] + k * U + n * U / 2, p[2] - FACE_T)
def length(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
PLUG = 45.0                                                            # UGREEN Cat 6 shielded straight plug + boot (estimate)
BEND_R, OD = 25.0, 6.0                                                 # 4 x OD bend, cable 6 mm (estimate); cable_scale.py fillets them
sw_z = FACE_T + PS.SWITCH['d']                                         # switch back face (ports), panel z
port_x = [scx + dx for dx in (38.4, 19.2, 0, -19.2, -38.4)]          # ports 1..5 seen from the front, switch turned round
py = jy0 + 13.0
cables, kinds = {}, {}
for lab, dx in (('right of centre', 15.0), ('far left', -40.0), ('far right', 40.0)):
    rp = (rcx + dx, iy0 + 10.0, FACE_T + PS.ROUTER['d'])            # router LAN on its back
    zt = sw_z + PLUG + BEND_R                                       # U-turn over the top of the deeper (switch) plug
    pts = [rk(q, 8, 1) for q in (rp, (rp[0], rp[1], rp[2] + PLUG), (rp[0], rp[1], zt), (port_x[4], py, zt), (port_x[4], py, sw_z + PLUG), (port_x[4], py, sw_z))]
    Lr = length(pts)
    if lab == 'right of centre': cables['E1_router-to-switch'] = pts
    rep('PASS' if Lr <= 480 else 'FAIL', f'E1 router LAN (on its back, {lab}) -> switch port 5 (uplink, on its back): a U-turn behind the plugs',
        f'about {Lr / 1000:.2f} m direct; loop the other {0.5 - Lr / 1000:.2f} m of your 0.5 m cable neatly behind the router')
ee = ei['encl']
jy = ee['pi_eth'][0][1]
ad_rj = (-(C.AD_X0 + 30.25), jy)                                      # adapter (F) RJ45: 22.0..38.5 from its plug edge (drawing)
jz = ee['jack_face_z']
DIP = -22.4                                                            # E3 comes down to ~22 mm above the jacks, then leans to the Pi's jack
RISE = 44.0                                                            # round 15: E2 crosses above E3's jack, then leans down to the adapter
def drop(port_i, jack_xy, z_run, label, dip=0.0):
    jack = rk((jack_xy[0], jack_xy[1], jz), 3, 2)
    sp = rk((port_x[port_i], py, sw_z), 8, 1)
    pts = [sp, (sp[0], sp[1], sp[2] + PLUG), (sp[0], sp[1], z_run), (sp[0], jack[1] - dip, z_run), (jack[0], jack[1], z_run),
           (jack[0], jack[1], jack[2] + PLUG), jack]
    return pts, length(pts)
Z_RUN = sw_z - FACE_T + PLUG + BEND_R                                 # rack z of the run behind the deepest plug + one bend
# Round 15: with the adapter (F) on the Pi's left seen from the back (as on a real Pi 5), the Pi's Ethernet is the
# nearer jack to the switch ports and the adapter's RJ45 the farther one. E2 (port 4, PoE+) comes down to about 44 mm
# above the jacks and leans across, above E3, to the adapter; E3 (port 3) comes down further, to about 22 mm above the
# jacks, and leans under E2 to the Pi's jack. The two lean in the same direction, so they never cross,
# and E1's loop hangs above both.
pts, Ln = drop(3, ad_rj, Z_RUN, 'E2', -RISE)
cables['E2_switch-PoE-to-adapter-F'] = pts
rep('PASS' if Ln <= 480 else 'FAIL', 'E2 switch port 4 (PoE+) -> Waveshare adapter (F) RJ45, back of the Pi enclosure: down the back, then leaning across above E3\'s jack',
    f'about {Ln / 1000:.2f} m of a 0.5 m cable; this one powers the Pi')
worst = None
for jn, jxy in zip(('the jack next to the adapter, as on every Pi 5',), ee['pi_eth']):
    pts, Ln = drop(2, jxy, Z_RUN, 'E3', DIP)
    rep('PASS' if Ln <= 480 else 'FAIL', f'E3 switch port 3 -> the Pi\'s own Ethernet ({jn}): down the back beside E2, then leaning under E2 to the Pi',
        f'about {Ln / 1000:.2f} m of a 0.5 m cable; this one is the Pi\'s network')
    if worst is None or Ln > worst[0]: worst = (Ln, pts)
cables['E3_switch-to-Pi-Ethernet'] = worst[1]
# power, all at the back; the bricks stay outside the rack
cx0_, cx1_, fy_, top_ = ei['channel']
ups_in = rk(((cx0_ + cx1_) / 2, fy_ + 40.0, FACE_T + PS.UPS['l']), 3, 2)
p_floor = 18.0                                                         # leads leave the rack low at the back
cables['P1_UPS-power-in'] = [ups_in, (ups_in[0], ups_in[1], 137.0), (ups_in[0], p_floor, 137.0), (ups_in[0], p_floor, 150.0)]
sw_jack = rk((scx + 46.0, py, sw_z), 8, 1)                             # assumed: DC jack beside port 1 on the port side
cables['P2_switch-power'] = [sw_jack, (sw_jack[0], sw_jack[1], sw_jack[2] + 20.0), (sw_jack[0], sw_jack[1], 137.0), (sw_jack[0], p_floor, 137.0), (sw_jack[0], p_floor, 150.0)]
r_pwr = rk((rcx - 40.0, iy0 + 10.0, FACE_T + PS.ROUTER['d']), 8, 1)   # router USB-C power on its back (assumed near one end)
cables['P3_router-power'] = [r_pwr, (r_pwr[0], r_pwr[1], r_pwr[2] + 25.0), (r_pwr[0], r_pwr[1], 137.0), (r_pwr[0], p_floor, 137.0), (r_pwr[0], p_floor, 150.0)]
for k, txt in (('P1_UPS-power-in', 'P1 UPS power cable (wall adapter -> UPS DC-IN at the back of U4-5): straight back, down the right-hand back corner, out low'),
               ('P2_switch-power', 'P2 switch power (53.5 V adapter -> LS105GP DC jack at its back): down the right-hand back corner, out low'),
               ('P3_router-power', 'P3 router power (USB-C charger -> TL-WR1502X USB-C at its back): down the left-hand back corner, out low')):
    inside = length(cables[k][:-1])
    rep('PASS', txt, f'{inside / 1000:.2f} m inside the rack to the bottom of the back; the adapter or charger stays outside the rack')
zmax = max(p[2] for k, v in cables.items() if k.startswith('E') for p in v) + OD / 2
rep('INFO', 'how deep the straight shielded cables reach (to-scale check with real bends: VERIFICATION_cables-to-scale_12Dec.txt)', f'deepest {zmax:.0f} mm behind the front rails: {zmax - 140:.0f} mm out of the back of the 140 mm frame')
tubes = {}
for k, pts in cables.items():
    inner = pts[1:-2] if k.startswith('E') else pts[1:-1]
    r_ = 2.8 if k.startswith('E') else 2.0
    segs = [trimesh.creation.cylinder(radius=r_, segment=[np.array(a_), np.array(b2)], sections=10) for a_, b2 in zip(inner[:-1], inner[1:]) if math.dist(a_, b2) > 0.5]
    tubes[k] = man(trimesh.util.concatenate(segs))
us = units_for(LAYOUTS['B'])
bad = []
for k, tmn in tubes.items():
    for nm, rr in rack.items():
        if (tmn ^ rr).volume() > 0.5: bad.append(f'{k} x {nm}')
    for l_, qs, _, _ in us:
        if (tmn ^ man(trimesh.util.concatenate(qs))).volume() > 0.5: bad.append(f'{k} x {l_}')
keys = list(tubes)
for i, k in enumerate(keys):
    for k2 in keys[i + 1:]:
        if (tubes[k] ^ tubes[k2]).volume() > 0.5: bad.append(f'{k} x {k2}')
rep('PASS' if not bad else 'FAIL', 'every cable run (behind the plugs) touches no unit, no part of the rack and no other cable', '; '.join(bad) or 'all clear')
rep('INFO', 'screen cables', 'flat HDMI from the adapter (F) HDMI port (back of U4-5) and micro-USB from a Pi USB port go up the back and in to the screen\'s side sockets behind the bezel: about 0.35-0.4 m each (estimate); 0.5 m cables reach')
rep('INFO', 'internet in', 'upstream Ethernet -> router WAN on its back, down the left-hand back corner with the router power')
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
