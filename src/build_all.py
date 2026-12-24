import params as P
import parts as B

print("Derived: socket_z=%.2f side_wall=%.2f web_between_sockets=%.2f mid_web=%.2f bore=%.2f"
      % (P.SOCKET_Z, P.SIDE_WALL, P.WEB_BETWEEN_SOCKETS, P.MID_WEB, P.BORE_D))
jobs = [("end_plate", B.end_plate(), True), ("middle_leg", B.middle_leg(), True),
        ("calibration_plate", B.calibration_plate(), False), ("socket_coupon", B.socket_coupon(), False)]
for name, part, plate in jobs:
    bb = part.bounding_box()
    print(f"{name}: valid={part.is_valid} solids={len(part.solids())} vol={part.volume:.0f} mm3 "
          f"bbox={bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}")
    B.export(part, name, to_print=plate)

# --- top cover: STEP in use orientation, STL flipped so the smooth top face is on the bed ---
import os
from build123d import Rot, Pos, export_step, export_stl
cov = B.cover()
flip = Rot(180, 0, 0) * cov
bb = flip.bounding_box(); flip = Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * flip
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports")
export_step(cov, os.path.join(root, "step", "cover.step"))
export_stl(flip, os.path.join(root, "stl", "cover.stl"), tolerance=0.01, angular_tolerance=0.1)
b2 = cov.bounding_box()
print(f"cover: valid={cov.is_valid} solids={len(cov.solids())} vol={cov.volume:.0f} mm3 bbox={b2.size.X:.2f} x {b2.size.Y:.2f} x {b2.size.Z:.2f}")
