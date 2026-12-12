import os, sys, json, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
PA = sys.argv[2] if len(sys.argv) > 2 else '/mnt/project-files/home-lab/print-all'   # the print-all folder (STLs)
OUT = sys.argv[1]                      # where the 320 mm plates go
BED, MARGIN, GAP = 320.0, 5.0, 8.0
os.makedirs(OUT, exist_ok=True)
Rx = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [1, 0, 0])
Rz = lambda a: trimesh.transformations.rotation_matrix(np.radians(a), [0, 0, 1])
SRC = {
 'top1U': ('1_rack-frame_slim-140mm/SlimCargo_SideModule_1U_Top_x2.stl', None, 'PETG', 0.25),
 'base2U': ('1_rack-frame_slim-140mm/SlimCargo_SideModule_2U_Base_x2.stl', None, 'PETG', 0.25),
 'mod3U': ('1_rack-frame_slim-140mm/SlimCargo_SideModule_3U_x4.stl', None, 'PETG', 0.25),
 'bar': ('1_rack-frame_slim-140mm/SlimCargo_BaseBar_x3.stl', 'bar', 'PETG', 0.30),
 'cap': ('1_rack-frame_slim-140mm/SlimCargo_CapHalf_x2.stl', None, 'PETG', 0.20),
 'handle': ('1_rack-frame_slim-140mm/SlimCargo_LowProfile_Handle_x2.stl', None, 'PETG', 0.35),
 'S2': ('4_router-ups_U1-2/S2_Router_UPS_2U_10in__x1__PETG.stl', None, 'PETG', 0.20),
 'S3': ('3_pi5-enclosure_U3-4/S3_Pi5_AI-HAT2_Rack_Enclosure_2U_10in__x1__PETG.stl', Rx(90), 'PETG', 0.20),
 'S4': ('3_pi5-enclosure_U3-4/S4_Pi5_AI-HAT2_Rack_Enclosure_Lid__x1__PETG.stl', Rx(-90), 'PETG', 0.20),
 'screen': ('2_screen-7in_U6-8/W4_Display7C_3U_Body__x1__PLA__WAIT-screen-4Nov.stl', None, 'PLA', 0.15),
 'ear': ('2_screen-7in_U6-8/07_Unit_Ear_3U__x4__PLA.stl', None, 'PETG', 0.15),
 'clip': ('2_screen-7in_U6-8/08_Display7C_Clip__x4__PLA.stl', None, 'PETG', 0.30),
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
 ('P01', [('top1U', 1)], 'Test: set M5 inserts in one rail hole and one joint boss; an M5 x 12 should bite and sit flush. Fix temps here before the big parts.'),
 ('P02', [('base2U', 1)], '2U base module, 1 of 2.'),
 ('P03', [('base2U', 1)], '2U base module, 2 of 2.'),
 ('P04', [('bar', 3)], 'Build the plinth: 2 base modules + 3 bars. It stands on its own (U1-2).'),
 ('P05', [('S2', 1)], 'Bolt S2 at U1-2. Test: router slides in, UPS straps down.'),
 ('P06', [('mod3U', 1)], '3U module, 1 of 2 for U3-5.'),
 ('P07', [('mod3U', 1)], '3U module, 2 of 2 for U3-5. Stack both on the plinth.'),
 ('P08', [('S3', 1)], 'Pi enclosure. Test-fit the Pi, HAT and adapter (F) on their bosses.'),
 ('P09', [('S4', 1)], 'Lid. Close S3 and bolt it at U3-4. Power up the Pi here.'),
 ('P10', [('mod3U', 1)], '3U module, 1 of 2 for U6-8.'),
 ('P11', [('mod3U', 1)], '3U module, 2 of 2 for U6-8.'),
 ('P12', [('screen', 1)], 'Screen body. Measure the screen first (165.0 / 124.2 / 8.0 mm).'),
 ('P13', [('ear', 2), ('clip', 4)], 'Screen ears and clips. Mount the screen at U6-8.'),
 ('P14', [('top1U', 1), ('handle', 2)], 'Second 1U top module and both handles (U9).'),
 ('P15', [('cap', 1)], 'Cap half.'),
 ('P16', [('cap', 1)], 'Cap half. Join the halves and screw the cap and handles on: done.'),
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
