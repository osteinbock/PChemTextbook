"""Section 16.1 Motion on a ring: every number, both figures.

Writes compute/out/ch16_01.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch16_01_{waves,levels}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, e, m_e, m_p, k_B (hbar = h/2 pi, exact);
  species.C6H6.bond_length_CC_cccbdb (ring radius: a regular hexagon's radius equals its side);
  species.C6H6.uv_bands_gas_james (gas: strong band maximum, first vibronic peak of the weaker band);
  species.C6H6.uv_absorption_cyclohexane_photochemcad (very weak band in cyclohexane; wavelength only,
  epsilon is not printed).

Registry-check findings (work/ch15/flags_registry.json, N1-N8): none concerns the values used
here (N1, N5 CO; N2, N3, N7, N8 enzyme, corral, STM; N4, N6 nuclide note and trailing zeros of
H2 and D2). m_p is used only through m_p/m_e in a challenge, not through the nuclide group.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts below check that the rounded chain and the exact chain agree.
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
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch16_01")


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    """Add mantissa and exponent keys; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
C = const("c")
E_CH = const("e")
M_E = const("m_e")
M_P = const("m_p")
KB = const("k_B")
HBAR = H / (2 * math.pi)
R_CC = species("C6H6", "bond_length_CC_cccbdb") * 1e-10          # m (stored in angstrom)
BANDS = species("C6H6", "uv_bands_gas_james")
STRONG = [b for b in BANDS if b["band"].startswith("1E1u")][0]
WEAKER = [b for b in BANDS if b["band"].startswith("1B1u")][0]
VWEAK = species("C6H6", "uv_absorption_cyclohexane_photochemcad")
HC_EVNM = H * C / E_CH * 1e9                                       # eV nm
T_ROOM = 298.0                                                     # K, 25 degC (packet: k_BT at 298 K)


def unit_eV(m, r):
    """The ring's energy unit hbar^2/(2 m r^2) in eV."""
    return HBAR ** 2 / (2 * m * r ** 2) / E_CH


# ---------------------------------------------------------------------------------------
# Rotation recalled: Quick example, the energy scale of an electron on benzene's ring
# ---------------------------------------------------------------------------------------
val.add("s161-rad-deg", sig(180 / math.pi, 2))                       # one radian, about 57 degrees
R_PM_P = float(val.add("s161-r-pm", f"{R_CC * 1e12:.1f}"))          # 139.7 pm
r_p = add_sci("s161-r", R_CC, 4)                                   # 1.397e-10 m
me_p = add_sci("s161-me", M_E, 4)                                  # 9.109e-31 kg
I_p = add_sci("s161-I", me_p * r_p ** 2, 4)                        # from printed inputs
I_ex = M_E * R_CC ** 2
assert sci(I_ex, 4) == sci(me_p * r_p ** 2, 4)
hb_p = add_sci("s161-hbar", HBAR, 5)                               # 1.0546e-34 J s
add_sci("s161-hbar4", HBAR, 4)                                     # 1.055e-34 J s (text)
U_J_p = add_sci("s161-uJ", hb_p ** 2 / (2 * I_p), 4)               # J, from printed
U_J_ex = HBAR ** 2 / (2 * I_ex)
assert sci(U_J_ex, 4) == sci(hb_p ** 2 / (2 * I_p), 4)
U_EV = unit_eV(M_E, R_CC)                                          # 1.952 eV
U_p = addv("s161-u", U_J_p / E_CH, 4)
assert sig(U_EV, 4) == sig(U_J_p / E_CH, 4)
val.add("s161-T", f"{T_ROOM:.0f}")
val.add("s161-c", "25")
KT_MEV = KB * T_ROOM / E_CH * 1e3
kT_p = addv("s161-kT", KT_MEV, 3)                                   # 25.7 meV
val.add("s161-u-kT", sig(U_p * 1e3 / kT_p, 2))                       # about 76
assert sig(U_p * 1e3 / kT_p, 2) == sig(U_EV * 1e3 / KT_MEV, 2)

# ---------------------------------------------------------------------------------------
# Energies of the ring states (Figure 2), zero-point comparison with the box
# ---------------------------------------------------------------------------------------
for ml in range(0, 4):
    val.add(f"s161-E{ml}", sig(ml ** 2 * U_EV, 3) if ml else "0")
assert sig(4 * U_p, 3) == sig(4 * U_EV, 3) and sig(9 * U_p, 3) == sig(9 * U_EV, 3)
val.add("s161-box1", sig(U_p / 4, 3))                              # hbar^2/8 m_e r^2, eV
assert sig(U_p / 4, 3) == sig(U_EV / 4, 3)

# ---------------------------------------------------------------------------------------
# Worked example: benzene's lowest transition, m_l = +-1 -> +-2
# ---------------------------------------------------------------------------------------
dE = 3 * U_EV
dE_p = addv("s161-dE", 3 * U_p, 3)                                  # 5.86 eV
assert sig(dE, 3) == sig(3 * U_p, 3)
val.add("s161-hc", sig(HC_EVNM, 5))                                 # 1239.8 eV nm
lam = HC_EVNM / dE
lam_p = addv("s161-lam", float(sig(HC_EVNM, 5)) / dE_p, 3)          # 212 nm
assert sig(lam, 3) == sig(float(sig(HC_EVNM, 5)) / dE_p, 3)
dEJ = add_sci("s161-dEJ", 3 * U_J_p, 3)                            # 9.38e-19 J
add_sci("s161-lzLUMO", 2 * hb_p, 3)                                # Your turn: 2 hbar in J s
# three figures, so that both printed hbar values (1.0546 and 1.055) give the printed answer
assert sci(2 * HBAR, 3) == sci(2 * hb_p, 3) == sci(2 * 1.055e-34, 3)

# The model's next excitation, m_l = 0 -> +-2 (four units), beyond the strong band
nxt_p = float(sig(4 * U_p, 3))                                      # the printed 7.81 eV (s161-E2)
val.add("s161-next-nm", sig(float(sig(HC_EVNM, 5)) / nxt_p, 3))
assert sig(HC_EVNM / (4 * U_EV), 3) == sig(float(sig(HC_EVNM, 5)) / nxt_p, 3)

# Measured bands
val.add("s161-strong-nm", f"{STRONG['wavelength']:.1f}")
val.add("s161-strong-eV", f"{STRONG['energy']:.2f}")
val.add("s161-weaker-nm", f"{WEAKER['wavelength']:.1f}")
val.add("s161-weaker-eV", f"{WEAKER['energy']:.2f}")
val.add("s161-weaker-nm0", f"{WEAKER['wavelength']:.0f}")          # "begins near 204 nm"
VW_NM = VWEAK["wavelength"]
val.add("s161-vweak-nm", f"{VW_NM:.1f}")
val.add("s161-vweak-eV", sig(HC_EVNM / VW_NM, 3))                   # 4.87 eV (computed)
assert abs(HC_EVNM / STRONG["wavelength"] - STRONG["energy"]) < 0.005
assert abs(HC_EVNM / WEAKER["wavelength"] - WEAKER["energy"]) < 0.005
assert WEAKER["wavelength"] < lam < VW_NM
# the model gap against the first peak of the weaker band and against the very weak band
val.add("s161-diff-weaker", sig(WEAKER["energy"] - dE_p, 2))       # 0.21 eV
val.add("s161-diff-vweak", sig(dE_p - float(sig(HC_EVNM / VW_NM, 3)), 2))   # 0.99 eV

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P0 the cyclic boundary condition: m_l = 1.5 fails, a whole number passes
PC_ML = 1.5
val.add("s161-pc-ml", f"{PC_ML:.1f}")
pc_mult = 2 * PC_ML                                                # 2 pi m_l = 3 pi
assert pc_mult == int(pc_mult) and int(pc_mult) % 2 == 1           # an odd multiple of pi: -1
val.add("s161-pc-mult", str(int(pc_mult)))

# P1 an electron on a ring of radius 200 pm (illustrative), ten pi electrons
P1_R = 200e-12
val.add("s161-p1-r", "200")
val.add("s161-p1-N", "10")
I1_p = add_sci("s161-p1-I", M_E * P1_R ** 2, 4)                    # 3.644e-50, from printed m_e
u1 = unit_eV(M_E, P1_R)
u1_p = addv("s161-p1-u", u1, 3)                                    # 0.952 eV
# the printed I and the printed hbar give the printed unit
assert sig(hb_p ** 2 / (2 * I1_p) / E_CH, 3) == sig(u1, 3)
for ml in range(1, 4):
    val.add(f"s161-p1-E{ml}", sig(ml ** 2 * u1_p, 3))
    assert sig(ml ** 2 * u1_p, 3) == sig(ml ** 2 * u1, 3)
dE1_p = addv("s161-p1-dE", 5 * u1_p, 3)                            # (9 - 4) units
assert sig(5 * u1, 3) == sig(5 * u1_p, 3)
val.add("s161-p1-lam", sig(float(sig(HC_EVNM, 5)) / dE1_p, 3))
assert sig(HC_EVNM / (5 * u1), 3) == sig(float(sig(HC_EVNM, 5)) / dE1_p, 3)

# P3 m_l = 3 on benzene's ring: its energy and the wavelength around the ring
val.add("s161-p3-E", sig(9 * U_p, 4))
val.add("s161-p3-lam", sig(2 * math.pi * R_PM_P / 3, 4))           # 2 pi r / 3, pm
assert sig(2 * math.pi * R_CC * 1e12 / 3, 4) == sig(2 * math.pi * R_PM_P / 3, 4)

# P4 (math skill) cos(phi) state, probability of being nearer carbon 1 than any other carbon:
# the six carbons lie 360/6 degrees apart, so the stretch reaches half of that on either side
N_C = 6
P4_SEP = 360 // N_C
P4_DEG = P4_SEP // 2
val.add("s161-p4-sep", str(P4_SEP))
val.add("s161-p4-deg", str(P4_DEG))
a = math.radians(P4_DEG)
val.add("s161-p4-rad", sig(a, 4))                                   # pi/6 = 0.5236
val.add("s161-p4-sin", sig(math.sin(2 * a) / 2, 4))                 # sin(pi/3)/2 = 0.4330
s_p = float(sig(a, 4)) + float(sig(math.sin(2 * a) / 2, 4))
val.add("s161-p4-sum", sig(s_p, 4))
P_cos = (a + math.sin(2 * a) / 2) / math.pi
val.add("s161-p4-P", sig(s_p / math.pi, 3))
assert sig(P_cos, 3) == sig(s_p / math.pi, 3)
P_uni = 2 * a / (2 * math.pi)
val.add("s161-p4-Pu", sig(P_uni, 3))
val.add("s161-p4-ratio", sig(float(sig(P_cos, 3)) / float(sig(P_uni, 3)), 2))

# P5 benzene's ring 5 percent wider (chosen)
P5_PCT = 5
val.add("s161-p5-pct", str(P5_PCT))
f5 = (1 + P5_PCT / 100) ** 2
val.add("s161-p5-fac", f"{1 + P5_PCT / 100:.2f}")                   # 1.05
val.add("s161-p5-f", f"{f5:.4f}")                                  # 1.1025, exact
u5_p = addv("s161-p5-u", U_p / f5, 4)
assert sig(U_EV / f5, 4) == sig(U_p / f5, 4)
dE5_p = addv("s161-p5-dE", 3 * u5_p, 3)
assert sig(3 * U_EV / f5, 3) == sig(3 * u5_p, 3)
lam5_p = addv("s161-p5-lam", float(sig(HC_EVNM, 5)) / dE5_p, 3)
assert sig(HC_EVNM / (3 * U_EV / f5), 3) == sig(float(sig(HC_EVNM, 5)) / dE5_p, 3)
val.add("s161-p5-shift", sig(lam5_p - lam_p, 2))                   # nm, from printed (text)
# P5 the inverse question: the radius that puts the model's gap at the weaker band's first peak
tgt_p = float(f"{WEAKER['energy']:.2f}")                            # the printed 6.07 eV
ut_p = addv("s161-p5-ut", tgt_p / 3, 4)                            # needed unit, eV
assert sig(WEAKER["energy"] / 3, 4) == sig(tgt_p / 3, 4)
rt_p = addv("s161-p5-rt", R_PM_P * math.sqrt(U_p / ut_p), 4)        # pm
assert sig(R_CC * 1e12 * math.sqrt(U_EV / (WEAKER["energy"] / 3)), 4) == sig(
    R_PM_P * math.sqrt(U_p / ut_p), 4)
val.add("s161-p5-rpct", sig(100 * (R_PM_P - rt_p) / R_PM_P, 1))     # percent smaller

# P6 nodes of cos 2 phi and sin 2 phi, in degrees
for i, d in enumerate((45, 135, 225, 315), 1):
    assert abs(math.cos(2 * math.radians(d))) < 1e-12
    val.add(f"s161-p6-c{i}", str(d))
for i, d in enumerate((0, 90, 180, 270), 1):
    assert abs(math.sin(2 * math.radians(d))) < 1e-12
    val.add(f"s161-p6-s{i}", str(d))

# P7 classical rotation with a chosen moment of inertia and angular momentum (illustrative)
P7_I, P7_L = 3.0e-46, 6.0e-34
val.add("s161-p7-I-m", "3.0")
val.add("s161-p7-I-e", "-46")
val.add("s161-p7-L-m", "6.0")
val.add("s161-p7-L-e", "-34")
w7 = add_sci("s161-p7-w", P7_L / P7_I, 2)                          # rad s-1
add_sci("s161-p7-nu", w7 / (2 * math.pi), 2)                        # turns per second
add_sci("s161-p7-E", P7_L ** 2 / (2 * P7_I), 2)                     # J
add_sci("s161-p7-L2", P7_L ** 2, 2)                                 # (J s)^2, intermediate
hb4_p = float(dict(val.items)["s161-hbar4-m"]) * 10 ** int(dict(val.items)["s161-hbar4-e"])
val.add("s161-p7-Lhbar", sig(P7_L / hb4_p, 2))                     # in units of hbar (1.055)
assert sig(P7_L / HBAR, 2) == sig(P7_L / hb4_p, 2)
p7_lo = int(math.floor(P7_L / HBAR))                               # nearest whole multiples
val.add("s161-p7-lo", str(p7_lo))
val.add("s161-p7-hi", str(p7_lo + 1))

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2 a particle of the proton's mass on benzene's ring against k_BT at 298 K
ratio = M_P / M_E
val.add("s161-c2-ratio", sig(ratio, 4))                            # 1836
up_meV = U_p * 1e3 / float(sig(ratio, 4))
val.add("s161-c2-u", sig(up_meV, 4))                                # meV
assert sig(U_EV * 1e3 * M_E / M_P, 4) == sig(up_meV, 4)
q = kT_p / float(sig(up_meV, 4))
val.add("s161-c2-q", sig(q, 3))                                    # k_BT / unit
val.add("s161-c2-ml", sig(math.sqrt(float(sig(q, 3))), 2))         # |m_l| where E = k_BT
mmax = int(math.floor(math.sqrt(q)))
val.add("s161-c2-mmax", str(mmax))
val.add("s161-c2-Emax", sig(mmax ** 2 * float(sig(up_meV, 4)), 3))  # meV, below k_BT
val.add("s161-c2-mnext", str(mmax + 1))
val.add("s161-c2-Enext", sig((mmax + 1) ** 2 * float(sig(up_meV, 4)), 3))
val.add("s161-c2-nstates", str(2 * mmax + 1))
assert (mmax + 1) ** 2 * up_meV > kT_p > mmax ** 2 * up_meV
val.add("s161-c2-ue", sig(U_p * 1e3, 4))                           # electron's unit in meV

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

# Figure 1: the real part of exp(i m_l phi) drawn around the ring, m_l = 0..3 ----------------
AMP = 0.22
phi = np.linspace(0, 2 * np.pi, 721)
fig, axes = plt.subplots(2, 2, figsize=(3.25, 3.25))
fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99, wspace=0.04, hspace=0.04)
for ml, ax in zip(range(4), axes.flat):
    ax.plot(np.cos(phi), np.sin(phi), color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
    rr = 1 + AMP * np.cos(ml * phi)
    ax.plot(rr * np.cos(phi), rr * np.sin(phi), color=GARNET, lw=1.4)
    # no node markers: for exp(i m_l phi) the zeros of the real part travel around the ring,
    # and the probability density is uniform (science check S4)
    ax.text(0, 0.12, f"$m_l$ = {ml}", ha="center", va="center", fontsize=9, color=SLATE)
    sub = "constant" if ml == 0 else ("1 wavelength" if ml == 1 else f"{ml} wavelengths")
    ax.text(0, -0.22, sub, ha="center", va="center", fontsize=7, color=SLATE)
    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.32, 1.32)
    ax.set_aspect("equal")
    ax.axis("off")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch16_01_waves." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch16_01_waves.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    # "m sub l" in words in every data table of Chapter 16 (flag C14)
    wtr.writerow(["Angle around the ring/degree"]
                 + [f"cos(m sub l φ), m sub l = {ml}" for ml in range(4)])
    for d in range(0, 361, 15):
        # round, then add 0.0 so that a rounded negative zero prints as 0.000
        wtr.writerow([str(d)] + [f"{round(math.cos(ml * math.radians(d)), 3) + 0.0:.3f}"
                                 for ml in range(4)])

val.add("s161-fig1-alt", (
    "Four rings with a wavy line around each: the line closes on itself with zero, one, two, and "
    "three whole wavelengths around the ring."))
assert len(dict(val.items)["s161-fig1-alt"]) <= 150
val.add("s161-fig1-long", (
    "Four small panels, arranged two by two, each show a dotted circle, the ring, and a solid "
    "wavy line drawn around it, whose distance from the ring is proportional to the cosine of "
    "the quantum number times the angle, the real part of the ring state at one instant. For "
    "quantum number 0, the line is a plain circle just outside the ring, labeled constant. For 1, "
    "it bulges out on one side and in on the other, one wavelength around the ring. For 2, it has "
    "two wavelengths, and for 3 three wavelengths. In every panel the line joins itself smoothly "
    "after a full turn."))

# Figure 2: benzene's ring levels, six electrons, the lowest transition ------------------------
EL = [ml ** 2 * U_EV for ml in range(4)]
HW = 0.36            # half-width of a level line
XP = 0.62            # center of the + and - levels of a pair
fig, ax = plt.subplots(figsize=(3.25, 3.0))
fig.subplots_adjust(left=0.15, right=0.80, bottom=0.04, top=0.98)


def level(x0, y, occupied):
    ax.plot([x0 - HW, x0 + HW], [y, y], color=SLATE, lw=1.4, solid_capstyle="butt")
    if occupied:
        ax.plot([x0 - 0.10, x0 + 0.10], [y + 0.32, y + 0.32], "o", ms=4.2, color=GARNET,
                mec=GARNET)


level(0.0, EL[0], True)
for ml in (1, 2, 3):
    for sgn in (-1, 1):
        level(sgn * XP, EL[ml], ml == 1)
    ax.text(XP + HW + 0.08, EL[ml], f"$m_l$ = ±{ml}", ha="left", va="center", fontsize=8)
ax.text(HW + 0.08, EL[0], "$m_l$ = 0", ha="left", va="center", fontsize=8)
# HOMO and LUMO named on the left of their pairs
ax.text(-XP - HW - 0.08, EL[1], "HOMO", ha="right", va="center", fontsize=7, color=SLATE)
ax.text(-XP - HW - 0.08, EL[2], "LUMO", ha="right", va="center", fontsize=7, color=SLATE)
# the transition, drawn on the + side
ax.annotate("", xy=(XP, EL[2] - 0.12), xytext=(XP, EL[1] + 0.62),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3, mutation_scale=9,
                            shrinkA=0, shrinkB=0))
ax.text(XP + 0.07, (EL[1] + EL[2]) / 2 + 0.4, f"{sig(dE, 3)} eV\n{sig(lam, 3)} nm",
        ha="left", va="center", fontsize=8, color=BLUE)
ax.set_xlim(-1.55, 1.25)
ax.set_ylim(-1.0, EL[3] + 1.2)
ax.set_xticks([])
for sp in ("top", "right", "bottom"):
    ax.spines[sp].set_visible(False)
ax.set_yticks([0, 5, 10, 15])
ax.set_ylabel(r"Energy, $E$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch16_01_levels." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch16_01_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Quantum number m sub l", "Energy/eV", "Electrons in the ground state"])
    for ml in (0, 1, -1, 2, -2, 3, -3):
        wtr.writerow([f"{ml:+d}" if ml else "0", sig(ml ** 2 * U_EV, 4) if ml else "0",
                      "2" if abs(ml) <= 1 else "0"])

val.add("s161-fig2-alt", (
    f"Level diagram of benzene's ring model: six electrons fill the lowest three states; an "
    f"arrow marks the {sig(lam, 3)} nm step to the next pair."))
assert len(dict(val.items)["s161-fig2-alt"]) <= 150
val.add("s161-fig2-long", (
    f"The vertical axis shows the energy from 0 to about {EL[3] + 1.2:.0f} electronvolts. A single "
    f"level at zero belongs to quantum number 0. Above it, pairs of levels drawn side by side "
    f"belong to the quantum numbers plus and minus 1 at {sig(EL[1], 3)} electronvolts, plus and "
    f"minus 2 at {sig(EL[2], 3)}, and plus and minus 3 at {sig(EL[3], 3)}, so the heights grow "
    f"as the square of the quantum number. Two dots, two electrons, sit on the level at zero and "
    f"on each level of the first pair, six in all; this pair is labeled HOMO and the next pair "
    f"LUMO. An arrow from the first pair to the second is labeled {sig(dE, 3)} electronvolts and "
    f"{sig(lam, 3)} nanometers, the lowest absorption of the model."))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("I = %.5g kg m2; unit %.5f eV = %.4g J; kT %.3f meV; ratio %.1f" %
      (I_ex, U_EV, U_J_ex, KT_MEV, U_EV * 1e3 / KT_MEV))
print("benzene: dE %.4f eV, lambda %.2f nm; box ground %.4f eV" % (dE, lam, U_EV / 4))
print("P1 unit %.4f eV, dE %.4f, lam %.1f; P4 %.5f vs %.5f; P5 %.4f eV %.2f nm" %
      (u1, 5 * u1, HC_EVNM / (5 * u1), P_cos, P_uni, 3 * U_EV / f5, HC_EVNM / (3 * U_EV / f5)))
print("C2 proton unit %.4f meV, kT/unit %.2f, mmax %d" % (U_EV * 1e3 * M_E / M_P, q, mmax))
