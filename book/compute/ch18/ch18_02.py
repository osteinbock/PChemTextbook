"""Section 18.2 Two electrons: estimating the energy of helium: every number, both figures and
their data.

Writes compute/out/ch18_02.tex (values for the text, table, box, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch18_02_zeff.{pdf,svg,csv},
figures/ch18_02_penetration.{pdf,svg,csv}.

Registry inputs: atomic_data.ionization_energies_asd (He I, He II, Li I, Li II, Li III, Na I);
species.Li.energy_levels_asd (2s, 2p, 3s, 3p, 3d, limit); species.H.electron_affinity_cccbdb;
constants E_h, a_0, R_inf, m_e, m_alpha, h, c, e, epsilon_0, N_A.

Model results are in units of E_h (the infinite-nucleus-mass hartree). The measured energies
include the motion of the nucleus, which the text ignores and says so once (factor mu/m_e for
helium-4 from m_e and m_alpha).

Registry numbers check (work/ch17/flags_registry.json), findings that touch this section:
- N3 (Li I level source unconfirmed, not critically evaluated by NIST): no lithium level is printed
  with more than four figures (levels are printed in eV to 0.001 eV, at most four figures); the
  text says nothing about their source.
- N5 (He II ionization energy is an evaluated theoretical value; H I limit from NIST SRD 142): the
  sum of the He I and He II energies is called "the measured energy", as the packet allows; the
  text does not discuss precision. The H atom energy in C1 is the model's -E_h/2, not ASD's H I row.
- N6 (He I levels refer to helium-4; the IE table's isotope clause unsupported): the levels are not
  used; the nuclear-motion factor is computed for helium-4 (m_alpha) and printed only as "about
  0.01 percent", which holds for either isotope (helium-3 would give 0.018 percent).
- N11 (the cm-1 table duplicates the eV table): not used; wavenumbers convert with h c / e here.
"""
import csv
import math
from fractions import Fraction
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
GOLD, GOLDB = "#CEB888", "#E7DCC4"
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]


def fix(x, d):
    """x with d decimal places (rounded half up on the decimal string)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-d)
    return f"{Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP):f}"


val = Values("ch18_02")

# ---------------------------------------------------------------------------------------
# Constants: the hartree in eV, hcR_inf, the conversion from cm-1 to eV
# ---------------------------------------------------------------------------------------
E_h_J = const("E_h")
e = const("e")
h, c = const("h"), const("c")
a0 = const("a_0")
eps0 = const("epsilon_0")
m_e, m_alpha = const("m_e"), const("m_alpha")
R_inf = const("R_inf")                     # m-1
N_A = const("N_A")
EH = E_h_J / e                              # eV
# E_h = e^2/(4 pi eps0 a0) = 2 h c R_inf (CODATA consistency, Section 17.1)
assert abs(e**2 / (4 * math.pi * eps0 * a0) / E_h_J - 1) < 1e-9
assert abs(2 * h * c * R_inf / E_h_J - 1) < 1e-9
HCR = EH / 2                                 # hcR_inf in eV
EV_PER_CM = h * c * 100 / e                  # eV per cm-1
# the hartree printed to five figures, 27.211 eV, as in Sections 17.1, 18.1, 18.3, 19.2 and 20.3
# (editor, numbers flag N1); hcR_inf = E_h/2 to five figures, 13.606 eV, as in Section 18.3
EH_P = float(sig(EH, 5))                     # 27.211, the printed hartree
HCR_P = float(sig(HCR, 5))                   # 13.606
val.add("s182-Eh-eV", sig(EH, 5))
val.add("s182-hcR-eV", sig(HCR, 5))
assert sig(EH_P / 2, 5) == sig(HCR, 5)

# finite nuclear mass of helium-4: mu/m_e = 1/(1 + m_e/m_alpha)
mu_fac = 1 / (1 + m_e / m_alpha)
val.add("s182-mu-factor", fix(mu_fac, 6))
val.add("s182-mu-pct", sig(100 * (1 - mu_fac), 1))
assert sig(100 * (1 - mu_fac), 1) == "0.01"

# ---------------------------------------------------------------------------------------
# Ionization energies (eV)
# ---------------------------------------------------------------------------------------
IE = {r["spectrum"]: r["IE"] for r in DATA["atomic_data"]["ionization_energies_asd"]["value"]}
ie1, ie2 = IE["He I"], IE["He II"]
val.add("s182-ie1", fix(ie1, 3))
val.add("s182-ie2", fix(ie2, 3))
E_exp_eV = ie1 + ie2
val.add("s182-Eexp-eV3", fix(E_exp_eV, 3))
assert fix(float(fix(ie1, 3)) + float(fix(ie2, 3)), 3) == fix(E_exp_eV, 3)
E_exp = E_exp_eV / EH                         # magnitude, in E_h
EXP_P = float(fix(E_exp, 4))                  # 2.9034
val.add("s182-Eexp", fix(E_exp, 4))
# printed from printed: 79.005 eV / 27.211 eV
assert fix(float(fix(E_exp_eV, 3)) / EH_P, 4) == fix(E_exp, 4)

# ---------------------------------------------------------------------------------------
# The four energies of helium (Z = 2), in E_h and eV, and their deviations from experiment
# ---------------------------------------------------------------------------------------
Z = 2
E0 = Z**2                      # no repulsion: -Z^2 E_h (magnitude)
E1rep = 5 * Z / 8              # first-order repulsion (5/8) Z E_h
E_fo = Z**2 - E1rep            # magnitude of the first-order energy
Zeff = Z - 5 / 16
E_var = Zeff**2                # magnitude of the variational energy
assert E_fo == 2.75 and Zeff == 27 / 16


def dev(calc, exp):
    """percent deviation 100 (E_calc - E_exp)/|E_exp| for energies given as magnitudes
    (E = -magnitude): positive when the estimate lies above (less negative than) experiment."""
    return 100 * ((-calc) - (-exp)) / exp


rows = [("norep", E0), ("fo", E_fo), ("var", E_var), ("exp", E_exp)]
for key, m in rows:
    val.add(f"s182-tab-{key}-Eh", fix(m, 4))
    val.add(f"s182-tab-{key}-eV", fix(m * EH, 1))
    # the eV column follows from the E_h column and the printed hartree
    assert fix(float(fix(m, 4)) * EH_P, 1) == fix(m * EH, 1), key
for key, m in rows[:3]:
    d = dev(m, E_exp)
    d_p = dev(float(fix(m, 4)), EXP_P)          # from the printed values
    # deviations to two decimals everywhere (text, table, solutions): one precision per quantity
    assert fix(abs(d), 2) == fix(abs(d_p), 2), key
    val.add(f"s182-dev-{key}", fix(abs(d), 2))
assert dev(E0, E_exp) < 0 < dev(E_fo, E_exp) and dev(E_var, E_exp) > 0
assert dev(E_var, E_exp) < dev(E_fo, E_exp)

val.add("s182-norep-eV", fix(E0 * EH, 1))           # 108.8
val.add("s182-exp-eV1", fix(E_exp * EH, 1))          # 79.0
rep_worth = E0 * EH - E_exp * EH
val.add("s182-repworth-eV", fix(rep_worth, 1))       # 29.8
assert fix(float(fix(E0 * EH, 1)) - float(fix(E_exp * EH, 1)), 1) == fix(rep_worth, 1)
val.add("s182-rep-Eh", fix(E1rep, 2))               # 1.25
val.add("s182-rep-eV", fix(E1rep * EH, 1))           # 34.0
val.add("s182-fo-Eh", fix(E_fo, 2))                 # 2.75
val.add("s182-norep-Eh", str(E0))                   # 4, exact
val.add("s182-Z", str(Z))
# the average repulsion equals that of two point charges a distance 8 a0/(5 Z) apart
val.add("s182-rep-dist", fix(8 / (5 * Z), 1))       # 0.8
val.add("s182-zeff-frac", str(Fraction(Z) - Fraction(5, 16)))
val.add("s182-zeff-dec", fix(Zeff, 4))              # 1.6875
val.add("s182-screen-frac", "5/16")
val.add("s182-screen-dec", fix(5 / 16, 4))          # 0.3125
val.add("s182-var-Eh", fix(E_var, 4))               # 2.8477
val.add("s182-var-exact", "729/256")
# size of the variational orbitals against the unperturbed ones: factor Z/Z_eff, and the most
# probable radius a0/Z_eff of a 1s orbital (Section 17.2)
size = Fraction(Z) / (Fraction(Z) - Fraction(5, 16))
assert size == Fraction(32, 27)
val.add("s182-size-frac", str(size))
val.add("s182-size-dec", sig(float(size), 3))       # 1.19
val.add("s182-rmp-fo", fix(1 / Z, 2))               # 0.50
val.add("s182-rmp-var", fix(1 / Zeff, 2))           # 0.59
assert fix(1 / float(fix(Zeff, 4)), 2) == fix(1 / Zeff, 2)
assert 27**2 == 729 and 16**2 == 256

# Worked example: the three averages at Z_eff = 27/16 (in E_h, four decimals)
kin = Zeff**2
att = 2 * Z * Zeff
repv = 5 * Zeff / 8
val.add("s182-ex-kin", fix(kin, 4))
val.add("s182-ex-att", fix(att, 4))
val.add("s182-ex-rep", fix(repv, 4))
assert abs(kin - att + repv + E_var) < 1e-12
# printed as exact fractions (729/256 - 1728/256 + 270/256 = -729/256), because four-decimal
# roundings of the three terms do not add up to the four-decimal total
assert 729 - 1728 + 270 == -729 and 27 * 64 == 1728 and 5 * 27 * 2 == 270
val.add("s182-ex-att-frac", "27/4")
val.add("s182-ex-rep-frac", "135/128")
# how far the variation closes the gap left by first order (P6 only)
closed = (E_var - E_fo) / (E_exp - E_fo)
# the energy gained between Z_eff = 2 (first order) and the minimum (Figure 1 text)
gain = E_var - E_fo
assert fix(float(fix(E_var, 4)) - float(fix(E_fo, 4)), 4) == fix(gain, 4)
val.add("s182-gain", fix(gain, 4))                  # 0.0977
val.add("s182-gain-eV", fix(gain * EH, 2))          # 2.66
assert fix(float(fix(gain, 4)) * EH_P, 2) == fix(gain * EH, 2)
# the three averages at Z_eff = 2 and at the minimum: what the expansion trades (example)
d_kin = Z**2 - kin               # kinetic energy given up
d_att = 2 * Z * Z - att          # attraction lost (magnitude)
d_rep = E1rep - repv             # repulsion saved
assert abs(d_kin - d_att + d_rep - gain) < 1e-12

# ---------------------------------------------------------------------------------------
# Your turn and the trend with Z: Li+ (Z = 3)
# ---------------------------------------------------------------------------------------
Zl = 3
lie2, lie3 = IE["Li II"], IE["Li III"]
El_exp_eV = lie2 + lie3
El_exp = El_exp_eV / EH
El_var = (Zl - 5 / 16)**2
El_fo = Zl**2 - 5 * Zl / 8
El_EXP_P = float(fix(El_exp, 5))
# printed only in E_h (five decimals, so that the 0.785 percent follows from the printed
# energies); the conversion from the two ionization energies is not printed, because with the
# printed hartree (27.211 eV) it would not reproduce the fifth decimal. Both ionization energies
# of Li+ are ab initio values in the registry (ASD flag '('), so the text calls this energy
# accurate, not measured (editor, numbers flag N3)
val.add("s182-li-Eexp", fix(El_exp, 5))
val.add("s182-li-zeff", fix(Zl - 5 / 16, 4))        # 2.6875
val.add("s182-li-zeff-frac", "43/16")
val.add("s182-li-var", fix(El_var, 5))              # 7.22266
d_li = dev(El_var, El_exp)
assert fix(d_li, 2) == fix(dev(float(fix(El_var, 5)), El_EXP_P), 2)
val.add("s182-li-dev-var", fix(d_li, 2))            # 0.79
val.add("s182-li-fo", fix(El_fo, 3))                # 7.125
d_lifo = dev(El_fo, El_exp)
assert fix(d_lifo, 2) == fix(dev(El_fo, El_EXP_P), 2)
val.add("s182-li-dev-fo", fix(d_lifo, 2))           # 2.13
val.add("s182-li-rep", fix(5 * Zl / 8, 3))          # 1.875
d_linore = dev(Zl**2, El_exp)
assert fix(abs(d_linore), 2) == fix(abs(dev(Zl**2, El_EXP_P)), 2)
val.add("s182-li-dev-norep", fix(abs(d_linore), 2))  # 23.63
val.add("s182-li-Z2", str(Zl**2))
# the screening stays 5/16 while the binding grows as Z^2: the deviation falls
assert d_li < dev(E_var, E_exp)
# error of the variational estimate in E_h: nearly the same for He and Li+
val.add("s182-he-err", fix(E_exp - E_var, 4))
val.add("s182-li-err", fix(El_exp - El_var, 4))

# ---------------------------------------------------------------------------------------
# Figure 1: the variational energy against Z_eff, first order at Z_eff = 2, measured line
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


def E_trial(z, Zn=Z):
    """variational energy (E_h) of the orbital product with effective-charge parameter z, nuclear charge Zn"""
    return z**2 - 2 * Zn * z + 5 * z / 8


X1, X2, Y1, Y2 = 1.2, 2.2, -2.95, -2.55
zz = np.linspace(X1, X2, 401)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(-E_exp, color=SLATEB, lw=0.8, ls=DASHES[3])
ax.text(1.24, -E_exp + 0.008, "measured energy", fontsize=8, ha="left", va="bottom", color=SLATEB)
ax.plot(zz, E_trial(zz), color=GARNET, lw=1.5)
ax.plot([Zeff], [-E_var], "o", color=GARNET, ms=4.2, zorder=5)
ax.annotate(f"variational minimum\nat {Fraction(Z) - Fraction(5, 16)}", xy=(Zeff, -E_var), xytext=(1.45, -2.615),
            fontsize=8, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
ax.plot([Z], [-E_fo], "o", mfc="white", mec=GARNET, mew=1.1, ms=4.2, zorder=5)
ax.annotate(f"first order\n($Z_\\mathrm{{eff}}={Z}$)", xy=(Z, -E_fo), xytext=(1.86, -2.62),
            fontsize=8, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
ax.set_xlim(X1, X2)
ax.set_ylim(Y1, Y2)
ax.set_xlabel(r"Effective-charge parameter, $Z_\mathrm{eff}$")
ax.set_ylabel(r"Energy, $E/E_\mathrm{h}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_02_zeff." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch18_02_zeff.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Effective-charge parameter Zeff", "Variational energy/Eh", "Measured energy/Eh"])
    for z in np.round(np.arange(X1, X2 + 1e-9, 0.05), 2):
        w.writerow([f"{z:.2f}", fix(E_trial(z), 4), "-" + fix(E_exp, 4)])
    # the plotted minimum as a marked row (PC-837, version 2)
    w.writerow([f"{fix(Zeff, 4)} (variational minimum, filled circle)", fix(E_trial(Zeff), 4),
                "-" + fix(E_exp, 4)])
assert E_trial(X1) < Y2 and E_trial(X2) < Y2 and -E_exp > Y1
val.add("s182-f1-x1", fix(X1, 1))
val.add("s182-f1-x2", fix(X2, 1))
val.add("s182-f1-E1", fix(-E_trial(X1), 4))
val.add("s182-f1-E2", fix(-E_trial(X2), 4))
val.add("s182-f1-alt", (
    f"Graph of the variational energy of helium against the effective-charge parameter: a curve with its "
    f"minimum near {sig(Zeff, 3)}, above the measured energy line."))
val.add("s182-f1-long", (
    f"The horizontal axis shows the effective-charge parameter from {fix(X1, 1)} to {fix(X2, 1)} and the "
    f"vertical axis the energy from {fix(Y1, 2).replace('-', '−')} to {fix(Y2, 2).replace('-', '−')} "
    f"hartree. The solid curve is the variational energy computed from the three averages of the "
    f"text. It falls from −{fix(E_trial(X1) * -1, 4)} hartree at {fix(X1, 1)} to a minimum of "
    f"−{fix(E_var, 4)} hartree at 27/16 = {fix(Zeff, 4)}, marked with a filled circle, and rises "
    f"again to −{fix(-E_trial(X2), 4)} hartree at {fix(X2, 1)}. An open circle at an effective-charge "
    f"parameter of 2 marks the first-order energy, −{fix(E_fo, 4)} hartree. A dotted horizontal line marks the "
    f"measured energy, −{fix(E_exp, 4)} hartree; the whole curve lies above it."))

# ---------------------------------------------------------------------------------------
# Lithium: 2s, 2p, 3d binding energies in eV and the effective charges (N3: at most four
# figures of any level)
# ---------------------------------------------------------------------------------------
lev = {(r["conf"], r["J"]): r["level"] for r in DATA["species"]["Li"]["energy_levels_asd"]["value"]}
lim = [r["level"] for r in DATA["species"]["Li"]["energy_levels_asd"]["value"]
       if r["conf"].startswith("limit")][0]
ie_li = IE["Li I"]
# the stored limit and the stored ionization energy agree
assert abs(lim * EV_PER_CM - ie_li) < 2e-5
L = {"2p": lev[("1s2.2p", "1/2")], "3s": lev[("1s2.3s", "1/2")],
     "3p": lev[("1s2.3p", "1/2")], "3d": lev[("1s2.3d", "3/2")]}
L_eV = {k: v * EV_PER_CM for k, v in L.items()}
IE_LI_P = float(fix(ie_li, 3))
val.add("s182-li1-ie", fix(ie_li, 3))                 # 5.392
for k, v in L_eV.items():
    val.add(f"s182-li-{k}-lev", fix(v, 3))           # level above 2s, eV, four figures
    assert len(fix(v, 3).replace(".", "").lstrip("0")) <= 4
# binding energies from the printed values (they also follow from the exact ones)
B = {"2s": ie_li}
for k, v in L_eV.items():
    B[k] = ie_li - v
    if k in ("2p", "3d"):
        # the text prints these as a subtraction of printed values
        assert fix(IE_LI_P - float(fix(v, 3)), 3) == fix(B[k], 3), k
    # 3s and 3p (P3) are printed as binding energies directly, from the stored values
    val.add(f"s182-li-{k}-B", fix(B[k], 3))
NQ = {"2s": 2, "2p": 2, "3s": 3, "3p": 3, "3d": 3}
ZE = {}
for k in ("2s", "2p", "3d"):
    ZE[k] = NQ[k] * math.sqrt(B[k] / HCR)
    zp = NQ[k] * math.sqrt(float(fix(B[k], 3)) / HCR_P)
    assert sig(zp, 3) == sig(ZE[k], 3), k
    val.add(f"s182-li-{k}-zeff", sig(ZE[k], 3))
assert sig(ZE["3d"], 3) == "1.00"
val.add("s182-h-n3", fix(HCR / 9, 3))                 # 1.512 eV, hydrogen n = 3
val.add("s182-h-n2", fix(HCR / 4, 3))                 # 3.401 eV, hydrogen n = 2
assert fix(HCR_P / 9, 3) == fix(HCR / 9, 3)

# ---------------------------------------------------------------------------------------
# Figure 2: radial distributions, hydrogen-like functions with stated charges
# ---------------------------------------------------------------------------------------
Z_CORE = 3 - 5 / 16          # helium-like 1s^2 core of lithium (Z - 5/16, as in Li+)
Z_OUT = 1.0                  # outer 2s and 2p: one common charge, that of a fully shielded electron


def P1s(r, z):
    return 4 * z**3 * r**2 * np.exp(-2 * z * r)


def P2s(r, z):
    return (z**3 / 8) * r**2 * (2 - z * r)**2 * np.exp(-z * r)


def P2p(r, z):
    return (z**5 / 24) * r**4 * np.exp(-z * r)


rr = np.linspace(0, 14, 2801)
core = 2 * P1s(rr, Z_CORE)
p2s, p2p = P2s(rr, Z_OUT), P2p(rr, Z_OUT)
dr = rr[1] - rr[0]
r_long = np.linspace(0, 60, 24001)       # normalization check on a longer grid
for arr, n in ((2 * P1s(r_long, Z_CORE), 2), (P2s(r_long, Z_OUT), 1), (P2p(r_long, Z_OUT), 1)):
    assert abs(np.trapezoid(arr, r_long) - n) < 1e-6


def core_frac(r, z=Z_CORE):
    """fraction of the 1s^2 core's charge within radius r (analytic, hydrogen-like 1s)"""
    x = 2 * z * r
    return 1 - np.exp(-x) * (1 + x + x**2 / 2)


# the core radius: the sphere that holds 90 percent of the core's two electrons (bisection on
# the analytic enclosed fraction)
CORE_FRAC = 0.9
lo, hi = 0.0, 5.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if core_frac(mid) < CORE_FRAC else (lo, mid)
r90 = (lo + hi) / 2
assert abs(rr[np.searchsorted(np.cumsum(core) * dr, CORE_FRAC * 2)] - r90) < 0.01
val.add("s182-f2-corepct", fix(100 * CORE_FRAC, 0))
r_in = np.linspace(0, r90, 20001)
f2s, f2p = np.trapezoid(P2s(r_in, Z_OUT), r_in), np.trapezoid(P2p(r_in, Z_OUT), r_in)
# maxima, exact (editor, numbers flag N2): 2s inner and outer at (3 -/+ sqrt 5)/Z, 2p at 4/Z,
# the 1s core at 1/Z; the grid argmax agrees within one grid step
inner, outer2s = (3 - 5**0.5) / Z_OUT, (3 + 5**0.5) / Z_OUT
max2p, core_pk = 4 / Z_OUT, 1 / Z_CORE
for exact, grid in ((inner, rr[(rr > 0.05) & (rr < 2)][np.argmax(p2s[(rr > 0.05) & (rr < 2)])]),
                    (outer2s, rr[rr > 2][np.argmax(p2s[rr > 2])]),
                    (max2p, rr[np.argmax(p2p)]), (core_pk, rr[np.argmax(core)])):
    assert abs(exact - grid) <= dr + 1e-12
assert inner < r90
# net charge felt by the 2s electron inside the core radius (shell theorem: the nucleus minus
# the core charge enclosed), averaged over the 2s density there (editor, science flag S4)
net = 3 - 2 * core_frac(r_in)
net_avg = np.trapezoid(P2s(r_in, Z_OUT) * net, r_in) / f2s
val.add("s182-f2-net", sig(net_avg, 2))             # 1.8, against 1 outside the core
assert 1 < net_avg < 2
SCALE = 0.1
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.fill_between(rr, 0, SCALE * core, color=GOLDB, lw=0)
ax.plot(rr, SCALE * core, color=NAVY, lw=1.2, ls=DASHES[3])
ax.plot(rr, p2s, color=GARNET, lw=1.5, ls=DASHES[0])
ax.plot(rr, p2p, color=BLUE, lw=1.5, ls=DASHES[1])
ax.annotate("1s² core (× 0.1)", xy=(0.55, SCALE * 2 * P1s(0.55, Z_CORE)), xytext=(1.0, 0.29),
            fontsize=8, ha="left", va="center", color=NAVY,
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=1.5, relpos=(0, 0.5)))
# leader to the outer flank of the inner maximum, clear of the core curve
ax.annotate("2s inner maximum", xy=(1.15, P2s(1.15, Z_OUT)), xytext=(1.7, 0.235),
            fontsize=8, ha="left", va="center", color=GARNET,
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=1.5, relpos=(0, 0.5)))
ax.text(7.2, 0.17, "2s", fontsize=8, color=GARNET, ha="left", va="bottom")
ax.text(7.0, 0.055, "2p", fontsize=8, color=BLUE, ha="left", va="top")   # below its right flank
ax.set_xlim(0, 14)
ax.set_ylim(0, 0.31)
ax.set_xlabel(r"Distance from the nucleus, $r/a_0$")
ax.set_ylabel(r"Radial distribution, $a_0P(r)$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_02_penetration." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch18_02_penetration.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["r/a0", "a0 P(r), 1s² core (two electrons, unscaled)", "a0 P(r), 2s",
                "a0 P(r), 2p"])
    for r in np.round(np.arange(0, 14.0001, 0.25), 2):
        w.writerow([f"{r:.2f}", fix(2 * P1s(r, Z_CORE), 4), fix(P2s(r, Z_OUT), 4),
                    fix(P2p(r, Z_OUT), 4)])
val.add("s182-f2-zcore", fix(Z_CORE, 4))           # 2.6875
val.add("s182-f2-zout", "1")
val.add("s182-f2-r90", fix(r90, 1))
val.add("s182-f2-f2s", sig(100 * f2s, 2))
val.add("s182-f2-f2p", sig(100 * f2p, 2))
val.add("s182-f2-ratio", fix(f2s / f2p, 0))
val.add("s182-f2-inner", fix(inner, 2))            # 0.76 (3 - sqrt 5 = 0.764)
val.add("s182-f2-outer2s", fix(outer2s, 1))       # 5.2 (3 + sqrt 5 = 5.236)
val.add("s182-f2-max2p", fix(max2p, 1))           # 4.0
val.add("s182-f2-alt", (
    "Graph of radial distributions in a model of lithium: only the 2s curve has a small "
    "maximum inside the shaded 1s² core."))
assert fix(float(sig(100 * f2s, 2)) / float(sig(100 * f2p, 2)), 0) == fix(f2s / f2p, 0)
RMAX2, YMAX2 = ax.get_xlim()[1], ax.get_ylim()[1]
assert SCALE == 0.1      # "one tenth" in the long description, "× 0.1" on the plot
val.add("s182-f2-long", (
    f"The horizontal axis shows the distance from the nucleus from 0 to {fix(RMAX2, 0)} Bohr radii, "
    f"the vertical axis the radial distribution times the Bohr radius from 0 to {fix(YMAX2, 2)}. All "
    f"curves are computed from hydrogen-like functions. The dotted curve with the shaded area "
    f"beneath it is the 1s² core for a charge of {fix(Z_CORE, 4)}, drawn at one tenth of its "
    f"height; it peaks at {fix(core_pk, 2)} Bohr radii and holds {fix(100 * CORE_FRAC, 0)} percent of its two electrons "
    f"within {fix(r90, 1)} Bohr radii. The solid 2s curve and the dashed 2p curve are both for a "
    f"charge of {fix(Z_OUT, 0)}. The 2s curve has a small inner maximum at {fix(inner, 2)} Bohr radii, "
    f"inside the core, a node at {fix(2 / Z_OUT, 0)} Bohr radii and its main maximum at "
    f"{fix(outer2s, 1)} Bohr radii. The 2p curve rises "
    f"smoothly from zero to a single maximum at {fix(max2p, 1)} Bohr radii. Within the core "
    f"radius the 2s electron has a probability of {sig(100 * f2s, 2)} percent, the 2p electron "
    f"{sig(100 * f2p, 2)} percent."))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P1 helium's measured energy in eV, E_h and kJ/mol (from the printed 79.005 eV)
kJ_per_eV = e * N_A / 1000
val.add("s182-p1-kJeV", sig(kJ_per_eV, 5))            # 96.485
p1_kJ = float(fix(E_exp_eV, 3)) * float(sig(kJ_per_eV, 5))
assert sig(p1_kJ, 5) == sig(E_exp_eV * kJ_per_eV, 5)
val.add("s182-p1-kJ", f"{int(fix(p1_kJ, 0))}")     # 7623 (four digits ungrouped, D25)
# P1 (b) the second ionization energy against the first
val.add("s182-p1-ratio", sig(ie2 / ie1, 4))           # 2.213
assert sig(float(fix(ie2, 3)) / float(fix(ie1, 3)), 4) == sig(ie2 / ie1, 4)
val.add("s182-p1-He2", fix(Z**2 / 2 * EH, 1))         # 54.4 eV, the He+ model value Z^2 E_h/2
# P2 first order for Li+ (values s182-li-*)
# P3 effective quantum numbers of lithium 3s, 3p, 3d: n* = (hcR/B)^(1/2), defect n - n*
for k in ("3s", "3p", "3d"):
    ns = math.sqrt(HCR / B[k])
    ns_p = math.sqrt(HCR_P / float(fix(B[k], 3)))
    assert fix(ns, 3) == fix(ns_p, 3), k
    val.add(f"s182-p3-{k}-ns", fix(ns, 3))
    val.add(f"s182-p3-{k}-d", fix(NQ[k] - float(fix(ns, 3)), 3))
# P4 sodium 3s
ie_na = IE["Na I"]
z_na = 3 * math.sqrt(ie_na / HCR)
assert sig(z_na, 3) == sig(3 * math.sqrt(float(fix(ie_na, 3)) / HCR_P), 3)
val.add("s182-p4-ie", fix(ie_na, 3))                  # 5.139
val.add("s182-p4-zeff", sig(z_na, 3))                 # 1.84
val.add("s182-p4-ratio", fix(ie_na / HCR, 4))
# P5 average repulsion with the variational orbitals, in E_h, eV, and as a fraction of |E|
rep_var_eV = repv * EH
val.add("s182-p5-rep", fix(repv, 4))                  # 1.0547
val.add("s182-p5-rep-eV", fix(rep_var_eV, 1))         # 28.7
assert fix(float(fix(repv, 4)) * EH_P, 1) == fix(rep_var_eV, 1)
val.add("s182-p5-frac", fix(100 * repv / E_exp, 0))   # 36
assert fix(100 * float(fix(repv, 4)) / EXP_P, 0) == fix(100 * repv / E_exp, 0)
val.add("s182-p5-frac-fo", fix(100 * E1rep / E_exp, 0))   # 43
# P6 how much of the first-order error the variation removes, from the printed deviations
d_fo_p, d_var_p = float(fix(abs(dev(E_fo, E_exp)), 2)), float(fix(abs(dev(E_var, E_exp)), 2))
p6 = 100 * (d_fo_p - d_var_p) / d_fo_p
assert fix(p6, 0) == fix(100 * closed, 0)
val.add("s182-p6-pct", fix(p6, 0))
val.add("s182-p6-diff", fix(d_fo_p - d_var_p, 2))

# C1 H-: Z = 1, Z_eff = 11/16; E = -(11/16)^2 E_h against -E_h/2 for H + a distant electron
Zh = 1
Eh_var = (Zh - 5 / 16)**2
assert Eh_var < 0.5          # magnitude: the trial energy lies above -E_h/2
val.add("s182-c1-zeff-frac", "11/16")
val.add("s182-c1-zeff", fix(Zh - 5 / 16, 4))          # 0.6875
val.add("s182-c1-E", fix(Eh_var, 5))                  # 0.47266
val.add("s182-c1-E-exact", "121/256")
val.add("s182-c1-H", "0.5")
gap = (0.5 - Eh_var) * EH
val.add("s182-c1-gap-eV", fix(gap, 2))                # 0.74 eV above
val.add("s182-c1-gap-Eh", fix(0.5 - Eh_var, 5))       # 0.02734
assert fix(0.5 - float(fix(Eh_var, 5)), 5) == fix(0.5 - Eh_var, 5)
assert fix((0.5 - float(fix(Eh_var, 5))) * EH_P, 2) == fix(gap, 2)
ea = DATA["species"]["H"]["electron_affinity_cccbdb"]["value"]
val.add("s182-c1-ea", fix(ea, 3))                     # 0.754
EHm = 0.5 + ea / EH                                   # magnitude of H- energy in E_h
assert fix(0.5 + float(fix(ea, 3)) / EH_P, 4) == fix(EHm, 4)
val.add("s182-c1-Hm", fix(EHm, 4))                    # 0.5277
# the C1 solution converts with the printed E_h (s182-Eh-eV)
# C2 (editor, pedagogy flag P11, replaces the virial item): the variation lowers the first-order
# energy by exactly (5/16)^2 E_h = 25/256 E_h for every Z; as a percentage of the energy this gain
# equals the drop from the first-order to the variational deviation, and it shrinks as Z grows
GAIN = Fraction(5, 16)**2
assert GAIN == Fraction(25, 256) and abs(float(GAIN) - gain) < 1e-12
for zn in (1, 2, 3, 10):
    assert abs((zn**2 - 5 * zn / 8) - (zn - 5 / 16)**2 + float(GAIN)) < 1e-12
val.add("s182-c2-gain-frac", str(GAIN))
c2_he = 100 * float(GAIN) / E_exp
c2_li = 100 * float(GAIN) / El_exp
# printed from printed: the exact fraction over the printed energies
assert fix(c2_he, 2) == fix(100 * float(GAIN) / EXP_P, 2)
assert fix(c2_li, 2) == fix(100 * float(GAIN) / El_EXP_P, 2)
val.add("s182-c2-he-pct", fix(c2_he, 2))               # 3.36
val.add("s182-c2-li-pct", fix(c2_li, 2))               # 1.34
# the same numbers as the drops in the printed deviations
assert fix(float(fix(dev(E_fo, E_exp), 2)) - float(fix(dev(E_var, E_exp), 2)), 2) == fix(c2_he, 2)
assert fix(float(fix(d_lifo, 2)) - float(fix(d_li, 2)), 2) == fix(c2_li, 2)
# C3 ionization energy of helium predicted by the variation: E(He+) - E_var = (Z^2/2) - ...
ie_pred = E_var - Z**2 / 2                            # E_h
val.add("s182-c3-HeP", fix(Z**2 / 2, 0))              # 2, exact (Z^2/2)
val.add("s182-c3-ie-Eh", fix(ie_pred, 4))             # 0.8477
val.add("s182-c3-ie-eV", fix(ie_pred * EH, 2))        # 23.07
assert fix(float(fix(ie_pred, 4)) * EH_P, 2) == fix(ie_pred * EH, 2)
# measured: the first ionization energy as the text prints it (s182-ie1, three decimals)
IE1_P = float(fix(ie1, 3))
c3_dev = 100 * (ie_pred * EH - ie1) / ie1
assert sig(c3_dev, 2) == sig(100 * (float(fix(ie_pred * EH, 2)) - IE1_P) / IE1_P, 2)
val.add("s182-c3-dev", sig(abs(c3_dev), 2))           # 6.2
val.add("s182-c3-err-eV", fix(ie1 - ie_pred * EH, 2))  # 1.52
assert fix(IE1_P - float(fix(ie_pred * EH, 2)), 2) == fix(ie1 - ie_pred * EH, 2)
val.add("s182-c3-err-tot-eV", fix((E_exp - E_var) * EH, 2))   # 1.52, the same error
val.add("s182-c3-size", sig(E_exp_eV / ie1, 2))       # 3.2: the total is about three times the IE
assert fix((E_exp - E_var) * EH, 2) == fix(ie1 - ie_pred * EH, 2)

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print(f"E_h = {EH:.6f} eV; mu factor {mu_fac:.6f}")
print(f"He: exp {E_exp:.6f} Eh ({E_exp_eV:.4f} eV); norep dev {dev(E0, E_exp):.3f}%, "
      f"fo {dev(E_fo, E_exp):.3f}%, var {dev(E_var, E_exp):.3f}%; closed {100 * closed:.1f}%")
print(f"Li+: exp {El_exp:.6f}, var {El_var:.6f} ({d_li:.3f}%), fo {El_fo} ({d_lifo:.3f}%)")
print("Li binding eV", {k: round(v, 4) for k, v in B.items()}, "Zeff",
      {k: round(v, 4) for k, v in ZE.items()})
print(f"fig2: r90 {r90:.3f}, f2s {f2s:.4f}, f2p {f2p:.5f}, inner {inner:.3f}, outer2s {outer2s:.3f}")
print(f"Na Zeff {z_na:.4f}; H- var {Eh_var:.5f}, gap {gap:.3f} eV; C3 IE {ie_pred * EH:.3f} eV ({c3_dev:.2f}%)")
