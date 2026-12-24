"""Exact (OpenCascade) clearance between the cover and the dowels, plus cover-to-leg gaps, over tolerance corners."""
from build123d import Cylinder, Align, Pos, Rot, Plane, Compound
import params as P, parts as B

T, G = P.PLATE_T, P.COVER_BAY
cover = Pos(T + P.COVER_END_GAP, 0, 0) * B.cover()
end = B.end_plate()
legL, legR = end, Pos(2 * T + G, 0, 0) * end.mirror(Plane.YZ)

def dowels(D, dy=0.0, dz_sag=True, pitch_err=0.0):
    sag = max(0.0, (P.BORE_D - D) / 2)
    out = []
    for i, y in enumerate(P.SOCKET_YS):
        yy = y + dy * sag + pitch_err * (1 if i % 2 else -1)
        out.append(Pos(T + G / 2, yy, P.SOCKET_Z - (sag if dz_sag else 0)) *
                   (Rot(0, 90, 0) * Cylinder(D / 2, G + 2 * P.SOCKET_DEPTH)))
    return Compound(out)

print("cover->leg gap:  left %.3f mm   right %.3f mm" % (cover.distance_to(legL), cover.distance_to(legR)))
print("\nclearance cover<->dowels with the cover at its DESIGN height (fins to dowel centre-line):")
print(" dowel D | all dowels centred | shifted +play (worst Y) | shifted -play | +/-0.1 pitch error + play")
for D in [21.6, 21.8, 22.0, 22.1, 22.2, 22.3, 22.4]:
    cells = []
    for kw in [dict(dy=0), dict(dy=1), dict(dy=-1), dict(dy=1, pitch_err=0.1)]:
        d = dowels(D, **kw)
        dist = cover.distance_to(d)
        inter = (cover & d).volume if dist < 1e-6 else 0.0
        cells.append(f"{dist:5.2f} mm" + (f" (overlap {inter:.0f} mm3)" if inter > 1 else "          "))
    print(f"  {D:5.1f}  | " + " | ".join(cells))
