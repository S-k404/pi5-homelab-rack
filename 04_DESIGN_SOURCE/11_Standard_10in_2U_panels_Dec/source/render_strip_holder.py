# R8: the Belkin strip holder on the rack's right-hand side, at the back.
# Usage: python3 render_strip_holder.py HOLDER_RACK_STL OUT_PNG
import sys, os, numpy as np, trimesh, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
sys.path.insert(0, os.path.dirname(__file__))
import strip_holder as SH
h = trimesh.load(sys.argv[1]); OUT = sys.argv[2]
U = 44.45; H = 9 * U
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 7.5), gridspec_kw={'width_ratios': [1.15, 1]})
def section(ax, mesh, origin, normal, axes, flip=1, **kw):
    s = mesh.section(plane_origin=origin, plane_normal=normal)
    if s is None: return
    for e in s.discrete: ax.plot(flip * e[:, axes[0]], e[:, axes[1]], **kw)
# ---- left: top view, cut at y = 40 (rack seen from above, back at the top of the picture)
ax = a1; yc = 40.0
ax.add_patch(Rectangle((SH.X_FACE - 2.4, 0), 2.4, 140, fc='0.75', ec='k', lw=0.6))            # side skin
for z0 in (0, 126):
    ax.add_patch(Rectangle((112, z0), 28, 14, fc='0.75', ec='k', lw=0.6))                      # posts
ax.add_patch(Rectangle((137, 140), 3, 37.4, fc='#c9d6e8', ec='k', lw=0.6))                       # cover side wall
ax.add_patch(Rectangle((60, 175), 80, 2.4, fc='#c9d6e8', ec='k', lw=0.6))                       # cover back plate
section(ax, h, [0, yc, 0], [0, 1, 0], (0, 2), color='#1f5fa8', lw=1.6)
ax.add_patch(Rectangle((SH.CH_X0 + SH.FIT, SH.CH_Z0 + SH.FIT), SH.S_W, SH.S_H, fc='#f4f4f4', ec='#555', lw=1, hatch='//'))
ax.text(SH.CH_X0 + SH.FIT + SH.S_W / 2, SH.CH_Z0 + SH.FIT + SH.S_H / 2, 'Belkin\nstrip\n41 x 41', ha='center', va='center', fontsize=8)
ax.add_patch(Rectangle((SH.CH_X0 + 3, 140), 36, 55, fc='none', ec='#c0392b', ls='--', lw=1))
ax.text(SH.CH_X0 + 21, 168, 'adapter\nplugged in\n(size varies)', ha='center', va='center', fontsize=7, color='#c0392b')
ax.annotate('', xy=(SH.CH_X0 + 21, 150), xytext=(SH.CH_X0 + 21, 141), arrowprops=dict(arrowstyle='->', color='#c0392b'))
ax.plot([SH.X_FACE - 10, SH.CH_X0], [SH.SCREW_Z] * 2, color='#e67e22', lw=3)
ax.text(125, SH.SCREW_Z - 24, 'M5 x 12 into an\ninsert in the\nrear post', fontsize=7, color='#b35900', ha='center')
ax.text(122, 60, 'rack side\n(units inside)', fontsize=8, ha='center')
ax.text(115, 186, 'back cover', fontsize=8, color='#34495e')
ax.text(166, 88, 'holder (A2)', fontsize=9, color='#1f5fa8', ha='center')
ax.plot([110, 210], [-12, -12], 'k-', lw=2); ax.text(160, -20, '100 mm', ha='center', fontsize=8)
ax.set_xlim(98, 215); ax.set_ylim(-28, 205); ax.set_aspect('equal')
ax.set_xlabel('across the rack, mm (right-hand side)'); ax.set_ylabel('front (0) to back, mm')
ax.set_title(f'Seen from above, cut {yc - SH.Y_FOOT:.0f} mm above the desk\nsockets face the back, flush with the frame', fontsize=10)
# ---- right: seen from behind (the rack's right side is on the left of this picture)
ax = a2; fl = -1
ax.add_patch(Rectangle((-140, SH.Y_FOOT), 280, H + 22 - SH.Y_FOOT, fc='0.93', ec='k', lw=0.8))   # rack outline
for k in (3, 6):
    ax.add_patch(Rectangle((-140, k * U), 280, 0.01, ec='0.6', lw=0.5))
ax.text(0, 200, 'back cover\n(rack seen from behind)', ha='center', fontsize=9, color='0.35')
section(ax, h, [0, 0, SH.D - 0.3], [0, 0, 1], (0, 1), flip=fl, color='#1f5fa8', lw=1.6)
x0 = fl * (SH.CH_X0 + SH.FIT); ax.add_patch(Rectangle((x0 - SH.S_W, SH.Y_FL), SH.S_W, SH.S_L, fc='#f4f4f4', ec='#555', lw=1))
for i in range(3):
    yc_ = SH.Y_FL + SH.S_L * (i + 0.5) / 3
    ax.add_patch(Circle((x0 - SH.S_W / 2, yc_), 15, fc='white', ec='#555', lw=0.8))
for ty in SH.TIE_Y:
    ax.plot([x0 - SH.S_W - 2, x0 + 2], [ty, ty], color='#7f8c8d', lw=1.2, ls=':')
ax.text(x0 - SH.S_W - 6, SH.TIE_Y[1], 'zip tie\n(travel)', fontsize=7, ha='right', va='center', color='#555')
ax.annotate('P1 UPS and P2 switch leads\ncome out of the bottom hood here', xy=(-95, -5), xytext=(-60, 60), fontsize=7, arrowprops=dict(arrowstyle='->'))
ax.plot([-100, 0], [-40, -40], 'k-', lw=2); ax.text(-50, -52, '100 mm', ha='center', fontsize=8)
ax.plot([-210, 160], [SH.Y_FOOT] * 2, color='k', lw=1.2); ax.text(150, SH.Y_FOOT - 12, 'desk', fontsize=8)
ax.set_xlim(-215, 160); ax.set_ylim(-60, H + 40); ax.set_aspect('equal')
ax.set_title('Seen from behind: the holder stands on the desk\nbeside the rack, screwed to the 2U base side', fontsize=10)
ax.set_xticks([]); ax.set_ylabel('height, mm')
fig.suptitle('R8  Belkin 3-socket strip holder: right-hand side of the rack (seen from the front), at the back', fontsize=11)
fig.tight_layout(); fig.savefig(OUT, dpi=130); print('ok', OUT)
