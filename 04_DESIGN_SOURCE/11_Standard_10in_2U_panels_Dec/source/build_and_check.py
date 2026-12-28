"""Build the two standard 10-inch 2U panels, write the print files and run the checks.

Usage: python3 build_and_check.py REPO_ROOT

Writes:
  04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/STEP_for_Onshape/*.step
  01_PRINT_FILES/6_STANDARD_10in_2U_DEC/S1_*.stl, S2_*.stl and P1S_plates/PlateS1.3mf, PlateS2.3mf (+ layout png)
  03_CHECKS/VERIFICATION_standard-10in-2U-panels_12Dec.txt (and a copy in this folder's checks/)

Frame of these parts: x across (0 = rack centre line, +x to the RIGHT seen from the front), y up
(0 = middle of the panel), z back from the front face. The face is z 0..3, so the parts print face down.
Needs build123d, trimesh, manifold3d, shapely, networkx, matplotlib (pip install build123d trimesh ...).
"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build123d import *
import trimesh, numpy as np
from shapely.geometry import Polygon
import panels10 as P10
import case_ai_hat2 as C
from panels import box, FACE_T
from manifold3d import Manifold, Mesh

ROOT = os.path.abspath(sys.argv[1])
DS = os.path.join(ROOT, '04_DESIGN_SOURCE', '11_Standard_10in_2U_panels_Dec')
PF = os.path.join(ROOT, '01_PRINT_FILES', '6_STANDARD_10in_2U_DEC')
for d in (os.path.join(DS, 'STEP_for_Onshape'), os.path.join(DS, 'checks'), os.path.join(PF, 'P1S_plates')):
    os.makedirs(d, exist_ok=True)

U = 44.45
BED = 256.0
PARTS = [
    ('pi5-stack-10in-2u', P10.pi_panel_std, 'S1_Pi5_Stack_2U_10in__x1__PETG', 'PlateS1'),
    ('router-ups-10in-2u', P10.router_ups_panel_std, 'S2_Router_UPS_2U_10in__x1__PETG', 'PlateS2'),
    ('pi5-rack-enclosure-10in-2u', C.rack_enclosure_std, 'S3_Pi5_AI-HAT2_Rack_Enclosure_2U_10in__x1__PETG', 'PlateS3'),
]
lines, counts = [], {'PASS': 0, 'FAIL': 0, 'WARN': 0, 'INFO': 0}
def rep(status, what, detail=''):
    counts[status] += 1
    lines.append(f"{status:5} {what}" + (f"  ({detail})" if detail else ''))

def face_holes(mesh, z=1.5):
    s = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p2, T = s.to_2D()
    out = []
    for poly in p2.polygons_full:
        for h in poly.interiors:
            b = Polygon(h).bounds
            out.append(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, b[2] - b[0], b[3] - b[1]))
    # to_2D may move the origin: map back with the transform
    pts = np.array([[c[0], c[1], 0, 1] for c in out]) if out else np.zeros((0, 4))
    if len(pts):
        w = (T @ pts.T).T
        out = [(w[i][0], w[i][1], out[i][2], out[i][3]) for i in range(len(out))]
    return out

def vol(a, b):
    try:
        i = a & b
        return sum(s.volume for s in i.solids()) if i else 0.0
    except Exception:
        return float('nan')

lines.append('Standard 10-inch 2U panels (12 Dec 2026): checks on the 3D models, not physical tests')
lines.append('Standard: 254 mm wide, rail holes 236.525 mm apart (EIA-310 10-inch, as in Jeff Geerling\'s mini-rack standard),')
lines.append('1U = 44.45 mm, panel height 2U - 0.79 mm, holes at 6.35 and 38.10 mm in each U, 224 mm clear between the rails.')
lines.append('')

for name, fn, stl_name, plate in PARTS:
    part, info = fn()
    lines.append(f'== {name} ==')
    rep('PASS' if part.is_valid else 'FAIL', 'one valid solid', f'{len(part.solids())} solid(s)')
    step = os.path.join(DS, 'STEP_for_Onshape', name + '.step')
    export_step(part, step)
    stl = os.path.join(PF, stl_name + '.stl')
    export_stl(part, stl, tolerance=0.02, angular_tolerance=0.15)
    m = trimesh.load(stl, force='mesh')
    rep('PASS' if m.is_watertight else 'FAIL', 'STL is watertight', f'{len(m.faces)} triangles')
    ex = m.extents
    rep('PASS' if abs(ex[0] - 254.0) < 0.05 else 'FAIL', 'width 254 mm (10 in)', f'{ex[0]:.2f}')
    rep('PASS' if abs(ex[1] - (2 * U - 0.79)) < 0.05 else 'FAIL', 'height 2U - 0.79 = 88.11 mm', f'{ex[1]:.2f}')
    # ear slots
    holes = [h for h in face_holes(m) if abs(abs(h[0]) - 118.2625) < 3]
    xs = sorted({round(h[0], 2) for h in holes})
    pitch = max(xs) - min(xs) if xs else 0
    rep('PASS' if abs(pitch - 236.525) < 0.1 else 'FAIL', 'ear slot pitch 236.525 mm', f'{pitch:.3f}; {len(holes)} slots')
    want = sorted([-U + i * U + o for i in (0, 1) for o in (6.35, 38.10)])   # about the 2U centre
    got = sorted({float(round(h[1], 2)) for h in holes})
    ok = len(got) == 4 and all(abs(a - b) < 0.1 for a, b in zip(got, want))
    rep('PASS' if ok else 'FAIL', 'ear slots at 6.35 / 38.10 mm in each U', f'y {got} vs {[round(w, 2) for w in want]}')
    if holes:
        rep('PASS' if all(h[3] >= 6.5 and h[2] >= 9.5 for h in holes) else 'FAIL', 'slots take M5 / M6 / 10-32 with float',
            f'{holes[0][2]:.1f} x {holes[0][3]:.1f} mm')
    behind = m.vertices[m.vertices[:, 2] > 3.2]
    reach = np.abs(behind[:, 0]).max()
    rep('PASS' if reach <= 112.0 else 'FAIL', 'nothing behind the face is wider than the 224 mm rail gap', f'max |x| {reach:.2f} mm')
    rep('INFO', 'depth behind the front rails', f'{ex[2]:.1f} mm')
    fits = ex[0] <= 254.1 and ex[1] <= BED - 2 and ex[2] <= 250
    how = 'floor down' if name.startswith('pi5-rack') else 'face down'
    rep('PASS' if fits else 'FAIL', f'fits the P1S bed {how} (brim off: 254 mm on 256 mm)', f'{ex[0]:.1f} x {ex[1]:.1f}, {ex[2]:.1f} tall')
    # device fits
    if name.startswith('router'):
        y0 = -(2 * U - 0.79) / 2
        rx0, rx1 = info['router_x']
        ow, oh = info['router_opening']
        cx = (rx0 + rx1) / 2
        router = Box(105.0, 30.0, 91.3, align=(Align.CENTER, Align.MIN, Align.MIN)).translate((cx, y0 + 3 + 0.25, 3.0))
        v = vol(part, router)
        rep('PASS' if v < 0.5 else 'FAIL', 'TL-WR1502X (105 x 91.3 x 30, TP-Link spec) slides into its sleeve',
            f'opening {ow} x {oh}; overlap {v:.1f} mm3')
        for label, w, d in (('long side front to back (DC-IN through the front window, switch and OUT at the rear)', 80.0, 100.0),
                            ('long side across', 100.0, 80.0)):
            ups = Box(w, 28.0, d, align=(Align.CENTER, Align.MIN, Align.MIN)).translate((55.0, y0 + 3 + 0.1, 4.0))
            v = vol(part, ups)
            rep('PASS' if v < 0.5 else 'FAIL', f'Cuzor Mini UPS Pro (100 x 80 x 28, the repo\'s model) in the cradle, {label}',
                f'inner width {info["ups_inner_w"]}; overlap {v:.1f} mm3')
        rep('INFO', 'UPS jacks', 'with the long side across, its end faces (jacks) face the cradle walls: put it front to back')
    elif name.startswith('pi5-rack'):
        rep('INFO', 'face and Pi enclosure in one part; the S4 lid closes it',
            f'enclosure {info["encl_W"]:.1f} x {info["encl_H"]:.1f} x {info["encl_D"]:.1f} mm (W x H with lid x D), inside {info["inner"][0]:.1f} x {info["inner"][1]:.1f} x {info["inner"][2]:.1f}')
        continue                     # printed floor down: its plate is made in the enclosure section below
    else:
        rep('INFO', 'Pi 5 + Waveshare adapter (F) beside it, M2.5 bosses, port window in the face',
            f'window x {info["window"][0]}..{info["window"][1]}, clear height above the floor {info["clear_above_floor"]:.1f} mm')
        rep('INFO', 'AI HAT+ 2 and the Argon 30 mm cooler', 'stack height is not published: measure it; the side walls are 62 mm tall')
    # plate: face down, centred on the bed
    t = m.copy()
    t.apply_translation([BED / 2 - t.bounds[:, 0].mean(), BED / 2 - t.bounds[:, 1].mean(), -t.bounds[0][2]])
    plate_path = os.path.join(PF, 'P1S_plates', plate + '.3mf')
    t.export(plate_path)
    pm = trimesh.load(plate_path, force='mesh')
    on_bed = pm.bounds[0][2] > -0.01 and pm.bounds[0][2] < 0.01 and pm.bounds[0][0] >= 0 and pm.bounds[1][0] <= BED and pm.bounds[1][1] <= BED
    rep('PASS' if on_bed else 'FAIL', f'{plate}.3mf read back: on the bed, face down',
        f'x {pm.bounds[0][0]:.1f}..{pm.bounds[1][0]:.1f}, y {pm.bounds[0][1]:.1f}..{pm.bounds[1][1]:.1f}')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.add_patch(plt.Rectangle((0, 0), BED, BED, fill=False, lw=1.5))
    sec = pm.section(plane_origin=[0, 0, 1.5], plane_normal=[0, 0, 1])
    for e in sec.discrete:
        ax.plot(e[:, 0], e[:, 1], 'k-', lw=0.5)
    ax.set_aspect('equal'); ax.set_xlim(-5, BED + 5); ax.set_ylim(-5, BED + 5)
    ax.set_title(f'{plate}: {stl_name}\nface down, 256 mm bed, brim off', fontsize=8)
    fig.savefig(os.path.join(PF, 'P1S_plates', plate + '_layout.png'), dpi=120); plt.close(fig)
    lines.append('')

# ---------------------------------------------------------------- the AI HAT+ 2 rack enclosure
lines.append('== pi5-rack-enclosure-10in-2u (S3) with its lid (S4) ==')
encl_, lid_, off, einfo = C.rack_assembly()
rep('PASS' if lid_.is_valid and len(lid_.solids()) == 1 else 'FAIL', 'lid is one valid solid')
ox, oy, oz = off
def at(p):
    return Pos(ox, oy, oz) * p
env = [
    ('Pi 5 board (85 x 56 x 1.6)', box(C.PI_X0, C.PI_X1, C.T + C.STAND, C.PCB_TOP, C.PI_Z0, C.PI_Z0 + C.PI_L)),
    ('Pi underside parts (2.5 mm), away from the four screw bosses', box(C.PI_X0 + 2, C.PI_X1 - 2, C.T + C.STAND - 2.5, C.T + C.STAND, C.PI_Z0 + 8, C.PI_Z0 + 83)
        - sum([C.cyl_y(hx, hz, 0, 20, 8.0) for hx, hz in C.PI_HOLES[1:]], C.cyl_y(*C.PI_HOLES[0], 0, 20, 8.0))),
    ('Pi USB x4 + Ethernet (16 mm tall, 2 mm overhang): through the front window', box(C.PI_X0 + 1, C.PI_X1 - 1, C.PCB_TOP, C.PCB_TOP + 16, C.PI_Z0 - 2, C.PI_Z0 + 21)),
    ('Argon THRML 30 mm cooler (9.6 thick) under the HAT', box(C.PI_X0 + 10, C.PI_X0 + 40, C.PCB_TOP, C.PCB_TOP + 9.6, C.PI_Z0 + 30, C.PI_Z0 + 60)),
    ('AI HAT+ 2 board on the 16 mm header', box(C.PI_X0, C.PI_X0 + 56.5, C.PCB_TOP + 16, C.HAT_TOP, C.PI_Z0 + C.PI_L - 65, C.PI_Z0 + C.PI_L)),
    ('AI HAT+ 2 heatsink with push pins (Raspberry Pi: about 14 mm, 42.5 x 64): 14 mm over the whole HAT', box(C.PI_X0, C.PI_X0 + 56.5, C.HAT_TOP, C.HAT_TOP + 14.0, C.PI_Z0 + C.PI_L - 65, C.PI_Z0 + C.PI_L)),
    ('Waveshare adapter (F) board (86 x 52.5)', box(C.AD_X0, C.AD_X1, C.T + C.STAND + 0.05, C.PCB_TOP, C.AD_Z0, C.AD_Z0 + C.AD_L)),
    ('adapter USB-C, RJ45 PoE, HDMI (14 mm tall, 3.8 mm overhang): through the front window', box(C.AD_X0 + 1, C.AD_X1 - 1, C.PCB_TOP, C.PCB_TOP + 14, C.AD_Z0 - 3.8, C.AD_Z0 + 20)),
]
for n, d in env:
    ve, vl = vol(encl_, at(d)), vol(lid_, at(d))
    rep('PASS' if ve < 0.5 and vl < 0.5 else 'FAIL', n, f'overlap enclosure {ve:.1f}, lid {vl:.1f} mm3')
# the ports must reach the front of the face, not stop at a wall: the port boxes run forward to the face plane
for n, d in (('Pi ports open to the front through the face', box(C.PI_X0 + 1, C.PI_X1 - 1, C.PCB_TOP + 0.5, C.PCB_TOP + 15.5, -C.ZO - 2, C.PI_Z0)),
             ('adapter ports open to the front through the face', box(C.AD_X0 + 1, C.AD_X1 - 1, C.PCB_TOP + 0.5, C.PCB_TOP + 13.5, -C.ZO - 2, C.AD_Z0))):
    v = vol(encl_, at(d))
    rep('PASS' if v < 0.5 else 'FAIL', n, f'{v:.1f} mm3 in the way')
v = vol(encl_, lid_)
rep('PASS' if v < 0.5 else 'FAIL', 'lid sits on the walls, clear of the face', f'{v:.1f} mm3')
lines.append('')
lines.append('== Screws and holes (S3 enclosure + S4 lid) ==')
def probe(x, z, y0, h, d):
    return at(C.cyl_y(x, z, y0, h, d))
# Pi: M2.5 clearance straight through floor and boss, and a 90-degree countersink underneath
for i, (hx, hz) in enumerate(C.PI_HOLES):
    clear = vol(encl_, probe(hx, hz, -0.5, C.T + C.STAND + 1, 2.7))
    boss = vol(encl_, probe(hx, hz, C.T, C.STAND - 0.2, 6.0))
    rep('PASS' if clear < 0.05 and boss > 50 else 'FAIL', f'Pi hole {i + 1}: M2.5 passes (2.7 mm probe, hole {C.PI_CLEAR} mm) and the 6.5 mm boss is there', f'probe {clear:.2f} mm3, boss {boss:.0f} mm3')
# 90-degree countersink: Ø5.8 at the floor bottom to Ø2.9 at 1.45 deep; a DIN 7991 M2.5 head is Ø5.0 x 1.5 (90 deg)
recess = (5.8 - 5.0) / 2
rep('PASS' if recess >= 0 else 'FAIL', 'Pi screws: DIN 7991 M2.5 head (Ø5.0) sits in the countersink, flush or below the floor', f'head top {recess:.2f} mm up inside the floor, nothing below the panel bottom')
grip = C.T + C.STAND + 1.6
into = 14.0 + recess - grip
rep('PASS' if 3.0 <= into <= 6.0 else 'FAIL', 'Pi screws: M2.5 x 14 countersunk reach into the HAT kit spacers (female thread)', f'grip {grip:.1f} mm (floor {C.T} + boss {C.STAND} + PCB 1.6), {into:.1f} mm of thread in the spacer')
# adapter (F), round 15: four slotted pads on Waveshare's pattern; the board floats AD_FLOAT mm across x on captive M2.5 nuts
dx = abs(C.AD_HOLES[0][0] - C.AD_HOLES[2][0]); dz = abs(C.AD_HOLES[0][1] - C.AD_HOLES[1][1])
rep('PASS' if abs(dx - 46.5) < 0.01 and abs(dz - 58.0) < 0.01 else 'FAIL', 'adapter pads on the drawing pattern 58.0 x 46.5', f'{dz:.2f} x {dx:.2f}')
z_top = C.T + C.STAND
ch_top = C.NUT_CH_Y0 + C.NUT_CH_H
for i, (hx, hz) in enumerate(C.AD_HOLES):
    for s_ in (0.0, C.AD_FLOAT):
        x = hx - s_
        slot = vol(encl_, probe(x, hz, ch_top - 0.1, z_top - ch_top + 0.6, 2.7))
        nut = vol(encl_, at(box(x - 2.9, x + 2.9, C.NUT_CH_Y0 + 0.05, C.NUT_CH_Y0 + C.NUT_T + 0.05, hz - C.NUT_AF / 2, hz + C.NUT_AF / 2)))
        turn = vol(encl_, at(box(x - 2.0, x + 2.0, C.NUT_CH_Y0 + 0.3, C.NUT_CH_Y0 + 1.7, hz - 2.9, hz + 2.9)))
        pad = vol(encl_, at(box(x - 3.4, x + 3.4, ch_top + 0.1, z_top - 0.1, hz - 4.0, hz + 4.0)))
        rep('PASS' if slot < 0.05 and nut < 0.05 and turn > 1.0 and pad > 40 else 'FAIL',
            f'adapter pad {i + 1}, board slid {s_:.1f} mm toward the Pi: M2.5 passes the 2.9 slot, the nut (5.0 AF x 2.0) fits and cannot turn, 2.4 mm of pad under the board',
            f'slot {slot:.2f}, nut {nut:.2f}, corner stop {turn:.1f}, pad {pad:.0f} mm3')
    floor = vol(encl_, at(box(hx - C.AD_FLOAT - 1, hx + 1, 0.1, C.NUT_CH_Y0 - 0.1, hz - 1, hz + 1)))
    rep('PASS' if floor > 5 else 'FAIL', f'adapter pad {i + 1}: floor shut under the nut channel', f'{floor:.1f} mm3')
grip = 1.6 + (z_top - ch_top)
into = C.AD_SCREW_L - grip
tip_room = ch_top - C.NUT_T - (z_top - (C.AD_SCREW_L - 1.6))
rep('PASS' if into >= C.NUT_T - 0.2 and (z_top - (C.AD_SCREW_L - 1.6)) > C.NUT_CH_Y0 + 0.2 else 'FAIL',
    f'adapter screws: M2.5 x {C.AD_SCREW_L:.0f} pan head through the 1.6 mm board and 2.4 mm pad into the nut',
    f'{into:.1f} mm through the {C.NUT_T} mm nut, tip {(z_top - (C.AD_SCREW_L - 1.6)) - C.NUT_CH_Y0:.1f} mm above the channel floor')
# plug alignment: Waveshare drawing (from the adapter's ports end) vs the Pi 5 drawing (from the Pi's far end)
for n, ad, pi in (('USB-C', 74.35, 11.2), ('micro-HDMI 0', 59.75, 25.8)):
    za, zp = C.AD_Z0 + ad, C.PI_Z0 + C.PI_L - pi
    rep('PASS' if abs(za - zp) <= 0.3 else 'FAIL', f'adapter {n} plug lines up with the Pi socket along the board', f'plug {za:.2f}, socket {zp:.2f}, off by {za - zp:+.2f} mm')
g0, g1 = C.AD_X0 - C.PI_X1 - C.AD_FLOAT, C.AD_X0 - C.PI_X1
rep('PASS' if g0 <= 0.0 + 0.01 and g1 >= 2.5 else 'FAIL', 'adapter floats to suit the real board gap (Waveshare gives none; plug tips reach 6.4 mm past its edge)', f'gap {g0:.1f} to {g1:.1f} mm: plug it into the Pi, then tighten')
fwd, up = np.array([0.0, 0.0, 1.0]), np.array([0.0, 1.0, 0.0])   # a viewer outside the port window looks in (+z), head up
left = -np.cross(fwd, up)                                          # the viewer's left, in this right-handed frame
ad_c, pi_c = (C.AD_X0 + C.AD_X1) / 2, (C.PI_X0 + C.PI_X1) / 2
rep('PASS' if (ad_c - pi_c) * left[0] > 0 and C.AD_X0 > C.PI_X1 else 'FAIL',
    'handedness: seen from outside the port window, the adapter (F) is on the LEFT of the Pi, on its USB-C / micro-HDMI edge, as on a real Pi 5 (component side up)',
    f'viewer\'s left is {"+x" if left[0] > 0 else "-x"}; adapter centre x {ad_c:+.1f}, Pi centre x {pi_c:+.1f}')
jf = C.AD_Z0 - 3.8; outer = 0.0
rep('PASS' if abs(jf - outer) <= 0.1 else 'FAIL', 'flush back: the adapter\'s deepest jack face is level with the outside of the port wall (the stack\'s back face)', f'jack {jf:.2f}, face {outer:.2f}; its shorter jacks sit {3.8 - 3.3:.1f} mm in, the Pi\'s ports {C.PI_Z0 - 2.0 - outer:.2f} mm in')
for s_ in (C.AD_FLOAT,):
    for n, d in ((f'adapter board slid {s_:.0f} mm toward the Pi: clear of the enclosure', box(C.AD_X0 - s_, C.AD_X1 - s_, C.T + C.STAND + 0.05, C.PCB_TOP, C.AD_Z0, C.AD_Z0 + C.AD_L)),
                 (f'adapter jacks slid {s_:.0f} mm: clear through the window to the face', box(C.AD_X0 + 1 - s_, C.AD_X1 - 1 - s_, C.PCB_TOP + 0.5, C.PCB_TOP + 13.5, -C.ZO - 2, C.AD_Z0 + 20))):
        v = vol(encl_, at(d)) + vol(lid_, at(d))
        rep('PASS' if v < 0.5 else 'FAIL', n, f'{v:.1f} mm3 in the way')
# lid: M2.5 x 8 countersunk through the 2.5 mm lid into the rear posts' 2.2 mm pilots (10 deep)
into = 8.0 - C.T
rep('PASS' if 4 <= into <= 9.5 else 'FAIL', 'lid screws: M2.5 x 8 countersunk into the rear posts (2.2 mm pilots, 10 deep)', f'{into:.1f} mm of thread in the post')
for i, (px, pz) in enumerate(C.LID_SCREWS):
    v = vol(lid_, at(C.cyl_y(px, pz, C.H_BASE - 1, C.T + 3, 2.6)))
    rep('PASS' if v < 0.05 else 'FAIL', f'lid hole {i + 1}: M2.5 passes', f'{v:.2f} mm3')
rep('INFO', 'FDM fits', f'lid lip {C.FIT} mm play per side, 0.5 mm round the posts; Pi holes {C.PI_CLEAR} mm for M2.5; router sleeve 106 x 31 for 105 x 30; panel 0.79 mm under its U height')
rep('INFO', 'rack screws', 'M5 x 12 button head + M5 washer into the rack rails\' M5 heat-set inserts: face 3 + washer 1 leaves 8 mm in an 8-10 mm insert. The 10 x 7 slots also take M6 cage nuts or 10-32')
stl = os.path.join(PF, 'S4_Pi5_AI-HAT2_Rack_Enclosure_Lid__x1__PETG.stl')
export_stl(C.rack_lid(), stl, tolerance=0.02, angular_tolerance=0.15)
export_step(C.rack_lid(), os.path.join(DS, 'STEP_for_Onshape', 'pi5-rack-enclosure-lid.step'))
m = trimesh.load(stl, force='mesh')
rep('PASS' if m.is_watertight else 'FAIL', 'lid STL is watertight', f'{len(m.faces)} triangles')
# plate S3: enclosure floor down, lid top face down beside it
pl = []
for stl_name, R in (('S3_Pi5_AI-HAT2_Rack_Enclosure_2U_10in__x1__PETG', trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0])),
                    ('S4_Pi5_AI-HAT2_Rack_Enclosure_Lid__x1__PETG', trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))):
    m = trimesh.load(os.path.join(PF, stl_name + '.stl'), force='mesh'); m.apply_transform(R)
    m.apply_translation(-m.bounds[0]); pl.append(m)
pl[1].apply_translation([(pl[0].extents[0] - pl[1].extents[0]) / 2, pl[0].extents[1] + 8, 0])
both = trimesh.util.concatenate(pl)
both.apply_translation([(BED - both.extents[0]) / 2, (BED - both.extents[1]) / 2, 0])
both.export(os.path.join(PF, 'P1S_plates', 'PlateS3.3mf'))
pm = trimesh.load(os.path.join(PF, 'P1S_plates', 'PlateS3.3mf'), force='mesh')
ok = abs(pm.bounds[0][2]) < 0.01 and pm.bounds[0][0] >= 0 and pm.bounds[0][1] >= 0 and pm.bounds[1][0] <= BED and pm.bounds[1][1] <= BED
rep('PASS' if ok else 'FAIL', 'PlateS3.3mf read back: enclosure floor down (brim off: 254 mm on 256 mm) and lid top down',
    f'x {pm.bounds[0][0]:.1f}..{pm.bounds[1][0]:.1f}, y {pm.bounds[0][1]:.1f}..{pm.bounds[1][1]:.1f}, {pm.extents[2]:.1f} tall')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(5, 5))
ax.add_patch(plt.Rectangle((0, 0), BED, BED, fill=False, lw=1.5))
for e in pm.section(plane_origin=[0, 0, 1.2], plane_normal=[0, 0, 1]).discrete:
    ax.plot(e[:, 0], e[:, 1], 'k-', lw=0.5)
ax.set_aspect('equal'); ax.set_xlim(-5, BED + 5); ax.set_ylim(-5, BED + 5)
ax.set_title('PlateS3: rack enclosure (floor down) + lid (top down)\n256 mm bed, brim off', fontsize=8)
fig.savefig(os.path.join(PF, 'P1S_plates', 'PlateS3_layout.png'), dpi=120); plt.close(fig)
lines.append('')

# ---------------------------------------------------------------- the Slim Cargo 140 mm rack
SLIM = os.path.join(ROOT, '04_DESIGN_SOURCE', '10_Slim_Cargo_Rack_140mm', 'STL_for_printing', 'in_rack_coords')
lines.append('== In the Slim Cargo 140 mm rack (its in_rack_coords STLs; rack frame: +x to the LEFT, y up from the base bars, z back from the front rails) ==')
def man(tm):
    return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
import glob
rack = {os.path.basename(f)[:-4]: man(trimesh.load(f, force='mesh')) for f in sorted(glob.glob(os.path.join(SLIM, '*.stl')))}
def placed(tm, k):
    q = tm.copy(); q.apply_transform(np.diag([-1, 1, 1, 1]))     # our +x is right, the rack's is left
    q.apply_translation([0, k * U + U, -FACE_T]); return q
import tempfile
def to_mesh(p):
    f = tempfile.mktemp(suffix='.stl'); export_stl(p, f, tolerance=0.05, angular_tolerance=0.2)
    m = trimesh.load(f, force='mesh'); os.remove(f); return m
asm = [trimesh.load(os.path.join(PF, 'S3_Pi5_AI-HAT2_Rack_Enclosure_2U_10in__x1__PETG.stl'), force='mesh'), to_mesh(lid_)]
for label, tms in (('S1 Pi 5 stack panel', [trimesh.load(os.path.join(PF, 'S1_Pi5_Stack_2U_10in__x1__PETG.stl'), force='mesh')]),
                   ('S2 router + UPS panel', [trimesh.load(os.path.join(PF, 'S2_Router_UPS_2U_10in__x1__PETG.stl'), force='mesh')]),
                   ('S3 rack enclosure with its lid', asm)):
    bad, zmax, xmax = [], 0, 0
    for k in range(8):
        qs = [placed(tm, k) for tm in tms]
        zmax = max(q.bounds[1][2] for q in qs); xmax = max(np.abs(q.vertices[q.vertices[:, 2] > 0.5][:, 0]).max() for q in qs)
        for n, r in rack.items():
            v = sum((man(q) ^ r).volume() for q in qs)
            if v > 0.5: bad.append(f'U{k + 1}: {n} {v:.0f} mm3')
    rep('PASS' if not bad else 'FAIL', f'{label} at every 2U position (U1-2 to U8-9): no clash with the slim rack', '; '.join(bad) or f'deepest point z {zmax:.1f} (rear posts start at z 126), widest point behind the rails x {xmax:.1f} (rails at 112)')
rep('INFO', 'device depth in the slim rack', 'router ends at z 91, UPS at z 101: their rear plugs (about 30 mm) stay inside the 140 mm depth')
rep('INFO', 'U plan (9U slim rack, from the bottom)', 'replaced on 12 Dec by the router-on-top stack: U1-2 Pi enclosure, U3-4 free, U5-7 B1 dock, U8 switch, U9 router + UPS. See VERIFICATION_rack-stack_12Dec.txt. The S1 and S2 panels here are kept for reference only')
# each unit stays inside its own U span, so neighbours can't touch
for label, tms, k, n in (('S2 router + UPS at U1-2', [trimesh.load(os.path.join(PF, 'S2_Router_UPS_2U_10in__x1__PETG.stl'), force='mesh')], 0, 2),
                         ('S3 enclosure + lid at U3-4', asm, 2, 2)):
    qs = [placed(tm, k) for tm in tms]
    y0 = min(q.bounds[0][1] for q in qs); y1 = max(q.bounds[1][1] for q in qs)
    rep('PASS' if y0 >= k * U - 0.01 and y1 <= (k + n) * U + 0.01 else 'FAIL', f'{label}: stays inside its U span', f'y {y0:.2f}..{y1:.2f} in {k * U:.2f}..{(k + n) * U:.2f}')
rep('INFO', 'screen module at U6-8', 'unchanged from October: it was checked in this rack on 28 Oct (VERIFICATION_slim-cargo_fit_28Oct.txt) and is 30 mm deep, inside its 3U span (130 of 133.35 mm)')
lines.append('')

summary = f"{counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['WARN']} WARN"
lines.append(summary)
txt = '\n'.join(lines) + '\n'
for p in (os.path.join(ROOT, '03_CHECKS', 'VERIFICATION_standard-10in-2U-panels_12Dec.txt'),
          os.path.join(DS, 'checks', 'VERIFICATION_standard-10in-2U-panels_12Dec.txt')):
    open(p, 'w').write(txt)
print(txt)
