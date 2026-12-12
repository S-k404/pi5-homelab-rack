import sys, os
sys.path.insert(0, '/home/claude/pi5-homelab-rack/04_DESIGN_SOURCE/11_Standard_10in_2U_panels_Dec/source')
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
import case_ai_hat2 as C
from build123d import export_stl
import trimesh, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon as MPoly
base = C.case_base()
export_stl(base, '/tmp/r7/base.stl')
m = trimesh.load('/tmp/r7/base.stl')

def draw_section(ax, origin, normal, to2d, fc='#cfd8dc'):
    s = m.section(plane_origin=origin, plane_normal=normal)
    if s is None: return
    for poly in s.discrete:
        p = np.array([to2d(q) for q in poly])
        ax.add_patch(MPoly(p, closed=True, fc=fc, ec='#37474f', lw=0.8))

fig = plt.figure(figsize=(17, 11.5), dpi=130)
fig.suptitle('R7  Pi 5 enclosure, round 15: seen from BEHIND the rack (where the cables are). Pi on your right, adapter (F) on your left, as on a real Pi 5.\n'
             'All sizes in mm, to scale. Grey = printed part (cut), green = Pi 5, blue = adapter (F), orange = steel.', fontsize=11)

# ---------- 1. top view, lid off, cut through the pads ----------
ax = fig.add_axes([0.03, 0.30, 0.55, 0.62])
u = lambda x: -x                                    # seen from behind: -x on the viewer's right
ycut = C.T + C.STAND - 0.6
draw_section(ax, (0, ycut, 0), (0, 1, 0), lambda q: (u(q[0]), q[2]))
# Pi board
ax.add_patch(Rectangle((u(C.PI_X1), C.PI_Z0), C.PI_X1 - C.PI_X0, 85, fc='#a5d6a7', ec='#1b5e20', lw=1.2, alpha=0.55))
ax.text(u((C.PI_X0 + C.PI_X1) / 2), C.PI_Z0 + 55, 'Raspberry Pi 5\n(AI HAT+ 2 above it)', ha='center', fontsize=9, color='#1b5e20')
# adapter at gap 3 (as printed) and gap 0 (slid fully toward the Pi)
ax.add_patch(Rectangle((u(C.AD_X1), C.AD_Z0), C.AD_W, 86, fc='#90caf9', ec='#0d47a1', lw=1.2, alpha=0.5))
ax.add_patch(Rectangle((u(C.AD_X1 - C.AD_FLOAT), C.AD_Z0), C.AD_W, 86, fc='none', ec='#0d47a1', lw=1.0, ls='--'))
ax.text(u((C.AD_X0 + C.AD_X1) / 2), C.AD_Z0 + 55, 'Waveshare adapter (F)\nsolid: 3 mm gap\ndashed: slid 3 mm to the Pi', ha='center', fontsize=9, color='#0d47a1')
# plugs line up
for name, zz in (('USB-C', C.PI_Z0 + 85 - 11.2), ('micro-HDMI 0', C.PI_Z0 + 85 - 25.8)):
    ax.plot([u(C.PI_X1) - 0, u(C.AD_X0)], [zz, zz], color='#e65100', lw=2.5)
    ax.text(u(C.PI_X1) - 1.5, zz + 1.2, f'{name} plug, z {zz:.2f} on both boards', fontsize=7.5, color='#e65100', ha='left')
# screws + nuts
for hx, hz in C.AD_HOLES:
    ax.add_patch(plt.Circle((u(hx), hz), 1.25, fc='#ff9800', ec='k', lw=0.6))
    ax.add_patch(plt.Circle((u(hx - C.AD_FLOAT), hz), 1.25, fc='none', ec='#ff9800', lw=0.8, ls='--'))
# back wall marker
ax.annotate('BACK of the rack: port window, jacks flush with this face', xy=(0, -1), xytext=(0, -14), ha='center', fontsize=9,
            arrowprops=dict(arrowstyle='->'))
ax.text(u(C.XI0) + 2, C.ZI1 - 6, 'Pi side', fontsize=9); ax.text(u(C.XI1) - 2, C.ZI1 - 6, 'adapter side', fontsize=9, ha='right')
ax.set_title(f'1. Top view, lid off, cut {ycut:.1f} mm above the floor (through the 4 adapter pads and their slots)', fontsize=10)
ax.set_xlim(u(C.XI1) - 8, u(C.XI0) + 8); ax.set_ylim(-18, C.D + 4); ax.set_aspect('equal'); ax.grid(alpha=0.25)
ax.set_xlabel('across (mm)'); ax.set_ylabel('depth from the back face (mm)')
ax.plot([u(C.XI1) - 2, u(C.XI1) + 48], [-9, -9], color='k', lw=3); ax.text(u(C.XI1) + 23, -7.5, '50 mm', ha='center', fontsize=8)

# ---------- 2. back elevation ----------
ax = fig.add_axes([0.62, 0.55, 0.36, 0.37])
draw_section(ax, (0, 0, C.T / 2), (0, 0, 1), lambda q: (u(q[0]), q[1]))
pt = C.PCB_TOP
ax.add_patch(Rectangle((u(C.WIN[1]), C.WIN[2]), C.WIN[1] - C.WIN[0], C.WIN[3] - C.WIN[2], fc='white', ec='#37474f', lw=0.8))
def jack(x0, x1, h, lab, col):
    ax.add_patch(Rectangle((u(x1), pt), x1 - x0, h, fc=col, ec='k', lw=0.8, alpha=0.8))
    ax.text(u((x0 + x1) / 2), pt + h + 0.8, lab, ha='center', fontsize=7)
e = C.PI_X1 - 10.25
jack(e - 8, e + 8, 13.5, 'Pi RJ45\n(E3)', '#a5d6a7')
jack(C.PI_X1 - 29.1 - 7.5, C.PI_X1 - 29.1 + 7.5, 16.0, 'USB 3', '#a5d6a7')
jack(C.PI_X1 - 47.0 - 7.5, C.PI_X1 - 47.0 + 7.5, 16.0, 'USB 2', '#a5d6a7')
jack(C.AD_X0 + 22.0, C.AD_X0 + 38.5, 13.5, 'adapter RJ45\nPoE in (E2)', '#90caf9')
jack(C.AD_X0 + 0.6, C.AD_X0 + 18.6, 6.5, 'HDMI\n(screen)', '#90caf9')
ax.set_title('2. Back elevation: one open window, no bar. Deepest adapter jack\nlevel with the outer back face, the rest 0.5 to 2.4 mm inside', fontsize=10)
ax.set_xlim(u(C.XI1) - 5, u(C.XI0) + 5); ax.set_ylim(-2, C.H_BASE + 4); ax.set_aspect('equal'); ax.grid(alpha=0.25)
ax.set_xlabel('across, seen from behind (mm)'); ax.set_ylabel('height (mm)')

# ---------- 3. section through one pad ----------
ax = fig.add_axes([0.62, 0.06, 0.36, 0.40])
hx, hz = C.AD_HOLES[2]
draw_section(ax, (0, 0, hz), (0, 0, 1), lambda q: (q[0], q[1]))
b0 = C.T + C.STAND
ax.add_patch(Rectangle((hx - 24, b0), C.AD_X1 - (hx - 24), 1.6, fc='#90caf9', ec='#0d47a1'))
ax.add_patch(Rectangle((hx - 2.5, C.NUT_CH_Y0), 5.0, 2.0, fc='#ff9800', ec='k'))       # nut
ax.add_patch(Rectangle((hx - 1.25, b0 + 1.6 - 6.0), 2.5, 6.0, fc='#bdbdbd', ec='k'))   # shank
ax.add_patch(Rectangle((hx - 2.25, b0 + 1.6), 4.5, 1.8, fc='#9e9e9e', ec='k'))         # pan head
ax.annotate('M2.5 x 6 pan head', (hx + 2.3, b0 + 2.5), (hx + 6, b0 + 6), fontsize=8, arrowprops=dict(arrowstyle='->'))
ax.annotate('adapter PCB 1.6', (hx - 8, b0 + 0.8), (hx - 14, b0 + 5), fontsize=8, arrowprops=dict(arrowstyle='->'))
ax.annotate('M2.5 hex nut 5.0 AF x 2.0,\ncaptive in its channel (cannot turn)', (hx, C.NUT_CH_Y0 + 1), (hx - 22, -6), fontsize=8, arrowprops=dict(arrowstyle='->'))
ax.annotate(f'slot 2.9 wide, {C.AD_FLOAT:.0f} mm long:\nthe board slides toward the Pi', (hx - 1.5, C.T + 4.5), (hx + 6, -6), fontsize=8, arrowprops=dict(arrowstyle='->'))
ax.set_title(f'3. Cut through one adapter pad (at depth {hz:.1f} mm): floor 2.5, nut channel, 2.4 mm of pad, board, screw', fontsize=10)
ax.set_xlim(hx - 26, hx + 22); ax.set_ylim(-9, b0 + 9); ax.set_aspect('equal'); ax.grid(alpha=0.25)
ax.set_xlabel('across (mm, case x)'); ax.set_ylabel('height (mm)')
ax.plot([hx - 24, hx - 14], [b0 + 7.5, b0 + 7.5], color='k', lw=3); ax.text(hx - 19, b0 + 8, '10 mm', ha='center', fontsize=8)
fig.text(0.03, 0.06, 'How it goes together: drop a nut into each of the 4 channels, set the Pi on its spacers, push the adapter (F) onto the Pi\'s USB-C and\n'
         'micro-HDMI 0 first, then let it sit on the pads wherever the plugs put it (0 to 3 mm gap), and only then tighten the 4 M2.5 x 6 screws.', fontsize=10)
out = sys.argv[1]
fig.savefig(out); print('saved', out)
