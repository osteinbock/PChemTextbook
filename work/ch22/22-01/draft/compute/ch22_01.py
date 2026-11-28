"""Section 22.1 Absorbing and scattering light: every number, Figure 22.2 (absorbance), Table 22.1.

Writes compute/out/ch22_01.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch22_01_absorbance.{pdf,svg,csv}. Figure
ch22_01_processes is a TikZ schematic (figures/src/ch22_01_processes.tex); its alt text and long
description are written here as well.

Registry inputs (registry/data.json):
  constants h, c, k_B, N_A, m_u; nuclides H-1, C-12, O-16, F-19, I-127 (relative_atomic_mass);
  species.CO.rotational_lines_cdms (J = 1-0 line), species.CO.diatomic_constants_X_huber_herzberg
  (fundamental omega_e - 2 omega_e x_e), species.CO.electronic_state_A_huber_herzberg (nu_00 and the
  v = 0 radiative lifetime), species.CO.dipole_moment_cccbdb;
  species.C40H56.uv_vis_absorption_hexane_photochemcad (beta-carotene, Worked example and Figure 2);
  species.C6H6.uv_absorption_cyclohexane_photochemcad (benzene, misconception and C1);
  species.C11H12N2O2.absorption_fluorescence_water_photochemcad (tryptophan, P2: absorption only);
  species.HCl.diatomic_constants_X_huber_herzberg and rovib_higher_order_huber_herzberg (P3);
  species.hemoglobin.molar_extinction_prahl and materials.pulse_oximetry.wavelengths_jubran (In
  practice, C3); materials.earth.average_surface_temperature_nasa (C2).

Registry notes and numbers check (work/ch21/registry_values.md, flags_registry.json):
  - "A factor of about a hundred thousand" (packet storyline) is too high: the UV/microwave ratio of
    CO's photon energies is 1.7e4 (J = 1-0 line against the A-X 0-0 band); computed and asserted here.
  - T_e against nu_00 (CO A state): photon energies use nu_00, as the note says.
  - The registry note quotes the Doppler width of the J = 1-0 line at 300 K; this section uses 298 K
    (chapter rule) and a line of the infrared band (the J = 1-0 line is 22.2's), so no value is copied.
  - Flags N1-N7 concern Sections 22.2-22.5; none touches a value used here.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the asserts
check each chain against the unrounded calculation.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, SLATE, SLATEB, GOLD_TINT = "#782F40", "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch22_01")


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    """Add key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def same(a, b, n):
    return sig(a, n) == sig(b, n)


def comma(x):
    """An integer-valued string with a thousands comma (text mode only, never inside \\SI)."""
    return f"{int(round(float(x))):,}"


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
C = const("c")
KB = const("k_B")
NA = const("N_A")
MU = const("m_u")
NUC = DATA["nuclides"]
AR = {k: NUC[k]["relative_atomic_mass"]["value"] for k in ("H-1", "C-12", "O-16", "F-19", "I-127")}
T = 298.0                                                     # K, room temperature (chapter rule)
C_CM = C * 100                                                # cm s-1

LINES = species("CO", "rotational_lines_cdms")
NU10 = [r for r in LINES if r["J_upper"] == 1][0]["frequency"] * 1e6     # Hz, J = 1-0
COX = species("CO", "diatomic_constants_X_huber_herzberg")
COA = species("CO", "electronic_state_A_huber_herzberg")
assert COA["state"] == "A 1Pi"
NU00 = COA["nu_00"]                                           # cm-1 (not T_e; registry note)
TAU_A = [r for r in COA["lifetime_v"] if r["v"] == 0][0]["tau"]          # ns
CO_DIP = species("CO", "dipole_moment_cccbdb")                # D
BC = species("C40H56", "uv_vis_absorption_hexane_photochemcad")
BZ = species("C6H6", "uv_absorption_cyclohexane_photochemcad")
TRP = species("C11H12N2O2", "absorption_fluorescence_water_photochemcad")
HB = {r["lambda"]: r for r in species("hemoglobin", "molar_extinction_prahl")}
OXI = DATA["materials"]["pulse_oximetry"]["wavelengths_jubran"]["value"]
T_EARTH = DATA["materials"]["earth"]["average_surface_temperature_nasa"]["value"]

# ---------------------------------------------------------------------------------------
# Constants as printed (four figures)
# ---------------------------------------------------------------------------------------
val.add("s221-T", "298")
kT_cm = KB * T / (H * C_CM)                                   # cm-1
kT_cm_p = addv("s221-kt-cm", kT_cm, 4)                        # 207.1 cm-1
c_p = add_sci("s221-c", C, 4)                                 # 2.998e8 m s-1
c_cm_p = add_sci("s221-ccm", C_CM, 4)                         # 2.998e10 cm s-1
kB_p = add_sci("s221-kb", KB, 4)                              # 1.381e-23 J K-1
mu_p = add_sci("s221-mu", MU, 4)                              # 1.661e-27 kg
ln2_p = addv("s221-ln2", math.log(2), 4)                      # 0.6931
ln10_p = addv("s221-ln10", math.log(10), 4)                   # 2.303
c2 = H * C_CM / KB                                            # second radiation constant, cm K
c2_p = addv("s221-c2", c2, 4)                                 # 1.439 cm K
val.add("s221-eps-si", sig(1e-3 / 1e-2, 1))                   # 1 L mol-1 cm-1 = 0.1 m2 mol-1
assert abs((1e-3 / 1e-2) - 0.1) < 1e-12

# ---------------------------------------------------------------------------------------
# Entry and Table 22.1: CO's three ladders
# ---------------------------------------------------------------------------------------
rot = NU10 / C_CM                                             # 3.84503 cm-1
vib = COX["omega_e"] - 2 * COX["omega_e_x_e"]                 # 2143.237 cm-1
uv = NU00                                                     # 64748.48 cm-1
assert abs(rot - 3.8450) < 1e-4 and abs(vib - 2143.24) < 0.01
rot_p = addv("s221-rot-cm", rot, 4)                           # 3.845
val.add("s221-rot-ghz", f"{NU10 / 1e9:.2f}")                  # 115.27 GHz
vib_p = float(val.add("s221-vib-cm", f"{vib:.0f}"))            # 2143
uv_p = float(f"{uv:.0f}")                                     # 64748
val.add("s221-uv-cm", comma(uv_p))                            # 64,748 (text mode)
val.add("s221-uv-nm", sig(1e7 / uv, 4))                       # 154.4 nm
val.add("s221-vib-um", sig(1e4 / vib, 4))                     # 4.666 um
val.add("s221-rot-mm", sig(10 / rot, 4))                      # 2.601 mm
for tag, x, xp, n in (("rot", rot, rot_p, 3), ("vib", vib, vib_p, 4), ("uv", uv, uv_p, 3)):
    r = addv(f"s221-{tag}-kt", xp / kT_cm_p, n)               # 0.0186, 10.35, 313
    assert same(x / kT_cm, r, n), (tag, x / kT_cm, r)
r_ir_mw = addv("s221-r-ir-mw", vib_p / rot_p, 3)              # 557
r_uv_ir = addv("s221-r-uv-ir", uv_p / vib_p, 3)               # 30.2
r_uv_mw = add_sci("s221-r-uv-mw", uv_p / rot_p, 2)            # 1.7e4
assert same(vib / rot, r_ir_mw, 3) and same(uv / vib, r_uv_ir, 3)
assert sci(uv / rot, 2) == ("1.7", "4")                       # registry note: 1.68e4, not 1e5

# ---------------------------------------------------------------------------------------
# Beer-Lambert law, Worked example, Figure 2: beta-carotene in hexane
# ---------------------------------------------------------------------------------------
lam_bc = BC["lambda_max"]                                     # 451.0 nm
eps_bc = BC["epsilon_max"]                                    # 139500 L mol-1 cm-1
val.add("s221-bc-lam", f"{lam_bc:.1f}")
val.add("s221-bc-eps", comma(eps_bc))                         # 139,500 (text mode)
eps_bc_p = add_sci("s221-bc-epss", eps_bc, 4)                 # 1.395e5
A_EX, L_EX = 0.800, 1.00                                      # chosen: absorbance, path (cm)
val.add("s221-ex-A", f"{A_EX:.3f}")
val.add("s221-ex-L", f"{L_EX:.2f}")
c_ex = A_EX / (eps_bc * L_EX)                                 # mol L-1
c_ex_p = add_sci("s221-ex-c", A_EX / (eps_bc_p * L_EX), 3)    # 5.73e-6
assert same(c_ex, c_ex_p, 3)
val.add("s221-ex-cu", sig(c_ex_p * 1e6, 3))                   # 5.73 umol L-1
frac = 10 ** -A_EX
frac_p = addv("s221-ex-frac", frac, 3)                        # 0.158
val.add("s221-ex-pct", sig(100 * frac, 3))                    # 15.8 percent
val.add("s221-ex-A2", sig(2 * A_EX, 3))                       # 1.60
val.add("s221-ex-frac2", sig(10 ** (-2 * A_EX), 2))           # 0.025
assert sig(frac_p ** 2, 2) == sig(10 ** (-2 * A_EX), 2)       # the square of the printed 0.158
val.add("s221-ex-c2", sig(2 * c_ex_p * 1e6, 3))               # 11.5 umol L-1
# Your turn: a tenfold dilution
val.add("s221-yt-A", sig(A_EX / 10, 3))                       # 0.0800
val.add("s221-yt-frac", sig(10 ** (-A_EX / 10), 3))           # 0.832

# Figure 2: an illustrative Gaussian band (only the peak position and its epsilon are measured)
FWHM_FIG = 70.0                                               # nm, chosen for illustration
val.add("s221-fig2-fwhm", f"{FWHM_FIG:.0f}")
sig_nm = FWHM_FIG / (2 * math.sqrt(2 * math.log(2)))
lam = np.arange(360.0, 560.01, 1.0)
Aband = A_EX * np.exp(-((lam - lam_bc) ** 2) / (2 * sig_nm ** 2))
assert abs(Aband.max() - A_EX) < 1e-12 and lam[np.argmax(Aband)] == lam_bc
# half height at lam_bc +- 35 nm
assert abs(A_EX * math.exp(-(FWHM_FIG / 2) ** 2 / (2 * sig_nm ** 2)) - A_EX / 2) < 1e-12
val.add("s221-fig2-lo", f"{lam_bc - FWHM_FIG / 2:.0f}")       # 416 nm
val.add("s221-fig2-hi", f"{lam_bc + FWHM_FIG / 2:.0f}")       # 486 nm

# Misconception: beta-carotene against benzene
eps_bz = BZ["epsilon"]                                        # 210
lam_bz = BZ["wavelength"]                                     # 254.8 nm
val.add("s221-bz-eps", f"{eps_bz:.0f}")
val.add("s221-bz-lam", f"{lam_bz:.1f}")
val.add("s221-mc-ratio", sig(eps_bc / eps_bz, 2))             # 660
val.add("s221-mc-eratio", sig(lam_bc / lam_bz, 3))            # 1.77
assert sig(eps_bc / eps_bz, 2) == "660"

# ---------------------------------------------------------------------------------------
# Transition dipole: CO's permanent dipole (gross rule for rotation)
# ---------------------------------------------------------------------------------------
val.add("s221-co-dip", f"{CO_DIP:.3f}")                       # 0.112 D

# ---------------------------------------------------------------------------------------
# Populations of CO at 298 K
# ---------------------------------------------------------------------------------------
x_rot_p = float(dict(val.items)["s221-rot-kt"])              # 0.0186, as printed
per_state = math.exp(-rot / kT_cm)
per_state_p = addv("s221-pop-rot-x", math.exp(-x_rot_p), 4)  # 0.9816
assert same(per_state, per_state_p, 4)
n1n0_p = addv("s221-pop-rot", 3 * per_state_p, 3)            # 2.94
assert same(3 * per_state, n1n0_p, 3)
val.add("s221-pop-net", sig(100 * (1 - per_state_p), 2))     # 1.8 percent
assert sig(100 * (1 - per_state), 2) == sig(100 * (1 - per_state_p), 2)
x_vib_p = float(dict(val.items)["s221-vib-kt"])              # 10.35
pv = math.exp(-vib / kT_cm)
pv_p = add_sci("s221-pop-vib", math.exp(-x_vib_p), 2)        # 3.2e-5
assert same(pv, pv_p, 2)
val.add("s221-pop-vib-inv", comma(sig(1 / pv_p, 2)))          # 31,000
assert sig(1 / pv, 2) == sig(1 / pv_p, 2)
x_uv_p = float(dict(val.items)["s221-uv-kt"])                # 313
val.add("s221-pop-uv-e", str(round(-x_uv_p / math.log(10))))  # about 10^-136
assert round(-x_uv_p / math.log(10)) == round(-(uv / kT_cm) / math.log(10))

# ---------------------------------------------------------------------------------------
# Line widths: Doppler (Quick example, CO's infrared band near 2143 cm-1) and lifetime (CO A state)
# ---------------------------------------------------------------------------------------
m_co_u = AR["C-12"] + AR["O-16"]                              # 27.99491 u
val.add("s221-qe-mu", sig(m_co_u, 4))                         # 27.99 u
m_co_p = add_sci("s221-qe-m", float(sig(m_co_u, 4)) * mu_p, 4)  # 4.649e-26 kg
m_co = m_co_u * MU
assert same(m_co, m_co_p, 4)
vhalf = math.sqrt(2 * KB * T * math.log(2) / m_co)            # m s-1
vhalf_p = addv("s221-qe-v", math.sqrt(2 * kB_p * T * ln2_p / m_co_p), 4)   # 350.3 m s-1
assert same(vhalf, vhalf_p, 4)
dop = 2 * vib * vhalf / C                                     # cm-1
dop_p = add_sci("s221-qe-dw", 2 * vib_p * vhalf_p / c_p, 3)   # 5.01e-3 cm-1
assert same(dop, dop_p, 3)
val.add("s221-qe-mhz", sig(dop * C_CM / 1e6, 2))              # 150 MHz
fr_dop = 2 * vhalf / C
fr_dop_p = add_sci("s221-qe-frac", 2 * vhalf_p / c_p, 3)      # 2.34e-6
assert same(fr_dop, fr_dop_p, 3)
# the rotational step of Table 22.1 against the Doppler width of an infrared line
val.add("s221-res-ratio", sig(rot_p / dop_p, 2))              # about 770
assert sig(rot / dop, 2) == sig(rot_p / dop_p, 2)
# the ultraviolet band of CO at 298 K
dop_uv = fr_dop * uv
dop_uv_p = addv("s221-dw-uv", fr_dop_p * uv_p, 2)             # 0.15 cm-1
assert same(dop_uv, dop_uv_p, 2)
# lifetime width of the A state (v = 0)
val.add("s221-tau-a", f"{TAU_A:.1f}")                         # 10.7 ns
lw = 1 / (2 * math.pi * C_CM * TAU_A * 1e-9)                  # cm-1
lw_p = add_sci("s221-lw", 1 / (2 * math.pi * c_cm_p * TAU_A * 1e-9), 3)   # 4.96e-4 cm-1
assert same(lw, lw_p, 3)
val.add("s221-lw-mhz", sig(1 / (2 * math.pi * TAU_A * 1e-9) / 1e6, 3))   # 14.9 MHz
val.add("s221-lw-ratio", sig(dop_uv / lw, 1))                 # about 300
assert sig(dop_uv_p / lw_p, 1) == sig(dop_uv / lw, 1)

# ---------------------------------------------------------------------------------------
# In practice: the pulse oximeter
# ---------------------------------------------------------------------------------------
LR, LIR = OXI["red"], OXI["infrared"]                         # 660, 940 nm
val.add("s221-ip-red", str(LR))
val.add("s221-ip-ir", str(LIR))
eO_r, eD_r = HB[LR]["epsilon_HbO2"], HB[LR]["epsilon_Hb"]
eO_i, eD_i = HB[LIR]["epsilon_HbO2"], HB[LIR]["epsilon_Hb"]
val.add("s221-ip-r660", sig(eD_r / eO_r, 3))                  # 10.1
val.add("s221-ip-r940", sig(eD_i / eO_i, 3))                  # 0.571
val.add("s221-ip-rox", sig(eO_r / eO_i, 3))                   # 0.263 (fully oxygenated)
val.add("s221-ip-rde", sig(eD_r / eD_i, 3))                   # 4.65 (no oxygen)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill): transmitted fractions
for tag, a, txt in (("a", 0.1, "0.1"), ("b", 1.0, "1"), ("c", 3.0, "3")):
    val.add(f"s221-p1-in{tag}", txt)                          # the three absorbances asked about
    val.add(f"s221-p1-{tag}", sig(10 ** -a, 3))               # 0.794, 0.100, 0.00100
val.add("s221-p1-half", sig(math.log10(2), 3))                # 0.301

# P2 a protein with two tryptophans at 278 nm (absorption only; the fluorescence is 23.2's)
eps_trp = TRP["epsilon"]                                      # 5579
val.add("s221-p2-eps", f"{eps_trp:.0f}")
val.add("s221-p2-lam", f"{TRP['lambda_abs']:.1f}")           # 278.0 nm
A_P2 = 0.250                                                  # chosen
val.add("s221-p2-A", f"{A_P2:.3f}")
val.add("s221-p2-eps2", comma(2 * eps_trp))                   # 11,158 (text mode)
eps2_p = add_sci("s221-p2-eps2s", 2 * eps_trp, 4)              # 1.116e4
c_p2 = add_sci("s221-p2-c", A_P2 / (2 * eps_trp * 1.00), 3)   # 2.24e-5 mol L-1
assert same(A_P2 / eps2_p, c_p2, 3)
val.add("s221-p2-cu", sig(c_p2 * 1e6, 3))                     # 22.4 umol L-1
val.add("s221-p2-frac", sig(10 ** -A_P2, 3))                  # 0.562

# P3 HCl populations at 298 K and at 1500 K (a temperature chosen for illustration)
HCL = species("HCl", "diatomic_constants_X_huber_herzberg")
HCL2 = species("HCl", "rovib_higher_order_huber_herzberg")


def g_hcl(v):
    x = v + 0.5
    return (HCL["omega_e"] * x - HCL["omega_e_x_e"] * x ** 2 + HCL["omega_e_y_e"] * x ** 3
            + HCL2["omega_e_z_e"] * x ** 4)


vib_hcl = g_hcl(1) - g_hcl(0)
assert abs(vib_hcl - 2885.98) < 0.01                          # registry note
rot_hcl = 2 * HCL["B_e"]                                      # rigid rotor, E(J=1) = 2 B (16.3)
vib_hcl_p = float(val.add("s221-p3-vib", f"{vib_hcl:.0f}"))   # 2886
rot_hcl_p = addv("s221-p3-rot", rot_hcl, 4)                   # 21.19
T_HOT = 1500.0
val.add("s221-p3-T", f"{T_HOT:.0f}")
kTh = KB * T_HOT / (H * C_CM)
kTh_p = addv("s221-p3-kt", kTh, 4)                            # 1043 cm-1
for tag, kk, kkp, nfig in (("c", kT_cm, kT_cm_p, 1), ("h", kTh, kTh_p, 2)):
    xr = addv(f"s221-p3-{tag}-xr", rot_hcl_p / kkp, 3)
    assert same(rot_hcl / kk, xr, 3)
    nr = addv(f"s221-p3-{tag}-nr", 3 * math.exp(-xr), 3)
    assert same(3 * math.exp(-rot_hcl / kk), nr, 3), (tag, 3 * math.exp(-rot_hcl / kk), nr)
    xv = addv(f"s221-p3-{tag}-xv", vib_hcl_p / kkp, 3)
    assert same(vib_hcl / kk, xv, 3)
    # one figure at 298 K (exp of 13.9 against 13.93 differs in the second figure), two at 1500 K
    nv = add_sci(f"s221-p3-{tag}-nv", math.exp(-xv), nfig)
    assert same(math.exp(-vib_hcl / kk), nv, nfig), (tag, math.exp(-vib_hcl / kk), nv)

# P3 (c): rise of the vibrational ratio on heating, from the two printed ratios (one figure)
nv_c = float(dict(val.items)["s221-p3-c-nv-m"]) * 10 ** int(dict(val.items)["s221-p3-c-nv-e"])
nv_h = float(dict(val.items)["s221-p3-h-nv-m"]) * 10 ** int(dict(val.items)["s221-p3-h-nv-e"])
add_sci("s221-p3-rise", nv_h / nv_c, 1)                       # about 7e4
assert sci(nv_h / nv_c, 1) == sci(math.exp(-vib_hcl / kTh) / math.exp(-vib_hcl / kT_cm), 1)

# P5 fractional Doppler widths, HF against HI (masses from the nuclides)
m_hf = AR["H-1"] + AR["F-19"]
m_hi = AR["H-1"] + AR["I-127"]
val.add("s221-p5-mhf", sig(m_hf, 4))                          # 20.01 u
val.add("s221-p5-mhi", sig(m_hi, 4))                          # 127.9 u
val.add("s221-p5-ratio", sig(math.sqrt(m_hi / m_hf), 3))      # 2.53
assert sig(math.sqrt(float(sig(m_hi, 4)) / float(sig(m_hf, 4))), 3) == sig(math.sqrt(m_hi / m_hf), 3)

# P6 the lifetime that makes CO's infrared line as wide as its Doppler width
tau6 = 1 / (2 * math.pi * C_CM * dop)
tau6_p = addv("s221-p6-tau", 1 / (2 * math.pi * c_cm_p * dop_p) * 1e9, 3)   # 1.06 ns
assert same(tau6 * 1e9, tau6_p, 3)
rate6_p = add_sci("s221-p6-rate", 2 * math.pi * c_cm_p * dop_p, 3)   # 9.44e8 s-1
assert sig(1 / rate6_p * 1e9, 3) == sig(tau6_p, 3)
val.add("s221-p6-ratio", sig(TAU_A / tau6_p, 2))               # 10

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 benzene dilution series at 254.8 nm, 1.00 cm cell; the instrument prints percent transmission
C1_C = (0.50, 1.00, 1.50, 2.00)                               # mmol L-1, chosen
pctT = [float(sig(100 * 10 ** -(eps_bz * cc * 1e-3), 3)) for cc in C1_C]
A_c1 = [-math.log10(p / 100) for p in pctT]
for i, (cc, p, a) in enumerate(zip(C1_C, pctT, A_c1), start=1):
    val.add(f"s221-c1-c{i}", f"{cc:.2f}")
    val.add(f"s221-c1-t{i}", f"{p:.1f}")
    val.add(f"s221-c1-a{i}", f"{a:.4f}")
# least squares through the origin, from the four printed absorbances (4 decimals)
A_pr = [float(f"{a:.4f}") for a in A_c1]
xs = [cc * 1e-3 for cc in C1_C]                               # mol L-1
slope = sum(a * x for a, x in zip(A_pr, xs)) / sum(x * x for x in xs)
val.add("s221-c1-sxy", sig(sum(a * x for a, x in zip(A_pr, xs)) * 1e3, 4))  # in 1e-3 mol L-1
val.add("s221-c1-sxx", sig(sum(x * x for x in xs) * 1e6, 3))               # in 1e-6 mol2 L-2
val.add("s221-c1-eps", sig(slope, 3))                         # 210 L mol-1 cm-1
assert sig(slope, 3) == sig(eps_bz, 3)

# C2 CO: temperature at which N1/N0 = 0.0100; Earth's surface and a 1500 K flame
R_C2 = 0.0100
val.add("s221-c2-r", f"{R_C2:.4f}")
lnr = math.log(1 / R_C2)
val.add("s221-c2-ln", sig(lnr, 4))                            # 4.605
T_c2 = vib * c2 / lnr
T_c2_p = float(sig(vib_p * c2_p / float(sig(lnr, 4)), 3))
val.add("s221-c2-T", f"{T_c2_p:.0f}")                         # 670 K
assert same(T_c2, T_c2_p, 3)
val.add("s221-c2-te", str(T_EARTH))                           # 288 K
pe = math.exp(-vib * c2 / T_EARTH)
pe_p = add_sci("s221-c2-pe", math.exp(-vib_p * c2_p / T_EARTH), 2)
assert same(pe, pe_p, 2)
val.add("s221-c2-xe", sig(vib_p * c2_p / T_EARTH, 4))         # 10.71
ph = math.exp(-vib * c2 / T_HOT)
ph_p = addv("s221-c2-ph", math.exp(-vib_p * c2_p / T_HOT), 2)  # 0.13
assert same(ph, ph_p, 2)
val.add("s221-c2-xh", sig(vib_p * c2_p / T_HOT, 4))           # 2.056

# C3 pulse oximeter: saturation from the red/infrared absorbance ratio (simple Beer-Lambert model)
R_C3 = 0.500                                                  # a reading, chosen
val.add("s221-c3-R", f"{R_C3:.3f}")
for key, x in (("eor", eO_r), ("edr", eD_r), ("eoi", eO_i), ("edi", eD_i)):
    val.add(f"s221-c3-{key}", f"{x:g}")                       # as stored: 319.6, 3226.56, 1214, 693.44
num = eD_r - R_C3 * eD_i
den = (eD_r - eO_r) - R_C3 * (eD_i - eO_i)
val.add("s221-c3-num", sig(num, 5))                           # 2879.8
val.add("s221-c3-d1", sig(eD_r - eO_r, 5))                    # 2907.0
val.add("s221-c3-d2", sig(eD_i - eO_i, 5))                    # -520.56
val.add("s221-c3-den", sig(den, 5))                           # 3167.2
s_c3 = num / den
val.add("s221-c3-s", sig(s_c3, 3))                            # 0.909
val.add("s221-c3-pct", sig(100 * s_c3, 3))                    # 90.9 percent
assert sig(float(sig(num, 5)) / float(sig(den, 5)), 3) == sig(s_c3, 3)

# ---------------------------------------------------------------------------------------
# Figure 2: absorbance of the Worked example's solution
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.direction": "in", "ytick.direction": "in",
})
fig, ax = plt.subplots(figsize=(3.25, 2.15))
ax.fill_between(lam, 0, Aband, color=GOLD_TINT, lw=0)
ax.plot(lam, Aband, color=GARNET, lw=1.4)
ax.plot([lam_bc, lam_bc], [0, A_EX], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([360, lam_bc], [A_EX, A_EX], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([lam_bc], [A_EX], "o", ms=4, mfc="white", mec=GARNET, mew=1.1)
ax.text(lam_bc + 6, A_EX + 0.015, f"A = {A_EX:.3f} at {lam_bc:.1f} nm", ha="left", va="bottom",
        fontsize=7.5)
ax.text(497, 0.72,
        f"ε = {comma(eps_bc)} L mol$^{{-1}}$ cm$^{{-1}}$\nL = {L_EX:.2f} cm\n"
        f"[β-carotene] = A/εL", ha="left", va="top", fontsize=7.2, linespacing=1.4)
ax.text(541, 0.515, f"= {sig(c_ex_p * 1e6, 3)} µmol L$^{{-1}}$", ha="left", va="top", fontsize=7.2)
ax.set_xlim(360, 600)
ax.set_ylim(0, 0.95)
ax.set_xticks([360, 400, 440, 480, 520, 560, 600])
ax.set_xlabel("Wavelength, λ/nm")
ax.set_ylabel("Absorbance, A")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_01_absorbance." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch22_01_absorbance.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["λ/nm", "A (illustrative band shape)"])
    for li, ai in zip(lam[::5], Aband[::5]):
        wtr.writerow([f"{li:.0f}", f"{ai:.3f}"])

val.add("s221-fig2-alt", (
    "Graph of absorbance against wavelength: one band peaking at A = 0.800 at 451.0 nm, which "
    "gives the concentration of beta-carotene."))
assert len(dict(val.items)["s221-fig2-alt"]) <= 150, len(dict(val.items)["s221-fig2-alt"])
FIG2_LONG = (
    "The horizontal axis is the wavelength from 360 to 600 nm, the vertical axis the absorbance from "
    f"0 to 0.95. A single smooth band, shaded below, rises from near zero at 360 nm to a peak of "
    f"{A_EX:.3f} at {lam_bc:.1f} nm, marked by an open circle and by dotted lines to both axes, and "
    f"falls back to near zero at 560 nm; it is half as high at {lam_bc - FWHM_FIG / 2:.0f} and "
    f"{lam_bc + FWHM_FIG / 2:.0f} nm. A note beside the band gives the molar absorption coefficient "
    f"at the peak, {comma(eps_bc)} liters per mole per centimeter, the path length {L_EX:.2f} cm, and "
    f"the concentration that follows, A divided by epsilon times L, {sig(c_ex_p * 1e6, 3)} micromoles "
    "per liter. The band shape is illustrative; only the peak wavelength and its coefficient are "
    "measured.")
assert 50 <= len(FIG2_LONG.split()) <= 150, len(FIG2_LONG.split())
val.add("s221-fig2-long", FIG2_LONG)

val.add("s221-fig1-alt", (
    "Level diagrams of absorption, stimulated emission and spontaneous emission between two levels, "
    "and of Rayleigh and Raman scattering."))
assert len(dict(val.items)["s221-fig1-alt"]) <= 150, len(dict(val.items)["s221-fig1-alt"])
FIG1_LONG = (
    "Top row, three panels with a lower and an upper level. Absorption: a wavy photon arrow comes "
    "in and a solid arrow points up from the lower to the upper level. Stimulated emission: one "
    "photon comes in, an arrow points down, and two photons leave. Spontaneous emission: no photon "
    "comes in; an arrow points down and one photon leaves. Bottom row, two panels with a lowest "
    "level, a first excited level just above it, and a dashed line far above, which is not a level "
    "of the molecule. Rayleigh scattering: an arrow goes up to the dashed line and an equal one "
    "returns to the lowest level; photon in and photon out are both h nu. Raman scattering: "
    "the arrow back down ends on the first excited level, so it is shorter, and the photon out is "
    "h nu minus delta E, the gap between the lowest two levels.")
assert 50 <= len(FIG1_LONG.split()) <= 150, len(FIG1_LONG.split())
val.add("s221-fig1-long", FIG1_LONG)

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("CO: rot %.5f, vib %.3f, uv %.2f cm-1; kT/hc %.3f; ratios %.1f %.2f %.4g" %
      (rot, vib, uv, kT_cm, vib / rot, uv / vib, uv / rot))
print("beta-carotene c = %.4g mol/L, frac %.4f; pops N1/N0 %.4f, vib %.3e, uv exp(-%.1f)" %
      (c_ex, frac, 3 * per_state, pv, uv / kT_cm))
print("Doppler: v %.2f m/s, IR %.4e cm-1 (%.1f MHz), frac %.4e, UV %.4f; lifetime %.4e cm-1 (%.2f MHz)" %
      (vhalf, dop, dop * C_CM / 1e6, fr_dop, dop_uv, lw, 1 / (2 * math.pi * TAU_A * 1e-9) / 1e6))
print("C1 %%T", pctT, "slope %.2f; C2 T %.1f K, earth %.3e, hot %.4f; C3 s %.4f" % (slope, T_c2, pe, ph, s_c3))
