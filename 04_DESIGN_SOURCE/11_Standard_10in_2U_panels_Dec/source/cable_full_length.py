# Lays each 0.5 m UGREEN cable at its full length, so the renders show the real cable and not just the shortest path.
# E1 (router -> switch) has about 0.3 m to spare, so it is dressed as one flat hairpin loop down the back, in the same
# plane as E2 and E3 (z = 168, the plug + boot + 25 mm bend plane), with its length solved to exactly 500 mm.
# E2 and E3 keep their shortest dressed paths; their smaller spare (about 158 and 60 mm) is reported, not drawn.
# Usage: python3 cable_full_length.py CABLES_ROUTES_JSON OUT_JSON OUT_TXT
import sys, math, json, numpy as np
CJ, OJ, OT = sys.argv[1:4]
LEN, PLUG, OD, R, Z = 500.0, 45.0, 6.0, 25.0, 168.0
raw = json.load(open(CJ))
def fillet(pts, r, n=16):
    pts = [np.array(p, float) for p in pts]; out, rmin = [pts[0]], 1e9
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]; u, v = b - a, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        u, v = u / lu, v / lv; ang = math.acos(max(-1, min(1, float(u @ v))))
        if ang < 1e-3: out.append(b); continue
        t = math.tan(ang / 2); ru = min(r, lu / t if i == 1 else lu / 2 / t, lv / t if i == len(pts) - 2 else lv / 2 / t); rmin = min(rmin, ru)
        d = ru * t; p0, p1 = b - u * d, b + v * d; nrm = v - u; nrm /= np.linalg.norm(nrm); ctr = b + nrm * (ru / math.cos(ang / 2))
        e0, e1 = p0 - ctr, p1 - ctr
        for k in range(n + 1):
            s = k / n; out.append(ctr + (math.sin((1 - s) * ang) * e0 + math.sin(s * ang) * e1) / math.sin(ang))
    out.append(pts[-1]); return out, rmin
def length(p): return float(np.sum(np.linalg.norm(np.diff(np.array(p), axis=0), axis=1)))
e1 = np.array(raw['E1_router-to-switch']); a, b = e1[0], e1[-1]
def e1_route(y1):
    poly = [a, (a[0], a[1], Z), (a[0], y1, Z), (b[0], y1, Z), (b[0], b[1], Z), b]   # bends start at z 143: plug + boot stay straight
    return fillet(poly, R)
lo, hi = 100.0, 330.0
for _ in range(60):
    mid = (lo + hi) / 2; L = length(e1_route(mid)[0])
    if L > LEN: lo = mid
    else: hi = mid
y1 = (lo + hi) / 2; pts, rmin = e1_route(y1)
out = dict(raw); out['E1_router-to-switch'] = [list(map(float, p)) for p in pts]
json.dump(out, open(OJ, 'w'), indent=1)
lines, npass, nfail = [], 0, 0
def rep(ok, what, detail=''):
    global npass, nfail; npass += ok; nfail += (not ok); lines.append(f"{'PASS' if ok else 'FAIL'}  {what}" + (f'  ({detail})' if detail else ''))
lines.append('== The three 0.5 m UGREEN Cat 6 shielded cables at full length ==')
lines.append('      E1 router -> switch, E2 switch PoE+ -> Pi adapter (F), E3 switch -> Pi network. All lie flat at z 168 behind the plugs.')
L1 = length(pts)
rep(abs(L1 - LEN) < 1, 'E1 drawn at its full 0.5 m, spare dressed as one flat hairpin loop', f'{L1:.1f} mm; loop hangs down to {y1:.0f} mm above the rack floor, behind the screen')
rep(rmin >= R - 0.5, 'E1 loop: every bend at least 25 mm radius', f'tightest {rmin:.1f} mm')
for k in ('E2_switch-PoE-to-adapter-F', 'E3_switch-to-Pi-Ethernet'):
    Lk = length(raw[k]); rep(Lk <= LEN, f'{k[:2]} reaches with its 0.5 m', f'path {Lk:.0f} mm, {LEN - Lk:.0f} mm spare, taken up as a looser bow along its run')
def dense(p, step=1.0):
    p = np.array(p); o = []
    for i in range(len(p) - 1):
        n = max(1, int(np.linalg.norm(p[i + 1] - p[i]) / step)); o += [p[i] + (p[i + 1] - p[i]) * t / n for t in range(n)]
    return np.array(o + [p[-1]])
ks = list(out)
for i, k1 in enumerate(ks):
    for k2 in ks[i + 1:]:
        if not (k1.startswith('E1') or k2.startswith('E1')): continue
        A, B = dense(out[k1][2:-2] if k1[0] == 'E' else out[k1]), dense(out[k2][2:-2] if k2[0] == 'E' else out[k2])
        dm = min(float(np.min(np.linalg.norm(B - p, axis=1))) for p in A[::2])
        w = (OD + (OD if k2[0] == 'E' and k1[0] == 'E' else 4.4)) / 2
        rep(dm - w >= 0.5, f'{k1[:2]} and {k2[:2]} keep apart', f'{dm - w:.1f} mm between the cable surfaces')
P = np.array(pts)
rep(P[:, 2].max() + OD / 2 <= 171.01, 'E1 loop is no deeper than the other cables', f'deepest {P[:, 2].max() + OD / 2:.0f} mm behind the front rails')
rep(P[:, 0].min() - OD / 2 > -112 and P[:, 0].max() + OD / 2 < 112, 'E1 loop stays between the rack posts', f'x {P[:, 0].min():.0f} to {P[:, 0].max():.0f}')
lines.append(f'      {npass} PASS, {nfail} FAIL')
open(OT, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
