import os, numpy as np, trimesh
import params as P, parts as B
H = P.LEG_H_TRAY
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
items = [("end_plate_tray", B.end_plate(H, slot=True), True), ("middle_leg_tray", B.middle_leg(H, slot=True), True), ("tray", B.tray(), False)]
for name, part, rot in items:
    B.export(part, name, to_print=rot, root=root)
    m = trimesh.load(os.path.join(root, "stl", f"{name}.stl"))
    n, a = m.face_normals, m.area_faces
    down = (n[:, 2] < -0.01) & (m.triangles_center[:, 2] > 0.05)       # downward faces above the bed
    steep = down & (n[:, 2] < -np.cos(np.radians(45)) * 0 - 0.7071)    # overhang worse than 45 deg
    print(f"{name:16s} watertight={m.is_watertight} bbox={np.round(m.extents,1)} vol={m.volume/1000:.1f} cm3 ({m.volume*1.24e-3:.0f} g solid) | overhang >45deg area {a[steep].sum():.1f} mm2 at z={np.unique(np.round(m.triangles_center[steep][:,2],1))[:6]}")
