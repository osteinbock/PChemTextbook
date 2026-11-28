"""Section 8.2 Shifting an equilibrium: every number, the figure and its data.

Writes compute/out/ch08_02.tex (values for the text, boxes, exercises, solutions, alt text and
long description) and figures/ch08_02_ammonia.{pdf,svg,csv}.

Registry values used (registry/data.json): the gas constant (k_B N_A); 0 degC, the atmosphere and
the standard pressure (standards); NO2 and N2O4: JANAF dfH and S at 298.15 K and the JANAF Gibbs
tables 250-600 K; NH3: CODATA dfH and S at 298.15 K, the JANAF Gibbs table and the JANAF dfH table
298.15-1000 K; N2 and H2: CODATA S at 298.15 K; CO, CO2: JANAF Gibbs tables (dGf and dfH columns);
H2O(g): JANAF Gibbs and dfH tables; H2O(l), H2O(g): CODATA dfH and S at 298.15 K; water: the
saturation row at 298.15 K and the vapor-pressure curve; CaCO3, CaO, CO2: CODATA dfH and S at
298.15 K (as Section 5.1); dry air: the 2025 CO2 mole fraction (NOAA); Haber-Bosch operating
pressure and temperature ranges (Royal Society 2020).

Chapter rule (packet, Section 2): dG_r at 298.15 K = dH_r - T dS_r from the registry's dfH and S,
printed to 0.01 kJ/mol; K is computed from the printed dG_r and printed to two significant figures.
One source per table: N2O4/NO2 is JANAF throughout; the ammonia K in the text at 298.15 K is CODATA
(chapter rule), the figure plots the JANAF Gibbs table at every temperature (caption names it).

Registry flags (work/ch08/flags_registry.json): N1 (the 176 Mt production figure is for 2018) does
not affect this section, which prints no production figure; N2 (K is dimensionless) is followed
throughout; N3 and N4 concern other sections or the registry note.

Chosen conditions (not registry data, stated as such in the text): the converter pressure of
200 bar (a typical value inside the registry's 150-300 bar range, the value Section 8.4 uses),
the mixtures of the Common misconception box, the amounts added in exercises, the temperature
steps of Problem 3.

Every worked step that prints its inputs computes its result from the printed (rounded) inputs.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                     # J K-1 mol-1
STD = DATA["standards"]
ZERO_C = STD["T_celsius_zero"]["value"]                # K
ATM = STD["atm"]["value"]                              # Pa
PSTD = STD["p_standard"]["value"]                      # Pa
MAT = DATA["materials"]
T0 = 298.15

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
MINUS = "−"


def fx(x, d):
    """x with d decimal places, rounded half up."""
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def c2k(theta, d):
    """Celsius to kelvin, keeping the d decimal places of the input (formatting.md section 7)."""
    q = Decimal(1).scaleb(-d)
    return float((Decimal(str(theta)) + Decimal(str(ZERO_C))).quantize(q, rounding=ROUND_HALF_UP))


def mant_exp(x, n):
    """x as (mantissa string with n significant figures, exponent) for a x 10^e."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), e


def mag(s):
    return s.lstrip("-")


def um(s):
    """Unicode minus sign for literal text (figures_and_accessibility.md section 5)."""
    return s.replace("-", MINUS)


val = Values("ch08_02")
F = float                                              # read back a printed value

s_R = val.add("s82-R", sig(R, 4))                      # 8.314
val.add("s82-T0", "298.15")
val.add("s82-p0", "1")                                 # p0 = 1 bar
s_RT0 = val.add("s82-RT0", sig(F(s_R) * T0 / 1e3, 4))  # kJ/mol, 2.479


def K_from_G(G_kJ, T, s_R_=None):
    """K = exp(-dG/RT) with dG in kJ/mol (from a printed value)."""
    return math.exp(-G_kJ * 1e3 / (R * T))


# ---------------------------------------------------------------------------------------
# Dinitrogen tetroxide, N2O4(g) <=> 2 NO2(g): JANAF throughout
# ---------------------------------------------------------------------------------------
dH_n = 2 * species("NO2", "dHf_298_g") - species("N2O4", "dHf_298_g")          # kJ/mol, 57.111
dS_n = 2 * species("NO2", "S_298_g") - species("N2O4", "S_298_g")              # J/K/mol, 175.692
s_nH = val.add("s82-n-H", fx(dH_n, 2))                                         # 57.11
s_nS = val.add("s82-n-S", fx(dS_n, 2))                                         # 175.69
s_nTS = val.add("s82-n-TS", fx(T0 * F(s_nS) / 1e3, 2))                         # 52.38
s_nG = val.add("s82-n-G", fx(F(s_nH) - F(s_nTS), 2))                           # 4.73
K_n = K_from_G(F(s_nG), T0)
s_nK = val.add("s82-n-K", sig(K_n, 2))                                         # 0.15
assert abs(F(s_nG) - (2 * species("NO2", "dGf_298_g") - species("N2O4", "dGf_298_g"))) < 0.01

# JANAF Gibbs tables: K(T) of the dissociation at the table rows
J_NO2 = {r["T"]: r for r in species("NO2", "janaf_gibbs_table")}
J_N2O4 = {r["T"]: r for r in species("N2O4", "janaf_gibbs_table")}
TN = sorted(J_NO2)
lnK_n_tab = {T: -(2 * J_NO2[T]["dGf"] - J_N2O4[T]["dGf"]) * 1e3 / (R * T) for T in TN}


def lnK_n_interp(T):
    """ln K of the N2O4 dissociation, interpolated linearly in 1/T between JANAF rows."""
    for T1, T2 in zip(TN[:-1], TN[1:]):
        if T1 <= T <= T2:
            x = (1 / T - 1 / T1) / (1 / T2 - 1 / T1)
            return lnK_n_tab[T1] + x * (lnK_n_tab[T2] - lnK_n_tab[T1])
    raise ValueError(T)


# Composition: doubling the amount of NO2 at constant volume and temperature doubles its partial
# pressure and multiplies Q = (p_NO2/p0)^2/(p_N2O4/p0) by 2^2
val.add("s82-c-fac", "2")
s_cQ = val.add("s82-c-Q", str(2 ** 2))                                         # 4
s_cln = val.add("s82-c-ln", sig(math.log(F(s_cQ)), 4))                         # 1.386
s_cG = val.add("s82-c-G", sig(F(s_RT0) * F(s_cln), 3))                         # 3.44 kJ/mol

# ---------------------------------------------------------------------------------------
# Pressure: the factor (p/p0)^2 for the ammonia synthesis at a converter pressure
# ---------------------------------------------------------------------------------------
HB = MAT["haber_bosch"]
p_lo, p_hi = HB["operating_pressure"]["value"]["low"], HB["operating_pressure"]["value"]["high"]
t_lo, t_hi = HB["operating_temperature"]["value"]["low"], HB["operating_temperature"]["value"]["high"]
val.add("s82-hb-plo", str(p_lo))
val.add("s82-hb-phi", str(p_hi))
val.add("s82-hb-tlo", str(t_lo))
val.add("s82-hb-thi", str(t_hi))
val.add("s82-hb-Tlo", fx(c2k(t_lo, 0), 0))                                     # 623
val.add("s82-hb-Thi", fx(c2k(t_hi, 0), 0))                                     # 773
P_CONV = 200                                                                   # bar, chosen typical
assert p_lo <= P_CONV <= p_hi
s_pc = val.add("s82-q-p", str(P_CONV))
s_pr = val.add("s82-q-pr", str(P_CONV))                                        # p/p0
fac = (P_CONV / 1.0) ** 2
m_f, e_f = mant_exp(fac, 3)                                                    # 4.00 x 10^4
val.add("s82-q-fac", m_f)
val.add("s82-q-fac-exp", str(e_f))
# condensed-phase reaction: equilibrium quotient changes by exp[-dV_r (p - p0)/RT]; a chosen round
# reaction volume of -10 cm3/mol at the same 200 bar and 298.15 K
DV_C = "10"                                                                    # cm3 mol-1, shrinks
val.add("s82-v-dV", DV_C)
fac_c = math.exp(F(DV_C) * 1e-6 * (P_CONV - 1.0) * 1e5 / (R * T0))
val.add("s82-v-f", sig(fac_c, 3))                                              # 1.08

# ---------------------------------------------------------------------------------------
# Common misconception: adding nitrogen to an ammonia mixture at constant T and p
# Q is proportional to n_NH3^2 n^2/(n_N2 n_H2^3), so adding dn of N2 multiplies Q by
# (1 + dn/n)^2/(1 + dn/n_N2)
# ---------------------------------------------------------------------------------------
MIX_A = ("0.60", "0.30", "0.10")        # y_N2, y_H2, y_NH3 (chosen)
MIX_B = ("0.20", "0.60", "0.20")        # chosen, nitrogen-poor
F_ADD = "0.010"                         # added nitrogen as a fraction of the total amount
for nm, mix in (("a", MIX_A), ("b", MIX_B)):
    assert abs(sum(F(v) for v in mix) - 1) < 1e-12
    val.add(f"s82-m{nm}-N2", mix[0])
    val.add(f"s82-m{nm}-H2", mix[1])
    val.add(f"s82-m{nm}-NH3", mix[2])
val.add("s82-m-f", F_ADD)
val.add("s82-m-fpct", sig(100 * F(F_ADD), 2))                                  # 1.0 percent
s_nfac = val.add("s82-m-nfac", sig(1 + F(F_ADD), 4))                           # n grows by 1.010


def q_ratio(nm, yN2):
    num = F(s_nfac) ** 2
    s_num = val.add(f"s82-m{nm}-num", sig(num, 5))                            # 1.0201
    den = 1 + F(F_ADD) / F(yN2)
    s_den = val.add(f"s82-m{nm}-den", sig(den, 5))
    r = F(s_num) / F(s_den)
    s_r = val.add(f"s82-m{nm}-r", sig(r, 5))
    return r, s_r


ra, s_ra = q_ratio("a", MIX_A[0])
rb, s_rb = q_ratio("b", MIX_B[0])
assert ra > 1 > rb
val.add("s82-ma-pct", sig(100 * (F(s_ra) - 1), 2))                             # rise, 0.34 percent
val.add("s82-mb-pct", sig(100 * (1 - F(s_rb)), 2))                             # fall, 2.8 percent

# ---------------------------------------------------------------------------------------
# Worked example: the sealed tube of N2O4 and NO2 in ice water and in boiling water
# ---------------------------------------------------------------------------------------
s_lnK1 = val.add("s82-w-lnK1", sig(-F(s_nG) * 1e3 / (F(s_R) * T0), 4))         # -1.908
s_HR = val.add("s82-w-HR", sig(F(s_nH) * 1e3 / F(s_R), 4))                     # 6869 K
s_HR_tex = val.add("s82-w-HR-tex", s_HR)                                      # 6869, under 10,000: no comma
s_inv0 = val.add("s82-w-inv0", fx(1e3 / T0, 4))                                # 3.3540 x 10^-3 K-1


def vh_step(prefix, theta_C):
    """K at T2 from ln K2 = ln K1 - (dH/R)(1/T2 - 1/T1), from the printed inputs."""
    T2 = c2k(theta_C, 0)
    val.add(prefix + "-C", str(theta_C))
    s_T2 = val.add(prefix + "-T", fx(T2, 0))
    d = 1 / F(s_T2) - 1 / T0
    m_d, e_d = mant_exp(d, 4)
    val.add(prefix + "-d", mag(m_d))
    val.add(prefix + "-d-exp", str(e_d))
    s_x = val.add(prefix + "-x", sig(-F(s_HR) * F(m_d) * 10 ** e_d, 4))       # ln(K2/K1)
    s_lnK = val.add(prefix + "-lnK", fx(F(s_lnK1) + F(s_x), 3))
    K2 = math.exp(F(s_lnK))
    s_K = val.add(prefix + "-K", sig(K2, 2))
    Ktab = math.exp(lnK_n_interp(F(s_T2)))
    s_Kt = val.add(prefix + "-Ktab", sig(Ktab, 2))
    val.add(prefix + "-pct", sig(abs(100 * (K2 / Ktab - 1)), 1))
    return K2, Ktab, s_K


Kc, Kc_tab, s_Kc = vh_step("s82-w0", 0)                                        # 273 K
Kh, Kh_tab, s_Kh = vh_step("s82-w1", 100)                                      # 373 K
# the ratio from the printed ln K values (editor, numbers flag N3): exp(2.716 + 4.031) = 851
_pv = dict(val.items)
val.add("s82-w-ratio", sig(math.exp(F(_pv["s82-w1-lnK"]) - F(_pv["s82-w0-lnK"])), 2))  # 850
assert Kc < K_n < Kh
# JANAF reaction enthalpy at the end rows (for the Kirchhoff clause)
dHn_T = {T: 2 * J_NO2[T]["dHf"] - J_N2O4[T]["dHf"] for T in TN}
val.add("s82-w-H250", fx(dHn_T[250.0], 1))
val.add("s82-w-H400", fx(dHn_T[400.0], 1))
val.add("s82-w-T250", fx(TN[0], 0))                                            # first JANAF row
val.add("s82-w-T400", fx(400.0, 0))
# Your turn: the temperature at which K = 1 (ln K = 0): 1/T = 1/T1 + ln K1/(dH/R)
inv_T1 = 1 / T0 + F(s_lnK1) / F(s_HR)
T_K1 = 1 / inv_T1
val.add("s82-w-T1", sig(T_K1, 3))                                              # 325 K
T_cross = F(s_nH) * 1e3 / F(s_nS)
val.add("s82-w-Tcross", sig(T_cross, 3))                                       # 325 K
assert sig(T_K1, 3) == sig(T_cross, 3)
val.add("s82-w-T1tab", sig(1 / (1 / 300.0 + (0 - lnK_n_tab[300.0])
                               / (lnK_n_tab[350.0] - lnK_n_tab[300.0]) * (1 / 350.0 - 1 / 300.0)), 3))

# ---------------------------------------------------------------------------------------
# Ammonia: K at 298.15 K (chapter rule, CODATA) and at 700 K (JANAF), the figure
# ---------------------------------------------------------------------------------------
dH_a = 2 * species("NH3", "dHf_298_g")                                         # -91.88
dS_a = 2 * species("NH3", "S_298_g") - species("N2", "S_298_g") - 3 * species("H2", "S_298_g")
s_aH = val.add("s82-a-H", fx(dH_a, 2))                                         # -91.88
s_aS = val.add("s82-a-S", fx(dS_a, 2))                                         # -198.11
s_aG = val.add("s82-a-G", fx(F(s_aH) - T0 * F(s_aS) / 1e3, 2))                 # -32.81
K_a = K_from_G(F(s_aG), T0)
m_a, e_a = mant_exp(K_a, 2)
val.add("s82-a-K", m_a)                                                        # 5.6
val.add("s82-a-K-exp", str(e_a))                                               # 5
J_NH3 = {r["T"]: r["dGf"] for r in species("NH3", "janaf_gibbs_table")}
JH_NH3 = {r["T"]: r["dHf"] for r in species("NH3", "janaf_table")}
TA = sorted(J_NH3)
lnK_a_tab = {T: -2 * J_NH3[T] * 1e3 / (R * T) for T in TA}
TR = 700.0
val.add("s82-a-TR", fx(TR, 0))
val.add("s82-a-Tmax", fx(TA[-1], 0))                                           # 1000 K, last row
s_aGR = val.add("s82-a-GR", fx(2 * J_NH3[TR], 2))                              # 54.38 kJ/mol
K_aR = K_from_G(F(s_aGR), TR)
m_aR, e_aR = mant_exp(K_aR, 2)
val.add("s82-a-KR", m_aR)                                                      # 8.8
val.add("s82-a-KR-exp", str(e_aR))                                             # -5
ratio_a = (F(m_a) * 10 ** e_a) / (F(m_aR) * 10 ** e_aR)
m_ra, e_ra = mant_exp(ratio_a, 1)
val.add("s82-a-drop", m_ra)                                                    # 6
val.add("s82-a-drop-exp", str(e_ra))                                           # 9
# the mole-fraction quotient at 700 K and 200 bar, from the printed K and factor
Ky = F(m_aR) * 10 ** e_aR * F(m_f) * 10 ** e_f
val.add("s82-a-Ky", sig(Ky, 2))                                                # 3.5
# the straight line of Figure: through the JANAF 298.15 K point with JANAF dH_r(298.15 K)
dH_a_J = 2 * JH_NH3[T0]                                                        # -91.796
slope_a = -dH_a_J * 1e3 / R                                                    # K, +11041
s_aHJ = val.add("s82-a-HJ", fx(dH_a_J, 1))                                     # -91.8
slope_a_pr = -F(s_aHJ) * 1e3 / F(s_R)                                          # from printed values
assert abs(slope_a_pr / slope_a - 1) < 2e-3
# three figures, as the printed -91.8 kJ/mol supports (editor, numbers flag N4): 1.10 x 10^4 K
m_sl, e_sl = mant_exp(slope_a_pr, 3)
val.add("s82-a-slope", m_sl)
val.add("s82-a-slope-exp", str(e_sl))


def lnK_line(T):
    """Integrated van 't Hoff equation through the JANAF 298.15 K point, constant dH_r."""
    return lnK_a_tab[T0] + slope_a * (1 / T - 1 / T0)


# fractional change of K per kelvin, dH_r/(R T^2), in percent, from printed enthalpies
s_aHR = fx(2 * JH_NH3[TR], 1)                                                  # -105.2 at 700 K
val.add("s82-t-n298", sig(100 * F(s_nH) * 1e3 / (F(s_R) * T0 ** 2), 2))      # +7.7
val.add("s82-t-a298", sig(100 * -F(s_aHJ) * 1e3 / (F(s_R) * T0 ** 2), 2))    # 12 (falls)
val.add("s82-t-a700", sig(100 * -F(s_aHR) * 1e3 / (F(s_R) * TR ** 2), 2))    # 2.6 (falls)
val.add("s82-t-ndbl", sig(math.log(2) / (F(s_nH) * 1e3 / (F(s_R) * T0 ** 2)), 2))   # 9.0 K
# intercept of ln K against 1/T at 1/T = 0 with constant dH and dS: dS_r/R
val.add("s82-a-SR", sig(F(s_aS) / F(s_R), 3))                                  # -23.8
over = math.exp(lnK_line(TR) - lnK_a_tab[TR])
val.add("s82-a-over", sig(over, 2))                                            # line too high by 3.6
val.add("s82-a-HR", fx(2 * JH_NH3[TR], 1))                                     # -105.2 kJ/mol at 700 K
# Section 5.3's tabulated dG_r at 700 K (recomputed, not read from its key): 54.4 kJ/mol

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XLIM = (0.9, 3.5)
YLIM = (-17, 15)
XS = 1000.0                                                                    # scale of the 1/T axis, 1000 K/T
val.add("s82-fig-xs", fx(XS, 0))
xa = np.array([XS / T for T in TA])
ya = np.array([lnK_a_tab[T] for T in TA])
fig, ax = plt.subplots(figsize=(3.25, 2.75))
xl = np.linspace(XLIM[0], XLIM[1], 50)
yl = lnK_a_tab[T0] + slope_a * (xl / XS - 1 / T0)
ax.plot(xl, yl, color=BLUE, lw=1.2, ls=(0, (5, 2)), zorder=2)
ax.plot(xa, ya, "o", ms=3.4, color=GARNET, mew=0, zorder=3)
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)), zorder=1)
xr = XS / TR
ax.axvline(xr, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
ax.text(xr + 0.05, 11.5, f"converter,\n{fx(TR, 0)} K", fontsize=8, ha="left", va="center")
ax.text(1.74, -9.4, "tabulated", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(2.35, 1.8, "constant $\\Delta_\\mathrm{r}H$°", color=BLUE, fontsize=8, ha="left",
        va="center")
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xlabel(f"Inverse temperature, {fx(XS, 0)} K/$T$")
ax.set_ylabel("Equilibrium constant, ln $K$")
top = ax.secondary_xaxis("top", functions=(lambda x: x, lambda x: x))
TT = [300, 400, 500, 700, 1000]
top.set_xticks([XS / T for T in TT])
top.set_xticklabels([str(T) for T in TT])
top.set_xlabel("Temperature, $T$/K")
top.tick_params(direction="in", color=SLATE, labelcolor=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch08_02_ammonia." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch08_02_ammonia.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", f"{fx(XS, 0)} K/T", "Standard reaction Gibbs energy/(kJ mol-1), tabulated",
                "ln K, tabulated", "ln K, line with constant reaction enthalpy"])
    for T in TA:
        w.writerow([fx(T, 2), fx(XS / T, 4), fx(2 * J_NH3[T], 3), fx(lnK_a_tab[T], 3),
                    fx(lnK_line(T), 3)])
val.add("s82-fig-alt", (
    "Graph of ln of the equilibrium constant K of the ammonia synthesis against 1/T: nearly a "
    "straight line, falling as the temperature rises."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
y298, y700, y1000 = lnK_a_tab[T0], lnK_a_tab[TR], lnK_a_tab[TA[-1]]
# where ln K = 0 on the tabulated points, interpolated linearly in 1/T (long description)
for T1, T2 in zip(TA[:-1], TA[1:]):
    if lnK_a_tab[T1] > 0 > lnK_a_tab[T2]:
        x = lnK_a_tab[T1] / (lnK_a_tab[T1] - lnK_a_tab[T2])
        T_zero = 1 / (1 / T1 + x * (1 / T2 - 1 / T1))
s_Tzero = val.add("s82-a-Tzero", sig(T_zero, 3))                               # 455 K, text and long description
WORDS = {7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve"}
s_TT = ", ".join(str(T) for T in TT[:-1]) + f" and {TT[-1]}"
s_T0k, s_TRk, s_Tmk = fx(T0, 2), fx(TR, 0), fx(TA[-1], 0)
val.add("s82-fig-long", (
    f"The horizontal axis is the inverse temperature, {fx(XS, 0)} kelvin divided by T, from {XLIM[0]} to "
    f"{XLIM[1]}; a second scale along the top gives the temperature itself, {s_TT} "
    f"kelvin. The vertical axis is the natural logarithm of the equilibrium constant K of "
    f"N2 + 3 H2 to 2 NH3, from {um(str(YLIM[0]))} to {YLIM[1]}. {WORDS[len(TA)]} tabulated points "
    f"rise from {um(fx(y1000, 1))} at {s_Tmk} kelvin (left) through {um(fx(y700, 1))} at {s_TRk} "
    f"kelvin, where a dotted vertical line marks the converter temperature, to {fx(y298, 1)} at "
    f"{s_T0k} kelvin (right); ln K passes through zero near {s_Tzero} kelvin. A dashed "
    f"straight line, computed with the constant reaction enthalpy at {s_T0k} kelvin, passes "
    f"through the {s_T0k} kelvin point and runs above the points at high temperature, reaching "
    f"{um(fx(lnK_line(TA[-1]), 1))} at {s_Tmk} kelvin."))

# ---------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------
# E1: N2O4 partial pressure tripled at constant V and T: Q/K = 1/3
# (the exercise says "triple" and E2 says "twice" in words, style flag St16; the keys stay
# for the solutions' arithmetic and must stay 3 and 2)
val.add("s82-e1-fac", "3")
s_e1ln = val.add("s82-e1-ln", sig(math.log(1 / 3), 4))                         # -1.099
val.add("s82-e1-G", sig(F(s_RT0) * F(s_e1ln), 3))                              # -2.72

# E2: compression by a factor of two; Delta nu_g of three reactions
val.add("s82-e2-fac", "2")
for k, dnu in (("a", -1), ("b", 0), ("c", 1)):
    val.add(f"s82-e2-{k}-dnu", str(abs(dnu)))       # the text writes the sign
    val.add(f"s82-e2-{k}-f", {-1: "2", 0: "1", 1: "0.5"}[dnu])

# E3: argon at constant total pressure raises the total amount by 10 percent
s_e3f = val.add("s82-e3-f", "0.10")
val.add("s82-e3-fpct", "10")
s_e3fac = val.add("s82-e3-Q", sig((1 + F(s_e3f)) ** 2, 3))                     # 1.21

# E4: water-gas shift CO + H2O <=> CO2 + H2, JANAF K at 600 K and 800 K
J_CO = {r["T"]: r for r in species("CO", "janaf_gibbs_table")}
J_CO2 = {r["T"]: r for r in species("CO2", "janaf_gibbs_table")}
J_H2O = {r["T"]: r["dGf"] for r in species("H2O", "janaf_gibbs_table_gas")}
JH_H2O = {r["T"]: r["dHf"] for r in species("H2O", "janaf_table_gas")}


def K_wgs(T):
    dG = J_CO2[T]["dGf"] - J_CO[T]["dGf"] - J_H2O[T]
    return math.exp(-dG * 1e3 / (R * T))


E4_T1, E4_T2 = 600.0, 800.0
val.add("s82-e4-T1", "600")
val.add("s82-e4-T2", "800")
s_e4K1 = val.add("s82-e4-K1", sig(K_wgs(E4_T1), 3))                            # 28.4
s_e4K2 = val.add("s82-e4-K2", sig(K_wgs(E4_T2), 3))                            # 4.23
s_e4ln = val.add("s82-e4-ln", sig(math.log(F(s_e4K2) / F(s_e4K1)), 4))         # -1.904
d4 = 1 / E4_T2 - 1 / E4_T1
m_d4, e_d4 = mant_exp(d4, 4)
val.add("s82-e4-d", mag(m_d4))                                                 # 4.167 (negative)
val.add("s82-e4-d-exp", str(e_d4))
slope4 = F(s_e4ln) / (F(m_d4) * 10 ** e_d4)
s_e4sl = val.add("s82-e4-slope", sig(slope4, 4))                                # 4569, under 10,000
s_e4sl_plain = sig(slope4, 4)
s_e4H = val.add("s82-e4-H", sig(-F(s_R) * F(s_e4sl_plain) / 1e3, 3))           # -38.0 kJ/mol
dH_wgs_700 = J_CO2[700.0]["dHf"] - J_CO[700.0]["dHf"] - JH_H2O[700.0]
val.add("s82-e4-H700", fx(dH_wgs_700, 1))                                      # tabulated at 700 K
val.add("s82-e4-H700T", "700")

# E5: vaporization of water, H2O(l) <=> H2O(g), K = p*/p0; CODATA at 298.15 K
dH_v = species("H2O", "dHf_298_g") - species("H2O", "dHf_298_l")
dS_v = species("H2O", "S_298_g") - species("H2O", "S_298_l")
s_vH = val.add("s82-e5-H", fx(dH_v, 2))                                        # 44.00
s_vS = val.add("s82-e5-S", fx(dS_v, 2))                                        # 118.89
s_vTS = val.add("s82-e5-TS", fx(T0 * F(s_vS) / 1e3, 2))
s_vG = val.add("s82-e5-G", fx(F(s_vH) - F(s_vTS), 2))                          # 8.56
K_v = K_from_G(F(s_vG), T0)
s_vK = val.add("s82-e5-K", sig(K_v, 3))                                        # 0.0317
SAT = species("H2O", "saturation_enthalpies")
row298 = [r for r in SAT if abs(r["T"] - T0) < 1e-9][0]
val.add("s82-e5-pmeas", sig(row298["p"], 3))                                   # 0.0317 bar
s_vT = val.add("s82-e5-Tb", sig(F(s_vH) * 1e3 / F(s_vS), 4))                   # 370.1 K
# (b) by the integrated van 't Hoff equation with K(T2) = 1 (editor, pedagogy flag P7):
# 1/T2 = 1/T1 + (R/dH) ln K(T1), from the printed values
s_v_lnK1 = val.add("s82-e5-lnK1", sig(-F(s_vG) * 1e3 / (F(s_R) * T0), 4))     # -3.449
m_vrh, e_vrh = mant_exp(F(s_R) / (F(s_vH) * 1e3), 4)
val.add("s82-e5-RH", m_vrh)                                                    # 1.890
val.add("s82-e5-RH-exp", str(e_vrh))                                           # -4
m_vpr, e_vpr = mant_exp(F(m_vrh) * 10 ** e_vrh * F(s_v_lnK1), 4)
val.add("s82-e5-prod", mag(m_vpr))                                             # 6.519 (negative)
val.add("s82-e5-prod-exp", str(e_vpr))                                         # -4
m_vi1, e_vi1 = mant_exp(1 / T0, 5)
val.add("s82-e5-inv1", m_vi1)                                                  # 3.3540
val.add("s82-e5-inv1-exp", str(e_vi1))
inv_vT2 = F(m_vi1) * 10 ** e_vi1 - F(m_vpr.lstrip("-")) * 10 ** e_vpr
m_vi2, e_vi2 = mant_exp(inv_vT2, 4)
val.add("s82-e5-inv2", m_vi2)                                                  # 2.702
val.add("s82-e5-inv2-exp", str(e_vi2))
s_vTvh = val.add("s82-e5-Tvh", sig(1 / (F(m_vi2) * 10 ** e_vi2), 4))           # 370.1 K
assert abs(F(s_vTvh) - F(s_vT)) <= 0.2, (s_vTvh, s_vT)
VPC = [(r["T"], r["p"]) for r in species("H2O", "vapor_pressure_curve")]


def T_at_p(p_bar):
    for (T1, p1), (T2, p2) in zip(VPC[:-1], VPC[1:]):
        if p1 <= p_bar <= p2:
            x = (math.log(p_bar) - math.log(p1)) / (math.log(p2) - math.log(p1))
            return 1 / (1 / T1 + x * (1 / T2 - 1 / T1))
    raise ValueError(p_bar)


T_b1 = T_at_p(PSTD / 1e5)
s_vTm = val.add("s82-e5-Tbmeas", fx(T_b1, 1))                                  # 372.8 K
val.add("s82-e5-dT", fx(F(s_vTm) - F(s_vT), 1))

# ---------------------------------------------------------------------------------------
# Problems
# ---------------------------------------------------------------------------------------
# P2: the lime kiln, CaCO3(s) <=> CaO(s) + CO2(g), K = p_CO2/p0; CODATA as Section 5.1
dH_l = (species("CaO", "dHf_298_s") + species("CO2", "dHf_298_g")
        - species("CaCO3", "dHf_298_s"))                                       # 178.97
dS_l = species("CaO", "S_298_s") + species("CO2", "S_298_g") - species("CaCO3", "S_298_s")
s_lH = val.add("s82-p2-H", fx(dH_l, 1))                                        # 179.0, as 5.1
s_lS = val.add("s82-p2-S", fx(dS_l, 1))                                        # 160.2
s_lT1 = val.add("s82-p2-T1", sig(F(s_lH) * 1e3 / F(s_lS), 4))                  # 1117 K
y_co2 = MAT["dry_air"]["co2_mole_fraction_2025"]["value"] * 1e-6
val.add("s82-p2-ppm", fx(MAT["dry_air"]["co2_mole_fraction_2025"]["value"], 2))   # 425.62
s_atm = val.add("s82-p2-patm", "1.01325")
assert abs(ATM / 1e5 - 1.01325) < 1e-12
pco2 = y_co2 * F(s_atm)
m_pc, e_pc = mant_exp(pco2, 3)
val.add("s82-p2-pco2", m_pc)                                                   # 4.31
val.add("s82-p2-pco2-exp", str(e_pc))                                          # -4
s_lnK2 = val.add("s82-p2-lnK", sig(math.log(F(m_pc) * 10 ** e_pc), 4))         # -7.749
s_inv1 = 1 / F(s_lT1)
m_i1, e_i1 = mant_exp(s_inv1, 4)
val.add("s82-p2-inv1", m_i1)                                                   # 8.953
val.add("s82-p2-inv1-exp", str(e_i1))                                          # -4
rh = F(s_R) / (F(s_lH) * 1e3)
m_rh, e_rh = mant_exp(rh, 4)
val.add("s82-p2-RH", m_rh)                                                     # 4.645
val.add("s82-p2-RH-exp", str(e_rh))                                            # -5
prod = F(m_rh) * 10 ** e_rh * F(s_lnK2)
m_pr, e_pr = mant_exp(prod, 4)
val.add("s82-p2-prod", mag(m_pr))                                              # 3.599 (negative)
val.add("s82-p2-prod-exp", str(e_pr))                                          # -4
inv2 = F(m_i1) * 10 ** e_i1 - F(m_pr) * 10 ** e_pr
m_i2, e_i2 = mant_exp(inv2, 4)
assert e_i2 == -3
val.add("s82-p2-inv2", m_i2)                                                   # 1.255
val.add("s82-p2-inv2-exp", str(e_i2))
T2_l = 1 / (F(m_i2) * 10 ** e_i2)
s_lT2 = val.add("s82-p2-T2", sig(T2_l, 3))                                     # 797 K
val.add("s82-p2-dT", sig(F(s_lT1) - F(s_lT2), 2))                              # 320 K
val.add("s82-p2-lnK-tex", mag(s_lnK2))

# P3: N2O4 dissociation (Delta nu_g = +1): heating by 10 K against halving the pressure
s_p3T2 = val.add("s82-p3-T2", "308.15")
val.add("s82-p3-dT", "10")
d3 = 1 / F(s_p3T2) - 1 / T0
m_d3, e_d3 = mant_exp(d3, 4)
val.add("s82-p3-d", mag(m_d3))                                                 # 1.088 (negative)
val.add("s82-p3-d-exp", str(e_d3))
s_p3x = val.add("s82-p3-x", sig(-F(s_HR) * F(m_d3) * 10 ** e_d3, 4))           # +0.7475
s_p3f = val.add("s82-p3-fT", sig(math.exp(F(s_p3x)), 3))                       # 2.11
val.add("s82-p3-fp", "2")

# ---------------------------------------------------------------------------------------
# values are pasted into TeX: no special characters (thousands separators written as {,})
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), "duplicate key"
val.write()

print("N2O4: dH %.3f dS %.3f dG %s K %.4f" % (dH_n, dS_n, s_nG, K_n))
print("  273 K: K %.4f tab %.4f; 373 K: K %.3f tab %.3f; K=1 at %.2f (tab %.2f)" % (
    Kc, Kc_tab, Kh, Kh_tab, T_K1, 1 / (1 / 300.0)))
print("NH3: dG %s K %.4g; 700 K K %.4g; ratio %.3g; Ky %.3g; line over by %.3g; T(lnK=0) %.1f" % (
    s_aG, K_a, K_aR, ratio_a, Ky, over, T_zero))
print("WGS: K600 %.4g K800 %.4g slope %.1f dH700 %.2f" % (K_wgs(600.0), K_wgs(800.0), slope4,
                                                          dH_wgs_700))
print("water: K %.5f p298 %.5f; Tb %.2f meas %.2f" % (K_v, row298["p"], F(s_vT), T_b1))
print("lime: T1 %.1f, T2 %.1f; pco2 %.4g bar" % (F(s_lT1), T2_l, pco2))
print("misconception: ra %.5f rb %.5f" % (ra, rb))
for k, v in val.items:
    print("  ", k, "=", v[:80])
