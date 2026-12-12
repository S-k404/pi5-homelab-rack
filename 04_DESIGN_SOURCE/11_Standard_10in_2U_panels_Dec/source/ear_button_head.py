# 12 Dec round 12: the 3U ear (B1 dock and screen) had a 90-degree countersink 6.4 mm across at the front for M3
# countersunk screws, centred 4.0 mm from the ear's inner edge, which left a 0.8 mm rim at that edge. This fills the
# countersink so the hole is a plain 3.4 mm M3 clearance hole (2.3 mm wall to the edge) for M3 x 8 button heads.
# Usage: python3 ear_button_head.py IN_EAR_STL OUT_EAR_STL
import sys, numpy as np, trimesh
from manifold3d import Manifold, Mesh
src, dst = sys.argv[1], sys.argv[2]
m = trimesh.load(src, force='mesh')
def man(tm): return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
def cyl(x, y, z0, h, r):
    c = trimesh.creation.cylinder(radius=r, height=h, sections=64); c.apply_translation([x, y, z0 + h / 2]); return man(c)
E = man(m)
holes = [(4.0, 21.3), (4.0, 111.3)]
for x, y in holes:
    E = E + cyl(x, y, 0.0, 2.0, 3.35)          # fill the countersink (it reaches 1.6 deep)
    E = E - cyl(x, y, -1.0, 5.0, 1.7)          # plain 3.4 mm clearance
out = E.to_mesh()
t = trimesh.Trimesh(vertices=out.vert_properties[:, :3], faces=out.tri_verts)
assert t.is_watertight
t.export(dst)
print('ear', np.round(t.bounds, 2).tolist(), 'volume', round(t.volume, 1), 'was', round(m.volume, 1))
