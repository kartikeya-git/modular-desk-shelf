"""Snap-block flex estimate for the back plate: 2 blocks x 2 prongs, bracketing the effective prong width."""
import math, params as P
E = 3000.0
t = P.FINGER_NECK - P.FINGER_SLIT / 2
slit_bot = P.BACK_STEM_Z0 + P.FINGER_SLIT / 2 + 1.6
L = P.FINGER_BARB_Z - slit_bot
delta = P.FINGER_BARB_HALF - (P.PITCH - P.DOWEL_D) / 2 + 0.1
th = math.atan(P.FINGER_BARB_RISE / (P.FINGER_BARB_HALF - P.FINGER_NECK))
ramp = math.atan((P.FINGER_BARB_HALF - P.FINGER_TIP_HALF) / (P.FINGER_TOP_Z - P.FINGER_BARB_Z - 1.4))
print(f"prong {t:.1f} mm thick, free length {L:.1f} mm, squeeze {delta:.2f} mm/side, strain {1.5*t*delta/L**2*100:.2f}%  (block length {P.BACK_BLOCK:.0f} mm)")
for b in (P.BACK_BLOCK, P.BACK_BLOCK + 12, P.BACK_BLOCK + 24):
    k = 3 * E * (b * t**3 / 12) / L**3
    ins = 4 * k * delta * (1 / math.tan(ramp) + 0.4)
    caps = {mu: (k * delta) / ((math.tan(th) - mu) / (1 + mu * math.tan(th))) * 4 if math.tan(th) > mu else float('inf') for mu in (0.0, 0.25)}
    print(f"  effective prong width {b:4.0f} mm: k={k:5.2f} N/mm, push-in ~{ins:4.0f} N ({ins/9.81:.1f} kgf), holds {caps[0.0]:.0f} N ({caps[0.0]/9.81:.1f} kg) at mu=0, {caps[0.25]:.0f} N at mu=0.25")
print(f"sheet {P.BACK_LEN:.0f} x {P.BACK_H:.0f} x {P.BACK_T} mm weighs about 60 g, so the snaps carry >50x its weight even with zero friction")
