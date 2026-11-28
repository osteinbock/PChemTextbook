"""Section 20.2 pi electrons: delocalization and aromaticity: every number, both figures, the
table, the Worked example, the practice items, challenges and solutions.

Writes compute/out/ch20_02.tex (\\opchemsetval lines), figures/ch20_02_det.{pdf,svg,csv} and
figures/ch20_02_rings.{pdf,svg,csv}.

Hueckel model: E = alpha + x beta, with x = (E - alpha)/beta (beta < 0, so x > 0 is bonding).
The x values are the eigenvalues of the matrix with 1 for each bonded pair of carbons and 0
elsewhere (the Hueckel matrix minus alpha 1, divided by beta), found here with numpy.

Registry values used (registry/data.json):
- species.C6H6/C6H10/C6H12.dHf_298_g: benzene's stabilization, recomputed exactly as Section 3.2
  does (compute/ch03/ch03_02.py): every formation enthalpy first rounded to 0.1 kJ/mol (3.2's
  table), then the hydrogenation enthalpies from the rounded values. This prints 206.0, 356.4 and
  150.4 kJ/mol, the numbers Section 3.2 prints. (The registry derive, from unrounded values, gives
  150.3; the 0.1 kJ/mol difference is far below the stated uncertainties, +-0.9 and +-0.98 kJ/mol.)
- species.C2H6/C2H4/C6H6.bond_length_CC_cccbdb (angstrom, x 100 for pm). Benzene's 1.397 A was
  read on the CCCBDB page by the writer on 2026-11-14 (row rCC 1.397, 1966Herzberg).
- species.C40H56.uv_vis_absorption_hexane_photochemcad (beta-carotene, 451.0 nm, hexane).
- species.C6H6.uv_absorption_cyclohexane_photochemcad (254.8 nm, cyclohexane).
- constants h, c, e, N_A for unit conversions (1 eV per molecule = e N_A).

Registry check work/ch19/flags_registry.json: N10 (missing polyene maxima) is the one finding that
touches this section. Decision: the diphenylpolyenes are not added; beta-carotene stays the one
measured polyene, and short chains are compared with the box model in relative terms only.
N1-N9 concern values this script does not read.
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
from registry import ROOT, Values, const, sig, species  # noqa: E402
from decimal import Decimal, ROUND_HALF_UP  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch20_02")


def r1(x):
    """Half-up rounding to 0.1, as Section 3.2's script does (its table values)."""
    return float(Decimal(repr(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def d(x, places=3):
    """|x| to a fixed number of decimals through the shared sig()."""
    x = abs(x)
    if x < 1e-12:
        return "0"
    n = places + int(math.floor(math.log10(x))) + 1
    return sig(x, max(n, 1))


def f(s):
    return float(s)


# ---------------------------------------------------------------------------------------
# Constants and conversions
# ---------------------------------------------------------------------------------------
h, c, e, NA = const("h"), const("c"), const("e"), const("N_A")
EV_KJ = e * NA / 1000.0                 # kJ/mol per eV
HCN = h * c * NA                        # J m mol-1, Eq. 0.1: E_m = N_A h c / lambda
val.add("s202-evkj", sig(EV_KJ, 5))     # 96.485


def lam_nm(e_kj):
    return HCN / (e_kj * 1000.0) * 1e9


def e_kj(lam):
    return HCN / (lam * 1e-9) / 1000.0


# ---------------------------------------------------------------------------------------
# Benzene's stabilization, as Section 3.2 computes it
# ---------------------------------------------------------------------------------------
F_bz, F_ene, F_ane = (r1(species(k, "dHf_298_g")) for k in ("C6H6", "C6H10", "C6H12"))
bz_h = r1(F_ane - F_bz)                 # benzene + 3 H2 -> cyclohexane
qe = r1(F_ane - F_ene)                  # cyclohexene + H2 -> cyclohexane
bz_3 = r1(3 * qe)
stab = r1(bz_h - bz_3)                  # positive: benzene lies lower
assert abs(bz_h + 206.0) < 1e-9 and abs(bz_3 + 356.4) < 1e-9 and abs(stab - 150.4) < 1e-9
val.add("s202-bz-h", f"{abs(bz_h):.1f}")
val.add("s202-bz-3", f"{abs(bz_3):.1f}")
val.add("s202-stab", f"{stab:.1f}")

# |beta| from 2|beta| = stabilization (printed inputs -> printed result)
beta_kj_s = sig(stab / 2, 3)            # 75.2
beta_kj = f(beta_kj_s)
val.add("s202-beta", beta_kj_s)
beta_ev_s = sig(beta_kj / EV_KJ, 3)     # 0.779
val.add("s202-beta-ev", beta_ev_s)

# ---------------------------------------------------------------------------------------
# Hueckel matrices
# ---------------------------------------------------------------------------------------


def chain(N):
    M = np.zeros((N, N))
    for i in range(N - 1):
        M[i, i + 1] = M[i + 1, i] = 1.0
    return M


def ring(N):
    M = chain(N)
    M[0, N - 1] = M[N - 1, 0] = 1.0
    return M


def xvals(M):
    """x values, largest (most bonding) first, with eigenvectors as columns."""
    w, v = np.linalg.eigh(M)
    idx = np.argsort(-w)
    return w[idx], v[:, idx]


def e_pi(x, n_el):
    """Sum of x over the filled orbitals (two per orbital, one in the last if odd)."""
    tot, left = 0.0, n_el
    for xi in x:
        if left <= 0:
            break
        k = min(2, left)
        tot += k * xi
        left -= k
    return tot


# ethene
x2, v2 = xvals(chain(2))
assert np.allclose(x2, [1, -1])
val.add("s202-eth-c", d(1 / math.sqrt(2), 3))          # 0.707

# butadiene: exact roots of x^4 - 3x^2 + 1 = 0
xsq_p, xsq_m = (3 + math.sqrt(5)) / 2, (3 - math.sqrt(5)) / 2
x4, v4 = xvals(chain(4))
assert np.allclose(sorted(x4), sorted([math.sqrt(xsq_p), math.sqrt(xsq_m),
                                       -math.sqrt(xsq_p), -math.sqrt(xsq_m)]))
val.add("s202-bd-sqrt5", d(math.sqrt(5), 3))            # 2.236
val.add("s202-bd-xsq1", d(xsq_p, 3))                    # 2.618
val.add("s202-bd-xsq2", d(xsq_m, 3))                    # 0.382
val.add("s202-bd-x1", d(x4[0], 3))                      # 1.618
val.add("s202-bd-x2", d(x4[1], 3))                      # 0.618
epi4 = e_pi(x4, 4)
val.add("s202-bd-epi", d(epi4, 3))                      # 4.472
deloc4 = epi4 - 4.0
val.add("s202-bd-deloc", d(deloc4, 3))                  # 0.472
# sign change used in the text to bracket a root: det at x = 0.6 and 0.65


def p4(x):
    return x ** 4 - 3 * x ** 2 + 1


val.add("s202-bd-pa", d(p4(0.6), 3))
val.add("s202-bd-pb", d(p4(0.65), 3))
assert p4(0.6) > 0 > p4(0.65)
val.add("s202-bd-xa", "0.6")
val.add("s202-bd-xb", "0.65")
# eigenvector coefficients of butadiene's HOMO (orbital 2) and lowest orbital
c1 = v4[:, 0] * np.sign(v4[0, 0])
c2 = v4[:, 1] * np.sign(v4[0, 1])
for j in range(4):
    val.add(f"s202-bd-c1{j+1}", d(c1[j], 3))
    val.add(f"s202-bd-c2{j+1}", d(c2[j], 3))
assert c2[0] > 0 and c2[1] > 0 and c2[2] < 0 and c2[3] < 0
# Your turn: butadiene's delocalization energy in kJ/mol, from the printed values
yt = f(d(deloc4, 3)) * beta_kj
val.add("s202-yt-bd", sig(yt, 3))                       # 35.5

# hexatriene
x6c, v6c = xvals(chain(6))
for k in range(3):
    val.add(f"s202-ht-x{k+1}", d(x6c[k], 3))
epi6c = e_pi(x6c, 6)
val.add("s202-ht-epi", d(epi6c, 3))
deloc6c = epi6c - 6.0
val.add("s202-ht-deloc", d(deloc6c, 3))
val.add("s202-ht-deloc-kj", sig(f(d(deloc6c, 3)) * beta_kj, 3))
val.add("s202-ht-factor", sig(2 / f(d(deloc6c, 3)), 3))        # benzene's 2 over hexatriene's
# benzene against the open chain of six, from the printed 6.988 (8 - 6.988)
val.add("s202-bz-ht", d(8 - f(d(epi6c, 3)), 3))                 # 1.012

# benzene
x6r, v6r = xvals(ring(6))
assert np.allclose(x6r, [2, 1, 1, -1, -1, -2])
epi6r = e_pi(x6r, 6)
assert abs(epi6r - 8) < 1e-9
# cyclobutadiene
x4r, _ = xvals(ring(4))
assert np.allclose(x4r, [2, 0, 0, -2])
epi4r = e_pi(x4r, 4)
assert abs(epi4r - 4) < 1e-9

# planar rings of eight and ten carbons: delocalization energy against isolated double bonds
x8r, _ = xvals(ring(8))
x10r, _ = xvals(ring(10))
deloc8 = e_pi(x8r, 8) - 8
deloc10 = e_pi(x10r, 10) - 10
assert abs(x8r[3]) < 1e-9 and abs(x8r[4]) < 1e-9        # eight: two electrons in the nonbonding pair
val.add("s202-r8-deloc", d(deloc8, 3))                  # 1.657
val.add("s202-r10-deloc", d(deloc10, 3))                # 2.944

# ring formula check
for N in (4, 5, 6):
    xr = sorted(2 * math.cos(2 * math.pi * m / N) for m in range(N))
    assert np.allclose(sorted(xvals(ring(N))[0]), xr)

# ---------------------------------------------------------------------------------------
# Bond lengths (pm)
# ---------------------------------------------------------------------------------------
r_cc = species("C2H6", "bond_length_CC_cccbdb") * 100
r_cdc = species("C2H4", "bond_length_CC_cccbdb") * 100
r_bz = species("C6H6", "bond_length_CC_cccbdb") * 100
val.add("s202-r-cc", f"{r_cc:.1f}")
val.add("s202-r-cdc", f"{r_cdc:.1f}")
val.add("s202-r-bz", f"{r_bz:.1f}")
assert r_cdc < r_bz < r_cc

# ---------------------------------------------------------------------------------------
# Chains: HOMO-LUMO gaps, the box model, beta-carotene
# ---------------------------------------------------------------------------------------


def chain_gap(N):
    """HOMO-LUMO gap of a neutral chain of N (even) carbons, in |beta|."""
    return 4 * math.sin(math.pi / (2 * (N + 1)))


for N in (2, 4, 6, 22):
    xc = xvals(chain(N))[0]
    assert abs((xc[N // 2 - 1] - xc[N // 2]) - chain_gap(N)) < 1e-9
gaps = {N: chain_gap(N) for N in (2, 4, 6, 22)}
assert abs(gaps[2] - 2) < 1e-12
val.add("s202-gap2", "2")                # exactly 2 for ethene
val.add("s202-gap4", d(gaps[4], 3))      # 1.236
val.add("s202-gap6", d(gaps[6], 3))      # 0.890
val.add("s202-gap22", d(gaps[22], 3))    # 0.273
# relative to ethene: Hueckel against the box with L = (N + 1) bond lengths
for N in (4, 6, 22):
    val.add(f"s202-rel{N}", d(gaps[N] / gaps[2], 3))
    val.add(f"s202-box{N}", d(3 / (N + 1), 3))
# long-chain limit 2 pi/(N+1)
val.add("s202-lim22", d(2 * math.pi / 23, 3))
# chain of 22 (beta-carotene's conjugated chain as a uniform Hueckel chain)
x22, _ = xvals(chain(22))
epi22 = e_pi(x22, 22)
val.add("s202-c22-epi", d(epi22, 3))
val.add("s202-c22-deloc", d(f(d(epi22, 3)) - 22, 3))
# beta-carotene's counts (chapter editor, flag C30): the conjugated C=C bonds from the registry
# entry's name, as Section 15.1's script reads them, and the chain of two carbons per bond
import re  # noqa: E402
from registry import DATA  # noqa: E402
CAR_CC = int(re.search(r"(\d+) conjugated C=C", DATA["species"]["C40H56"]["_name"]).group(1))
assert 2 * CAR_CC == 22                 # the chain of 22 carbons used for x22, gaps[22] and the table
val.add("s202-car-cc", str(CAR_CC))
val.add("s202-car-N", str(2 * CAR_CC))

# energies with the thermochemical |beta|
bz_gap_kj_s = sig(2 * beta_kj, 4)                       # 150.4
bz_gap_kj = f(bz_gap_kj_s)
val.add("s202-bzgap-kj", bz_gap_kj_s)
bzgap_ev_s = sig(bz_gap_kj / EV_KJ, 3)                  # 1.56
val.add("s202-bzgap-ev", bzgap_ev_s)
val.add("s202-bzgap-nm", sig(lam_nm(bz_gap_kj), 3))     # 795
lam_bz = species("C6H6", "uv_absorption_cyclohexane_photochemcad")["wavelength"]
e_bz = e_kj(lam_bz)
val.add("s202-bz-lam", f"{lam_bz:.1f}")
bz_ev_s = sig(e_bz / EV_KJ, 3)                          # 4.87
val.add("s202-bz-ev", bz_ev_s)
val.add("s202-bz-kj", sig(e_bz, 4))                     # 469.5
val.add("s202-bz-ratio", sig(f(bz_ev_s) / f(bzgap_ev_s), 2))      # 3.1, from the printed eV
beta_spec_bz = f(sig(e_bz, 4)) / 2
val.add("s202-beta-bzspec", sig(beta_spec_bz, 3))       # 235

g22_s = d(gaps[22], 3)
# from the printed 0.273 and 75.2 kJ/mol, with no rounded intermediate (numbers flag N3)
car_gap_kj = f(g22_s) * beta_kj                         # 20.53
val.add("s202-car-gap-kj", sig(car_gap_kj, 3))
car_gap_ev_s = sig(car_gap_kj / EV_KJ, 3)               # 0.213
val.add("s202-car-gap-ev", car_gap_ev_s)
val.add("s202-car-gap-um", sig(lam_nm(car_gap_kj) / 1000, 3))   # 5.83
lam_car = species("C40H56", "uv_vis_absorption_hexane_photochemcad")["lambda_max"]
e_car = e_kj(lam_car)
val.add("s202-car-lam", f"{lam_car:.1f}")
car_ev_s = sig(e_car / EV_KJ, 3)                        # 2.75
val.add("s202-car-ev", car_ev_s)
val.add("s202-car-kj", sig(e_car, 4))                   # 265.2
val.add("s202-car-ratio", sig(f(car_ev_s) / f(car_gap_ev_s), 2))   # 13, from the printed eV
beta_spec_car = e_car / f(g22_s)                        # numbers flag N4: 972, not 971
val.add("s202-beta-carspec", sig(beta_spec_car, 3))     # 972 (not printed since the editor's cut)
val.add("s202-beta-carspec-ratio", sig(beta_spec_car / f(sig(beta_spec_bz, 3)), 2))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P allyl: -x^3 + 2x = 0 -> x = 0, +-sqrt 2
x3, _ = xvals(chain(3))
assert np.allclose(x3, [math.sqrt(2), 0, -math.sqrt(2)])
s2 = d(math.sqrt(2), 3)                                  # 1.414
val.add("s202-al-x", s2)
val.add("s202-al-2x", d(2 * f(s2), 3))                   # 2.828
val.add("s202-al-deloc", d(2 * f(s2) - 2, 3))            # 0.828
val.add("s202-al-deloc-kj", sig(f(d(2 * f(s2) - 2, 3)) * beta_kj, 3))
# P cyclopentadienyl: N = 5 ring
x5r, _ = xvals(ring(5))
val.add("s202-cp-x1", d(x5r[1], 3))                      # 0.618
val.add("s202-cp-x2", d(x5r[3], 3))                      # 1.618
val.add("s202-cp-c72", d(math.cos(2 * math.pi / 5), 3))  # 0.309
val.add("s202-cp-c144", d(math.cos(4 * math.pi / 5), 3)) # 0.809
epi5 = e_pi(x5r, 6)
val.add("s202-cp-epi", d(epi5, 3))                       # 6.472
# against two isolated double bonds (4 alpha + 4 beta) plus a lone pair at alpha
val.add("s202-cp-deloc", d(epi5 - 4, 3))                 # 2.472
val.add("s202-cp-2x1", d(2 * x5r[1], 3))                 # 1.236 (two electrons in each of the pair)
# P nodes: butadiene's LUMO (orbital 3) coefficients, sign fixed so that c1 > 0
c3 = v4[:, 2] * np.sign(v4[0, 2])
assert c3[0] > 0 and c3[1] < 0 and c3[2] < 0 and c3[3] > 0
for j in range(4):
    val.add(f"s202-bd-c3{j+1}", d(c3[j], 3))
# C gap: the ratio of the Hueckel and box gaps for long chains approaches pi/3
val.add("s202-pi3", d(math.pi / 3, 3))
val.add("s202-c22-ratio", d(f(d(gaps[22] / gaps[2], 3)) / f(d(3 / 23, 3)), 3))
# P hexatriene sums written out: 2(x1 + x2 + x3)
val.add("s202-ht-sum", d(x6c[0] + x6c[1] + x6c[2], 3))


# P bisection: hexatriene's reduced determinant x^6 - 5x^4 + 6x^2 - 1, around its HOMO root
def p6(x):
    return x ** 6 - 5 * x ** 4 + 6 * x ** 2 - 1


assert np.allclose(sorted(np.roots([1, 0, -5, 0, 6, 0, -1]).real), sorted(x6c))
bs_a, bs_b = 0.4, 0.5
bs_c = (bs_a + bs_b) / 2                                 # 0.45
assert p6(bs_a) < 0 < p6(bs_b) and p6(bs_c) > 0          # root in [a, c]
bs_d = (bs_a + bs_c) / 2                                 # 0.425
assert p6(bs_d) < 0                                      # root in [d, c]
assert bs_d < x6c[2] < bs_c
for k_, xv_ in (("a", bs_a), ("b", bs_b), ("c", bs_c), ("d", bs_d)):
    val.add(f"s202-bs-x{k_}", f"{xv_:g}")
    val.add(f"s202-bs-p{k_}", d(p6(xv_), 3))
# P gaps: octatetraene (N = 8) and decapentaene (N = 10); gap = 2 x_HOMO, rounded once from the
# unrounded x (D24, PC-031: 0.695 and 0.569, not 2 x 0.347 = 0.694 and 2 x 0.285 = 0.570)
for key, N in (("oc", 8), ("dp", 10)):
    xh = 2 * math.cos((N // 2) * math.pi / (N + 1))
    assert abs(2 * xh - chain_gap(N)) < 1e-12
    xh_s = d(xh, 4)                     # guard digit, so 2x reproduces the gap (numbers flag N3)
    val.add(f"s202-{key}-x", xh_s)
    val.add(f"s202-{key}-gap", d(2 * xh, 3))
    box_s = d(3 / (N + 1), 3)
    val.add(f"s202-box{N}", box_s)
    val.add(f"s202-{key}-q", d(f(xh_s) / f(box_s), 3))
# C chain gap limit for 22 written above; box ratio for N = 22 above

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
REF = dict(color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))

# ---- Figure 1: butadiene's determinant against x -----------------------------------
xx = np.linspace(-2.2, 2.2, 441)
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.axhline(0, **REF)
ax.plot(xx, p4(xx), color=GARNET, lw=1.4)
roots = sorted([-x4[0], -x4[1], x4[1], x4[0]])
for r in roots:
    ax.plot([r], [0], marker="o", ms=4.5, mfc="white", mec=GARNET, mew=1.2, zorder=5)
    lab = ("−" if r < 0 else "") + d(r, 3)
    # label centered under its zero, below the curve's dips (minimum -1.25), with a thin drop
    # line; clear of the axes and of the neighboring labels (editor, flags B1, B2)
    ax.plot([r, r], [-0.12, -1.55], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)), zorder=1)
    ax.text(r, -1.62, lab, ha="center", va="top", fontsize=7.5, color=SLATE)
ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.4, 4.0)
ax.set_xlabel("Reduced energy, $x$ = ($E$ − α)/β")
ax.set_ylabel("Determinant/β⁴")
ax.text(-1.82, 2.9, "antibonding", ha="left", va="top", fontsize=7, color=SLATE)
ax.text(1.82, 2.9, "bonding", ha="right", va="top", fontsize=7, color=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_02_det." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch20_02_det.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["x = (E − α)/β", "Determinant/β⁴ = x⁴ − 3x² + 1"])
    for xv in np.arange(-2.2, 2.2001, 0.1):
        w.writerow([f"{xv:.1f}", f"{p4(xv):.4f}"])
pmin = p4(math.sqrt(1.5))
val.add("s202-fig1-alt", (
    "Graph of butadiene's secular determinant against the reduced energy x: the curve crosses "
    "zero four times, at the four orbital energies."))
val.add("s202-fig1-long", (
    "The horizontal axis shows the reduced energy x = (E − α)/β from −2.2 to 2.2; positive x is "
    "bonding, because β is negative. The vertical axis shows the determinant divided by β⁴, "
    "which equals x⁴ − 3x² + 1, from −2.4 to 4. A thin dotted line marks zero. The curve is "
    "symmetric about x = 0: it equals 1 at x = 0, dips to "
    f"−{d(pmin, 2)} near x = ±{d(math.sqrt(1.5), 2)}, and rises steeply beyond. Open circles mark "
    f"its four zeros, at x = −{d(x4[0], 3)}, −{d(x4[1], 3)}, {d(x4[1], 3)}, and {d(x4[0], 3)}, "
    f"the energies α ± {d(x4[0], 3)}β and α ± {d(x4[1], 3)}β of butadiene's four π orbitals, "
    "each labeled below the axis. At each zero the determinant changes sign."))
val.add("s202-fig1-pmin", d(pmin, 2))

# ---- Figure 2: level diagrams of benzene and cyclobutadiene -------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0, **REF)


def levels(ax, x0, xs, n_el, color, paired_last=True):
    """Draw levels at energy -x (in |beta| relative to alpha) with electrons as arrows."""
    groups = {}
    for xv in xs:
        groups.setdefault(round(float(xv), 6), 0)
        groups[round(float(xv), 6)] += 1
    left = n_el
    rows = []
    for xv in sorted(groups, reverse=True):
        g = groups[xv]
        y = -xv
        offs = [0.0] if g == 1 else [-0.22, 0.22]
        nfill = min(left, 2 * g)
        left -= nfill
        # electrons: fill each degenerate level singly first (Hund), then pair
        occ = [0] * g
        for k in range(nfill):
            occ[k % g] += 1
        for o, n_here in zip(offs, occ):
            ax.plot([x0 + o - 0.17, x0 + o + 0.17], [y, y], color=color, lw=1.6,
                    solid_capstyle="butt")
            if n_here >= 1:
                ax.annotate("", xy=(x0 + o - 0.055, y + 0.32), xytext=(x0 + o - 0.055, y - 0.04),
                            arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=0.8,
                                            mutation_scale=6))
            if n_here == 2:
                ax.annotate("", xy=(x0 + o + 0.055, y - 0.04), xytext=(x0 + o + 0.055, y + 0.32),
                            arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=0.8,
                                            mutation_scale=6))
        rows.append((y, g, nfill))
    return rows


rows_bz = levels(ax, 0.0, x6r, 6, GARNET)
rows_cb = levels(ax, 1.25, x4r, 4, BLUE)
ax.set_xlim(-0.6, 1.85)
ax.set_ylim(-2.6, 2.6)
ax.set_xticks([0.0, 1.25])
ax.set_xticklabels(["benzene\n6 π electrons", "cyclobutadiene\n4 π electrons"])
ax.tick_params(axis="x", length=0)
ax.set_ylabel("Energy, ($E$ − α)/|β|")
ax.set_yticks([-2, -1, 0, 1, 2])
ax.set_yticklabels(["−2", "−1", "0", "1", "2"])
ax.text(1.84, 0.08, "α", ha="right", va="bottom", fontsize=7, color=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_02_rings." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch20_02_rings.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molecule", "(E − α)/|β|", "Number of orbitals", "Electrons"])
    for name, rows in (("benzene", rows_bz), ("cyclobutadiene", rows_cb)):
        for y, g, n in sorted(rows):
            w.writerow([name, f"{y:.0f}" if abs(y) > 1e-9 else "0", g, n])
val.add("s202-fig2-alt", (
    "Hückel level diagrams: benzene's six π electrons fill three bonding orbitals, while "
    "cyclobutadiene's last two go into a pair of nonbonding orbitals."))
val.add("s202-fig2-long", (
    "The vertical axis shows orbital energy relative to α in units of |β|, from −2.6 to 2.6, "
    "with bonding levels below the dotted line at α. Benzene, on the left, has one level at "
    "−2, a degenerate pair at −1, a degenerate pair at +1, and one level at +2; its six "
    "electrons, drawn as paired up and down arrows, fill the level at −2 and the pair at −1. "
    "Cyclobutadiene, on the right, has one level at −2, a degenerate pair at 0, and one level at "
    "+2; two paired electrons fill the level at −2, and the other two go into the two "
    "nonbonding orbitals at 0. They are drawn one in each orbital with parallel spins, as Hund's "
    "rule would place them; the model itself does not fix their spins."))

# ---------------------------------------------------------------------------------------
val.write()
print("values written:", len(val.items))
for k_, v_ in val.items:
    if not k_.endswith(("alt", "long")):
        print(f"{k_:22s} {v_}")
