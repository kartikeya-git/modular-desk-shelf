"""Snap-finger beam calc: prong stiffness, strain, insertion force, holding capacity (PLA, prongs bending in-plane)."""
import math, params as P
E = 3000.0                      # MPa (PLA, along the filaments: prongs print in the layer plane)
MU = 0.40                       # PLA on wood
b = P.PLATE_T                   # prong width along X (full plate thickness)
t = P.FINGER_NECK - P.FINGER_SLIT / 2
zc = P.WALL_H + P.WALL_SEAT
L = (zc + P.FINGER_BARB_Z) - (P.WALL_H - P.FINGER_SLIT_DEPTH)       # slit bottom -> barb
I = b * t**3 / 12
k = 3 * E * I / L**3
delta = P.FINGER_BARB_HALF - (P.PITCH - P.DOWEL_D) / 2 + 0.1        # squeeze per side to pass the throat (+0.1 mm margin)
eps = 1.5 * t * delta / L**2
ramp_deg = math.degrees(math.atan((P.FINGER_BARB_HALF - P.FINGER_TIP_HALF) / (P.FINGER_TOP_Z - P.FINGER_BARB_Z - 1.4)))   # from vertical
Nh = k * delta                                                       # peak inward force per prong
Fv_ins = Nh * (math.tan(math.radians(ramp_deg)) ** -1 + MU) / (1 - MU * math.tan(math.radians(ramp_deg)) ** -1) if False else Nh * (1 / math.tan(math.radians(ramp_deg)) + MU)
face = math.degrees(math.atan(P.FINGER_BARB_RISE / (P.FINGER_BARB_HALF - P.FINGER_NECK)))         # barb lower face vs horizontal
th = math.radians(face)
# load W_f/2 per barb on a face inclined `face` from horizontal: inward push = V*(tan th - mu)/(1 + mu tan th)  (friction helps)
fac = max((math.tan(th) - MU) / (1 + MU * math.tan(th)), 0.0)
print(f"prong {t:.1f} x {b:.1f} mm, free length {L:.1f} mm, k = {k:.2f} N/mm, squeeze {delta:.2f} mm/side (slit allows {P.FINGER_SLIT/2:.1f})")
print(f"peak bending strain {eps*100:.2f}% (PLA limit for repeated flex ~1%)")
print(f"lead-in ramp {ramp_deg:.0f} deg from vertical; push-in force ~ {10 * Fv_ins:.0f} N total for 5 fingers ({10 * Fv_ins / 9.81:.1f} kgf)")
print(f"barb lower face {face:.0f} deg from horizontal. Weight the 5 fingers can hold before the barbs are forced through the gap (per friction value):")
for mu in (0.0, 0.15, 0.25, 0.4):
    f = (math.tan(th) - mu) / (1 + mu * math.tan(th))
    cap = (k * delta) / f * 10 if f > 0 else float("inf")
    print(f"   mu={mu:.2f}: " + ("self-locking (cannot be pushed through)" if f <= 0 else f"{cap:.0f} N = {cap/9.81:.1f} kg"))
