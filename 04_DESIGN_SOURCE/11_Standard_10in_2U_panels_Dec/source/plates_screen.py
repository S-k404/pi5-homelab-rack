import os, sys, json, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
PA = sys.argv[2] if len(sys.argv) > 2 else '.'   # folder with the STL parts
OUT = sys.argv[1]                      # where the 320 mm plates go
BED, MARGIN, GAP = 320.0, 5.0, 8.0
os.makedirs(OUT, exist_ok=True)
Rx = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [1, 0, 0])
Rz = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [0, 0, 1])
SRC = {
 'top1U': ('F1_Frame-Side-Top-1U__x2__PETG.stl', None, 'PETG', 0.25),
 'base2U': ('F2_Frame-Side-Base-2U__x2__PETG.stl', None, 'PETG', 0.25),
 'bar': ('F3_Frame-Base-Bar__x3__PETG.stl', 'bar', 'PETG', 0.30),
 'mod3U': ('F4_Frame-Side-3U__x4__PETG.stl', None, 'PETG', 0.25),
 'cap': ('F5_Frame-Cap-Half__x2__PETG.stl', None, 'PETG', 0.20),
 'handle': ('F6_Frame-Handle__x2__PETG.stl', None, 'PETG', 0.35),
 'dock': ('U01-03_B1-Dock-Body_3U__x1__PLA.stl', None, 'PLA', 0.15),
 'ear': ('Ear_3U_B1-and-screen__x4__PLA.stl', None, 'PLA', 0.20),
 'encl': ('U04-05_Pi5-UPS-Enclosure_2U__x1__PETG.stl', Rx(90), 'PETG', 0.20),
 'lid': ('U04-05_Pi5-Enclosure-Lid__x1__PETG.stl', Rx(-90), 'PETG', 0.20),
 'screen': ('U06-08_Screen-7in-Body_3U__x1__PLA.stl', None, 'PLA', 0.15),
 'clip': ('U06-08_Screen-Clip__x4__PLA.stl', None, 'PLA', 0.30),
 'panel': ('U09_Router-Switch-Panel_1U__x1__PETG.stl', None, 'PETG', 0.20),
 'blank': ('U04-05_UPS-Bay-Blank__x1__PETG.stl', None, 'PETG', 0.15),
 'covlo': ('C1_Back-Cover-Lower_U01-03__x1__PETG.stl', None, 'PETG', 0.20),
 'covmid': ('C2_Back-Cover-Middle_U04-06__x1__PETG.stl', None, 'PETG', 0.20),
 'covup': ('C3_Back-Cover-Upper_U07-09__x1__PETG.stl', None, 'PETG', 0.20),
 'dust': ('A1_Dust-Plugs_4x-RJ45_2x-HDMI__x1__PETG.stl', None, 'PETG', 1.00),
 'strip': ('A2_Belkin-Strip-Holder_right-side__x1__PETG.stl', None, 'PETG', 0.30),
}
DENS = {'PETG': 1.27, 'PLA': 1.24}
def load(key):
    f, tr, mat, inf = SRC[key]
    m = trimesh.load(os.path.join(PA, f), force='mesh')
    if isinstance(tr, str):   # saved at 45 deg for the 256 bed: lay it straight
        best = min(range(0, 180, 1), key=lambda a: m.copy().apply_transform(Rz(a)).extents[1])
        m.apply_transform(Rz(best))
    elif tr is not None:
        m.apply_transform(tr)
    m.apply_translation(-m.bounds[0])
    return m, mat, inf
def grams(m, mat, inf):
    V, A = m.volume / 1000, m.area / 100
    shell = min(V, A * 0.12)
    return (shell + inf * (V - shell)) * DENS[mat]
# plate list in build order: (name, [(key, count)], what to do after it)
PLATES = [
 ('P01_frame-top-1U_TEST', [('top1U', 1)], 'Test plate. Melt an M5 insert into one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Tune temperature here before the big parts.'),
 ('P02_frame-base-2U_1of2', [('base2U', 1)], '2U base side, 1 of 2. Its outer face has 4 small holes at the posts: they take the M5 inserts for the strip holder.'),
 ('P03_frame-base-2U_2of2', [('base2U', 1)], '2U base side, 2 of 2.'),
 ('P04_frame-base-bars', [('bar', 3)], 'Build the plinth: 2 base sides + 3 bars.'),
 ('P05_frame-3U_1of4', [('mod3U', 1)], '3U side, left, for the middle of the rack.'),
 ('P06_frame-3U_2of4', [('mod3U', 1)], '3U side, right. Stack both on the plinth: the rack is now 5U (U1-5).'),
 ('P07_U01-03_B1-dock-and-ears', [('dock', 1), ('ear', 2)], 'B1 dock body and its 2 ears. Inserts in, ears on, bolt it at U1-3, stand the B1 in it.'),
 ('P08_U04-05_pi5-UPS-enclosure', [('encl', 1)], 'Pi + UPS enclosure. Test-fit the Pi 5, AI HAT+ 2, adapter (F) and slide the UPS into its channel.'),
 ('P09_U04-05_pi5-lid', [('lid', 1)], 'Lid. Close the enclosure and bolt it at U4-5.'),
 ('P10_frame-3U_3of4', [('mod3U', 1)], '3U side, left, for the top.'),
 ('P11_frame-3U_4of4', [('mod3U', 1)], '3U side, right. Stack both: the rack is now 8U.'),
 ('P12_U06-08_screen-body', [('screen', 1)], 'Screen body, bezel face down on the plate.'),
 ('P13_U06-08_screen-ears-and-clips', [('ear', 2), ('clip', 4)], 'Screen ears x2 and clips x4. Inserts in, clip the screen in, ears on, bolt it at U6-8.'),
 ('P14_U09_router-switch-panel', [('panel', 1)], 'Router + switch panel, face down. Slide both in from the back, bolt it at U9.'),
 ('P15_frame-top-1U-and-handles', [('top1U', 1), ('handle', 2)], 'Second 1U top side and both handles.'),
 ('P16_frame-cap_1of2', [('cap', 1)], 'Cap half.'),
 ('P17_frame-cap_2of2', [('cap', 1)], 'Cap half. Join the halves, screw the cap and handles on: done.'),
 ('P18_U04-05_UPS-bay-blank_OPTIONAL', [('blank', 1)], 'Only if the UPS is out: slide the blank into the UPS channel from the back, vents to the front. Lying on its side plate, no supports.'),
 ('P19_back-cover-lower_U01-03', [('covlo', 1)], 'Back cover, lower hood. Back plate down, no supports. The two notches in its bottom take the power leads.'),
 ('P20_back-cover-middle_U04-06', [('covmid', 1)], 'Back cover, middle hood. Back plate down, no supports.'),
 ('P21_back-cover-upper_U07-09', [('covup', 1)], 'Back cover, upper hood. Back plate down, no supports. Fit all three last: 4 x M5 x 12 each into the rear rail inserts.'),
 ('P22_dust-plugs_RJ45-and-HDMI', [('dust', 1)], 'Dust plugs: 4 for RJ45 (switch ports 1-2 + 2 spare), 2 for HDMI. Flanges down, no supports. Print and try one before the rest.'),
 ('P23_belkin-strip-holder', [('strip', 1)], 'Belkin strip holder. Flat face (the one against the rack) down, no supports. 2 M5 inserts go in the 2U base side, not in this part.'),
]
def pack(meshes):
    # simple shelf packing, largest first, inside BED - 2*MARGIN
    W = BED - 2 * MARGIN
    order = sorted(range(len(meshes)), key=lambda i: -meshes[i].extents[1])
    x = y = rowh = 0.0; placed = [None] * len(meshes)
    for i in order:
        m = meshes[i]; w, d = m.extents[0], m.extents[1]
        if w > W and d <= W:
            m.apply_transform(Rz(90)); m.apply_translation(-m.bounds[0]); w, d = d, w
        if x + w > W: x, y, rowh = 0.0, y + rowh + GAP, 0.0
        q = m.copy(); q.apply_translation([x, y, 0]); placed[i] = q
        x += w + GAP; rowh = max(rowh, d)
    allb = trimesh.util.concatenate(placed).bounds
    sh = [(BED - (allb[1][0] - allb[0][0])) / 2 - allb[0][0], (BED - (allb[1][1] - allb[0][1])) / 2 - allb[0][1], 0]
    for q in placed: q.apply_translation(sh)
    return placed
rows = []
for name, items, note in PLATES:
    meshes, g, mats, labels = [], 0.0, set(), []
    for key, n in items:
        for _ in range(n):
            m, mat, inf = load(key); meshes.append(m); g += grams(m, mat, inf); mats.add(mat); labels.append(key)
    placed = pack(meshes)
    sc = trimesh.Scene()
    for i, q in enumerate(placed): sc.add_geometry(q, node_name=f'{name}_{labels[i]}_{i + 1}', geom_name=f'{name}_{labels[i]}_{i + 1}')
    sc.export(os.path.join(OUT, f'{name}.3mf'))
    back = trimesh.load(os.path.join(OUT, f'{name}.3mf'))
    b = back.bounds
    ok = b[0][0] >= MARGIN - 0.01 and b[0][1] >= MARGIN - 0.01 and b[1][0] <= BED - MARGIN + 0.01 and b[1][1] <= BED - MARGIN + 0.01 and abs(b[0][2]) < 0.01
    hrs = g / 20.0 + 0.25 * len(meshes) ** 0.5
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.add_patch(plt.Rectangle((0, 0), BED, BED, fill=False, lw=1.5))
    for q in placed:
        try:
            for e in q.section(plane_origin=[0, 0, 0.3], plane_normal=[0, 0, 1]).discrete: ax.plot(e[:, 0], e[:, 1], 'k-', lw=0.5)
        except Exception: pass
    ax.set_aspect('equal'); ax.set_xlim(-5, BED + 5); ax.set_ylim(-5, BED + 5)
    ax.set_title(f'{name}: {", ".join(f"{k} x{n}" for k, n in items)}\n320 x 320 bed, ~{g:.0f} g {"/".join(sorted(mats))}', fontsize=7)
    fig.savefig(os.path.join(OUT, f'{name}_layout.png'), dpi=110); plt.close(fig)
    rows.append(dict(plate=name, items=items, note=note, g=round(g), h=round(hrs, 1), mat='/'.join(sorted(mats)),
                     size=[round(v, 1) for v in (b[1] - b[0])], ok=bool(ok), objects=len(back.geometry)))
json.dump(rows, open(os.path.join(OUT, 'plates.json'), 'w'), indent=1)
for r in rows: print(r['plate'], r['ok'], r['objects'], r['size'], r['g'], 'g', r['h'], 'h', r['mat'])
print('total', sum(r['g'] for r in rows), 'g', round(sum(r['h'] for r in rows), 1), 'h')
