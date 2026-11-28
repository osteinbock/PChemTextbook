"""Section 15.2 Boxes in more dimensions, and tunneling: every number, both figures.

Writes compute/out/ch15_02.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch15_02_{barrier,corral}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, e, m_e, m_u, k_B, N_A, c (hbar = h/2 pi computed; R = k_B N_A); standards.cal_th;
  nuclides H-1, H-2 relative_atomic_mass; materials.quantum_dots_cdse (band_gap_range_nobel2023,
  size_range_murray_1993); materials.scanning_tunneling_microscope (barrier_height_binnig_rohrer,
  tip_sample_distance_nobel1986); kinetics.soybean_lipoxygenase.hu_2014_table1;
  materials.quantum_corral_cu111.ring_crommie_1993; materials.cu111_surface_state.fiete_heller;
  materials.quantum_corral_ag111 (circular_corral_li_2020, elliptical_corral_li_2020,
  ag111_surface_state_li_2020; the photograph, Figure 3, and the Ag(111) paragraph).

Registry-check findings handled here (work/ch15/flags_registry.json):
  N2  lipoxygenase temperatures per quantity: the wild type's kcat, Ea and KIE (81) at 30 degC are
      compared with the double mutant's steady-state KIE at 30 degC (729); the double mutant's kcat
      (0.021 s-1, footnote b: 30 degC) is printed with 30 degC; its pre-steady-state 537 (35 degC)
      and its Ea are not printed. The row-level T_C = 35 of the double mutant is never used.
  N3  "at IBM" for the 1993 corral without a hedge (Crossref affiliations).
  N7  no effect (page locator only). N8  "hydrogen tunneling", never "proton tunneling".
  N1, N4, N5, N6 concern other sections (16.3, 15.3) and the registry notes; nothing used here.
Choices: the Fermi wavelength of Cu(111) is computed from E0 and m_eff (2.97 nm; the review's
rounded 2.95 nm is not printed); the barrier of Figure 1 (2 eV electron, 3 eV wall, 0.3 nm) and
the 20 meV broadening of Figure 2 are chosen and said so. Printed results follow from printed
(rounded) inputs wherever a step prints its inputs.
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
from matplotlib.colors import LinearSegmentedColormap
from scipy.special import jn_zeros, jv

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
PHI5_SQ = float(val.add("s152-phi5-sq", sig(PHI5 / HB2M_P, 4)))    # 131.2 nm-2 (four figures, so
PHI4_SQ = float(val.add("s152-phi4-sq", sig(PHI4 / HB2M_P, 4)))    # 105.0 nm-2  its root rounds right)
K5 = addv("s152-kap5", math.sqrt(PHI5_SQ), 3)                      # 11.5 nm-1, from the printed 131.2
K4 = addv("s152-kap4", math.sqrt(PHI4_SQ), 3)                      # 10.2 nm-1, from the printed 105.0
assert abs(math.sqrt(PHI5 / HB2M) - 11.46) < 0.01 and abs(math.sqrt(PHI4 / HB2M) - 10.25) < 0.01
DSTEP = 0.1
val.add("s152-step", "0.1")
x5 = float(f"{2 * K5 * DSTEP:.2f}")
x4 = float(f"{2 * K4 * DSTEP:.2f}")
val.add("s152-x5", f"{x5:.2f}")                                    # 2.30
val.add("s152-x4", f"{x4:.2f}")                                    # 2.04
F5 = float(val.add("s152-f5", sig(math.exp(x5), 2)))               # 10
F4 = float(val.add("s152-f4", sig(math.exp(x4), 2)))               # 7.7
val.add("s152-f4-round", sig(math.exp(x4), 1))                     # "8"
# Your turn: a 0.05 nm step at 5 eV
val.add("s152-yt-step", "0.05")
xyt = float(f"{2 * K5 * 0.05:.3f}")
val.add("s152-yt-x", f"{xyt:.3f}".rstrip("0"))                     # 1.15
val.add("s152-yt-f", sig(math.exp(xyt), 2))                        # 3.2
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
# The IBM corral on Cu(111) as a circular box (In practice, Figure 2)
# ---------------------------------------------------------------------------------------
RING = DATA["materials"]["quantum_corral_cu111"]["ring_crommie_1993"]["value"]
CU = DATA["materials"]["cu111_surface_state"]["fiete_heller"]["value"]
R0 = RING["radius"] / 10.0                                          # nm
N_FE = RING["adatoms"]
MEFF = CU["m_eff_over_m_e"]
BOT = -CU["E0"] / 1000.0                                            # eV, E_F above the band bottom
val.add("s152-cr-r0", f"{R0:.2f}")                                  # 7.13 nm
val.add("s152-cr-n", str(N_FE))                                     # 48
assert "STM at 4 K" in HIST["quantum-corral-ibm-1993"]["statement"]
val.add("s152-cr-T", "4")
CR_YEAR = HIST["quantum-corral-ibm-1993"]["year"]
val.add("s152-cr-year", str(CR_YEAR))                               # 1993
val.add("s152-cr-meff", f"{MEFF:.2f}")                              # 0.38
val.add("s152-cr-bot", f"{-CU['E0']:.0f}")                          # 450 meV
UNIT = HB2M / MEFF / R0 ** 2                                        # eV
UNIT_P = addv("s152-cr-unit", UNIT * 1e3, 3)                        # 1.97 meV
assert abs(UNIT * 1e3 - 1.972) < 0.001
R0SQ = float(val.add("s152-cr-r0sq", sig(R0 ** 2, 3)))                 # 50.8 nm2
DEN = float(val.add("s152-cr-den", sig(MEFF * R0SQ, 3)))                # 19.3 nm2
assert sig(HB2M_P / DEN * 1e3, 3) == sig(UNIT * 1e3, 3)
Z0 = jn_zeros(0, 8)
val.add("s152-z01", f"{Z0[0]:.3f}")                                 # 2.405
E_LOW = addv("s152-cr-low", float(f"{Z0[0]:.3f}") ** 2 * UNIT_P, 3)   # 11.4 meV
LAMF = 2 * math.pi / math.sqrt(MEFF * BOT / HB2M)                   # nm
LAMF_P = addv("s152-cr-lamf", LAMF, 3)                              # 2.97 nm
assert abs(LAMF * 10 - 29.66) < 0.01
val.add("s152-cr-half", sig(LAMF_P / 2, 2))                         # 1.5 nm
val.add("s152-cr-diam", f"{2 * R0:.2f}")                            # 14.26 nm
val.add("s152-cr-across", sig(2 * R0 / LAMF_P, 2))                  # 4.8 wavelengths
kFr0 = 2 * math.pi * R0 / LAMF
val.add("s152-cr-kfr0", sig(kFr0, 3))                               # 15.1
# number of circular-box states below E_F (each l != 0 counted twice, for +l and -l)
count = 0
count0 = int(np.sum(jn_zeros(0, 20) < kFr0))                       # order zero alone (P15.7)
for l in range(0, 40):
    zs = jn_zeros(l, 20)
    nbelow = int(np.sum(zs < kFr0))
    count += nbelow * (1 if l == 0 else 2)
val.add("s152-cr-count", str(count))
# Practice: the l = 0 levels of the IBM corral below E_F
p7 = []
for i, z in enumerate(Z0[:6], 1):
    zp = float(sig(z, 4))
    val.add(f"s152-p7-z{i}", sig(z, 4))
    e_ = zp ** 2 * UNIT_P
    val.add(f"s152-p7-e{i}", sig(e_, 3))
    p7.append(float(sig(e_, 3)))
n_below0 = sum(1 for e_ in p7 if e_ < float(f"{-CU['E0']:.0f}"))
val.add("s152-p7-n", str(n_below0))
assert n_below0 == 5 == count0

# Ag(111) corrals of the photograph (Figure 3: Li et al. 2020, Fig. 1a and 1e)
AG = DATA["materials"]["quantum_corral_ag111"]
AGR = AG["circular_corral_li_2020"]["value"]
AGS = AG["ag111_surface_state_li_2020"]["value"]
AGE = AG["elliptical_corral_li_2020"]["value"]
AG_YEAR = int(re.search(r"Nat\. Commun\. 11, 1400 \((\d{4})\)",
                        AG["circular_corral_li_2020"]["source"]).group(1))   # 2020, from the source
val.add("s152-ag-r0", f"{AGR['radius']:.1f}")
val.add("s152-ag-n", str(AGR["adatoms"]))
val.add("s152-ag-T", f"{AGR['T']:.1f}")
val.add("s152-ag-meff", f"{AGS['m_eff_over_m_e']:.2f}")
val.add("s152-ag-year", str(AG_YEAR))
val.add("s152-ag-ell-a", f"{AGE['semi_major_axis']:.1f}")           # 6.8 nm
val.add("s152-ag-ell-ecc", f"{AGE['eccentricity']:.1f}")            # 0.5
val.add("s152-ag-bot", f"{-AGS['E0']:.0f}")                         # 65 meV
AG_UNIT = addv("s152-ag-unit", HB2M / AGS["m_eff_over_m_e"] / AGR["radius"] ** 2 * 1e3, 3)  # 4.48 meV
assert abs(AG_UNIT - 4.48) < 0.005
val.add("s152-ag-low", sig(float(f"{Z0[0]:.3f}") ** 2 * AG_UNIT, 3))  # 25.9 meV
val.add("s152-ag-ratio", sig(AG_UNIT / UNIT_P, 2))                  # 2.3 times the IBM unit
Z1 = jn_zeros(1, 1)[0]
val.add("s152-z11", f"{Z1:.3f}")                                    # 3.832
AG_SECOND = float(val.add("s152-ag-second", sig(float(f"{Z1:.3f}") ** 2 * AG_UNIT, 3)))  # 65.8 meV
assert abs(AG_SECOND - (-AGS["E0"])) < 1.0                          # within 1 meV of E_F
# Fermi wavelength on Ag(111), from E0 and m_eff (the paper quotes about 7.8 nm at -6 meV)
AG_LAMF = 2 * math.pi / math.sqrt(AGS["m_eff_over_m_e"] * (-AGS["E0"] / 1000.0) / HB2M)
AG_LAMF_P = float(val.add("s152-ag-lamf", sig(AG_LAMF, 2)))        # 7.4 nm
val.add("s152-ag-across", sig(2 * AGR["radius"] / AG_LAMF_P, 2))    # 1.2 wavelengths
# the order-1 level: density J1(z11 r/r0)^2 vanishes at the center, largest where J1' = 0
from scipy.special import jnp_zeros  # noqa: E402
AG_RMAX = jnp_zeros(1, 1)[0] / Z1 * AGR["radius"]                   # 2.16 nm
val.add("s152-ag-rmax", sig(AG_RMAX, 2))                            # 2.2 nm (radius has two figures)

# Figure 2: density of the surface electrons near E_F in the circular box ---------------
GAMMA = 0.020                                                       # eV, half-width (chosen)
val.add("s152-f2-gamma", f"{GAMMA * 1e3:.0f}")
rr = np.linspace(0, R0, 601)


def ldos(r):
    tot = np.zeros_like(r)
    for l in range(0, 45):
        for z in jn_zeros(l, 25):
            e_ = UNIT * z ** 2                                       # eV above the band bottom
            w = (GAMMA / math.pi) / ((e_ - BOT) ** 2 + GAMMA ** 2)
            dens = jv(l, z * r / R0) ** 2 / (math.pi * R0 ** 2 * jv(l + 1, z) ** 2)
            tot += (1 if l == 0 else 2) * w * dens
    return tot


rho = ldos(rr)
# average over the disk area
avg = np.trapezoid(rho * 2 * np.pi * rr, rr) / (np.pi * R0 ** 2)
rho_rel = rho / avg
# ring maxima (local maxima of the radial profile, away from the rim)
imax = [i for i in range(1, len(rr) - 1) if rho_rel[i] > rho_rel[i - 1] and rho_rel[i] > rho_rel[i + 1]]
rmax = rr[imax]
spac = np.diff(rmax)
val.add("s152-f2-nrings", str(len(rmax)))
val.add("s152-f2-spacing", sig(float(np.mean(spac[1:])) if len(spac) > 1 else float(spac[0]), 2))
val.add("s152-f2-center", sig(rho_rel[0], 2))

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
on2 = float(f"{GAP_BULK + c2:.1f}")                                 # 2.1 eV (1.8 has one decimal)
val.add("s152-p3-on2", f"{on2:.1f}")                                # 2.1
val.add("s152-p3-lam1", sig(HC_P / P3_ON, 2))                       # 520 nm
val.add("s152-p3-lam2", sig(HC_P / on2, 2))                         # 590 nm
# P (gap): 0.2 nm wider at 5 eV
val.add("s152-p4-step", "0.2")
xg = float(f"{2 * K5 * 0.2:.2f}")
val.add("s152-p4-x", f"{xg:.2f}")                                   # 4.60
val.add("s152-p4-f", sig(math.exp(-xg), 2))                         # 0.010
val.add("s152-p4-sq", sig((1 / F5) ** 2, 2))                        # 0.010
# P (mass): V0 - E = 0.5 eV (chosen), electron through 1.0 nm
P5_DV, P5_D = 0.5, 1.0
val.add("s152-p5-dv", "0.5")
val.add("s152-p5-d", "1.0")
val.add("s152-p5-sq", sig(P5_DV / HB2M_P, 3))                      # 13.1 nm-2
k_e = addv("s152-p5-ke", math.sqrt(P5_DV / HB2M_P), 3)             # 3.62 nm-1
xe = float(f"{2 * k_e * P5_D:.2f}")
val.add("s152-p5-xe", f"{xe:.2f}")                                  # 7.24
add_sci("s152-p5-tre", math.exp(-xe), 2)                            # 7.2e-4
k_h = addv("s152-p5-kh", RH * k_e, 3)                               # 155 nm-1
val.add("s152-p5-dh", sig(P5_D / RH * 1000, 2))                     # 23 pm (1.0 nm has two figures)
xh = float(sig(2 * k_h * P5_D, 3))
val.add("s152-p5-xh", sig(xh, 3))                                   # 310
# e^-310 is below most calculators' range: convert to base 10, e^-x = 10^(-x/ln 10) (Eq. 0.3)
LN10_P = float(val.add("s152-ln10", sig(math.log(10), 5)))         # 2.3026
lg = float(f"{-xh / LN10_P:.2f}")                                   # -134.63
ex = math.floor(lg)
val.add("s152-p5-lg", f"{lg:.2f}".replace("-", ""))                 # 134.63 (sign in the text)
val.add("s152-p5-frac", f"{lg - ex:.2f}")                           # 0.37
val.add("s152-p5-trh-m", sig(10 ** float(f"{lg - ex:.2f}"), 2))    # 2.3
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
a1 = float(sig(EA_KJ * 1e3 / RP, 4))
val.add("s152-p6-a1", sig(EA_KJ * 1e3 / RP, 4))                     # 1058 K
l1 = float(sig(a1 * INV_P, 3))
val.add("s152-p6-l1", sig(a1 * INV_P, 3))                           # 0.112
val.add("s152-p6-f1", sig(math.exp(l1), 3))                         # 1.12
val.add("s152-p6-ea2", "50")
a2 = float(sig(50e3 / RP, 4))
val.add("s152-p6-a2", sig(50e3 / RP, 4))                            # 6014 K
l2 = float(sig(a2 * INV_P, 3))
val.add("s152-p6-l2", sig(a2 * INV_P, 3))                           # 0.634
val.add("s152-p6-f2", sig(math.exp(l2), 3))                         # 1.89
val.add("s152-p6-kcal-step", sig(WT["Ea_H"] * CAL, 3))              # 8.79 before rounding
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
inv121 = 1 / STRETCH ** 2
val.add("s152-c3-inv", f"{inv121:.3f}")                             # 0.826
for key, (a, b, cz) in (("a", (9, 4, 1)), ("b", (9, 1, 4)), ("c", (4, 1, 9))):
    val.add(f"s152-c3-{key}", f"{a + b + cz * float(f'{inv121:.3f}'):.2f}")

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
# one wavelength marked on each side
ylam = -2.25
for x0 in (-1.9, 0.62):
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
    "Graph of a wave meeting a barrier: it oscillates on the left, decays inside the barrier and "
    "leaves on the right smaller but with the same wavelength."))
assert len(dict(val.items)["s152-fig1-alt"]) <= 150
XL_TXT = f"{XL:.0f}".replace("-", "−")                       # true minus in literal text
val.add("s152-fig1-long", (
    f"The horizontal axis shows the position from {XL_TXT} to {XR:.1f} nanometers and the vertical "
    f"axis the real part of the wavefunction, for an incident wave of amplitude 1. A shaded band "
    f"from 0 to {F1_D:.1f} nanometers marks the barrier, {F1_V0:.0f} electronvolts high, met by an "
    f"electron of {F1_E:.0f} electronvolts. Left of the barrier the curve is a regular wave of "
    f"wavelength {sig(lam1, 2)} nanometers and amplitude about {sig(amp_left, 2)}, the sum of the "
    f"incident and the reflected wave. Inside the barrier it does not oscillate but bends smoothly "
    f"toward zero. Right of the barrier it is again a regular wave with the same wavelength, marked "
    f"by arrows on both sides, but with an amplitude of only {sig(abs(t_), 2)}; the fraction that "
    f"gets through is {sig(TRANS, 2)}."))

# Figure 2 ------------------------------------------------------------------------------
cmap = LinearSegmentedColormap.from_list("garnet1", ["#FFFFFF", GARNET])
fig = plt.figure(figsize=(3.25, 4.15))
axm = fig.add_axes([0.16, 0.42, 0.68, 0.56])
axp = fig.add_axes([0.16, 0.08, 0.80, 0.25])
n = 401
gx = np.linspace(-R0 * 1.12, R0 * 1.12, n)
GX, GY = np.meshgrid(gx, gx)
GR = np.hypot(GX, GY)
img = np.interp(GR, rr, rho_rel, right=np.nan)
img = np.where(GR <= R0, img, np.nan)
axm.imshow(img, extent=[gx[0], gx[-1], gx[0], gx[-1]], origin="lower", cmap=cmap,
           vmin=0, vmax=float(np.nanmax(img)), interpolation="bilinear")
ang = np.linspace(0, 2 * np.pi, N_FE, endpoint=False)
axm.plot(R0 * np.cos(ang), R0 * np.sin(ang), "o", ms=2.6, color=SLATE, mec=SLATE)
axm.plot([-R0, R0], [0, 0], color=NAVY, lw=0.6, ls=(0, (1.2, 1.6)))
axm.set_aspect("equal")
axm.set_xlim(gx[0], gx[-1])
axm.set_ylim(gx[0], gx[-1])
axm.set_xlabel("Position, $x$/nm", labelpad=1)
axm.set_ylabel("Position, $y$/nm", labelpad=1)
axm.text(0.02, 0.98, "(a)", fontsize=8, ha="left", va="top", transform=axm.transAxes)
rr_full = np.concatenate([-rr[::-1], rr[1:]])
rho_full = np.concatenate([rho_rel[::-1], rho_rel[1:]])
axp.plot(rr_full, rho_full, color=GARNET, lw=1.3)
axp.axhline(1, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
axp.set_xlim(-R0 * 1.12, R0 * 1.12)
axp.set_ylim(0, float(np.max(rho_rel)) * 1.12)
axp.set_xlabel("Distance from the center along the diameter, $x$/nm", labelpad=1)
axp.set_ylabel("Relative\ndensity", labelpad=1)
axp.text(0.025, 0.95, "(b)", fontsize=8, ha="left", va="top", transform=axp.transAxes)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_02_corral." + ext))
if len(sys.argv) > 2 and sys.argv[1] == "--png":
    fig.savefig(os.path.join(sys.argv[2], "s152_corral.png"), dpi=200)
plt.close(fig)
with open(os.path.join(FIG, "ch15_02_corral.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["r/nm (distance from the center)", "density near the Fermi energy relative to its average"])
    for rv in np.arange(0, R0 + 1e-9, 0.25):
        wtr.writerow([f"{rv:.2f}", f"{np.interp(rv, rr, rho_rel):.3f}"])

rings_txt = ", ".join(f"{v:.1f}" for v in rmax)
SPACING = sig(float(np.mean(spac[1:])), 2)
assert SPACING == sig(LAMF_P / 2, 2)                                # the ring spacing is half of lambda_F
val.add("s152-fig2-alt", (
    "Computed map and profile of electrons in a circular box the size of the IBM corral: "
    f"concentric rings of high density, about {SPACING} nanometers apart."))
assert len(dict(val.items)["s152-fig2-alt"]) <= 150
val.add("s152-fig2-long", (
    f"Panel a is a map of a disk of radius {R0:.2f} nanometers, the radius of the IBM corral, with "
    f"{N_FE} dots on the rim marking where the iron atoms stand. The color runs from white for low "
    f"to garnet for high density, and the density forms concentric rings. A dotted line marks the diameter along which panel b is drawn. Panel b "
    f"shows the density along that diameter, from −{R0:.2f} to {R0:.2f} nanometers, relative to "
    f"its average over the disk (dotted line at 1). It has a tall peak at the center, "
    f"{sig(rho_rel[0], 2)} times the average, and further maxima at {rings_txt} nanometers from "
    f"the center, about {SPACING} nanometers apart, and falls to zero at the rim. The density is "
    f"computed for surface electrons of effective mass {MEFF:.2f} times the electron mass at the "
    f"Fermi energy, {-CU['E0']:.0f} millielectronvolts above the band bottom, with each level "
    f"broadened by {GAMMA * 1e3:.0f} millielectronvolts."))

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
print("corral: unit %.4f meV, low %.3f meV, lamF %.3f nm, kFr0 %.2f, states below EF %d" %
      (UNIT * 1e3, Z0[0] ** 2 * UNIT * 1e3, LAMF, kFr0, count))
print("fig2 ring maxima (nm):", rings_txt, "spacing", spac)
print("ag: unit %.3f meV, low %.2f meV, kFr0 %.2f" % (
    HB2M / AGS["m_eff_over_m_e"] / AGR["radius"] ** 2 * 1e3,
    Z0[0] ** 2 * HB2M / AGS["m_eff_over_m_e"] / AGR["radius"] ** 2 * 1e3,
    AGR["radius"] * math.sqrt(AGS["m_eff_over_m_e"] * 0.065 / HB2M)))
