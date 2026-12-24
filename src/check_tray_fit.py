"""Exact CAD check of the sub-shelf in every rung: interference volume + min clearance, nominal and worst-case offsets."""
from build123d import Pos, Plane
import params as P, parts as B
H, T, bay = P.LEG_H_TRAY, P.PLATE_T, P.COVER_BAY
L = B.end_plate(H, slot=True)
R = Pos(2 * T + bay, 0, 0) * L.mirror(Plane.YZ)
tray0 = B.tray(bay)
y0 = -P.PLATE_W / 2 + P.SLOT_BACK_WALL
print(f"slot {P.SLOT_H} high, tab {P.TAB_T}, web {P.RUNG_PITCH - P.SLOT_H:.2f}, slot depth {P.SLOT_DEPTH}, engage {P.TRAY_ENGAGE}, tray {P.TRAY_T} thick")
print(f"{'rung':>4} {'z_bot':>6} | {'tray top-dowel gap':>18} | interference mm3 (centred / +x 1.5 / -x 1.5 / ceiling) | min dist to leg (centred)")
for i, zb in enumerate(B.rung_bottoms(H)):
    cx = T + bay / 2
    res = []
    for dx, dz in ((0, 0.4), (1.45, 0.0), (-1.45, 0.0), (0, 0.8)):          # tray rests on floor (dz=0) ... touches ceiling (dz=0.8)
        t = Pos(cx + dx, y0, zb + dz) * tray0
        v = (t & L).volume + (t & R).volume
        res.append(v)
    t = Pos(cx, y0, zb + 0.4) * tray0
    d = min(t.distance_to(L), t.distance_to(R))
    gap = (B.socket_z(H) - P.DOWEL_D / 2) - (zb + P.TRAY_T)
    print(f"{i:>4} {zb:6.1f} | {gap:18.1f} | " + " / ".join(f"{v:.2f}" for v in res) + f" | {d:.3f}")
