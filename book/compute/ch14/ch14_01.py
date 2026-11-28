"""Section 14.1 The Schroedinger equation: every number, both figures.

Writes compute/out/ch14_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch14_01_{plane,stationary}.{pdf,svg},
plus figures/ch14_01_stationary.csv (Figure 1 is a schematic and has no CSV).

Registry inputs (registry/data.json):
  constants h (exact), e (exact), m_e, c (CODATA 2022); hbar = h/2 pi (not stored);
  history.schroedinger-equation-1926 (year; the 1933 prize year is read from its statement);
  species.H.balmer_lines_nist_handbook (H-alpha, air wavelength, for C14.2).
Chosen, not data (said so in the text): the 1.00 eV electron and the 0.75 eV region of the Worked
example, the complex numbers of the Quick example, of Figure 1 and of P14.1, the 2.0 eV
photoelectron and the 0.10 nm point of P14.4.

Registry-check findings (work/ch13/flags_registry.json, N1-N12), read 2026-11-14:
  N1 (E = hc/lambda needs the vacuum wavelength; NIST air values are 0.028% short) touches the
  H-alpha line used in C14.2 since the editor's change: the results are printed to three figures,
  where air and vacuum agree (asserted below), and the item says "in air". N8 (floats drop
  trailing zeros) does not matter here, since 6562.8518 is printed to four figures as 656.3 nm.
  N2-N7 and N9-N12 concern other entries. The constants used here are exact or CODATA values
  printed to four figures, and the electronvolt is converted with the exact e.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts check that the chain of printed values gives the same rounded result as full precision.

Editor, 2026-11-14: the Worked example became an electron entering a region of constant
potential energy (new to this section; the former free-electron wavelength and speed repeated
Section 13.4), with hbar^2/2m_e converted to eV nm^2 in the text; P14.4 became the photoelectron
of a field-free drift tube; P14.1-P14.2 got a setting; C14.3 was merged into the Worked example;
C14.2 uses the H-alpha line. Negative zeros are kept out of the CSV.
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
from registry import DATA, ROOT, Values, const, species, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD_TINT = "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch14_01")


def sci(x, n=2):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=2):
    """Add key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=2):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def same(a, b, n):
    """True when a and b print alike at n significant figures."""
    return sci(a, n) == sci(b, n)


def fixed(x, d):
    """x with d decimals, never as a negative zero (for the CSV)."""
    s = f"{round(x, d) + 0.0:.{d}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")                      # J s, exact
E_CH = const("e")                   # C, exact (J per eV)
M_E = const("m_e")                  # kg
C_LIGHT = const("c")                # m s-1, exact
HBAR = H / (2 * math.pi)
HIST = DATA["history"]["schroedinger-equation-1926"]
val.add("s141-year", str(HIST["year"]))
_prize = re.search(r"shared the (\d{4}) Nobel Prize", HIST["statement"])
val.add("s141-nobel", _prize.group(1))
assert HIST["year"] == 1926 and _prize.group(1) == "1933"

# printed constants (four figures) and their values as printed
Hp = add_sci("s141-h", H, 4)              # 6.626e-34 J s
HBARp = add_sci("s141-hbar", HBAR, 4)     # 1.055e-34 J s
MEp = add_sci("s141-me", M_E, 4)          # 9.109e-31 kg
ECp = add_sci("s141-e", E_CH, 4)          # 1.602e-19 J per eV
CLp = add_sci("s141-c", C_LIGHT, 4)       # 2.998e8 m s-1
# the exact electronvolt of Section 0.1, mantissa only (exponent s141-e-e)
val.add("s141-e-exact", f"{E_CH / 1e-19:.9f}")            # 1.602176634
assert val.items[-1][1] == "1.602176634" and dict(val.items)["s141-e-e"] == "-19"

# hbar^2/2m_e: in J m^2, then in eV nm^2 (Worked example). Chapter editor, 2026-11-15 (flag
# C18): computed from the unrounded constants and rounded for printing (6.10e-39; the printed,
# rounded-up hbar = 1.055e-34 would give 6.11e-39)
JM2p = add_sci("s141-c-jm2", HBAR ** 2 / (2 * M_E), 3)     # 6.10e-39 J m2
assert abs(JM2p / (HBAR ** 2 / (2 * M_E)) - 1) < 2e-3
K_Ep = addv("s141-c-evnm2", JM2p / ECp * 1e18, 3)         # 0.0381 eV nm2
K_E = HBAR ** 2 / (2 * M_E) / E_CH * 1e18                  # full precision
assert sig(K_E, 3) == sig(K_Ep, 3)

# ---------------------------------------------------------------------------------------
# Quick example: two chosen complex numbers z1 = 3 + 4i, z2 = 1 - 2i
# ---------------------------------------------------------------------------------------
Z1, Z2 = complex(3, 4), complex(1, -2)
for key, num in (("s141-q-a1", Z1.real), ("s141-q-b1", Z1.imag),
                 ("s141-q-a2", Z2.real), ("s141-q-b2", -Z2.imag)):
    val.add(key, f"{num:.0f}")              # b2 is printed with its minus sign in the text
zs, zp = Z1 + Z2, Z1 * Z2
val.add("s141-q-sa", f"{zs.real:.0f}")
val.add("s141-q-sb", f"{zs.imag:.0f}")
val.add("s141-q-pa", f"{zp.real:.0f}")
val.add("s141-q-pb", f"{-zp.imag:.0f}")     # 11 - 2i: printed as minus 2
assert zp == complex(11, -2) and zs == complex(4, 2)
# the four products of the expansion (3)(1), (3)(-2i), (4i)(1), (4i)(-2i)
val.add("s141-q-t1", f"{Z1.real * Z2.real:.0f}")          # 3
val.add("s141-q-t2", f"{-Z1.real * Z2.imag:.0f}")         # 6 (printed as -6i)
val.add("s141-q-t3", f"{Z1.imag * Z2.real:.0f}")          # 4 (4i)
val.add("s141-q-t4", f"{-Z1.imag * Z2.imag:.0f}")         # 8 (-8i^2 = +8)
val.add("s141-q-n1", f"{abs(Z1) ** 2:.0f}")               # z1* z1 = 25
val.add("s141-q-m1", f"{abs(Z1):.0f}")                    # 5, exact
val.add("s141-q-n2", f"{abs(Z2) ** 2:.0f}")               # 5
m2 = addv("s141-q-m2", abs(Z2), 3)                         # 2.24
val.add("s141-q-np", f"{abs(zp) ** 2:.0f}")               # 125
mp_ = addv("s141-q-mp", abs(zp), 3)                        # 11.2
assert sig(abs(Z1) * m2, 3) == sig(mp_, 3)                # |z1||z2| = |z1 z2| as printed

# ---------------------------------------------------------------------------------------
# Figure 1: z = 1.6 + 1.2i, |z| = 2.0, theta = arctan(1.2/1.6) = 0.64 rad, e^{i theta} = 0.80 + 0.60i
# ---------------------------------------------------------------------------------------
FA, FB = 1.6, 1.2
FR = math.hypot(FA, FB)
FTH = math.atan2(FB, FA)
val.add("s141-f1-a", f"{FA:.1f}")
val.add("s141-f1-b", f"{FB:.1f}")
val.add("s141-f1-r", f"{FR:.1f}")                          # 2.0
val.add("s141-f1-th", sig(FTH, 2))                          # 0.64 rad
assert sig(math.atan(FB / FA), 2) == sig(FTH, 2)
val.add("s141-f1-cos", f"{math.cos(FTH):.2f}")             # 0.80
val.add("s141-f1-sin", f"{math.sin(FTH):.2f}")             # 0.60
assert abs(FR - 2.0) < 1e-12 and abs(math.cos(FTH) - 0.8) < 1e-12

# ---------------------------------------------------------------------------------------
# Worked example: a free electron of 1.00 eV (chosen) enters a region of constant potential
# energy V0 = 0.75 eV (chosen); k and lambda outside and inside, check through Eq. 14.1
# ---------------------------------------------------------------------------------------
EX_EV, EX_V0 = "1.00", "0.75"
val.add("s141-ex-E", EX_EV)
val.add("s141-ex-V0", EX_V0)
E_ex, V0 = float(EX_EV), float(EX_V0)
# outside (V = 0), from the printed 0.0381 eV nm2
k2_p = addv("s141-ex-k2", E_ex / K_Ep, 3)                    # 26.2 nm-2
k_p = addv("s141-ex-k", math.sqrt(k2_p), 3)                  # 5.12 nm-1
lam_p = addv("s141-ex-lam", 2 * math.pi / k_p, 3)            # 1.23 nm
k_full = math.sqrt(2 * M_E * E_ex * E_CH) / HBAR * 1e-9      # nm-1
assert sig(k_p, 3) == sig(k_full, 3) and sig(lam_p, 3) == sig(2 * math.pi / k_full, 3)
# inside: kinetic energy E - V0
Ek_in = E_ex - V0
val.add("s141-ex-Ek", f"{Ek_in:.2f}")                        # 0.25 eV
k2r_p = addv("s141-ex-k2r", Ek_in / K_Ep, 3)                 # 6.56 nm-2
kr_p = addv("s141-ex-kr", math.sqrt(k2r_p), 3)               # 2.56 nm-1
lamr_p = addv("s141-ex-lamr", 2 * math.pi / kr_p, 3)         # 2.45 nm
kr_full = math.sqrt(2 * M_E * Ek_in * E_CH) / HBAR * 1e-9
assert sig(kr_p, 3) == sig(kr_full, 3) and sig(lamr_p, 3) == sig(2 * math.pi / kr_full, 3)
assert abs(kr_full / k_full - 0.5) < 1e-12                   # "a quarter of the kinetic energy halves k"
# check: hbar^2 k^2/2m_e + V0 from the printed 0.0381 and 2.56
T_chk = addv("s141-ex-Tchk", K_Ep * kr_p ** 2, 3)             # 0.250 eV
assert f"{T_chk + V0:.2f}" == EX_EV
# Your turn: V0 that makes the wavelength three times as long: E - V0 = E/9
val.add("s141-yt-V0", sig(E_ex * (1 - 1 / 9), 3))            # 0.889 eV
# misconception: momentum hbar k and speed outside the region
p_p = add_sci("s141-ex-p", math.sqrt(2 * M_E * E_ex * E_CH), 3)   # 5.40e-25 kg m s-1 (C18)
v_p = math.sqrt(2 * M_E * E_ex * E_CH) / M_E
val.add("s141-ex-v-km", sig(v_p / 1e3, 3))                   # 593 km s-1
p_full = math.sqrt(2 * M_E * E_ex * E_CH)
assert same(p_p, p_full, 3) and sig(v_p / 1e3, 3) == sig(p_full / M_E / 1e3, 3)
# time for the wavefunction to turn once: h/E (stationary-state subsection, Figure 2)
EJ_ex = E_ex * ECp
per_p = addv("s141-ex-per", H / (E_ex * E_CH) * 1e15, 3)       # 4.14 fs (C18)
assert sig(H / (E_ex * E_CH) * 1e15, 3) == sig(per_p, 3)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) values z = 5 - 12i, w = -2 + i of a wavefunction at two grid points
PZ, PW = complex(5, -12), complex(-2, 1)
val.add("s141-p1-za", f"{PZ.real:.0f}")
val.add("s141-p1-zb", f"{-PZ.imag:.0f}")                     # printed as minus 12
val.add("s141-p1-wa", f"{-PW.real:.0f}")                     # printed as minus 2
val.add("s141-p1-wb", f"{PW.imag:.0f}")                      # 1 (printed as + i)
val.add("s141-p1-nz", f"{abs(PZ) ** 2:.0f}")                 # 169
val.add("s141-p1-mz", f"{abs(PZ):.0f}")                      # 13
val.add("s141-p1-nw", f"{abs(PW) ** 2:.0f}")                 # 5
mw = addv("s141-p1-mw", abs(PW), 3)                           # 2.24
val.add("s141-p1-ratio", sig(abs(PZ) ** 2 / abs(PW) ** 2, 3))  # 33.8
thz = math.atan2(PZ.imag, PZ.real)
thw = math.atan2(PW.imag, PW.real)
val.add("s141-p1-thz", sig(-thz, 3))                         # printed with a minus: -1.18 rad
val.add("s141-p1-thw", sig(thw, 3))                          # 2.68 rad
val.add("s141-p1-atw", sig(math.atan(1 / 2), 3))             # -arctan(1/2): printed -0.464
PI4 = val.add("s141-p1-pi", sig(math.pi, 4))                 # 3.142
assert sig(math.atan(PZ.imag / PZ.real), 3) == sig(thz, 3)
assert sig(float(PI4) - float(sig(math.atan(0.5), 3)), 3) == sig(thw, 3)

# P2 the quarter-turn factor e^{-i pi/2} = -i applied to z and w
QZ, QW = -1j * PZ, -1j * PW
assert QZ == complex(-12, -5) and QW == complex(1, 2)
val.add("s141-p2-za", f"{-QZ.real:.0f}")                     # printed as -12
val.add("s141-p2-zb", f"{-QZ.imag:.0f}")                     # printed as -5i
val.add("s141-p2-wa", f"{QW.real:.0f}")                      # 1
val.add("s141-p2-wb", f"{QW.imag:.0f}")                      # 2
assert abs(abs(QZ) - abs(PZ)) < 1e-12 and abs(abs(QW) - abs(PW)) < 1e-12
atz2 = val.add("s141-p2-atz", sig(math.atan(5 / 12), 3))     # 0.395
th_qz = math.atan2(QZ.imag, QZ.real)                          # -2.75 rad
th_qw = math.atan2(QW.imag, QW.real)                          # 1.11 rad
val.add("s141-p2-thz", sig(-th_qz, 3))                       # printed with a minus
val.add("s141-p2-thw", sig(th_qw, 3))
PIH = val.add("s141-p2-pih", sig(math.pi / 2, 4))            # 1.571
# printed chains: arctan - pi; old angles minus pi/2; the angle between the two values
assert sig(float(atz2) - float(PI4), 3) == sig(th_qz, 3)
assert sig(-float(sig(-thz, 3)) - float(PIH), 3) == sig(th_qz, 3)
assert sig(float(sig(thw, 3)) - float(PIH), 3) == sig(th_qw, 3)
d_before = float(sig(thw, 3)) + float(sig(-thz, 3))
d_after = float(sig(th_qw, 3)) + float(sig(-th_qz, 3))
# (from the printed angles 2.68 + 1.18 = 3.86; full precision 3.854, within the rounding)
assert sig(d_before, 3) == sig(d_after, 3) and abs(d_before - (thw - thz)) < 0.01
val.add("s141-p2-dth", sig(d_before, 3))                     # 3.86 rad

# P4 a 2.0 eV photoelectron (chosen) in a field-free drift tube, psi = e^{-ikx}
P4_EV, P4_X = "2.0", "0.10"
val.add("s141-p4-E", P4_EV)
val.add("s141-p4-x", P4_X)
k2_4 = addv("s141-p4-k2", float(P4_EV) / K_Ep, 2)             # 52 nm-2
k_4 = addv("s141-p4-k", math.sqrt(k2_4), 2)                   # 7.2 nm-1
k4_full = math.sqrt(2 * M_E * float(P4_EV) * E_CH) / HBAR * 1e-9
assert sig(k_4, 2) == sig(k4_full, 2)
kx_4 = val.add("s141-p4-kx", f"{k_4 * float(P4_X):.2f}")     # 0.72 rad
re4 = addv("s141-p4-re", math.cos(float(kx_4)), 2)           # 0.75
im4 = addv("s141-p4-im", math.sin(float(kx_4)), 2)           # 0.66
assert sig(math.cos(k4_full * float(P4_X)), 2) == sig(re4, 2)
assert sig(math.sin(k4_full * float(P4_X)), 2) == sig(im4, 2)
val.add("s141-p4-mod2", sig(re4 ** 2 + im4 ** 2, 2))         # 1.0

# P5 angular frequency and turning time of the 2.0 eV electron's stationary state
E4 = float(P4_EV) * E_CH
E4p = add_sci("s141-p4-EJ", float(P4_EV) * ECp, 2)           # 3.2e-19 J
om5 = add_sci("s141-p5-om", E4 / HBAR, 2)                    # 3.0e15 s-1 (C18)
assert same(om5, E4 / HBAR, 2)
per5 = addv("s141-p5-per", H / E4 * 1e15, 2)                 # 2.1 fs (C18)
assert sig(H / E4 * 1e15, 2) == sig(per5, 2)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2 two stationary states of hydrogen joined by the H-alpha line (air wavelength, NIST)
HA = [r for r in species("H", "balmer_lines_nist_handbook") if r["line"].startswith("H-alpha (")][0]
lam_ha = HA["lambda_air"] * 1e-10                               # m
lam_ha_nm = addv("s141-c2-lam", lam_ha * 1e9, 4)                # 656.3 nm
lam_hap = add_sci("s141-c2-lam", lam_ha_nm * 1e-9, 4)           # 6.563e-7 m (printed)
dEp = add_sci("s141-c2-dEJ", Hp * CLp / lam_hap, 3)            # 3.03e-19 J
val.add("s141-c2-dE", sig(dEp / ECp, 3))                       # 1.89 eV
nu = add_sci("s141-c2-nu", dEp / Hp, 3)                        # 4.57e14 Hz
nul = add_sci("s141-c2-nul", CLp / lam_hap, 3)                 # 4.57e14 Hz, the same
assert sci(nu, 3) == sci(nul, 3) == sci(C_LIGHT / lam_ha, 3)
val.add("s141-c2-per", sig(1 / nu * 1e15, 3))                  # 2.19 fs
assert sig(1 / nu * 1e15, 3) == sig(lam_ha / C_LIGHT * 1e15, 3)
# N1: the vacuum wavelength is 0.028% longer; at three figures nothing changes
assert sci(C_LIGHT / (lam_ha * 1.00028), 3) == sci(nu, 3)
assert sig(H * C_LIGHT / (lam_ha * 1.00028) / E_CH, 3) == sig(dEp / ECp, 3)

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

# Figure 1: the complex plane --------------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.75))
ax.set_aspect("equal")
XL, XR, YB, YT = -1.35, 2.55, -1.55, 1.75
ax.set_xlim(XL, XR)
ax.set_ylim(YB, YT)
ax.axis("off")
# axes with arrowheads
arr = dict(arrowstyle="-|>", color=SLATE, lw=0.8, mutation_scale=7)
ax.annotate("", xy=(XR - 0.05, 0), xytext=(XL + 0.05, 0), arrowprops=arr)
ax.annotate("", xy=(0, YT - 0.05), xytext=(0, YB + 0.05), arrowprops=arr)
ax.text(XR - 0.05, 0.08, "real part", ha="right", va="bottom", color=SLATE)
ax.text(0.07, YT - 0.05, "imaginary part", ha="left", va="top", color=SLATE)
# unit circle (steel blue, dashed)
tt = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(tt), np.sin(tt), color=BLUE, lw=1.0, ls=(0, (5, 2)))
ax.text(-0.80, -0.80, "unit circle", color=BLUE, ha="right", va="top")
ax.text(-1.27, -0.97, "radius 1", color=BLUE, ha="left", va="top")
# projections of z and z* onto the axes (reference lines, slate gray dotted)
ref = dict(color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([FA, FA], [-FB, FB], **ref)
ax.plot([0, FA], [FB, FB], **ref)
ax.plot([0, FA], [-FB, -FB], **ref)
# modulus line and angle
ax.plot([0, FA], [0, FB], color=GARNET, lw=1.4)
ax.text(1.28, 0.86, r"$|z|$", color=GARNET, ha="left", va="top")
arc = np.linspace(0, FTH, 60)
ax.plot(0.42 * np.cos(arc), 0.42 * np.sin(arc), color=DGOLD, lw=1.2)
ax.text(0.47, 0.13, r"$\theta$", color=DGOLD, ha="left", va="center")
# e^{i theta} on the unit circle, with its projections cos theta, sin theta (navy)
cx, sy = math.cos(FTH), math.sin(FTH)
ax.plot([cx, cx], [0, sy], color=NAVY, lw=0.8, ls=(0, (1.2, 1.6)))
ax.plot([0, cx], [sy, sy], color=NAVY, lw=0.8, ls=(0, (1.2, 1.6)))
ax.plot([cx], [sy], "o", ms=4.2, color=NAVY, mec=NAVY)
# label outside the circle, below the line to z and clear of the dotted line at height b,
# with a thin leader to the point
ax.plot([1.04, cx + 0.05], [0.39, sy - 0.03], color=NAVY, lw=0.6)
ax.text(1.09, 0.35, r"e$^{\mathrm{i}\theta}$", color=NAVY, ha="left", va="top")
ax.text(cx - 0.08, -0.07, r"cos $\theta$", color=NAVY, ha="center", va="top")
ax.text(-0.06, sy, r"sin $\theta$", color=NAVY, ha="right", va="center")
# z and its conjugate (garnet; filled and open)
ax.plot([FA], [FB], "o", ms=5, color=GARNET, mec=GARNET)
ax.plot([FA], [-FB], "o", ms=5, mfc="white", mec=GARNET, mew=1.2)
ax.text(FA + 0.10, FB + 0.05, r"$z$ = $a$ + i$b$", color=GARNET, ha="left", va="bottom")
ax.text(FA + 0.10, -FB - 0.05, r"$z$* = $a$ − i$b$", color=GARNET, ha="left", va="top")
ax.text(FA, -0.07, r"$a$", color=SLATE, ha="center", va="top")
ax.text(-0.06, FB, r"$b$", color=SLATE, ha="right", va="center")
ax.text(-0.06, -FB, r"−$b$", color=SLATE, ha="right", va="center")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_01_plane." + ext))
plt.close(fig)

val.add("s141-fig1-alt", (
    "Diagram of the complex plane: a point z = a + ib, its mirror image z* below the real axis, "
    "and the unit circle on which exp(iθ) lies."))
assert len(dict(val.items)["s141-fig1-alt"]) <= 150
val.add("s141-fig1-long", (
    f"A horizontal arrow is the real axis and a vertical arrow the imaginary axis; they cross at "
    f"the origin. A filled point marks z = {FA:.1f} + {FB:.1f}i, the real part a = {FA:.1f} read on "
    f"the horizontal axis and the imaginary part b = {FB:.1f} on the vertical one. An open point "
    f"marks its complex conjugate z* = {FA:.1f} − {FB:.1f}i, reflected in the real axis. A solid "
    f"line from the origin to z has the length |z| = {FR:.1f}, the modulus, and makes the angle "
    f"θ = {sig(FTH, 2)} radians with the real axis. A dashed circle of radius 1 is the unit circle. "
    f"Where the line to z crosses it lies exp(iθ), whose projections on the two axes are "
    f"cos θ = {math.cos(FTH):.2f} and sin θ = {math.sin(FTH):.2f}, so z = {FR:.1f} exp(iθ)."))

# Figure 2: a stationary state, real part at four times and density -----------------------
LAM = 2 * math.pi / k_full                       # nm, the Worked example's electron outside
KX = 2 * math.pi / LAM
xs = np.linspace(0, 2 * LAM, 601)
PHASES = [(0.0, "0"), (math.pi / 4, "π/4"), (math.pi / 2, "π/2"), (3 * math.pi / 4, "3π/4")]
COLS = [GARNET, BLUE, DGOLD, NAVY]
DASH = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]
fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.25, 3.3), sharex=True,
                             gridspec_kw={"height_ratios": [1.25, 1.0], "hspace": 0.12})
fig.subplots_adjust(right=0.78)
for (ph, lab), col, ds in zip(PHASES, COLS, DASH):
    a1.plot(xs, np.sin(KX * xs) * math.cos(ph), color=col, lw=1.4, ls=ds)
# direct labels outside the right edge, at the height of each curve's last trough (x = 7 lambda/4)
for (ph, lab), col in zip(PHASES, COLS):
    yv = -math.cos(ph)
    a1.text(2 * LAM + 0.06, yv, r"$\omega t$ = " + lab, color=col, ha="left", va="center",
            fontsize=7, clip_on=False)
a1.set_ylim(-1.15, 1.25)
a1.set_yticks([-1, 0, 1])
a1.set_ylabel("Real part of Ψ")
a1.text(0.035, 0.97, "(a)", transform=a1.transAxes, ha="left", va="top", fontweight="bold")
a2.plot(xs, np.sin(KX * xs) ** 2, color=GARNET, lw=1.4)
a2.text(2 * LAM + 0.06, 1.0, "same at\nevery time", color=GARNET, ha="left", va="center",
        fontsize=7, clip_on=False)
a2.set_ylim(0, 1.25)
a2.set_yticks([0, 0.5, 1])
a2.set_ylabel("Density, |Ψ|²")
a2.set_xlabel(r"Position, $x$/nm")
a2.set_xlim(0, 2 * LAM)
a2.set_xticks([0.5, 1.0, 1.5, 2.0])                 # no tick label in the corner beside the 0 of |Psi|^2
a2.text(0.035, 0.97, "(b)", transform=a2.transAxes, ha="left", va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_01_stationary." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch14_01_stationary.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/nm"] + [f"real part of Ψ at ωt = {lab}" for _, lab in PHASES] + ["|Ψ|² at every time"])
    for xx in np.linspace(0, 2 * LAM, 33):
        wtr.writerow([fixed(xx, 3)] + [fixed(math.sin(KX * xx) * math.cos(ph), 4) for ph, _ in PHASES]
                     + [fixed(math.sin(KX * xx) ** 2, 4)])
with open(os.path.join(FIG, "ch14_01_stationary.csv"), encoding="utf-8") as fh:
    assert "-0.0000" not in fh.read()
val.add("s141-fig2-alt", (
    "Two graphs of a standing wave as a stationary state: its real part shrinks and reverses in "
    "time, while |Ψ|² keeps one shape."))
assert len(dict(val.items)["s141-fig2-alt"]) <= 150
val.add("s141-fig2-long", (
    f"Both panels share a horizontal axis of position spanning two wavelengths of the standing "
    f"wave sin kx, from 0 to about {sig(2 * LAM, 2)} nanometers, for a free electron of {EX_EV} "
    f"electronvolt (wavelength {sig(LAM, 3)} nanometers). Panel (a) shows the real part of Ψ, "
    f"sin kx cos ωt, at four times. At ωt = 0 (solid) it is a sine wave of height 1; at ωt = π/4 "
    f"(dashed) the same shape of height {math.cos(math.pi / 4):.2f}; at ωt = π/2 (dash-dot) it is "
    f"zero everywhere; at ωt = 3π/4 (dotted) it is inverted, with height "
    f"{math.cos(math.pi / 4):.2f}. The nodes stay at the same places. Panel (b) shows the density "
    f"|Ψ|² = sin² kx, a single curve with humps of height 1 between the nodes, the same at every "
    f"time. One full turn takes {sig(per_p, 3)} femtoseconds."))
assert sig(LAM, 3) == sig(lam_p, 3)

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
dups = {k for k in keys if keys.count(k) > 1}
assert not dups, dups
val.write()

print("hbar %.6e; hbar^2/2me = %.5f eV nm2 (%.4e J m2)" % (HBAR, K_E, HBAR ** 2 / (2 * M_E)))
print("1.00 eV electron: k %.4f nm-1, lambda %.4f nm, inside k %.4f lambda %.4f; p %.4e v %.4e; period %.4f fs"
      % (k_full, 2 * math.pi / k_full, kr_full, 2 * math.pi / kr_full, p_full, p_full / M_E,
         H / (E_ex * E_CH) * 1e15))
print("P4 k %.4f nm-1; P5 omega %.4e period %.4f fs; C2 dE %.4f eV nu %.4e per %.4f fs"
      % (k4_full, E4 / HBAR, H / E4 * 1e15, H * C_LIGHT / lam_ha / E_CH, C_LIGHT / lam_ha,
         lam_ha / C_LIGHT * 1e15))
