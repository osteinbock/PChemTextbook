"""Section 1.3 Real gases and the compression factor: every number, both plots and their data.

Writes compute/out/ch01_03.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions) and figures/ch01_03_z_p.{pdf,svg,csv},
figures/ch01_03_b_t.{pdf,svg,csv}. The potential-energy schematic is TikZ
(figures/src/ch01_03_potential.tex) and has no numbers.

Registry values used (registry/data.json): the gas constant (k_B N_A); the NIST WebBook fluid
isotherms at 300 K of N2, CH4, H2, He and CO2 and at 320 K of CO2 (p, amount density rho); the
low-pressure isotherms (2-10 bar, 150-700 K) of N2 and Ar; the molar mass of CH4.

Methods, stated once:
  Z = p/(rho R T)  (p in Pa, rho in mol m-3). WebBook densities are reduced to Z with the gas
  constant of the equation of state that produced them (registry constants.R_reference_eos,
  8.31451 J K-1 mol-1, for N2, Ar, CH4 and CO2; the He and H2 equations use a value within
  0.4 ppm of CODATA, so the CODATA R serves there). Mixing the two values biases every
  extracted B by about +0.1 cm3 mol-1 (numbers flag N1, editor 2026-11-11). Everything a
  student computes (RT in examples, exercises and solutions) uses the CODATA R.
  Second virial coefficient B (and C) at one temperature: (Z - 1)/rho against rho, intercept B,
  slope C, because Z - 1 = B rho + C rho^2 + ...
  For the 300 K (and 320 K) isotherms the curve is the parabola through the points at 1, 25
  and 50 bar (all vapor), so that the D term does not bend C (flag N3);
  for the low-pressure isotherms it is the least-squares straight line through the five points
  at 2-10 bar.
  Boyle temperature: linear interpolation of B(T) between the two temperatures, 5 K apart, where
  B changes sign (registry species/*/boyle_isotherms, added for this section: N2 at 320, 325,
  330 K; Ar at 405, 410 K). Interpolating across the 50 K grid of low_pressure_isotherms put
  both about 2-3 K too high (orchestrator's registry check, 2026-11-11).
Input conditions (volumes, pressures, temperatures) are chosen here, once, and reach the text
through \\val like every computed result. Where a problem gives a rounded value (B, a density),
the answer is computed from the value as printed, so that a student who follows the solution
gets the printed answer.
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
from registry import ROOT, Values, const, gas_constant, species  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)
R_EOS = const("R_reference_eos")   # J K-1 mol-1, of the N2, Ar, CH4 and CO2 equations of state
R_DATA = {"N2": R_EOS, "Ar": R_EOS, "CH4": R_EOS, "CO2": R_EOS, "He": R, "H2": R}
BAR = 1e5                   # Pa per bar (definition)
CM3 = 1e-6                  # m3 per cm3
LITRE = 1e-3                # m3 per L

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    return f"{round(x, d):.{max(d, 0)}f}"


def mag(x, n=3):
    """|x| to n significant figures; the TeX source writes the sign."""
    return sig(abs(x), n)


def pct(x, n=2):
    """A fraction as a percentage to n significant figures."""
    return sig(100 * x, n)


def isotherm(gas, key):
    """List of (p/bar, rho/(mol m-3), Z, phase) from a registry isotherm."""
    T = float(key.split("_")[1].rstrip("K"))
    out = []
    for q in species(gas, key):
        rho = q["rho"] * 1000.0
        out.append((q["p"], rho, q["p"] * BAR / (rho * R_DATA[gas] * T), q.get("phase", "")))
    return T, out


def fit_BC(rhos, Zs, deg=1):
    """B (m3 mol-1) and C (m6 mol-2) from (Z - 1)/rho = B + C rho (+ D rho^2 if deg = 2)."""
    rhos, Zs = np.asarray(rhos), np.asarray(Zs)
    coef = np.polyfit(rhos, (Zs - 1) / rhos, deg)
    return coef[-1], coef[-2]


def sig_up(x, n=1):
    """x rounded up to n significant figures (for a bound such as "within 0.6%")."""
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    return sig(math.ceil(x * 10**d) / 10**d, n)


def Z_at(gas, key, p):
    """Z at a tabulated pressure p (bar) of a registry isotherm (single-phase points only)."""
    T, rows = isotherm(gas, key)
    hits = [r for r in rows if abs(r[0] - p) < 1e-9]
    assert len(hits) == 1, (gas, key, p)
    return hits[0][2], hits[0][1]


val = Values("ch01_03")

# ---------------------------------------------------------------------------------------
# Isotherms of Figure 1 and their compression factors
# ---------------------------------------------------------------------------------------
ISO = {"CO2": "isotherm_320K", "CH4": "isotherm_300K", "N2": "isotherm_300K",
       "He": "isotherm_300K", "H2": "isotherm_300K"}
DATA = {g: isotherm(g, k) for g, k in ISO.items()}

# Lead: carbon dioxide at 320 K, deepest point of its tabulated curve
T_co2, rows_co2 = DATA["CO2"]
pmin_co2, _, zmin_co2, _ = min(rows_co2, key=lambda r: r[2])
val.add("s13-co2-T", f"{T_co2:.0f}")
val.add("s13-co2-pmin", f"{pmin_co2:.0f}")
val.add("s13-co2-zmin", sig(zmin_co2, 3))
val.add("s13-co2-zmin-pct", f"{100 * zmin_co2:.0f}")
assert 3 < 1 / zmin_co2 < 3.5          # "less than a third" in the text
# at 300 K carbon dioxide condenses: the isotherm lists vapor and liquid at the same pressure
_, rows_co2_300 = isotherm("CO2", "isotherm_300K")
psat = [r[0] for r in rows_co2_300 if r[3] == "liquid"][0]
assert any(r[3] == "vapor" and r[0] == psat for r in rows_co2_300)
val.add("s13-co2-psat", sig(psat, 3))     # three figures, as Section 1.4 prints it (flag C5)
z600_he = Z_at("He", ISO["He"], 600.0)[0]
z600_h2 = Z_at("H2", ISO["H2"], 600.0)[0]
z600_n2 = Z_at("N2", ISO["N2"], 600.0)[0]
z600_ch4 = Z_at("CH4", ISO["CH4"], 600.0)[0]
z600_co2 = Z_at("CO2", ISO["CO2"], 600.0)[0]
assert z600_co2 < 1                    # carbon dioxide at 320 K does not rise above 1 (flag S1)
val.add("s13-co2-z600", sig(z600_co2, 3))
val.add("s13-T300", "300")
val.add("s13-pmax", "600")
val.add("s13-he-z600", sig(z600_he, 3))
val.add("s13-h2-z600", sig(z600_h2, 3))
val.add("s13-n2-z600", sig(z600_n2, 3))
val.add("s13-ch4-z600", sig(z600_ch4, 3))

# Low-pressure limit: largest departure from 1 at 1 bar among the plotted gases
dev1 = max(abs(Z_at(g, ISO[g], 1.0)[0] - 1) for g in ISO)
val.add("s13-p1bar", "1")
val.add("s13-dev1bar-pct", sig_up(100 * dev1, 1))           # a bound: rounded up
assert abs(dev1 - abs(Z_at("CO2", ISO["CO2"], 1.0)[0] - 1)) < 1e-12   # CO2 departs most

# Methane minimum
T_ch4, rows_ch4 = DATA["CH4"]
pmin_ch4, _, zmin_ch4, _ = min(rows_ch4, key=lambda r: r[2])
val.add("s13-ch4-pmin", f"{pmin_ch4:.0f}")
val.add("s13-ch4-zmin", sig(zmin_ch4, 3))
# Nitrogen minimum and its range near 1 up to 100 bar
T_n2, rows_n2 = DATA["N2"]
pmin_n2, _, zmin_n2, _ = min(rows_n2, key=lambda r: r[2])
val.add("s13-n2-zmin", sig(zmin_n2, 3))
val.add("s13-n2-pmin", f"{pmin_n2:.0f}")
P_NEAR = 100.0
n2_dev100 = max(abs(r[2] - 1) for r in rows_n2 if r[0] <= P_NEAR + 1e-9)
ch4_dev100 = abs(Z_at("CH4", ISO["CH4"], P_NEAR)[0] - 1)
val.add("s13-pnear", f"{P_NEAR:.0f}")
val.add("s13-n2-dev100-pct", sig_up(100 * n2_dev100, 1))    # a bound: rounded up (flag N5)
val.add("s13-ch4-dev100-pct", f"{100 * ch4_dev100:.0f}")

# ---------------------------------------------------------------------------------------
# Second virial coefficients at 300 K (Table 1) from the 1, 25 and 50 bar points
# ---------------------------------------------------------------------------------------
def B_from_isotherm(gas, key, pmax=50.0):
    """B, C from the parabola in rho through the 1, 25 and 50 bar points (B, C and D)."""
    T, rows = isotherm(gas, key)
    pts = [r for r in rows if r[0] <= pmax + 1e-9]
    assert all(r[3] in ("vapor", "supercritical") for r in pts), (gas, key)
    assert len(pts) == 3
    return fit_BC([r[1] for r in pts], [r[2] for r in pts], deg=2)


def B_lowp(gas, T):
    """B, C at temperature T from the five 2-10 bar points of the low-pressure isotherms."""
    pts = [q for q in species(gas, "low_pressure_isotherms") + species(gas, "boyle_isotherms")
           if abs(q["T"] - T) < 1e-9]
    assert len(pts) == 5
    rhos = [q["rho"] * 1000.0 for q in pts]
    Zs = [q["p"] * BAR / (q["rho"] * 1000.0 * R_DATA[gas] * T) for q in pts]
    return fit_BC(rhos, Zs)


B300 = {
    "He": B_from_isotherm("He", "isotherm_300K")[0],
    "H2": B_from_isotherm("H2", "isotherm_300K")[0],
    "N2": B_lowp("N2", 300.0)[0],
    "Ar": B_lowp("Ar", 300.0)[0],
    "CH4": B_from_isotherm("CH4", "isotherm_300K")[0],
    "CO2": B_from_isotherm("CO2", "isotherm_300K")[0],
}
# the two routes agree for nitrogen (1-50 bar line against the 2-10 bar line)
assert abs(B_from_isotherm("N2", "isotherm_300K")[0] - B300["N2"]) < 0.1 * CM3
B_ch4, C_ch4 = B_from_isotherm("CH4", "isotherm_300K")
B_co2_320, C_co2_320 = B_from_isotherm("CO2", "isotherm_320K")
for g, B in B300.items():       # one decimal for every row, so the column aligns (flag B1)
    val.add(f"s13-tab-b-{g.lower()}", ("-" if B < 0 else "") + f"{abs(B) / CM3:.1f}")
val.add("s13-ch4-B", mag(B_ch4 / CM3, 3))           # negative; sign in TeX
val.add("s13-ch4-C", sig(C_ch4 / CM3**2, 2))
val.add("s13-he-B", sig(B300["He"] / CM3, 3))
val.add("s13-co2-B320", mag(B_co2_320 / CM3, 3))    # negative
assert B_ch4 < 0 and B300["N2"] < 0 and B_co2_320 < 0 and B300["He"] > 0 and B300["H2"] > 0

# How many terms: methane at 300 K, 1 bar and 100 bar
for tag, p in (("lo", 1.0), ("hi", 100.0)):
    Zm, rho = Z_at("CH4", ISO["CH4"], p)
    tB, tC = B_ch4 * rho, C_ch4 * rho**2
    val.add(f"s13-terms-{tag}-p", f"{p:.0f}")
    val.add(f"s13-terms-{tag}-rho", sig(rho * LITRE, 3))          # mol L-1
    val.add(f"s13-terms-{tag}-B", mag(tB, 2 if tag == "lo" else 3))  # negative
    val.add(f"s13-terms-{tag}-Bpct", sig(100 * abs(tB), 2))
    if tag == "hi":
        val.add(f"s13-terms-{tag}-C", sig(tC, 2))
    if tag == "hi":       # the sum of the terms as printed
        val.add(f"s13-terms-{tag}-Z", f"{1 - float(mag(tB, 3)) + float(sig(tC, 2)):.3f}")
    else:
        val.add(f"s13-terms-{tag}-Z", sig(1 + tB + tC, 3))
    val.add(f"s13-terms-{tag}-Zm", sig(Zm, 3))
    if tag == "lo":
        tC_lo = tC
        assert abs(tC) < 1e-5
        # the same density in mol cm-3, so that B in cm3 mol-1 times it is the term (flag P7)
        m, e = f"{rho * CM3:.2e}".split("e")
        val.add("s13-terms-lo-rho-cm3-mant", m)
        val.add("s13-terms-lo-rho-cm3-exp", str(int(e)))
    else:
        assert abs(1 + tB + tC - Zm) < 0.002
# 1 bar C-term as mantissa and exponent for TeX
m, e = f"{tC_lo:.1e}".split("e")
val.add("s13-terms-lo-C-mant", m)
val.add("s13-terms-lo-C-exp", str(int(e)))
assert int(e) < 0

# Math note: the geometric series at x = 0.1
xg = 0.1
val.add("s13-geo-x", "0.1")
val.add("s13-geo-exact", f"{1 / (1 - xg):.4f}")
val.add("s13-geo-two", f"{1 + xg:.4f}")
val.add("s13-geo-three", f"{1 + xg + xg**2:.4f}")
val.add("s13-geo-err2", f"{100 * (1 - (1 + xg) * (1 - xg)):.0f}")        # relative error = x^2
val.add("s13-geo-err3", f"{100 * (1 - (1 + xg + xg**2) * (1 - xg)):.1f}")  # = x^3

# Pressure form: B' of methane at 300 K
RT300 = R * 300.0
Bp_ch4 = B_ch4 / RT300 * BAR            # bar-1
m, e = f"{abs(Bp_ch4):.2e}".split("e")
val.add("s13-ch4-Bp-mant", m)
val.add("s13-ch4-Bp-exp", str(int(e)))
val.add("s13-RT300-lbar", sig(RT300 / (BAR * LITRE), 4))        # L bar mol-1

# ---------------------------------------------------------------------------------------
# Worked example: methane in a 40.0 L cylinder at 300 K and 50.0 bar
# (B as printed in Table 1, three significant figures)
# ---------------------------------------------------------------------------------------
ex_V, ex_T, ex_p = 40.0, 300.0, 50.0
B_ch4_pr = float(sig(B_ch4 / CM3, 3)) * CM3
ex_RT_lbar = R * ex_T / (BAR * LITRE)
ex_nid = ex_p * ex_V / ex_RT_lbar
ex_Bpp = B_ch4_pr / (R * ex_T) * ex_p * BAR
ex_Z = 1 + ex_Bpp
ex_n = ex_nid / ex_Z
ex_Zm = Z_at("CH4", ISO["CH4"], ex_p)[0]
ex_nm = ex_nid / ex_Zm
M_ch4 = species("CH4", "molar_mass")          # g mol-1
val.add("s13-ex-V", "40.0")
val.add("s13-ex-T", "300")
val.add("s13-ex-p", "50.0")
val.add("s13-ex-RT", sig(ex_RT_lbar, 4))
val.add("s13-ex-B-L", mag(B_ch4_pr / LITRE, 3))      # L mol-1, negative
val.add("s13-M-ch4", sig(M_ch4, 4))
val.add("s13-ex-nid", sig(ex_nid, 3))
val.add("s13-ex-Bpp", mag(ex_Bpp, 3))         # negative
val.add("s13-ex-Z", f"{1 - float(mag(ex_Bpp, 3)):.4f}")   # 1 - B'p as printed (keeps n reproducible)
assert sig(float(sig(ex_nid, 3)) / (1 - float(mag(ex_Bpp, 3))), 3) == sig(ex_n, 3)
val.add("s13-ex-n", sig(ex_n, 3))
val.add("s13-ex-Zm", sig(ex_Zm, 3))
val.add("s13-ex-nm", sig(ex_nm, 3))
val.add("s13-ex-more-pct", f"{100 * (ex_n / ex_nid - 1):.0f}")
# mass and error from the printed amounts, as a student computes them (flag N6)
ex_n_pr, ex_nm_pr, M_pr = float(sig(ex_n, 3)), float(sig(ex_nm, 3)), float(sig(M_ch4, 4))
val.add("s13-ex-mass", sig(ex_n_pr * M_pr / 1000, 3))     # kg
val.add("s13-ex-err-pct", sig(100 * abs(ex_n_pr / ex_nm_pr - 1), 1))
# Your turn: carbon dioxide, 10.0 L at 320 K and 25.0 bar, B as printed
yt_V, yt_T, yt_p = 10.0, 320.0, 25.0
B_co2_pr = -float(mag(B_co2_320 / CM3, 3)) * CM3
yt_nid = yt_p * BAR * yt_V * LITRE / (R * yt_T)
yt_Z = 1 + B_co2_pr * yt_p * BAR / (R * yt_T)
val.add("s13-yt-V", "10.0")
val.add("s13-yt-T", "320")
val.add("s13-yt-p", "25.0")
val.add("s13-yt-n", sig(yt_nid / yt_Z, 3))
val.add("s13-yt-nid", sig(yt_nid, 3))

# ---------------------------------------------------------------------------------------
# Boyle temperature: B(T) of nitrogen and argon (Figure 2)
# ---------------------------------------------------------------------------------------
TS = sorted(set(q["T"] for q in species("N2", "low_pressure_isotherms")))
BT = {g: [B_lowp(g, T)[0] for T in TS] for g in ("N2", "Ar")}


def boyle(gas):
    """Boyle temperature: linear interpolation of B(T) on the fine grid near B = 0 (the 50 K grid
    of low_pressure_isotherms plus boyle_isotherms, 5 K apart where B changes sign)."""
    Ts = sorted(set(q["T"] for q in species(gas, "low_pressure_isotherms")
                    + species(gas, "boyle_isotherms")))
    Bs = [B_lowp(gas, T)[0] for T in Ts]
    for T0, B0, T1, B1 in zip(Ts, Bs, Ts[1:], Bs[1:]):
        if B0 < 0 <= B1:
            assert T1 - T0 <= 5.0 + 1e-9, (gas, T0, T1)
            return T0 + (T1 - T0) * (-B0) / (B1 - B0), T0, T1
    raise ValueError


TB = {g: boyle(g) for g in BT}
val.add("s13-grid-dT", f"{TB['N2'][2] - TB['N2'][1]:.0f}")
assert TB["Ar"][2] - TB["Ar"][1] == TB["N2"][2] - TB["N2"][1]
_lp = sorted(set(q["p"] for q in species("N2", "low_pressure_isotherms")))
val.add("s13-lowp-min", f"{_lp[0]:.0f}")
val.add("s13-lowp-max", f"{_lp[-1]:.0f}")
_ip = sorted(set(r[0] for r in DATA["CH4"][1]))
val.add("s13-grid-dp", f"{_ip[2] - _ip[1]:.0f}")
val.add("s13-tb-n2", f"{TB['N2'][0]:.0f}")
val.add("s13-tb-ar", f"{TB['Ar'][0]:.0f}")
val.add("s13-n2-B150", mag(BT["N2"][0] / CM3, 3))       # negative
val.add("s13-n2-B700", sig(BT["N2"][-1] / CM3, 3))
val.add("s13-bT-Tmin", f"{TS[0]:.0f}")
val.add("s13-bT-Tmax", f"{TS[-1]:.0f}")
val.add("s13-n2-below-tb", f"{TB['N2'][0] - 300.0:.0f}")
assert BT["N2"][0] < 0 < BT["N2"][-1]

# ---------------------------------------------------------------------------------------
# Common misconception: methane where Z = 1 at 300 K
# ---------------------------------------------------------------------------------------
cross = None
for a, b in zip(rows_ch4, rows_ch4[1:]):
    if a[0] > pmin_ch4 and a[2] < 1 <= b[2]:
        cross = a[0] + (b[0] - a[0]) * (1 - a[2]) / (b[2] - a[2])
assert cross is not None
val.add("s13-mc-pcross", sig(cross, 2))
mc_p0, mc_p1 = 350.0, 400.0
rho0 = Z_at("CH4", ISO["CH4"], mc_p0)[1]
rho1 = Z_at("CH4", ISO["CH4"], mc_p1)[1]
assert mc_p0 < cross < mc_p1
val.add("s13-mc-p0", f"{mc_p0:.0f}")
val.add("s13-mc-p1", f"{mc_p1:.0f}")
val.add("s13-mc-ideal-pct", f"{100 * (1 - mc_p0 / mc_p1):.1f}")
val.add("s13-mc-ch4-pct", f"{100 * (1 - rho0 / rho1):.1f}")

# ---------------------------------------------------------------------------------------
# In practice: cylinders of methane at 200 bar and hydrogen at 600 bar, 300 K
# ---------------------------------------------------------------------------------------
ip_ch4_p, ip_h2_p = 200.0, 600.0
ip_zc = Z_at("CH4", ISO["CH4"], ip_ch4_p)[0]
ip_zh = Z_at("H2", ISO["H2"], ip_h2_p)[0]
val.add("s13-ip-ch4-p", f"{ip_ch4_p:.0f}")
val.add("s13-ip-ch4-z", sig(ip_zc, 3))
val.add("s13-ip-ch4-more", f"{100 * (1 / ip_zc - 1):.0f}")
val.add("s13-ip-h2-p", f"{ip_h2_p:.0f}")
val.add("s13-ip-h2-z", sig(ip_zh, 3))
val.add("s13-ip-h2-less", f"{100 * (1 - 1 / ip_zh):.0f}")

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 compression factor of CO2 at 320 K and 75 bar from its density (4 s.f. as printed); not the
# 100 bar state, which is the worked example of Section 1.4 (flag C4)
e1_p = 75.0
e1_Zx, e1_rho = Z_at("CO2", ISO["CO2"], e1_p)
e1_rho_pr = float(sig(e1_rho * LITRE, 4))                  # mol L-1, as printed
e1_Vm = 1 / e1_rho_pr                                      # L mol-1
e1_Vid = R * 320.0 / (e1_p * BAR) / LITRE
e1_Z = e1_Vm / e1_Vid
val.add("s13-e1-p", f"{e1_p:.0f}")
val.add("s13-e1-T", "320")
val.add("s13-e1-rho", sig(e1_rho * LITRE, 4))
val.add("s13-e1-Vm", sig(e1_Vm, 3))
val.add("s13-e1-Vid", sig(e1_Vid, 3))
val.add("s13-e1-Z", sig(e1_Z, 3))
val.add("s13-e1-pct", f"{100 * e1_Z:.0f}")
assert abs(e1_Z - e1_Zx) < 1e-3
# the printed density gives the molar volume the registry density gives (flag C3)
assert sig(e1_Vm, 3) == sig(1 / (e1_rho * LITRE), 3)

# E2 math skill: geometric series at x = 0.05 (two terms) and x = 0.5 (terms for 1%)
e2_x1, e2_x2, e2_tol = 0.05, 0.5, 0.01
e2_exact = 1 / (1 - e2_x1)
e2_two = 1 + e2_x1
e2_N = next(N for N in range(1, 100) if e2_x2**N <= e2_tol)      # relative error of N terms is x^N
e2_SN = (1 - e2_x2**e2_N) / (1 - e2_x2)
e2_SNm1 = (1 - e2_x2**(e2_N - 1)) / (1 - e2_x2)
val.add("s13-e2-x1", "0.05")
val.add("s13-e2-x2", "0.5")
val.add("s13-e2-tol", "1")
val.add("s13-e2-exact", f"{e2_exact:.6f}")
val.add("s13-e2-two", f"{e2_two:.2f}")
val.add("s13-e2-err", f"{100 * (1 - e2_two / e2_exact):.2f}")
val.add("s13-e2-x1sq", f"{100 * e2_x1**2:.2f}")
val.add("s13-e2-sum", f"{1 / (1 - e2_x2):.0f}")
val.add("s13-e2-N", str(e2_N))
val.add("s13-e2-Nm1", str(e2_N - 1))
val.add("s13-e2-SN", f"{e2_SN:.4f}")
val.add("s13-e2-SNm1", f"{e2_SNm1:.4f}")
val.add("s13-e2-xN", f"{100 * e2_x2**e2_N:.2f}")
val.add("s13-e2-xNm1", f"{100 * e2_x2**(e2_N - 1):.2f}")
assert abs(1 - e2_two / e2_exact - e2_x1**2) < 1e-12

# E3 B to B' for nitrogen at 500 K, then Z at 50.0 bar
e3_T, e3_p = 500.0, 50.0
e3_B = float(sig(BT["N2"][TS.index(e3_T)] / CM3, 3))      # cm3 mol-1, as printed
e3_RT = R * e3_T / (BAR * CM3)                             # cm3 bar mol-1
e3_Bp = e3_B / e3_RT
e3_Z = 1 + e3_Bp * e3_p
m, e = f"{e3_Bp:.2e}".split("e")
val.add("s13-e3-T", f"{e3_T:.0f}")
val.add("s13-e3-p", f"{e3_p:.1f}")
val.add("s13-e3-B", sig(e3_B, 3))
val.add("s13-R5", sig(R, 5))                       # J K-1 mol-1, the value of Section 1.1 (flags P8, C2)
val.add("s13-e3-RT", sig(e3_RT / 1e4, 4))          # in units of 10^4 cm3 bar mol-1
val.add("s13-e3-Bp-mant", m)
val.add("s13-e3-Bp-exp", str(int(e)))
val.add("s13-e3-Bpp", sig(e3_Bp * e3_p, 2))
val.add("s13-e3-Z", sig(e3_Z, 3))

# E4 argon at 300 K and 10.0 bar: Z from B against Z from the density
e4_T, e4_p = 300.0, 10.0
e4_B = -float(mag(B300["Ar"] / CM3, 3))                    # cm3 mol-1, as printed
e4_RT = R * e4_T / (BAR * CM3)
e4_Z = 1 + e4_B / e4_RT * e4_p
e4_rho = [q["rho"] for q in species("Ar", "low_pressure_isotherms")
          if q["T"] == e4_T and q["p"] == e4_p][0]          # mol L-1
e4_rho_pr = float(sig(e4_rho, 6))
e4_Zm = e4_p * BAR / (e4_rho_pr * 1000 * R * e4_T)
val.add("s13-e4-T", f"{e4_T:.0f}")
val.add("s13-e4-p", f"{e4_p:.1f}")
val.add("s13-e4-B", mag(e4_B, 3))
val.add("s13-e4-RT", sig(e4_RT / 1e4, 4))          # in units of 10^4 cm3 bar mol-1
val.add("s13-e4-Bpp", f"{abs(e4_B / e4_RT * e4_p):.5f}")
val.add("s13-e4-Z", f"{e4_Z:.4f}")
val.add("s13-e4-rho", sig(e4_rho, 6))
val.add("s13-e4-RTJ", sig(R * e4_T, 5))
val.add("s13-e4-Zm", f"{e4_Zm:.4f}")
e4_Vm_pr = float(sig(1 / e4_rho_pr, 6))                  # L mol-1
e4_RTL = float(sig(R * e4_T / (BAR * LITRE), 6))         # L bar mol-1
val.add("s13-e4-Vm", sig(1 / e4_rho_pr, 6))
val.add("s13-e4-RTL", sig(R * e4_T / (BAR * LITRE), 6))
assert f"{e4_p * e4_Vm_pr / e4_RTL:.4f}" == f"{e4_Zm:.4f}"
assert abs(e4_Z - e4_Zm) < 2e-4

# E5 Boyle temperature of argon from B at 350 K and 450 K
e5_T0, e5_T1 = 350.0, 450.0
e5_B0 = float(sig(BT["Ar"][TS.index(e5_T0)] / CM3, 3))
e5_B1 = float(sig(BT["Ar"][TS.index(e5_T1)] / CM3, 3))
e5_TB = e5_T0 + (e5_T1 - e5_T0) * (-e5_B0) / (e5_B1 - e5_B0)
val.add("s13-e5-T0", f"{e5_T0:.0f}")
val.add("s13-e5-T1", f"{e5_T1:.0f}")
val.add("s13-e5-B0", mag(e5_B0, 3))     # negative
val.add("s13-e5-B1", sig(e5_B1, 3))
val.add("s13-e5-dB", sig(e5_B1 - e5_B0, 4))
val.add("s13-e5-dT", f"{e5_T1 - e5_T0:.0f}")
val.add("s13-e5-TB", f"{e5_TB:.0f}")
val.add("s13-e5-diff", str(int(f"{e5_TB:.0f}") - int(f"{TB['Ar'][0]:.0f}")))   # printed values
val.add("s13-tb-ar-T0", f"{TB['Ar'][1]:.0f}")
val.add("s13-tb-ar-T1", f"{TB['Ar'][2]:.0f}")
assert e5_B0 < 0 < e5_B1

# P1 B of nitrogen at 200 K from densities at 2, 6 and 10 bar (6 s.f. as printed)
p1_T = 200.0
p1_pts = [q for q in species("N2", "low_pressure_isotherms")
          if q["T"] == p1_T and q["p"] in (2.0, 6.0, 10.0)]
# The problem gives Z (from the data, with the equation's own R) next to each density, because
# Z - 1 is only 0.004-0.02 here and a student's R would swamp it (flags N7, P1).
p1_rows = []
for q in p1_pts:
    rho_pr = float(sig(q["rho"], 6))                        # mol L-1, as printed
    Z_pr = float(f"{q['p'] * BAR / (q['rho'] * 1000 * R_DATA['N2'] * p1_T):.6f}")   # as printed
    y = float(sig((Z_pr - 1) / (rho_pr * 1e-3), 4))         # cm3 mol-1, from printed values
    p1_rows.append((q["p"], rho_pr, Z_pr, y))
(pa, ra, Za, ya), (pm, rm, Zm_, ym), (pb, rb, Zb, yb) = p1_rows
p1_slope = float(sig((yb - ya) / (rb - ra), 3))   # cm3 mol-1 per (mol L-1), as printed
p1_B = ya - p1_slope * ra
p1_ymid_line = ya + p1_slope * (rm - ra)
val.add("s13-p1-T", f"{p1_T:.0f}")
for i, (p, rho_pr, Z, y) in enumerate(p1_rows):
    val.add(f"s13-p1-p{i}", f"{p:.0f}")
    val.add(f"s13-p1-rho{i}", sig(rho_pr, 6))
    val.add(f"s13-p1-Z{i}", f"{Z:.6f}")
    val.add(f"s13-p1-Zm1-{i}", f"{abs(Z - 1):.6f}")     # 1 - Z, printed
    val.add(f"s13-p1-y{i}", mag(y, 4))     # negative
val.add("s13-p1-slope", sig(p1_slope, 3))
val.add("s13-p1-B", mag(p1_B, 3))         # negative
val.add("s13-p1-C", sig(p1_slope * 1000, 2))      # cm6 mol-2 (per mol L-1 -> per mol cm-3)
val.add("s13-p1-ymid", mag(p1_ymid_line, 4))
val.add("s13-p1-Bfive", mag(BT["N2"][TS.index(p1_T)] / CM3, 3))
assert abs(p1_ymid_line - ym) < 0.1 and p1_B < 0
assert abs(p1_B - BT["N2"][TS.index(p1_T)] / CM3) < 0.3   # "in good agreement"

# P2 nitrogen in a 50.0 L cylinder at 300 K and 200 bar
p2_V, p2_T, p2_p = 50.0, 300.0, 200.0
p2_Zx, p2_rho = Z_at("N2", ISO["N2"], p2_p)
p2_rho_pr = float(sig(p2_rho * LITRE, 4))
p2_RT = R * p2_T / (BAR * LITRE)
p2_nid = p2_p * p2_V / p2_RT
p2_Bpr = float(val.items[[k for k, _ in val.items].index("s13-tab-b-n2")][1]) * CM3   # as Table 1 prints it (flag C8)
p2_Bpp = p2_Bpr / (R * p2_T) * p2_p * BAR
p2_Zv = 1 + p2_Bpp
p2_nv = p2_nid / p2_Zv
p2_nm = p2_rho_pr * p2_V
p2_Zm = p2_nid / p2_nm
p2_Bterm = p2_Bpr * p2_rho_pr * 1000                     # B rho at this density
val.add("s13-p2-V", "50.0")
val.add("s13-p2-T", "300")
val.add("s13-p2-p", "200")
val.add("s13-p2-RT", sig(p2_RT, 4))
val.add("s13-p2-nid", sig(p2_nid, 3))
val.add("s13-p2-Bpp", mag(p2_Bpp, 2))
val.add("s13-p2-Zv", sig(p2_Zv, 3))
val.add("s13-p2-nv", sig(p2_nv, 3))
val.add("s13-p2-rho", sig(p2_rho * LITRE, 4))
val.add("s13-p2-nm", sig(p2_nm, 3))
val.add("s13-p2-Zm", sig(p2_Zm, 4))         # four figures: part (d) uses them (flag N8)
val.add("s13-p2-Bterm", mag(p2_Bterm, 2))
# the rest from the printed Z and B term, as a student computes it
val.add("s13-p2-rest", sig(float(sig(p2_Zm, 4)) - 1 + float(mag(p2_Bterm, 2)), 2))
assert p2_Bterm < 0
val.add("s13-p2-err-pct", f"{100 * abs(p2_nv / p2_nm - 1):.0f}")
assert p2_Zv < 1 < p2_Zm

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1: Z against p for CO2 (320 K), CH4, N2 and He (300 K)
Z_XLIM, Z_YLIM = (0, 600), (0.2, 1.6)
series = [("CO2", "carbon dioxide, 320 K", GARNET, "-", "o"),
          ("CH4", "methane", BLUE, (0, (5, 2)), "s"),
          ("N2", "nitrogen", DGOLD, (0, (6, 2, 1.5, 2)), "^"),
          ("He", "helium", NAVY, (0, (1.2, 1.6)), "D")]
fig, ax = plt.subplots(figsize=(3.25, 2.5))
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.text(530, 1.0 - 0.025, "ideal gas", ha="right", va="top", fontsize=7.5, color=SLATEB)
for gas, name, color, ls, mk in series:
    T, rows = DATA[gas]
    rows = [r for r in rows if r[3] != "liquid"]
    ax.plot([r[0] for r in rows], [r[2] for r in rows], color=color, lw=1.4, ls=ls, marker=mk,
            ms=2.6, mfc=color, mec=color)
lab = {"CO2": (205, 0.36, "left", "center"),
       "CH4": (300, 0.84, "left", "top"),
       "N2": (390, 1.30, "right", "bottom"),
       "He": (20, 1.09, "left", "bottom")}
for gas, name, color, ls, mk in series:
    x, y, ha, va = lab[gas]
    ax.text(x, y, name, color=color, ha=ha, va=va, fontsize=8)
ax.set_xlim(*Z_XLIM)
ax.set_ylim(*Z_YLIM)
ax.set_xlabel("Pressure, $p$/bar")
ax.set_ylabel("Compression factor, $Z$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_03_z_p." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch01_03_z_p.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure/bar", "Carbon dioxide 320 K, Z", "Methane 300 K, Z", "Nitrogen 300 K, Z",
                "Helium 300 K, Z"])
    for p in [1.0] + [25.0 * k for k in range(1, 25)]:
        w.writerow([f"{p:.0f}"] + [f"{Z_at(g, ISO[g], p)[0]:.4f}" for g in ("CO2", "CH4", "N2", "He")])

val.add("s13-fig-z-alt", (
    "Graph of compression factor against pressure: carbon dioxide and methane dip well below 1, "
    "nitrogen barely, and helium rises above 1 from the start."))
val.add("s13-fig-z-long", (
    f"The horizontal axis shows pressure from {Z_XLIM[0]} to {Z_XLIM[1]} bar, the vertical axis "
    f"the compression factor from {Z_YLIM[0]} to {Z_YLIM[1]}. A dotted horizontal line marks "
    "Z = 1, the ideal gas. Each curve joins values at intervals of 25 bar, marked by symbols, "
    "and all four start at 1. The solid curve for carbon dioxide at "
    f"{T_co2:.0f} K falls steeply to {sig(zmin_co2, 3)} at {pmin_co2:.0f} bar and then climbs "
    f"to {sig(Z_at('CO2', ISO['CO2'], 600.0)[0], 3)} at 600 bar. The dashed curve for methane at "
    f"300 K falls to {sig(zmin_ch4, 3)} at {pmin_ch4:.0f} bar, crosses 1 near {sig(cross, 2)} bar "
    f"and reaches {sig(z600_ch4, 3)}. The dash-dot curve for nitrogen dips only to "
    f"{sig(zmin_n2, 3)} and rises to {sig(z600_n2, 3)}. The dotted curve for helium rises "
    f"along a nearly straight line to {sig(z600_he, 3)}."))

# Figure 2: B against T for nitrogen and argon
B_XLIM, B_YLIM = (100, 750), (-90, 40)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(0.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
bseries = [("N2", "nitrogen", GARNET, "-", "o"), ("Ar", "argon", BLUE, (0, (5, 2)), "s")]
for gas, name, color, ls, mk in bseries:
    ax.plot(TS, [b / CM3 for b in BT[gas]], color=color, lw=1.5, ls=ls, marker=mk, ms=3.5,
            mfc=color, mec=color)
    tb = TB[gas][0]
    # argon's tick starts below the zero line so that it clears the 400 K square (flag B2)
    ax.plot([tb, tb], [0, 7] if gas == "N2" else [-3.5, -10], color=color, lw=0.8)
ax.text(TB["N2"][0] + 4, 8, f"$T_\\mathrm{{B}}$ = {TB['N2'][0]:.0f} K", color=GARNET, ha="right",
        va="bottom", fontsize=7.5)
ax.text(TB["Ar"][0] - 4, -11, f"$T_\\mathrm{{B}}$ = {TB['Ar'][0]:.0f} K", color=BLUE, ha="left",
        va="top", fontsize=7.5)
ax.text(560, 24, "nitrogen", color=GARNET, ha="right", va="bottom", fontsize=8)
ax.text(600, 7, "argon", color=BLUE, ha="left", va="top", fontsize=8)
ax.set_xlim(*B_XLIM)
ax.set_ylim(*B_YLIM)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_03_b_t." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch01_03_b_t.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Nitrogen, B/(cm3 mol-1)", "Argon, B/(cm3 mol-1)"])
    for i, T in enumerate(TS):
        w.writerow([f"{T:.0f}", f"{BT['N2'][i] / CM3:.2f}", f"{BT['Ar'][i] / CM3:.2f}"])

val.add("s13-fig-b-alt", (
    "Graph of second virial coefficient against temperature: for nitrogen and argon B rises "
    "from large negative values and crosses zero at the Boyle temperature."))
val.add("s13-fig-b-long", (
    f"The horizontal axis shows temperature from {B_XLIM[0]} to {B_XLIM[1]} K, the vertical axis "
    f"the second virial coefficient from −{abs(B_YLIM[0])} to {B_YLIM[1]} cubic centimeters per mole. "
    "A dotted horizontal line marks B = 0. Both curves rise steeply at low temperature and "
    "flatten at high temperature. The solid curve with circles for nitrogen runs from "
    f"−{mag(BT['N2'][0] / CM3, 3)} at {TS[0]:.0f} K to {sig(BT['N2'][-1] / CM3, 3)} at "
    f"{TS[-1]:.0f} K and crosses zero at {TB['N2'][0]:.0f} K. The dashed curve with squares for "
    f"argon lies below it at every temperature, runs from −{mag(BT['Ar'][0] / CM3, 3)} to "
    f"{sig(BT['Ar'][-1] / CM3, 3)} and crosses zero at {TB['Ar'][0]:.0f} K."))
assert all(a < n for a, n in zip(BT["Ar"], BT["N2"]))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_\\{}~$"), (key, text)
    assert "^" not in text or key.endswith("-alt"), (key, text)
val.write()

print("B300 (cm3/mol):", {g: round(b / CM3, 2) for g, b in B300.items()})
print("CH4 B C:", B_ch4 / CM3, C_ch4 / CM3**2, " CO2 320 B:", B_co2_320 / CM3)
print("TB:", TB)
print("example: nid %.2f Z %.4f n %.2f Zm %.4f nm %.2f" % (ex_nid, ex_Z, ex_n, ex_Zm, ex_nm))
print("P2: nid %.1f Zv %.4f nv %.1f nm %.1f Zm %.4f" % (p2_nid, p2_Zv, p2_nv, p2_nm, p2_Zm))
print("cross %.1f; E5 TB %.1f; E4 Z %.5f Zm %.5f" % (cross, e5_TB, e4_Z, e4_Zm))
