"""Visual-only assembly matching the reference render: end | 19.75 in dowel bay | middle leg | 6 in cover bay | end."""
import os
from build123d import Cylinder, Align, Pos, Rot, Plane, Compound, export_stl
import params as P, parts as B

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", "preview")
os.makedirs(out, exist_ok=True)
T, D, IN = P.PLATE_T, P.SOCKET_DEPTH, P.IN
bay1, bay2 = 19.75 * IN, 6.0 * IN
x_mid = T + bay1
x_end = x_mid + T + bay2

def dowels(x_inner_left, bay):
    return Compound([Pos(x_inner_left - D, y, P.SOCKET_Z) *
                     (Rot(0, 90, 0) * Cylinder(P.DOWEL_D / 2, bay + 2 * D, align=(Align.CENTER, Align.CENTER, Align.MIN)))
                     for y in P.SOCKET_YS])

end = B.end_plate(); mid = B.middle_leg()
cov = Pos(x_mid + T + (bay2 - (bay2 - 2 * P.COVER_END_GAP)) / 2, 0, 0) * B.cover(bay2)
parts = {
    "end_L": end,
    "mid": Pos(x_mid, 0, 0) * mid,
    "end_R": Pos(x_end + T, 0, 0) * end.mirror(Plane.YZ),
    "dowels_A": dowels(T, bay1),
    "dowels_B": dowels(x_mid + T, bay2),
    "cover": cov,
}
for k, v in parts.items():
    export_stl(v, os.path.join(out, k + ".stl"), tolerance=0.02, angular_tolerance=0.1)
print("overall length: %.2f in" % ((x_end + T) / IN))
