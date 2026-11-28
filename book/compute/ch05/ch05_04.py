"""Section 5.4 Chemical potential and fugacity: every number, the figure and its data.

Writes compute/out/ch05_04.tex (values for the text, boxes, exercises, solutions, alt text and long
description) and figures/ch05_04_phi.{pdf,svg,csv}.

Registry values used (registry/data.json): the gas constant (k_B N_A); the NIST WebBook fluid
isotherms at 300 K of N2, CH4, H2, He and CO2 (p, amount density rho); the low-pressure isotherms
of N2 (for B, as Section 1.3 obtains it); the 300 K isotherms with molar enthalpy h and entropy s
of N2 and CO2 (species.<gas>.isotherm_300K_hs); the critical constants of Ar (van der Waals a, b
as Section 1.4 obtains them); the gas constant of each equation of state (species.<gas>.eos.R).

Methods, stated once:
  Z = p/(rho R_eos T), with the R of the equation of state that produced the densities
  (eos_R_note); everything a student computes uses the CODATA R.
  B at 300 K as Section 1.3 obtains it: for CH4, H2, He and CO2 the intercept of the parabola
  (Z - 1)/rho against rho through the 1, 25 and 50 bar points; for N2 the straight line through
  the 2-10 bar points of the low-pressure isotherm. Recomputed here and checked against the values
  Table 1.x prints (within 0.1 cm3 mol-1).
  ln phi by the integral (Eq. eq-ch05-fug-lnphi): trapezoids in (Z - 1)/p on the measured grid
  (1, 25, 50, ... bar), with the stretch from 0 to 1 bar taken from the limiting slope: the
  integrand at p = 0 is B' = B/(R_eos T). Used for N2, CH4, H2 and He, which stay in one phase at
  300 K. For N2 it agrees with the G route below to 2e-4 in ln phi up to 600 bar.
  ln phi by the G route (registry notes, flags_registry N1): G_m = h - T s on the hs isotherms,
  ln phi(p) = [G_m(p) - G_m(0.01 bar)]/(R_eos T) - ln(p/0.01 bar) + B' (0.01 bar), the last term
  being ln phi at the 0.01 bar reference (5e-5 for CO2). Used for every CO2 value: on the 25 bar
  grid the integral for CO2 is 0.18 percent low in phi at 50 bar and grows less accurate as Z falls
  steeply toward the vapor pressure (s54-co2-trapsat-pct at 67.1 bar).
Input conditions are chosen here, once, and reach the text through \\val. Where a problem gives a
rounded value, the answer is computed from the value as printed, so that a student who follows
the solution gets the printed answer. Intermediate steps of the worked example and the exercises
(B', the integrand y, ln phi, C - B^2, C') deliberately keep one guard digit beyond the figures
their inputs justify, so that the final answers are not double-rounded. P3 divides by the CODATA
RT, as a student would, not by the equation of state's R (a 2e-4 shift in ln phi; f is the same).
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
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (CODATA, exact: k_B N_A)
BAR = 1e5                   # Pa per bar
CM3 = 1e-6                  # m3 per cm3
LITRE = 1e-3                # m3 per L
T = 300.0                   # K, the temperature of every isotherm used here
P_STD = 1.0                 # bar, standard pressure

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def R_eos(gas):
    # v2 (PC-829): the stored H2 series rests on 8.3144598, not on the 8.314472 of the paper
    e = DATA["species"][gas]["eos"]
    return e.get("R_series", e["R"])


def mag(x, n=3):
    """|x| to n significant figures; the TeX source writes the sign."""
    return sig(abs(x), n)


def mant_exp(x, n=3):
    """x as (mantissa, exponent) strings with n significant figures; sign kept on the mantissa."""
    m, e = f"{x:.{n - 1}e}".split("e")
    return m, str(int(e))


val = Values("ch05_04")


def add_sci(key, x, n=3):
    m, e = mant_exp(x, n)
    val.add(key + "-mant", m.lstrip("-"))
    val.add(key + "-exp", e)


# ---------------------------------------------------------------------------------------
# Data: isotherms, B, the two routes to ln phi
# ---------------------------------------------------------------------------------------
def isotherm(gas):
    """(p/bar, rho/(mol m-3), Z, phase) of the 300 K isotherm, in order of pressure."""
    out = []
    for q in species(gas, "isotherm_300K"):
        rho = q["rho"] * 1000.0
        out.append((q["p"], rho, q["p"] * BAR / (rho * R_eos(gas) * T), q.get("phase", "")))
    return out


def Z_at(gas, p):
    hits = [r for r in isotherm(gas) if abs(r[0] - p) < 1e-9]
    assert len(hits) == 1, (gas, p)
    return hits[0][2]


def B_fit(gas):
    """B (m3 mol-1) and C (m6 mol-2) at 300 K as Section 1.3 obtains them."""
    if gas == "N2":
        pts = [q for q in species("N2", "low_pressure_isotherms") if abs(q["T"] - T) < 1e-9]
        assert len(pts) == 5
        rhos = np.array([q["rho"] * 1000.0 for q in pts])
        Zs = np.array([q["p"] * BAR / (q["rho"] * 1000.0 * R_eos("N2") * T) for q in pts])
        coef = np.polyfit(rhos, (Zs - 1) / rhos, 1)
    else:
        pts = [r for r in isotherm(gas) if r[0] <= 50.0 + 1e-9]
        assert len(pts) == 3 and all(r[3] in ("vapor", "supercritical") for r in pts)
        rhos = np.array([r[1] for r in pts])
        Zs = np.array([r[2] for r in pts])
        coef = np.polyfit(rhos, (Zs - 1) / rhos, 2)
    return coef[-1], coef[-2]


GASES = ("N2", "CH4", "H2", "He", "CO2")
BC = {g: B_fit(g) for g in GASES}
B = {g: BC[g][0] for g in GASES}
# Table 1.x (Section 1.3) prints B to one decimal; the values recomputed here must agree with it
_tab = {}
with open(os.path.join(ROOT, "compute", "out", "ch01_03.tex"), encoding="utf-8") as fh:
    for line in fh:
        if line.startswith("\\opchemsetval{s13-tab-b-"):
            k, v = line.strip()[len("\\opchemsetval{s13-tab-b-"):-1].split("}{")
            _tab[k] = float(v)
        elif line.startswith("\\opchemsetval{s13-tb-n2}{"):  # v2 (PC-395): Boyle T of Section 1.3
            TB_N2_S13 = line.strip()[len("\\opchemsetval{s13-tb-n2}{"):-1]
# Student-facing numbers use B as Table 1.x prints it; the recomputed values must agree with it to
# within 0.1 cm3 mol-1 (v1 got 14.5 for hydrogen against the printed 14.6, because it reduced the
# H2 densities with the paper's 8.314472; with the series' own R_series, v2 PC-829, it gets 14.58).
B_PR = {}                                         # cm3 mol-1, as printed in Table 1.x
for g in GASES:
    assert abs(B[g] / CM3 - _tab[g.lower()]) < 0.1, (g, B[g] / CM3, _tab[g.lower()])
    B_PR[g] = _tab[g.lower()]
B_PR["Ar"] = _tab["ar"]       # argon only for the van der Waals exercise, compared with Table 1.x


def Bprime(gas):
    """Limiting slope B' = B/(R_eos T) in bar-1 (for the data routes)."""
    return B[gas] / (R_eos(gas) * T) * BAR


def lnphi_trap(gas, pmax=600.0, keep=None):
    """Cumulative trapezoid integral of (Z - 1)/p from 0 to each grid pressure up to pmax.
    Returns lists p, y (integrand, bar-1), lnphi. keep: optional set of pressures to retain."""
    rows = [r for r in isotherm(gas) if r[0] <= pmax + 1e-9]
    assert all(r[3] in ("vapor", "supercritical") for r in rows), gas
    if keep is not None:
        rows = [r for r in rows if any(abs(r[0] - k) < 1e-9 for k in keep)]
    ps = [0.0] + [r[0] for r in rows]
    ys = [Bprime(gas)] + [(r[2] - 1) / r[0] for r in rows]
    ln = [0.0]
    for i in range(1, len(ps)):
        ln.append(ln[-1] + 0.5 * (ys[i - 1] + ys[i]) * (ps[i] - ps[i - 1]))
    return ps, ys, ln


def lnphi_G(gas, p, phase=None):
    """ln phi from G_m = h - T s, referred to 0.01 bar, plus ln phi(0.01 bar) = B' (0.01 bar)."""
    rows = species(gas, "isotherm_300K_hs")
    G = lambda q: q["h"] * 1000.0 - T * q["s"]
    ref = [q for q in rows if abs(q["p"] - 0.01) < 1e-12][0]
    hit = [q for q in rows if abs(q["p"] - p) < 1e-9 and (phase is None or q["phase"] == phase)]
    assert len(hit) == 1, (gas, p)
    return ((G(hit[0]) - G(ref)) / (R_eos(gas) * T) - math.log(p / ref["p"])
            + Bprime(gas) * ref["p"])


TRAP = {g: lnphi_trap(g) for g in ("N2", "CH4", "H2", "He")}


def phi_trap(gas, p):
    ps, _, ln = TRAP[gas]
    i = [k for k, q in enumerate(ps) if abs(q - p) < 1e-9][0]
    return math.exp(ln[i])


# the two routes agree for nitrogen on the 25 bar grid
for p_, l_ in zip(TRAP["N2"][0][1:], TRAP["N2"][2][1:]):
    assert abs(l_ - lnphi_G("N2", p_)) < 2e-4, (p_, l_, lnphi_G("N2", p_))
dev_routes_n2 = max(abs(l_ - lnphi_G("N2", p_)) for p_, l_ in zip(TRAP["N2"][0][1:], TRAP["N2"][2][1:]))
# grid check for every integrated gas: halving the grid (50 bar steps) changes phi(600) little
GRID_ERR = {}
for g in TRAP:
    keep = [1.0] + [50.0 * k for k in range(1, 13)]
    coarse = lnphi_trap(g, keep=keep)[2][-1]
    GRID_ERR[g] = abs(TRAP[g][2][-1] - coarse) / 3     # Richardson estimate of the fine-grid error
    assert GRID_ERR[g] < 3e-3, (g, GRID_ERR[g])

# ---------------------------------------------------------------------------------------
# Lead: carbon dioxide at 300 K and 50 bar (G route)
# ---------------------------------------------------------------------------------------
lead_p = 50.0
lead_phi = math.exp(lnphi_G("CO2", lead_p, "vapor"))
val.add("s54-T", "300")
val.add("s54-n2-TB", TB_N2_S13)                     # v2 (PC-395), from Section 1.3
val.add("s54-lead-p", f"{lead_p:.1f}")
val.add("s54-lead-f", sig(lead_phi * lead_p, 3))
val.add("s54-lead-pct", f"{100 * (1 - lead_phi):.0f}")
assert 0.20 < 1 - lead_phi < 0.30   # the 5.4 opener says "as though a quarter of its pressure were missing" (OS, 2.1.1)
val.add("s54-lead-rtlnphi", mag(R * T * math.log(lead_phi) / 1000, 2))   # kJ mol-1, negative
_psat = sorted(set(q["p"] for q in species("CO2", "isotherm_300K_hs") if q["phase"] == "liquid"))[0]
assert any(q["p"] == _psat and q["phase"] == "vapor" for q in species("CO2", "isotherm_300K_hs"))
val.add("s54-co2-psat", sig(_psat, 3))
assert lead_p < _psat
# the integral on the 25 bar grid would give (for the note): CO2 not integrated in the book
ps_c = [0.0, 1.0, 25.0, 50.0]
ys_c = [Bprime("CO2")] + [(Z_at("CO2", q) - 1) / q for q in ps_c[1:]]
ln_c = sum(0.5 * (ys_c[i - 1] + ys_c[i]) * (ps_c[i] - ps_c[i - 1]) for i in range(1, 4))
co2_trap_low_pct = 100 * (1 - math.exp(ln_c) / lead_phi)
# the same integral up to the vapor pressure, against the G route there (vapor side)
ps_s = ps_c + [_psat]
ys_s = ys_c + [([r[2] for r in isotherm("CO2") if abs(r[0] - _psat) < 1e-9 and r[3] == "vapor"][0]
                - 1) / _psat]
ln_s = sum(0.5 * (ys_s[i - 1] + ys_s[i]) * (ps_s[i] - ps_s[i - 1]) for i in range(1, len(ps_s)))
co2_trapsat_pct = 100 * (1 - math.exp(ln_s - lnphi_G("CO2", _psat, "vapor")))
assert co2_trapsat_pct > 3 * co2_trap_low_pct
val.add("s54-co2-trapsat-pct", sig(co2_trapsat_pct, 1))

# ---------------------------------------------------------------------------------------
# Chemical potential of an ideal gas: two vessels of nitrogen
# ---------------------------------------------------------------------------------------
v_p1, v_p2 = 10.0, 2.00
v_dmu = R * T * math.log(v_p1 / v_p2) / 1000          # kJ mol-1
val.add("s54-v-p1", "10.0")
val.add("s54-v-p2", "2.00")
val.add("s54-v-dmu", sig(v_dmu, 3))
val.add("s54-v-RT", sig(R * T / 1000, 4))            # kJ mol-1
val.add("s54-v-ratio", sig(v_p1 / v_p2, 3))
val.add("s54-ln10", sig(R * T * math.log(10.0) / 1000, 3))     # kJ mol-1 per tenfold pressure
val.add("s54-pstd", "1")                                        # bar, p° (definition)
TOL = 0.01                        # the tolerance used for s54-fig-ch4-agree below
val.add("s54-fig-tol", sig(100 * TOL, 1))                       # percent
val.add("s54-ex-pa", "1")         # bar: the measured pressures used in the worked example
val.add("s54-ex-pb", "25")
val.add("s54-ex-pc", "50")
val.add("s54-e5-phi", "0.990")    # 1 - 1.0 percent
val.add("s54-p1-dp2", "50")       # bar: the spacing in part (b) of the nitrogen problem
val.add("s54-p1-pneg", "75")      # bar: the last pressure with Z < 1 in the nitrogen problem

# ---------------------------------------------------------------------------------------
# Fugacity near p°: carbon dioxide at 1 bar (G route) and the standard state
# ---------------------------------------------------------------------------------------
co2_phi1 = math.exp(lnphi_G("CO2", 1.0))
co2_RTlnphi1 = R * T * math.log(co2_phi1)               # J mol-1
val.add("s54-co2-phi1", f"{co2_phi1:.4f}")
val.add("s54-co2-rtlnphi1", mag(co2_RTlnphi1, 2))      # negative; sign in TeX
assert co2_RTlnphi1 < 0
# where the real gas reaches mu°: p phi(p) = p°; first-order virial, accurate at 1 bar
Bp_co2 = B_PR["CO2"] * CM3 / (R * T) * BAR             # bar-1, from the printed B
p_std = P_STD
for _ in range(50):
    p_std = P_STD / math.exp(Bp_co2 * p_std)
Z_std = 1 + Bp_co2 * p_std
vm_short = 1 - Z_std * P_STD / p_std                   # fraction below RT/p°
val.add("s54-co2-pstd", f"{p_std:.3f}")
val.add("s54-co2-vmshort-pct", sig(100 * vm_short, 2))
assert abs(math.log(co2_phi1) - Bp_co2) < 2e-4         # the virial form is accurate here

# ---------------------------------------------------------------------------------------
# Nitrogen: phi stays near 1 although Z crosses 1 earlier (integral)
# ---------------------------------------------------------------------------------------
psN, ysN, lnN = TRAP["N2"]
iN = int(np.argmin(lnN[1:])) + 1
val.add("s54-n2-phimin", f"{math.exp(lnN[iN]):.4f}")
val.add("s54-n2-pmin", f"{psN[iN]:.0f}")


def crossing(ps, ys):
    for a, b, ya, yb in zip(ps, ps[1:], ys, ys[1:]):
        if a > 0 and ya < 0 <= yb:
            return a + (b - a) * (-ya) / (yb - ya)
    raise ValueError


def crossing_lnphi(ps, ys, ln):
    """Where ln phi = 0 under the trapezoid model: y linear between grid points, so ln phi is
    quadratic there, ln(a) + ya t + (yb - ya) t^2 / (2 (b - a)) with t = p - a."""
    for a, b, ya, yb, la, lb in zip(ps, ps[1:], ys, ys[1:], ln, ln[1:]):
        if a > 0 and la < 0 <= lb:
            k = (yb - ya) / (2 * (b - a))
            t = (-ya + math.sqrt(ya * ya - 4 * k * la)) / (2 * k)
            assert 0 <= t <= b - a
            return a + t
    raise ValueError


pZ1 = crossing(psN, ysN)              # (Z - 1)/p changes sign where Z = 1 (y linear: exact)
pphi1 = crossing_lnphi(psN, ysN, lnN)  # ln phi changes sign where phi = 1
val.add("s54-n2-pz1", f"{pZ1:.0f}")
val.add("s54-n2-pphi1", f"{pphi1:.0f}")
assert pphi1 > pZ1 + 20

# ---------------------------------------------------------------------------------------
# Figure: phi against p for methane, nitrogen and hydrogen at 300 K
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XLIM, YLIM = (0, 600), (0.6, 1.6)
OPEN_P = (130.0, 270.0, 420.0, 570.0)    # bar: where the open symbols sit on the dashed lines
series = [("H2", "hydrogen", GARNET, "o"), ("N2", "nitrogen", BLUE, "s"),
          ("CH4", "methane", DGOLD, "^")]
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.text(595, 1.0 + 0.02, "ideal gas", ha="right", va="bottom", fontsize=7.5, color=SLATEB)
pv = np.linspace(0, 600, 301)
for gas, name, color, mk in series:
    ps, _, ln = TRAP[gas]
    ax.plot(ps, np.exp(ln), color=color, lw=1.4, ls="-", marker=mk, ms=2.8, mfc=color, mec=color,
            zorder=3)
    ax.plot(pv, np.exp(Bprime(gas) * pv), color=color, lw=0.9, ls=(0, (4, 2)), zorder=2)
    # open symbols of the gas's own shape on its dashed line, off the 25 bar grid of the data,
    # so that each dashed line can be paired with its gas without color (grayscale print)
    pm = np.array([p for p in OPEN_P if YLIM[0] < math.exp(Bprime(gas) * p) < YLIM[1]])
    ax.plot(pm, np.exp(Bprime(gas) * pm), ls="none", marker=mk, ms=3.6, mfc="white", mec=color,
            mew=0.9, zorder=4)
lab = {"H2": (330, 1.36, "right", "bottom"), "N2": (400, 1.18, "center", "center"),
       "CH4": (595, 0.80, "right", "bottom")}
for gas, name, color, mk in series:
    x, y, ha, va = lab[gas]
    ax.text(x, y, name, color=color, ha=ha, va=va, fontsize=8)
ax.text(15, 1.55, "dashed, open symbols:\nfrom $B$ alone", color=SLATE, ha="left", va="top",
        fontsize=7.5)
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xlabel("Pressure, $p$/bar")
ax.set_ylabel("Fugacity coefficient, $\\varphi$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch05_04_phi." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch05_04_phi.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure/bar", "Hydrogen, phi", "Hydrogen, phi from B", "Nitrogen, phi",
                "Nitrogen, phi from B", "Methane, phi", "Methane, phi from B"])
    for i, p in enumerate(TRAP["N2"][0]):
        row = [f"{p:g}"]
        for g in ("H2", "N2", "CH4"):
            assert abs(TRAP[g][0][i] - p) < 1e-9
            row += [f"{math.exp(TRAP[g][2][i]):.4f}", f"{math.exp(Bprime(g) * p):.4f}"]
        w.writerow(row)

phi600 = {g: phi_trap(g, 600.0) for g in ("H2", "N2", "CH4", "He")}
psM, ysM, lnM = TRAP["CH4"]
iM = int(np.argmin(lnM[1:])) + 1
phimin_ch4, pmin_ch4 = math.exp(lnM[iM]), psM[iM]
# the B-alone line stays within 1% of the data up to (methane), stated in the caption/long desc.
p_agree = {}
for g in ("H2", "N2", "CH4"):
    ps, _, ln = TRAP[g]
    # the largest grid pressure up to which every point agrees within TOL
    last = 0.0
    for p, l in zip(ps, ln):
        if abs(math.exp(Bprime(g) * p) / math.exp(l) - 1) <= TOL:
            last = p
        else:
            break
    p_agree[g] = last
val.add("s54-fig-ch4-agree", f"{p_agree['CH4']:.0f}")
val.add("s54-fig-h2-600", sig(phi600["H2"], 3))
val.add("s54-fig-n2-600", sig(phi600["N2"], 3))
val.add("s54-fig-ch4-600", sig(phi600["CH4"], 3))
val.add("s54-fig-ch4-min", sig(phimin_ch4, 3))
val.add("s54-fig-ch4-pmin", f"{pmin_ch4:.0f}")
_grid = TRAP["N2"][0]
_steps = {round(b - a, 9) for a, b in zip(_grid[2:], _grid[3:])}
assert len(_steps) == 1 and all(TRAP[g][0] == _grid for g in ("H2", "CH4"))
fig_dp, fig_plow = _steps.pop(), _grid[1]          # bar: the grid spacing; the lowest measured p
val.add("s54-fig-dp", f"{fig_dp:g}")
val.add("s54-fig-plow", f"{fig_plow:g}")
val.add("s54-fig-alt", (
    "Graph of fugacity coefficient against pressure at 300 K: methane falls below 1, hydrogen "
    "rises above 1, and nitrogen stays near 1 before rising."))
val.add("s54-fig-long", (
    f"The horizontal axis shows pressure from {XLIM[0]} to {XLIM[1]} bar, the vertical axis the "
    f"fugacity coefficient from {YLIM[0]} to {YLIM[1]}. A dotted horizontal line marks 1, the "
    f"ideal gas. Each solid curve joins values every {fig_dp:g} bar, marked by filled symbols, "
    "and starts at 1. "
    "Hydrogen (circles) rises, bending slightly upward, to "
    f"{sig(phi600['H2'], 3)} at 600 bar. Nitrogen (squares) dips only to "
    f"{math.exp(lnN[iN]):.4f} near {psN[iN]:.0f} bar, crosses 1 near {pphi1:.0f} bar and "
    f"reaches {sig(phi600['N2'], 3)}. Methane (triangles) falls to {sig(phimin_ch4, 3)} near "
    f"{pmin_ch4:.0f} bar and climbs back to {sig(phi600['CH4'], 3)}. A thin dashed line with open "
    "symbols of the same shape gives each gas's value from the second virial coefficient alone. It "
    "follows the solid curve at low pressure, then departs; for methane it falls far "
    f"below the data above about {p_agree['CH4']:.0f} bar, for nitrogen it keeps falling slowly "
    "while the data turn upward, and for hydrogen it runs slightly below the data."))

# ---------------------------------------------------------------------------------------
# Worked example: methane at 300 K and 50.0 bar (the cylinder of Section 1.3)
# ---------------------------------------------------------------------------------------
ex_p = 50.0
ex_RT_L = R * T / (BAR * LITRE)                       # L bar mol-1
ex_RT_L_pr = float(sig(ex_RT_L, 4))
ex_B_L = B_PR["CH4"] * CM3 / LITRE                    # L mol-1, as printed (to 3 s.f.)
ex_Bp = ex_B_L / ex_RT_L_pr                           # bar-1
ex_Bp_pr = float(f"{ex_Bp:.3e}")                      # printed as -1.692e-3 (one guard digit)
ex_lnphiB = float(mag(ex_Bp_pr * ex_p, 3)) * -1       # as printed (-0.0846)
ex_phiB = math.exp(ex_lnphiB)
val.add("s54-ex-p", "50.0")
val.add("s54-ex-RT", sig(ex_RT_L, 4))
val.add("s54-ex-B", mag(B_PR["CH4"], 3))              # cm3 mol-1, negative
val.add("s54-ex-B-L", mag(ex_B_L, 3))                 # L mol-1, negative
add_sci("s54-ex-Bp", ex_Bp_pr, 4)                     # bar-1, negative
assert ex_lnphiB < 0
val.add("s54-ex-lnphiB", mag(ex_lnphiB, 3))
val.add("s54-ex-phiB", f"{ex_phiB:.3f}")
# f = e^(printed ln phi) p: phi rounded to three decimals times 50.0 bar always lands on a tie
val.add("s54-ex-fB", sig(ex_phiB * ex_p, 3))
# trapezoids from the printed integrand values, in units of 1e-3 bar-1
ex_ps = [0.0, 1.0, 25.0, 50.0]
assert [float(dict(val.items)[k]) for k in ("s54-ex-pa", "s54-ex-pb", "s54-ex-pc")] == ex_ps[1:]
ex_Z = {q: Z_at("CH4", q) for q in ex_ps[1:]}
# the integrand from Z as printed (five decimals), as a student computes it
ex_y = [ex_Bp_pr * 1e3] + [float(f"{(float(f'{ex_Z[q]:.5f}') - 1) / q * 1e3:.4f}")
                           for q in ex_ps[1:]]
for q in ex_ps[1:]:
    val.add(f"s54-ex-Z{q:.0f}", f"{ex_Z[q]:.5f}")
for k, y in zip(("0", "1", "25", "50"), ex_y):
    val.add(f"s54-ex-y{k}", mag(y, 4))               # negative, in 1e-3 bar-1
assert all(y < 0 for y in ex_y)
# each y printed to 4 decimals of 1e-3; check that the printed Z gives the printed y
for q, y in zip(ex_ps[1:], ex_y[1:]):
    assert abs(float(f"{ex_Z[q]:.5f}") - 1 - y * 1e-3 * q) < 1e-5 * q + 1e-5
ex_A = [0.5 * (ex_y[i - 1] + ex_y[i]) * (ex_ps[i] - ex_ps[i - 1]) * 1e-3 for i in range(1, 4)]
ex_A_pr = [float(f"{a:.4f}") for a in ex_A]
ex_lnphiT = sum(ex_A_pr)
ex_phiT = math.exp(ex_lnphiT)
for k, a in zip(("a", "b", "c"), ex_A_pr):
    val.add(f"s54-ex-A{k}", f"{abs(a):.4f}")          # negative
val.add("s54-ex-lnphiT", f"{abs(ex_lnphiT):.4f}")    # negative
val.add("s54-ex-phiT", f"{ex_phiT:.3f}")
val.add("s54-ex-fT", sig(ex_phiT * ex_p, 3))          # from the printed ln phi, as s54-ex-fB
assert abs(ex_lnphiT - TRAP["CH4"][2][3]) < 2e-4      # agrees with the unrounded integral
val.add("s54-ex-diff-pct", sig(100 * abs(ex_phiB / ex_phiT - 1), 1))
# real-gas share of mu against the ideal-gas term
ex_RTkJ = R * T / 1000
ex_rtlnphi = ex_RTkJ * ex_lnphiT
ex_rtlnp = ex_RTkJ * math.log(ex_p / P_STD)
val.add("s54-ex-RTkJ", sig(ex_RTkJ, 4))
val.add("s54-ex-rtlnphi", mag(ex_rtlnphi, 2))        # negative, kJ mol-1
val.add("s54-ex-rtlnp", sig(ex_rtlnp, 3))
val.add("s54-ex-share-pct", sig(100 * abs(ex_rtlnphi) / ex_rtlnp, 1))
# Your turn: hydrogen at 50.0 bar from B as printed
yt_B_L = B_PR["H2"] * CM3 / LITRE
yt_lnphi = yt_B_L / ex_RT_L_pr * ex_p
yt_phi = math.exp(yt_lnphi)
val.add("s54-yt-B", sig(B_PR["H2"], 3))
val.add("s54-yt-phi", f"{yt_phi:.3f}")
val.add("s54-yt-f", sig(float(f"{yt_phi:.3f}") * ex_p, 3))
val.add("s54-yt-phiT", f"{phi_trap('H2', ex_p):.3f}")
assert yt_phi > 1

# Misconception: methane at 50 bar, f against p/Z
mc_Z = ex_Z[50.0]
val.add("s54-mc-Z", sig(mc_Z, 3))
val.add("s54-mc-pZ", sig(ex_p / float(sig(mc_Z, 3)), 3))
val.add("s54-mc-f", sig(ex_phiT * ex_p, 3))
assert ex_p / mc_Z > ex_p > ex_phiT * ex_p

# ---------------------------------------------------------------------------------------
# In practice: hydrogen at 600 bar and 300 K
# ---------------------------------------------------------------------------------------
ip_p = 600.0
ip_phi = phi_trap("H2", ip_p)
ip_Z = Z_at("H2", ip_p)
val.add("s54-ip-p", f"{ip_p:.0f}")
val.add("s54-ip-Z", sig(ip_Z, 3))
val.add("s54-ip-phi", sig(ip_phi, 3))
val.add("s54-ip-f", sig(float(sig(ip_phi, 3)) * ip_p, 3))
val.add("s54-ip-rtlnphi", sig(R * T * math.log(ip_phi) / 1000, 2))     # kJ mol-1
val.add("s54-ip-rtlnp", sig(R * T * math.log(ip_p / P_STD) / 1000, 3))
val.add("s54-ip-rtlnf", sig(R * T * math.log(ip_phi * ip_p / P_STD) / 1000, 3))
val.add("s54-ip-pct", f"{100 * (ip_phi - 1):.0f}")
# methane in a natural-gas cylinder at 200 bar (the pressure of Section 1.3's In practice text)
cng_p = 200.0
cng_phi = phi_trap("CH4", cng_p)
val.add("s54-cng-p", f"{cng_p:.0f}")
val.add("s54-cng-phi", sig(cng_phi, 3))
val.add("s54-cng-f", sig(float(sig(cng_phi, 3)) * cng_p, 3))
val.add("s54-cng-rtlnphi", mag(R * T * math.log(cng_phi) / 1000, 2))   # negative, kJ mol-1
# the text says CO2 at 50 bar has "about the same" real-gas share as this methane
assert abs(math.log(cng_phi) - math.log(lead_phi)) * R * T / 1000 < 0.05
assert GRID_ERR["H2"] < 1e-3

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
RT = R * T                      # J mol-1
RT_cm3bar = RT * 10.0           # cm3 bar mol-1 (1 J = 10 cm3 bar)
val.add("s54-R5", sig(R, 5))
val.add("s54-RTcm3", "{:,}".format(int(round(RT_cm3bar))).replace(",", "{,}"))

# E1 ideal-gas chemical potential: nitrogen compressed from 1.00 to 200 bar; a vessel at
# mu - mu° = 10.0 kJ mol-1
e1_p1, e1_p2, e1_dmu2 = 1.00, 200.0, 10.0
e1_dmu = RT * math.log(e1_p2 / e1_p1) / 1000
e1_x = float(sig(e1_dmu2 / float(sig(RT / 1000, 4)), 4))   # 10.0 / RT as printed (2.494)
e1_pB = P_STD * math.exp(e1_x)
val.add("s54-e1-p1", "1.00")
val.add("s54-e1-p2", "200")
val.add("s54-e1-dmu", sig(e1_dmu, 3))
val.add("s54-e1-ln", sig(math.log(e1_p2 / e1_p1), 4))
val.add("s54-e1-mu2", "10.0")
val.add("s54-e1-x", f"{e1_x:.3f}")
val.add("s54-e1-pB", sig(e1_pB, 3))
assert e1_pB < e1_p2

# E2 phi and f of nitrogen, helium and carbon dioxide at 300 K and 10.0 bar from Table 1.x
e2_p = 10.0
val.add("s54-e2-p", "10.0")
for g in ("N2", "He", "CO2"):
    ln = B_PR[g] / RT_cm3bar * e2_p
    ph = math.exp(ln)
    k = g.lower()
    val.add(f"s54-e2-{k}-B", mag(B_PR[g], 4 if abs(B_PR[g]) >= 100 else 3 if abs(B_PR[g]) >= 10 else 2))
    val.add(f"s54-e2-{k}-ln", mag(ln, 3))
    val.add(f"s54-e2-{k}-phi", f"{ph:.4f}")
    val.add(f"s54-e2-{k}-f", f"{ph * e2_p:.2f}")

# E3 the real-gas term for nitrogen at p°
e3_ln = B_PR["N2"] / RT_cm3bar * P_STD
m, e = mant_exp(e3_ln, 2)
e3_rt = int(round(RT)) * float(f"{m}e{e}")                 # printed RT times printed ln phi
val.add("s54-e3-ln-mant", m.lstrip("-"))
val.add("s54-e3-ln-exp", e)
val.add("s54-e3-rt", mag(e3_rt, 2))                         # J mol-1, negative
val.add("s54-e3-pct", sig(100 * abs(e3_ln), 2))             # phi below 1 by this percent
val.add("s54-e3-RT", f"{int(round(RT))}")                 # v2 (D25): ungrouped below 10,000

# E4 argon as a van der Waals gas at 300 K and 20.0 bar (a, b as Section 1.4 obtains them)
R_L = R / (BAR * LITRE)                                    # L bar K-1 mol-1
Tc_ar, pc_ar = round(species("Ar", "Tc"), 2), round(species("Ar", "pc"), 2)
a_ar = 27 * R_L**2 * Tc_ar**2 / (64 * pc_ar)
b_ar = R_L * Tc_ar / (8 * pc_ar)
a_pr, b_pr = float(f"{a_ar:.4f}"), float(f"{b_ar:.4f}")    # as Table 1.x of Section 1.4 prints them
e4_p = 20.0
e4_RT = float(sig(R_L * T, 4))                             # L bar mol-1
e4_aRT = a_pr / e4_RT
e4_B = b_pr - e4_aRT                                       # L mol-1
e4_ln = e4_B * e4_p / e4_RT
e4_phi = math.exp(e4_ln)
e4_TB = a_pr / (R_L * b_pr)
e4_Bm_ln = B_PR["Ar"] * CM3 / LITRE * e4_p / e4_RT
val.add("s54-e4-a", f"{a_pr:.4f}")
val.add("s54-e4-b", f"{b_pr:.4f}")
val.add("s54-e4-p", "20.0")
val.add("s54-e4-RT", sig(e4_RT, 4))
val.add("s54-e4-aRT", f"{e4_aRT:.4f}")
val.add("s54-e4-B", f"{abs(e4_B):.4f}")                    # negative
val.add("s54-e4-Bcm3", f"{abs(e4_B) * 1000:.1f}")
val.add("s54-e4-ln", mag(e4_ln, 3))
val.add("s54-e4-phi", f"{e4_phi:.3f}")
val.add("s54-e4-Rl", sig(R_L, 5))                         # 0.083145, as Sections 1.4 and 5.2 print it (flag C11)
assert f"{a_pr / (float(sig(R_L, 5)) * b_pr):.0f}" == f"{e4_TB:.0f}"
val.add("s54-e4-TB", f"{e4_TB:.0f}")
val.add("s54-e4-Bm", mag(B_PR["Ar"], 3))
val.add("s54-e4-phim", f"{math.exp(e4_Bm_ln):.3f}")
assert e4_B < 0 and e4_TB > T

# E5 methane: the pressure at which f falls 1.0% below p (first order)
e5_pct = 1.0
e5_ln = math.log(1 - e5_pct / 100)
e5_p = e5_ln / ex_Bp_pr
val.add("s54-e5-pct", "1.0")
val.add("s54-e5-ln", f"{abs(e5_ln):.5f}")
val.add("s54-e5-p", sig(e5_p, 2))
assert abs(math.exp(e5_ln) - 0.99) < 1e-12

# E6 methane at 100 bar: B' alone, B' and C', and the measured value
e6_p = 100.0
C_ch4_pr = float(sig(BC["CH4"][1] / CM3**2, 2))          # cm6 mol-2, as Section 1.3 prints it
e6_Bp = B_PR["CH4"] / RT_cm3bar                           # bar-1
e6_Cp = (C_ch4_pr - B_PR["CH4"]**2) / RT_cm3bar**2        # bar-2
e6_t1 = e6_Bp * e6_p
e6_t2 = e6_Cp * e6_p**2 / 2
e6_phi1 = math.exp(e6_t1)
e6_phi2 = math.exp(float(f"{e6_t1:.4f}") + float(f"{e6_t2:.4f}"))
e6_phim = phi_trap("CH4", e6_p)
val.add("s54-e6-p", f"{e6_p:.0f}")
val.add("s54-e6-C", f"{int(C_ch4_pr)}")                   # v2 (D25)
val.add("s54-e6-B", mag(B_PR["CH4"], 3))
val.add("s54-e6-Bsq", f"{int(round(B_PR['CH4']**2))}")    # v2 (D25)
add_sci("s54-e6-Cp", e6_Cp, 3)
val.add("s54-e6-Cp-sign", "-" if e6_Cp < 0 else "")
val.add("s54-e6-t1", f"{abs(e6_t1):.4f}")                 # negative
val.add("s54-e6-t2", f"{abs(e6_t2):.4f}")
val.add("s54-e6-t2-sign", "-" if e6_t2 < 0 else "+")
val.add("s54-e6-phi1", f"{e6_phi1:.3f}")
val.add("s54-e6-phi2", f"{e6_phi2:.3f}")
val.add("s54-e6-ln2", f"{abs(float(f'{e6_t1:.4f}') + float(f'{e6_t2:.4f}')):.4f}")   # negative
val.add("s54-e6-CmB2", sig(C_ch4_pr - B_PR["CH4"]**2, 3))
val.add("s54-e6-gap", sig(100 * (e6_phi2 - e6_phi1) / (e6_phim - e6_phi1), 1))
val.add("s54-e6-phim", f"{e6_phim:.3f}")
val.add("s54-e6-RTsq", sig(RT_cm3bar**2 / 1e8, 4))        # in units of 1e8 cm6 bar2 mol-2
assert abs(e6_phi2 - e6_phim) < abs(e6_phi1 - e6_phim)

# P1 nitrogen at 200 bar by trapezoids, all points and every second point dropped; G route
p1_pmax = 200.0
p1_ps, p1_ys, p1_ln = lnphi_trap("N2", pmax=p1_pmax)
# Z printed to six decimals; the integrand is computed from the printed Z, as a student does
p1_Z_pr = [None] + [float(f"{Z_at('N2', p):.6f}") for p in p1_ps[1:]]
p1_y_pr = [float(f"{p1_ys[0] * 1e4:.3f}")] + [float(f"{(z - 1) / p * 1e4:.3f}")
                                             for z, p in zip(p1_Z_pr[1:], p1_ps[1:])]
add_sci("s54-p1-Bp", p1_y_pr[0] * 1e-4, 4)
for i, p in enumerate(p1_ps):
    if i > 0:
        val.add(f"s54-p1-Z{p:.0f}", f"{p1_Z_pr[i]:.6f}")
    val.add(f"s54-p1-y{p:.0f}", ("-" if p1_y_pr[i] < 0 else "") + f"{abs(p1_y_pr[i]):.3f}")
p1_A = [0.5 * (p1_y_pr[i - 1] + p1_y_pr[i]) * (p1_ps[i] - p1_ps[i - 1]) * 1e-4
        for i in range(1, len(p1_ps))]
p1_A_pr = [float(f"{a:.5f}") for a in p1_A]
for i, a in enumerate(p1_A_pr):
    val.add(f"s54-p1-A{i}", ("-" if a < 0 else "") + f"{abs(a):.5f}")
p1_lnphi = sum(p1_A_pr)
val.add("s54-p1-lnphi", f"{p1_lnphi:.5f}")
val.add("s54-p1-phi", f"{math.exp(p1_lnphi):.4f}")
val.add("s54-p1-f", sig(math.exp(p1_lnphi) * p1_pmax, 4))
val.add("s54-p1-neg", f"{abs(sum(a for a in p1_A_pr if a < 0)):.5f}")
val.add("s54-p1-pos", f"{sum(a for a in p1_A_pr if a > 0):.5f}")
# every second point dropped: keep 0, 1, 50, 100, 150, 200 bar
keep_idx = [0, 1] + [i for i, p in enumerate(p1_ps) if p >= 50 and abs(p % 50) < 1e-9]
c_ps = [p1_ps[i] for i in keep_idx]
c_ys = [p1_y_pr[i] for i in keep_idx]
c_A = [float(f"{0.5 * (c_ys[i - 1] + c_ys[i]) * (c_ps[i] - c_ps[i - 1]) * 1e-4:.5f}")
       for i in range(1, len(c_ps))]
p1_lnc = sum(c_A)
for i, a in enumerate(c_A):
    val.add(f"s54-p1-c{i}", ("-" if a < 0 else "") + f"{abs(a):.5f}")
val.add("s54-p1-lnc", f"{p1_lnc:.5f}")
val.add("s54-p1-phic", f"{math.exp(p1_lnc):.4f}")
p1_G = math.exp(lnphi_G("N2", p1_pmax))
val.add("s54-p1-phiG", f"{p1_G:.4f}")
val.add("s54-p1-n", str(len(p1_ps) - 1))
val.add("s54-p1-nc", str(len(c_ps) - 1))
assert abs(math.exp(p1_lnphi) - p1_G) < 2e-4
# the pressures of the problem, for the text: p1-pp1 ... p1-pp9 (measured), c-pressures (part b)
for i, p in enumerate(p1_ps[1:], 1):
    val.add(f"s54-p1-pp{i}", f"{p:.0f}")
for i, p in enumerate(c_ps):
    val.add(f"s54-p1-cp{i}", f"{p:.0f}")
val.add("s54-p1-pmax", f"{p1_pmax:.0f}")
assert len(p1_ps) == 10 and len(c_ps) == 6
assert float(dict(val.items)["s54-p1-dp2"]) == c_ps[3] - c_ps[2]
assert max(p for p, y in zip(p1_ps, p1_y_pr) if y < 0) == float(dict(val.items)["s54-p1-pneg"])
assert sum(1 for a in p1_A_pr if a < 0) == 4

# P2 p(Vm - b) = RT: ln phi = bp/RT; hydrogen with b = B(300 K) at 600 bar
p2_b = B_PR["H2"]
p2_ln = p2_b * ip_p / RT_cm3bar
val.add("s54-p2-b", sig(p2_b, 3))
val.add("s54-p2-p", f"{ip_p:.0f}")
val.add("s54-p2-ln", sig(p2_ln, 3))
val.add("s54-p2-phi", sig(math.exp(p2_ln), 3))
val.add("s54-p2-pct", sig(100 * abs(math.exp(p2_ln) / float(sig(ip_phi, 3)) - 1), 1))
val.add("s54-p2-Z", sig(1 + p2_b * ip_p / RT_cm3bar, 3))

# P3 carbon dioxide at 50.0 bar from tabulated h and s (the G route)
hs = species("CO2", "isotherm_300K_hs")
q0 = [q for q in hs if abs(q["p"] - 0.01) < 1e-12][0]
q1 = [q for q in hs if abs(q["p"] - lead_p) < 1e-9][0]
p3_dH = q1["h"] - q0["h"]                                 # kJ mol-1
p3_dS = q1["s"] - q0["s"]                                 # J K-1 mol-1
p3_dH_pr, p3_dS_pr = float(f"{p3_dH:.4f}"), float(f"{p3_dS:.3f}")
p3_dG = p3_dH_pr - T * p3_dS_pr / 1000                    # kJ mol-1
p3_dG_pr = float(f"{p3_dG:.4f}")
p3_ratio = lead_p / q0["p"]
# v2 (D24, PC-031 C5.10): guard digits. The inputs h and s are the problem's data, so their
# differences are exact; RT is carried in full (printed as 2,494.34) and nothing is rounded before
# ln phi (v1 divided by the rounded 2,494.3 and subtracted two rounded logarithms: 0.2709, 0.7627)
p3_RT_pr = RT                                             # J mol-1
p3_x = p3_dG_pr * 1000 / p3_RT_pr
p3_lnr = math.log(p3_ratio)
p3_ln = p3_x - p3_lnr
p3_phi = math.exp(p3_ln)
val.add("s54-p3-p0", "0.01")
val.add("s54-p3-p", "50.0")
val.add("s54-p3-h0", f"{q0['h']:.4f}")
val.add("s54-p3-h1", f"{q1['h']:.4f}")
val.add("s54-p3-s0", f"{q0['s']:.3f}")
val.add("s54-p3-s1", f"{q1['s']:.3f}")
val.add("s54-p3-dH", f"{abs(p3_dH_pr):.4f}")              # negative
val.add("s54-p3-dS", f"{abs(p3_dS_pr):.3f}")              # negative
val.add("s54-p3-TdS", f"{abs(T * p3_dS_pr / 1000):.4f}")
val.add("s54-p3-dG", f"{p3_dG_pr:.4f}")
val.add("s54-p3-x", f"{p3_x:.4f}")
val.add("s54-p3-ratio", f"{int(round(p3_ratio))}")        # v2 (D25)
val.add("s54-p3-lnr", f"{p3_lnr:.4f}")
val.add("s54-p3-ln", f"{abs(p3_ln):.4f}")                 # negative
val.add("s54-p3-phi", f"{p3_phi:.4f}")
val.add("s54-p3-f", sig(float(f"{p3_phi:.4f}") * lead_p, 3))
assert sig(float(f"{p3_phi:.4f}") * lead_p, 3) == sig(lead_phi * lead_p, 3)
val.add("s54-p3-phiB", f"{math.exp(Bp_co2 * lead_p):.3f}")
val.add("s54-p3-lnB", f"{abs(Bp_co2 * lead_p):.4f}")       # negative
val.add("s54-p3-RT", f"{p3_RT_pr:.2f}")                   # v2 (D24, D25): 2494.34
val.add("s54-p3-dGJ", "{:,.1f}".format(p3_dG_pr * 1000).replace(",", "{,}"))
add_sci("s54-p3-lnphi0", Bp_co2 * q0["p"], 1)              # ln phi at 0.01 bar, negative
val.add("s54-p3-high-pct", sig(100 * (math.exp(Bp_co2 * lead_p) / p3_phi - 1), 1))
assert p3_dH < 0 and p3_dS < 0 and p3_dG > 0
assert abs(p3_phi - lead_phi) < 1e-3                      # the student's route gives the lead value

# values are pasted into TeX: no comment or special characters (the {,} thousands group is allowed)
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_\\{}~$^"), (key, text)
val.write()

print("B (cm3/mol):", {g: round(B[g] / CM3, 2) for g in B}, "printed", B_PR)
print("phi600:", {g: round(v, 4) for g, v in phi600.items()}, "grid err", GRID_ERR)
print("N2 routes max |d ln phi|:", dev_routes_n2, " Z=1 at", pZ1, " phi=1 at", pphi1)
print("CO2 lead phi(50) G:", lead_phi, " trapezoid low by %.2f%%" % co2_trap_low_pct)
print("CO2 phi(1):", co2_phi1, " p_std", p_std, " Vm short", vm_short)
print("CH4 ex: phiB %.4f phiT %.4f, min %.4f at %g, agree to %g" % (ex_phiB, ex_phiT, phimin_ch4,
      pmin_ch4, p_agree["CH4"]))
print("H2 600: Z %.4f phi %.4f f %.1f" % (ip_Z, ip_phi, ip_phi * ip_p))
print("E6:", e6_phi1, e6_phi2, e6_phim, " P1:", math.exp(p1_lnphi), math.exp(p1_lnc), p1_G)
print("P2:", math.exp(p2_ln), " P3:", p3_phi, " E4:", e4_phi, e4_TB, " E5:", e5_p)
