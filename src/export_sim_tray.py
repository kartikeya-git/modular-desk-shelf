"""Meshes + tray boxes for the Jolt sliding-fit simulation of the sub-shelf (use orientation, mm)."""
import json, os
from build123d import Plane, Pos, export_stl
import params as P, parts as B

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sim", "assets")
H, T, bay = P.LEG_H_TRAY, P.PLATE_T, P.COVER_BAY
end = B.end_plate(H, slot=True)
export_stl(end, os.path.join(out, "tray_leg_L.stl"), tolerance=0.01, angular_tolerance=0.1)
export_stl(Pos(2 * T + bay, 0, 0) * end.mirror(Plane.YZ), os.path.join(out, "tray_leg_R.stl"), tolerance=0.01, angular_tolerance=0.1)
cfg = dict(T=T, W=P.PLATE_W, H=H, bay=bay, zb=P.TRAY_UNDERSIDE_Z, slot_h=P.SLOT_H, slot_depth=P.SLOT_DEPTH, engage=P.TRAY_ENGAGE,
           back_wall=P.SLOT_BACK_WALL, depth=P.TRAY_DEPTH, tray_t=P.TRAY_T, boxes=B.tray_boxes(bay), rails=B.tray_rails(bay), rungs=B.rung_bottoms(H))
json.dump(cfg, open(os.path.join(out, "tray_config.json"), "w"))
print("boxes:", len(cfg["boxes"]), "H", round(H, 2), "slot", round(P.TRAY_UNDERSIDE_Z, 2), "-", round(P.TRAY_UNDERSIDE_Z + P.SLOT_H, 2))
