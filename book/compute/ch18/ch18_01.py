"""Section 18.1 Variation and perturbation: two ways to approximate. Every number of the section,
its figure, practice items, challenges and solutions.

Writes compute/out/ch18_01.tex (\\opchemsetval lines, keys s181-...) and
figures/ch18_01_energy.{pdf,svg,csv}.

Registry values used (registry/data.json): constants h, m_e, e, a_0, E_h (for eV and for box
lengths in nm). Everything else is a model result computed here from its formula: 10/pi^2, the
matrix element -16/(9 pi^2), the minimum of a trial energy, and the exact energies of the sloped
box (diagonalized numerically in a basis of box functions).

Registry numbers check (work/ch17/flags_registry.json, findings N1-N12): all twelve concern
registry entries this section does not read (the sign convention of mu_B and g_e, the H and D
Balmer shells, Li I sources, Lyman A values, the HDEL limits, He I and Hg I conditions, Stern-
Gerlach history, the atomic_data group and bond lengths). The constants read here (h, m_e, e,
a_0, E_h) were verified by that check against CODATA 2022 without a finding. Nothing to handle.

Printed results follow from printed inputs: where a step prints its inputs, the result is
computed from the rounded values the text prints (marked "from printed").
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import ROOT, Values, const, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = ("#782F40", "#2E6DA4", "#946A00", "#1B3A5C",
                                            "#2C2A29", "#565554")
val = Values("ch18_01")

H = const("h")
HBAR = H / (2 * math.pi)
ME = const("m_e")
E = const("e")
A0 = const("a_0")
EH = const("E_h")
EH_EV = EH / E                                          # hartree in eV (27.211...)


def num(s):
    """A printed number back to a float."""
    return float(s)


def neg(s):
    """A printed negative number with a true minus sign for literal text (alt text)."""
    return s.replace("-", "−")


# ---------------------------------------------------------------------------------------
# Step 1: the box with the parabola x(L - x); units of E1 = h^2/(8 m L^2) = pi^2 hbar^2/(2 m L^2)
# Numerator (hbar^2/m) L^3/6, denominator L^5/30: E = 5 hbar^2/(m L^2) = (10/pi^2) E1
# ---------------------------------------------------------------------------------------
box_ratio = 10 / math.pi ** 2
val.add("s181-box-ratio", sig(box_ratio, 4))            # 1.013
box_pct = 100 * (box_ratio - 1)
val.add("s181-box-pct", sig(box_pct, 2))                # 1.3
assert sig(box_ratio, 4) == "1.013" and sig(box_pct, 2) == "1.3"
# check the integrals numerically (L = 1, hbar^2/m = 1)
xs = np.linspace(0, 1, 200001)
f = xs * (1 - xs)
num_int = np.trapezoid(f * 1.0, xs)                      # -(1/2) f'' = 1, so f * (-(1/2) f'') = f
den_int = np.trapezoid(f * f, xs)
assert abs(num_int - 1 / 6) < 1e-9 and abs(den_int - 1 / 30) < 1e-9
assert abs((num_int / den_int) / (math.pi ** 2 / 2) - box_ratio) < 1e-8
# probability density at the center of the box: normalized parabola 30/(16 L) against 2/L
dens_par = 30 / 16
dens_pct = 100 * (1 - dens_par / 2)
val.add("s181-box-dens-pct", sig(dens_pct, 2))          # 6.3

# ---------------------------------------------------------------------------------------
# Step 2, Worked example: hydrogen with exp(-alpha r^2); E/Eh = (3/2) u - 2 (2u/pi)^(1/2), u = alpha a0^2
# ---------------------------------------------------------------------------------------
def e_gauss(u):
    return 1.5 * u - 2 * math.sqrt(2 * u / math.pi)


u_min = 8 / (9 * math.pi)
e_min = e_gauss(u_min)
assert abs(e_min + 4 / (3 * math.pi)) < 1e-12
# a numerical check of the minimum
us = np.linspace(1e-6, 1.5, 150001)
es = 1.5 * us - 2 * np.sqrt(2 * us / math.pi)
assert abs(us[np.argmin(es)] - u_min) < 1e-4
val.add("s181-g-u", sig(u_min, 4))                      # 0.2829
val.add("s181-g-E", sig(e_min, 4))                      # -0.4244
val.add("s181-ehev", sig(EH_EV, 5))                     # 27.211
g_E_ev = num(sig(e_min, 4)) * num(sig(EH_EV, 5))        # from printed
val.add("s181-g-EeV", sig(g_E_ev, 4))                   # -11.55
# -E_h/2 printed as -13.606 eV, as in 18.2 and 18.3 (chapter editor, flag C3); half of the
# printed 27.211 is 13.6055, which rounds half-up to the same 13.606
ex_E_ev = -EH_EV / 2
val.add("s181-ex-EeV", sig(ex_E_ev, 5))                 # -13.606
assert sig(ex_E_ev, 5) == sig(-0.5 * num(sig(EH_EV, 5)), 5) == "-13.606"
g_diff = num(sig(e_min, 4)) - (-0.5)                    # from printed, in Eh
val.add("s181-g-diff", sig(g_diff, 3))                  # 0.0756
g_pct = 100 * g_diff / 0.5
val.add("s181-g-pct", sig(g_pct, 3))                    # 15.1
assert sig(g_pct, 3) == "15.1"
# density at the nucleus, normalized Gaussian (2 alpha/pi)^(3/2) against the 1s value 1/(pi a0^3)
g_dens = (2 * u_min / math.pi) ** 1.5 * math.pi
assert abs(g_dens - 64 / (27 * math.pi ** 2)) < 1e-12
val.add("s181-g-dens", sig(g_dens, 2))                  # 0.24
# mean distance from the nucleus: Gaussian (2/pi^(1/2)) (2 alpha)^(-1/2), exact 1s 3 a0/2
g_rmean = (2 / math.sqrt(math.pi)) * (2 * u_min) ** -0.5   # in a0
assert abs(g_rmean - 1.5) < 1e-12
rr = np.linspace(0, 40, 400001)
assert abs(np.trapezoid(rr ** 3 * np.exp(-2 * rr), rr) / np.trapezoid(rr ** 2 * np.exp(-2 * rr), rr)
           - 1.5) < 1e-8
assert abs(np.trapezoid(rr ** 3 * np.exp(-2 * u_min * rr ** 2), rr)
           / np.trapezoid(rr ** 2 * np.exp(-2 * u_min * rr ** 2), rr) - g_rmean) < 1e-8
val.add("s181-g-rmean", sig(g_rmean, 2))                # 1.5

# Your turn: the same Gaussian for the hydrogen-like ion Li2+ (Z = 3)
# E/Eh = (3/2) u - 2 Z (2u/pi)^(1/2); minimum at u = 8 Z^2/(9 pi), E = -4 Z^2/(3 pi); exact -Z^2/2
YT_Z = 3
val.add("s181-yt-Z", f"{YT_Z}")


def e_gauss_z(u, z):
    return 1.5 * u - 2 * z * math.sqrt(2 * u / math.pi)


yt_u = 8 * YT_Z ** 2 / (9 * math.pi)
yt_E = e_gauss_z(yt_u, YT_Z)
assert abs(yt_E + 4 * YT_Z ** 2 / (3 * math.pi)) < 1e-12
uz = np.linspace(1e-6, 6, 600001)
assert abs(uz[np.argmin(1.5 * uz - 2 * YT_Z * np.sqrt(2 * uz / math.pi))] - yt_u) < 1e-4
yt_ex = -YT_Z ** 2 / 2
val.add("s181-yt-u", sig(yt_u, 4))                      # 2.546
val.add("s181-yt-E", sig(yt_E, 4))                      # -3.820
val.add("s181-yt-ex", sig(yt_ex, 2))                    # -4.5
yt_pct = 100 * (num(sig(yt_E, 4)) - yt_ex) / (-yt_ex)    # from printed
val.add("s181-yt-pct", sig(yt_pct, 3))                  # 15.1
assert sig(yt_pct, 3) == sig(g_pct, 3)                  # the same fraction for every Z

# ---------------------------------------------------------------------------------------
# Figure 1: E(alpha)/Eh for the Gaussian against alpha a0^2, with the exact -1/2
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
UMAX = 1.5
YMIN, YMAX = -0.6, 0.35
uplot = [i * 0.01 for i in range(0, int(UMAX * 100) + 1)]
eplot = [e_gauss(u) for u in uplot]
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.plot(uplot, eplot, color=GARNET, lw=1.4, ls="-")
ax.plot([0, UMAX], [-0.5, -0.5], color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot([u_min], [e_min], marker="o", ms=4.5, mfc="white", mec=GARNET, mew=1.1, ls="none")
ax.annotate(f"best Gaussian\n{neg(sig(e_min, 4))} at {sig(u_min, 4)}", xy=(u_min, e_min),
            xytext=(0.10, -0.23), color=GARNET, ha="left", va="bottom",
            arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.6, shrinkA=1, shrinkB=3))
ax.text(1.0, -0.5 - 0.03, "exact ground state, −0.5", color=BLUE, ha="center", va="top")
ax.text(1.25, 0.17, "Gaussian trial function", color=GARNET, ha="right", va="bottom")
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.set_xlim(0, UMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xticks([0, 0.5, 1.0, 1.5])
ax.set_yticks([-0.4, -0.2, 0.0, 0.2])                   # no tick label at the corner (B3)
ax.set_xlabel(r"Exponent of the Gaussian, $\alpha a_0^2$")
ax.set_ylabel(r"Energy, $E$/$E_\mathrm{h}$")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_01_energy." + ext))
plt.close(fig)
csv_u = [i * 0.05 for i in range(0, int(UMAX * 20) + 1)]
with open(os.path.join(FIG, "ch18_01_energy.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Exponent, α a₀²", "Energy of the Gaussian, E/Eₕ", "Exact ground state, E/Eₕ",
                "Marker"])
    rows = [(u, f"{u:.2f}", f"{e_gauss(u):.4f}", "-0.5000", "") for u in csv_u]
    rows.append((u_min, f"{u_min:.4f}", f"{e_min:.4f}", "-0.5000", "open circle, minimum"))
    for r in sorted(rows, key=lambda r: r[0]):
        w.writerow(r[1:])
e_at_max = e_gauss(UMAX)
val.add("s181-fig-alt", (
    "Graph of the energy of a Gaussian trial function for hydrogen against its exponent: the "
    "curve's minimum stays above the exact energy."))
assert len(val.items[-1][1]) <= 150
val.add("s181-fig-long", (
    f"A curve on an exponent axis, α a₀², from 0 to {UMAX} and an energy axis, E/Eₕ, "
    f"from {neg(str(YMIN))} to {YMAX}. The solid curve, the energy of the Gaussian trial function, "
    f"starts at 0 for an exponent of 0, falls steeply to a minimum of {neg(sig(e_min, 4))} at "
    f"{sig(u_min, 4)}, marked by an open circle, and then rises nearly in a straight line to "
    f"{sig(e_at_max, 2)} at {UMAX}. A dashed horizontal line at {neg('-0.5')} marks the exact "
    f"ground-state energy of hydrogen with a fixed nucleus. The curve never reaches the dashed "
    f"line; at its minimum it lies {sig(g_diff, 3)} Eₕ above it, {sig(g_pct, 3)} percent of the "
    f"exact energy."))

# ---------------------------------------------------------------------------------------
# Step 3: the sloped box, H = H_box + dV x/L, basis psi_n = (2/L)^(1/2) sin(n pi x/L)
# matrix elements of x/L: 1/2 on the diagonal; -8 m n/(pi^2 (m^2 - n^2)^2) for m + n odd; 0 else
# ---------------------------------------------------------------------------------------
def xel(m, n):
    if m == n:
        return 0.5
    if (m + n) % 2 == 1:
        return -8 * m * n / (math.pi ** 2 * (m * m - n * n) ** 2)
    return 0.0


x12 = xel(1, 2)
assert abs(x12 + 16 / (9 * math.pi ** 2)) < 1e-12
# numerical check of the integral (2/L) int sin(pi x/L) (x/L) sin(2 pi x/L) dx
assert abs(2 * np.trapezoid(np.sin(np.pi * xs) * xs * np.sin(2 * np.pi * xs), xs) - x12) < 1e-9
val.add("s181-x12", sig(abs(x12), 4))                   # 0.1801


def exact_sloped(dv, nbasis=60, level=0):
    """Exact level (0 = ground) of the sloped box in units of E1, by diagonalization."""
    hm = np.zeros((nbasis, nbasis))
    for i in range(nbasis):
        for j in range(nbasis):
            hm[i, j] = dv * xel(i + 1, j + 1)
        hm[i, i] += (i + 1) ** 2
    return np.linalg.eigvalsh(hm)[level]


assert abs(exact_sloped(2.0, 60) - exact_sloped(2.0, 120)) < 1e-10


def secular(h11, h22, h12):
    mid, half = (h11 + h22) / 2, (h22 - h11) / 2
    rt = math.sqrt(half * half + h12 * h12)
    return mid - rt, mid + rt


DV = 2.0                                                # chosen tilt, in units of E1
val.add("s181-sl-dv", f"{DV:.0f}")
h11, h22 = 1 + DV / 2, 4 + DV / 2
val.add("s181-sl-h11", f"{h11:.0f}")                    # 2
val.add("s181-sl-h22", f"{h22:.0f}")                    # 5
h12p = num(sig(abs(x12), 4)) * DV                       # from printed 0.1801
val.add("s181-sl-h12", sig(-h12p, 4))                   # -0.3602
lo, hi = secular(h11, h22, -h12p)
val.add("s181-sl-lo", sig(lo, 5))                       # 1.9574
val.add("s181-sl-hi", sig(hi, 5))                       # 5.0426
c21 = (num(sig(lo, 5)) - h11) / (-h12p)                 # c2/c1 from printed
val.add("s181-sl-c21", sig(c21, 2))                     # 0.12
ex_lo = exact_sloped(DV)
ex_hi = exact_sloped(DV, level=1)
val.add("s181-sl-exact", sig(ex_lo, 5))                 # exact ground level, 1.9570
assert ex_lo <= lo and ex_hi <= hi                      # the bounds hold
assert sig(ex_lo, 5) != sig(lo, 5)
drop = h11 - num(sig(lo, 5))                            # from printed: first order minus lower root
val.add("s181-sl-drop", sig(drop, 3))                   # 0.0426
# second order with psi_2 as the only other level: -(0.1801 dV)^2/(E2 - E1) = -(0.3602)^2/3
so2 = -(h12p ** 2) / 3
val.add("s181-sl-so2", sig(so2, 3))                     # -0.0432
val.add("s181-sl-gap", sig(h12p / 3, 2))                # |H12|/(E2 - E1) = 0.12
# the exact shift below first order
ex_drop = h11 - num(sig(ex_lo, 5))                     # from printed

# limiting case: the error of first order for dV = E1 and dV = 2 E1, and their ratio
err1 = (1 + 0.5) - exact_sloped(1.0)
err2 = (1 + 1.0) - exact_sloped(2.0)
val.add("s181-lim-err1", sig(err1, 3))
val.add("s181-lim-err2", sig(err2, 3))
val.add("s181-lim-ratio", sig(num(sig(err2, 3)) / num(sig(err1, 3)), 3))  # from printed
val.add("s181-lim-sq", f"{(DV / 1.0) ** 2:.0f}")       # the square of the tilt ratio, 4
assert 3.8 < err2 / err1 < 4.1

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 oscillator with exp(-alpha x^2): E = hbar^2 alpha/(2m) + k_f/(8 alpha); minimum exact hbar omega/2
# (symbolic; check numerically for unit values)
ka, mm = 1.0, 1.0
al = np.linspace(0.01, 3, 300001)
eo = al / (2 * mm) + ka / (8 * al)
assert abs(eo.min() - 0.5 * math.sqrt(ka / mm)) < 1e-6

# P2 electron in a box of 1.00 nm, parabola against exact (eV)
p2_L = 1.00e-9
val.add("s181-p2-L", f"{p2_L * 1e9:.2f}")              # 1.00 nm
p2_E1 = H ** 2 / (8 * ME * p2_L ** 2) / E
p2_E1J = H ** 2 / (8 * ME * p2_L ** 2)
p2_exp = math.floor(math.log10(p2_E1J))
p2_E1J_m = sig(p2_E1J / 10 ** p2_exp, 3)                # 6.02 (three figures, as L = 1.00 nm)
val.add("s181-p2-E1J-m", p2_E1J_m)
val.add("s181-p2-E1J-e", f"{p2_exp}")                   # -20
p2_e_exp = math.floor(math.log10(E))
p2_e_m = sig(E / 10 ** p2_e_exp, 4)                     # 1.602 (four figures, the book's convention)
val.add("s181-p2-e-m", p2_e_m)
val.add("s181-p2-e-e", f"{p2_e_exp}")                   # -19
p2_E1p = num(p2_E1J_m) * 10 ** p2_exp / (num(p2_e_m) * 10 ** p2_e_exp)   # from printed
val.add("s181-p2-E1", sig(p2_E1p, 3))                   # 0.376 eV
assert sig(p2_E1p, 3) == sig(p2_E1, 3)
p2_Et = num(sig(box_ratio, 4)) * num(sig(p2_E1p, 3))    # from printed 1.013 and 0.376
val.add("s181-p2-Et", sig(p2_Et, 3))                    # 0.381 eV
assert sig(p2_Et, 3) == sig(box_ratio * p2_E1, 3)
p2_excess = box_ratio - 1                               # (10/pi^2 - 1), the gap in units of E1
val.add("s181-p2-excess", sig(p2_excess, 4))            # 0.01321
p2_gap = num(sig(p2_excess, 4)) * num(sig(p2_E1p, 3)) * 1000   # meV, from printed
val.add("s181-p2-gap", sig(p2_gap, 3))                  # 4.97 meV
assert abs(p2_gap - p2_excess * p2_E1 * 1000) < 0.01
# (b) the same gap for a quantum well 10.0 nm wide (chapter editor, flag C12: the item no longer
# repeats 15.1's box energies; E1 is given, and the student scales the gap as 1/L^2)
p2_L2 = 10.0e-9
val.add("s181-p2-L2", f"{p2_L2 * 1e9:.1f}")            # 10.0 nm, chosen
p2_fac = (p2_L / p2_L2) ** 2
val.add("s181-p2-fac", sig(p2_fac, 3))                  # 0.0100
p2_gap2 = num(sig(p2_gap, 3)) * num(sig(p2_fac, 3))     # from printed
val.add("s181-p2-gap2", sig(p2_gap2, 3))                # 0.0497 meV
assert sig(p2_gap2, 3) == sig(p2_excess * H ** 2 / (8 * ME * p2_L2 ** 2) / E * 1000, 3)

# P3 electron in a conjugated chain of 1.20 nm with 0.100 V across it
p3_L = 1.20e-9
val.add("s181-p3-L", f"{p3_L * 1e9:.2f}")              # 1.20 nm
p3_U = 0.100                                            # V, chosen
val.add("s181-p3-U", f"{p3_U:.3f}")
p3_dv = E * p3_U / E                                    # Delta V = e U, in eV (e U / e)
val.add("s181-p3-dv", f"{p3_dv:.3f}")                   # 0.100 eV
p3_shift = num(f"{p3_dv:.3f}") / 2                      # first order, Delta V/2, from printed
val.add("s181-p3-shift", f"{p3_shift:.4f}")             # 0.0500 eV
assert abs(p3_shift - 0.5 * p3_dv) < 1e-12
p3_E1 = H ** 2 / (8 * ME * p3_L ** 2) / E
val.add("s181-p3-E1", sig(p3_E1, 3))                    # 0.261 eV
p3_E21 = 3 * num(sig(p3_E1, 3))                         # from printed
val.add("s181-p3-E21", sig(p3_E21, 3))                  # 0.783 eV
p3_ratio = p3_dv / num(sig(p3_E21, 3))
val.add("s181-p3-ratio", sig(p3_ratio, 2))              # 0.13
p3_x12 = num(sig(abs(x12), 4)) * p3_dv                  # |H12| in eV
p3_so2 = -(p3_x12 ** 2) / num(sig(p3_E21, 3))           # second order, two-level, ground state
val.add("s181-p3-h12", sig(p3_x12, 3))
val.add("s181-p3-so2", sig(p3_so2 * 1000, 2))           # meV

# P4 two trial functions for the hydrogen atom: the best Gaussian (-0.4244 Eh, Example) and the
# exponential exp(-r/a) at a = 2 a0, E/Eh = (1/2)(a0/a)^2 - a0/a (Section 17.1's energies)
P4_A = 2                                                # a = 2 a0, chosen
val.add("s181-p4-a", f"{P4_A}")


def e_exp(a):                                           # a in units of a0
    return 0.5 / a ** 2 - 1 / a


p4_E = e_exp(P4_A)
assert abs(p4_E + 0.375) < 1e-15
val.add("s181-p4-E", sig(p4_E, 3))                      # -0.375
p4_pct = 100 * (num(sig(p4_E, 3)) + 0.5) / 0.5          # from printed
val.add("s181-p4-pct", sig(p4_pct, 2))                  # 25
assert num(sig(e_min, 4)) < num(sig(p4_E, 3))           # the Gaussian is the better bound
# the box functions x^2(L-x)^2 are still used in C18.2 (f2, d2)
f2 = xs ** 2 * (1 - xs) ** 2
d2 = 2 * xs * (1 - xs) * (1 - 2 * xs)
assert abs(0.5 * np.trapezoid(d2 * d2, xs) / np.trapezoid(f2 * f2, xs) - 6) < 1e-6
p4_exact = math.pi ** 2 / 2                             # box E1 in hbar^2/(m L^2), used in C18.2

# P5 a step of 50.0 meV under the last quarter of a chain (x from 3L/4 to L): first-order shift
# = dV times the probability in that quarter, P_n = 1/4 + sin(3 n pi/2)/(2 n pi)
p5_dv = 50.0                                            # meV, chosen
val.add("s181-p5-dv", f"{p5_dv:.1f}")


def p_quarter(n):
    return 0.25 + math.sin(1.5 * n * math.pi) / (2 * n * math.pi)


for n in range(1, 6):
    pr = 2 * np.trapezoid(np.where(xs > 0.75, np.sin(n * np.pi * xs) ** 2, 0.0), xs)
    assert abs(pr - p_quarter(n)) < 1e-4
p5_P1, p5_P2 = p_quarter(1), p_quarter(2)
assert abs(p5_P2 - 0.25) < 1e-12
val.add("s181-p5-P1", sig(p5_P1, 3))                    # 0.0908
val.add("s181-p5-P2", f"{p5_P2:.2f}")                   # 0.25 (exactly 1/4)
p5_s1 = num(sig(p5_P1, 3)) * p5_dv                      # from printed
p5_s2 = p5_P2 * p5_dv
val.add("s181-p5-s1", sig(p5_s1, 3))                    # 4.54 meV
val.add("s181-p5-s2", sig(p5_s2, 3))                    # 12.5 meV
p5_dt = num(sig(p5_s2, 3)) - num(sig(p5_s1, 3))         # from printed
val.add("s181-p5-dt", sig(p5_dt, 3))                    # 7.96 meV
assert abs(p5_dt - p5_dv / (2 * math.pi)) < 0.01

# P6 secular quadratic with chosen H11, H22, H12 (eV)
p6 = (-1.20, -0.40, -0.25)
val.add("s181-p6-h11", f"{p6[0]:.2f}")
val.add("s181-p6-h22", f"{p6[1]:.2f}")
val.add("s181-p6-h12", f"{p6[2]:.2f}")
p6_mid = (p6[0] + p6[1]) / 2
p6_half = (p6[1] - p6[0]) / 2
val.add("s181-p6-mid", f"{p6_mid:.2f}")                 # -0.80
val.add("s181-p6-half", f"{p6_half:.2f}")               # 0.40
p6_rt = math.sqrt(num(f"{p6_half:.2f}") ** 2 + p6[2] ** 2)
val.add("s181-p6-rt", sig(p6_rt, 3))                    # 0.472
p6_lo = num(f"{p6_mid:.2f}") - num(sig(p6_rt, 3))       # from printed
p6_hi = num(f"{p6_mid:.2f}") + num(sig(p6_rt, 3))
val.add("s181-p6-lo", f"{p6_lo:.2f}")                   # -1.27
val.add("s181-p6-hi", f"{p6_hi:.2f}")                   # -0.33
# c2/c1 from E- kept to three decimals (-0.80 - 0.472 = -1.272), so the small difference
# E- - H11 keeps two figures
p6_lo3 = num(f"{p6_mid:.2f}") - num(sig(p6_rt, 3))      # from printed
val.add("s181-p6-lo3", f"{p6_lo3:.3f}")                 # -1.272
p6_c21 = (num(f"{p6_lo3:.3f}") - p6[0]) / p6[2]         # from printed
val.add("s181-p6-c21", sig(p6_c21, 2))                  # 0.29
p6_lo_full = p6_mid - math.sqrt(p6_half ** 2 + p6[2] ** 2)
assert sig(p6_c21, 2) == sig((p6_lo_full - p6[0]) / p6[2], 2)
val.add("s181-p6-dlo", f"{p6[0] - p6_lo:.2f}")          # 0.07
val.add("s181-p6-dhi", f"{p6_hi - p6[1]:.2f}")          # 0.07
assert abs(p6_lo ** 2 - (p6[0] + p6[1]) * p6_lo + (p6[0] * p6[1] - p6[2] ** 2)) < 2e-3

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 cubic term vanishes in first order; quartic does not (symbolic; check for v = 0..3)
xo = np.linspace(-12, 12, 400001)
herm = [np.ones_like(xo), 2 * xo, 4 * xo ** 2 - 2, 8 * xo ** 3 - 12 * xo]
for hv in herm:
    dens = (hv * np.exp(-xo ** 2 / 2)) ** 2
    assert abs(np.trapezoid(xo ** 3 * dens, xo)) < 1e-8 * np.trapezoid(dens, xo)
    assert np.trapezoid(xo ** 4 * dens, xo) > 0

# C2 box with x(L-x) + c x^2 (L-x)^2: E(c) in hbar^2/(m L^2) from polynomial integrals (L = 1)
T11, T12, T22 = 1 / 6, 1 / 30, 1 / 105                 # (1/2) int f_i' f_j' dx
S11, S12, S22 = 1 / 30, 1 / 140, 1 / 630               # int f_i f_j dx
f1 = xs * (1 - xs)
d1 = 1 - 2 * xs
for (a, b, t) in ((d1, d1, T11), (d1, d2, T12), (d2, d2, T22)):
    assert abs(0.5 * np.trapezoid(a * b, xs) - t) < 1e-9
for (a, b, s) in ((f1, f1, S11), (f1, f2, S12), (f2, f2, S22)):
    assert abs(np.trapezoid(a * b, xs) - s) < 1e-10


def e_c(c):
    return (T11 + 2 * c * T12 + c * c * T22) / (S11 + 2 * c * S12 + c * c * S22)


cs = np.linspace(-3, 3, 600001)
ecs = e_c(cs)
c_best = cs[np.argmin(ecs)]
# refine with the generalized eigenvalue problem of the two functions
Tm = np.array([[T11, T12], [T12, T22]])
Sm = np.array([[S11, S12], [S12, S22]])
w_, v_ = np.linalg.eig(np.linalg.solve(Sm, Tm))
k = int(np.argmin(w_.real))
e_best = w_.real[k]
c_best = v_[1, k].real / v_[0, k].real
assert abs(e_c(c_best) - e_best) < 1e-10
val.add("s181-c2-c", sig(c_best, 3))
val.add("s181-c2-E", sig(e_best, 7))                    # in hbar^2/(m L^2)
val.add("s181-c2-exact", sig(p4_exact, 7))
c2_ratio = e_best / p4_exact
c2_pct = 100 * (num(sig(e_best, 7)) / num(sig(p4_exact, 7)) - 1)   # from printed
val.add("s181-c2-pct", sig(c2_pct, 2))
assert sig(c2_pct, 2) == sig(100 * (c2_ratio - 1), 2)
for key_, fr in (("T11", (1, 6)), ("T12", (1, 30)), ("T22", (1, 105)), ("S11", (1, 30)),
                 ("S12", (1, 140)), ("S22", (1, 630))):
    assert abs(fr[0] / fr[1] - {"T11": T11, "T12": T12, "T22": T22, "S11": S11, "S12": S12,
                                "S22": S22}[key_]) < 1e-15
    val.add(f"s181-c2-{key_}", f"{fr[0]}/{fr[1]}")
val.add("s181-c2-boxpct", sig(box_pct, 2))
# E at c = 0 is 5 (the parabola)
assert abs(e_c(0) - 5) < 1e-12
val.add("s181-c2-E0", f"{e_c(0):.0f}")                  # T11/S11 = 5

# C3 sloped box: first order, first plus second (two-level), secular, exact for dV = E1 and 10 E1
c3 = {}
for tag, dv in (("a", 1.0), ("b", 10.0)):
    fo = 1 + dv / 2
    h12 = num(sig(abs(x12), 4)) * dv                    # from printed 0.1801
    so = fo - h12 ** 2 / 3
    lo_, _ = secular(fo, 4 + dv / 2, -h12)
    ex = exact_sloped(dv)
    c3[tag] = (fo, so, lo_, ex)
    if tag == "b":
        val.add(f"s181-c3{tag}-dv", f"{dv:.0f}")
    val.add(f"s181-c3{tag}-h12", sig(-h12, 4))
    val.add(f"s181-c3{tag}-fo", sig(fo, 4))
    val.add(f"s181-c3{tag}-so", sig(so, 4))
    val.add(f"s181-c3{tag}-lo", sig(lo_, 4))
    val.add(f"s181-c3{tag}-ex", sig(ex, 4))
    fopct = 100 * (num(sig(fo, 4)) - num(sig(ex, 4))) / num(sig(ex, 4))   # from printed
    val.add(f"s181-c3{tag}-fopct", sig(fopct, 2))
    val.add(f"s181-c3{tag}-gap", sig(h12 / 3, 2))       # |H12|/(E2 - E1)
    assert ex <= lo_ <= fo
val.write()

if __name__ == "__main__":
    for k_, v in val.items:
        if not k_.endswith(("-alt", "-long")):
            print(k_, v)
