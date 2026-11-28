"""Section 14.1 The Schroedinger equation: every number, both figures.

Writes compute/out/ch14_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch14_01_{plane,stationary}.{pdf,svg},
plus figures/ch14_01_stationary.csv (Figure 1 is a schematic and has no CSV).

Registry inputs (registry/data.json):
  constants h (exact), e (exact), m_e, m_p (CODATA 2022); hbar = h/2 pi (not stored);
  history.schroedinger-equation-1926 (year; the 1933 prize year is read from its statement).
Chosen, not data (said so in the text): the 1.0 eV electron of the Worked example, the 0.30 nm
of its Your turn, the complex numbers of the Quick example and of Figure 1, the 5.0 eV electron and
proton of the practice items, the 2.0 eV level spacing and the 0.60 eV step of the challenges.

Registry-check findings (work/ch13/flags_registry.json, N1-N12), read 2026-11-14:
  none touches the keys used here. N1 (air against vacuum wavelengths) and N8 (floats drop the
  printed trailing zeros of line wavelengths) concern stored spectral lines, which this section
  does not use; the constants used here are exact or CODATA values printed to four figures, and
  the electronvolt is converted with the exact e. N2-N7 and N9-N12 concern other entries
  (Bach et al., FIRAS, Wien constants, Millikan, Betelgeuse, Kirchhoff-Bunsen, Einstein 1907,
  spectrum boundaries). Nothing to handle in this script.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts check that the chain of printed values gives the same rounded result as full precision.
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
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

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


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")                      # J s, exact
E_CH = const("e")                   # C, exact (J per eV)
M_E = const("m_e")                  # kg
M_P = const("m_p")                  # kg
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
MPp = add_sci("s141-mp", M_P, 4)          # 1.673e-27 kg
CLp = add_sci("s141-c", C_LIGHT, 4)       # 2.998e8 m s-1

# hbar^2/2m_e in eV nm^2: the scale that makes electron wavelengths about a nanometer
K_E = HBAR ** 2 / (2 * M_E) / E_CH / 1e-18
K_Ep = addv("s141-c-evnm2", K_E, 3)        # 0.0381 eV nm2
add_sci("s141-c-jm2", HBAR ** 2 / (2 * M_E), 3)   # 6.11e-39 J m2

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
# Figure 1: z = 1.6 + 1.2i, |z| = 2.0, theta = 0.64 rad, e^{i theta} = 0.80 + 0.60i
# ---------------------------------------------------------------------------------------
FA, FB = 1.6, 1.2
FR = math.hypot(FA, FB)
FTH = math.atan2(FB, FA)
val.add("s141-f1-a", f"{FA:.1f}")
val.add("s141-f1-b", f"{FB:.1f}")
val.add("s141-f1-r", f"{FR:.1f}")                          # 2.0
val.add("s141-f1-th", sig(FTH, 2))                          # 0.64 rad
val.add("s141-f1-cos", f"{math.cos(FTH):.2f}")             # 0.80
val.add("s141-f1-sin", f"{math.sin(FTH):.2f}")             # 0.60
assert abs(FR - 2.0) < 1e-12 and abs(math.cos(FTH) - 0.8) < 1e-12

# ---------------------------------------------------------------------------------------
# Worked example: a free electron of kinetic energy 1.0 eV (chosen)
# ---------------------------------------------------------------------------------------
EX_EV = "1.0"
val.add("s141-ex-E", EX_EV)
E_J = float(EX_EV) * E_CH
EJp = add_sci("s141-ex-EJ", E_J, 2)                          # 1.6e-19 J
two_mE_p = add_sci("s141-ex-2mE", 2 * MEp * EJp, 2)          # 2.9e-49 kg2 m2 s-2
p_p = add_sci("s141-ex-p", math.sqrt(two_mE_p), 2)           # 5.4e-25 kg m s-1
k_p = add_sci("s141-ex-k", p_p / HBARp, 2)                   # 5.1e9 m-1
val.add("s141-ex-k-nm", sig(k_p * 1e-9, 2))                  # 5.1 nm-1
lam_p = addv("s141-ex-lam", 2 * math.pi / k_p * 1e9, 2)      # 1.2 nm
v_p = add_sci("s141-ex-v", p_p / MEp, 2)                     # 5.9e5 m s-1
val.add("s141-ex-v-km", sig(v_p / 1e3, 2))                   # 590 km s-1
# full-precision chain
p_full = math.sqrt(2 * M_E * E_J)
k_full = p_full / HBAR
assert same(p_p, p_full, 2) and same(k_p, k_full, 2)
assert sig(2 * math.pi / k_full * 1e9, 2) == sig(lam_p, 2)
assert same(v_p, p_full / M_E, 2)
# check: hbar^2 k^2 / 2 m_e from the printed hbar, k and m_e
hk_p = add_sci("s141-ex-hk", HBARp * k_p, 2)                  # 5.4e-25 (= p)
Echk = add_sci("s141-ex-Echk", hk_p ** 2 / (2 * MEp), 2)     # 1.6e-19 J
assert same(Echk, E_J, 2)
# why a nanometer: k^2 = E / (hbar^2/2m_e) in nm^-2
val.add("s141-ex-k2", sig(float(EX_EV) / K_Ep, 2))           # 26 nm-2
assert sig(math.sqrt(float(sig(float(EX_EV) / K_Ep, 2))), 2) == sig(k_full * 1e-9, 2)
# time for the wavefunction to turn once: h/E (stationary-state subsection, Figure 2)
per_p = addv("s141-ex-per", Hp / EJp * 1e15, 2)              # 4.1 fs
assert sig(H / E_J * 1e15, 2) == sig(per_p, 2)
# Your turn: electron of wavelength 0.30 nm (chosen): E = h^2 / (2 m_e lambda^2)
YT_LAM = "0.30"
val.add("s141-yt-lam", YT_LAM)
yt_E = H ** 2 / (2 * M_E * (float(YT_LAM) * 1e-9) ** 2) / E_CH
val.add("s141-yt-E", sig(yt_E, 2))                           # 17 eV
# the same from k = 2 pi / lambda and the 0.0381 eV nm2 of the text
yt_k = 2 * math.pi / float(YT_LAM)
val.add("s141-yt-k", sig(yt_k, 2))                           # 21 nm-1
assert sig(K_Ep * yt_k ** 2, 2) == sig(yt_E, 2)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) z = 5 - 12i, w = -2 + i
PZ, PW = complex(5, -12), complex(-2, 1)
val.add("s141-p1-za", f"{PZ.real:.0f}")
val.add("s141-p1-zb", f"{-PZ.imag:.0f}")                     # printed as minus 12
val.add("s141-p1-wa", f"{-PW.real:.0f}")                     # printed as minus 2
val.add("s141-p1-wb", f"{PW.imag:.0f}")                      # 1 (printed as + i)
ps, pp = PZ + PW, PZ * PW
assert ps == complex(3, -11) and pp == complex(2, 29)
val.add("s141-p1-sa", f"{ps.real:.0f}")
val.add("s141-p1-sb", f"{-ps.imag:.0f}")                     # minus 11
val.add("s141-p1-pa", f"{pp.real:.0f}")
val.add("s141-p1-pb", f"{pp.imag:.0f}")
val.add("s141-p1-t1", f"{-PZ.real * PW.real:.0f}")           # (5)(-2) = -10, printed 10
val.add("s141-p1-t2", f"{PZ.real * PW.imag:.0f}")            # 5i
val.add("s141-p1-t3", f"{PZ.imag * PW.real:.0f}")            # (-12i)(-2) = 24i
val.add("s141-p1-t4", f"{-PZ.imag * PW.imag:.0f}")           # (-12i)(i) = +12
val.add("s141-p1-nz", f"{abs(PZ) ** 2:.0f}")                 # 169
val.add("s141-p1-mz", f"{abs(PZ):.0f}")                      # 13
val.add("s141-p1-nw", f"{abs(PW) ** 2:.0f}")                 # 5
mw = addv("s141-p1-mw", abs(PW), 3)                           # 2.24
val.add("s141-p1-np", f"{abs(pp) ** 2:.0f}")                 # 845
mpp = addv("s141-p1-mp", abs(pp), 3)                          # 29.1
assert sig(abs(PZ) * mw, 3) == sig(mpp, 3)
thz = math.atan2(PZ.imag, PZ.real)
thw = math.atan2(PW.imag, PW.real)
thp = math.atan2(pp.imag, pp.real)
val.add("s141-p1-thz", sig(-thz, 3))                         # printed with a minus: -1.18 rad
val.add("s141-p1-thw", sig(thw, 3))                          # 2.68 rad
val.add("s141-p1-thp", sig(thp, 3))                          # 1.50 rad
val.add("s141-p1-atz", sig(math.atan(12 / 5), 3))            # arctan(12/5) = 1.18
val.add("s141-p1-atw", sig(math.atan(1 / 2), 3))             # arctan(1/2) = 0.464
val.add("s141-p1-pi", sig(math.pi, 4))                       # 3.142
assert sig(math.pi - float(sig(math.atan(0.5), 3)), 3) == sig(thw, 3)
assert sig(float(sig(thz, 3)) + float(sig(thw, 3)), 3) == sig(thp, 3)
assert sig(math.atan(29 / 2), 3) == sig(thp, 3)

# P4 electron and proton of kinetic energy 5.0 eV (chosen): wavelength and speed
P4_EV = "5.0"
val.add("s141-p4-E", P4_EV)
E4 = float(P4_EV) * E_CH
E4p = add_sci("s141-p4-EJ", E4, 2)                           # 8.0e-19 J
for tag, M, Mp in (("e", M_E, MEp), ("p", M_P, MPp)):
    tm = add_sci(f"s141-p4-{tag}-2mE", 2 * Mp * E4p, 2)
    pp4 = add_sci(f"s141-p4-{tag}-mom", math.sqrt(tm), 2)
    lam4 = Hp / pp4
    vv4 = pp4 / Mp
    pf = math.sqrt(2 * M * E4)
    assert same(pp4, pf, 2), tag
    if tag == "e":
        val.add("s141-p4-e-lam", sig(lam4 * 1e9, 2))          # nm
        assert sig(lam4 * 1e9, 2) == sig(H / pf * 1e9, 2)
    else:
        val.add("s141-p4-p-lam", sig(lam4 * 1e12, 2))         # pm
        assert sig(lam4 * 1e12, 2) == sig(H / pf * 1e12, 2)
    add_sci(f"s141-p4-{tag}-v", vv4, 2)
    assert same(vv4, pf / M, 2), tag
val.add("s141-p4-ratio", sig(math.sqrt(M_P / M_E), 2))       # 43: wavelength ratio
val.add("s141-p4-mratio", sig(M_P / M_E, 4))                  # 1836

# P5 angular frequency and turning time of the 5.0 eV electron's stationary state
om5 = add_sci("s141-p5-om", E4p / HBARp, 2)                  # 7.6e15 s-1
assert same(om5, E4 / HBAR, 2)
per5 = addv("s141-p5-per", Hp / E4p * 1e15, 2)               # 0.83 fs
assert sig(H / E4 * 1e15, 2) == sig(per5, 2)
assert sig(2 * math.pi / om5 * 1e15, 2) == sig(per5, 2)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2 two stationary states 2.0 eV apart (chosen): beat frequency (E2 - E1)/h and the
# wavelength of light of that frequency
C2_EV = "2.0"
val.add("s141-c2-dE", C2_EV)
dE = float(C2_EV) * E_CH
dEp = add_sci("s141-c2-dEJ", dE, 2)                          # 3.2e-19 J
nu = add_sci("s141-c2-nu", dEp / Hp, 2)                      # 4.8e14 Hz
assert same(nu, dE / H, 2)
val.add("s141-c2-lam", sig(CLp / nu * 1e9, 2))               # 620 nm
assert sig(CLp / nu * 1e9, 2) == sig(C_LIGHT / (dE / H) * 1e9, 2)
val.add("s141-c2-per", sig(Hp / dEp * 1e15, 2))             # 2.1 fs

# C3 constant potential energy V0 = 0.60 eV under the 1.0 eV electron (chosen)
C3_V0 = "0.60"
val.add("s141-c3-V0", C3_V0)
Ek3 = float(EX_EV) - float(C3_V0)
val.add("s141-c3-Ek", f"{Ek3:.2f}")                          # 0.40 eV
lam3 = 2 * math.pi * math.sqrt(K_Ep / Ek3)                   # nm, from the printed 0.0381
val.add("s141-c3-lam", sig(lam3, 2))                         # 1.9 nm
lam3_full = H / math.sqrt(2 * M_E * Ek3 * E_CH) * 1e9
assert sig(lam3, 2) == sig(lam3_full, 2)
val.add("s141-c3-ratio", sig(math.sqrt(float(EX_EV) / Ek3), 2))   # 1.6
val.add("s141-c3-q", sig(K_Ep / Ek3, 3))                     # 0.0953 nm2 under the root
val.add("s141-c3-sq", sig(math.sqrt(K_Ep / Ek3), 3))         # 0.309 nm
assert sig(2 * math.pi * float(sig(math.sqrt(K_Ep / Ek3), 3)), 2) == sig(lam3, 2)
# the free value from the same formula, for comparison with the Worked example
assert sig(2 * math.pi * math.sqrt(K_Ep / float(EX_EV)), 2) == sig(lam_p, 2)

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
# label above the unit circle, with a thin leader to the point (clear of the line and the circle)
ax.plot([0.55, cx - 0.03], [0.98, sy + 0.05], color=NAVY, lw=0.6)
ax.text(0.53, 0.96, r"e$^{\mathrm{i}\theta}$", color=NAVY, ha="right", va="bottom")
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
LAM = 2 * math.pi / k_full * 1e9                 # nm, the Worked example's electron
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
a1.text(0.01, 0.97, "(a)", transform=a1.transAxes, ha="left", va="top", fontweight="bold")
a2.plot(xs, np.sin(KX * xs) ** 2, color=GARNET, lw=1.4)
a2.text(2 * LAM + 0.06, 1.0, "every time", color=GARNET, ha="left", va="center", fontsize=7,
        clip_on=False)
a2.set_ylim(0, 1.25)
a2.set_yticks([0, 0.5, 1])
a2.set_ylabel("|Ψ|²")
a2.set_xlabel(r"Position, $x$/nm")
a2.set_xlim(0, 2 * LAM)
a2.set_xticks([0.5, 1.0, 1.5, 2.0])                 # no tick label in the corner beside the 0 of |Psi|^2
a2.text(0.01, 0.97, "(b)", transform=a2.transAxes, ha="left", va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_01_stationary." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch14_01_stationary.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/nm"] + [f"real part of Ψ at ωt = {lab}" for _, lab in PHASES] + ["|Ψ|² at every time"])
    for xx in np.linspace(0, 2 * LAM, 33):
        wtr.writerow([f"{xx:.3f}"] + [f"{math.sin(KX * xx) * math.cos(ph):.4f}" for ph, _ in PHASES]
                     + [f"{math.sin(KX * xx) ** 2:.4f}"])
val.add("s141-f2-xmax", sig(2 * LAM, 2))                     # 2.5 nm
val.add("s141-fig2-alt", (
    "Two graphs of a standing wave as a stationary state: its real part shrinks and reverses in "
    "time, while |Ψ|² keeps one shape."))
assert len(dict(val.items)["s141-fig2-alt"]) <= 150
val.add("s141-fig2-long", (
    f"Both panels share a horizontal axis of position from 0 to {sig(2 * LAM, 2)} nanometers, "
    f"two wavelengths of the standing wave sin kx for a free electron of {EX_EV} electronvolt "
    f"(wavelength {sig(LAM, 2)} nanometers). Panel (a) shows the real part of Ψ, sin kx cos ωt, "
    f"at four times. At ωt = 0 (solid) it is a sine wave of height 1; at ωt = π/4 (dashed) the "
    f"same shape of height {math.cos(math.pi / 4):.2f}; at ωt = π/2 (dash-dot) it is zero "
    f"everywhere; at ωt = 3π/4 (dotted) it is inverted, with height {math.cos(math.pi / 4):.2f}. "
    f"The nodes stay at the same places. Panel (b) shows |Ψ|² = sin² kx, a single curve with "
    f"humps of height 1 between the nodes, the same at every time. One full turn takes "
    f"{sig(per_p, 2)} femtoseconds."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("hbar %.6e; hbar^2/2me = %.4f eV nm2" % (HBAR, K_E))
print("1.0 eV electron: p %.4e, k %.4e m-1, lambda %.4f nm, v %.4e m/s, period %.3f fs"
      % (p_full, k_full, 2 * math.pi / k_full * 1e9, p_full / M_E, H / E_J * 1e15))
print("Your turn: %.3f eV; P4 e lam %.4f nm v %.3e; p lam %.3f pm v %.3e" % (
    yt_E, H / math.sqrt(2 * M_E * E4) * 1e9, math.sqrt(2 * M_E * E4) / M_E,
    H / math.sqrt(2 * M_P * E4) * 1e12, math.sqrt(2 * M_P * E4) / M_P))
print("C2 nu %.4e Hz lam %.1f nm; C3 lam %.4f nm" % (dE / H, C_LIGHT * H / dE * 1e9, lam3_full))
