"""Section 25.4 Mean energy and heat capacity: every number, the two figures and their data.

Writes compute/out/ch25_04.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch25_04_n2.{pdf,svg,csv} and
figures/ch25_04_hydrogen.{pdf,svg,csv}.

Registry values used (registry/data.json):
- constants h, c, k_B, N_A; R = k_B N_A (exact).
- species.N2.diatomic_constants_X_huber_herzberg (omega_e, B_e), species.N2.janaf_table_to_6000K
  (Cp, ideal gas, 0-6000 K), species.N2.saturation_enthalpies (normal boiling point),
  species.N2.cv_298K_1bar.
- species.H2.diatomic_constants_X_huber_herzberg (B_e, alpha_e), species.H2.cp_low_pressure_normal_webbook,
  species.H2.cp_low_pressure_para_webbook, species.H2.saturation_enthalpies (normal boiling point),
  species.H2.ortho_para_equilibrium_wsb1948 (a check of the model only, never printed).
- species.CO2.vibrational_frequencies_cccbdb (fundamentals), species.CO2.cp_298K_1bar, cv_298K_1bar.
- species.Ar.cv_298K_1bar; species.H2O.vibrational_frequencies_cccbdb, species.H2O.janaf_table_gas.
- species.Cl.energy_levels_asd (fine-structure doublet), species.Cl.janaf_table_gas.
- species.I2.diatomic_constants_X_huber_herzberg, species.I2.janaf_table_gas_to_6000K.
- materials.flat_flame_ch4_air.cars_temperatures_dlr (flame 22, a measured flame temperature).
- history.dennison-hydrogen-1927, history.thermochemical-tables-from-spectra (no numbers).

Chapter convention: Theta_V = h c omega_e / k_B from the harmonic wavenumber and Theta_R = h c B_e / k_B
from the equilibrium rotational constant (harmonic oscillator, rigid rotor). For CO2 and H2O the
registry's fundamentals are used (packet section 2). Hydrogen is the one exception: its rotational
constant changes strongly with vibration (alpha_e is 5% of B_e), so the hydrogen curves use the
rotational constant of the lowest vibrational level, B_0 = B_e - alpha_e/2, still as a rigid rotor; the
text says so (writer note).

Registry numbers check (work/ch25/flags_registry.json) and how this script handles it:
- N7 (the WebBook low-pressure Cp of normal and para hydrogen are computed from the same kind of model,
  not measured): they are plotted in Figure 2 as small open markers labeled "tabulated (computed)", the
  caption says that they come from an equation of state whose ideal-gas part is computed from the
  levels, and the text never presents them as a test of the curves. Nothing is digitized.
- N1-N6, N8-N10 concern other sections; nothing to do here.
- Printed results that follow from printed inputs are computed here from those rounded inputs.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

h, c, kB, NA = (const(k) for k in ("h", "c", "k_B", "N_A"))
R = gas_constant()
C2 = h * c * 100.0 / kB                 # K per cm-1 (second radiation constant, h c / k_B)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C", "#2C2A29", "#565554"
GOLD, GOLDB, GOLDC = "#CEB888", "#E7DCC4", "#F3EDE1"
BOOKOUT = os.path.join(ROOT, "..", "..", "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOKOUT = os.path.join(ROOT, "compute", "out")

val = Values("ch25_04")


def ceil1(x):
    """A positive bound rounded up to one significant figure, as a plain string (0.63 -> 0.7)."""
    e = int(math.floor(math.log10(x)))
    m = math.ceil(round(x / 10 ** e, 9))
    if m == 10:
        m, e = 1, e + 1
    return sig(m * 10.0 ** e, 1)


def dec(x, d):
    """x rounded half-up to d decimals, as a plain string."""
    q = Decimal(1).scaleb(-d) if d > 0 else Decimal(1)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def sci(x, n=3):
    """(mantissa, exponent) strings of x to n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), str(e)


def book_val(name, key):
    """A value printed by an earlier chapter (book/compute/out/<name>.tex)."""
    with open(os.path.join(BOOKOUT, name + ".tex"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("\\opchemsetval{%s}" % key):
                return line.split("}{", 1)[1].rsplit("}", 1)[0]
    raise KeyError(key)


def ein(x):
    """Heat capacity of one harmonic oscillator over k_B (per mole over R): x^2 e^x/(e^x - 1)^2."""
    if x > 300:
        return 0.0
    em = math.exp(-x)
    return x * x * em / (1.0 - em) ** 2


def two_level(x, r):
    """Two-level heat capacity over k_B, with r = g0/g1: r x^2 e^x / (r e^x + 1)^2."""
    return r * x * x * math.exp(x) / (r * math.exp(x) + 1.0) ** 2


def solve(f, a, b, tol=1e-12):
    """Root of f between a and b by bisection."""
    fa = f(a)
    for _ in range(200):
        m = 0.5 * (a + b)
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
        if b - a < tol:
            break
    return 0.5 * (a + b)


def argmax(f, a, b):
    """Maximum of a smooth one-peaked f between a and b (grid search, refined four times)."""
    for _ in range(5):
        xs = np.linspace(a, b, 2001)
        ys = [f(x) for x in xs]
        k = int(np.argmax(ys))
        a, b = xs[max(k - 2, 0)], xs[min(k + 2, len(xs) - 1)]
    return 0.5 * (a + b)


def rot_moments(T, theta, Js, w=1.0):
    """Sums over rotational levels J (energies J(J+1) k_B theta): q, <e>/kT, <e^2>/(kT)^2 (unnormalized)."""
    J = np.array(list(Js), float)
    e = J * (J + 1) * theta / T
    g = w * (2 * J + 1) * np.exp(-e)
    return g.sum(), (g * e).sum(), (g * e * e).sum()


def c_rot(T, theta, Js):
    """Rotational heat capacity over k_B of one fixed set of levels: <e^2> - <e>^2 in units of kT."""
    q, a, b = rot_moments(T, theta, Js)
    return b / q - (a / q) ** 2


EVEN, ODD, ALLJ = range(0, 60, 2), range(1, 60, 2), range(0, 400)

val.add("s254-R", sig(R, 4))                       # 8.314
R4 = float(sig(R, 4))
val.add("s254-c2", sig(C2, 4))                     # 1.439 K cm

# =========================================================================================
# Nitrogen: characteristic temperatures, boiling point, tabulated heat capacities
# =========================================================================================
n2 = species("N2", "diatomic_constants_X_huber_herzberg")
TH_V = C2 * n2["omega_e"]                          # 3393 K
TH_R = C2 * n2["B_e"]                              # 2.875 K
val.add("s254-n2-we", f"{n2['omega_e']:.2f}")
val.add("s254-n2-Be", f"{n2['B_e']:.4f}")
val.add("s254-n2-thV", sig(TH_V, 4))
val.add("s254-n2-thR", sig(TH_R, 4))
thV4, thR4 = float(sig(TH_V, 4)), float(sig(TH_R, 4))
TB_N2 = species("N2", "saturation_enthalpies")[0]["T"]
val.add("s254-n2-Tb", dec(TB_N2, 2))               # 77.35 K
assert dec(TB_N2, 2) == book_val("ch04_02", "s42-tr-n2-Tb")       # as Sections 3.1, 4.2 print
TB_N2p = float(dec(TB_N2, 2))
JAN = {r["T"]: r["Cp"] for r in species("N2", "janaf_table_to_6000K") if r["T"] > 0}
assert sig(JAN[298.15], 4) == book_val("ch02_03", "s23-cp-n2")   # 29.12, as Section 2.3 prints

T0, T_HI = 298.15, 2000.0
val.add("s254-T0", "298.15")
val.add("s254-Thi", "2000")

# version 2 (D24, 298.15 K only where the standard temperature is meant): the equipartition text and
# its Quick example use room temperature, 298 K
T_RM = 298.0
val.add("s254-Troom", "298")
# ---- Equipartition fails for vibration at room temperature (text) ----------------------------
x0 = TH_V / T_RM
frac = x0 / math.expm1(x0)                         # <e>_V / kT
m_, e_ = sci(frac, 2)
val.add("s254-eqv-x", sig(x0, 4))                  # 11.38
val.add("s254-eqv-frac-m", m_)
val.add("s254-eqv-frac-e", e_)

# ---- Quick example: rotation of N2 at room temperature ------------------------------------------
ratio_rot = T_RM / TH_R
val.add("s254-qe-ratio", sig(ratio_rot, 4))        # 103.7
assert sig(T_RM / thR4, 4) == sig(ratio_rot, 4)    # the same from the printed 2.875 K
crot_n2 = c_rot(T_RM, TH_R, ALLJ)
assert abs(crot_n2 - 1) < 1e-4
val.add("s254-qe-cvrot", sig(R, 4))

# ---- Misconception: the range over which the vibrational share rises -------------------------
x10 = solve(lambda x: ein(x) - 0.1, 1.0, 20.0)
x90 = solve(lambda x: ein(x) - 0.9, 0.05, 5.0)
val.add("s254-mc-f10", sig(1 / x10, 2))            # 0.17
val.add("s254-mc-f90", sig(1 / x90, 2))            # 0.88
val.add("s254-mc-T10", sig(TH_V / x10, 3))         # 581 K
val.add("s254-mc-T90", sig(TH_V / x90, 4))         # 3002 K
val.add("s254-mc-ratio", sig(x10 / x90, 2))        # about 5

# ---- Worked example: N2 at 298.15 K and 2000 K, motion by motion ------------------------------
def wex(T, tag, n_x):
    x = float(sig(thV4 / T, n_x))
    ex = math.exp(x)
    cv_vib = x * x * ex / (ex - 1) ** 2
    val.add(f"s254-ex-{tag}-x", sig(x, n_x))
    return x, ex, cv_vib


x_a, ex_a, cvv_a = wex(T0, "a", 4)
# at large x the 1 in e^x - 1 hardly matters: print e^-x and x^2 e^-x
m_, e_ = sci(math.exp(-x_a), 3)
val.add("s254-ex-a-emx-m", m_)
val.add("s254-ex-a-emx-e", e_)
val.add("s254-ex-a-x2", sig(x_a * x_a, 4))
cvv_a_pr = float(sig(cvv_a, 3))
val.add("s254-ex-a-vib", sig(cvv_a, 3))            # 0.00148
sum_a = 1.5 + 1.0 + cvv_a_pr
val.add("s254-ex-a-sum", dec(sum_a, 4))            # 2.5015
cv_a = sum_a * R4
val.add("s254-ex-a-cv", sig(cv_a, 4))              # 20.80
cp_a = float(sig(JAN[T0], 4))                      # 29.12, as Section 2.3 prints it
val.add("s254-ex-a-cp", sig(JAN[T0], 4))
tab_a = cp_a - R4
val.add("s254-ex-a-tab", dec(tab_a, 2))            # 20.81
val.add("s254-ex-a-tabR", sig(tab_a / R4, 4))      # 2.503
# agreement from the two printed molar values, 20.80 against 20.81
dev_a = 100 * (1 - float(sig(cv_a, 4)) / float(dec(tab_a, 2)))
val.add("s254-ex-a-dev", sig(dev_a, 1))            # 0.05
# the same with the table's five figures and the full R
assert sig(100 * (1 - sum_a * R / (JAN[T0] - R)), 1) == sig(dev_a, 1)
assert sig((JAN[T0] - R) / R, 4) == sig(tab_a / R4, 4)

x_b, ex_b, cvv_b = wex(T_HI, "b", 4)
val.add("s254-ex-b-ex", sig(ex_b, 4))              # 5.457
val.add("s254-ex-b-x2", sig(x_b * x_b, 4))
val.add("s254-ex-b-em1", sig(ex_b - 1, 4))
num_b, den_b = float(sig(x_b * x_b, 4)) * float(sig(ex_b, 4)), float(sig(ex_b - 1, 4)) ** 2
val.add("s254-ex-b-num", sig(num_b, 4))
val.add("s254-ex-b-den", sig(den_b, 4))
vib_b = float(sig(num_b, 4)) / float(sig(den_b, 4))
val.add("s254-ex-b-vib", sig(vib_b, 3))            # 0.791
vib_b3 = float(sig(vib_b, 3))
sum_b = 1.5 + 1.0 + vib_b3
val.add("s254-ex-b-sum", dec(sum_b, 3))            # 3.291
cv_b = sum_b * R4
val.add("s254-ex-b-cv", sig(cv_b, 4))              # 27.36
cp_b = float(sig(JAN[T_HI], 4))                    # 35.97
val.add("s254-ex-b-cp", sig(JAN[T_HI], 4))
tab_b = cp_b - R4
val.add("s254-ex-b-tab", dec(tab_b, 2))            # 27.66
val.add("s254-ex-b-tabR", sig(tab_b / R4, 4))      # 3.326
assert sig((JAN[T_HI] - R) / R, 4) == sig(tab_b / R4, 4)
dev_b = 100 * (1 - sum_b / float(sig(tab_b / R4, 4)))
val.add("s254-ex-b-dev", sig(dev_b, 2))            # 1.1
val.add("s254-ex-b-short", dec(3.5 - sum_b, 3))    # 0.209 below 7/2
val.add("s254-ex-b-pct", sig(100 * vib_b3, 2))     # 79 percent of the classical share
assert abs(cvv_b - vib_b) < 2e-3

# ---- Your turn: the bend of CO2 at 298.15 K and the heat-capacity ratio -----------------------
co2 = {m["mode"]: m["fundamental"] for m in species("CO2", "vibrational_frequencies_cccbdb")}
nu_bend, nu_s, nu_a = co2[3], co2[1], co2[2]
val.add("s254-yt-nub", f"{nu_bend}")
th_bend = C2 * nu_bend
val.add("s254-yt-thb", sig(th_bend, 4))            # 959.7 K
x_bend = float(sig(th_bend, 4)) / T0
assert sig(x_bend, 3) == book_val("ch22_05", "s225-bend-x")      # 3.22, as Section 22.5 prints
val.add("s254-yt-x", sig(x_bend, 4))
val.add("s254-yt-x3", sig(x_bend, 3))              # 3.22, as Section 22.5 prints
bend2 = 2 * ein(float(sig(x_bend, 4)))
val.add("s254-yt-bend", sig(bend2, 3))             # 0.899 (both bends)
str_sum = ein(C2 * nu_s / T0) + ein(C2 * nu_a / T0)
val.add("s254-yt-str", sig(str_sum, 2))            # 0.068
cvR_co2 = 2.5 + float(sig(bend2, 3)) + float(sig(str_sum, 2))
val.add("s254-yt-cvR", dec(cvR_co2, 3))            # 3.467
g_co2 = (cvR_co2 + 1) / cvR_co2
# version 2 (PC-031, D24): the ratio with a guard digit (1.2884), and its distance from the table's
# ratio from the unrounded values: 0.4%, not the 0.5% of the rounded 1.288
val.add("s254-yt-g", dec(g_co2, 4))                # 1.2884
cp_co2, cv_co2 = species("CO2", "cp_298K_1bar"), species("CO2", "cv_298K_1bar")
g_tab = cp_co2 / cv_co2
assert f"{g_tab:.3f}" == book_val("ch02_04", "s24-tab-co2-g")     # 1.294, Table 2.2
val.add("s254-yt-gtab", f"{g_tab:.3f}")
val.add("s254-yt-gdev", sig(100 * (1 - g_co2 / g_tab), 1))       # 0.4 percent
assert sig(100 * (1 - float(dec(g_co2, 4)) / float(f"{g_tab:.3f}")), 1) == sig(100 * (1 - g_co2 / g_tab), 1)
val.add("s254-yt-cpcvR", dec((cp_co2 - cv_co2) / R, 3))          # Cp - Cv of the real gas over R

# ---- In practice: the room-temperature agreement in one number -------------------------------
val.add("s254-ip-dev", sig(dev_a, 1))

# =========================================================================================
# The two-level (Schottky) heat capacity of the chlorine atom
# =========================================================================================
lev = species("Cl", "energy_levels_asd")
nu_cl = lev[1]["level"]
th_cl = C2 * nu_cl
val.add("s254-cl-nu", f"{nu_cl:.2f}")              # 882.35 cm-1, as Section 25.2 prints it
val.add("s254-cl-th", dec(th_cl, 1))               # 1269.5 K
assert dec(C2 * float(f"{nu_cl:.2f}"), 1) == dec(th_cl, 1)       # follows from the printed 882.35
R_G = 4 / 2                                        # g0/g1
x_pk = argmax(lambda x: two_level(x, R_G), 0.5, 8.0)
T_pk = th_cl / x_pk
C_pk = two_level(x_pk, R_G)
val.add("s254-cl-xpk", sig(x_pk, 3))               # 2.23
val.add("s254-cl-Tpk", sig(T_pk, 2))               # 570 K
val.add("s254-cl-Cpk", sig(C_pk, 2))               # 0.24
val.add("s254-cl-CpkJ", sig(C_pk * R, 2))          # 2.0 J K-1 mol-1
e_lim = th_cl / 3                                  # high-temperature mean energy over k_B (g1/(g0+g1))
val.add("s254-cl-elimK", sig(e_lim, 3))            # 423 K
val.add("s254-cl-elim", sig(R * e_lim / 1000, 3))  # 3.52 kJ mol-1
cl_j = {r["T"]: r["Cp"] for r in species("Cl", "janaf_table_gas") if r["T"] > 0}
f_up = math.exp(-x_pk) / (R_G + math.exp(-x_pk))  # fraction of atoms in the upper level at the peak
val.add("s254-cl-pkfrac", sig(100 * f_up, 2))      # 5.1 percent
val.add("s254-cl-pkE", sig(100 * 3 * f_up, 2))     # 15 percent of the ceiling
c_cl298 = two_level(th_cl / T0, R_G)
val.add("s254-cl-C298", sig(c_cl298, 2))           # 0.13
val.add("s254-cl-pct298", sig(100 * c_cl298 / (2.5 + c_cl298), 1))   # 5 percent of C_p,m
val.add("s254-cl-jT", "600")
val.add("s254-cl-jcp", f"{cl_j[600.0]:.3f}")       # tabulated Cp of Cl(g) at 600 K
val.add("s254-cl-jex", sig(cl_j[600.0] - 2.5 * R, 2))            # excess over 5/2 R
assert abs((cl_j[600.0] / R - 2.5) - two_level(th_cl / 600.0, R_G)) < 1e-3

# =========================================================================================
# Hydrogen: para, ortho, the frozen 3:1 mixture and the equilibrium mixture (rigid rotor, B_0)
# =========================================================================================
h2 = species("H2", "diatomic_constants_X_huber_herzberg")
B0 = h2["B_e"] - h2["alpha_e"] / 2
TH_H = C2 * B0                                     # 85.35 K
val.add("s254-h2-B0", f"{B0:.2f}")                 # 59.32 cm-1
val.add("s254-h2-Be", f"{h2['B_e']:.2f}")
val.add("s254-h2-th", sig(TH_H, 4))
val.add("s254-h2-the", sig(C2 * h2["B_e"], 4))     # 87.55 K, from B_e (writer note)


def c_para(T):
    return c_rot(T, TH_H, EVEN)


def c_ortho(T):
    return c_rot(T, TH_H, ODD)


def c_normal(T):
    return 0.25 * c_para(T) + 0.75 * c_ortho(T)


def eq_moments(T):
    q1, a1, b1 = rot_moments(T, TH_H, EVEN)
    q2, a2, b2 = rot_moments(T, TH_H, ODD, 3.0)
    return q1 + q2, a1 + a2, b1 + b2


def c_eq(T):
    q, a, b = eq_moments(T)
    return b / q - (a / q) ** 2


def para_frac(T):
    q1 = rot_moments(T, TH_H, EVEN)[0]
    return q1 / eq_moments(T)[0]


# the model reproduces Woolley's equilibrium para fractions closely (a check, not printed)
for r in species("H2", "ortho_para_equilibrium_wsb1948"):
    if r["T"] >= 20:
        assert abs(100 * para_frac(r["T"]) - r["para_H2"]) < 0.6, (r, para_frac(r["T"]))

TT = np.linspace(20, 400, 1521)
ceq = np.array([c_eq(t) for t in TT])
i = int(np.argmax(ceq))
Teq_pk = argmax(c_eq, TT[max(i - 5, 0)], TT[i + 5])
val.add("s254-h2-eqTpk", sig(Teq_pk, 2))           # 49 K
val.add("s254-h2-eqCpk", sig(c_eq(Teq_pk), 3))     # 2.07
Tpa_pk = argmax(c_para, 120, 250)
val.add("s254-h2-paTpk", sig(Tpa_pk, 2))           # 170 K
val.add("s254-h2-paCpk", sig(c_para(Tpa_pk), 3))   # 1.47
val.add("s254-h2-T50", "50")
val.add("s254-h2-n50", sig(c_normal(50.0), 1))     # 0.005
val.add("s254-h2-eq50", sig(c_eq(50.0), 3))        # 2.07
val.add("s254-h2-n300", sig(c_normal(300.0), 2))   # 0.96
val.add("s254-h2-T300", "300")
val.add("s254-h2-T100", "100")
val.add("s254-h2-o100", sig(c_ortho(100.0), 1))   # 0.03
val.add("s254-h2-T40", "40")
val.add("s254-h2-T60", "60")
val.add("s254-h2-xp40", sig(100 * para_frac(40.0), 2))   # 89 percent para at equilibrium
val.add("s254-h2-xp60", sig(100 * para_frac(60.0), 2))   # 66 percent

# tabulated (computed) values for the entry and Figure 2: C_V,m = C_p,m - R; rotation = C_p,m - 5/2 R
nw = {r["T"]: r["Cp"] for r in species("H2", "cp_low_pressure_normal_webbook")}
pw = {r["T"]: r["Cp"] for r in species("H2", "cp_low_pressure_para_webbook")}
val.add("s254-h2-tab300", dec((nw[300.0] - R) / R, 2))  # C_V,m/R of normal H2 at 300 K: 2.47
val.add("s254-h2-tab50", dec((nw[50.0] - R) / R, 2))    # 1.50 at 50 K
dev_tab = max(abs((nw[t] / R - 2.5) - c_normal(t)) for t in nw)
dev_tabp = max(abs((pw[t] / R - 2.5) - c_para(t)) for t in pw)
val.add("s254-h2-tabdev", ceil1(max(dev_tab, dev_tabp)))        # bound rounded up: within 0.02 R

# =========================================================================================
# Practice items and challenges
# =========================================================================================
# P1: mean electronic energy of Cl atoms at 298.15 K and in a flame at 2100 K
T_fl = [r for r in DATA["materials"]["flat_flame_ch4_air"]["cars_temperatures_dlr"]["value"]
        if r["flame"] == 22][0]["T_CARS"]
val.add("s254-p1-Tf", f"{T_fl}")
# version 2 (PC-031, D24): every step from the unrounded gap and x, rounded once for printing, with a
# guard digit where a printed step must reproduce the next (10.555 kJ/mol; x, e^x and the
# denominator at the flame to five figures); the room-temperature answer 74.1 -> 74.2 J/mol
e1m = R * th_cl / 1000                             # epsilon_1 per mole, kJ mol-1
val.add("s254-p1-e1", sig(e1m, 5))                 # 10.555
NDIG = {"a": (5, 4, 4), "b": (5, 5, 5)}            # figures printed for x, e^x, 2e^x + 1
for tag, T in (("a", T0), ("b", float(T_fl))):
    x = th_cl / T
    ex = math.exp(x)
    den = 2 * ex + 1
    e_mean = e1m / den                             # kJ mol-1
    nx, ne, nd = NDIG[tag]
    val.add(f"s254-p1-{tag}-x", sig(x, nx))
    val.add(f"s254-p1-{tag}-ex", sig(ex, ne))
    val.add(f"s254-p1-{tag}-den", sig(den, nd))
    val.add(f"s254-p1-{tag}-e", sig(1000 * e_mean, 3))   # J mol-1
    val.add(f"s254-p1-{tag}-f", sig(3 * e_mean / e1m, 2))  # fraction of the limit e1/3
    # the printed steps reproduce: e^(printed x), 2 e^x + 1, and e1/den
    assert sig(math.exp(float(sig(x, nx))), ne) == sig(ex, ne), tag
    assert sig(2 * float(sig(ex, ne)) + 1, nd) == sig(den, nd), tag
    assert sig(1000 * float(sig(e1m, 5)) / float(sig(den, nd)), 3) == sig(1000 * e_mean, 3), tag
assert sig(float(dec(th_cl, 1)) / T0, 5) == sig(th_cl / T0, 5)
assert sig(R4 * float(dec(th_cl, 1)) / 1000, 5) == sig(e1m, 5)   # 8.314 x 1269.5 K
val.add("s254-p1-lim", sig(1000 * e1m / 3, 4))     # J mol-1
val.add("s254-p1-b-ek", sig(e1m / (2 * math.exp(th_cl / float(T_fl)) + 1), 3))   # kJ mol-1, flame
val.add("s254-c25", sig(C2, 5))                    # h c / k_B in K cm, five figures for the solutions
C25 = float(sig(C2, 5))                            # 1.4388, as Section 22.2 prints it

# P2: C_V,m of Ar, N2, CO2 at 298.15 K: equipartition without vibration, with vibration, tabulated
cvR = {g: species(g, "cv_298K_1bar") / R for g in ("Ar", "N2", "CO2")}
tabR = {g: f"{species(g, 'cv_298K_1bar') / R:.3f}" for g in cvR}
for g in cvR:
    assert tabR[g] == book_val("ch02_04", f"s24-tab-{g.lower()}-cvR")   # Table 2.2 prints these
    val.add(f"s254-p2-{g.lower()}-tab", tabR[g])
val.add("s254-p2-co2-mod", dec(cvR_co2, 3))        # 3.467
val.add("s254-p2-co2-dev", sig(100 * (1 - cvR_co2 / float(tabR["CO2"])), 1))   # 0.4 percent
val.add("s254-p2-co2-cl", dec(2.5 + 4 * 1.0, 1))   # 5/2 + 4 x 1 if every vibration were classical
val.add("s254-p2-o2-cl", dec(2.5 + 1.0, 1))
# oxygen, the other diatomic gas of air: its vibration from Eq. 25.3 against the tabulated C_p,m
o2 = species("O2", "diatomic_constants_X_huber_herzberg")
val.add("s254-p2-o2-we", f"{o2['omega_e']:.2f}")   # 1580.19 cm-1
assert f"{o2['omega_e']:.2f}" == book_val("ch22_03", "s223-tab-o2-we")   # as Table 22.x prints
th_o2 = float(sig(C25 * float(f"{o2['omega_e']:.2f}"), 4))
assert sig(C2 * o2["omega_e"], 4) == sig(th_o2, 4)
val.add("s254-p2-o2-thV", sig(th_o2, 4))           # 2274 K
x_o2 = float(sig(th_o2 / T0, 4))
val.add("s254-p2-o2-x", sig(x_o2, 4))              # 7.627
vib_o2 = float(sig(ein(x_o2), 3))
val.add("s254-p2-o2-vib", sig(vib_o2, 3))          # 0.0284
val.add("s254-p2-o2-mod", dec(2.5 + vib_o2, 3))    # 2.528
o2s = species("O2", "cp_shomate")
_s = [s for s in o2s if s["T_min"] <= T0 <= s["T_max"]][0]
_t = T0 / 1000.0
cp_o2 = _s["A"] + _s["B"] * _t + _s["C"] * _t ** 2 + _s["D"] * _t ** 3 + _s["E"] / _t ** 2
assert sig(cp_o2, 4) == book_val("ch03_03", "s33-e5-cpo2")       # 29.38, as Section 3.3 prints
val.add("s254-p2-o2-cp", sig(cp_o2, 4))
tab_o2 = (float(sig(cp_o2, 4)) - R4) / R4
val.add("s254-p2-o2-tab", sig(tab_o2, 4))          # 2.534
val.add("s254-p2-o2-dev", sig(100 * (1 - float(dec(2.5 + vib_o2, 3)) / float(sig(tab_o2, 4))), 1))

# P3: the temperature at which the vibrational share of N2 reaches R/2
x_half = solve(lambda x: ein(x) - 0.5, 0.5, 10.0)
val.add("s254-p3-x", sig(x_half, 4))               # 2.983
val.add("s254-p3-T", sig(thV4 / float(sig(x_half, 4)), 4))      # 1138 K
val.add("s254-p3-chk", sig(ein(float(sig(x_half, 4))), 3))      # check value at the printed x
val.add("s254-p3-c3", sig(ein(3.0), 3))
val.add("s254-p3-c29", sig(ein(2.9), 3))

# P5: water vapor's heat-capacity ratio from its modes at 298.15 K
h2o = species("H2O", "vibrational_frequencies_cccbdb")
modes = sorted((m["fundamental"] for m in h2o))
val.add("s254-p5-nu1", f"{modes[0]}")              # 1595 (bend)
val.add("s254-p5-nu2", f"{modes[1]}")              # 3657
val.add("s254-p5-nu3", f"{modes[2]}")              # 3756
xb = float(sig(C25 * modes[0] / T0, 4))
val.add("s254-p5-xb", sig(xb, 4))
vb = ein(xb)
val.add("s254-p5-vb", sig(vb, 2))                  # 0.027
xs = [C25 * n / T0 for n in modes[1:]]
val.add("s254-p5-xs1", sig(xs[0], 3))
val.add("s254-p5-xs2", sig(xs[1], 3))
vs = sum(ein(x) for x in xs)
m_, e_ = sci(vs, 1)
val.add("s254-p5-vs-m", m_)
val.add("s254-p5-vs-e", e_)
cvR_w = 3.0 + float(sig(vb, 2))
val.add("s254-p5-cvR", dec(cvR_w, 3))              # 3.027
g_w = (cvR_w + 1) / cvR_w
val.add("s254-p5-g", dec(g_w, 3))                  # 1.330
cp_w = {r["T"]: r["Cp"] for r in species("H2O", "janaf_table_gas")}[298.15]
val.add("s254-p5-cp", f"{cp_w:.2f}")               # 33.59
val.add("s254-p5-cv", dec(cp_w - R4, 2))
g_wt = cp_w / float(dec(cp_w - R4, 2))
val.add("s254-p5-gt", dec(g_wt, 3))                # 1.329

# P6: the Schottky peak of a paramagnetic ion, two doubly degenerate levels 5.00 cm-1 apart (chosen)
nu_ion = 5.00
val.add("s254-p6-nu", "5.00")
th_ion = C25 * nu_ion
val.add("s254-p6-th", sig(th_ion, 3))              # 7.19 K
x_ion = argmax(lambda x: two_level(x, 1.0), 0.5, 8.0)
val.add("s254-p6-x", sig(x_ion, 3))                # 2.40
val.add("s254-p6-T", sig(float(sig(th_ion, 3)) / float(sig(x_ion, 3)), 3))   # 3.00 K
val.add("s254-p6-C", sig(two_level(x_ion, 1.0), 2))                     # 0.44
val.add("s254-p6-CJ", sig(two_level(x_ion, 1.0) * R, 2))                # 3.7 J K-1 mol-1
val.add("s254-p6-c2", sig(two_level(2.0, 1.0), 3))                      # values to bracket the peak
val.add("s254-p6-c3", sig(two_level(3.0, 1.0), 3))

# C1: iodine, whose vibration is nearly classical at room temperature
i2 = species("I2", "diatomic_constants_X_huber_herzberg")
th_i2 = C25 * float(f"{i2['omega_e']:.3f}")
assert sig(th_i2, 4) == sig(C2 * i2["omega_e"], 4)
thr_i2 = C2 * i2["B_e"]
val.add("s254-c1-we", f"{i2['omega_e']:.3f}")
val.add("s254-c1-thV", sig(th_i2, 4))              # 308.6 K
m_, e_ = sci(thr_i2, 3)
val.add("s254-c1-thR", sig(thr_i2, 3))             # 0.0538 K
x_i2 = float(sig(float(sig(th_i2, 4)) / T0, 4))
val.add("s254-c1-x", sig(x_i2, 4))                 # 1.035
ex_i2 = float(sig(math.exp(x_i2), 4))
val.add("s254-c1-ex", sig(ex_i2, 4))
vib_i2 = x_i2 ** 2 * ex_i2 / (ex_i2 - 1) ** 2
val.add("s254-c1-vib", sig(vib_i2, 3))             # 0.915
sum_i2 = 2.5 + float(sig(vib_i2, 3))
val.add("s254-c1-sum", dec(sum_i2, 3))             # 3.415
# version 2 (PC-031, D24): the unrounded share and R give 28.396 J/(K mol), the printed 3.415 R
# gives 28.39; three figures, 28.4, agree with both (formatting.md section 7)
sum_i2_full = 2.5 + ein(C2 * i2["omega_e"] / T0)
val.add("s254-c1-cv", sig(sum_i2_full * R, 3))     # 28.4
assert sig(sum_i2 * R4, 3) == sig(sum_i2_full * R, 3)
cp_i2 = {r["T"]: r["Cp"] for r in species("I2", "janaf_table_gas_to_6000K")}[298.15]
val.add("s254-c1-cp", f"{cp_i2:.3f}")              # 36.887
val.add("s254-c1-tab", dec(cp_i2 - R4, 2))         # 28.57
val.add("s254-c1-dev", sig(100 * (1 - sum_i2 * R4 / float(dec(cp_i2 - R4, 2))), 1))
val.add("s254-c1-Tn2", sig(thV4 / x_i2, 4))        # N2 at the same x: 3280 K
val.add("s254-c1-T90", sig(float(sig(th_i2, 4)) / x90, 3))   # I2 reaches 0.9 R at 273 K
val.add("s254-c1-x90", sig(x90, 3))
val.add("s254-c1-ratio", sig(thV4 / float(sig(th_i2, 4)), 3))

# C2: heat released when normal hydrogen relaxes to equilibrium at 77.4 K and at 20.4 K
TB_H2 = species("H2", "saturation_enthalpies")[0]["T"]
val.add("s254-c2-Tb", dec(TB_H2, 2))               # 20.37 K
assert dec(TB_H2, 2) == book_val("ch04_02", "s42-tr-h2-Tb")       # as Section 4.2 prints
TB_H2p = float(dec(TB_H2, 2))
thH4 = float(sig(TH_H, 4))                         # 85.35 K, the printed Theta_R
EJ1 = 2 * B0 * h * c * 100 * NA                    # E(J=1) - E(J=0), J mol-1
val.add("s254-c2-E1", sig(EJ1, 4))                 # 1419 J mol-1


def means_molar(T, y):
    """Mean rotational energies per mole (J mol-1) of para, ortho and the equilibrium mixture,
    all measured from J = 0, at the temperature T with y = Theta_R/T as printed."""
    q1, a1, _ = rot_moments(1.0, y, EVEN)
    q2, a2, _ = rot_moments(1.0, y, ODD, 3.0)
    RT = R * T
    return a1 / q1 * RT, a2 / q2 * RT, (a1 + a2) / (q1 + q2) * RT, q1 / (q1 + q2)


rel = {}
for tag, T in (("n", TB_N2p), ("h", TB_H2p)):
    # version 2 (PC-031, D24): the unrounded Theta_R/T and energies, rounded once for printing (v1
    # used the printed y, which put the ortho mean at 20.37 K, 1419.0 J/mol, below the J = 1 energy)
    y = TH_H / T
    ep, eo, eq, xp = means_molar(T, y)
    en = 0.25 * ep + 0.75 * eo
    # printed with guard digits so that the displayed sums and the difference reproduce:
    # para 28.18, normal 1071.7 and 1064.5, equilibrium 718.2 at 77.35 K, release 353.5 and 1062
    n_ep, n_eq = (4, 4) if tag == "n" else (3, 3)
    ep_p = sig(ep, n_ep) if ep >= 1 else "0"
    val.add(f"s254-c2-{tag}-ep", ep_p)
    val.add(f"s254-c2-{tag}-eo", sig(eo, 5))
    val.add(f"s254-c2-{tag}-en", sig(en, 5))
    val.add(f"s254-c2-{tag}-eq", sig(eq, n_eq))
    val.add(f"s254-c2-{tag}-xp", sig(100 * xp, 3))     # equilibrium percent para
    rel[tag] = en - eq
    assert eo >= EJ1 - 1e-6                        # the ortho mean never lies below J = 1
    val.add(f"s254-c2-{tag}-rel", sig(rel[tag], 4))
    assert sig(0.25 * float(ep_p) + 0.75 * float(sig(eo, 5)), 5) == sig(en, 5), tag
    assert sig(float(sig(en, 5)) - float(sig(eq, n_eq)), 4) == sig(rel[tag], 4), tag
    val.add(f"s254-c2-{tag}-y", sig(y, 4))             # Theta_R / T
    val.add(f"s254-c2-{tag}-qp", sig(rot_moments(1.0, y, EVEN)[0], 4))
    val.add(f"s254-c2-{tag}-qo", sig(rot_moments(1.0, y, ODD, 3.0)[0], 4))
    if tag == "h":
        m_, e_ = sci(rot_moments(1.0, y, ODD, 3.0)[0], 3)
        val.add("s254-c2-h-qo-m", m_)
        val.add("s254-c2-h-qo-e", e_)
val.add("s254-c2-ratio", sig(rel["n"] / rel["h"], 2))    # the 77 K release is about a third
dHvap = (species("H2", "saturation_enthalpies")[0]["h_vapor"]
         - species("H2", "saturation_enthalpies")[0]["h_liquid"]) * 1000
val.add("s254-c2-dHvap", sig(dHvap, 3))            # 905 J mol-1
val.add("s254-c2-h-ratio", sig(rel["h"] / float(sig(dHvap, 3)), 3))

# =========================================================================================
# Figures: common style
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in", "hatch.linewidth": 0.5,
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# ---- Figure 1: C_V,m/R of nitrogen from 1 K to 6000 K, motion by motion --------------------------
TF = np.geomspace(0.3, 6000.0, 800)
c_tr = np.full_like(TF, 1.5)
c_rt = np.array([c_rot(t, TH_R, ALLJ) for t in TF])
c_vb = np.array([ein(TH_V / t) for t in TF])
top_r = c_tr + c_rt
top_v = top_r + c_vb
fig, ax = plt.subplots(figsize=(3.25, 2.75))
ax.fill_between(TF, 0, c_tr, facecolor=GOLDC, edgecolor="none")
ax.fill_between(TF, c_tr, top_r, facecolor="white", edgecolor=SLATEB, hatch="////", lw=0)
ax.fill_between(TF, top_r, top_v, facecolor=GOLD, edgecolor="none")
ax.plot(TF, top_v, color=GARNET, lw=1.4)
for yref in (1.5, 2.5, 3.5):
    ax.axhline(yref, color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
TJ = [100.0, 200.0, 298.15, 500.0, 1000.0, 1500.0, 2000.0, 3000.0, 4000.0, 5000.0, 6000.0]
ax.plot(TJ, [JAN[t] / R - 1 for t in TJ], ls="none", marker="o", ms=3.6, mfc="white", mec=NAVY,
        mew=1.0, clip_on=False, zorder=5)
ax.axvspan(0.3, TB_N2, facecolor="white", alpha=0.55, edgecolor="none")
ax.axvline(TB_N2, color=SLATE, lw=0.7, ls=(0, (3, 2)))
ax.text(5.0, 3.83, "ideal gas,\nhypothetical", ha="center", va="center", fontsize=7, color=SLATE)
ax.text(TB_N2 * 1.12, 3.83, "boils at\n" + dec(TB_N2, 2) + " K", ha="left", va="center", fontsize=7,
        color=SLATE)
ax.text(300, 0.75, "translation", ha="center", va="center", fontsize=8, color=SLATE)
ax.text(300, 2.0, "rotation", ha="center", va="center", fontsize=8, color=SLATE,
        bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
ax.text(2300, 2.78, "vibration", fontsize=7.5, color=SLATE, ha="center", va="center")
ax.annotate("tables", xy=(4000, JAN[4000.0] / R - 1), xytext=(2300, 3.78), fontsize=7.5,
            color=NAVY, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.6, shrinkB=2.5))
ax.text(0.34, 1.58, "3/2", fontsize=7, color=SLATEB, va="bottom")
ax.text(0.34, 2.58, "5/2", fontsize=7, color=SLATEB, va="bottom")
ax.text(0.34, 3.55, "7/2", fontsize=7, color=SLATEB, va="bottom")
ax.set_xscale("log")
ax.set_xlim(0.3, 6000.0)
ax.set_ylim(0, 4.1)
ax.set_xticks([1, 10, 100, 1000])
ax.set_xticklabels(["1", "10", "100", "1000"])
ax.minorticks_off()
ax.set_xlabel("Temperature, $T$/K (logarithmic scale)")
ax.set_ylabel("Molar heat capacity, $C_{V,\\mathrm{m}}/R$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_04_n2." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch25_04_n2.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Translation CV,m/R (computed)", "Rotation CV,m/R (computed)",
                "Vibration CV,m/R (computed)", "Total CV,m/R (computed)",
                "Tabulated (Cp,m \u2212 R)/R (NIST-JANAF)"])
    rot_pk_row = float(sig(argmax(lambda t: c_rot(t, TH_R, ALLJ), 1.0, 5.0), 2))   # 2.3 K
    for t in [0.3, 0.5, 1, 2, rot_pk_row, 3, 5, 10, 20, 50, TB_N2p] + TJ:
        w.writerow([f"{t:g}", "1.500", dec(c_rot(t, TH_R, ALLJ), 3),
                    dec(ein(TH_V / t), 3), dec(1.5 + c_rot(t, TH_R, ALLJ) + ein(TH_V / t), 3),
                    dec(JAN[t] / R - 1, 3) if t in JAN else ""])

val.add("s254-f1-Tmax", "6000")
val.add("s254-f1-T1000", "1000")
val.add("s254-vib1000", sig(ein(TH_V / 1000.0), 2))   # 0.41
dev_hi = 100 * (1 - (2.5 + ein(TH_V / 6000.0)) / (JAN[6000.0] / R - 1))
val.add("s254-f1-dev6000", sig(dev_hi, 2))          # 3.6 percent at 6000 K
val.add("s254-f1-dev1000", ceil1(max(abs(100 * (1 - (2.5 + ein(TH_V / t)) / (JAN[t] / R - 1)))
                                      for t in TJ if t <= 1000.0)))   # bound rounded up: 0.7
rot_pk = argmax(lambda t: c_rot(t, TH_R, ALLJ), 1.0, 5.0)
val.add("s254-f1-rotpk", sig(c_rot(rot_pk, TH_R, ALLJ), 2))      # 1.1
val.add("s254-f1-rotpkT", sig(rot_pk, 2))                         # 2.3 K (version 2, OS [144])
# readings for the alt text and long description, from the curves
T_rot_settle = max(t for t in TF if abs(c_rot(t, TH_R, ALLJ) - 1) > 0.01)   # rotation within 1% above this
val.add("s254-fig1-alt", (
    f"Graph of nitrogen's heat capacity against temperature: translation gives 3/2 R, rotation adds R "
    f"near {sig(TH_R, 1)} K, vibration only {sig(ein(TH_V / 1000.0), 2)} R at 1000 K."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s254-fig1-long", (
    "The horizontal axis gives the temperature on a logarithmic scale from 0.3 to 6000 kelvin; the "
    "vertical axis gives the molar heat capacity at constant volume divided by R, from 0 to 4.1, "
    "with dotted lines at 3/2, 5/2, and 7/2. Three stacked bands, computed for a rigid rotor and a "
    "harmonic oscillator, add up to the total, a solid line. Translation, the lowest band, is 1.5 at "
    f"every temperature. Rotation, hatched, overshoots to {sig(c_rot(rot_pk, TH_R, ALLJ), 2)} near "
    f"{sig(rot_pk, 2)} kelvin and settles at 1 above about {sig(T_rot_settle, 1)} kelvin. Vibration, "
    f"the top band, reaches {dec(ein(TH_V / 1000.0), 2)} at 1000 kelvin and "
    f"{dec(ein(TH_V / 6000.0), 2)} at 6000 kelvin. A dashed line marks the boiling point, "
    f"{dec(TB_N2, 2)} kelvin; left of it the gas is hypothetical. Open circles, tabulated values from "
    f"100 to 6000 kelvin, lie on the total up to 1000 kelvin and rise above it to "
    f"{dec(JAN[6000.0] / R - 1, 2)} at 6000 kelvin, where the total is {dec(2.5 + ein(TH_V / 6000.0), 2)}."))
assert 50 <= len(val.items[-1][1].split()) <= 150, len(val.items[-1][1].split())

# ---- Figure 2: rotational heat capacity of hydrogen ------------------------------------------
TH2 = np.linspace(20, 350, 661)
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.plot(TH2, [c_eq(t) for t in TH2], color=GARNET, lw=1.4)
ax.plot(TH2, [c_para(t) for t in TH2], color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot(TH2, [c_normal(t) for t in TH2], color=DGOLD, lw=1.4, ls=(0, (6, 2, 1.5, 2)))
TP = [t for t in sorted(nw) if t % 20 == 0 or t == 30]
ax.plot(TP, [nw[t] / R - 2.5 for t in TP], ls="none", marker="o", ms=3.3, mfc="white", mec=DGOLD,
        mew=0.9)
ax.plot(TP, [pw[t] / R - 2.5 for t in TP], ls="none", marker="s", ms=3.0, mfc="white", mec=BLUE,
        mew=0.9)
ax.axhline(1.0, color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
ax.text(62, 2.08, "equilibrium mixture", color=GARNET, ha="left", va="center", fontsize=8)
ax.text(205, 1.52, "para-hydrogen", color=BLUE, ha="left", va="center", fontsize=8)
ax.text(205, 0.62, "normal hydrogen\n(frozen 3 : 1 mixture)", color=DGOLD, ha="left", va="center",
        fontsize=8)
ax.text(347, 0.12, "points: tabulated (computed)", color=SLATE, ha="right", va="bottom",
        fontsize=7)
ax.set_xlim(20, 350)
ax.set_ylim(0, 2.3)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Rotational heat capacity, $C_{V,\\mathrm{m}}$(rot)/$R$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_04_hydrogen." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch25_04_hydrogen.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Equilibrium mixture CV,m(rot)/R (computed)",
                "Para-hydrogen CV,m(rot)/R (computed)", "Ortho-hydrogen CV,m(rot)/R (computed)",
                "Normal hydrogen, frozen 3:1, CV,m(rot)/R (computed)",
                "Normal hydrogen (Cp,m \u2212 5/2 R)/R (tabulated, computed)",
                "Para-hydrogen (Cp,m \u2212 5/2 R)/R (tabulated, computed)"])
    for t in [20.0, 25.0] + sorted(nw) + [325.0, 350.0]:
        w.writerow([f"{t:g}"] + [dec(max(f(t), 0.0), 3) for f in (c_eq, c_para, c_ortho, c_normal)]
                   + [dec(nw[t] / R - 2.5, 3) if t in nw else "",
                      dec(pw[t] / R - 2.5, 3) if t in pw else ""])

val.add("s254-fig2-alt", (
    "Graph of the rotational heat capacity of hydrogen against temperature: the equilibrium mixture "
    f"peaks near {sig(Teq_pk, 2)} K, normal hydrogen rises slowly."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s254-fig2-long", (
    "The horizontal axis gives the temperature from 20 to 350 kelvin; the vertical axis gives the "
    "rotational part of the molar heat capacity divided by R, from 0 to 2.3, with a dotted line at "
    "1, the classical value. Three curves are computed for a rigid rotor. The solid curve, the "
    f"equilibrium mixture, rises to a sharp peak of {sig(c_eq(Teq_pk), 3)} near "
    f"{sig(Teq_pk, 2)} kelvin and falls to {dec(c_eq(150.0), 2)} at 150 kelvin before approaching 1. "
    f"The dashed curve, para-hydrogen, is only {dec(c_para(50.0), 2)} at 50 kelvin, peaks at "
    f"{sig(c_para(Tpa_pk), 3)} near {sig(Tpa_pk, 2)} kelvin, and falls to {dec(c_para(300.0), 2)} at 300 "
    "kelvin. The dash-dot curve, normal hydrogen as a frozen 3 to 1 mixture of ortho and para, is "
    f"only {dec(c_normal(60.0), 2)} at 60 kelvin and rises slowly to {dec(c_normal(300.0), 2)} at 300 "
    "kelvin. Open circles "
    "and open squares, tabulated values for normal and para-hydrogen computed from the levels, lie on "
    "the dash-dot and dashed curves."))

# =========================================================================================
for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()
print("thV", TH_V, "thR", TH_R, "x10/x90", x10, x90, "Cl peak", T_pk, C_pk, "H2 th", TH_H)
print("eq peak", Teq_pk, c_eq(Teq_pk), "para peak", Tpa_pk, c_para(Tpa_pk), "tabdev", dev_tab, dev_tabp)
print("release", rel, "dev6000", dev_hi)
