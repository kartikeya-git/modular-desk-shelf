"""Hand-calc strength/stiffness of the waffle tray (Euler-Bernoulli, ribs along the span act as T-beams)."""
import numpy as np
import params as P

E = 3000.0          # MPa, PLA printed in-plane (conservative; datasheets say 3.0-3.5 GPa)
SIGMA_ALLOW = 15.0  # MPa long-term allowable (about 1/3 of ~45 MPa layer-wise strength)
CREEP = 2.0         # deflection multiplier for months under load
L = P.COVER_BAY + 4.0   # span between supports (bay + a little of the rail)

def strip_props(t, bt=P.TRAY_BASE_T, rib=P.TRAY_RIB_W, pitch=P.TRAY_RIB_PITCH):
    """Section of one rib + its tributary base strip: returns I (mm^4), c_bot, c_top (mm), strip width."""
    h = t - bt
    A = [pitch * bt, rib * h]; y = [bt / 2, bt + h / 2]
    yb = sum(a * b for a, b in zip(A, y)) / sum(A)
    I = pitch * bt**3 / 12 + A[0] * (yb - y[0])**2 + rib * h**3 / 12 + A[1] * (yb - y[1])**2
    return I, yb, t - yb

print(f"span {L:.0f} mm, tray depth {P.TRAY_DEPTH:.0f} mm, rib pitch {P.TRAY_RIB_PITCH} mm, base {P.TRAY_BASE_T} mm, E={E:.0f} MPa")
print(f"{'tray t':>7} {'kg':>4} {'sag mm':>7} {'creep sag':>10} {'sigma MPa':>10} {'status'}")
for t in (5.0, 6.0, 7.0, 8.0):
    I1, cb, ct = strip_props(t)
    I = I1 * P.TRAY_DEPTH / P.TRAY_RIB_PITCH          # whole tray, load shared by all ribs
    for kg in (5, 10, 15):
        Pn = kg * 9.81
        sag = 5 * Pn * L**3 / (384 * E * I)
        M = Pn * L / 8
        sig = M * max(cb, ct) / I
        ok = "OK" if (sag * CREEP <= L / 150 and sig <= SIGMA_ALLOW) else "soft/over"
        print(f"{t:7.1f} {kg:4d} {sag:7.2f} {sag*CREEP:10.2f} {sig:10.2f} {ok}{'   <- default' if t == P.TRAY_T and kg == 5 else ''}")
# rail bearing / shear and slot web
bear = 10 * 9.81 / 2 / (P.TRAY_ENGAGE * P.TRAY_DEPTH)
print(f"\nrail bearing stress at 10 kg: {bear:.3f} MPa on {P.TRAY_ENGAGE*P.TRAY_DEPTH:.0f} mm2 per side (PLA ~ 50 MPa)")
print(f"middle-leg web behind the slots: {P.PLATE_T - 2*P.SLOT_DEPTH:.2f} mm ; end-leg wall behind the slot: {P.PLATE_T - P.SLOT_DEPTH:.2f} mm")
# a 3 kg book standing on a single rib-line (worst local): treat one T-strip as the whole carrier
I1, cb, ct = strip_props(P.TRAY_T)
Pn = 3 * 9.81; sag1 = Pn * L**3 / (48 * E * I1); sig1 = Pn * L / 4 * ct / I1
print(f"worst local case, 3 kg on ONE rib line (no load sharing): sag {sag1:.2f} mm, sigma {sig1:.1f} MPa")
