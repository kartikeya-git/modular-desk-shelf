import params as P, parts as B
c = B.cover()
bb = c.bounding_box()
print(f"cover valid={c.is_valid} solids={len(c.solids())} vol={c.volume:.0f} mm3 (~{c.volume*1.24e-3:.0f} g solid PLA)")
print(f"bbox {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}  z=[{bb.min.Z:.2f},{bb.max.Z:.2f}]  cut_d={P.COVER_CUT_D}")
print(f"top flush with plate top: {abs(bb.max.Z-P.PLATE_H)<1e-6};  crown wall={P.PLATE_H-(P.SOCKET_Z+P.COVER_CUT_D/2):.2f}  fin width at tip={P.PITCH-P.COVER_CUT_D:.2f}")
B.export(c, "cover", to_print=False, stl=True)   # use orientation for sims
from build123d import export_step
