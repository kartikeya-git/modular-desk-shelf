import os, numpy as np, trimesh
import params as P, parts as B
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
for name, part in (("back_plate", B.back_plate()), ("hanging_wall", B.hanging_wall())):
    B.export(part, name, to_print=True, root=root)
    m = trimesh.load(os.path.join(root, "stl", f"{name}.stl"))
    n, a = m.face_normals, m.area_faces
    down = (n[:, 2] < -0.7071) & (m.triangles_center[:, 2] > 0.05)
    print(f"{name}: watertight={m.is_watertight} print bbox={np.round(m.extents,1)} vol={m.volume/1000:.1f} cm3 (~{m.volume*1.24e-3:.0f} g) | overhang>45deg area {a[down].sum():.1f} mm2 at z={np.unique(np.round(m.triangles_center[down][:,2],1))[:8]}")
