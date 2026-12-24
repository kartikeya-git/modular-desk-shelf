"""Exports meshes + parameters for the Jolt simulations (use orientation, mm, X along dowels, Z up)."""
import json, os
from build123d import Box, Align, Plane, Pos, export_stl
import params as P, parts as B

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sim", "assets")
os.makedirs(out, exist_ok=True)
G = P.COVER_BAY
T = P.PLATE_T

end = B.end_plate()
plates = {"plate_L": end, "plate_R": Pos(2 * T + G, 0, 0) * end.mirror(Plane.YZ)}
for k, v in plates.items():
    export_stl(v, os.path.join(out, k + ".stl"), tolerance=0.01, angular_tolerance=0.1)

# --- cover, placed at its design position between the plates, then sliced into convex bands ---
cov = Pos(T + P.COVER_END_GAP, 0, 0) * B.cover()
L = G - 2 * P.COVER_END_GAP
x_c = T + P.COVER_END_GAP + L / 2          # local origin of the cover body: (x_c, 0, SOCKET_Z)
z0 = P.SOCKET_Z
fin_top = P.SOCKET_Z + P.COVER_CUT_D / 2 - 0.05
n_fin = 15
edges = [z0 + i * (fin_top - z0) / n_fin for i in range(n_fin + 1)] + [P.PLATE_H]
hulls = []
for a, b in zip(edges[:-1], edges[1:]):
    band = Pos(x_c, 0, a) * Box(L + 4, P.PLATE_W + 4, b - a, align=(Align.CENTER, Align.CENTER, Align.MIN))
    part = cov & band
    for s in part.solids():
        verts, _ = s.tessellate(0.03, 0.25)
        import numpy as np, trimesh
        arr = np.array([(v.X - x_c, v.Y, v.Z - z0) for v in verts])
        hv = trimesh.PointCloud(arr).convex_hull.vertices
        hulls.append([tuple(np.round(p, 4)) for p in hv.tolist()])
print("convex pieces:", len(hulls), " max pts/piece:", max(len(h) for h in hulls))
json.dump(hulls, open(os.path.join(out, "cover_hulls.json"), "w"))

cfg = dict(T=T, W=P.PLATE_W, H=P.PLATE_H, G=G, depth=P.SOCKET_DEPTH, bore=P.BORE_D, dowel=P.DOWEL_D,
           socket_z=P.SOCKET_Z, ys=P.SOCKET_YS, cover_L=L, cover_x=x_c, cover_cut=P.COVER_CUT_D,
           end_gap=P.COVER_END_GAP, chamfer=P.MOUTH_CHAMFER, top=P.PLATE_H)
json.dump(cfg, open(os.path.join(out, "config.json"), "w"), indent=1)
print(cfg)
