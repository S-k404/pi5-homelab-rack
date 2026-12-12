import sys, json, numpy as np, trimesh
src = open(sys.argv[1]).read().split('# plate list in build order')[0]
src = src.replace("OUT = sys.argv[1]", "OUT = '/tmp/pd/out'").replace("PA = sys.argv[2] if len(sys.argv) > 2 else '.'", "PA = sys.argv[2]")
g = {}; exec(src, g)
plates = json.load(open(sys.argv[3]))
where = {}
for p in plates:
    for k, n in p['items']: where.setdefault(k, []).append(p['plate'].split('_')[0])
NAMES = {'top1U':'Frame side, top 1U','base2U':'Frame side, base 2U','bar':'Frame base bar','mod3U':'Frame side, 3U module','cap':'Frame cap half','handle':'Frame handle',
 'dock':'B1 dock body (U1-3)','ear':'3U ear (B1 dock and screen)','encl':'Pi 5 + UPS enclosure (U4-5)','lid':'Pi 5 enclosure lid','screen':'7-inch screen body (U6-8)',
 'clip':'Screen clip','panel':'Router + switch panel (U9)','blank':'UPS bay blank (optional)','covlo':'Back cover, lower hood (optional)','covmid':'Back cover, middle hood (optional)','covup':'Back cover, upper hood (optional)','dust':'Dust plugs, 4 RJ45 + 2 HDMI (one plate)'}
ORDER = ['top1U','base2U','bar','mod3U','cap','handle','panel','screen','clip','ear','encl','lid','blank','dock','covlo','covmid','covup','dust']
rows = []; tot = {'PETG':0,'PLA':0}
for k in ORDER:
    f, tr, mat, inf = g['SRC'][k]
    qty = int(f.split('__x')[1].split('__')[0])
    m, mat, inf = g['load'](k)
    e = m.extents
    gr = g['grams'](m, mat, inf)
    tot[mat] += gr * qty
    rows.append(f"| {NAMES[k]} | `{f[:-4]}` | {qty} | {mat} | **{e[0]:.1f} × {e[1]:.1f} × {e[2]:.1f}** | {inf*100:.0f} % | {gr:.0f} g | {', '.join(sorted(set(where[k])))} |")
print('\n'.join(rows)); print(tot)
