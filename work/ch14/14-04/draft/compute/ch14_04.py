"""Section 14.4 Uncertainty, the postulates and Dirac notation: every number and Figure 14.n.

Writes compute/out/ch14_04.tex (values for the text, the Worked example, practice items,
challenges, solutions, alt text and long description) and figures/ch14_04_packets.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h (hbar = h/2 pi), m_e, m_p, a_0, e, c, k_B, N_A (R = k_B N_A, exact);
  materials.baseball.mass_circumference_obr2025 with standards.ounce_avoirdupois;
  species.H2.molar_mass; history.heisenberg-uncertainty-1927.

Registry-check findings (work/ch13/flags_registry.json, N1-N12): none touches a key used here.
  N1 (air against vacuum wavelengths), N3/N4 (FIRAS), N5/N6 (Millikan), N8 (trailing zeros of line
  wavelengths), N9 (Betelgeuse), N10-N12 (sources) concern data this section does not read.
  N2 (Bach et al.) and N7 (Wien symbols) concern Sections 13.2 and 13.4 only. The baseball entry
  is read as the range of the rule (5 to 5 1/4 oz) and its middle is taken, as its derive field does.

Chosen values, each said so in the text: Delta x = a_0 as "the size of an atom"; the baseball's
position known to 1 micrometer; Gaussian widths 0.1 and 0.2 nm (Figure 1); a hydrogen molecule and
an electron confined to 1 nm (practice items); 298 K; an electron confined to 5 fm (challenge);
the coefficients 3 and 4 of the two-wave state (practice item).

Printed results follow from printed (rounded) inputs wherever a step prints its inputs;
intermediate values are printed with one figure more than the result they lead to.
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

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
YEAR = 365.25 * 24 * 3600.0          # s (Julian year, a definition)

val = Values("ch14_04")


def sci(x, n=3):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    """Add key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=3):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def close(a, b, rel):
    assert abs(a - b) <= rel * abs(b), (a, b)


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
HBAR = H / (2 * math.pi)
ME = const("m_e")
MP = const("m_p")
A0 = const("a_0")
E = const("e")
C_LIGHT = const("c")
KB = const("k_B")
NA = const("N_A")
R = KB * NA
OZ = DATA["standards"]["ounce_avoirdupois"]["value"]
BB = DATA["materials"]["baseball"]["mass_circumference_obr2025"]["value"]
M_BB = 0.5 * (BB["mass_min"] + BB["mass_max"]) * OZ            # kg, middle of the rule's range
M_H2 = species("H2", "molar_mass") / 1000.0                     # kg mol-1
HIST = DATA["history"]["heisenberg-uncertainty-1927"]

# printed constants (the Worked example prints its inputs)
HBAR_P = add_sci("s144-hbar", HBAR, 5)                          # 1.0546e-34 J s
ME_P = add_sci("s144-me", ME, 4)                                # 9.109e-31 kg
MP_P = add_sci("s144-mp", MP, 4)                                # 1.673e-27 kg
A0_P = add_sci("s144-a0", A0, 4)                                # 5.292e-11 m
E_P = add_sci("s144-e", E, 4)                                   # 1.602e-19 C
C_P = add_sci("s144-c", C_LIGHT, 4)                             # 2.998e8 m s-1, printed in words
val.add("s144-a0-pm", sig(A0 * 1e12, 3))                        # 52.9 pm
val.add("s144-hbar2-m", sig(HBAR_P / 2 * 1e35, 3))             # hbar/2 = 5.27e-35 J s
val.add("s144-hbar2-e", "-35")
assert sig(HBAR / 2 * 1e35, 3) == sig(HBAR_P / 2 * 1e35, 3)

# History (one sentence)
val.add("s144-heis-year", str(HIST["year"]))
val.add("s144-heis-prize", re.search(r"the (\d{4}) Nobel Prize", HIST["statement"]).group(1))
val.add("s144-heis-award", re.search(r"awarded in (\d{4})", HIST["statement"]).group(1))

# ---------------------------------------------------------------------------------------
# Worked example: an electron confined to Delta x = a_0
# ---------------------------------------------------------------------------------------
dp_atom = HBAR_P / (2 * A0_P)
DP_ATOM_P = add_sci("s144-ex-dp", dp_atom, 4)                   # 9.964e-25 kg m s-1
dv_atom = DP_ATOM_P / ME_P
DV_ATOM_P = add_sci("s144-ex-dv", dv_atom, 3)                   # 1.09e6 m s-1
close(dv_atom, HBAR / (2 * ME * A0), 2e-3)
assert sci(HBAR / (2 * ME * A0), 3) == sci(dv_atom, 3)          # registry derive: 1.09e6
val.add("s144-ex-frac-pct", sig(100 * DV_ATOM_P / C_P, 2))      # percent of the speed of light
ke_atom = DP_ATOM_P ** 2 / (2 * ME_P)
KE_ATOM_P = add_sci("s144-ex-ke", ke_atom, 4)                   # J
ke_atom_ev = KE_ATOM_P / E_P
KE_EV_P = addv("s144-ex-ke-ev", ke_atom_ev, 3)                  # 3.40 eV
close(ke_atom_ev, HBAR ** 2 / (8 * ME * A0 ** 2) / E, 2e-3)
val.add("s144-ex-ke-kjmol", sig(KE_EV_P * E * NA / 1000, 3))    # per mole of electrons
# Your turn: a proton with the same momentum spread
dv_p = DP_ATOM_P / MP_P
val.add("s144-yt-dv", sig(dv_p, 3))                             # m s-1
ke_p = DP_ATOM_P ** 2 / (2 * MP_P)
val.add("s144-yt-ke-mev", sig(ke_p / E_P * 1e3, 3))             # meV
val.add("s144-yt-ratio", f"{sig(MP / ME, 4)}")                  # mass ratio, about 1836
close(dv_p, HBAR / (2 * MP * A0), 3e-3)

# Lead: the electron's number (same values as the example)
# ---------------------------------------------------------------------------------------
# The baseball: position known to 1 micrometer
# ---------------------------------------------------------------------------------------
val.add("s144-bb-g-lo", sig(BB["mass_min"] * OZ * 1e3, 4))      # 141.7 g
val.add("s144-bb-g-hi", sig(BB["mass_max"] * OZ * 1e3, 4))      # 148.8 g
M_BB_P = addv("s144-bb-m", M_BB, 3)                             # 0.145 kg
val.add("s144-bb-me-e", str(round(math.log10(M_BB_P / ME))))    # "some 10^29 times" the electron
DX_BB = 1e-6
val.add("s144-bb-dx-um", "1")
dv_bb = HBAR_P / (2 * M_BB_P * DX_BB)
DV_BB_P = add_sci("s144-bb-dv", dv_bb, 2)                       # 3.6e-28 m s-1
drift = DV_BB_P * YEAR
DRIFT_P = add_sci("s144-bb-drift", drift, 2)                    # m in a year
add_sci("s144-bb-ratio", A0_P / DRIFT_P, 1)                     # a_0 over the drift

# ---------------------------------------------------------------------------------------
# Figure 1: the shared Gaussian at two widths; position and momentum distributions
# ---------------------------------------------------------------------------------------
SIG1, SIG2 = 0.1e-9, 0.2e-9                                      # m (chosen)
val.add("s144-f1-s1", "0.1")
val.add("s144-f1-s2", "0.2")
DP1, DP2 = HBAR / (2 * SIG1), HBAR / (2 * SIG2)
dp1_p = addv("s144-f1-dp1", DP1 * 1e24, 3)                      # 10^-24 kg m s-1
dp2_p = addv("s144-f1-dp2", DP2 * 1e24, 3)
val.add("s144-f1-pk1", sig(1 / math.sqrt(2 * math.pi * 0.1 ** 2), 3))    # nm-1
val.add("s144-f1-pk2", sig(1 / math.sqrt(2 * math.pi * 0.2 ** 2), 3))
val.add("s144-f1-ppk1", sig(1 / math.sqrt(2 * math.pi * (DP1 * 1e24) ** 2), 3))
val.add("s144-f1-ppk2", sig(1 / math.sqrt(2 * math.pi * (DP2 * 1e24) ** 2), 3))
# products sigma * Delta p for both packets, both hbar/2
for s_, d_ in ((SIG1, DP1), (SIG2, DP2)):
    close(s_ * d_, HBAR / 2, 1e-12)
val.add("s144-f1-prod-m", sig(0.1e-9 * dp1_p * 1e-24 * 1e35, 3))   # 5.27 (x 10^-35 J s)


def psi(x, s):
    """The shared Gaussian wavefunction, (2 pi s^2)^(-1/4) exp(-x^2 / 4 s^2)."""
    return (2 * math.pi * s ** 2) ** -0.25 * np.exp(-x ** 2 / (4 * s ** 2))


def momentum_density(p, dp):
    return np.exp(-p ** 2 / (2 * dp ** 2)) / math.sqrt(2 * math.pi * dp ** 2)


# Check numerically: Delta x = sigma, Delta p = hbar/2 sigma (finite differences), and the
# momentum distribution from the plane-wave decomposition (numerical Fourier transform).
xg = np.linspace(-3e-9, 3e-9, 60001)
dxg = xg[1] - xg[0]
for s_, d_ in ((SIG1, DP1), (SIG2, DP2)):
    ps = psi(xg, s_)
    close(np.sum(ps ** 2) * dxg, 1.0, 1e-9)
    close(math.sqrt(np.sum(xg ** 2 * ps ** 2) * dxg), s_, 1e-6)
    d2 = np.gradient(np.gradient(ps, dxg), dxg)
    close(math.sqrt(-HBAR ** 2 * np.sum(ps * d2) * dxg), d_, 1e-4)
    for p_ in (0.0, d_, 2 * d_):
        phi = np.sum(ps * np.exp(-1j * p_ * xg / HBAR)) * dxg / math.sqrt(2 * math.pi * HBAR)
        close(abs(phi) ** 2, float(momentum_density(np.array(p_), d_)), 1e-6)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P3: a hydrogen molecule confined to 1 nm, against the mean speed of H2 at 298 K (Section 1.2)
val.add("s144-p3-dx", "1")
val.add("s144-p3-T", "298")
val.add("s144-p3-M", f"{species('H2', 'molar_mass'):.5f}")      # 2.01588 g mol-1, as stored
NA_P = add_sci("s144-p3-NA", NA, 5)                             # 6.0221e23 mol-1
mh2 = M_H2 / NA_P
MH2_P = add_sci("s144-p3-m", mh2, 4)                            # 3.347e-27 kg
close(mh2, M_H2 / NA, 1e-5)
dv_h2 = HBAR_P / (2 * MH2_P * 1e-9)
DV_H2_P = addv("s144-p3-dv", dv_h2, 3)                          # m s-1
val.add("s144-p3-R", sig(R, 4))                                  # 8.314
V2_P = add_sci("s144-p3-v2", 8 * float(sig(R, 4)) * 298 / (math.pi * M_H2), 4)   # m2 s-2
vmean = math.sqrt(V2_P)
VMEAN_P = add_sci("s144-p3-vmean", vmean, 3)
val.add("s144-p3-pct", sig(100 * DV_H2_P / VMEAN_P, 2))
close(vmean, math.sqrt(8 * R * 298 / (math.pi * M_H2)), 1e-3)

# P4: an electron confined to 1 nm, against k_B T at 298 K
dp_e1 = HBAR_P / (2 * 1e-9)
DP_E1_P = add_sci("s144-p4-dp", dp_e1, 4)                       # 5.273e-26 kg m s-1
ke_e1 = DP_E1_P ** 2 / (2 * ME_P)
KE_E1_P = add_sci("s144-p4-ke", ke_e1, 4)                       # J
KE_E1_MEV = addv("s144-p4-ke-mev", KE_E1_P / E_P * 1e3, 3)      # meV
kt = KB * 298
KT_P = add_sci("s144-p4-kt", kt, 4)
val.add("s144-p4-kB-m", f"{KB * 1e23:.6f}")                     # 1.380649, exact
val.add("s144-p4-kB-e", "-23")
KT_MEV = addv("s144-p4-kt-mev", KT_P / E_P * 1e3, 3)
val.add("s144-p4-ratio", sig(KE_E1_MEV / KT_MEV, 2))

# P6: the state proportional to 3 exp(ikx) + 4 exp(-ikx)
CA, CB = 3, 4
val.add("s144-p6-a", str(CA))
val.add("s144-p6-b", str(CB))
nrm = CA ** 2 + CB ** 2
val.add("s144-p6-n", str(nrm))
val.add("s144-p6-a2", str(CA ** 2))
val.add("s144-p6-b2", str(CB ** 2))
pa, pb = CA ** 2 / nrm, CB ** 2 / nrm
val.add("s144-p6-pa", f"{pa:.2f}")                               # exact: 0.36
val.add("s144-p6-pb", f"{pb:.2f}")                               # exact: 0.64
mean_p = pa - pb
val.add("s144-p6-mean", f"{mean_p:.2f}")                         # -0.28 (h-bar k), math mode
val.add("s144-p6-mean2", f"{mean_p ** 2:.4f}")                  # 0.0784, exact
val.add("s144-p6-var", f"{1 - mean_p ** 2:.4f}")                # 0.9216, exact
val.add("s144-p6-dp", sig(math.sqrt(1 - mean_p ** 2), 3))       # 0.960
assert sig(math.sqrt(1 - mean_p ** 2), 3) == "0.960"

# ---------------------------------------------------------------------------------------
# Challenge: an electron confined to a nucleus-sized 5 fm
# ---------------------------------------------------------------------------------------
DX_N = 5e-15
val.add("s144-c3-dx", "5")
dp_n = HBAR_P / (2 * DX_N)
DP_N_P = add_sci("s144-c3-dp", dp_n, 4)                         # kg m s-1
dv_n = DP_N_P / ME_P
DV_N_P = add_sci("s144-c3-dv", dv_n, 3)                         # m s-1, faster than light
val.add("s144-c3-dvc", sig(DV_N_P / C_P, 2))                    # multiple of the speed of light
ke_n = DP_N_P ** 2 / (2 * ME_P)
KE_N_P = add_sci("s144-c3-ke", ke_n, 4)                         # J
val.add("s144-c3-ke-mev", sig(KE_N_P / E_P * 1e-6, 3))          # MeV
C2_P = add_sci("s144-c3-c2", C_P ** 2, 4)                        # 8.988e16 m2 s-2
rest = ME_P * C2_P
close(rest, ME * C_LIGHT ** 2, 1e-3)
REST_P = add_sci("s144-c3-rest", rest, 4)                       # J
val.add("s144-c3-rest-mev", sig(REST_P / E_P * 1e-6, 3))        # 0.511 MeV
val.add("s144-c3-ratio", sig(KE_N_P / REST_P, 2))
assert DV_N_P > C_LIGHT

# ---------------------------------------------------------------------------------------
# Figure 1 (two panels, stacked)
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

xn = np.linspace(-0.8, 0.8, 801)                     # nm
pu = np.linspace(-2.0, 2.0, 801)                     # 10^-24 kg m s-1
rho1 = psi(xn, 0.1) ** 2                             # nm-1
rho2 = psi(xn, 0.2) ** 2
mom1 = momentum_density(pu, DP1 * 1e24)              # per 10^-24 kg m s-1
mom2 = momentum_density(pu, DP2 * 1e24)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.9))
fig.subplots_adjust(hspace=0.42)
ax1.plot(xn, rho1, color=GARNET, lw=1.4, ls="-")
ax1.plot(xn, rho2, color=BLUE, lw=1.4, ls=(0, (5, 2)))
for s_, col, rr in ((0.1, GARNET, rho1), (0.2, BLUE, rho2)):
    h_ = (2 * math.pi * s_ ** 2) ** -0.5 * math.exp(-0.5)
    ax1.plot([-s_, s_], [h_, h_], "o", ms=3.2, color=col)
ax1.text(0.13, 3.55, "σ = 0.1 nm", color=GARNET, ha="left", va="center")
ax1.text(0.33, 1.25, "σ = 0.2 nm", color=BLUE, ha="left", va="center")
ax1.set_xlim(-0.8, 0.8)
ax1.set_ylim(0, 4.4)
ax1.set_xlabel(r"Position, $x$/nm")
ax1.set_ylabel("Probability density,\n" r"$|\psi|^2$/nm$^{-1}$")
ax1.set_xticks([-0.8, -0.4, 0, 0.4, 0.8])
ax1.text(0.02, 0.95, "(a)", transform=ax1.transAxes, ha="left", va="top", fontweight="bold")

ax2.plot(pu, mom1, color=GARNET, lw=1.4, ls="-")
ax2.plot(pu, mom2, color=BLUE, lw=1.4, ls=(0, (5, 2)))
for d_, col in ((DP1 * 1e24, GARNET), (DP2 * 1e24, BLUE)):
    h_ = (2 * math.pi * d_ ** 2) ** -0.5 * math.exp(-0.5)
    ax2.plot([-d_, d_], [h_, h_], "o", ms=3.2, color=col)
ax2.text(0.62, 0.55, "σ = 0.1 nm", color=GARNET, ha="left", va="center")
ax2.text(0.36, 1.40, "σ = 0.2 nm", color=BLUE, ha="left", va="center")
ax2.set_xlim(-2.0, 2.0)
ax2.set_ylim(0, 1.75)
ax2.set_xlabel("Momentum, $p$/(10$^{-24}$ kg m s$^{-1}$)")
ax2.set_ylabel("Probability density per unit\n" r"momentum/(10$^{24}$ kg$^{-1}$ m$^{-1}$ s)")
ax2.set_yticks([0, 0.5, 1.0, 1.5])
ax2.text(0.02, 0.95, "(b)", transform=ax2.transAxes, ha="left", va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_04_packets." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch14_04_packets.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/nm", "|ψ|²/nm⁻¹ for σ = 0.1 nm", "|ψ|²/nm⁻¹ for σ = 0.2 nm",
                  "p/(10⁻²⁴ kg m s⁻¹)", "density per 10⁻²⁴ kg m s⁻¹ for σ = 0.1 nm",
                  "density per 10⁻²⁴ kg m s⁻¹ for σ = 0.2 nm"])
    for xx, pp in zip(np.arange(-0.8, 0.8001, 0.05), np.arange(-2.0, 2.0001, 0.125)):
        wtr.writerow([f"{xx:.2f}", f"{float(psi(np.array(xx), 0.1)) ** 2:.4f}",
                      f"{float(psi(np.array(xx), 0.2)) ** 2:.4f}", f"{pp:.3f}",
                      f"{float(momentum_density(np.array(pp), DP1 * 1e24)):.4f}",
                      f"{float(momentum_density(np.array(pp), DP2 * 1e24)):.4f}"])

val.add("s144-fig1-alt", (
    "Two-panel graph: the Gaussian packet that is twice as narrow in position is twice as wide "
    "in momentum."))
val.add("s144-fig1-long", (
    "Panel (a) plots the probability density against position, from −0.8 to 0.8 nm, for two "
    "Gaussian wavefunctions. The packet of width 0.1 nm (solid line) peaks at "
    f"{sig(1 / math.sqrt(2 * math.pi * 0.01), 3)} per nanometer; the packet of width 0.2 nm "
    f"(dashed line) is twice as wide and peaks at {sig(1 / math.sqrt(2 * math.pi * 0.04), 3)} per "
    "nanometer. Panel (b) plots the probability density of the momentum, from −2 to 2 in units of "
    "10⁻²⁴ kg m s⁻¹, for the same two states. Here the order is reversed: the narrow packet gives "
    f"the wide, low curve with a spread of {sig(DP1 * 1e24, 3)}, and the wide packet gives the "
    f"narrow, tall curve with a spread of {sig(DP2 * 1e24, 3)}, in the same units. Dots mark one "
    "spread on either side of the center on every curve. For both states the product of the two "
    f"spreads is {sig(HBAR / 2 * 1e35, 3)} × 10⁻³⁵ J s, half the reduced Planck constant."))

for key, text in val.items:
    if key.endswith(("-alt", "-long")):
        assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("atom: dp %.4e dv %.4e (%.3f%% of c) ke %.4f eV" % (dp_atom, dv_atom, 100 * dv_atom / C_LIGHT,
                                                       ke_atom_ev))
print("proton: dv %.2f m/s ke %.3f meV" % (dv_p, ke_p / E_P * 1e3))
print("baseball: m %.5f kg dv %.3e m/s drift/yr %.3e m" % (M_BB, dv_bb, drift))
print("H2: m %.4e dv %.3f vmean %.1f" % (mh2, dv_h2, vmean))
print("e 1 nm: dp %.4e ke %.4e J %.3f meV kT %.3f meV" % (dp_e1, ke_e1, KE_E1_P / E_P * 1e3, KT_P / E_P * 1e3))
print("e 5 fm: dv %.3e (%.1f c) ke %.1f MeV rest %.4f MeV" % (dv_n, dv_n / C_LIGHT, ke_n / E * 1e-6,
                                                           rest / E * 1e-6))
