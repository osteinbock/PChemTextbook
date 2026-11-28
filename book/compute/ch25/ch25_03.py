"""Section 25.3 Translation and rotation: every number, Table 25.x, Figures 25.x (q_R against T/Theta_R;
equilibrium para-hydrogen), practice items, challenges and solutions.

Writes compute/out/ch25_03.tex (\\opchemsetval lines) and figures/ch25_03_qr.{pdf,svg,csv},
figures/ch25_03_para.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, k_B, c, N_A, m_u, m_e, a_0; standards p_standard, atm, T_celsius_zero;
  species.{N2, He, H2, Ar}.molar_mass; species.{He, H2, N2}.saturation_enthalpies (normal boiling
    points at 1 atm, and the enthalpy of vaporization of normal hydrogen);
  species.{N2, O2, CO, HCl, H2, D2}.diatomic_constants_X_huber_herzberg (B_e; for O2 the stored
    B_bracketed is B_0, so B_e = B_0 + alpha_e/2, as the registry note says);
  species.{NH3}.rotational_constants_jpl (not the misprinted CCCBDB A = B), species.CH4 and
    species.H2O rotational_constants_cccbdb;
  nuclides.{H-1, Cl-35}.relative_atomic_mass (H35Cl, the isotopologue of the constants);
  nuclides.{H-1, H-2, N-14}.spin_parity_nubase2020 (nuclear spin weights);
  materials.dry_air.composition (mole fraction of N2);
  species.H2.ortho_para_equilibrium_wsb1948 (tabulated equilibrium para percentages, Figure 2 points);
  species.H2.ortho_para_conversion_liquid_wsb1948 (k1 of uncatalyzed liquid conversion; In practice);
  species.lysozyme.molar_mass, materials.escherichia_coli.cell_length_bionumbers,
    materials.human_body.temperature_normal (practice item).

One convention for the chapter: Theta_R = h c B_e / k_B from the Huber-Herzberg equilibrium
constant, rigid rotor (Table 22.2 printed B_0; the text says so in a clause). Hydrogen (H2 only) is
the stated exception: its levels use B_0 = B_e - alpha_e/2 (orchestrator, 2026-11-15, as 25.4).

Registry-check findings (work/ch25/flags_registry.json): N1-N10 concern other sections (history
statements, 26.2, 26.3, 27.x, 25.4's heat-capacity isobars). Nothing here uses the flagged entries.
The registry notes' In practice calculation used B_0 and D (1417.0 J/mol); this script uses the
rigid rotor with B_0 for H2 (1.419 kJ/mol, 0.16 percent above) and says "rigid-rotor levels".
Shared with earlier chapters and asserted: boiling points and Delta_vap H(H2) (4.2), the N2 bond
length (19.3), the Bohr radius (14.4), the NH3 and CH4 constants (22.2).

Editor pass (2026-11-15): comments give values as printed after that pass.

Printed results follow from printed (rounded) inputs wherever a step prints its inputs; asserts
check each chain against the unrounded calculation.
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

BOOK_OUT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, GOLDD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

val = Values("ch25_03")


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n):
    return float(val.add(key, sig(x, n)))


def addf(key, x, d):
    return float(val.add(key, f"{x:.{d}f}"))


def book_val(name, key):
    """A value printed by an earlier chapter (book/compute/out/<name>.tex)."""
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\\opchemsetval\{(.+?)\}\{(.*)\}\s*$", line)
            if m and m.group(1) == key:
                return m.group(2)
    raise KeyError(key)


WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine", 12: "twelve"}

# ---------------------------------------------------------------------------------------------
# Constants (exact or CODATA), and the four-figure forms the text prints
# ---------------------------------------------------------------------------------------------
H, KB, C, NA, MU = const("h"), const("k_B"), const("c"), const("N_A"), const("m_u")
ME, A0 = const("m_e"), const("a_0")
C_CM = C * 100.0
C2 = H * C_CM / KB                                   # hc/k_B in cm K (1.438777)
P_STD = DATA["standards"]["p_standard"]["value"]     # Pa
ATM = DATA["standards"]["atm"]["value"]              # Pa
ZERO_C = DATA["standards"]["T_celsius_zero"]["value"]

h4 = add_sci("s253-h", H, 4)                         # 6.626e-34 J s
kb4 = add_sci("s253-kb", KB, 4)                      # 1.381e-23 J K-1
na4 = add_sci("s253-na", NA, 4)                      # 6.022e23 mol-1
c2_4 = addv("s253-c2", C2, 4)                        # 1.439 cm K
val.add("s253-pstd", sig(P_STD / 1e5, 1))            # 1 bar
val.add("s253-atm-kpa", f"{ATM / 1000:.3f}")         # 101.325 kPa
val.add("s253-atm", "1")                              # 1 atm, the pressure of a normal boiling point


def lam(m_kg, T, h=H, kb=KB):
    """Thermal wavelength h/(2 pi m k_B T)^(1/2), m."""
    return h / math.sqrt(2 * math.pi * m_kg * kb * T)


# ---------------------------------------------------------------------------------------------
# Boiling points (1 atm), as Section 4.2 prints them
# ---------------------------------------------------------------------------------------------
def tb(sp):
    r = [x for x in species(sp, "saturation_enthalpies") if abs(x["p"] - ATM / 1e5) < 1e-6][0]
    return r


TB = {sp: tb(sp)["T"] for sp in ("He", "H2", "N2")}
for sp, key in (("He", "he"), ("H2", "h2"), ("N2", "n2")):
    s = f"{TB[sp]:.2f}"
    assert s == book_val("ch04_02", f"s42-tr-{key}-Tb"), (sp, s)
    val.add(f"s253-tb-{key}", s)
DVAPH_H2 = (tb("H2")["h_vapor"] - tb("H2")["h_liquid"]) * 1000.0      # J mol-1
s = sig(DVAPH_H2 / 1000.0, 3)
assert s == book_val("ch04_02", "s42-tr-h2-dH"), s                   # 0.905 kJ mol-1
val.add("s253-dvaph-h2", s)

# ---------------------------------------------------------------------------------------------
# Rotational constants, Theta_R (B_e, rigid rotor)
# ---------------------------------------------------------------------------------------------
HH = {m: species(m, "diatomic_constants_X_huber_herzberg") for m in ("N2", "O2", "CO", "HCl", "H2", "D2")}
BE = {}
for m, d in HH.items():
    if "B_e" in d:
        BE[m] = d["B_e"]
    else:                                            # O2: B_bracketed = B_0 (registry note)
        BE[m] = d["B_bracketed"] + d["alpha_e"] / 2
# Hydrogen (H2 only) is the chapter's stated exception (orchestrator, 2026-11-15, after the 25.4
# writer): all hydrogen levels use the ground-state constant B_0 = B_e - alpha_e/2, the only choice
# that reproduces the tabulated values; every other molecule (D2 included) keeps B_e.
BE["H2"] = HH["H2"]["B_e"] - HH["H2"]["alpha_e"] / 2
val.add("s253-h2-b0", sig(BE["H2"], 4))              # 59.32 cm-1
THETA = {m: C2 * b for m, b in BE.items()}           # K
# check the O2 route against r_e and the 16O mass (registry note: B_e = 1.44563 cm-1)
mO = DATA["nuclides"]["O-16"]["relative_atomic_mass"]["value"] * MU
I_O2 = (mO / 2) * (HH["O2"]["r_e"] * 1e-10) ** 2
assert abs(H / (8 * math.pi ** 2 * C_CM * I_O2) - BE["O2"]) < 2e-4

SPIN = {n: DATA["nuclides"][n]["spin_parity_nubase2020"]["value"]["I_numeric"] for n in ("H-1", "H-2", "N-14")}


def spin_weights(I):
    """(weight of even J, weight of odd J) for a homonuclear diatomic in a 1Sigma_g+ state."""
    n = round((2 * I + 1) ** 2)
    sym, anti = round((2 * I + 1) * (I + 1)), round((2 * I + 1) * I)
    boson = abs(I - round(I)) < 1e-9
    return (sym, anti) if boson else (anti, sym), n, sym, anti


def qsum(theta_over_T, jmax=400, weights=(1, 1)):
    J = np.arange(jmax + 1)
    w = np.where(J % 2 == 0, weights[0], weights[1])
    return float(np.sum(w * (2 * J + 1) * np.exp(-J * (J + 1) * theta_over_T)))


# ---------------------------------------------------------------------------------------------
# Translation: the one-dimensional step for N2 in a cube of one liter
# ---------------------------------------------------------------------------------------------
T_ROOM = 298.0                                        # K, chosen ("room temperature"), as 22.2
val.add("s253-T", "298")
M_N2 = species("N2", "molar_mass") / 1000.0           # kg mol-1
m_n2 = M_N2 / NA
L_BOX = 0.1                                           # m, a cube of 1 L
a_step = H ** 2 / (8 * m_n2 * L_BOX ** 2 * KB * T_ROOM)
add_sci("s253-astep", a_step, 2)                      # about 3e-20
add_sci("s253-nhalf", math.sqrt(math.log(2) / a_step), 1)   # n at which the Boltzmann factor is 1/2
add_sci("s253-zero", 3 * a_step, 1)                   # e^(3a) - 1: shifting the zero to the lowest level
# counts of proper rotations (Section 21.1's point groups), printed in words
val.add("s253-ch4-c3axes", "four")
val.add("s253-ch4-c2", "three")
val.add("s253-xp-hi-pct", "25")

# ---------------------------------------------------------------------------------------------
# Worked example: N2 in room air (298 K, 1 bar, dry-air mole fraction), one liter
# ---------------------------------------------------------------------------------------------
x_n2 = [r["x"] for r in DATA["materials"]["dry_air"]["composition"]["value"] if r["species"] == "N2"][0]
ex_M = addv("s253-ex-M", M_N2 * 1000, 4)                       # 28.01 g mol-1
ex_m = add_sci("s253-ex-m", ex_M / 1000 / na4, 4)              # 4.651e-26 kg
ex_den = add_sci("s253-ex-den", math.sqrt(2 * math.pi * ex_m * kb4 * T_ROOM), 4)   # kg m s-1
ex_lam = addv("s253-ex-lam", h4 / ex_den * 1e12, 3)            # 19.1 pm
assert abs(ex_lam - lam(m_n2, T_ROOM) * 1e12) < 0.06
ex_lam3 = add_sci("s253-ex-lam3", (ex_lam * 1e-12) ** 3, 3)    # 6.97e-33 m3
ex_qt = add_sci("s253-ex-qt", 1e-3 / ex_lam3, 3)               # 1.43e29
ex_x = addv("s253-ex-x", x_n2, 3)                              # 0.781
ex_kT = add_sci("s253-ex-kt", kb4 * T_ROOM, 4)                 # 4.115e-21 J
ex_N = add_sci("s253-ex-N", ex_x * P_STD * 1e-3 / ex_kT, 3)    # 1.90e22
ex_qtn = add_sci("s253-ex-qtn", ex_qt / ex_N, 2)               # 7.5e6
# exact chain check
qtn_true = (1e-3 / lam(m_n2, T_ROOM) ** 3) / (x_n2 * P_STD * 1e-3 / (KB * T_ROOM))
assert abs(ex_qtn / qtn_true - 1) < 0.02, (ex_qtn, qtn_true)
ex_l1 = add_sci("s253-ex-l1", L_BOX / (ex_lam * 1e-12), 2)     # L/Lambda, 5.2e9 states per direction
re_n2 = addv("s253-n2-re", HH["N2"]["r_e"] * 100, 4)           # bond length, pm (109.8)
assert dict(val.items)["s253-n2-re"] == book_val("ch19_03", "s193-re-n2"), "N2 bond as 19.3 prints it"
addv("s253-n2-lamre", re_n2 / ex_lam, 2)                       # bond length / Lambda (5.7)
val.add("s253-ex-L", sig(L_BOX * 100, 2))                      # 10 cm
ex_be = addv("s253-ex-be", BE["N2"], 4)                        # 1.998 cm-1
ex_th = addv("s253-ex-th", c2_4 * ex_be, 4)                    # 2.875 K
ex_qr = addv("s253-ex-qr", T_ROOM / (2 * ex_th), 3)            # 51.8
assert abs(ex_qr - T_ROOM / (2 * THETA["N2"])) < 0.1
# the root of T/Theta_R per rotational coordinate
addv("s253-ex-rootq", math.sqrt(T_ROOM / THETA["N2"]), 2)      # about 10
# populations of N2 levels at 298 K with 22.4's spin weights (even 6, odd 3 of 9 spin states)
(wE, wO), nN, symN, antiN = spin_weights(SPIN["N-14"])
assert (wE, wO, nN) == (6, 3, 9)
J = np.arange(0, 120)
popN = np.where(J % 2 == 0, wE, wO) * (2 * J + 1) * np.exp(-J * (J + 1) * THETA["N2"] / T_ROOM)
fracN = popN / popN.sum()
jpk = int(np.argmax(fracN))
val.add("s253-ex-jpk", str(jpk))                               # 6
addv("s253-ex-fpk", 100 * fracN[jpk], 2)                       # 11 percent
cum = np.cumsum(fracN)
CUT = 90                                                      # percent, chosen for "most molecules"
val.add("s253-ex-cut", str(CUT))
j90 = int(np.argmax(cum >= CUT / 100))
val.add("s253-ex-j90", str(j90))                               # 15
val.add("s253-ex-nlev", str(j90 + 1))                          # levels J = 0 ... j90
# weights relative to the average: even levels 2/3, odd 1/3 of the spin states
val.add("s253-wn2-even", f"{wE}/{nN}".replace("6/9", "2/3"))
val.add("s253-wn2-odd", f"{wO}/{nN}".replace("3/9", "1/3"))
# check: w_J (2J+1) e^... / q_R with q_R = T/(2 Theta_R) reproduces the share of the most populated level
approx = (2 / 3 if jpk % 2 == 0 else 1 / 3) * (2 * jpk + 1) * math.exp(-jpk * (jpk + 1) * THETA["N2"] / T_ROOM) / (
    T_ROOM / (2 * THETA["N2"]))
assert abs(approx - fracN[jpk]) < 0.002

# Your turn: HF at 298 K and 1 bar (not in Table 1; editor, 2026-11-15)
HF_C = species("HF", "diatomic_constants_X_huber_herzberg")
M_HF = (DATA["nuclides"]["H-1"]["relative_atomic_mass"]["value"]
        + DATA["nuclides"]["F-19"]["relative_atomic_mass"]["value"]) / 1000.0
yt_M = addv("s253-yt-M", M_HF * 1000, 4)                       # 20.01 g mol-1
yt_m = yt_M / 1000 / na4
yt_lam = addv("s253-yt-lam", lam(yt_m, T_ROOM, h4, kb4) * 1e12, 3)
yt_qtn = add_sci("s253-yt-qtn", kb4 * T_ROOM / (P_STD * (yt_lam * 1e-12) ** 3), 2)
yt_be = addv("s253-yt-be", HF_C["B_e"], 4)                     # 20.96 cm-1
yt_th = addv("s253-yt-th", c2_4 * yt_be, 4)                    # K
val.add("s253-yt-sig", "1")                                    # heteronuclear, C_inf_v
yt_qr = addv("s253-yt-qr", T_ROOM / yt_th, 3)
# version 2 (PC-401): q_T of one HF molecule in one liter, which the Your turn asks for; from the
# unrounded thermal wavelength (D24)
add_sci("s253-yt-qt", 1e-3 / lam(M_HF / NA, T_ROOM) ** 3, 2)      # 8.7e28, two figures like q_T/N

# ---------------------------------------------------------------------------------------------
# Lead and Quick example: helium at its normal boiling point; hydrogen; nitrogen at its own
# ---------------------------------------------------------------------------------------------
qk_T = float(val.items[[k for k, _ in val.items].index("s253-tb-he")][1])   # 4.22 K, as printed
qk_M = species("He", "molar_mass") / 1000.0
qk_m = add_sci("s253-qk-m", qk_M / NA, 4)                      # 6.647e-27 kg
# version 2 (D24): Lambda printed with a guard digit (424.8 pm), so that its printed cube, now from
# the unrounded Lambda, follows from it
qk_lam_full = lam(qk_M / NA, qk_T)
qk_lam = addv("s253-qk-lam", qk_lam_full * 1e12, 4)                 # pm
val.add("s253-qk-lam-3f", sig(qk_lam_full * 1e12, 3))               # 425 pm, three figures for prose
qk_lam3 = add_sci("s253-qk-lam3", qk_lam_full ** 3, 3)
assert sci((qk_lam * 1e-12) ** 3, 3) == sci(qk_lam_full ** 3, 3)
qk_v = add_sci("s253-qk-v", kb4 * qk_T / ATM, 3)              # k_B T / p, m3 per atom
qk_ratio = addv("s253-qk-ratio", qk_v / qk_lam3, 2)            # about 7.5
true_he = KB * TB["He"] / (ATM * lam(species("He", "molar_mass") / 1000 / NA, TB["He"]) ** 3)
assert abs(qk_ratio / true_he - 1) < 0.02, (qk_ratio, true_he)


def per_molecule(sp, T, p):
    m = species(sp, "molar_mass") / 1000.0 / NA
    return KB * T / (p * lam(m, T) ** 3), lam(m, T)


h2_ratio, h2_lam = per_molecule("H2", TB["H2"], ATM)
addv("s253-h2-lam", h2_lam * 1e12, 3)
addv("s253-h2-ratio", h2_ratio, 2)                             # about 140
n2b_ratio, n2b_lam = per_molecule("N2", TB["N2"], ATM)
add_sci("s253-n2b-ratio", n2b_ratio, 2)                        # about 2e5
he_ratio, he_lam = per_molecule("He", TB["He"], ATM)
# the factor between nitrogen and helium at their boiling points splits into the volume per
# molecule (T_b ratio at one pressure) and the cube of the thermal wavelengths
fac_vol = TB["N2"] / TB["He"]
fac_lam = (he_lam / n2b_lam) ** 3
assert abs(fac_vol * fac_lam - n2b_ratio / he_ratio) / (n2b_ratio / he_ratio) < 1e-9
tv = addv("s253-tr-vol", fac_vol, 2)                           # 18
tl = addv("s253-tr-lam", fac_lam, 2)                           # about 1500
# the two factors multiply to the ratio of the printed states per molecule (2.0e5 / 7.5)
n2b_pr = float(dict(val.items)["s253-n2b-ratio-m"]) * 10 ** int(dict(val.items)["s253-n2b-ratio-e"])
tr_ratio = add_sci("s253-tr-ratio", n2b_pr / qk_ratio, 2)      # 2.7e4
assert sci(tv * tl, 2) == sci(tr_ratio, 2), (tv * tl, tr_ratio)
# lead: one liter of room air, rounded from the worked example
add_sci("s253-lead-qt", ex_qt, 1)                              # 1e29
add_sci("s253-lead-qtn", ex_qtn, 1)                            # 8e6

# ---------------------------------------------------------------------------------------------
# Rotation: Figure 1 (q_R exact sum and T/Theta_R against T/Theta_R, heteronuclear rigid rotor)
# ---------------------------------------------------------------------------------------------
tr = np.linspace(0.02, 10, 500)
q_exact = np.array([qsum(1 / t) for t in tr])
F1_T = {}
for t, key in ((5, "s253-f1-r5"), (10, "s253-f1-r10")):
    val.add(key.replace("-r", "-t"), str(t))                   # the reduced temperature itself
    F1_T[t] = (sig(qsum(1 / t), 3), addv(key, 100 * (1 - t / qsum(1 / t)), 2))  # integral percent low
F1_OFF = sig(qsum(1 / 10) - 10, 1)                             # the sum lies above by about 0.3
addv("s253-f1-low", qsum(1 / 0.5), 3)                          # q_R at T = Theta_R/2, close to 1
val.add("s253-f1-half", "0.5")
# where N2 and HCl lie at 298 K on the reduced axis
addv("s253-f1-n2", T_ROOM / THETA["N2"], 3)                    # 104
addv("s253-f1-hcl", T_ROOM / THETA["HCl"], 2)                  # 20

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.direction": "in", "ytick.direction": "in",
})
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ax.plot(tr, q_exact, color=GARNET, lw=1.5, ls="-")
ax.plot(tr, tr, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.axhline(1, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.set_xlim(0, 10)
ax.set_ylim(0, 11)
ax.set_xlabel("Reduced temperature, $T$/Θ$_\\mathrm{R}$")
ax.set_ylabel("Rotational partition function, $q_\\mathrm{R}$")
ax.text(3.6, 4.9, "sum over levels", color=GARNET, fontsize=7.5, ha="right", va="bottom")
ax.text(6.2, 5.0, "$T$/Θ$_\\mathrm{R}$ (integral)", color=BLUE, fontsize=7.5, ha="left", va="top")
ax.text(9.9, 1.25, "$q_\\mathrm{R}$ = 1", color=SLATEB, fontsize=7.5, ha="right", va="bottom")
ax.tick_params(top=True, right=True, length=3, width=0.6)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_03_qr." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_03_qr.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Reduced temperature, T/ΘR", "qR, sum over levels", "qR, integral T/ΘR"])
    for t in np.arange(0.25, 10.01, 0.25):
        w.writerow([f"{t:.2f}", f"{qsum(1 / t):.4f}", f"{t:.4f}"])
val.add("s253-f1-alt", "Graph of the rotational partition function against T/ΘR: the sum over levels "
        "starts at 1 and runs just above the straight line T/ΘR.")
assert len(dict(val.items)["s253-f1-alt"]) <= 150
F1_LONG = (
    "The horizontal axis is the reduced temperature T/ΘR from 0 to 10; the vertical axis is the "
    "rotational partition function from 0 to 11. The solid curve, the sum over the levels of a "
    "heteronuclear rigid rotor, starts at 1 at low temperature, where only the lowest level is "
    "populated, and bends upward into a nearly straight line. The dashed line is the integral T/ΘR, "
    f"which starts at zero. At higher reduced temperature, the two run parallel, the sum higher by about "
    f"{F1_OFF}: at T/ΘR = 5 the sum is {F1_T[5][0]} and the integral {sig(F1_T[5][1], 2)} percent below "
    f"it, and at T/ΘR = 10 the sum is {F1_T[10][0]} and the integral {sig(F1_T[10][1], 2)} percent below "
    "it. A dotted line marks qR = 1.")
assert 50 <= len(F1_LONG.split()) <= 150, len(F1_LONG.split())
val.add("s253-f1-long", F1_LONG)

# ---------------------------------------------------------------------------------------------
# Table: Theta_R, sigma, q_R at 298 K
# ---------------------------------------------------------------------------------------------
# point groups and their proper rotations (Section 21.1): identity, then the rotations
PROPER = {"Dinfh": 2, "Cinfv": 1, "C2v": 1 + 1, "C3v": 1 + 2, "Td": 1 + 8 + 3, "D6h": 1 + 2 + 2 + 1 + 3 + 3}
assert PROPER["Td"] == 1 + 2 * 4 + 3                 # E, C3 and C3^2 about four axes, three C2 ("four", "three")
SIG = {"H2": "Dinfh", "N2": "Dinfh", "O2": "Dinfh", "CO": "Cinfv", "HCl": "Cinfv",
       "NH3": "C3v", "CH4": "Td", "H2O": "C2v", "CO2": "Dinfh", "C6H6": "D6h"}
for m in ("H2", "N2", "O2", "CO", "HCl"):
    k = m.lower()
    th = addv(f"s253-tab-{k}-th", THETA[m], 4)                  # four figures for the whole column
    sg = PROPER[SIG[m]]
    val.add(f"s253-tab-{k}-sig", str(sg))
    addv(f"s253-tab-{k}-qr", T_ROOM / (sg * th), 3)
# nonlinear: q_R = (pi^(1/2)/sigma) (k_B T/hc)^(3/2) / (A B C)^(1/2)
kT_wn = T_ROOM / C2
NH3J = species("NH3", "rotational_constants_jpl")
ABC = {
    "NH3": (NH3J["B"] * 1e6 / C_CM, NH3J["B"] * 1e6 / C_CM, NH3J["C"] * 1e6 / C_CM),
    "CH4": tuple(species("CH4", "rotational_constants_cccbdb")[x] for x in "ABC"),
    "H2O": tuple(species("H2O", "rotational_constants_cccbdb")[x] for x in "ABC"),
}
# 22.2 printed ammonia's and methane's constants; ours must agree (we do not reprint them)
assert sig(ABC["NH3"][1], 4) == book_val("ch22_02", "s222-nh3-b")
assert sig(ABC["NH3"][2], 4) == book_val("ch22_02", "s222-nh3-c")
assert sig(ABC["CH4"][0], 4) == book_val("ch22_02", "s222-ch4-b")


def q_nonlin(m, T):
    A, B, Cc = ABC[m]
    return math.sqrt(math.pi) / PROPER[SIG[m]] * (T / C2) ** 1.5 / math.sqrt(A * B * Cc)


for m in ("NH3", "CH4"):
    k = m.lower()
    val.add(f"s253-tab-{k}-sig", str(PROPER[SIG[m]]))
    addv(f"s253-tab-{k}-qr", q_nonlin(m, T_ROOM), 3)
# hydrogen: the high-temperature form against the spin-weighted sum, divided by the four spin states
(wEh, wOh), nH, symH, antiH = spin_weights(SPIN["H-1"])
assert (wEh, wOh, nH) == (1, 3, 4)
val.add("s253-w-para", str(wEh))                               # spin weight of even J (para)
val.add("s253-w-ortho", str(wOh))                              # spin weight of odd J (ortho)
q_h2_eff = qsum(THETA["H2"] / T_ROOM, 60, (wEh, wOh)) / nH
addv("s253-h2-qrex", q_h2_eff, 3)                              # 1.92
addv("s253-h2-tt", T_ROOM / THETA["H2"], 2)                    # 3.5
addv("s253-h2-b0pct", 100 * (HH["H2"]["B_e"] - BE["H2"]) / HH["H2"]["B_e"], 2)   # B_0 below B_e, percent
h2_hi = T_ROOM / (2 * float(dict(val.items)["s253-tab-h2-th"]))
addv("s253-h2-pct", 100 * (q_h2_eff / h2_hi - 1), 2)           # about 10 percent
# largest q_R in the table, for the caption
qr_max = max(float(dict(val.items)[f"s253-tab-{k}-qr"]) for k in ("n2", "o2", "co", "hcl", "nh3", "ch4"))
val.add("s253-tab-qrmax", sig(qr_max, 3))

# ---------------------------------------------------------------------------------------------
# Hydrogen: equilibrium para fraction (Figure 2) and the In practice
# ---------------------------------------------------------------------------------------------
def x_para(T, theta=THETA["H2"], w=(wEh, wOh)):
    qp = qsum(theta / T, 60, (w[0], 0))
    qo = qsum(theta / T, 60, (0, w[1]))
    return qp / (qp + qo)


val.add("s253-h2-th", sig(THETA["H2"], 4))                     # 85.35 K, as in the table
assert sig(THETA["H2"], 4) == dict(val.items)["s253-tab-h2-th"]
xp_hi = wEh / (wEh + wOh)
val.add("s253-xp-hi", sig(xp_hi, 2))                           # 0.25
assert sig(100 * xp_hi, 2) == dict(val.items)["s253-xp-hi-pct"]
val.add("s253-xo-hi", sig(1 - xp_hi, 2))                       # 0.75
val.add("s253-ratio-hi", f"{wOh}:{wEh}")                       # 3:1 ortho:para
addv("s253-xp-tb", 100 * x_para(TB["H2"]), 3)                  # 99.8 percent at 20.37 K
addv("s253-xp-n2", 100 * x_para(TB["N2"]), 2)                  # percent at 77.35 K (figure marker)
WSB = species("H2", "ortho_para_equilibrium_wsb1948")
dev = max(abs(100 * x_para(r["T"]) - r["para_H2"]) for r in WSB)
dev_s = sig(dev, 1)                                            # 0.105 -> "about 0.1" in the text
val.add("s253-f2-dev", dev_s)                                  # largest gap, percentage points
xo_room = 1 - x_para(T_ROOM)
ip_xo = addv("s253-ip-xo", xo_room, 3)                         # 0.749
ip_step_wn = addv("s253-ip-step-wn", 2 * BE["H2"], 4)          # 118.6 cm-1, E(J=1) - E(J=0) rigid rotor
ip_step = addv("s253-ip-step", ip_step_wn * 100 * H * C * NA / 1000, 4)   # kJ mol-1, 1.419
ip_heat = addv("s253-ip-heat", ip_xo * ip_step, 3)             # 1.06 kJ mol-1
ip_ratio = addv("s253-ip-ratio", ip_heat / float(dict(val.items)["s253-dvaph-h2"]), 3)  # 1.17
CONV = species("H2", "ortho_para_conversion_liquid_wsb1948")
k1 = CONV["k1_liquid"]
val.add("s253-ip-k1", str(k1))                                 # 0.0114 per hour
ip_rate = addv("s253-ip-rate", 100 * k1 * ip_xo ** 2, 2)       # percent of molecules per hour
ip_boil = addv("s253-ip-boil", ip_rate * ip_step / float(dict(val.items)["s253-dvaph-h2"]), 2)  # percent/h
# percent more than Delta_vap H, from the printed 1.06 and 0.905 (17)
val.add("s253-ip-ratio-pct", sig(100 * (ip_heat / float(dict(val.items)["s253-dvaph-h2"]) - 1), 2))

Tg = np.concatenate([np.linspace(8, 60, 200), np.linspace(60.5, 400, 400)])
xg = np.array([x_para(t) for t in Tg])
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ax.plot(Tg, 100 * xg, color=GARNET, lw=1.5)
ax.axhline(100 * xp_hi, color=BLUE, lw=1.2, ls=(0, (5, 2)))
PLOT_WSB = [r for r in WSB if r["T"] <= 400 and abs(r["T"] - 298.16) > 0.01]   # 298.16 K would overlap 300 K
ax.plot([r["T"] for r in PLOT_WSB], [r["para_H2"] for r in PLOT_WSB], ls="none",
        marker="o", ms=3.2, mfc="white", mec=SLATE, mew=0.7)
for t, lbl, y in ((TB["H2"], "hydrogen boils", 15), (TB["N2"], "nitrogen boils", 80)):
    ax.axvline(t, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
    ax.text(t + 6, y, lbl, color=SLATE, fontsize=7.5, ha="left", va="center")
ax.text(395, 100 * xp_hi + 3, "high-temperature limit", color=BLUE, fontsize=7.5, ha="right", va="bottom")
ax.set_xlim(0, 400)
ax.set_ylim(0, 105)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Equilibrium para-hydrogen/%")
ax.tick_params(top=True, right=True, length=3, width=0.6)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_03_para." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_03_para.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature, T/K", "Para-hydrogen at equilibrium, computed (%)",
                "Para-hydrogen at equilibrium, tabulated (%)"])
    rows = {round(r["T"], 2): r["para_H2"] for r in WSB}
    for t in sorted(set([10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100, 120, 150, 200, 250, 300, 350, 400]
                        + [r["T"] for r in WSB if r["T"] <= 400])):
        w.writerow([f"{t:g}", f"{100 * x_para(t):.2f}", f"{rows[round(t, 2)]:g}" if round(t, 2) in rows else ""])
def t_cross(f, lo, hi):
    """Temperature where f(T) changes sign, by bisection."""
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


T99 = sig(t_cross(lambda t: x_para(t) - 0.99, 8, 100), 2)              # above 99 percent below this
T26 = sig(t_cross(lambda t: x_para(t) - (xp_hi + 0.01), 60, 400), 2)   # within 1 point of the limit above this
val.add("s253-f2-alt", f"Graph of equilibrium percent para-hydrogen against temperature: above 99 percent "
        f"below {T99} K, within 1 point of the 25 percent limit above {T26} K.")
assert len(dict(val.items)["s253-f2-alt"]) <= 150, len(dict(val.items)["s253-f2-alt"])
F2_LONG = (
    "The horizontal axis is the temperature from 0 to 400 K; the vertical axis is the percentage of "
    "hydrogen molecules in the para form at equilibrium, from 0 to 105. The solid curve, computed from "
    f"the rigid-rotor levels, stays above 99 percent up to {T99} K, is {sig(100 * x_para(TB['H2']), 3)} "
    f"percent at the boiling point of hydrogen, {TB['H2']:.2f} K, falls steeply through "
    f"{sig(100 * x_para(TB['N2']), 2)} percent at the boiling point of nitrogen, {TB['N2']:.2f} K, and "
    f"comes within 1 percentage point of the dashed horizontal line at {sig(100 * xp_hi, 2)} percent, the "
    f"high-temperature limit, above {T26} K. Open circles, the tabulated values computed from the measured "
    f"levels, lie on the curve within about {dev_s} percentage point. Dotted vertical lines mark the two "
    "boiling points.")
assert 50 <= len(F2_LONG.split()) <= 150, len(F2_LONG.split())
val.add("s253-f2-long", F2_LONG)

# ---------------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------------
def P_lambda():
    """Thermal wavelengths at body temperature: electron, helium atom, lysozyme."""
    Tb = DATA["materials"]["human_body"]["temperature_normal"]["value"] + ZERO_C
    T = float(f"{Tb:.0f}")                                      # 37 degC -> 310 K (decimals of the input)
    val.add("s253-p1-Tc", f"{DATA['materials']['human_body']['temperature_normal']['value']:.0f}")
    val.add("s253-p1-T", f"{T:.0f}")
    M_lys = species("lysozyme", "molar_mass")
    # version 2: printed through siunitx (\SI), which groups the digits; a comma typed in math
    # mode would add a space after it
    val.add("s253-p1-Mlys", f"{M_lys:.1f}")
    m_e = add_sci("s253-p1-me", ME, 4)
    m_he = add_sci("s253-p1-mhe", species("He", "molar_mass") / 1000 / NA, 4)
    m_l = add_sci("s253-p1-mlys", M_lys / 1000 / NA, 4)
    # version 2 (D24): the ratios below come from the unrounded wavelengths; the electron's is
    # printed with a guard digit (4.23 nm), so that its ratio to a0 follows from it
    addv("s253-p1-le", lam(ME, T) * 1e9, 3)                         # nm
    addv("s253-p1-lhe", lam(species("He", "molar_mass") / 1000 / NA, T) * 1e12, 2)   # pm
    addv("s253-p1-llys", lam(M_lys / 1000 / NA, T) * 1e12, 2)       # pm
    le = lam(ME, T) * 1e9
    lh = lam(species("He", "molar_mass") / 1000 / NA, T) * 1e12
    ll = lam(M_lys / 1000 / NA, T) * 1e12
    a0 = addv("s253-p1-a0", A0 * 1e12, 4)                           # pm, 52.92
    assert dict(val.items)["s253-p1-a0"] == book_val("ch14_04", "s144-a0-pm"), "Bohr radius as 14.4 prints it"
    ec = DATA["materials"]["escherichia_coli"]["cell_length_bionumbers"]["value"]
    val.add("s253-p1-ec-lo", f"{ec[0]:.2f}")
    val.add("s253-p1-ec-hi", f"{ec[1]:.2f}")
    addv("s253-p1-r-e", le * 1000 / (A0 * 1e12), 2)                 # electron Lambda / a0
    addv("s253-p1-r-he", lh / (A0 * 1e12), 2)
    add_sci("s253-p1-r-cell", ll * 1e-12 / (ec[0] * 1e-6), 2)       # lysozyme Lambda / cell length


def P_bulb():
    """Argon in a lamp: chosen fill (0.80 bar at 293 K) and a hot gas at 600 K, same density."""
    p, T1, T2 = 0.80e5, 293.0, 600.0
    val.add("s253-p2-p", "0.80")
    val.add("s253-p2-T1", "293")
    val.add("s253-p2-T2", "600")
    M = species("Ar", "molar_mass")
    val.add("s253-p2-M", sig(M, 4))                                  # 39.95
    m = add_sci("s253-p2-m", M / 1000 / na4, 4)
    l1 = addv("s253-p2-l1", lam(m, T1, h4, kb4) * 1e12, 3)          # pm
    r1 = add_sci("s253-p2-r1", kb4 * T1 / (p * (l1 * 1e-12) ** 3), 2)
    fac = addv("s253-p2-fac", (T2 / T1) ** 1.5, 3)
    add_sci("s253-p2-r2", r1 * fac, 2)


def P_level():
    """Share of N2 molecules in J = 10 at 298 K, spin weight of an even level 2/3."""
    Jn = 10
    val.add("s253-p4-J", str(Jn))
    val.add("s253-p4-deg", str(2 * Jn + 1))
    val.add("s253-p4-jj", str(Jn * (Jn + 1)))
    ex = addv("s253-p4-exp", Jn * (Jn + 1) * ex_th / T_ROOM, 3)
    bf = addv("s253-p4-bf", math.exp(-ex), 3)
    f = addv("s253-p4-f", (2 / 3) * (2 * Jn + 1) * bf / ex_qr, 2)
    exact = fracN[Jn]
    assert abs(f - exact) < 0.003, (f, exact)


def P_water():
    """q_R of water vapor at 298 K from the CCCBDB constants."""
    A, B, Cc = ABC["H2O"]
    for k, v in zip("abc", (A, B, Cc)):
        val.add(f"s253-p5-{k}", f"{v:.3f}")                          # as stored (CCCBDB)
    kt = addv("s253-p5-kt", kT_wn, 4)                                # cm-1, 207.1
    kt15 = addv("s253-p5-kt15", kt ** 1.5, 4)
    prod = addv("s253-p5-abc", A * B * Cc, 4)
    root = addv("s253-p5-root", math.sqrt(prod), 4)
    sg = PROPER[SIG["H2O"]]
    val.add("s253-p5-sig", str(sg))
    q = addv("s253-p5-q", math.sqrt(math.pi) / sg * kt15 / root, 3)
    assert abs(q - q_nonlin("H2O", T_ROOM)) < 0.2


def P_ortho40():
    """Equilibrium ortho fraction in a liquefier stage at 40 K (chosen; not marked in Figure 2 or 25.4)."""
    T = 40.0
    val.add("s253-p6-T", "40")
    # version 2 (D24): the unrounded Theta_R and x (the printed values do not change)
    xx = THETA["H2"] / T
    addv("s253-p6-x", xx, 4)                                       # 2.134
    terms = {Jn: (2 * Jn + 1) * math.exp(-Jn * (Jn + 1) * xx) for Jn in range(0, 4)}
    val.add("s253-p6-t0", sig(terms[0], 3))
    val.add("s253-p6-t1", sig(terms[1], 3))
    t2 = add_sci("s253-p6-t2", terms[2], 2)
    assert t2 < 1e-4 and terms[3] < 1e-8                           # J >= 2 negligible at three figures
    qp = float(sig(terms[0], 3))
    qo = 3 * float(sig(terms[1], 3))
    val.add("s253-p6-qp", sig(qp, 3))
    val.add("s253-p6-qo", sig(qo, 3))
    xo = addv("s253-p6-xo", qo / (qp + qo), 3)
    xo_warm = float(dict(val.items)["s253-ip-xo"])
    addv("s253-p6-share", (xo_warm - xo) / xo_warm, 2)              # share of the ortho converted
    assert abs(xo - (1 - x_para(T))) < 0.003, (xo, 1 - x_para(T))


def C_deuterium():
    """D2: spin weights from I = 1, high-temperature ortho:para, Theta_R, cold limit."""
    I = SPIN["H-2"]
    (we, wo), n, sym, anti = spin_weights(I)
    assert (we, wo, n) == (6, 3, 9)
    val.add("s253-c2-I", f"{I:.0f}")
    val.add("s253-c2-n", str(n))
    val.add("s253-c2-sym", str(sym))
    val.add("s253-c2-anti", str(anti))
    val.add("s253-c2-states", str(int(2 * I + 1)))
    val.add("s253-c2-ratio", f"{we}:{wo}".replace("6:3", "2:1"))
    val.add("s253-c2-h2ratio", f"{wOh}:{wEh}")
    be = addv("s253-c2-be", BE["D2"], 4)
    th = addv("s253-c2-th", c2_4 * be, 3)                            # 43.8 K
    assert abs(th - THETA["D2"]) < 0.1
    # ortho-D2 = even J with weight 6, para-D2 = odd J with weight 3; equilibrium at 20.37 K
    T = float(dict(val.items)["s253-tb-h2"])
    x = addv("s253-c2-x", th / T, 3)                                 # Theta_R/T
    t1 = addv("s253-c2-t1", 3 * math.exp(-2 * x), 3)                 # (2J+1) e^... for J = 1
    t2 = add_sci("s253-c2-t2", 5 * math.exp(-6 * x), 2)              # J = 2, negligible
    assert t2 < 1e-4
    qe = addv("s253-c2-qe", we * 1.0, 3)                             # 6 x (1 + negligible)
    qo = addv("s253-c2-qo", wo * t1, 3)
    xo = addv("s253-c2-ortho-tb", 100 * qe / (qe + qo), 3)
    qe_x = qsum(THETA["D2"] / TB["H2"], 60, (we, 0))
    qo_x = qsum(THETA["D2"] / TB["H2"], 60, (0, wo))
    assert abs(xo - 100 * qe_x / (qe_x + qo_x)) < 0.1


def P_sigma():
    """Symmetry numbers from the point groups (proper rotations, identity included)."""
    # molecules the text does not treat (editor, 2026-11-15): BF3, ethene, trans-ClHC=CHCl, benzene
    PROPER.update({"D3h": 1 + 2 + 3, "D2h": 1 + 3, "C2h": 1 + 1})
    SIG.update({"BF3": "D3h", "C2H4": "D2h", "DCE": "C2h"})
    for m in ("BF3", "C2H4", "DCE", "C6H6"):
        val.add(f"s253-p3-{m.lower()}", str(PROPER[SIG[m]]))
    assert PROPER["D6h"] == 1 + 2 + 2 + 1 + 6                        # E, C6 (2), C3 (2), C2, six in-plane C2
    val.add("s253-p3-bz-c2", "six")
    val.add("s253-p3-bf3-c2", "three")                               # BF3: E, C3, C3^2, three C2
    val.add("s253-p3-c2h4-c2", "three")                              # ethene: E and three perpendicular C2


for fn in (P_lambda, P_bulb, P_level, P_water, P_ortho40, C_deuterium, P_sigma):
    fn()

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()

print("Lambda N2 298 K %.3f pm; qT(1 L) %.3e; qT/N %.3e; Theta_R N2 %.4f K; qR %.2f" %
      (lam(m_n2, T_ROOM) * 1e12, 1e-3 / lam(m_n2, T_ROOM) ** 3, qtn_true, THETA["N2"], T_ROOM / (2 * THETA["N2"])))
print("He at Tb: Lambda %.1f pm, per atom %.2f; H2 at Tb %.1f; N2 at Tb %.3g; factors vol %.2f lam %.0f" %
      (he_lam * 1e12, he_ratio, h2_ratio, n2b_ratio, fac_vol, fac_lam))
print("N2 rot: jpk %d frac %.4f, j90 %d" % (jpk, fracN[jpk], j90))
print("x_o 298 %.4f; step %.4f kJ/mol; heat %.4f; ratio %.3f; rate %.3f %%/h; boil %.3f %%/h; WSB dev %.2f pp" %
      (xo_room, ip_step, ip_xo * ip_step, ip_heat / (DVAPH_H2 / 1000), ip_rate, ip_boil, dev))
print({k: v for k, v in val.items if k.startswith("s253-tab")})
