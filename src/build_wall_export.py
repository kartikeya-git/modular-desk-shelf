import os, numpy as np, trimesh
import params as P, parts as B
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
w = B.hanging_wall()
B.export(w, "hanging_wall", to_print=True, root=root)
m = trimesh.load(os.path.join(root, "stl", "hanging_wall.stl"))
n, a = m.face_normals, m.area_faces
down = (n[:, 2] < -0.7071) & (m.triangles_center[:, 2] > 0.05)
print(f"hanging_wall watertight={m.is_watertight} bbox={np.round(m.extents,1)} vol={m.volume/1000:.1f} cm3 ({m.volume*1.24e-3:.0f} g solid)")
print(f"overhang >45deg above the bed: {a[down].sum():.1f} mm2 at z={np.unique(np.round(m.triangles_center[down][:,2],1))[:8]}")
