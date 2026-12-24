import numpy as np, trimesh, os
import params as P

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", "stl")

# ---- 1. minimum wall around sockets (signed distance to the rounded-rect outline) ----
def sd_rounded_rect(y, z, w, h, r):
    # centred rounded rectangle; negative inside
    qy, qz = np.abs(y) - (w / 2 - r), np.abs(z - h / 2) - (h / 2 - r)
    return np.hypot(np.maximum(qy, 0), np.maximum(qz, 0)) + np.minimum(np.maximum(qy, qz), 0) - r

th = np.linspace(0, 2 * np.pi, 3600)
worst = 1e9
for y0 in P.SOCKET_YS:
    d = -sd_rounded_rect(y0 + P.BORE_D / 2 * np.cos(th), P.SOCKET_Z + P.BORE_D / 2 * np.sin(th),
                         P.PLATE_W, P.PLATE_H, P.CORNER_R)
    worst = min(worst, d.min())
print(f"min wall socket->plate outline : {worst:.2f} mm (top {P.TOP_MARGIN}, side {P.SIDE_WALL:.2f})")
print(f"wall between neighbouring sockets: {P.WEB_BETWEEN_SOCKETS:.2f} mm")
print(f"middle-leg web between pockets   : {P.MID_WEB:.2f} mm  (~{P.MID_WEB/0.2:.0f} layers at 0.2)")
gtop = P.GROOVE_Z1 + P.GROOVE_W / 2
print(f"groove top {gtop:.1f} mm vs socket bottom {P.SOCKET_Z - P.BORE_D/2:.1f} mm -> clearance {P.SOCKET_Z - P.BORE_D/2 - gtop:.1f}")

# ---- 2. overhang analysis in print orientation ----
for name in ["end_plate", "middle_leg", "cover", "calibration_plate", "socket_coupon"]:
    m = trimesh.load(os.path.join(root, f"{name}.stl"))
    n, a, c = m.face_normals, m.area_faces, m.triangles_center
    zmin = m.bounds[0][2]
    down = n[:, 2] < -0.7071            # steeper than 45 deg from vertical = overhang
    on_bed = c[:, 2] < zmin + 0.05
    over = down & ~on_bed
    print(f"\n{name}: watertight={m.is_watertight} bed contact={a[on_bed & (n[:,2] < -0.99)].sum():.0f} mm2 "
          f"bounds={np.round(m.bounds[1]-m.bounds[0],1)}")
    if over.any():
        zs = c[over, 2] - zmin
        # cluster by height
        order = np.argsort(zs)
        zs_s, a_s = zs[order], a[over][order]
        groups, start = [], 0
        for i in range(1, len(zs_s) + 1):
            if i == len(zs_s) or zs_s[i] - zs_s[i - 1] > 0.15:
                groups.append((zs_s[start], zs_s[i - 1], a_s[start:i].sum()))
                start = i
        for z0, z1, ar in groups:
            print(f"   overhang >45deg at z={z0:.2f}-{z1:.2f} mm : {ar:.0f} mm2")
    else:
        print("   no overhangs >45deg above the bed")
