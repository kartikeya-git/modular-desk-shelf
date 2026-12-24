"""Exact CAD checks for the hanging wall: seated clearance, drop-to-catch, and the squeeze-through insertion path."""
from build123d import Cylinder, Pos, Rot, Compound
import params as P, parts as B
zc = P.WALL_H + P.WALL_SEAT
ys = [(i - (P.N_DOWELS - 1) / 2) * P.PITCH for i in range(P.N_DOWELS)]
def dowels(d, zoff=0.0):
    return Compound([Pos(P.PLATE_T / 2, y, zc + zoff) * (Rot(0, 90, 0) * Cylinder(d / 2, 60)) for y in ys])
wall = B.hanging_wall()
print(f"dowel centre z={zc:.2f}; gap at the throat = {P.PITCH - P.DOWEL_D:.2f} mm (half {(P.PITCH - P.DOWEL_D)/2:.2f}); barb half-width {P.FINGER_BARB_HALF}")
print("\n1) seated (wall hanging, dowel D vs wall): interference mm3 / min distance / drop before the barbs catch")
for d in (21.8, 22.0, 22.2):
    dw = dowels(d)
    inter = (wall & dw).volume
    dist = wall.distance_to(dw)
    # drop: raise dowels step by step until the barbs touch (dowel moves up == wall drops)
    drop = None
    for k in range(0, 41):
        z = k * 0.1
        if (wall & dowels(d, z)).volume > 0.01: drop = z; break
    print(f"   D={d}: interference {inter:.3f}, min distance {dist:.3f}, barbs catch after {'>4.0' if drop is None else f'{drop:.1f}'} mm of drop")
print("\n2) insertion: heads squeezed to half-width h, wall pushed up through the dowels (D=22.2): worst interference along the path")
for h in (5.3, 5.2, 5.0):
    wsq = B.hanging_wall(barb_half=h)
    worst = 0.0
    for k in range(0, 61):
        zoff = -30 + k * 0.5                                            # wall raised by zoff relative to the seated pose... (dowels shift opposite)
        worst = max(worst, (wsq & dowels(22.2, -zoff)).volume)
    print(f"   head half {h}: max interference {worst:.2f} mm3 over a 30 mm push-up  -> {'passes' if worst < 0.01 else 'COLLIDES'}")
print("\n3) neck/finger vs dowels at the saddle: min distance wall-to-dowel at D=22.0 = %.3f" % wall.distance_to(dowels(22.0)))
