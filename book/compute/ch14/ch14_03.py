"""Section 14.3 Operators and what a measurement returns: every number, both figures.

Writes compute/out/ch14_03.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch14_03_{orth,outcomes}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h (hbar = h/2 pi), m_e, e (eV to J), c (only to turn the sodium level wavenumbers
  into energies; no speed of light is printed); species.Na.energy_levels_asd (3s ground level,
  3p 2P1/2 and 2P3/2 levels).
Chosen values (said so in the text): the Worked example's kinetic energy (15.0 eV) and weights
(3 and 4); the wavenumbers of P14 cos kx (6.00 nm-1) and of the two-momentum challenge (9.50 nm-1);
the sodium weights 0.6 and 0.8; the Gaussian width of the practice item (20.0 nm).
hbar prints as 1.055e-34 J s, as in 13.2 and 14.1 (editor, 2026-11-14). Every printed result is
computed from full precision; the script also recomputes it from the printed inputs and asserts that
the two agree at the printed precision (the chosen k values were picked so that they do).

Registry-check findings handled here (work/ch13/flags_registry.json):
  N1  sodium energies come from the NIST ASD level values (wavenumbers above the ground level,
      vacuum by definition), never from the air wavelengths of the D lines.
  N8  the level wavenumbers are used as floats only for computing; no level is printed.
  N2-N7, N9-N12 concern other data (Bach et al., FIRAS, Millikan, Wien constants, Betelgeuse,
      Kirchhoff-Bunsen, Einstein, spectrum boundaries) that this section does not use.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
"""
import csv
import math
import os
import sys
from fractions import Fraction

import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

H = const("h")
HBAR = H / (2 * math.pi)
ME = const("m_e")
QE = const("e")
C_LIGHT = const("c")                      # used for hc only; never printed
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch14_03")


def sci(x, n=3):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    """Add mantissa and exponent keys; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=3):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def frac_dec(fr, places=2):
    """A fraction as a decimal string with the given places (exact for the fractions used)."""
    v = fr.numerator / fr.denominator
    s = f"{v:.{places}f}"
    assert abs(float(s) - v) < 1e-12, (fr, s)
    return s


# Printed constants used in worked steps (4 significant figures)
E_P = float(val.add("s143-e", sig(QE * 1e19, 4)))          # 1.602 (x 10^-19 C, J per eV)
ME_P = float(val.add("s143-me", sig(ME * 1e31, 4)))        # 9.109 (x 10^-31 kg)
HBAR_P = float(val.add("s143-hbar", sig(HBAR * 1e34, 4)))  # 1.055 (x 10^-34 J s), as 13.2, 14.1


def both(key, full, from_printed, n):
    """Print full-precision `full` to n figures; assert the printed-input route agrees."""
    s_full = sig(full, n)
    assert s_full == sig(from_printed, n), (key, full, from_printed)
    return float(val.add(key, s_full))


def both_sci(key, full, from_printed, n):
    """Scientific-notation version of both(): mantissa and exponent keys."""
    m, e = sci(full, n)
    assert (m, e) == sci(from_printed, n), (key, full, from_printed)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)

# ---------------------------------------------------------------------------------------
# Entry: the two sodium D photon energies from the ASD levels (flag N1: not from air wavelengths)
# ---------------------------------------------------------------------------------------
NA_LEVELS = species("Na", "energy_levels_asd")
lev = {(r["conf"], r["J"]): r["level"] for r in NA_LEVELS}
NU_3S = lev[("2p6.3s", "1/2")]
NU_3P12 = lev[("2p6.3p", "1/2")]
NU_3P32 = lev[("2p6.3p", "3/2")]
assert NU_3S == 0.0


def level_eV(nu_cm):
    return H * C_LIGHT * nu_cm * 100.0 / QE


E_D2 = level_eV(NU_3P32 - NU_3S)
E_D1 = level_eV(NU_3P12 - NU_3S)
val.add("s143-na-d2", sig(E_D2, 5))                         # 2.1044 eV
val.add("s143-na-d1", sig(E_D1, 5))                         # 2.1023 eV

# ---------------------------------------------------------------------------------------
# Worked example: psi ~ 3 e^{ikx} + 4 e^{-ikx}, electron of 15.0 eV (chosen)
# ---------------------------------------------------------------------------------------
EX_E = "15.0"                                               # eV, chosen
EX_A, EX_B = 3, 4                                           # weights of e^{+ikx}, e^{-ikx}
val.add("s143-ex-E", EX_E)
val.add("s143-ex-a", str(EX_A))
val.add("s143-ex-b", str(EX_B))
val.add("s143-ex-a2", str(EX_A ** 2))
val.add("s143-ex-b2", str(EX_B ** 2))
val.add("s143-ex-sum", str(EX_A ** 2 + EX_B ** 2))
val.add("s143-ex-ab", str(EX_A * EX_B))                     # cross terms of psi* p psi
val.add("s143-ex-diff", str(EX_B ** 2 - EX_A ** 2))         # 16 - 9 (minus sign in the text)
P_PLUS = Fraction(EX_A ** 2, EX_A ** 2 + EX_B ** 2)
P_MINUS = Fraction(EX_B ** 2, EX_A ** 2 + EX_B ** 2)
val.add("s143-ex-Pp", frac_dec(P_PLUS))                     # 0.36
val.add("s143-ex-Pm", frac_dec(P_MINUS))                    # 0.64
PAVG = P_PLUS - P_MINUS                                     # in units of hbar k
assert PAVG < 0
val.add("s143-ex-pavg", frac_dec(-PAVG))                    # 0.28 (printed with a minus sign)
# energy in J, 2 m_e E, hbar k and <p>: full precision, checked against the printed-input route
EJ_full = float(EX_E) * QE
EJ = both_sci("s143-ex-EJ", EJ_full, float(EX_E) * E_P * 1e-19, 4)          # 2.403e-18 J
two_mE = both_sci("s143-ex-2mE", 2 * ME * EJ_full, 2 * ME_P * 1e-31 * EJ, 4)  # 4.378e-48
# hbar k = (2 m_e E)^(1/2), printed with one guard figure (numbers flag N2)
p_ex = both_sci("s143-ex-p", math.sqrt(2 * ME * EJ_full), math.sqrt(two_mE), 4)  # 2.092e-24
k_ex = both("s143-ex-k", math.sqrt(2 * ME * EJ_full) / HBAR * 1e-9,
            p_ex / (HBAR_P * 1e-34) * 1e-9, 3)                               # 19.8 nm-1
pavg_si = both_sci("s143-ex-pavgSI", float(-PAVG) * math.sqrt(2 * ME * EJ_full),
                   float(-PAVG) * p_ex, 3)                                   # 5.86e-25 (minus in text)
# Your turn: equal weights, each outcome with probability one half
val.add("s143-ex-yt-P", frac_dec(Fraction(1, 2), 1))                      # 0.5

# ---------------------------------------------------------------------------------------
# Figure 1: sin x, sin 2x and their product over one full turn; lobe areas and total
# ---------------------------------------------------------------------------------------
xg = np.linspace(0.0, 2 * math.pi, 40001)
prod = np.sin(xg) * np.sin(2 * xg)
quarters = [(i * math.pi / 2, (i + 1) * math.pi / 2) for i in range(4)]
lobes = []
for a_, b_ in quarters:
    mask = (xg >= a_) & (xg <= b_)
    lobes.append(np.trapezoid(prod[mask], xg[mask]))
total = np.trapezoid(prod, xg)
assert all(abs(abs(L) - 2 / 3) < 1e-6 for L in lobes)
assert [L > 0 for L in lobes] == [True, False, False, True]
assert abs(total) < 1e-6
LOBE = sig(abs(lobes[0]), 3)                                # 0.667
val.add("s143-f1-lobe", LOBE)
val.add("s143-f1-total", f"{abs(total):.3f}")               # 0.000
# check symbolically as well
xs = sp.symbols("x", real=True)
assert sp.integrate(sp.sin(xs) * sp.sin(2 * xs), (xs, 0, 2 * sp.pi)) == 0
assert sp.integrate(sp.sin(xs) * sp.sin(2 * xs), (xs, 0, sp.pi / 2)) == sp.Rational(2, 3)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) eigenfunctions of d/dx and d2/dx2: e^{3x}, sin 2x, x^2, e^{-x^2}
P1_K1, P1_K2 = 3, 2
val.add("s143-p1-k1", str(P1_K1))
val.add("s143-p1-k2", str(P1_K2))
funcs = {"exp": sp.exp(P1_K1 * xs), "sin": sp.sin(P1_K2 * xs), "pow": xs ** 2,
         "gauss": sp.exp(-xs ** 2)}


def eigen(f, order):
    r = sp.simplify(sp.diff(f, xs, order) / f)
    return r if r.free_symbols == set() else None


ev = {(k, o): eigen(f, o) for k, f in funcs.items() for o in (1, 2)}
assert ev[("exp", 1)] == P1_K1 and ev[("exp", 2)] == P1_K1 ** 2
assert ev[("sin", 1)] is None and ev[("sin", 2)] == -P1_K2 ** 2
assert all(ev[(k, o)] is None for k in ("pow", "gauss") for o in (1, 2))
val.add("s143-p1-e1", str(ev[("exp", 1)]))                 # 3
val.add("s143-p1-e2", str(ev[("exp", 2)]))                 # 9
val.add("s143-p1-s2", str(-ev[("sin", 2)]))                # 4 (eigenvalue -4, minus in text)

# P2 cos kx for an electron with k = 6.00 nm-1 (chosen): p not sharp, energy sharp
P2_K = "6.00"
val.add("s143-p2-k", P2_K)
p2_full = HBAR * float(P2_K) * 1e9
p2_p = both_sci("s143-p2-p", p2_full, HBAR_P * 1e-34 * float(P2_K) * 1e9, 3)       # 6.33e-25
p2_EJ = both_sci("s143-p2-EJ", p2_full ** 2 / (2 * ME), p2_p ** 2 / (2 * ME_P * 1e-31), 3)
p2_eV = both("s143-p2-eV", p2_full ** 2 / (2 * ME) / QE, p2_EJ / (E_P * 1e-19), 3)  # 1.37 eV

# P3 psi ~ e^{ikx} + 2 e^{-ikx}
P3_A, P3_B = 1, 2
val.add("s143-p3-b", str(P3_B))
P3_PP = Fraction(P3_A ** 2, P3_A ** 2 + P3_B ** 2)
P3_PM = Fraction(P3_B ** 2, P3_A ** 2 + P3_B ** 2)
val.add("s143-p3-b2", str(P3_B ** 2))
val.add("s143-p3-sum", str(P3_A ** 2 + P3_B ** 2))
val.add("s143-p3-Pp", frac_dec(P3_PP, 1))                   # 0.2
val.add("s143-p3-Pm", frac_dec(P3_PM, 1))                   # 0.8
val.add("s143-p3-pavg", frac_dec(P3_PM - P3_PP, 1))          # 0.6 (minus in text)

# P (overlap) cos kx over a stretch L of whole wavelengths: c_+ = c_- = 2^(-1/2) by the overlap
Ls, ks = sp.symbols("L k", positive=True)
psi_cos = sp.sqrt(2 / Ls) * sp.cos(ks * xs)
cpm = []
for sgn in (1, -1):
    integrand = sp.exp(-sgn * sp.I * ks * xs) / sp.sqrt(Ls) * psi_cos
    c_ = sp.simplify(sp.integrate(integrand, (xs, 0, Ls)).subs(Ls, 2 * sp.pi * 3 / ks))
    cpm.append(c_)
assert all(sp.simplify(c_ - 1 / sp.sqrt(2)) == 0 for c_ in cpm)
assert sp.simplify(sp.integrate(psi_cos ** 2, (xs, 0, Ls)).subs(Ls, 2 * sp.pi * 3 / ks)) == 1
val.add("s143-pov-c", sig(float(cpm[0]), 3))                 # 0.707
val.add("s143-pov-P", frac_dec(Fraction(1, 2), 1))           # 0.5

# P4 sodium in 0.6 psi_3s + 0.8 psi_3p (2P3/2), chosen weights; spacing from ASD (flag N1)
P4_A, P4_B = Fraction(6, 10), Fraction(8, 10)
assert P4_A ** 2 + P4_B ** 2 == 1
val.add("s143-p4-a", frac_dec(P4_A, 1))
val.add("s143-p4-b", frac_dec(P4_B, 1))
val.add("s143-p4-Pa", frac_dec(P4_A ** 2))                  # 0.36
val.add("s143-p4-Pb", frac_dec(P4_B ** 2))                  # 0.64
dE_p = float(val.add("s143-p4-dE", sig(E_D2, 5)))           # 2.1044 eV, as printed in the lead
val.add("s143-p4-Eavg", sig(float(P4_B ** 2) * dE_p, 4))    # 1.347 eV, from the printed spacing
assert sig(float(P4_B ** 2) * dE_p, 4) == sig(float(P4_B ** 2) * E_D2, 4)

# P5 (math skill) sin x and cos x orthogonal over a full turn; sin x with itself gives pi
assert sp.integrate(sp.sin(xs) * sp.cos(xs), (xs, 0, 2 * sp.pi)) == 0
assert sp.integrate(sp.sin(xs) ** 2, (xs, 0, 2 * sp.pi)) == sp.pi

# P6 Gaussian of width 20.0 nm (chosen): <x> = 0, <x^2> = sigma^2, rms = sigma
P6_S = "20.0"                                               # three figures (numbers flag N4)
val.add("s143-p6-s", P6_S)
val.add("s143-p6-s2", sig(float(P6_S) ** 2, 3))             # 400 nm^2, three figures
sg = sp.symbols("sigma", positive=True)
psi2 = (2 * sp.pi * sg ** 2) ** sp.Rational(-1, 2) * sp.exp(-xs ** 2 / (2 * sg ** 2))
assert sp.simplify(sp.integrate(psi2, (xs, -sp.oo, sp.oo))) == 1
assert sp.simplify(sp.integrate(xs * psi2, (xs, -sp.oo, sp.oo))) == 0
assert sp.simplify(sp.integrate(xs ** 2 * psi2, (xs, -sp.oo, sp.oo)) - sg ** 2) == 0

# P7 (math skill) real psi: <p> = 0 (checked on the Gaussian)
psi = (2 * sp.pi * sg ** 2) ** sp.Rational(-1, 4) * sp.exp(-xs ** 2 / (4 * sg ** 2))
hb = sp.symbols("hbar", positive=True)
assert sp.simplify(sp.integrate(psi * (-sp.I * hb * sp.diff(psi, xs)), (xs, -sp.oo, sp.oo))) == 0

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2: e^{ikx} and cos kx share the free-particle energy but overlap: integral over one period
kk = sp.symbols("k", positive=True)
ov = sp.integrate(sp.exp(-sp.I * kk * xs) * sp.cos(kk * xs), (xs, 0, 2 * sp.pi / kk))
assert sp.simplify(ov - sp.pi / kk) == 0

# C3: psi ~ e^{ikx} + e^{2ikx}, k = 9.50 nm-1 (chosen so that no printed value sits on a
# rounding edge: numbers flag N1). Full precision, checked against the printed-input route.
C3_K = "9.50"
val.add("s143-c3-k", C3_K)
c3_full = HBAR * float(C3_K) * 1e9
c3_p = both_sci("s143-c3-p", c3_full, HBAR_P * 1e-34 * float(C3_K) * 1e9, 4)    # 1.002e-24
both_sci("s143-c3-pavgSI", 1.5 * c3_full, 1.5 * c3_p, 3)                        # 1.50e-24
E1J_full = c3_full ** 2 / (2 * ME)
c3_EJ = both_sci("s143-c3-EJ", E1J_full, c3_p ** 2 / (2 * ME_P * 1e-31), 3)      # 5.51e-19 J
E1_full = E1J_full / QE
E1 = both("s143-c3-E1", E1_full, c3_EJ / (E_P * 1e-19), 3)                      # 3.44 eV
E2 = both("s143-c3-E2", 4 * E1_full, 4 * E1, 3)                                 # 13.8 eV
EAVG = both("s143-c3-Eavg", 2.5 * E1_full, 2.5 * E1, 3)                         # 8.60 eV
EP = both("s143-c3-Ep", 2.25 * E1_full, 2.25 * E1, 3)                           # 7.74 eV
EQ = both("s143-c3-Eq", 0.25 * E1_full, 0.25 * E1, 3)                           # 0.860 eV
assert abs((EAVG - EP) - EQ) < 0.005                        # printed difference = printed E1/4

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
PI_TICKS = [0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi]
PI_LABELS = ["0", "π/2", "π", "3π/2", "2π"]

# Figure 1 ------------------------------------------------------------------------------
xf = np.linspace(0.0, 2 * math.pi, 801)
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 3.3), sharex=True)
fig.subplots_adjust(hspace=0.12)
axa.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axa.plot(xf, np.sin(xf), color=GARNET, lw=1.4, ls="-")
axa.plot(xf, np.sin(2 * xf), color=BLUE, lw=1.4, ls=(0, (5, 2)))
axa.text(math.pi / 2 + 0.15, 1.08, r"sin $x$", color=GARNET, ha="left", va="bottom")
axa.text(5 * math.pi / 4 + 0.32, 1.0, r"sin 2$x$", color=BLUE, ha="left", va="center")
axa.set_ylim(-1.25, 1.45)
axa.set_yticks([-1, 0, 1])
axa.set_ylabel("Function value")
axa.text(0.02, 0.96, "(a)", transform=axa.transAxes, ha="left", va="top", fontweight="bold")

pf = np.sin(xf) * np.sin(2 * xf)
axb.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axb.fill_between(xf, pf, 0, where=pf >= 0, color=GOLD_TINT, lw=0, interpolate=True)
axb.fill_between(xf, pf, 0, where=pf <= 0, color=GOLD, lw=0, interpolate=True)
axb.plot(xf, pf, color=GARNET, lw=1.4, ls="-")
signs = ["+", "−", "−", "+"]
# Each label sits low in its lobe, where the lobe is widest (build flag B1): centered on the
# stretch of the quarter turn where the product exceeds LABEL_Y in magnitude.
LABEL_Y = 0.17
for (a_, b_), s_ in zip(quarters, signs):
    inside = (xf >= a_) & (xf <= b_) & (np.abs(pf) >= LABEL_Y)
    xm = 0.5 * (xf[inside].min() + xf[inside].max())
    y = LABEL_Y if s_ == "+" else -LABEL_Y
    axb.text(xm, y, f"{s_}{LOBE}", ha="center", va="center", color=SLATE, fontsize=7)
axb.text(math.pi, 1.02, rf"sin $x$ · sin 2$x$; total area {abs(total):.3f}", ha="center", va="bottom",
         color=GARNET)
axb.set_ylim(-1.2, 1.35)
axb.set_yticks([-1, 0, 1])
axb.set_ylabel("Product")
axb.text(0.02, 0.96, "(b)", transform=axb.transAxes, ha="left", va="top", fontweight="bold")
axb.set_xlim(0, 2 * math.pi)
axb.set_xticks(PI_TICKS)
axb.set_xticklabels(PI_LABELS)
axb.set_xlabel(r"Angle, $x$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_03_orth." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch14_03_orth.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x (multiples of π)", "sin x", "sin 2x", "sin x · sin 2x"])
    for i in range(0, 33):
        xx = i * math.pi / 16
        wtr.writerow([f"{i / 16:.4f}", f"{math.sin(xx):.4f}", f"{math.sin(2 * xx):.4f}",
                      f"{math.sin(xx) * math.sin(2 * xx):.4f}"])

val.add("s143-fig1-alt", (
    "Graph of sin x, sin 2x, and their product over one full turn: the product has two positive "
    "and two negative lobes of equal area."))
assert len(dict(val.items)["s143-fig1-alt"]) <= 150
val.add("s143-fig1-long", (
    "Two panels share a horizontal axis, the angle x from 0 to 2π, with ticks at multiples of π/2. "
    "Panel (a) shows sin x as a solid curve, one full wave rising to 1 at π/2 and falling to −1 at "
    "3π/2, and sin 2x as a dashed curve, two full waves in the same range. Panel (b) shows their "
    "product as a solid curve with four lobes, each a quarter turn wide. The first lobe, from 0 to "
    f"π/2, lies above the axis and has area {LOBE}; the second and third lie below it, each with "
    f"area −{LOBE}; the fourth lies above it again with area {LOBE}. The lobes above the axis are "
    "shaded pale and those below it darker, and each is labeled with its signed area. The areas add "
    f"to {abs(total):.3f}, so the integral of the product over the full turn vanishes."))

# Figure 2 ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.2))
pos = [-1.0, 1.0]
heights = [float(P_MINUS), float(P_PLUS)]
ax.bar(pos, heights, width=0.42, color=GARNET, edgecolor=GARNET)
for x_, h_ in zip(pos, heights):
    ax.text(x_, h_ + 0.02, frac_dec(Fraction(h_).limit_denominator(100)), ha="center",
            va="bottom", color=SLATE)
ax.axvline(float(PAVG), color=BLUE, lw=1.2, ls=(0, (5, 2)))
HBK = r"$\mathit{ħ}\mathit{k}$"                  # hbar italic, as in the text (build flag B2)
ax.text(float(PAVG) + 0.06, 0.78, f"expectation value\n−{frac_dec(-PAVG)} {HBK}", color=BLUE,
        ha="left", va="top")
ax.axhline(0, color=SLATE, lw=0.7)
XLIM, YLIM = (-1.8, 1.8), (0, 0.82)              # also used in the long description (flag N6)
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xticks([-1, -0.5, 0, 0.5, 1])
ax.set_xticklabels(["−1", "−0.5", "0", "0.5", "1"])
ax.set_xlabel(rf"Momentum found, $p$/({HBK})")
ax.set_ylabel("Probability")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_03_outcomes." + ext))
plt.close(fig)
# CSV numbers in plain ASCII (hyphen-minus) so that a spreadsheet reads them (build flag B3)
with open(os.path.join(FIG, "ch14_03_outcomes.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Momentum found, p/(ħk)", "Probability", "Note"])
    wtr.writerow(["-1", frac_dec(P_MINUS), "possible outcome"])
    wtr.writerow(["1", frac_dec(P_PLUS), "possible outcome"])
    wtr.writerow(["-" + frac_dec(-PAVG), "", "expectation value, not an outcome"])

val.add("s143-fig2-alt", (
    f"Bar chart of momentum outcomes: −ħk with probability {frac_dec(P_MINUS)}, +ħk with "
    f"{frac_dec(P_PLUS)}, and the expectation value between them, where no bar stands."))
assert len(dict(val.items)["s143-fig2-alt"]) <= 150
def umin(x):
    """A number for a long description, with a true minus sign."""
    return f"{x:g}".replace("-", "−")


val.add("s143-fig2-long", (
    "The horizontal axis shows the momentum found in a measurement, in units of ħk, from "
    f"{umin(XLIM[0])} to {umin(XLIM[1])}, and the vertical axis the probability of that result, "
    f"from {umin(YLIM[0])} to {umin(YLIM[1])}. Only two bars stand on the axis: at −1, with height {frac_dec(P_MINUS)}, and at +1, with height "
    f"{frac_dec(P_PLUS)}. A dashed vertical line at −{frac_dec(-PAVG)} marks the expectation value "
    f"of the momentum for the wavefunction proportional to {EX_A} exp(ikx) + {EX_B} exp(−ikx). It "
    "lies between the two bars, nearer the taller one, at a value that no single measurement "
    "returns."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("Na: D2 %.6f eV, D1 %.6f eV" % (E_D2, E_D1))
print("example: E %s eV, p %.5g, k %.5g nm-1, <p> %.4g" % (EX_E, p_ex, k_ex, -pavg_si))
print("P2: E %.5g eV; C3: E1 %.5g eV" % (p2_eV, E1))
print("lobes", [round(float(L), 6) for L in lobes], "total %.2e" % total)
