"""Visual assembly with the sub-shelf: end | 19.75 in bay | middle | 6 in bay (tray + cover) | end. Tall (tray-variant) legs."""
import os
from build123d import Cylinder, Align, Pos, Rot, Plane, Compound, export_stl
import params as P, parts as B
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", "preview_tray")
os.makedirs(out, exist_ok=True)
T, D, IN, H = P.PLATE_T, P.SOCKET_DEPTH, P.IN, P.LEG_H_TRAY
bay1, bay2 = 19.75 * IN, 6.0 * IN
x_mid = T + bay1; x_end = x_mid + T + bay2
szr = B.socket_z(H)
def dowels(x0, bay):
    return Compound([Pos(x0 - D, y, szr) * (Rot(0, 90, 0) * Cylinder(P.DOWEL_D / 2, bay + 2 * D, align=(Align.CENTER, Align.CENTER, Align.MIN))) for y in P.SOCKET_YS])
end = B.end_plate(H, slot=True); mid = B.middle_leg(H, slot=True)
tr = Pos(x_mid + T + bay2 / 2, -P.PLATE_W / 2 + P.SLOT_BACK_WALL, B.rung_bottoms(H)[2]) * B.tray(bay2)
parts = {"end_L": end, "mid": Pos(x_mid, 0, 0) * mid, "end_R": Pos(x_end + T, 0, 0) * end.mirror(Plane.YZ),
         "dowels_A": dowels(T, bay1), "dowels_B": dowels(x_mid + T, bay2),
         "cover": Pos(x_mid + T + P.COVER_END_GAP, 0, 0) * B.cover(bay2, H=H), "tray": tr,
         "wall": Pos(T + 9.0 * IN, 0, szr - (P.WALL_H + P.WALL_SEAT)) * B.hanging_wall(),
         "back": Pos(T + 40.0, (P.BACK_GAP - 2) * P.PITCH, szr) * B.back_plate()}
for k, v in parts.items():
    export_stl(v, os.path.join(out, k + ".stl"), tolerance=0.02, angular_tolerance=0.1)
print("overall %.2f in, leg height %.3f in, tray y %.1f..%.1f" % ((x_end + T) / IN, H / IN, -P.PLATE_W / 2 + P.SLOT_BACK_WALL, -P.PLATE_W / 2 + P.SLOT_BACK_WALL + P.TRAY_DEPTH))
