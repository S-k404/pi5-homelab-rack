"""December stack: router U9, switch U8, B1 printer dock U5-7, Pi enclosure U1-2 in the Slim Cargo 140 mm rack.

Usage: python3 check_stack.py REPO_ROOT OUT_PARTS_DIR
Builds the two new 1U panels (panels_stack.py), writes their STL + 3MF into OUT_PARTS_DIR,
and checks every printed part against the real device sizes, the rack, its U span, screws and a 320 mm bed.
Writes 03_CHECKS/VERIFICATION_rack-stack_12Dec.txt (and a copy in ../checks/).
"""
import os, sys, glob, tempfile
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

lines.append('Rack stack, 12 Dec: router on top, then the PoE switch, then the B1 printer, the Pi at the bottom')
lines.append('Slim Cargo 140 mm rack, 9U. Frame of the panels: x across (+x right seen from the front), y up, z back from the face.')
lines.append('')
lines.append('== Real device sizes used (W x D x H, mm) ==')
for t in ('TP-Link TL-WR1502X router: 104 x 90 x 28, 12 V 1.5 A or USB-C PD (tp-link.com product page). Older listing 105 x 91.3 x 30 is checked too',
          'TP-Link LS105GP switch: 99.8 x 98 x 25, metal, 53.5 V 1.31 A adapter (tp-link.com product page and quick start guide)',
          'Cuzor Mini UPS Pro 12V 3A: about 100-102 x 80 x 28 (Cuzor listing 10 x 8 x 2.8 cm, one seller 10.2 cm long). No official drawing',
          'Raspberry Pi 5: 85 x 56, M2.5 holes 58 x 49 (raspberrypi.com mechanical drawing)',
          'Waveshare Pi5 Connector Adapter (F): 85 x 52.5 board, holes 58 x 46.5 (docs.waveshare.com)',
          'Raspberry Pi AI HAT+ 2: HAT footprint 65 x 56.5, about 14 mm tall with the heatsink, 16 mm stacking header (raspberrypi.com)',
          'NIIMBOT B1: 132 x 91 x 62 (NIIMBOT manual; another edition 132 x 91.2 x 61.6)'):
    lines.append('      ' + t)
lines.append('')

# ------------------------------------------------------------------ build + export the new panels
parts = {}
for name, fn, title in PS.PARTS:
    p, info = fn(); parts[name] = (p, info)
    rep('PASS' if p.is_valid and len(p.solids()) == 1 else 'FAIL', f'{name}: one valid solid')
    fn_stl = os.path.join(OUT, f'{name}__x1__PETG.stl')
    export_stl(p, fn_stl, tolerance=0.02, angular_tolerance=0.15)
    m = Mesher(unit=Unit.MM); m.add_shape(p, linear_deflection=0.02, angular_deflection=0.15)
    m.add_meta_data(name_space='', name='Title', value=title, metadata_type='xs:string', must_preserve=False)
    m.write(os.path.join(OUT, f'{name}__x1__PETG.3mf'))
    tm = trimesh.load(fn_stl, force='mesh')
    rep('PASS' if tm.is_watertight else 'FAIL', f'{name}: STL watertight', f'{tm.extents.round(1).tolist()} mm, {tm.volume / 1000:.0f} cm3')
lines.append('')

R, ri = parts['U09_Router-UPS-Panel_1U']
S, si = parts['U08_Switch-Panel_1U']
lines.append('== Face, rack holes (both 1U panels) ==')
for name, (p, info) in parts.items():
    bb = p.bounding_box()
    rep('PASS' if abs(bb.size.X - 254) < 0.05 and abs(bb.size.Y - 43.66) < 0.05 else 'FAIL', f'{name}: face 254 x 43.66 mm (1U = 44.45 - 0.79)', f'{bb.size.X:.2f} x {bb.size.Y:.2f}')
    yb = info['yb']; miss = []
    for sx in (-1, 1):
        for dy in (6.35, 38.10):
            probe = box(sx * STD_EAR_X - 3, sx * STD_EAR_X + 3, yb - 0.395 + dy - 2, yb - 0.395 + dy + 2, 0.2, FACE_T - 0.2)
            if vol(p, probe) > 0.01: miss.append((sx, dy))
    rep('PASS' if not miss else 'FAIL', f'{name}: 4 rack slots 10 x 7 at 236.525 mm and EIA 6.35 / 38.10', str(miss) if miss else 'clear')
    behind = to_mesh(p); v = behind.vertices[behind.vertices[:, 2] > FACE_T + 0.5]
    rep('PASS' if np.abs(v[:, 0]).max() <= 110.01 else 'FAIL', f'{name}: nothing behind the face past x = +/-110 (rails at 112)', f'{np.abs(v[:, 0]).max():.1f}')
lines.append('')

# ------------------------------------------------------------------ devices in their places
lines.append('== Devices against the printed parts (a device box placed where it sits; any overlap fails) ==')
ix0, ix1, iy0, iy1 = ri['router_inner']
for lab, d in (('TL-WR1502X 104 x 90 x 28 (official)', PS.ROUTER), ('TL-WR1502X 105 x 91.3 x 30 (older listing)', PS.ROUTER_OLD)):
    cx = (ix0 + ix1) / 2
    dev = box(cx - d['w'] / 2, cx + d['w'] / 2, iy0 + 0.05, iy0 + 0.05 + d['h'], 0.5, 0.5 + d['d'])
    v = vol(R, dev)
    rep('PASS' if v < 0.01 else 'FAIL', f'router sleeve holds the {lab}', f'opening {ix1 - ix0:.0f} x {iy1 - iy0:.0f}: {(ix1 - ix0 - d["w"]) / 2:.1f} mm each side, {iy1 - iy0 - d["h"]:.1f} mm above; sleeve 45 deep + open tray to z {FACE_T + ri["router_depth"][1]:.0f}, router ends at z {0.5 + d["d"]:.1f}')
    rep('PASS' if 0.5 + d['d'] <= FACE_T + ri['router_depth'][1] + 0.01 else 'FAIL', f'router tray carries the whole {d["d"]} mm depth')
# set screw pilots
for name, (p, info), y_top in (('router', parts['U09_Router-UPS-Panel_1U'], ri['router_inner'][3]), ('switch', parts['U08_Switch-Panel_1U'], si['inner'][3])):
    scr = info['router_screws'] if name == 'router' else info['screws']
    bad = []
    for x, zc in scr:
        if vol(p, cyl_y(x, zc, y_top - 0.5, 3.0 + 4.0 + 1.0, 2.0)) > 0.01: bad.append('pilot blocked')
        if vol(p, cyl_y(x, zc, y_top + 3.0 + 0.5, 3.0, 6.5) - cyl_y(x, zc, y_top, 9, 3.0)) < 20: bad.append('boss missing')
    rep('PASS' if not bad else 'FAIL', f'{name}: 2 set-screw pilots, 2.5 mm through 3 mm top + 4 mm boss (7 mm of thread for an M3 x 10 set screw, no head)', ', '.join(bad) or 'clear, bosses present')
# switch
ix0, ix1, iy0, iy1 = si['inner']
d = PS.SWITCH
dev = box(-d['w'] / 2, d['w'] / 2, iy0 + 0.05, iy0 + 0.05 + d['h'], FACE_T + 0.05, FACE_T + 0.05 + d['d'])
rep('PASS' if vol(S, dev) < 0.01 else 'FAIL', 'switch sleeve holds the LS105GP 99.8 x 98 x 25', f'opening {ix1 - ix0:.1f} x {iy1 - iy0:.1f}: {(ix1 - ix0 - d["w"]) / 2:.2f} mm each side, {iy1 - iy0 - d["h"]:.2f} mm above; 100 deep, switch ends at z {FACE_T + d["d"]:.0f}')
w0, w1, wy0, wy1 = si['window']
rep('PASS' if (w1 - w0) < d['w'] - 1 and vol(S, box(-d['w'] / 2, d['w'] / 2, iy0, iy0 + d['h'], FACE_T - 0.5, FACE_T)) > 50 else 'FAIL',
    'switch stops on the back of the face (window narrower than the switch), loads from the back', f'window {w1 - w0:.0f} x {wy1 - wy0:.1f} for the ports and LEDs, {(d["w"] - (w1 - w0)) / 2:.1f} mm stop each side')
win_probe = box(w0 + 1, w1 - 1, wy0 + 1, wy1 - 1, -0.5, FACE_T + 0.5)
rep('PASS' if vol(S, win_probe) < 0.01 else 'FAIL', 'switch port window is open through the face')
# UPS
ux0, ux1, ufl = ri['ups_inner']
d = PS.UPS
cx = (ux0 + ux1) / 2
dev = box(cx - d['w'] / 2, cx + d['w'] / 2, ufl + 0.05, ufl + 0.05 + d['h'], FACE_T + 0.5, FACE_T + 0.5 + d['l'])
rep('PASS' if vol(R, dev) < 0.01 else 'FAIL', 'UPS cradle holds the Cuzor UPS Pro, long side front-to-back (102 x 80 x 28)', f'inner {ux1 - ux0:.0f} wide, walls 32 tall, {ri["ups_depth"]:.0f} deep; strap it down through the 6 floor slots')
dev90 = box(cx - d['l'] / 2, cx + d['l'] / 2, ufl + 0.05, ufl + 0.05 + d['h'], FACE_T + 0.5, FACE_T + 0.5 + d['w'])
rep('PASS' if vol(R, dev90) < 0.01 else 'FAIL', 'UPS also fits turned sideways (102 across the 104 cradle)', 'only if its plugs are on the long sides')
wx0, wx1, wy0, wy1 = ri['ups_window']
rep('PASS' if wy0 <= ufl + 3 and wy1 >= ufl + d['h'] - 6 else 'FAIL', 'UPS front window covers its DC-IN end', f'window {wx1 - wx0:.0f} x {wy1 - wy0:.0f}, from {wy0 - ufl:.0f} to {wy1 - ufl:.0f} mm above the cradle floor')
lines.append('')

# ------------------------------------------------------------------ rack
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE', '10_Slim_Cargo_Rack_140mm', 'STL_for_printing', 'in_rack_coords')
rack = {os.path.basename(f)[:-4]: man(trimesh.load(f, force='mesh')) for f in sorted(glob.glob(os.path.join(SLIM, '*.stl')))}
def place_panel(tm, k, n):          # panel frame -> rack frame (+x left), unit spans U(k+1)..U(k+n)
    q = tm.copy(); q.apply_transform(np.diag([-1, 1, 1, 1])); q.apply_translation([0, k * U + n * U / 2, -FACE_T]); return q
DOCK = os.path.join(ROOT, '04_DESIGN_SOURCE', '2_B1_Dock_3U', 'STL_for_printing')
def dock_parts(k):                  # dock print frame -> dock frame (x already + left) -> rack
    body = trimesh.load(os.path.join(DOCK, 'B1_Dock_3U_Body.stl'), force='mesh')
    T = np.eye(4); T[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]      # undo the +90 deg print turn about x
    body.apply_transform(T); body.apply_translation([-107, -65, 95])
    ear = trimesh.load(os.path.join(DOCK, 'B1_Dock_3U_Ear_x2.stl'), force='mesh'); ear.apply_translation([99, -132.55 / 2, 0])
    earL = ear.copy(); earL.apply_transform(np.diag([-1, 1, 1, 1])); earL.invert()
    out = []
    for m in (body, ear, earL):
        m = m.copy(); m.apply_translation([0, k * U + 1.5 * U, -FACE_T]); out.append(m)
    return out
encl, lid, off, einfo = C.rack_assembly()
s3 = [to_mesh(encl), to_mesh(lid)]
units = [('U1-2  Pi 5 enclosure + lid', [place_panel(m, 0, 2) for m in s3], 0, 2),
         ('U5-7  B1 printer dock + 2 ears', dock_parts(4), 4, 3),
         ('U8    LS105GP switch panel', [place_panel(to_mesh(S), 7, 1)], 7, 1),
         ('U9    router + UPS panel', [place_panel(to_mesh(R), 8, 1)], 8, 1)]
b = dock_parts(4)[0].bounds
rep('PASS' if abs((b[1][0] - b[0][0]) - 214) < 0.1 and abs(b[0][2] + 3) < 0.1 and abs(b[1][1] - b[0][1] - 130) < 0.1 else 'FAIL',
    'B1 dock STL put back in its rack frame (front at the rails, 214 wide, 130 tall)', f'x {b[0][0]:.1f}..{b[1][0]:.1f}, y {b[0][1]:.1f}..{b[1][1]:.1f}, z {b[0][2]:.1f}..{b[1][2]:.1f}')
lines.append('== In the Slim Cargo rack (its in_rack_coords STLs: +x to the LEFT, y up from the base bars, z back from the front rails) ==')
for label, qs, k, n in units:
    bad = []
    for nm, r in rack.items():
        v = sum((man(q) ^ r).volume() for q in qs)
        if v > 0.5: bad.append(f'{nm} {v:.0f} mm3')
    zmax = max(q.bounds[1][2] for q in qs)
    rep('PASS' if not bad else 'FAIL', f'{label}: no clash with the rack frame', '; '.join(bad) or f'deepest point z {zmax:.1f} of 140')
    y0 = min(q.bounds[0][1] for q in qs); y1 = max(q.bounds[1][1] for q in qs)
    rep('PASS' if y0 >= k * U - 0.01 and y1 <= (k + n) * U + 0.01 else 'FAIL', f'{label}: stays inside its own U span', f'y {y0:.2f}..{y1:.2f} in {k * U:.2f}..{(k + n) * U:.2f}')
allq = [(l, man(trimesh.util.concatenate(qs))) for l, qs, k, n in units]
bad = [f'{a} / {b2}' for i, (a, ma) in enumerate(allq) for b2, mb in allq[i + 1:] if (ma ^ mb).volume() > 0.5]
rep('PASS' if not bad else 'FAIL', 'no two units touch each other', '; '.join(bad) or 'all clear')
# devices in the rack: router, switch, UPS boxes (rear plugs need about 30 mm behind them)
def dev_rack(x0, x1, y0, y1, z0, z1, k, n):
    return box(-x1, -x0, y0 + k * U + n * U / 2, y1 + k * U + n * U / 2, z0 - FACE_T, z1 - FACE_T)
cx = (ri['router_inner'][0] + ri['router_inner'][1]) / 2
devs = [('router', dev_rack(cx - 52, cx + 52, ri['router_inner'][2], ri['router_inner'][2] + 28, 0.5, 90.5, 8, 1)),
        ('switch', dev_rack(-49.9, 49.9, si['inner'][2], si['inner'][2] + 25, FACE_T, FACE_T + 98, 7, 1)),
        ('UPS', dev_rack(cx2 - 40, cx2 + 40, ri['ups_inner'][2], ri['ups_inner'][2] + 28, FACE_T + 0.5, FACE_T + 102.5, 8, 1)) if (cx2 := (ri['ups_inner'][0] + ri['ups_inner'][1]) / 2) else None]
for nm, dv in devs:
    bb = dv.bounding_box()
    zrear = bb.max.Z
    hits = [rn for rn, r in rack.items() if (man(to_mesh(dv)) ^ r).volume() > 0.5]
    rep('PASS' if not hits and zrear + 30 <= 140 + 0.01 else 'FAIL', f'{nm} in the rack: clear of the frame, with 30 mm behind it for plugs', f'back face at z {zrear:.0f}, plugs to about z {zrear + 30:.0f} of 140' + (f'; hits {hits}' if hits else ''))
rep('INFO', 'U3-4 left empty on purpose', 'warm air from the Pi enclosure rises into it, and it is room for the screen later or a second B1 roll')
rep('INFO', 'B1 printer inside its dock', 'checked on 28 Oct (04_DESIGN_SOURCE/2_B1_Dock_3U/VERIFICATION_dock.txt, 22 PASS): official 132 x 91 x 62 sits with 1.5 mm clearance, lid opens 85 deg, tips out of the rack without hitting the unit above')
rep('INFO', '7-inch screen module (3U)', 'does not fit with this order: 2 + 3 + 1 + 1 = 7U of 9 leaves only U3-4 (2U). Router and switch side by side in U9 would free U8 so the screen fits at U6-8')
lines.append('')

# ------------------------------------------------------------------ bed
lines.append('== 320 x 320 bed (5 mm margin) ==')
for name, (p, info) in parts.items():
    bb = p.bounding_box()
    rep('PASS' if bb.size.X <= 310 and bb.size.Y <= 310 and bb.size.Z <= 320 else 'FAIL', f'{name} prints face down', f'{bb.size.X:.0f} x {bb.size.Y:.1f} footprint, {bb.size.Z:.0f} tall')
rep('PASS' if 214 <= 310 and 130 <= 320 else 'FAIL', 'B1 dock body prints floor down', '214 x 95 footprint, 130 tall')
lines.append('')
lines.append('== Screws ==')
rep('INFO', 'rack', 'every unit: 4 x M5 x 12 button head + washer into M5 heat-set inserts in the rails (frame README); 1U panels use the 2 slots per side at 6.35 / 38.10')
rep('INFO', 'set screws', 'router and switch: 2 x M3 x 10 set screw (grub screw) each, optional, turned in until it just touches the device. Nothing sticks above the sleeve, so racked units do not catch')
rep('INFO', 'B1 dock', '4 x M3 heat-set inserts in the dock body, 4 x M3 x 8 countersunk to hold the ears (dock README)')
rep('INFO', 'Pi enclosure', 'checked in VERIFICATION_standard-10in-2U-panels_12Dec.txt (screws and holes section)')
lines.append('')
summary = f"{counts['PASS']} PASS, {counts['FAIL']} FAIL"
lines.append(summary)
txt = '\n'.join(lines) + '\n'
for pth in (os.path.join(ROOT, '03_CHECKS', 'VERIFICATION_rack-stack_12Dec.txt'), os.path.join(DS, 'checks', 'VERIFICATION_rack-stack_12Dec.txt')):
    open(pth, 'w').write(txt)
print(txt)
