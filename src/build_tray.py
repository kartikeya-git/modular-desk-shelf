import params as P, parts as B
print(f"LEG_H_TRAY = {P.LEG_H_TRAY:.2f} mm ({P.LEG_H_TRAY/P.IN:.3f} in); slot z {P.TRAY_UNDERSIDE_Z:.2f}..{P.TRAY_UNDERSIDE_Z+P.SLOT_H:.2f}; groove zs {[round(z,1) for z in B.groove_zs(P.LEG_H_TRAY, True)]}")
H = P.LEG_H_TRAY
for name, part in [("end_plate_tray", B.end_plate(H, slot=True)), ("middle_leg_tray", B.middle_leg(H, slot=True)), ("tray", B.tray()), ("cover_tall", B.cover(H=H))]:
    bb = part.bounding_box()
    print(f"{name}: valid={part.is_valid} solids={len(part.solids())} vol={part.volume:.0f} mm3 bbox={bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} (~{part.volume*1.24e-3:.0f} g solid)")
