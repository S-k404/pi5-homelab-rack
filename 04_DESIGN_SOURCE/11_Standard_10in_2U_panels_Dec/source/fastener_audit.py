# Measures every round hole in the printed parts (sections every 0.5 mm along x, y and z) and checks each one against
# the screw or insert it is for. Usage: python3 fastener_audit.py STL_DIR OUT_TXT
import sys, os, math, glob, numpy as np, trimesh
from shapely.geometry import Polygon
D, OUT = sys.argv[1], sys.argv[2]
FDM = 'FDM holes print about 0.1-0.2 mm under size; the ranges below allow for that.'
# diameter rule: (min, max, what it is, fastener)
RULES = {
 'U04-05_Pi5-UPS-Enclosure_2U': [(5.5, 9.0, 'rack slot (10 x 7 stadium, measured as its round equivalent)', 'M5 x 12 flanged button head (ISO 7380-2) into the rail insert'),
                                 (2.0, 2.3, 'lid post pilot, 10 deep', 'M2.5 x 8 countersunk self-taps in'),
                                 (2.4, 2.6, 'UPS set-screw pilot through the outer wall', 'M3 x 10 set screw taps in (optional)'),
                                 (2.8, 3.1, 'Pi hole through floor + boss, countersunk below', 'M2.5 x 14 countersunk passes'),
                                 # round 15: the adapter (F) sits on 4 slotted pads (2.9 x 5.9 slots, captive M2.5 nuts),
                                 # checked in VERIFICATION_standard-10in-2U-panels; slots are not round, so not measured here
                                 (3.6, 5.9, 'countersink cone (section part-way down)', 'DIN 7991 M2.5 head 5.0 sits in the 5.8 cone')],
 'U04-05_Pi5-Enclosure-Lid': [(2.8, 3.1, 'lid hole', 'M2.5 x 8 countersunk passes'),
                              (3.6, 5.9, 'countersink cone', 'M2.5 head sits flush')],
 'U09_Router-Switch-Panel_1U': [(5.5, 9.0, 'rack slot (10 x 7 stadium, measured as its round equivalent)', 'M5 x 12 flanged button head (ISO 7380-2) into the rail insert'), (2.4, 2.6, 'set-screw pilot from the top, 2 router + 2 switch', 'M3 x 10 set screw taps in (optional)')],
 'Ear_3U_B1-and-screen': [(3.3, 3.6, 'ear-to-body hole (countersink filled this round)', 'M3 x 8 button head passes'),
                          (5.5, 9.0, 'rack hole', 'M5 x 12 flanged button head (ISO 7380-2, flange about 11 to 12 mm) into the rail insert')],
 'U06-08_Screen-7in-Body_3U': [(3.9, 4.2, 'insert hole, 6 deep: 4 ears + 4 clips', 'M3 heat-set insert (asks for a 4.0 hole)')],
 'U06-08_Screen-Clip': [(3.3, 3.6, 'clip hole', 'M3 x 8 button head passes')],
 'U01-03_B1-Dock-Body_3U': [(3.9, 4.2, 'ear insert hole, 6 deep', 'M3 heat-set insert')],
 'U04-05_UPS-Bay-Blank': [],
}
def holes(f):
    m = trimesh.load(f, force='mesh'); found = []
    for ax in range(3):
        lo, hi = m.bounds[0][ax], m.bounds[1][ax]
        for z in np.arange(lo + 0.3, hi - 0.2, 0.5):
            n = np.zeros(3); n[ax] = 1; o = np.zeros(3); o[ax] = z
            s = m.section(plane_origin=o, plane_normal=n)
            if s is None: continue
            try: p2, T = s.to_2D()
            except Exception: continue
            for P in p2.polygons_full:
                for h in P.interiors:
                    hp = Polygon(h)
                    if hp.length == 0: continue
                    circ = 4 * math.pi * hp.area / hp.length ** 2
                    d = 2 * math.sqrt(hp.area / math.pi)
                    if circ > 0.9 and 1.5 < d < 9.5:
                        c = trimesh.transform_points([[hp.centroid.x, hp.centroid.y, 0]], T)[0]
                        found.append((ax, np.delete(c, ax), z, d))
    # cluster by axis + centre (1.5 mm), keep the narrowest section (the hole) and the depth range
    cl = []
    for ax, c, z, d in found:
        for k in cl:
            if k['ax'] == ax and np.linalg.norm(k['c'] - c) < 1.5:
                k['d'].append(d); k['z'].append(z); break
        else:
            cl.append(dict(ax=ax, c=c, d=[d], z=[z]))
    return cl
lines = ['Fastener and hole audit, measured from the printed STL files (round 12, 12 Dec)', FDM, '']
npass = nfail = 0
table = []
for f in sorted(glob.glob(os.path.join(D, '*.stl'))):
    name = os.path.basename(f).split('__')[0]
    if name not in RULES: continue
    lines.append(f'== {os.path.basename(f)} ==')
    cl = holes(f)
    if not cl and not RULES[name]:
        lines.append('PASS  no holes: nothing to screw (slides in, held by the channel)'); npass += 1
    for k in sorted(cl, key=lambda k: min(k['d'])):
        dmin = float(np.median(sorted(k['d'])[:max(1, len(k['d']) // 2)]))   # the straight part of the hole
        depth = max(k['z']) - min(k['z']) + 0.5
        rule = next((r for r in RULES[name] if r[0] <= dmin <= r[1]), None)
        ok = rule is not None
        npass += ok; nfail += not ok
        axn = 'xyz'[k['ax']]
        lines.append(f"{'PASS' if ok else 'FAIL'}  hole {dmin:.2f} mm, {depth:.1f} deep, along {axn} at {np.round(k['c'], 1).tolist()}: "
                     + (f'{rule[2]} -> {rule[3]}' if ok else 'no rule matches this size'))
        if ok and not rule[2].startswith('countersink'): table.append((name, round(dmin, 1), rule[2], rule[3]))
    lines.append('')
lines.append('== Summary: one line per hole size ==')
seen = set()
for name, d, what, fast in table:
    if (name, d, what) in seen: continue
    seen.add((name, d, what)); n = sum(1 for t in table if t[:3] == (name, d, what))
    lines.append(f'  {name}: {n} x {d} mm, {what}: {fast}')
lines.append('')
lines.append(f'{npass} PASS, {nfail} FAIL')
open(OUT, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
