"""Section 26.1 The canonical ensemble: every number, both plots and their data.

Writes compute/out/ch26_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions), figures/ch26_01_spread.{pdf,svg,csv} (the energy
distribution of a monatomic ideal gas narrowing as N grows) and
figures/ch26_01_virial.{pdf,svg,csv} (B(T) of argon from a Lennard-Jones potential against the
values of Section 1.3).

Registry values used (registry/data.json): constants k_B, N_A, h, m_e, m_u (R = k_B N_A, exact);
standards.p_standard; argon: molar mass, C_V,m at 298.15 K and 1 bar (WebBook), the
low-pressure isotherms behind Figure 1.7 (with the gas constant of their equation of state,
constants.R_reference_eos, as Section 1.3 uses it) and the Boyle isotherms; the Lennard-Jones
parameters of Svehla (kinetics.collision_parameters.lennard_jones_svehla, fitted to viscosity);
copper: C_p,m and molar volume of the solid at 298.15 K; nitrogen: molar mass; liquid water:
C_p,m at 298.15 K and 1 bar.

Methods, stated once:
  Energy spread of a sample in the canonical ensemble: <E^2> - <E>^2 = k_B T^2 C_V.
  For a monatomic ideal gas of N atoms, U = 3/2 N k_B T and C_V = 3/2 N k_B, so the relative
  spread is (2/(3N))^(1/2), and the distribution of the energy is the gamma distribution with
  shape 3N/2 (density proportional to E^(3N/2 - 1) exp(-E/k_B T)). Figure 1 plots it against E/U,
  scaled to unit peak height, computed through its logarithm (the factorials overflow).
  Second virial coefficient from a pair potential (stated in the text):
  B(T) = -2 pi N_A int_0^inf (exp(-E_p(r)/k_B T) - 1) r^2 dr, with the Lennard-Jones potential
  E_p = 4 eps[(sigma/r)^12 - (sigma/r)^6]; in reduced form B = N_A sigma^3 B*(T*), T* = k_B T/eps,
  integrated with scipy.integrate.quad.
  B(T) data: Section 1.3's method, unchanged (least-squares line of (Z - 1)/rho against rho through
  the five 2-10 bar points of each low-pressure isotherm, Z with the equation's own R), asserted
  against the values Section 1.3 printed (book/compute/out/ch01_03.tex).
  No Lennard-Jones set fitted to virial coefficients is in the registry (registry notes,
  work/ch25/registry_values.md, 26.1 and "Missing"): this script fits sigma and eps/k_B by least
  squares to the ten B(T) values of Figure 1.7 (150-700 K) and the text labels them as fitted
  here. The viscosity-fitted set of Challenge C0.4 (Svehla) is used in Challenge C1, where it gives
  a Boyle temperature about 90 K too low; the text does not tune it.

Registry check (work/ch25/flags_registry.json, final): flags N1-N10 concern history entries,
the CO residual entropy, H2/HD/D2 values, Atkinson's kinetics, the hydrogen heat capacities and
JANAF entropies, none of which this section uses. No value here is affected.

Chosen conditions (numbers of atoms, the hydration shell, the defect gap, the gas sample) are set
here, once, and reach the text through \\val like every computed result. Where a worked step prints
its inputs, the printed result is computed from the printed (rounded) inputs (v1); version 2 (PC-031,
D24) carries P1 and P2 at full precision and rounds once.
"""
import csv
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares
from scipy.special import gammaln

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

KB = const("k_B")                 # J K-1
NA = const("N_A")                 # mol-1
H = const("h")                    # J s
ME = const("m_e")                 # kg
MU = const("m_u")                 # kg
R = gas_constant()                # J K-1 mol-1 (exact: k_B N_A)
R_EOS = const("R_reference_eos")  # J K-1 mol-1, of the argon equation of state (Section 1.3)
P0 = DATA["standards"]["p_standard"]["value"]   # Pa
BAR, CM3, LITRE = 1e5, 1e-6, 1e-3

BOOK_OUT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def printed(name, key):
    """A value an earlier chapter printed (book/compute/out/<name>.tex)."""
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\\opchemsetval\{%s\}\{(.*)\}\s*$" % re.escape(key), line)
            if m:
                return m.group(1)
    raise KeyError((name, key))


def sci(x, n=3):
    """(mantissa, exponent) strings of x to n significant figures."""
    m, e = f"{x:.{n - 1}e}".split("e")
    return m, str(int(e))


def sci_val(x, n=3):
    """The number that the printed mantissa and exponent stand for."""
    m, e = sci(x, n)
    return float(m) * 10 ** int(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


val = Values("ch26_01")

# ---------------------------------------------------------------------------------------
# Constants as the text prints them (four figures)
# ---------------------------------------------------------------------------------------
KB4 = sci_val(KB, 4)                       # 1.381e-23
R4 = float(sig(R, 4))                      # 8.314
add_sci("s261-kB", KB, 4)
val.add("s261-R4", sig(R, 4))
NA4 = add_sci("s261-NA", NA, 4)

# ---------------------------------------------------------------------------------------
# Entry and Figure 1: relative spread of a monatomic ideal gas, (2/(3N))^(1/2)
# ---------------------------------------------------------------------------------------
def rel_mono(N):
    return math.sqrt(2.0 / (3.0 * N))


val.add("s261-one-pct", f"{100 * rel_mono(1):.0f}")          # one atom: 82 percent
add_sci("s261-digits", NA * math.log10(2), 2)                 # digits of 2^N for N = N_A
assert f"{100 * rel_mono(1):.0f}" == "82"

NS = [10, 100, 1000, 10000]
for N in NS:
    val.add(f"s261-fig-N{N}", f"{N:,}" if N >= 10000 else str(N))
    val.add(f"s261-fig-rel{N}", sig(rel_mono(N), 2))
val.add("s261-fig-rel1000-pct", sig(100 * rel_mono(1000), 2))
val.add("s261-fig-ratio", f"{math.sqrt(NS[-1] / NS[0]):.0f}")   # 1000-fold N: ~32 times narrower

# ---------------------------------------------------------------------------------------
# Worked example: a mole of argon at 298.15 K
# ---------------------------------------------------------------------------------------
ex_T = 298.15
cv_ar = species("Ar", "cv_298K_1bar")               # J K-1 mol-1 (WebBook, 1 bar)
cv_id = 1.5 * R
assert sig(cv_id, 4) == printed("ch02_03", "s23-cvm-mono")   # 3/2 R as Section 2.3 prints it
assert sig(cv_ar, 4) == printed("ch02_04", "s24-tab-ar-cv")  # argon C_V,m as Section 2.4 prints it
val.add("s261-ex-T", "298.15")
val.add("s261-ex-cv", sig(cv_ar, 4))
val.add("s261-ex-cvid", sig(cv_id, 4))
cv_pr = float(sig(cv_ar, 4))                         # C_V of one mole, as printed (J K-1)
# the percentage from the two printed values (12.48 against 12.47)
val.add("s261-ex-cvdiff-pct", sig(100 * (cv_pr / float(sig(cv_id, 4)) - 1), 1))
ex_U = 1.5 * R4 * ex_T                               # J, U = 3/2 nRT with n = 1 mol
val.add("s261-ex-U", f"{ex_U:.0f}")                  # four figures, ungrouped (3718)
assert len(f"{ex_U:.0f}") == 4
ex_var = KB4 * ex_T**2 * cv_pr                       # J^2
ex_var_pr = add_sci("s261-ex-var", ex_var, 4)
ex_rms = math.sqrt(ex_var_pr)
ex_rms_pr = add_sci("s261-ex-rms", ex_rms, 3)
ex_rel = ex_rms_pr / float(f"{ex_U:.0f}")
ex_rel_pr = add_sci("s261-ex-rel", ex_rel, 3)
ex_rel_formula = rel_mono(NA)
add_sci("s261-ex-relf", ex_rel_formula, 3)
assert abs(ex_rel_pr / sci_val(ex_rel_formula, 3) - 1) < 0.02     # the two routes agree
# significant figures needed to read U down to the place of the spread: from the leading digit
# of U (10^3 J) to that of Delta E_rms (10^-9 J), both as printed
ex_digits = (int(math.floor(math.log10(float(f"{ex_U:.0f}"))))
             - int(math.floor(math.log10(ex_rms_pr))) + 1)                  # 3 - (-9) + 1 = 13
val.add("s261-ex-digits", {12: "twelve", 13: "thirteen", 14: "fourteen"}[ex_digits])
assert ex_digits == 13
ex_rms_kT = ex_rms_pr / (KB4 * ex_T)
add_sci("s261-ex-rmskT", ex_rms_kT, 2)

# Your turn: a copper cluster of 1000 atoms at 298.15 K, C_V taken as C_p (a solid)
yt_N = 1000
cp_cu = species("Cu", "cp_298_s")                   # J K-1 mol-1
vm_cu = species("Cu", "Vm_298_s")                   # cm3 mol-1
val.add("s261-yt-N", str(yt_N))
val.add("s261-yt-cp", sig(cp_cu, 5))                # 24.442, as Sections 4.2 and 13.3 print it
assert sig(cp_cu, 5) == printed("ch13_03", "s133-cu-cp298") == printed("ch04_02", "s42-p2-cpCu")
cp_cu_pr = float(sig(cp_cu, 5))
yt_ratio = math.sqrt(yt_N * cp_cu_pr / R4)          # Delta E_rms / k_B T = (C_V/k_B)^(1/2)
yt_ratio_pr = float(sig(yt_ratio, 3))
val.add("s261-yt-ratio", sig(yt_ratio, 3))
add_sci("s261-yt-rms", yt_ratio_pr * KB4 * ex_T, 3)
yt_rel = yt_ratio_pr / (3 * yt_N)                   # against the Dulong-Petit thermal energy 3N k_B T
val.add("s261-yt-3N", str(3 * yt_N))
val.add("s261-yt-rel-pct", sig(100 * yt_rel, 2))
yt_d = (6 * yt_N * vm_cu * CM3 / NA / math.pi) ** (1 / 3)    # m, a sphere of the bulk density
val.add("s261-yt-d", sig(yt_d * 1e9, 2))                     # nm
assert 2.0 < yt_d * 1e9 < 4.0
val.add("s261-yt-factor", sci(yt_rel / ex_rel_pr, 1)[1])     # ten orders of magnitude
assert sci(yt_rel / ex_rel_pr, 1)[1] == "10"

# ---------------------------------------------------------------------------------------
# Common misconception: joining two equal samples without the N!
# ---------------------------------------------------------------------------------------
mc_excess = 2 * NA * math.log(2)                    # 2N ln 2 for N = N_A
mc_excess_pr = add_sci("s261-mc-excess", mc_excess, 3)
val.add("s261-mc-smix", sig(2 * R * math.log(2), 3))   # Eq. 7.9 with n = 2 mol, x = 1/2
# Challenge C2: k_B times the printed excess, against Eq. 7.9 for 2 mol at y = 1/2
val.add("s261-c2-kex", sig(KB4 * mc_excess_pr, 3))
assert sig(KB4 * mc_excess_pr, 3) == sig(2 * R * math.log(2), 3)
# a numerical check of the bookkeeping, with exact log-factorials at N = 10^6, q = 10^4 N
Nc, qc = 1e6, 1e10
lnQ_one = Nc * math.log(qc) - gammaln(Nc + 1)
lnQ_two = 2 * Nc * math.log(2 * qc) - gammaln(2 * Nc + 1)
assert abs((lnQ_two - 2 * lnQ_one) / Nc) < 1e-4                      # with N!: additive
assert abs((2 * Nc * math.log(2 * qc) - 2 * Nc * math.log(qc)) - 2 * Nc * math.log(2)) < 1e-6

# ---------------------------------------------------------------------------------------
# Second virial coefficient of argon: Section 1.3's values and a Lennard-Jones potential
# ---------------------------------------------------------------------------------------
AR_PTS = species("Ar", "low_pressure_isotherms") + species("Ar", "boyle_isotherms")


def B_lowp(T):
    """B (m3 mol-1) at T from the five 2-10 bar points, as Section 1.3 computes it."""
    pts = [q for q in AR_PTS if abs(q["T"] - T) < 1e-9]
    assert len(pts) == 5
    rhos = np.array([q["rho"] * 1000.0 for q in pts])
    Zs = np.array([q["p"] * BAR / (q["rho"] * 1000.0 * R_EOS * T) for q in pts])
    return np.polyfit(rhos, (Zs - 1) / rhos, 1)[-1]


TS = sorted(set(q["T"] for q in species("Ar", "low_pressure_isotherms")))   # Figure 1.7's grid
BD = {T: B_lowp(T) / CM3 for T in TS}                                        # cm3 mol-1
assert f"{BD[300.0]:.1f}" == printed("ch01_03", "s13-tab-b-ar")             # Table 1.3


def boyle_data():
    Ts = sorted(set(q["T"] for q in AR_PTS))
    Bs = [B_lowp(T) for T in Ts]
    for T0, B0, T1, B1 in zip(Ts, Bs, Ts[1:], Bs[1:]):
        if B0 < 0 <= B1:
            assert T1 - T0 <= 5.0 + 1e-9
            return T0 + (T1 - T0) * (-B0) / (B1 - B0)
    raise ValueError


TB_DATA = boyle_data()
assert f"{TB_DATA:.0f}" == printed("ch01_03", "s13-tb-ar")                  # 409 K
assert f"{TS[0]:.0f}" == printed("ch01_03", "s13-bT-Tmin")
assert f"{TS[-1]:.0f}" == printed("ch01_03", "s13-bT-Tmax")
# the grid-end values that Section 1.3 prints in the long description of Figure 1.7
assert (f"runs from −{abs(BD[TS[0]]):.1f} to {BD[TS[-1]]:.1f} and crosses zero at {TB_DATA:.0f} K"
        in printed("ch01_03", "s13-fig-b-long"))


def Bstar(Tstar):
    """Reduced second virial coefficient of the Lennard-Jones potential."""
    def f(x):
        return (math.exp(-4.0 / Tstar * (x**-12 - x**-6)) - 1.0) * x * x
    a = (quad(f, 1e-6, 1.0, limit=200)[0] + quad(f, 1.0, 3.0, limit=200)[0]
         + quad(f, 3.0, np.inf, limit=200)[0])
    return -2.0 * math.pi * (a - (1e-6) ** 3 / 3)    # the sliver below 1e-6 contributes -x^3/3


def B_LJ(T, sigma_pm, ek):
    """B in cm3 mol-1 for a Lennard-Jones pair with sigma in pm and eps/k_B in K."""
    return Bstar(T / ek) * NA * (sigma_pm * 1e-12) ** 3 / CM3


# checks against the known Lennard-Jones values: B*/(2 pi/3) = -2.538 at T* = 1, and the
# reduced Boyle temperature T*_B = 3.418
assert abs(Bstar(1.0) / (2 * math.pi / 3) + 2.538) < 0.005
assert abs(brentq(Bstar, 2.0, 5.0) - 3.418) < 0.005

fit = least_squares(lambda p: [B_LJ(T, p[0], p[1]) - BD[T] for T in TS], [340.0, 120.0])
SIG_FIT, EK_FIT = fit.x
rms_fit = math.sqrt(np.mean(np.asarray(fit.fun) ** 2))
max_fit = max(abs(np.asarray(fit.fun)))
TB_FIT = brentq(lambda T: B_LJ(T, SIG_FIT, EK_FIT), 300.0, 600.0)
val.add("s261-lj-sig", f"{SIG_FIT:.0f}")              # pm
val.add("s261-lj-ek", f"{EK_FIT:.0f}")                # K
val.add("s261-lj-rms", sig(rms_fit, 1))               # cm3 mol-1
# v2 (PC-031): an upper bound, so rounded up to two figures (v1 printed sig(0.743, 1) = 0.7)
LJ_MAX = f"{math.ceil(max_fit * 100) / 100:.2f}"
assert float(LJ_MAX) >= max_fit
val.add("s261-lj-max", LJ_MAX)
val.add("s261-lj-tb", f"{TB_FIT:.0f}")
val.add("s261-tb-data", f"{TB_DATA:.0f}")
val.add("s261-bt-Tmin", f"{TS[0]:.0f}")
val.add("s261-bt-Tmax", f"{TS[-1]:.0f}")
val.add("s261-bt-n", str(len(TS)))
assert abs(TB_FIT - TB_DATA) < 5

# Svehla's viscosity-fitted set (Challenge C0.4 prints sigma in pm and eps/k_B in K)
SV = [e for e in DATA["kinetics"]["collision_parameters"]["lennard_jones_svehla"]["value"]
      if e["species"] == "Ar"][0]
SIG_V, EK_V = SV["sigma"] * 100.0, SV["eps_over_k"]       # angstrom -> pm
assert f"{SIG_V:.1f}" == printed("ch00_02", "s02-c2-sig")
assert f"{EK_V:.1f}" == printed("ch00_02", "s02-c2-ek")
val.add("s261-v-sig", f"{SIG_V:.1f}")
val.add("s261-v-ek", f"{EK_V:.1f}")
assert EK_FIT > EK_V

# Reading of the integrand: excluded volume of the repulsive core, (2 pi/3) N_A d^3 at d = sigma
# (used in Challenge C1(a) only as a check of units)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
T25 = 298.15
val.add("s261-T", "298.15")

# P1 ln Q of a mole of argon at 298.15 K and 1 bar, with and without the N!
M_ar = species("Ar", "molar_mass")
m_ar = M_ar * 1e-3 / NA
p1_V = R * T25 / P0                                    # m3
p1_V_pr = float(sig(p1_V / LITRE, 4))                  # L, as printed
val.add("s261-p1-V", sig(p1_V / LITRE, 4))
p1_Lam = H / math.sqrt(2 * math.pi * m_ar * KB * T25)  # m
p1_Lam_pr = float(sig(p1_Lam * 1e12, 4))               # pm, as printed
val.add("s261-p1-Lam", sig(p1_Lam * 1e12, 4))
# v2 (PC-031, D24): from the V and Lambda that the item gives, then carried at full precision and
# rounded once, for printing (v1 chained the printed ln q and ln N, which put ln Q at
# 1.032 x 10^25 instead of 1.031 x 10^25)
p1_q = p1_V_pr * LITRE / (p1_Lam_pr * 1e-12) ** 3
p1_q_pr = add_sci("s261-p1-q", p1_q, 4)
p1_lnq = math.log(p1_q)
val.add("s261-p1-lnq", f"{p1_lnq:.3f}")      # three decimals, so ln q - ln N + 1 reads 17.12
p1_lnN = math.log(NA)
val.add("s261-p1-lnN", f"{p1_lnN:.3f}")
p1_without = NA * p1_lnq                               # N ln q
p1_without_pr = add_sci("s261-p1-wo", p1_without, 4)
p1_lnNfact = NA * (p1_lnN - 1)                         # N ln N - N
p1_lnNfact_pr = add_sci("s261-p1-lnNf", p1_lnNfact, 4)
p1_with = NA * (p1_lnq - p1_lnN + 1)                   # N ln(q/N) + N
val.add("s261-p1-bracket", f"{p1_lnq - p1_lnN + 1:.2f}")
p1_with_pr = add_sci("s261-p1-w", p1_with, 4)
val.add("s261-p1-ratio", sig(p1_without / p1_with, 2))
assert abs((p1_without_pr - p1_lnNfact_pr) / p1_with_pr - 1) < 2e-3

# P2 a crystal of N distinguishable two-orientation defects, gap Delta eps/k_B = 200 K (chosen)
p2_gap = 200.0                                         # K
val.add("s261-p2-gap", f"{p2_gap:.0f}")
# v2 (PC-031, D24): full precision, rounded once (v1 halved the printed 1663 J/mol to 832)
p2_x = p2_gap / T25
val.add("s261-p2-x", f"{p2_x:.4f}")
p2_ex = math.exp(p2_x)
val.add("s261-p2-ex", f"{p2_ex:.4f}")
p2_Rgap = R * p2_gap                                   # N_A Delta eps = R x 200 K, J mol-1
val.add("s261-p2-Rgap", f"{p2_Rgap:.0f}")
p2_Um = p2_Rgap / (p2_ex + 1)                          # J mol-1
val.add("s261-p2-Um", f"{p2_Um:.0f}")
val.add("s261-p2-Uinf", sig(p2_Rgap / 2, 3))
val.add("s261-p2-frac", sig(1 / (p2_ex + 1), 3))

# P3 q_T/N for the conduction electrons of copper and for nitrogen at 298.15 K and 1 bar
# (every step from the four-figure constants the solution prints)
H4 = add_sci("s261-h", H, 4)
ME4 = add_sci("s261-me", ME, 4)
val.add("s261-p0", f"{P0 / BAR:.0f}")
val.add("s261-p3-vm", sig(vm_cu, 4))
assert sig(vm_cu, 4) == printed("ch05_03", "s53-Vm-cu")
p3_n_e_pr = add_sci("s261-p3-ne", NA4 / (float(sig(vm_cu, 4)) * CM3), 3)    # one electron per atom
p3_Lam_e = H4 / math.sqrt(2 * math.pi * ME4 * KB4 * T25)
p3_Lam_e_pr = float(sig(p3_Lam_e * 1e9, 3))             # nm
val.add("s261-p3-Lame", sig(p3_Lam_e * 1e9, 3))
assert sig(p3_Lam_e, 3) == sig(H / math.sqrt(2 * math.pi * ME * KB * T25), 3)
p3_Lam3_e = add_sci("s261-p3-Lam3e", (p3_Lam_e_pr * 1e-9) ** 3, 3)
p3_qN_e = 1 / (p3_n_e_pr * p3_Lam3_e)
add_sci("s261-p3-qNe", p3_qN_e, 2)
assert p3_qN_e < 1e-3
M_n2 = species("N2", "molar_mass")
val.add("s261-p3-Mn2", sig(M_n2, 4))
assert sig(M_n2, 4) == printed("ch01_01", "s11-M-N2")
p3_m_n2 = add_sci("s261-p3-mn2", float(sig(M_n2, 4)) * 1e-3 / NA4, 4)        # kg
p3_n_n2_pr = add_sci("s261-p3-nn2", P0 / (KB4 * T25), 3)
p3_Lam_n2 = H4 / math.sqrt(2 * math.pi * p3_m_n2 * KB4 * T25)
p3_Lam_n2_pr = float(sig(p3_Lam_n2 * 1e12, 3))          # pm
val.add("s261-p3-Lamn2", sig(p3_Lam_n2 * 1e12, 3))
assert sig(p3_Lam_n2, 3) == sig(H / math.sqrt(2 * math.pi * M_n2 * 1e-3 / NA * KB * T25), 3)
p3_Lam3_n2 = add_sci("s261-p3-Lam3n2", (p3_Lam_n2_pr * 1e-12) ** 3, 3)
p3_qN_n2 = 1 / (p3_n_n2_pr * p3_Lam3_n2)
add_sci("s261-p3-qNn2", p3_qN_n2, 2)
assert p3_qN_n2 > 1e6

# P5 a protein's hydration shell of 500 water molecules (chosen), C_p in place of C_V
p5_N = 500
cp_w = species("H2O", "cp_liquid_298K_1bar")
val.add("s261-p5-N", str(p5_N))
val.add("s261-p5-cp", sig(cp_w, 4))
assert sig(cp_w, 4) == printed("ch03_01", "s31-w-cp")
p5_ratio = math.sqrt(p5_N * float(sig(cp_w, 4)) / R4)
p5_ratio_pr = float(sig(p5_ratio, 3))
val.add("s261-p5-ratio", sig(p5_ratio, 3))
add_sci("s261-p5-rms", p5_ratio_pr * KB4 * T25, 3)
val.add("s261-p5-dT", sig(T25 / p5_ratio_pr, 2))       # K: spread divided by heat capacity

# P6 one nitrogen molecule against a microliter of nitrogen at 298.15 K and 1 bar
p6_V = 1.00e-9                                         # m3 (1.00 microliter, chosen)
val.add("s261-p6-V", "1.00")
KT4 = add_sci("s261-kT", KB * T25, 4)                  # k_B T at 298.15 K, J, as the constants page prints it
assert sci(KB * T25, 4) == (printed("ch12_02", "s122-p3-kTa-m"), printed("ch12_02", "s122-p3-kTa-e"))
p6_N = P0 * p6_V / KT4
p6_N_pr = add_sci("s261-p6-N", p6_N, 3)
val.add("s261-p6-one", sig(math.sqrt(2 / 5), 2))
add_sci("s261-p6-rel", math.sqrt(2 / (5 * p6_N_pr)), 2)

# ---------------------------------------------------------------------------------------
# Challenge C1: B(T) from the viscosity-fitted Lennard-Jones set, and a 10 percent deeper well
# ---------------------------------------------------------------------------------------
# signs are written in TeX: B < 0 at 150 and 300 K, B > 0 at 500 K (asserted)
c1_T = [150.0, 300.0, 500.0]
val.add("s261-c1-deeper", "10")                      # percent deeper well, chosen
for T in c1_T:
    t = f"{T:.0f}"
    val.add(f"s261-c1-T{t}", t)
    val.add(f"s261-c1-T{t}-star", f"{T / EK_V:.2f}")
    val.add(f"s261-c1-B{t}", f"{abs(B_LJ(T, SIG_V, EK_V)):.1f}")
    val.add(f"s261-c1-D{t}", f"{abs(BD[T]):.1f}")
    val.add(f"s261-c1-Bs{t}", f"{abs(Bstar(T / EK_V)):.3f}")
    # the printed B follows from the printed B* and N_A sigma^3
    assert (f"{float(f'{abs(Bstar(T / EK_V)):.3f}') * float(f'{NA * (SIG_V * 1e-12) ** 3 / CM3:.2f}'):.1f}"
            == f"{abs(B_LJ(T, SIG_V, EK_V)):.1f}")
    assert (B_LJ(T, SIG_V, EK_V) < 0) == (T < 400) and (BD[T] < 0) == (T < 400)
val.add("s261-c1-NAsig3", f"{NA * (SIG_V * 1e-12) ** 3 / CM3:.2f}")
TB_V = brentq(lambda T: B_LJ(T, SIG_V, EK_V), 200.0, 600.0)
TB_V10 = brentq(lambda T: B_LJ(T, SIG_V, 1.1 * EK_V), 200.0, 600.0)
val.add("s261-c1-tb", f"{TB_V:.0f}")
val.add("s261-c1-tb10", f"{TB_V10:.0f}")
val.add("s261-c1-ek10", f"{1.1 * EK_V:.1f}")
val.add("s261-c1-B300-10", f"{abs(B_LJ(300.0, SIG_V, 1.1 * EK_V)):.1f}")
assert B_LJ(300.0, SIG_V, 1.1 * EK_V) < 0
val.add("s261-c1-tbstar", f"{TB_V / EK_V:.2f}")
assert abs(TB_V10 / TB_V - 1.1) < 1e-3              # T_B scales with the well depth
val.add("s261-c1-gap", str(int(f"{TB_DATA:.0f}") - int(f"{TB_V:.0f}")))       # printed values
val.add("s261-c1-gap10", str(int(f"{TB_DATA:.0f}") - int(f"{TB_V10:.0f}")))

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1: energy distribution of a monatomic ideal gas of N atoms, against E/U, peak = 1
X = np.linspace(0.0005, 2.0, 4000)


def gamma_peak1(x, N):
    """Gamma density with shape k = 3N/2 in the variable x = E/U, scaled to unit peak height."""
    k = 1.5 * N
    logf = (k - 1) * np.log(x) - k * x          # mean of x is 1, peak at (k - 1)/k
    xp = (k - 1) / k
    return np.exp(logf - ((k - 1) * math.log(xp) - k * xp))


SER1 = [(10, GARNET, "-"), (100, BLUE, (0, (5, 2))), (1000, DGOLD, (0, (6, 2, 1.5, 2))),
        (10000, NAVY, (0, (1.2, 1.6)))]
fig, ax = plt.subplots(figsize=(3.25, 2.3))
# the three narrow peaks sit inside one another, so a legend (line samples with their dash
# patterns) replaces direct labels; it fills the empty upper right of the plot
for N, color, ls in SER1:
    txt = f"{N:,}" if N >= 10000 else str(N)
    ax.plot(X, gamma_peak1(X, N), color=color, lw=1.4, ls=ls, label=f"$N$ = {txt}")
leg = ax.legend(loc="upper right", frameon=False, fontsize=7.5, handlelength=2.6,
                borderaxespad=0.3, labelspacing=0.35)
for t, (N, color, ls) in zip(leg.get_texts(), SER1):
    t.set_color(color)
ax.set_xlim(0, 2.0)
ax.set_ylim(0, 1.12)
ax.set_xlabel("Energy over its mean, $E/U$")
ax.set_ylabel("Probability density,\nscaled to peak height 1")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch26_01_spread." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch26_01_spread.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["E/U"] + [f"N = {N:,}, density (peak = 1)" if N >= 10000
                          else f"N = {N}, density (peak = 1)" for N, _, _ in SER1])
    # one sorted grid: steps of 0.05, with steps of 0.01 near the peak for N = 10,000
    grid = sorted(set(round(float(v), 2) for v in
                      [*np.arange(0.05, 2.0001, 0.05), *np.arange(0.97, 1.0301, 0.01)]))
    assert len(grid) == len(set(grid)) and grid == sorted(grid)
    for x in grid:
        w.writerow([f"{x:.2f}"] + [f"{gamma_peak1(np.array([x]), N)[0]:.4f}" for N, _, _ in SER1])

# where the N = 10,000 curve exceeds 1% of its peak (roots on either side of the peak)
xp10k = (1.5 * NS[-1] - 1) / (1.5 * NS[-1])
spike_lo = f"{brentq(lambda x: gamma_peak1(np.array([x]), NS[-1])[0] - 0.01, 0.9, xp10k):.3f}"
spike_hi = f"{brentq(lambda x: gamma_peak1(np.array([x]), NS[-1])[0] - 0.01, xp10k, 1.1):.3f}"
assert (spike_lo, spike_hi) == ("0.975", "1.025")
val.add("s261-fig1-alt", (
    "Graph of the probability distribution of a gas sample's energy: the peak near the mean "
    f"narrows from a broad hump for {NS[0]} atoms to a spike for {NS[-1]:,}."))
val.add("s261-fig1-long", (
    "The horizontal axis shows the energy of the sample divided by its mean, from 0 to 2; the "
    "vertical axis the probability density, each curve scaled so that its peak is 1. All four "
    f"curves peak just below 1. The solid curve for {NS[0]} atoms is a broad, slightly lopsided "
    f"hump with a relative root-mean-square spread of {sig(rel_mono(NS[0]), 2)}. The dashed curve "
    f"for {NS[1]} atoms is narrower ({sig(rel_mono(NS[1]), 2)}), the dash-dot curve for {NS[2]} "
    f"atoms narrower still ({sig(rel_mono(NS[2]), 2)}), and the dotted curve for {NS[3]:,} atoms "
    f"is a thin spike ({sig(rel_mono(NS[3]), 2)}) that stays above one percent of its peak only "
    f"between {spike_lo} and {spike_hi}."))

# Figure 2: B(T) of argon, fitted Lennard-Jones curve against Section 1.3's values
TT = np.linspace(130.0, 750.0, 125)
BB = [B_LJ(T, SIG_FIT, EK_FIT) for T in TT]
B_XLIM, B_YLIM = (100, 750), (-120, 30)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(0.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(TT, BB, color=GARNET, lw=1.5, ls="-")
ax.plot(TS, [BD[T] for T in TS], ls="none", marker="s", ms=3.6, mfc="white", mec=BLUE, mew=1.0)
# each label next to its own series, and naming it, so the figure reads in grayscale
ax.text(470, -9, "Lennard-Jones,\nfitted (curve)", color=GARNET, ha="left", va="top", fontsize=7.5)
ax.text(TS[0] + 14, BD[TS[0]] - 2, "from isotherm data (squares)", color=BLUE, ha="left",
        va="center", fontsize=7.5)
ax.annotate("", xy=(TB_DATA, 0), xytext=(TB_DATA, 12),
            arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=0.7, mutation_scale=6))
ax.text(TB_DATA, 13, f"$T_\\mathrm{{B}}$ = {TB_DATA:.0f} K", ha="center", va="bottom", fontsize=7.5)
ax.set_xlim(*B_XLIM)
ax.set_ylim(*B_YLIM)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch26_01_virial." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch26_01_virial.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "From isotherm data (Section 1.3), B/(cm3 mol-1)",
                "Lennard-Jones, fitted, B/(cm3 mol-1)"])
    for T in TS:
        w.writerow([f"{T:.0f}", f"{BD[T]:.2f}", f"{B_LJ(T, SIG_FIT, EK_FIT):.2f}"])

B_fit_150 = B_LJ(150.0, SIG_FIT, EK_FIT)
val.add("s261-fig2-alt", (
    "Graph of argon's second virial coefficient against temperature: a fitted Lennard-Jones "
    f"curve passes through the isotherm values and crosses zero at {TB_FIT:.0f} K."))
val.add("s261-fig2-long", (
    f"The horizontal axis shows temperature from {B_XLIM[0]} to {B_XLIM[1]} K, the vertical axis "
    f"the second virial coefficient from −{abs(B_YLIM[0])} to {B_YLIM[1]} cubic centimeters per "
    f"mole, with a dotted line at zero. Open squares mark the {len(TS)} values of Section 1.3, from "
    f"−{abs(BD[TS[0]]):.1f} at {TS[0]:.0f} K to {BD[TS[-1]]:.1f} at {TS[-1]:.0f} K. A solid curve, "
    f"computed from a Lennard-Jones potential with a size of {SIG_FIT:.0f} picometers and a well "
    f"depth of {EK_FIT:.0f} K times the Boltzmann constant, both fitted to these values, rises "
    f"steeply from −{abs(B_LJ(TT[0], SIG_FIT, EK_FIT)):.0f} at {TT[0]:.0f} K, passes within "
    f"{LJ_MAX} of every square, crosses zero at {TB_FIT:.0f} K and flattens at high "
    f"temperature. An arrow marks the Boyle temperature of the data, {TB_DATA:.0f} K."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_\\{}~$^"), (key, text)
val.write()

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
print("fit sigma %.2f pm, eps/k %.2f K, rms %.3f, max %.3f, TB fit %.1f, TB data %.1f"
      % (SIG_FIT, EK_FIT, rms_fit, max_fit, TB_FIT, TB_DATA))
print("visc TB %.1f, +10%% TB %.1f" % (TB_V, TB_V10))
for k, v in val.items:
    print(k, "=", v)
