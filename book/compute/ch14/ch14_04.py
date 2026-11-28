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
  is read as the range of the rule (5 to 5 1/4 oz) and its middle is taken, as its derive field
  and Section 13.4 do (145 g).

Chosen values, each defined once below and said so in the text: Delta x = a_0 as "the size of an
atom"; the baseball's position known to 1.0 micrometer; Gaussian widths 0.10 and 0.20 nm
(Figure 1, as Section 14.2 prints sigma); a hydrogen molecule in a 1.0 nm pore and an electron in a
1.0 nm region (practice items; a particle confined to a length L has a position spread of at most
L/2, so Delta x = L/2); 298 K; an electron confined to a radius of 5.0 fm (challenge); the
coefficients 3 and 4 of the two-wave state of Example 14.3 (practice item; chapter editor,
2026-11-15, flag C9).

Printed figures (editor, 2026-11-14): results that follow from a two-figure chosen value print two
figures; intermediate values print one figure more. hbar prints as 1.055e-34 J s, as Sections
13.2 and 14.1 print it; the Bohr radius as 52.92 pm, as Section 13.4 prints it. Chapter editor,
2026-11-15 (flag C18): every result is computed from the unrounded registry constants and then
rounded for printing; the printed inputs (hbar 1.055e-34 J s and so on) are rounded values.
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

# Chosen values (each printed from these constants; never typed twice)
DX_BB = 1.0e-6                       # m, the baseball's position spread
SIG1, SIG2 = 0.10e-9, 0.20e-9        # m, widths of the two Gaussians of Figure 1
L_PORE = 1.0e-9                      # m, pore width (P14.3)
L_E = 1.0e-9                         # m, length of the electron's region (P14.4)
T_ROOM = 298                         # K (P14.3, P14.4)
DX_N = 5.0e-15                       # m, radius of a nucleus-sized region (C14.3)
CA, CB = 3, 4                        # weights of exp(ikx) and exp(-ikx) (P14.6): the state of
                                     # Example 14.3 (ch14_03.py), flag C9, chapter editor 2026-11-15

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

# printed constants (the Worked example and the solutions print their inputs)
HBAR_P = add_sci("s144-hbar", HBAR, 4)                          # 1.055e-34 J s
ME_P = add_sci("s144-me", ME, 4)                                # 9.109e-31 kg
MP_P = add_sci("s144-mp", MP, 4)                                # 1.673e-27 kg
A0_P = add_sci("s144-a0", A0, 4)                                # 5.292e-11 m
E_P = add_sci("s144-e", E, 4)                                   # 1.602e-19 C
C_P = add_sci("s144-c", C_LIGHT, 4)                             # 2.998e8 m s-1, printed in words
NA_P = add_sci("s144-na", NA, 5)                                # 6.0221e23 mol-1
val.add("s144-a0-pm", sig(A0 * 1e12, 4))                        # 52.92 pm, as Section 13.4

# History (one sentence)
val.add("s144-heis-year", str(HIST["year"]))
val.add("s144-heis-prize", re.search(r"the (\d{4}) Nobel Prize", HIST["statement"]).group(1))
val.add("s144-heis-award", re.search(r"awarded in (\d{4})", HIST["statement"]).group(1))

# ---------------------------------------------------------------------------------------
# Worked example: an electron confined to Delta x = a_0
# ---------------------------------------------------------------------------------------
dp_atom = HBAR / (2 * A0)                                       # full precision (flag C18)
DP_ATOM_P = add_sci("s144-ex-dp", dp_atom, 4)                   # 9.968e-25 kg m s-1
dv_atom = HBAR / (2 * ME * A0)
DV_ATOM_P = add_sci("s144-ex-dv", dv_atom, 3)                   # 1.09e6 m s-1
close(dv_atom, HBAR / (2 * ME * A0), 2e-3)
assert sci(HBAR / (2 * ME * A0), 3) == sci(dv_atom, 3)          # registry derive: 1.09e6
val.add("s144-ex-frac-pct", sig(100 * dv_atom / C_LIGHT, 2))      # percent of the speed of light
assert sig(100 * DV_ATOM_P / C_P, 2) == sig(100 * HBAR / (2 * ME * A0) / C_LIGHT, 2)
ke_atom = dp_atom ** 2 / (2 * ME)
KE_ATOM_P = add_sci("s144-ex-ke", ke_atom, 4)                   # J
ke_atom_ev = ke_atom / E
KE_EV_P = addv("s144-ex-ke-ev", ke_atom_ev, 3)                  # 3.40 eV
assert sig(ke_atom_ev, 3) == sig(HBAR ** 2 / (8 * ME * A0 ** 2) / E, 3)
ke_kjmol = ke_atom * NA / 1000                                  # full precision (flag C18)
val.add("s144-ex-ke-kjmol", sig(ke_kjmol, 3))                   # per mole of electrons
assert sig(ke_kjmol, 3) == sig(HBAR ** 2 / (8 * ME * A0 ** 2) * NA / 1000, 3)
# Your turn: a proton with the same momentum spread
dv_p = dp_atom / MP
val.add("s144-yt-dv", sig(dv_p, 3))                             # m s-1
assert sig(dv_p, 3) == sig(HBAR / (2 * MP * A0), 3)
ke_p = dp_atom ** 2 / (2 * MP)
val.add("s144-yt-ke-mev", sig(ke_p / E * 1e3, 3))             # meV
assert sig(ke_p / E_P * 1e3, 3) == sig(HBAR ** 2 / (8 * MP * A0 ** 2) / E * 1e3, 3)
val.add("s144-yt-ratio", f"{sig(MP / ME, 4)}")                  # mass ratio, about 1836

# ---------------------------------------------------------------------------------------
# The baseball: position known to 1.0 micrometer, mass as in Section 13.4
# ---------------------------------------------------------------------------------------
M_BB_P = addv("s144-bb-m", M_BB, 3)                             # 0.145 kg
val.add("s144-bb-me-e", str(round(math.log10(M_BB_P / ME))))    # "some 10^29 times" the electron
val.add("s144-bb-dx-um", sig(DX_BB * 1e6, 2))                   # 1.0
dv_bb = HBAR / (2 * M_BB_P * DX_BB)                             # full hbar (flag C18)
DV_BB_P = add_sci("s144-bb-dv", dv_bb, 2)                       # 3.6e-28 m s-1
drift = dv_bb * YEAR
DRIFT_P = add_sci("s144-bb-drift", drift, 2)                    # m in a year
add_sci("s144-bb-ratio", A0 / drift, 1)                     # a_0 over the drift ("about")
assert sci(A0_P / DRIFT_P, 1) == sci(A0 / (HBAR / (2 * M_BB * DX_BB) * YEAR), 1)

# ---------------------------------------------------------------------------------------
# Figure 1: the shared Gaussian at two widths; position and momentum distributions
# ---------------------------------------------------------------------------------------
S1_TXT, S2_TXT = sig(SIG1 * 1e9, 2), sig(SIG2 * 1e9, 2)          # 0.10, 0.20 (as 14.2 prints)
val.add("s144-f1-s1", S1_TXT)
val.add("s144-f1-s2", S2_TXT)
DP1, DP2 = HBAR / (2 * SIG1), HBAR / (2 * SIG2)
DP1_TXT = val.add("s144-f1-dp1", sig(DP1 * 1e24, 2))            # 0.53 (10^-24 kg m s-1)
DP2_TXT = val.add("s144-f1-dp2", sig(DP2 * 1e24, 2))            # 0.26
PK1_TXT = sig(1 / math.sqrt(2 * math.pi * (SIG1 * 1e9) ** 2), 2)  # 4.0 per nm
PK2_TXT = sig(1 / math.sqrt(2 * math.pi * (SIG2 * 1e9) ** 2), 2)  # 2.0 per nm
for s_, d_ in ((SIG1, DP1), (SIG2, DP2)):
    close(s_ * d_, HBAR / 2, 1e-12)                             # both products hbar/2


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
val.add("s144-T", str(T_ROOM))

# P14.3: a hydrogen molecule in a 1.0 nm pore (Delta x = L/2), against the mean speed of H2
# at 298 K (Section 1.2)
val.add("s144-p3-L", sig(L_PORE * 1e9, 2))                      # 1.0 nm
val.add("s144-p3-dx", sig(L_PORE / 2 * 1e9, 2))                 # 0.50 nm
val.add("s144-p3-M", f"{species('H2', 'molar_mass'):.5f}")      # 2.01588 g mol-1, as stored
mh2 = M_H2 / NA_P
MH2_P = add_sci("s144-p3-m", mh2, 4)                            # 3.347e-27 kg
close(mh2, M_H2 / NA, 1e-5)
dv_h2 = HBAR / (2 * mh2 * (L_PORE / 2))                       # full hbar (flag C18)
DV_H2_P = addv("s144-p3-dv", dv_h2, 2)                          # 32 m s-1
assert sig(dv_h2, 2) == sig(HBAR / (M_H2 / NA * L_PORE), 2)
val.add("s144-p3-R", sig(R, 4))                                 # 8.314
V2_P = add_sci("s144-p3-v2", 8 * float(sig(R, 4)) * T_ROOM / (math.pi * M_H2), 4)   # m2 s-2
vmean = math.sqrt(V2_P)
VMEAN_P = add_sci("s144-p3-vmean", vmean, 3)
close(vmean, math.sqrt(8 * R * T_ROOM / (math.pi * M_H2)), 1e-3)
val.add("s144-p3-pct", sig(100 * dv_h2 / vmean, 2))
assert sig(100 * DV_H2_P / VMEAN_P, 2) == sig(100 * HBAR / (M_H2 / NA * L_PORE) / vmean, 2)

# P14.4: an electron in a 1.0 nm region (Delta x = L/2), against k_B T at 298 K
val.add("s144-p4-L", sig(L_E * 1e9, 2))                         # 1.0 nm
add_sci("s144-p4-dp", HBAR / L_E, 2)                          # hbar/L = 1.1e-25 kg m s-1
ke_e1 = HBAR ** 2 / (2 * ME * L_E ** 2)                     # (hbar/L)^2 / 2 m_e
KE_E1_P = add_sci("s144-p4-ke", ke_e1, 2)                       # 6.1e-21 J
KE_E1_MEV = addv("s144-p4-ke-mev", ke_e1 / E * 1e3, 2)      # 38 meV
assert sig(KE_E1_P / E_P * 1e3, 2) == sig(HBAR ** 2 / (2 * ME * L_E ** 2) / E * 1e3, 2)
kt = KB * T_ROOM
KT_P = add_sci("s144-p4-kt", kt, 3)                             # 4.11e-21 J
val.add("s144-p4-kB-m", f"{KB * 1e23:.6f}")                     # 1.380649, exact
val.add("s144-p4-kB-e", "-23")
KT_MEV = addv("s144-p4-kt-mev", kt / E * 1e3, 3)            # 25.7 meV
assert sig(KT_P / E_P * 1e3, 3) == sig(kt / E * 1e3, 3)
val.add("s144-p4-ratio", sig(ke_e1 / kt, 2))            # 1.5
assert sig(KE_E1_MEV / KT_MEV, 2) == sig(HBAR ** 2 / (2 * ME * L_E ** 2) / kt, 2)

# P14.6: the electron of Example 14.3, psi proportional to 3 exp(ikx) + 4 exp(-ikx) (flag C9:
# the item now takes the Example's state and asks only for <p^2> and the spread)
_o143 = os.path.join(ROOT, "compute", "out", "ch14_03.tex")
if os.path.exists(_o143):                                       # same weights as Example 14.3
    _t = open(_o143, encoding="utf-8").read()
    assert re.search(r"\\opchemsetval\{s143-ex-a\}\{%d\}" % CA, _t), "weights differ from 14.3"
    assert re.search(r"\\opchemsetval\{s143-ex-b\}\{%d\}" % CB, _t), "weights differ from 14.3"
val.add("s144-p6-a", str(CA))
val.add("s144-p6-b", str(CB))
nrm = CA ** 2 + CB ** 2
pa, pb = CA ** 2 / nrm, CB ** 2 / nrm
val.add("s144-p6-pa", f"{pa:.2f}")                              # exact: 0.36
val.add("s144-p6-pb", f"{pb:.2f}")                              # exact: 0.64
mean_p = pa - pb                                                # -0.28 (hbar k), exact
val.add("s144-p6-mean", f"{-mean_p:.2f}")                       # printed after a minus sign
val.add("s144-p6-mean2", f"{mean_p ** 2:.4f}")                  # 0.0784, exact
val.add("s144-p6-var", f"{1 - mean_p ** 2:.4f}")                # 0.9216, exact
val.add("s144-p6-dp", f"{math.sqrt(1 - mean_p ** 2):.2f}")      # 0.96, exact
assert abs(math.sqrt(1 - mean_p ** 2) - 0.96) < 1e-12

# ---------------------------------------------------------------------------------------
# Challenge: an electron confined to a nucleus-sized radius of 5.0 fm
# ---------------------------------------------------------------------------------------
val.add("s144-c3-dx", sig(DX_N * 1e15, 2))                      # 5.0
dp_n = HBAR / (2 * DX_N)
DP_N_P = add_sci("s144-c3-dp", dp_n, 4)                         # kg m s-1 (intermediate)
dv_n = dp_n / ME
DV_N_P = add_sci("s144-c3-dv", dv_n, 3)                         # m s-1 (intermediate)
val.add("s144-c3-dvc", sig(dv_n / C_LIGHT, 2))                    # multiple of the speed of light
assert sig(DV_N_P / C_P, 2) == sig(HBAR / (2 * ME * DX_N) / C_LIGHT, 2)
ke_n = dp_n ** 2 / (2 * ME)
KE_N_P = add_sci("s144-c3-ke", ke_n, 3)                         # J (intermediate)
add_sci("s144-c3-ke-mev", ke_n / E * 1e-6, 2)               # 3.8e2 MeV
assert sci(KE_N_P / E_P * 1e-6, 2) == sci(HBAR ** 2 / (8 * ME * DX_N ** 2) / E * 1e-6, 2)
C2_P = add_sci("s144-c3-c2", C_LIGHT ** 2, 4)                       # 8.988e16 m2 s-2
rest = ME * C_LIGHT ** 2
close(rest, ME * C_LIGHT ** 2, 1e-3)
REST_P = add_sci("s144-c3-rest", rest, 4)                       # J
val.add("s144-c3-rest-mev", sig(rest / E * 1e-6, 3))        # 0.511 MeV
add_sci("s144-c3-ratio", ke_n / rest, 2)                         # 7.5e2, full precision
assert sci(KE_N_P / REST_P, 2) == sci(HBAR ** 2 / (8 * ME * DX_N ** 2) / (ME * C_LIGHT ** 2), 2)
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

s1n, s2n = SIG1 * 1e9, SIG2 * 1e9                    # nm
xn = np.linspace(-0.8, 0.8, 801)                     # nm
pu = np.linspace(-2.0, 2.0, 801)                     # 10^-24 kg m s-1
rho1 = psi(xn, s1n) ** 2                             # nm-1
rho2 = psi(xn, s2n) ** 2
mom1 = momentum_density(pu, DP1 * 1e24)              # per 10^-24 kg m s-1
mom2 = momentum_density(pu, DP2 * 1e24)
LAB1, LAB2 = r"$\sigma$ = " + S1_TXT + " nm", r"$\sigma$ = " + S2_TXT + " nm"

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.9))
fig.subplots_adjust(hspace=0.42)
ax1.plot(xn, rho1, color=GARNET, lw=1.4, ls="-")
ax1.plot(xn, rho2, color=BLUE, lw=1.4, ls=(0, (5, 2)))
for s_, col in ((s1n, GARNET), (s2n, BLUE)):
    h_ = (2 * math.pi * s_ ** 2) ** -0.5 * math.exp(-0.5)
    ax1.plot([-s_, s_], [h_, h_], "o", ms=3.2, color=col)
ax1.text(0.13, 3.55, LAB1, color=GARNET, ha="left", va="center")
ax1.text(0.33, 1.25, LAB2, color=BLUE, ha="left", va="center")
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
ax2.text(0.62, 0.55, LAB1, color=GARNET, ha="left", va="center")
ax2.text(0.36, 1.40, LAB2, color=BLUE, ha="left", va="center")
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
    wtr.writerow(["x/nm", f"|ψ|²/nm⁻¹ for σ = {S1_TXT} nm", f"|ψ|²/nm⁻¹ for σ = {S2_TXT} nm",
                  "p/(10⁻²⁴ kg m s⁻¹)", f"density per 10⁻²⁴ kg m s⁻¹ for σ = {S1_TXT} nm",
                  f"density per 10⁻²⁴ kg m s⁻¹ for σ = {S2_TXT} nm"])
    for xx, pp in zip(np.arange(-0.8, 0.8001, 0.05), np.arange(-2.0, 2.0001, 0.125)):
        wtr.writerow([f"{xx:.2f}", f"{float(psi(np.array(xx), s1n)) ** 2:.4f}",
                      f"{float(psi(np.array(xx), s2n)) ** 2:.4f}", f"{pp:.3f}",
                      f"{float(momentum_density(np.array(pp), DP1 * 1e24)):.4f}",
                      f"{float(momentum_density(np.array(pp), DP2 * 1e24)):.4f}"])

val.add("s144-fig1-alt", (
    "Two-panel graph: the Gaussian packet that is twice as narrow in position is twice as wide "
    "in momentum."))
val.add("s144-fig1-long", (
    "Panel (a) plots the probability density against position, from −0.8 to 0.8 nm, for two "
    f"Gaussian wavefunctions. The packet of width {S1_TXT} nm (solid line) peaks at "
    f"{PK1_TXT} per nanometer; the packet of width {S2_TXT} nm "
    f"(dashed line) is twice as wide and peaks at {PK2_TXT} per "
    "nanometer. Panel (b) plots the probability density of the momentum, from −2 to 2 in units of "
    "10⁻²⁴ kg m s⁻¹, for the same two states. Here the order is reversed: the narrow packet gives "
    f"the wide, low curve with a spread of {DP1_TXT}, and the wide packet gives the "
    f"narrow, tall curve with a spread of {DP2_TXT}, in the same units. Dots mark one "
    "spread on either side of the center on every curve. For both states the product of the two "
    "spreads is the same, half the reduced Planck constant."))

for key, text in val.items:
    if key.endswith(("-alt", "-long")):
        assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("atom: dp %.4e dv %.4e (%.3f%% of c) ke %.4f eV" % (dp_atom, dv_atom, 100 * dv_atom / C_LIGHT,
                                                       ke_atom_ev))
print("proton: dv %.2f m/s ke %.3f meV" % (dv_p, ke_p / E_P * 1e3))
print("baseball: m %.5f kg dv %.3e m/s drift/yr %.3e m" % (M_BB, dv_bb, drift))
print("H2: m %.4e dv %.3f vmean %.1f" % (mh2, dv_h2, vmean))
print("e 1 nm: ke %.4e J %.3f meV kT %.3f meV" % (ke_e1, KE_E1_P / E_P * 1e3, KT_P / E_P * 1e3))
print("e 5 fm: dv %.3e (%.1f c) ke %.1f MeV rest %.4f MeV" % (dv_n, dv_n / C_LIGHT, ke_n / E * 1e-6,
                                                           rest / E * 1e-6))
