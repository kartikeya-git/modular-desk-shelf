"""Exact CAD checks for the back plate hanging in one dowel gap (dowels at y=+-16.5, z=0)."""
from build123d import Cylinder, Pos, Rot, Compound
import params as P, parts as B
L = P.BACK_LEN
def dowels(d, zoff=0.0):
    return Compound([Pos(L / 2, y, zoff) * (Rot(0, 90, 0) * Cylinder(d / 2, L + 40)) for y in (-P.PITCH / 2, P.PITCH / 2)])
bp = B.back_plate()
print("1) seated: interference / min distance / drop before the barbs catch")
for d in (21.8, 22.0, 22.2):
    drop = next((k * 0.1 for k in range(0, 41) if (bp & dowels(d, k * 0.1)).volume > 0.01), None)
    print(f"   D={d}: interference {(bp & dowels(d)).volume:.3f}, min distance {bp.distance_to(dowels(d)):.3f}, barbs catch after {'>4' if drop is None else f'{drop:.1f}'} mm drop")
print("2) insertion with the heads squeezed to half-width h (dowels D=22.2), push-up through the gap, 40 mm travel")
for h in (5.3, 5.0):
    sq = B.back_plate(barb_half=h)
    worst = max((sq & dowels(22.2, -(-40 + k * 0.5))).volume for k in range(0, 81))
    print(f"   h={h}: max interference {worst:.2f} mm3 -> {'passes' if worst < 0.01 else 'COLLIDES'}")
