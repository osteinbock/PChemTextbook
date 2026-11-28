"""Section 16.3 Motion on a sphere and the rigid rotor: every number and Figure 16.x (harmonics).

Writes compute/out/ch16_03.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch16_03_harmonics.{pdf,svg,csv}.
Figure ch16_03_coords is a TikZ schematic (figures/src/ch16_03_coords.tex); its alt text and
long description are written here as well.

Registry inputs (registry/data.json):
  constants h, c, k_B, N_A, m_u, m_e, e; nuclides H-1, H-2, C-12, N-14, O-16, Cl-35, Cl-37
  (relative_atomic_mass; Cl-35 and Cl-37 isotopic_composition);
  species.HCl, species.CO and species.N2 (P16.4, editor) diatomic_constants_X_huber_herzberg
  (r_e; B_e only as a check);
  species.CO.rotational_lines_cdms (J = 1-0 only; the 2-1 and 3-2 lines are Chapter 22's);
  history.co-interstellar-1970.

Registry-check findings (work/ch15/flags_registry.json) and how they are handled here:
  N1  The 1970 record is stated only as "reported carbon monoxide in the Orion Nebula from this
      line"; never "first". The statement's line and wavelength are not taken from the history
      entry but computed from rotational_lines_cdms. The year and month are read from the entry.
  N5  The CO wavelength is computed here, c/nu = 2.600758 mm, printed 2.6008 mm (asserted).
  N6  Trailing zeros: H2 is not used. The values used here (HCl and CO r_e, the nuclide masses,
      the CO line) keep all their digits as floats; the one stored string with a trailing zero
      that matters, the J = 1-0 frequency, is read from its "printed" field.
  N4  The nuclides group note: no effect on the numbers.
  N2, N3, N7, N8 concern other sections' entries.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts below check each chain against the unrounded calculation.
"""
import csv
import math
from decimal import Decimal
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

val = Values("ch16_03")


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
    """True if a and b print the same at n significant figures."""
    return sig(a, n) == sig(b, n)


def exact_sum(*printed):
    """Exact decimal sum of printed strings, so that a printed sum follows from its printed terms."""
    return str(sum(Decimal(p) for p in printed))


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
C = const("c")
KB = const("k_B")
NA = const("N_A")
MU = const("m_u")
ME = const("m_e")
EC = const("e")
HBAR = H / (2 * math.pi)
NUC = DATA["nuclides"]
AR = {k: NUC[k]["relative_atomic_mass"]["value"] for k in ("H-1", "H-2", "C-12", "O-16",
                                                          "Cl-35", "Cl-37")}
AB35 = NUC["Cl-35"]["isotopic_composition"]["value"]
AB37 = NUC["Cl-37"]["isotopic_composition"]["value"]
HCL = species("HCl", "diatomic_constants_X_huber_herzberg")
CO = species("CO", "diatomic_constants_X_huber_herzberg")
RE_HCL = HCL["r_e"] * 1e-10                                    # m (stored in angstrom)
RE_CO = CO["r_e"] * 1e-10
LINES = DATA["species"]["CO"]["rotational_lines_cdms"]
NU10_TXT = LINES["printed"]["J1-0"]                            # "115271.2018" MHz
NU10 = float(NU10_TXT) * 1e6                                   # Hz
assert [r for r in LINES["value"] if r["J_upper"] == 1][0]["frequency"] == float(NU10_TXT)
HIST = DATA["history"]["co-interstellar-1970"]
assert "July 1970" in HIST["source"] and "Orion Nebula" in HIST["statement"]
T = 298.0                                                       # K, 25 degC (packet rule)


def mu_u(a, b):
    return AR[a] * AR[b] / (AR[a] + AR[b])


# Check (registry derive): B from r_e and the masses reproduces B_e (cm-1); never printed.
for spc, a, b in (("HCl", "H-1", "Cl-35"), ("CO", "C-12", "O-16")):
    d = species(spc, "diatomic_constants_X_huber_herzberg")
    I_ = mu_u(a, b) * MU * (d["r_e"] * 1e-10) ** 2
    B_ = H / (8 * math.pi ** 2 * C * 100 * I_)
    assert abs(B_ - d["B_e"]) / d["B_e"] < 2e-6, (spc, B_, d["B_e"])

# ---------------------------------------------------------------------------------------
# Constants as printed
# ---------------------------------------------------------------------------------------
val.add("s163-T", "298")
val.add("s163-c", "25")
# hbar: 1.055e-34 J s where a chain allows it (as Sections 13.2 and 14.1 print it); in the
# Worked example's four-figure chain five figures, the one extra precision that 16.1's Quick
# example also uses (chapter editor, flag C15; earlier six figures, editor flag N4).
hbar_p = add_sci("s163-hbar", HBAR, 5)                          # 1.0546e-34 J s
hbar4_p = add_sci("s163-hbar4", HBAR, 4)                        # 1.055e-34 J s
h_p = add_sci("s163-h", H, 4)                                   # 6.626e-34 J s
kT = KB * T
kT_p = add_sci("s163-kT", kT, 4)                                # 4.114e-21 J
kT_mev = kT / EC * 1e3
val.add("s163-kT-mev", sig(kT_mev, 3))                          # 25.7 meV, as in 16.1 (flag N2)
mu_kg_p = add_sci("s163-mu", MU, 7)                             # 1.660539e-27 kg

# ---------------------------------------------------------------------------------------
# Spherical coordinates and the shapes: nodal cones of Y_2^0, cos^2 theta = 1/3
# ---------------------------------------------------------------------------------------
cone = math.degrees(math.acos(1 / math.sqrt(3)))
val.add("s163-cone-deg", sig(cone, 3))                          # 54.7 degrees
val.add("s163-cone2-deg", sig(180 - cone, 4))                   # 125.3 degrees
assert sig(180 - float(sig(cone, 3)), 4) == sig(180 - cone, 4)
# lobes of |Y_2^{+-1}|^2 ~ sin^2 cos^2: maxima where tan theta = 1
val.add("s163-lobe-deg", f"{math.degrees(math.atan(1.0)):.0f}")     # 45 degrees

# ---------------------------------------------------------------------------------------
# Worked example: HCl, first step of rotation
# ---------------------------------------------------------------------------------------
mH_p = float(val.add("s163-ex-mh", sig(AR["H-1"], 7)))           # 1.007825
mCl_p = float(val.add("s163-ex-mcl", sig(AR["Cl-35"], 7)))       # 34.96885
mu_hcl = mu_u("H-1", "Cl-35")
mu_hcl_p = float(val.add("s163-ex-muu", sig(mH_p * mCl_p / (mH_p + mCl_p), 6)))
assert same(mu_hcl, mu_hcl_p, 6)
msum_txt = val.add("s163-ex-msum", exact_sum(sig(AR["H-1"], 7), sig(AR["Cl-35"], 7)))  # 35.976675
assert sig(mH_p * mCl_p / float(msum_txt), 6) == sig(mu_hcl, 6)
mu_hcl_kg_p = add_sci("s163-ex-mukg", mu_hcl_p * mu_kg_p, 6)    # 1.62665e-27 kg
assert same(mu_hcl * MU, mu_hcl_kg_p, 6)
re_hcl_pm = HCL["r_e"] * 100                                    # pm
val.add("s163-ex-re", f"{re_hcl_pm:.4f}")                       # 127.4552 pm, all stored digits
re2_p = add_sci("s163-ex-re2", (re_hcl_pm * 1e-12) ** 2, 7)     # m2
I_hcl = mu_hcl * MU * RE_HCL ** 2
# I to five figures (from the six-figure mu and the seven-figure r_e^2), so that the printed
# five-figure hbar and the printed I give the four-figure step (flag C15)
I_hcl_p = add_sci("s163-ex-I", mu_hcl_kg_p * re2_p, 5)          # 2.6424e-47 kg m2
assert same(I_hcl, I_hcl_p, 5)
hb2_p = add_sci("s163-hbar2", HBAR ** 2, 6)                     # 1.11212e-68 J2 s2 (solutions)
dE_hcl = HBAR ** 2 / I_hcl                                      # J
dE_hcl_p = add_sci("s163-ex-dE", hbar_p ** 2 / I_hcl_p, 4)      # 4.209e-22 J, from the printed chain
assert same(dE_hcl, dE_hcl_p, 4)
f_hcl = dE_hcl / H
f_hcl_p = addv("s163-ex-ghz", dE_hcl_p / h_p / 1e9, 3)          # 635 GHz
assert same(f_hcl / 1e9, f_hcl_p, 3)
ev_p = add_sci("s163-e", EC, 5)                                  # 1.6022e-19 C
mev_hcl_p = addv("s163-ex-mev", dE_hcl_p / ev_p * 1e3, 3)        # 2.63 meV
assert same(dE_hcl / EC * 1e3, mev_hcl_p, 3)
na_p = add_sci("s163-na", NA, 4)                                  # 6.022e23 mol-1
molar_hcl_p = addv("s163-ex-jmol", dE_hcl_p * na_p, 3)           # 253 J mol-1
assert same(dE_hcl * NA, molar_hcl_p, 3)
ratio_kt = addv("s163-ex-ratio", dE_hcl_p / kT_p, 3)            # 0.102
assert same(dE_hcl / kT, ratio_kt, 3)
val.add("s163-ex-inv", sig(1 / (dE_hcl / kT), 2))                # k_BT about 9.8 steps
# HCl against CO: why the step is larger
mu_co = mu_u("C-12", "O-16")
I_co = mu_co * MU * RE_CO ** 2
val.add("s163-ex-hclco", sig(I_co / I_hcl, 2))                   # about 5.5
val.add("s163-ex-muratio", sig(mu_co / mu_hcl, 2))               # 7.0
val.add("s163-ex-reratio", sig((RE_CO / RE_HCL) ** 2, 2))        # 0.78
# Your turn: DCl with the same bond length
mu_dcl = mu_u("H-2", "Cl-35")
dE_dcl = HBAR ** 2 / (mu_dcl * MU * RE_HCL ** 2)
val.add("s163-yt-muu", sig(mu_dcl, 5))                          # 1.9044 u, given (15.3's value, flag C22)
assert sig(mu_dcl, 5) == sig(AR["H-2"] * AR["Cl-35"] / (AR["H-2"] + AR["Cl-35"]), 5)
assert sig(HBAR ** 2 / (float(sig(mu_dcl, 5)) * MU * RE_HCL ** 2) / H / 1e9, 3) == sig(dE_dcl / H / 1e9, 3)
val.add("s163-yt-ghz", sig(dE_dcl / H / 1e9, 3))                # 327 GHz
val.add("s163-yt-mev", sig(dE_dcl / EC * 1e3, 3))               # 1.35 meV
val.add("s163-yt-muratio", sig(mu_dcl / mu_hcl, 3))             # 1.94
val.add("s163-ex-mdh", sig(AR["H-2"], 7))                       # 2.014102

# Energy scale: an electron on a sphere of radius 100 pm (an atom-sized sphere, chosen)
R_SC_PM = 100
val.add("s163-sc-r", str(R_SC_PM))
u_sc = HBAR ** 2 / (2 * ME * (R_SC_PM * 1e-12) ** 2) / EC         # eV
u_sc_p = addv("s163-sc-u", u_sc, 3)                             # 3.81 eV
val.add("s163-sc-step", sig(2 * u_sc_p, 3))                     # 7.62 eV, from the printed 3.81
assert sig(2 * u_sc_p, 3) == sig(2 * u_sc, 3)
val.add("s163-sc-ratio", f"{float(sig(I_hcl / (ME * (R_SC_PM * 1e-12) ** 2), 2)):.0f}")    # 2900 (v2, D25: four digits ungrouped)

# ---------------------------------------------------------------------------------------
# Misconception: the first three steps of HCl, (J + 1) hbar^2/I, as multiples of the printed
# first step of Example 16.1 (one rounding, so that the printed steps keep the ratio 1 : 2 : 3)
# ---------------------------------------------------------------------------------------
for j in (1, 2, 3):
    val.add(f"s163-mc-step{j}", sig(j * mev_hcl_p, 3))           # 2.63, 5.26, 7.89 meV
assert sig(dE_hcl / EC * 1e3, 3) == sig(mev_hcl_p, 3)

# ---------------------------------------------------------------------------------------
# In practice: CO, computed step against the measured J = 1-0 line
# ---------------------------------------------------------------------------------------
assert AR["C-12"] == 12                                          # exact by definition
mC_p = float(val.add("s163-ip-mc", str(int(AR["C-12"]))))       # 12
mO_p = float(val.add("s163-ip-mo", sig(AR["O-16"], 7)))           # 15.99491
mu_co_p = float(val.add("s163-ip-muu", sig(mC_p * mO_p / (mC_p + mO_p), 6)))
assert same(mu_co, mu_co_p, 6)
mu_co_kg_p = add_sci("s163-ip-mukg", mu_co_p * mu_kg_p, 6)       # 1.13851e-26 kg
val.add("s163-ip-re", f"{CO['r_e'] * 100:.4f}")                 # 112.8323 pm
I_co_p = add_sci("s163-ip-I", mu_co_kg_p * (CO["r_e"] * 1e-10) ** 2, 4)   # 1.449e-46
assert same(I_co, I_co_p, 4)
f_co = HBAR ** 2 / I_co / H                                     # Hz
f_co_p = addv("s163-ip-ghz", h_p / (4 * math.pi ** 2 * I_co_p) / 1e9, 4)   # 115.8 GHz
assert same(f_co / 1e9, f_co_p, 4)
nu_meas_ghz = f"{float(NU10_TXT) / 1e3:.4f}"                   # 115.2712 GHz
val.add("s163-ip-nu", nu_meas_ghz)
val.add("s163-ip-nu3", sig(NU10 / 1e9, 3))                      # 115 GHz, for the opener (v2, D24)
val.add("s163-ip-pct", sig(100 * (f_co_p - float(nu_meas_ghz)) / float(nu_meas_ghz), 2))
assert sig(100 * (f_co - NU10) / NU10, 2) == sig(100 * (f_co_p - float(nu_meas_ghz)) / float(nu_meas_ghz), 2)
lam_meas = C / NU10                                             # m
val.add("s163-ip-lam", sig(lam_meas * 1e3, 5))                  # 2.6008 mm (flag N5)
assert sig(lam_meas * 1e3, 5) == "2.6008"
val.add("s163-ip-lamcalc", sig(C / f_co * 1e3, 4))              # 2.589 mm
val.add("s163-ip-mev", sig(f_co * H / EC * 1e3, 3))             # 0.479 meV
val.add("s163-ip-kt", sig(f_co * H / kT, 1))                    # 0.02 of k_BT at 298 K
val.add("s163-ip-year", str(HIST["year"]))                      # 1970
val.add("s163-ip-month", "July")                                # from the source (asserted)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) fraction of the sphere inside the two nodal cones of Y_2^0
cos0 = 1 / math.sqrt(3)
cos0_p = float(val.add("s163-p1-cos", sig(cos0, 4)))             # 0.5774
cap = (1 - cos0) / 2
cap_p = addv("s163-p1-cap", (1 - cos0_p) / 2, 4)                 # 0.2113
assert same(cap, cap_p, 4)
val.add("s163-p1-caps", sig(2 * cap_p, 3))                      # 0.423
val.add("s163-p1-collar", sig(1 - 2 * cap_p, 3))                # 0.577
assert sig(2 * cap_p, 3) == sig(2 * cap, 3) and sig(1 - 2 * cap_p, 3) == sig(1 - 2 * cap, 3)
# P1(c) (v2, PC-160) probability of the particle in Y_2^0 inside the two caps:
# each cap is (5/16 pi)(2 pi) int_{cos0}^{1} (3u^2 - 1)^2 du = (5/8)[F(1) - F(cos0)],
# F(u) = 9u^5/5 - 2u^3 + u, F(1) = 4/5, F(cos0) = 8/(15 3^(1/2)); both caps (5/4)[4/5 - F(cos0)].
F = lambda u: 9 * u ** 5 / 5 - 2 * u ** 3 + u                   # noqa: E731
assert abs(F(1) - 0.8) < 1e-12 and abs(F(cos0) - 8 / (15 * math.sqrt(3))) < 1e-12
Fu0_p = addv("s163-p1-Fu0", F(cos0), 4)                           # 0.3079
pcaps = 5 / 4 * (F(1) - F(cos0))
pcaps_p = addv("s163-p1-pcaps", 5 / 4 * (0.8 - Fu0_p), 3)       # 0.615
assert same(pcaps, pcaps_p, 3) and sig(pcaps, 3) == "0.615"
val.add("s163-p1-pcollar", sig(1 - pcaps_p, 3))                 # 0.385
assert sig(1 - pcaps_p, 3) == sig(1 - pcaps, 3) == sig(2 / (3 * math.sqrt(3)), 3) == "0.385"
# numerical check of the cap integral against the density itself
_th = np.linspace(0, math.acos(cos0), 200001)
_dens = 5 / (16 * math.pi) * (3 * np.cos(_th) ** 2 - 1) ** 2 * np.sin(_th) * 2 * math.pi
_y = 0.5 * (_dens[1:] + _dens[:-1]) * np.diff(_th)
assert abs(2 * _y.sum() - pcaps) < 1e-8

# P3 an electron on a sphere of radius 350 pm (illustrative radius, chosen)
R_P3_PM = 350
val.add("s163-p3-r", str(R_P3_PM))
me_p = add_sci("s163-me", ME, 4)                                # 9.109e-31 kg, as in 16.1 and 16.2 (flag C15)
I_p3 = ME * (R_P3_PM * 1e-12) ** 2
I_p3_p = add_sci("s163-p3-I", me_p * (R_P3_PM * 1e-12) ** 2, 4)  # 1.116e-49 kg m2
assert same(I_p3, I_p3_p, 4)
u_p3 = HBAR ** 2 / (2 * I_p3) / EC                              # eV
u_p3_J_p = add_sci("s163-p3-uJ", hb2_p / (2 * I_p3_p), 4)       # J
u_p3_p = addv("s163-p3-u", u_p3_J_p / ev_p, 4)                  # 0.3110 eV
assert same(u_p3, u_p3_p, 4)
val.add("s163-p3-E3", sig(12 * u_p3_p, 3))                      # 3.73 eV
val.add("s163-p3-dE", sig(8 * u_p3_p, 3))                       # 2.49 eV
assert sig(12 * u_p3_p, 3) == sig(12 * u_p3, 3) and sig(8 * u_p3_p, 3) == sig(8 * u_p3, 3)

# P4 N2 (editor, flags P7 and P8): reduced mass and moment of inertia from r_e and the nuclide
# mass, the first three levels in meV, and the first J with E_J > k_BT at 298 K
# (I to 6 figures so that the printed ladder follows from the printed hbar^2/2I)
N2 = species("N2", "diatomic_constants_X_huber_herzberg")
AR_N = NUC["N-14"]["relative_atomic_mass"]["value"]
re_n2_pm = N2["r_e"] * 100                                      # pm (stored in angstrom)
val.add("s163-p4-re", f"{re_n2_pm:.4f}")                        # 109.7685 pm, all stored digits
mN_p = float(val.add("s163-p4-mn", sig(AR_N, 7)))               # 14.00307
mu_n2 = AR_N / 2
mu_n2_p = float(val.add("s163-p4-muu", sig(mN_p / 2, 6)))       # 7.00154 u
assert same(mu_n2, mu_n2_p, 6)
mu_n2_kg_p = add_sci("s163-p4-mukg", mu_n2_p * mu_kg_p, 6)      # 1.16263e-26 kg
assert same(mu_n2 * MU, mu_n2_kg_p, 6)
I_n2 = mu_n2 * MU * (N2["r_e"] * 1e-10) ** 2
I_n2_p = add_sci("s163-p4-I", mu_n2_kg_p * (re_n2_pm * 1e-12) ** 2, 6)   # 1.40087e-46
assert same(I_n2, I_n2_p, 6)
# registry derive as a check (never printed): B from r_e reproduces B_e
assert abs(H / (8 * math.pi ** 2 * C * 100 * I_n2) - N2["B_e"]) / N2["B_e"] < 2e-5
u_n2_J_p = add_sci("s163-p4-uJ", hb2_p / (2 * I_n2_p), 5)       # J
u_n2 = HBAR ** 2 / (2 * I_n2) / EC * 1e3                        # meV
u_n2_p = addv("s163-p4-u", u_n2_J_p / ev_p * 1e3, 5)            # 0.24775 meV
assert same(u_n2, u_n2_p, 5)
for j in (1, 2, 3):
    val.add(f"s163-p4-E{j}", sig(j * (j + 1) * u_n2_p, 4))
    assert sig(j * (j + 1) * u_n2_p, 4) == sig(j * (j + 1) * u_n2, 4)
kT_mev_p = float(sig(kT_mev, 3))                                # 25.7 meV, as printed
jj = kT_mev_p / u_n2_p
val.add("s163-p4-jj", sig(jj, 4))
J4 = next(j for j in range(200) if j * (j + 1) > jj)
assert J4 == next(j for j in range(200) if j * (j + 1) * u_n2 > kT_mev)
val.add("s163-p4-J", str(J4))                                   # 10
val.add("s163-p4-Jm", str(J4 - 1))
val.add("s163-p4-JJ", str(J4 * (J4 + 1)))                       # 110
val.add("s163-p4-JJm", str((J4 - 1) * J4))                      # 90
val.add("s163-p4-EJ", sig(J4 * (J4 + 1) * u_n2_p, 4))
val.add("s163-p4-EJm", sig((J4 - 1) * J4 * u_n2_p, 4))

# P5 (math skill) H35Cl against H37Cl
val.add("s163-p5-ab35", f"{100 * AB35:.2f}")                    # 75.76 percent
val.add("s163-p5-ab37", f"{100 * AB37:.2f}")
m37_p = float(val.add("s163-p5-m37", sig(AR["Cl-37"], 7)))      # 36.96590
mu37 = mu_u("H-1", "Cl-37")
msum37_txt = val.add("s163-p5-msum", exact_sum(sig(AR["H-1"], 7), sig(AR["Cl-37"], 7)))  # 37.973725
mu37_p = float(val.add("s163-p5-mu37", sig(mH_p * m37_p / (mH_p + m37_p), 6)))
assert same(mu37, mu37_p, 6)
assert sig(mH_p * m37_p / float(msum37_txt), 6) == sig(mu37, 6)
val.add("s163-p5-x35", sig(mH_p / mCl_p, 3))                    # 0.0288
val.add("s163-p5-x37", sig(mH_p / m37_p, 3))                    # 0.0273
rat = mu37 / mu_hcl
val.add("s163-p5-ratio", sig(mu37_p / mu_hcl_p, 5))             # 1.0015
assert same(rat, mu37_p / mu_hcl_p, 5)
val.add("s163-p5-pct", sig(100 * (rat - 1), 2))                 # 0.15 percent
f37 = f_hcl / rat
val.add("s163-p5-ghz", sig(f_hcl_p / float(sig(mu37_p / mu_hcl_p, 5)), 3))   # 634 GHz
assert sig(f37 / 1e9, 3) == sig(f_hcl_p / float(sig(mu37_p / mu_hcl_p, 5)), 3)
val.add("s163-p5-dghz", sig((f_hcl - f37) / 1e9, 1))           # about 1 GHz

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C3 classical angular momentum (2 I k_B T)^(1/2) in units of hbar, CO and HCl at 298 K
def jclass(I_):
    return math.sqrt(2 * I_ * kT) / HBAR


for tag, I_, I_p in (("co", I_co, I_co_p), ("hcl", I_hcl, I_hcl_p)):
    Lc = jclass(I_)
    two_ikt_p = add_sci(f"s163-c3-{tag}-2ikt", 2 * I_p * kT_p, 4)
    Lsi_p = add_sci(f"s163-c3-{tag}-Lsi", math.sqrt(two_ikt_p), 4)
    # from the printed L and the printed hbar (1.055e-34 J s)
    Lc_p = float(val.add(f"s163-c3-{tag}-L", sig(Lsi_p / hbar4_p, 3)))
    assert sig(Lc, 3) == sig(Lc_p, 3), (tag, Lc, Lc_p)
    # the J whose [J(J+1)]^(1/2) is closest
    Jbest = min(range(60), key=lambda j: abs(math.sqrt(j * (j + 1)) - Lc))
    val.add(f"s163-c3-{tag}-J", str(Jbest))
    val.add(f"s163-c3-{tag}-Jm", str(Jbest - 1))
    val.add(f"s163-c3-{tag}-root", sig(math.sqrt(Jbest * (Jbest + 1)), 4))
    val.add(f"s163-c3-{tag}-rootm", sig(math.sqrt((Jbest - 1) * Jbest), 4))
    val.add(f"s163-c3-{tag}-JJ", str(Jbest * (Jbest + 1)))
    val.add(f"s163-c3-{tag}-JJm", str((Jbest - 1) * Jbest))
assert val.items and dict(val.items)["s163-c3-co-J"] == str(J4)

# ---------------------------------------------------------------------------------------
# Figure: |Y_l^ml|^2 in a plane containing the z axis
# ---------------------------------------------------------------------------------------
PANELS = [  # (l, |m_l|, density as a function of theta, nodal angles from +z in degrees)
    (0, 0, lambda t: np.full_like(t, 1 / (4 * np.pi)), []),
    (1, 0, lambda t: 3 / (4 * np.pi) * np.cos(t) ** 2, [90.0]),
    (1, 1, lambda t: 3 / (8 * np.pi) * np.sin(t) ** 2, [0.0]),
    (2, 0, lambda t: 5 / (16 * np.pi) * (3 * np.cos(t) ** 2 - 1) ** 2, [cone, 180 - cone]),
    (2, 1, lambda t: 15 / (8 * np.pi) * np.sin(t) ** 2 * np.cos(t) ** 2, [0.0, 90.0]),
    (2, 2, lambda t: 15 / (32 * np.pi) * np.sin(t) ** 4, [0.0]),
]
# each density integrates to 1 over the sphere (normalization check)
tt = np.linspace(0, np.pi, 20001)
for l_, m_, f_, _ in PANELS:
    integral = 2 * np.pi * np.trapezoid(f_(tt) * np.sin(tt), tt)
    assert abs(integral - 1) < 1e-6, (l_, m_, integral)

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})
fig, axes = plt.subplots(2, 3, figsize=(3.25, 2.75))
fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.90, wspace=0.08, hspace=0.32)
th = np.linspace(0, 2 * np.pi, 1441)
for ax, (l_, m_, f_, nodes) in zip(axes.flat, PANELS):
    rr = 0.92 * f_(th) / f_(tt).max()           # each panel scaled to its own maximum
    xx, zz = rr * np.sin(th), rr * np.cos(th)
    ax.fill(xx, zz, color=GOLD_TINT, lw=0)
    ax.plot(xx, zz, color=GARNET, lw=1.2)
    ax.plot([0, 0], [-1.1, 1.3], color=SLATEB, lw=0.5)              # z axis
    ax.text(0.1, 1.25, "z", color=SLATE, fontsize=7, style="italic", ha="left", va="center")
    for nd in nodes:
        a = math.radians(nd)
        ax.plot([-1.08 * math.sin(a), 1.08 * math.sin(a)], [-1.08 * math.cos(a), 1.08 * math.cos(a)],
                color=SLATE, lw=0.8, ls=(0, (3, 2)))
    mlab = "0" if m_ == 0 else f"±{m_}"
    ax.set_title(f"$l$ = {l_}, $m_l$ = {mlab}", fontsize=7.5, color=SLATE, pad=2)
    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-1.12, 1.36)
    ax.set_aspect("equal")
    ax.axis("off")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch16_03_harmonics." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch16_03_harmonics.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    # "m sub l" in words, as in the long description (flag C14)
    wtr.writerow(["θ/°"] + [f"|Y|² for l = {l_}, m sub l = {'0' if m_ == 0 else '±' + str(m_)}"
                            for l_, m_, _, _ in PANELS])
    for deg in range(0, 181, 15):
        t_ = np.array([math.radians(deg)])
        wtr.writerow([str(deg)] + [f"{float(f_(t_)[0]):.4f}" for _, _, f_, _ in PANELS])

val.add("s163-fig2-alt", (
    "Six polar plots of squared spherical harmonics: a sphere for l = 0, two lobes or a ring for "
    "l = 1, and more lobes and nodes for l = 2."))
assert len(dict(val.items)["s163-fig2-alt"]) <= 150
FIG2_LONG = (
    "Six panels show the squared modulus of a spherical harmonic as "
    "a closed curve in a plane containing the vertical z axis, the distance from the center "
    "proportional to the density in that direction; each panel is scaled to its own maximum, "
    "and dashed lines mark directions of zero density. Top row, l = 0: a circle; l = 1, "
    "m sub l = 0: two lobes along z and a horizontal nodal line; m sub l = ±1: two lobes on "
    "either side of z, the cut through a doughnut. Bottom row, l = 2, m sub l = 0: two large "
    "lobes along z and a smaller collar, with nodal directions at "
    f"{sig(cone, 3)} and {sig(180 - cone, 4)} degrees from +z; m sub l = ±1: four lobes at "
    f"{math.degrees(math.atan(1.0)):.0f} degrees, with zero density along z and in the "
    "horizontal plane; m sub l = ±2: a flatter doughnut.")
assert 50 <= len(FIG2_LONG.split()) <= 150, len(FIG2_LONG.split())
val.add("s163-fig2-long", FIG2_LONG)

val.add("s163-fig1-alt", (
    "Diagram of spherical polar coordinates: a point at distance r from the origin, its polar "
    "angle θ from the z axis, and its azimuth φ in the xy plane."))
assert len(dict(val.items)["s163-fig1-alt"]) <= 150
FIG1_LONG = (
    "Three perpendicular axes x, y, and z meet at the origin, z pointing up. A line of length r "
    "runs from the origin to a point above the xy plane, marked by a dot. The polar angle θ is "
    "marked as an arc between the positive z axis and this line. A dashed line drops from the "
    "point straight down to the xy plane, and a second dashed line joins the origin to its foot, "
    "the projection of the point onto the plane. The azimuth φ is marked as an arc in the xy "
    "plane, from the positive x axis to this projection.")
assert 50 <= len(FIG1_LONG.split()) <= 150, len(FIG1_LONG.split())
val.add("s163-fig1-long", FIG1_LONG)

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("HCl: mu %.6f u, I %.5e kg m2, step %.4e J = %.2f GHz = %.4f meV = %.4f kT; %.1f J/mol" %
      (mu_hcl, I_hcl, dE_hcl, f_hcl / 1e9, dE_hcl / EC * 1e3, dE_hcl / kT, dE_hcl * NA))
print("DCl: mu %.6f u, step %.2f GHz %.4f meV" % (mu_dcl, dE_dcl / H / 1e9, dE_dcl / EC * 1e3))
print("CO: mu %.6f u, I %.5e, step %.3f GHz vs %.4f GHz (%.3f %%), lambda %.6f mm" %
      (mu_co, I_co, f_co / 1e9, NU10 / 1e9, 100 * (f_co - NU10) / NU10, lam_meas * 1e3))
print("classical L/hbar at 298 K: CO %.3f, HCl %.3f" % (jclass(I_co), jclass(I_hcl)))
print("P3: hbar2/2I %.5f eV; P5: ratio %.6f, H37Cl %.2f GHz" % (u_p3, rat, f37 / 1e9))
