"""Section 15.2 Boxes in more dimensions, and tunneling: every number, both computed figures.

Writes compute/out/ch15_02.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch15_02_{square,barrier}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, e, m_e, m_u, k_B, N_A, c (hbar = h/2 pi computed; R = k_B N_A); standards.cal_th;
  nuclides H-1, H-2 relative_atomic_mass; materials.quantum_dots_cdse (band_gap_range_nobel2023,
  size_range_murray_1993); materials.scanning_tunneling_microscope (barrier_height_binnig_rohrer,
  tip_sample_distance_nobel1986); kinetics.soybean_lipoxygenase.hu_2014_table1;
  materials.quantum_corral_cu111.ring_crommie_1993 (the In practice box);
  materials.quantum_corral_ag111 (circular_corral_li_2020, elliptical_corral_li_2020; the
  photograph and its caption).
  The editor-in-chief's fixes of 2026-11-15 removed the computed corral figure and cut the In
  practice box to one paragraph; the Cu(111) surface-state and Bessel-function values went with
  them (the registry entries stay). They added the figure of two states of a square box.

Registry-check findings handled here (work/ch15/flags_registry.json):
  N2  lipoxygenase temperatures per quantity: the wild type's kcat, Ea and KIE (81) at 30 degC are
      compared with the double mutant's steady-state KIE at 30 degC (729); the double mutant's kcat
      (0.021 s-1, footnote b: 30 degC) is printed with 30 degC; its pre-steady-state 537 (35 degC)
      and its Ea are not printed. The row-level T_C = 35 of the double mutant is never used.
  N3  "at IBM" for the 1993 corral without a hedge (Crossref affiliations).
  N7  no effect (page locator only). N8  "hydrogen tunneling", never "proton tunneling".
  N1, N4, N5, N6 concern other sections (16.3, 15.3) and the registry notes; nothing used here.
Choices: the barrier figure (2 eV electron, 3 eV wall, 0.3 nm) is chosen and said so. Printed
results follow from printed (rounded) inputs wherever a step prints its inputs.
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
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch15_02")


def addv(key, x, n=3):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def sci(x, n=2):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=2):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def uni_sci(x, n=2):
    """Scientific notation in literal Unicode for alt text: 3.7 × 10⁻⁵."""
    m, e = sci(x, n)
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return f"{m} × 10{e.translate(sup)}"


# ---------------------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------------------
H = const("h")
HBAR = H / (2 * math.pi)
ME = const("m_e")
EV = const("e")                          # J per eV
MU = const("m_u")
KB = const("k_B")
NA = const("N_A")
C = const("c")
R = KB * NA
CAL = DATA["standards"]["cal_th"]["value"]           # J per cal
AR_H = DATA["nuclides"]["H-1"]["relative_atomic_mass"]["value"]
AR_D = DATA["nuclides"]["H-2"]["relative_atomic_mass"]["value"]

HB2M = HBAR ** 2 / (2 * ME) / EV * 1e18              # eV nm^2, hbar^2/2m_e
assert abs(HB2M * 100 - 3.80998) < 1e-4              # registry derive: 3.80998 eV A^2
HB2M_P = addv("s152-hb2m", HB2M, 3)                  # 0.0381 eV nm^2 (printed)
val.add("s152-hbar", sig(HBAR * 1e34, 4))            # 1.055 (x 10^-34 J s)
HC = H * C / EV * 1e9                                # eV nm
HC_P = float(val.add("s152-hc", sig(HC, 5)))         # 1239.8 eV nm, as Section 13.2 prints it

# ---------------------------------------------------------------------------------------
# Table 1: square box and a rectangle stretched by 10 percent along y; the cube
# ---------------------------------------------------------------------------------------
STRETCH = 1.1
val.add("s152-stretch", "1.1")
val.add("s152-stretch-pct", "10")
val.add("s152-stretch-sq", sig(STRETCH ** 2, 3))     # 1.21
LEVELS = [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (2, 3), (3, 2)]
table_rows = []
for i, (nx, ny) in enumerate(LEVELS, 1):
    e_sq = nx ** 2 + ny ** 2
    e_re = nx ** 2 + ny ** 2 / STRETCH ** 2
    val.add(f"s152-t{i}-nx", str(nx))
    val.add(f"s152-t{i}-ny", str(ny))
    val.add(f"s152-t{i}-sq", str(e_sq))
    val.add(f"s152-t{i}-re", f"{e_re:.2f}")
    table_rows.append((nx, ny, e_sq, e_re))
# the (1,2)/(2,1) pair: square 5, rectangle split
e12 = 1 + 4 / STRETCH ** 2
e21 = 4 + 1 / STRETCH ** 2
val.add("s152-split", f"{float(f'{e21:.2f}') - float(f'{e12:.2f}'):.2f}")   # 0.52, from printed
val.add("s152-e12", f"{e12:.2f}")
val.add("s152-e21", f"{e21:.2f}")
val.add("s152-five", str(table_rows[1][2]))                          # 5, the (1,2) state of the square
assert table_rows[1][2] == table_rows[2][2] == 5
# cube: lowest levels (sum of squares) and their numbers of states
cube = {}
for nx in range(1, 6):
    for ny in range(1, 6):
        for nz in range(1, 6):
            s = nx * nx + ny * ny + nz * nz
            cube.setdefault(s, []).append((nx, ny, nz))
cube_levels = sorted(cube)[:6]
assert cube_levels == [3, 6, 9, 11, 12, 14]
assert [len(cube[s]) for s in cube_levels] == [1, 3, 3, 3, 1, 6]
for i, s_ in enumerate(cube_levels[:5], 1):
    val.add(f"s152-p1-e{i}", str(s_))
    val.add(f"s152-p1-n{i}", str(len(cube[s_])))
val.add("s152-c3-e", str(cube_levels[5]))                             # 14
val.add("s152-c3-n", str(len(cube[cube_levels[5]])))                 # 6
# rectangle with L_y = 2 L_x: (2,2) and (1,4)
val.add("s152-p2-e", str(int(2 ** 2 + 2 ** 2 / 4)))                  # 5
assert 2 ** 2 + 2 ** 2 / 4 == 1 ** 2 + 4 ** 2 / 4 == 5
val.add("s152-cube-1", str(cube_levels[0]))                         # 3
val.add("s152-cube-2", str(cube_levels[1]))                         # 6

# ---------------------------------------------------------------------------------------
# Quantum dots (CdSe)
# ---------------------------------------------------------------------------------------
QD = DATA["materials"]["quantum_dots_cdse"]
GAP_BULK, GAP_SMALL = QD["band_gap_range_nobel2023"]["value"]       # 1.8, 3 eV
SIZE_LO, SIZE_HI = QD["size_range_murray_1993"]["value"]            # 12, 115 angstrom
val.add("s152-qd-bulk", f"{GAP_BULK:.1f}")
val.add("s152-qd-small", f"{GAP_SMALL:.0f}")
val.add("s152-qd-lam-bulk", sig(HC / GAP_BULK, 2))                  # 690 nm
val.add("s152-qd-lam-small", sig(HC / GAP_SMALL, 2))                # 410 nm
assert abs(HC / GAP_BULK - 689) < 0.5 and abs(HC / GAP_SMALL - 413) < 0.5
S_LO = SIZE_LO / 10.0                                                # nm
S_HI = SIZE_HI / 10.0
val.add("s152-qd-slo", f"{S_LO:.1f}")                               # 1.2 nm
val.add("s152-qd-shi", f"{S_HI:.1f}")                               # 11.5 nm
ratio_qd = (S_HI / S_LO) ** 2
RQD = addv("s152-qd-ratio", ratio_qd, 2)                            # 92
conf_small = GAP_SMALL - GAP_BULK                                    # 1.2 eV
val.add("s152-qd-conf", f"{conf_small:.1f}")
conf_large = float(f"{conf_small:.1f}") / RQD
val.add("s152-qd-conf-large", sig(conf_large, 2))                   # 0.013 eV
val.add("s152-qd-conf-large-mev", sig(conf_large * 1e3, 2))         # 13 meV
# Sizes labeled in the photograph of the CdSe vials (D17, v2 images agent): alt text, long
# description and caption of the figure in "Color set by size".
for i, d in enumerate(QD["photo_sizes_rice"]["value"], start=1):
    val.add("s152-qd-photo-d%d" % i, f"{d:.1f}")                    # 2.0, 2.5, 3.0, 3.9, 4.2 nm
assert "measured at 4.2 K" in DATA["history"]["quantum-dots-discovery"]["statement"]
val.add("s152-yek-T", "4.2")                                        # Yekimov's CuCl at 4.2 K (history)

# ---------------------------------------------------------------------------------------
# Inside a wall: a barrier 1 eV above the electron's energy (chosen illustration)
# ---------------------------------------------------------------------------------------
DV = 1.0                                                            # eV, V0 - E (chosen)
val.add("s152-dv", "1")
KAP1 = addv("s152-kap1", math.sqrt(DV / HB2M_P), 3)                 # 5.12 nm-1, from printed 0.0381
val.add("s152-kap1-sq", sig(DV / HB2M_P, 3))                        # 26.2 nm-2
val.add("s152-pen1", sig(1 / KAP1, 2))                              # 0.20 nm
val.add("s152-pen1-pm", sig(1000 / KAP1, 2))                        # 200 pm
val.add("s152-e1-pct", sig(100 * math.exp(-1), 2))                  # 37
val.add("s152-e2-pct", sig(100 * math.exp(-2), 2))                  # 14
# transmitted fraction for 0.5 nm and 1.0 nm through that barrier
for key, dd in (("a", 0.5), ("b", 1.0)):
    val.add(f"s152-tr-{key}-d", f"{dd:.1f}")
    x2 = 2 * KAP1 * dd
    val.add(f"s152-tr-{key}-x", f"{x2:.2f}")
    add_sci(f"s152-tr-{key}", math.exp(-float(f"{x2:.2f}")), 2)
TRA = math.exp(-float(f"{2 * KAP1 * 0.5:.2f}"))
val.add("s152-tr-a", sig(TRA, 2))                                   # 0.0060
assert sig(float(sig(TRA, 2)) ** 2 * 1e5, 2) == sig(math.exp(-float(f"{2 * KAP1:.2f}")) * 1e5, 2)

# ---------------------------------------------------------------------------------------
# Figure 1: an electron at a rectangular barrier, computed exactly (wave matching)
# ---------------------------------------------------------------------------------------
F1_E, F1_V0, F1_D = 2.0, 3.0, 0.3                                   # eV, eV, nm (chosen)
val.add("s152-f1-E", f"{F1_E:.0f}")
val.add("s152-f1-V0", f"{F1_V0:.0f}")
val.add("s152-f1-d", f"{F1_D:.1f}")
kk = math.sqrt(F1_E / HB2M)                                         # nm-1 outside
ka = math.sqrt((F1_V0 - F1_E) / HB2M)                               # nm-1 inside
lam1 = 2 * math.pi / kk
val.add("s152-f1-lam", sig(lam1, 2))                                # 0.87 nm
val.add("s152-f1-kd", sig(ka * F1_D, 2))
# unknowns r, A, B, t ; psi_I = e^{ikx} + r e^{-ikx}; psi_II = A e^{ka x} + B e^{-ka x};
# psi_III = t e^{ikx}; continuity of psi and psi' at x = 0 and x = d
M = np.array([
    [-1, 1, 1, 0],
    [1j * kk, ka, -ka, 0],
    [0, np.exp(ka * F1_D), np.exp(-ka * F1_D), -np.exp(1j * kk * F1_D)],
    [0, ka * np.exp(ka * F1_D), -ka * np.exp(-ka * F1_D), -1j * kk * np.exp(1j * kk * F1_D)],
], dtype=complex)
rhs = np.array([1, 1j * kk, 0, 0], dtype=complex)
r_, A_, B_, t_ = np.linalg.solve(M, rhs)
TRANS = abs(t_) ** 2
REFL = abs(r_) ** 2
assert abs(TRANS + REFL - 1) < 1e-9
# check against the closed form for a rectangular barrier
tf = 1 / (1 + F1_V0 ** 2 * math.sinh(ka * F1_D) ** 2 / (4 * F1_E * (F1_V0 - F1_E)))
assert abs(tf - TRANS) < 1e-9
val.add("s152-f1-trans", sig(TRANS, 2))                              # 0.15
val.add("s152-f1-amp", sig(abs(t_), 2))                              # 0.39


def psi(x):
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x, dtype=complex)
    a = x < 0
    b = (x >= 0) & (x <= F1_D)
    c = x > F1_D
    out[a] = np.exp(1j * kk * x[a]) + r_ * np.exp(-1j * kk * x[a])
    out[b] = A_ * np.exp(ka * x[b]) + B_ * np.exp(-ka * x[b])
    out[c] = t_ * np.exp(1j * kk * x[c])
    return out


# Re psi on the left is cos(kx) + |r| cos(kx - phi) = a single cosine; its amplitude:
amp_left = abs(1 + np.conj(r_))
val.add("s152-f1-ampl", sig(amp_left, 2))

# ---------------------------------------------------------------------------------------
# STM: barrier heights, kappa, current change per 0.1 nm (Worked example)
# ---------------------------------------------------------------------------------------
STM = DATA["materials"]["scanning_tunneling_microscope"]
PHI5 = STM["barrier_height_binnig_rohrer"]["value"]["expected"]                # 5 eV
PHI4 = STM["barrier_height_binnig_rohrer"]["value"]["first_measured_lower_bound"]  # 4 eV
GAP_CM = STM["tip_sample_distance_nobel1986"]["value"]                         # 1e-7 cm
val.add("s152-stm-gap", f"{GAP_CM * 1e7:.0f}")                     # 1 nm
val.add("s152-phi5", str(PHI5))
val.add("s152-phi4", str(PHI4))
# v2 (PC-031, D24): kappa, 2 kappa Delta d and the factors from the unrounded values, rounded once
# (v1 exponentiated the rounded 2.30, 2.04 and 1.15: 10, 7.7 and 3.2). kappa and kappa^2 print with
# one guard digit, so that every printed step reproduces the next one (asserted below).
K5X, K4X = math.sqrt(PHI5 / HB2M), math.sqrt(PHI4 / HB2M)          # 11.456, 10.246 nm-1
PHI5_SQ = float(val.add("s152-phi5-sq", sig(PHI5 / HB2M, 5)))      # 131.23 nm-2
PHI4_SQ = float(val.add("s152-phi4-sq", sig(PHI4 / HB2M, 5)))      # 104.99 nm-2
assert sig(PHI5 / HB2M_P, 5) == sig(PHI5_SQ, 5) and sig(PHI4 / HB2M_P, 5) == sig(PHI4_SQ, 5)
K5 = addv("s152-kap5", K5X, 4)                                     # 11.46 nm-1
K4 = addv("s152-kap4", K4X, 4)                                     # 10.25 nm-1
assert sig(math.sqrt(PHI5_SQ), 4) == sig(K5, 4) and sig(math.sqrt(PHI4_SQ), 4) == sig(K4, 4)
DSTEP = 0.1
val.add("s152-step", "0.1")
x5 = addv("s152-x5", 2 * K5X * DSTEP, 3)                           # 2.29
x4 = addv("s152-x4", 2 * K4X * DSTEP, 3)                           # 2.05
assert sig(2 * K5 * DSTEP, 3) == sig(x5, 3) and sig(2 * K4 * DSTEP, 3) == sig(x4, 3)
F5 = float(val.add("s152-f5", sig(math.exp(2 * K5X * DSTEP), 2)))  # 9.9
F4 = float(val.add("s152-f4", sig(math.exp(2 * K4X * DSTEP), 2)))  # 7.8
assert sig(math.exp(x5), 2) == sig(F5, 2) and sig(math.exp(x4), 2) == sig(F4, 2)
val.add("s152-f4-round", sig(math.exp(2 * K4X * DSTEP), 1))        # "8"
val.add("s152-f5-round", sig(math.exp(2 * K5X * DSTEP), 1))        # "10" (opener; "between 8 and 10")
# Your turn: a 0.05 nm step at 5 eV (the exponent at four figures, so that e^x keeps two)
val.add("s152-yt-step", "0.05")
xyt = addv("s152-yt-x", 2 * K5X * 0.05, 4)                         # 1.146
assert sig(2 * K5 * 0.05, 4) == sig(xyt, 4)
val.add("s152-yt-f", sig(math.exp(2 * K5X * 0.05), 2))             # 3.1
assert sig(math.exp(xyt), 2) == sig(math.exp(2 * K5X * 0.05), 2)
# 1 nm gap: the fraction at 5 eV (for the text: why so few electrons cross)
x_gap = 2 * K5 * GAP_CM * 1e7                                      # "about 1 nm": two figures at most
val.add("s152-gap-x", sig(x_gap, 2))                               # 23
add_sci("s152-gap-tr", math.exp(-float(sig(x_gap, 2))), 2)         # 1.0e-10

# History years (registry history entries)
HIST = DATA["history"]
val.add("s152-stm-year", str(HIST["stm-first-tunneling-1981"]["year"]))          # 1981
assert "March 16, 1981" in HIST["stm-first-tunneling-1981"]["statement"]
val.add("s152-stm-nobel-year", str(HIST["stm-nobel-1986"]["year"]))              # 1986
val.add("s152-yek-year", str(HIST["quantum-dots-discovery"]["year"]))           # 1981
assert "In 1993 Bawendi" in HIST["quantum-dots-discovery"]["statement"]
val.add("s152-qd-murray-year", "1993")                                          # from that statement
val.add("s152-qd-nobel-year", str(HIST["quantum-dots-nobel-2023"]["year"]))     # 2023
assert HIST["quantum-corral-ibm-1993"]["year"] == 1993
# the factor left out of Eq. trans, 16 (E/V0)(1 - E/V0), is largest (4) at E = V0/2
xx_ = np.linspace(0, 1, 10001)
val.add("s152-pref-max", f"{np.max(16 * xx_ * (1 - xx_)):.0f}")

# ---------------------------------------------------------------------------------------
# Hydrogen and deuterium: mass scaling of kappa
# ---------------------------------------------------------------------------------------
M_H = AR_H * MU
M_D = AR_D * MU
mh_me = M_H / ME
val.add("s152-mh-me", sig(mh_me, 4))                               # 1837
RH = addv("s152-rh", math.sqrt(mh_me), 3)                          # 42.9
assert abs(math.sqrt(mh_me) - 42.9) < 0.05
RD = addv("s152-rd", math.sqrt(M_D / M_H), 3)                      # 1.41
val.add("s152-rd4", sig(math.sqrt(M_D / M_H), 4))                  # 1.414
val.add("s152-ar-h", f"{AR_H:.4f}")
val.add("s152-ar-d", f"{AR_D:.4f}")
val.add("s152-md-mh", sig(M_D / M_H, 4))                           # 1.998
val.add("s152-h-1nm-pm", sig(1000 / RH, 2))                        # 23 pm for 1 nm
# a fraction of 1e-3 for H becomes 1e-3 ** 1.414 for D (the text prints the power as 1.414, so
# that the two figures of the result follow from it; 1.41 would give 5.9e-5)
HD_H_E = -3
val.add("s152-hd-h-e", str(HD_H_E))
RD4_P = float(sig(math.sqrt(M_D / M_H), 4))                        # 1.414
exD = HD_H_E * RD4_P
mD_, eD_ = 10 ** (exD - math.floor(exD)), math.floor(exD)
val.add("s152-hd-d-m", sig(mD_, 2))                                # 5.7
val.add("s152-hd-d-e", str(eD_))                                   # -5

# ---------------------------------------------------------------------------------------
# Soybean lipoxygenase (flag N2: compare at 30 degC)
# ---------------------------------------------------------------------------------------
SLO = DATA["kinetics"]["soybean_lipoxygenase"]["hu_2014_table1"]["value"]
WT = [r for r in SLO if r["enzyme"] == "wild type"][0]
DM = [r for r in SLO if r["enzyme"].startswith("double mutant")][0]
assert WT["T_C"] == 30
SLO_C = WT["T_C"]
SLO_T = round(SLO_C + 273.15)                                      # 30 degC -> 303 K (formatting 7)
val.add("s152-slo-c", str(SLO_C))
val.add("s152-slo-T", str(SLO_T))
val.add("s152-slo-kcat", str(WT["kcat_H"]))                        # 297
val.add("s152-slo-ea-kcal", f"{WT['Ea_H']:.1f}")                   # 2.1
EA_KJ = float(val.add("s152-slo-ea", sig(WT["Ea_H"] * CAL, 2)))    # 8.8 kJ/mol
val.add("s152-slo-cal", f"{CAL:.3f}")
val.add("s152-slo-kie", str(WT["KIE_kcat"]))                       # 81
val.add("s152-slo-kie-unc", str(WT["KIE_kcat_unc"]))
val.add("s152-slo-dm-kie", str(DM["KIE_kcat_30C_steady_state"]))   # 729 at 30 degC (N2)
val.add("s152-slo-dm-kcat", f"{DM['kcat_H']:.3f}")                 # 0.021 s-1, at 30 degC
RT303 = R * SLO_T / 1000
RT_P = addv("s152-slo-rt", RT303, 3)                               # 2.52 kJ/mol
val.add("s152-slo-ea-rt", sig(EA_KJ / RT_P, 2))                    # 3.5
val.add("s152-slo-dm-ratio", sig(DM["KIE_kcat_30C_steady_state"] / WT["KIE_kcat"], 2))  # 9.0

# ---------------------------------------------------------------------------------------
# Quantum corrals (In practice box; the photograph of two Ag(111) corrals and its caption)
# ---------------------------------------------------------------------------------------
RING = DATA["materials"]["quantum_corral_cu111"]["ring_crommie_1993"]["value"]
N_FE = RING["adatoms"]
val.add("s152-cr-n", str(N_FE))                                     # 48
CR_YEAR = HIST["quantum-corral-ibm-1993"]["year"]
val.add("s152-cr-year", str(CR_YEAR))                               # 1993
AG = DATA["materials"]["quantum_corral_ag111"]
AGR = AG["circular_corral_li_2020"]["value"]
AGE = AG["elliptical_corral_li_2020"]["value"]
AG_YEAR = int(re.search(r"Nat\. Commun\. 11, 1400 \((\d{4})\)",
                        AG["circular_corral_li_2020"]["source"]).group(1))   # 2020, from the source
val.add("s152-ag-r0", f"{AGR['radius']:.1f}")
val.add("s152-ag-n", str(AGR["adatoms"]))
val.add("s152-ag-T", f"{AGR['T']:.1f}")
val.add("s152-ag-year", str(AG_YEAR))
val.add("s152-ag-ell-a", f"{AGE['semi_major_axis']:.1f}")           # 6.8 nm
val.add("s152-ag-ell-ecc", f"{AGE['eccentricity']:.1f}")            # 0.5

# ---------------------------------------------------------------------------------------
# Practice and challenges
# ---------------------------------------------------------------------------------------
# P (dots): a dot with onset 2.4 eV (chosen) made 1.5 times larger
P3_ON = 2.4
val.add("s152-p3-on", f"{P3_ON:.1f}")
p3_conf = float(f"{P3_ON - GAP_BULK:.1f}")
val.add("s152-p3-conf", f"{p3_conf:.1f}")                           # 0.6
val.add("s152-p3-f", "1.5")
val.add("s152-p3-f2", f"{1.5 ** 2:.2f}")                            # 2.25
c2 = float(sig(p3_conf / 2.25, 2))
val.add("s152-p3-conf2", sig(p3_conf / 2.25, 2))                    # 0.27
# v2 (PC-031, D24): the second onset and its wavelength from the unrounded 0.2667 eV, rounded once
# (v1 rounded the onset to 2.1 eV first and gave 590 nm); the onset prints with one guard digit
on2_x = GAP_BULK + p3_conf / 2.25                                   # 2.0667 eV
on2 = float(val.add("s152-p3-on2", f"{on2_x:.2f}"))                 # 2.07 (one guard digit)
assert f"{GAP_BULK + c2:.2f}" == f"{on2:.2f}"                      # 1.8 + 0.27, as printed
val.add("s152-p3-on2r", f"{on2_x:.1f}")                             # 2.1 eV (1.8 has one decimal)
val.add("s152-p3-lam1", sig(HC_P / P3_ON, 2))                       # 520 nm
val.add("s152-p3-lam2", sig(HC / on2_x, 2))                         # 600 nm
assert sig(HC_P / on2, 2) == sig(HC / on2_x, 2)
# P (gap): the retreat that halves the current at 5 eV, Delta d = ln 2 / 2 kappa (chapter editor,
# flag C20: the old item repeated the Worked example's e^{2 kappa Delta d} with another step)
LN2_P = float(val.add("s152-p4-ln2", sig(math.log(2), 4)))         # 0.6931
# two figures: the printed kappa (11.5) and the full one (11.46) agree on 0.030 nm, not on a third
dd_half = float(val.add("s152-p4-dd", sig(LN2_P / (2 * K5), 2)))   # 0.030 nm, from printed kappa
val.add("s152-p4-dd-pm", sig(dd_half * 1e3, 2))                     # 30 pm
assert sig(LN2_P / (2 * K5), 2) == sig(math.log(2) / (2 * math.sqrt(PHI5 / HB2M)), 2)
# P (mass): V0 - E = 0.5 eV (chosen), electron through 1.0 nm
P5_DV, P5_D = 0.5, 1.0
val.add("s152-p5-dv", "0.5")
val.add("s152-p5-d", "1.0")
# v2 (PC-031, D24): every step from the unrounded kappa, rounded once, with one guard digit where a
# printed step must reproduce the next (v1 chained the rounded 3.62, 155 and 310: 7.2e-4 and
# 2.3e-135, against 7.1e-4 and 1.3e-135 unrounded). The hydrogen fraction is given to its order of
# magnitude: with a width of two figures, its first digit is not meaningful.
KE_X = math.sqrt(P5_DV / HB2M)                                      # 3.6226 nm-1
val.add("s152-p5-sq", sig(P5_DV / HB2M, 5))                        # 13.123 nm-2
assert sig(P5_DV / HB2M_P, 5) == sig(P5_DV / HB2M, 5)
k_e = addv("s152-p5-ke", KE_X, 4)                                  # 3.623 nm-1
assert sig(math.sqrt(float(sig(P5_DV / HB2M, 5))), 4) == sig(k_e, 4)
xe = addv("s152-p5-xe", 2 * KE_X * P5_D, 3)                         # 7.25
assert sig(2 * k_e * P5_D, 3) == sig(xe, 3)
add_sci("s152-p5-tre", math.exp(-2 * KE_X * P5_D), 2)               # 7.1e-4
assert sci(math.exp(-xe), 2) == sci(math.exp(-2 * KE_X * P5_D), 2)
RH4 = addv("s152-rh4", math.sqrt(mh_me), 4)                         # 42.86
KH_X = math.sqrt(mh_me) * KE_X                                      # 155.27 nm-1
k_h = addv("s152-p5-kh", KH_X, 4)                                   # 155.3 nm-1
assert sig(RH4 * k_e, 4) == sig(k_h, 4)
val.add("s152-p5-dh", sig(P5_D / math.sqrt(mh_me) * 1000, 2))       # 23 pm (1.0 nm has two figures)
assert sig(P5_D / RH4 * 1000, 2) == dict(val.items)["s152-p5-dh"]
xh = addv("s152-p5-xh", 2 * KH_X * P5_D, 3)                         # 311
assert sig(2 * k_h * P5_D, 3) == sig(xh, 3)
# e^-311 is below most calculators' range: convert to base 10, e^-x = 10^(-x/ln 10) (Eq. 0.3)
LN10_P = float(val.add("s152-ln10", sig(math.log(10), 5)))         # 2.3026
ex = round(-2 * KH_X * P5_D / math.log(10))                        # -135 (134.87 unrounded)
assert round(-xh / LN10_P) == ex
val.add("s152-p5-trh-e", str(ex))                                   # -135
# P (Arrhenius): 303 K to 313 K, Ea 8.8 and 50 kJ/mol (chosen)
P6_C2 = 40                                                          # degC (chosen)
T1, T2 = SLO_T, round(P6_C2 + 273.15)                               # 303, 313 K
val.add("s152-p6-c2", str(P6_C2))
val.add("s152-p6-T2", str(T2))
inv = (1 / T1 - 1 / T2)
INV_P = add_sci("s152-p6-inv", inv, 4)                              # 1.054 x 10^-4 K-1
val.add("s152-R", sig(R, 4))                                        # 8.314
RP = float(sig(R, 4))
# v2 (PC-031, D24): from the unrounded 8.786 kJ mol-1, R and 1/T1 - 1/T2, rounded once (v1 used
# the rounded 8.8: 1058 K and 0.112); the solution shows the 8.79 of part (a)
EA_X = WT["Ea_H"] * CAL                                             # 8.7864 kJ mol-1
a1x, l1x = EA_X * 1e3 / R, EA_X * 1e3 / R * inv
a1 = addv("s152-p6-a1", a1x, 4)                                     # 1057 K
l1 = addv("s152-p6-l1", l1x, 3)                                     # 0.111
val.add("s152-p6-f1", sig(math.exp(l1x), 3))                        # 1.12
val.add("s152-p6-ea2", "50")
a2x, l2x = 50e3 / R, 50e3 / R * inv
a2 = addv("s152-p6-a2", a2x, 4)                                     # 6014 K
l2 = addv("s152-p6-l2", l2x, 3)                                     # 0.634
val.add("s152-p6-f2", sig(math.exp(l2x), 3))                        # 1.89
val.add("s152-p6-kcal-step", sig(EA_X, 3))                          # 8.79 before rounding
# the printed steps reproduce each other
assert sig(float(sig(EA_X, 3)) * 1e3 / RP, 4) == sig(a1, 4) and sig(50e3 / RP, 4) == sig(a2, 4)
assert sig(a1 * INV_P, 3) == sig(l1, 3) and sig(a2 * INV_P, 3) == sig(l2, 3)
assert sig(math.exp(l1), 3) == sig(math.exp(l1x), 3) and sig(math.exp(l2), 3) == sig(math.exp(l2x), 3)
# C (KIE): one-barrier model
RD4 = float(sig(math.sqrt(M_D / M_H), 4))
dfac = RD4 - 1
val.add("s152-c2-dfac", f"{dfac:.3f}")                              # 0.414
ln81 = float(sig(math.log(WT["KIE_kcat"]), 4))
val.add("s152-c2-ln81", sig(math.log(WT["KIE_kcat"]), 4))           # 4.394
X81 = float(sig(ln81 / dfac, 3))
val.add("s152-c2-x81", sig(ln81 / dfac, 3))                         # 10.6
add_sci("s152-c2-trh", math.exp(-X81), 2)                           # 2.5e-5
ln729 = float(sig(math.log(DM["KIE_kcat_30C_steady_state"]), 4))
val.add("s152-c2-ln729", sig(math.log(DM["KIE_kcat_30C_steady_state"]), 4))   # 6.592
X729 = float(sig(ln729 / dfac, 3))
val.add("s152-c2-x729", sig(ln729 / dfac, 3))                       # 15.9
val.add("s152-c2-wratio", sig(X729 / X81, 3))                       # 1.50
# C (cube 14): stretched along z by 1.1
# v2 (PC-031, D24): the three energies from the unrounded 1/1.21, rounded once (v1 used 0.826:
# 13.30 and 12.43); 1/1.21 prints with one guard digit, so that the sums reproduce
inv121 = 1 / STRETCH ** 2
val.add("s152-c3-inv", f"{inv121:.4f}")                             # 0.8264
for key, (a, b, cz) in (("a", (9, 4, 1)), ("b", (9, 1, 4)), ("c", (4, 1, 9))):
    val.add(f"s152-c3-{key}", f"{a + b + cz * inv121:.2f}")         # 13.83, 13.31, 12.44
    assert f"{a + b + cz * float(f'{inv121:.4f}'):.2f}" == f"{a + b + cz * inv121:.2f}"

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1 ------------------------------------------------------------------------------
XL, XR = -2.0, 2.3
xs = np.linspace(XL, XR, 2151)
re = psi(xs).real
fig, ax = plt.subplots(figsize=(3.25, 2.2))
ax.axvspan(0, F1_D, color=GOLD_TINT, lw=0)
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot(xs, re, color=GARNET, lw=1.4)
ax.text(F1_D / 2, 2.15, "barrier", ha="center", va="bottom", fontsize=7.5)
# one wavelength marked on each side, from one minimum of Re psi to the next (version 2.1.1,
# OS 2026-11-25: aligned minimum to minimum, and a little higher, just below the left troughs)
ylam = -1.95


def minima(a, b):
    """x of the local minima of Re psi between a and b."""
    seg = (xs > a) & (xs < b)
    x_, y_ = xs[seg], re[seg]
    k = np.where((y_[1:-1] < y_[:-2]) & (y_[1:-1] < y_[2:]))[0] + 1
    return x_[k]


MIN_L, MIN_R = minima(XL, 0.0)[:2], minima(F1_D, XR)[:2]
for m_ in (MIN_L, MIN_R):
    assert len(m_) == 2 and abs((m_[1] - m_[0]) - lam1) < 0.01 * lam1   # one wavelength apart
assert ylam < re.min() - 0.3                                          # below the deepest trough
for x0 in (MIN_L[0], MIN_R[0]):
    ax.annotate("", xy=(x0 + lam1, ylam), xytext=(x0, ylam),
                arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
    ax.text(x0 + lam1 / 2, ylam - 0.12, "λ", ha="center", va="top", fontsize=8)
ax.text(-1.0, 2.15, "incident and\nreflected", ha="center", va="bottom", fontsize=7.5)
ax.text(1.5, 0.75, "transmitted", ha="center", va="bottom", fontsize=7.5)
ax.set_xlim(XL, XR)
ax.set_ylim(-2.75, 3.1)
ax.set_xlabel("Position, $x$/nm")
ax.set_ylabel("Real part of the wavefunction,\nRe ψ (incident amplitude 1)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_02_barrier." + ext))
if len(sys.argv) > 2 and sys.argv[1] == "--png":
    fig.savefig(os.path.join(sys.argv[2], "s152_barrier.png"), dpi=200)
plt.close(fig)
with open(os.path.join(FIG, "ch15_02_barrier.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/nm", "Re psi"])
    for xx in np.arange(-2.0, 2.31, 0.05):
        wtr.writerow([f"{xx:.2f}", f"{psi(np.array([xx]))[0].real:.4f}"])

val.add("s152-fig1-alt", (
    "Graph of a wave meeting a barrier: it oscillates on the left, decays inside the barrier, and "
    "leaves on the right smaller but with the same wavelength."))
assert len(dict(val.items)["s152-fig1-alt"]) <= 150
XL_TXT = f"{XL:.0f}".replace("-", "−")                       # true minus in literal text
val.add("s152-fig1-long", (
    f"The horizontal axis shows the position from {XL_TXT} to {XR:.1f} nanometers and the vertical "
    f"axis the real part of the wavefunction, for an incident wave of amplitude 1. A shaded band "
    f"from 0 to {F1_D:.1f} nanometers marks the barrier, {F1_V0:.0f} electronvolts high, met by an "
    f"electron of {F1_E:.0f} electronvolts. Left of the barrier, the curve is a regular wave of "
    f"wavelength {sig(lam1, 2)} nanometers and amplitude about {sig(amp_left, 2)}, the sum of the "
    f"incident and the reflected wave. Inside the barrier it does not oscillate but bends smoothly "
    f"toward zero. Right of the barrier, it is again a regular wave with the same wavelength, marked "
    f"by arrows on both sides, but with an amplitude of only {sig(abs(t_), 2)}; the fraction that "
    f"gets through is {sig(TRANS, 2)}."))

# Figure: two degenerate states of a square box (editor-in-chief, 2026-11-15) -----------------
# psi L = 2 sin(nx pi x/L) sin(ny pi y/L) for the (1,2) and (2,1) states of Table 1; above it,
# |psi|^2 L^2 as a light surface; below, contour lines of psi L (positive solid garnet, negative
# dashed blue), the nodal line dotted navy
from mpl_toolkits.mplot3d import Axes3D  # noqa: E402,F401
SQ = [LEVELS[1], LEVELS[2]]                                          # (1,2) and (2,1)
assert SQ == [(1, 2), (2, 1)] and table_rows[1][2] == table_rows[2][2]
PSI_MAX = 2.0                                                        # (2/L) at a crest, times L
P2_MAX = PSI_MAX ** 2                                                # 4, |psi|^2 L^2 at a crest
CLEV = 0.5                                                           # contour step of psi L (chosen)
val.add("s152-sq-step", f"{CLEV:.1f}")
gq = np.linspace(0, 1, 161)
QX, QY = np.meshgrid(gq, gq)


def psi_sq(nx, ny, x, y):
    return PSI_MAX * np.sin(nx * np.pi * x) * np.sin(ny * np.pi * y)


assert abs(np.max(psi_sq(1, 2, QX, QY)) - PSI_MAX) < 1e-3
# normalization on the grid: the integral of |psi|^2 L^2 over the unit square is 1
assert abs(np.trapezoid(np.trapezoid(psi_sq(1, 2, QX, QY) ** 2, gq), gq) - 1) < 1e-6
levels_pos = np.arange(CLEV, PSI_MAX, CLEV)                          # 0.5, 1.0, 1.5
levels_neg = -levels_pos[::-1]
fig = plt.figure(figsize=(3.25, 3.55))
cols = [0.03, 0.53]
for j, (nx, ny) in enumerate(SQ):
    P = psi_sq(nx, ny, QX, QY)
    # upper panel: |psi|^2 as a surface
    a3 = fig.add_axes([cols[j] - 0.02, 0.50, 0.50, 0.50], projection="3d")
    a3.plot_surface(QX[::5, ::5], QY[::5, ::5], (P ** 2)[::5, ::5],      # 33 x 33 mesh
                    color=GOLD_TINT, edgecolor=SLATEB, linewidth=0.25, shade=False,
                    rstride=1, cstride=1, antialiased=True)
    if nx == 1:
        a3.plot([0, 1], [0.5, 0.5], [0, 0], color=NAVY, lw=1.1, ls=(0, (1.2, 1.6)))
    else:
        a3.plot([0.5, 0.5], [0, 1], [0, 0], color=NAVY, lw=1.1, ls=(0, (1.2, 1.6)))
    a3.view_init(elev=30, azim=-60)
    a3.set_xlim(0, 1)
    a3.set_ylim(0, 1)
    a3.set_zlim(0, P2_MAX)
    a3.set_xticks([0, 1])
    a3.set_yticks([0, 1])
    a3.set_zticks([0, 2, 4])
    a3.tick_params(labelsize=7, pad=-2)
    a3.set_xlabel("$x/L$", labelpad=-9, fontsize=7.5)
    a3.set_ylabel("$y/L$", labelpad=-9, fontsize=7.5)
    # the 3D z label would land outside the panel; set it as text above the z axis instead
    a3.text2D(0.90, 0.97, "$|ψ|^2L^2$", transform=a3.transAxes, fontsize=7.5, ha="center",
              va="top")
    a3.patch.set_alpha(0)
    for ax_ in (a3.xaxis, a3.yaxis, a3.zaxis):
        ax_.pane.set_facecolor((1, 1, 1, 0))
        ax_.pane.set_edgecolor(SLATEB)
        ax_.line.set_color(SLATE)
        ax_.line.set_linewidth(0.6)
    a3.grid(False)
    a3.text2D(0.02, 0.97, "(a)" if j == 0 else "(b)", transform=a3.transAxes, fontsize=8,
              ha="left", va="top")
    # lower panel: contour lines of psi
    a2 = fig.add_axes([cols[j] + 0.08, 0.07, 0.36, 0.36 * 3.25 / 3.55])
    a2.contour(QX, QY, P, levels=levels_pos, colors=GARNET, linewidths=1.0, linestyles="solid")
    a2.contour(QX, QY, P, levels=levels_neg, colors=BLUE, linewidths=1.0,
               linestyles=[(0, (5, 2))])
    if nx == 1:
        a2.plot([0, 1], [0.5, 0.5], color=NAVY, lw=1.4, ls=(0, (1.2, 1.6)))
        a2.text(0.5, 0.25, "+", ha="center", va="center", fontsize=9, color=GARNET)
        a2.text(0.5, 0.75, "−", ha="center", va="center", fontsize=9, color=BLUE)
        # the label sits at the end of the nodal line, outside the square
        a2.text(1.03, 0.5, "node", ha="left", va="center", fontsize=6.5, color=NAVY,
                clip_on=False)
    else:
        a2.plot([0.5, 0.5], [0, 1], color=NAVY, lw=1.4, ls=(0, (1.2, 1.6)))
        a2.text(0.25, 0.5, "+", ha="center", va="center", fontsize=9, color=GARNET)
        a2.text(0.75, 0.5, "−", ha="center", va="center", fontsize=9, color=BLUE)
        a2.text(0.5, 1.03, "node", ha="center", va="bottom", fontsize=6.5, color=NAVY,
                clip_on=False)
    assert psi_sq(nx, ny, 0.25 if nx == 2 else 0.5, 0.25 if nx == 1 else 0.5) > 0  # "+" lobe
    a2.set_aspect("equal")
    a2.set_xlim(0, 1)
    a2.set_ylim(0, 1)
    a2.set_xticks([0, 0.5, 1])
    a2.set_yticks([0, 0.5, 1])
    a2.set_xticklabels(["0", "0.5", "1"])
    # the right panel shares the left one's y scale; no tick labels there, so that the label of
    # the left panel's nodal line does not run into them
    a2.set_yticklabels(["0", "0.5", "1"] if j == 0 else [])
    a2.tick_params(labelsize=7)
    a2.set_xlabel("Position, $x/L$", labelpad=1, fontsize=7.5)
    if j == 0:                                                      # shared with the right panel
        a2.set_ylabel("Position, $y/L$", labelpad=1, fontsize=7.5)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_02_square." + ext))
if len(sys.argv) > 2 and sys.argv[1] == "--png":
    fig.savefig(os.path.join(sys.argv[2], "s152_square.png"), dpi=200)
plt.close(fig)
with open(os.path.join(FIG, "ch15_02_square.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/L", "y/L", "psi(1,2) L", "psi(2,1) L", "|psi(1,2)|^2 L^2", "|psi(2,1)|^2 L^2"])
    for xv in np.linspace(0, 1, 11):
        for yv in np.linspace(0, 1, 11):
            p12 = float(psi_sq(1, 2, xv, yv))
            p21 = float(psi_sq(2, 1, xv, yv))
            wtr.writerow([f"{xv:.1f}", f"{yv:.1f}", f"{p12 + 0:.3f}", f"{p21 + 0:.3f}",
                          f"{p12 ** 2:.3f}", f"{p21 ** 2:.3f}"])

STEPS_TXT = ", ".join(f"{v:.1f}" for v in levels_pos)
val.add("s152-sq-alt", (
    "Surfaces and contour maps of two square-box states of equal energy: each has two lobes split "
    "by a nodal line, and the two lines run at right angles."))
assert len(dict(val.items)["s152-sq-alt"]) <= 150
val.add("s152-sq-long", (
    f"Two columns for two states of a square box of side L: left the state (1,2), right the "
    f"state (2,1). Above, the probability density times L squared is a surface over the square "
    f"with two equal humps of height {P2_MAX:.0f}; it falls to zero on the walls and along a dotted "
    f"line through the middle. Below, the wavefunction times L is drawn as contour lines at "
    f"{STEPS_TXT} (solid, positive) and at the same values below zero (dashed, negative), around "
    f"a crest of {PSI_MAX:.0f} and a trough of −{PSI_MAX:.0f}. For (1,2) the positive lobe lies in "
    f"the lower half, the negative lobe in the upper half, and the dotted nodal line runs across "
    f"the square halfway up. For (2,1) the lobes lie side by side, and the nodal line runs up the "
    f"square halfway across."))
assert len(dict(val.items)["s152-sq-long"].split()) <= 150

# Figure 3, the photograph (Li et al. 2020, Fig. 1a and 1e, cropped and combined): alt text and
# long description; every number from the registry (no element or count for the ellipse's wall)
val.add("s152-fig3-alt", (
    "Two microscope images of atoms fencing a silver surface: a circle with a dark center inside "
    "one bright ring, and an ellipse with a bright center."))
assert len(dict(val.items)["s152-fig3-alt"]) <= 150
assert not any(ch.isdigit() for ch in dict(val.items)["s152-fig3-alt"])
val.add("s152-fig3-long", (
    f"Two square false-color topographs side by side of a flat silver surface, "
    f"Ag(111); colors run from dark blue for low apparent height through green to yellow and red "
    f"for high. Left: {AGR['adatoms']} bright bumps, the iron atoms, stand evenly spaced on a circle "
    f"of radius {AGR['radius']:.1f} nanometers, marked by a white arrow labeled r. Inside, a dark "
    f"center is surrounded by one bright ring about halfway to the atoms, and weaker ripples run "
    f"outward beyond them. Right: a larger ellipse of evenly spaced bright bumps, with a "
    f"semi-major axis of {AGE['semi_major_axis']:.1f} nanometers, marked by a white arrow labeled a "
    f"from the center to the rim, and an eccentricity of {AGE['eccentricity']:.1f}. Inside it a "
    f"bright central spot, drawn out along the long axis, is surrounded by dark and bright "
    f"elliptical bands. Both were reported in {AG_YEAR} and recorded at about "
    f"{AGR['T']:.1f} kelvin; neither is the {N_FE}-atom IBM corral of {CR_YEAR}."))
assert len(dict(val.items)["s152-fig3-long"].split()) <= 150

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("hb2m %.5f eV nm2; kappa1 %.3f; 5 eV %.3f; 4 eV %.3f; factors %.3f %.3f" %
      (HB2M, math.sqrt(1 / HB2M), math.sqrt(5 / HB2M), math.sqrt(4 / HB2M), math.exp(x5), math.exp(x4)))
print("fig1: lambda %.3f nm, kd %.3f, T %.4f, |t| %.3f, left amp %.3f" % (lam1, ka * F1_D, TRANS, abs(t_), amp_left))
print("H: mh/me %.2f sqrt %.3f; D/H %.4f" % (mh_me, math.sqrt(mh_me), math.sqrt(M_D / M_H)))
