"""Section 15.1 The particle in a box: every number, both figures.

Writes compute/out/ch15_01.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch15_01_{levels,classical}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, e, k_B, m_e, N_A; materials.cyanine_dyes.oxacarbocyanine_series_photochemcad
  (lambda_max of the three dyes); species.C40H56.uv_vis_absorption_hexane_photochemcad (and the
  count of conjugated C=C in the key's _name); species.C6H6.bond_length_CC_cccbdb (stored in
  angstrom, converted to pm and nm here, never printed in angstrom); species.N2.molar_mass;
  species.He.molar_mass; materials.visible_light.wavelength_range_nasa;
  standards.T_conventional (298.15 K, printed as 298 K).

Model choices (said so in the text): the conjugated path of an oxacarbocyanine runs N-C-(CH)k-C-N,
k = 3, 5, 7, so it has k + 4 atoms and k + 5 pi electrons (one per carbon, three from the two
nitrogens); the box is the path plus one bond length beyond each nitrogen, L = N d, with d the
benzene C-C bond. beta-carotene by the same rule: 2 x 11 = 22 carbons, 22 pi electrons, the 21 bonds
of the chain plus one beyond each end, L = 23 d (editor, 2026-11-14; the draft had 22 d).
Chosen sizes: an electron in a box 1 nm long (Quick example), a nitrogen molecule in a flask 1 cm
wide at 298 K, n = 20 for Figure 2; Practice items 0.500 nm and a helium atom in a box 30 cm long.

Registry-check findings (work/ch15/flags_registry.json, N1-N8): none touches the values used here
(N1 CO history, N2 lipoxygenase, N3 corral affiliation, N4 nuclides note, N5 CO wavelength, N6 H2/D2
trailing zeros, N7 STM locator, N8 hydrogen tunneling). The cyanine and beta-carotene entries were
verified by the checker (maxima 484.99, 581.99, 687.49, 450.99 nm); the stored maxima are used as
stored. Nothing here is handled differently because of a flag.

Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts below check this.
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

H = const("h")
C = const("c")
E = const("e")
KB = const("k_B")
ME = const("m_e")
NA = const("N_A")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch15_01")


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    """Add key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def same(a, b, n):
    """Two values agree when rounded to n significant figures."""
    assert sig(a, n) == sig(b, n), (a, b, n, sig(a, n), sig(b, n))


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
DYES = DATA["materials"]["cyanine_dyes"]["oxacarbocyanine_series_photochemcad"]["value"]
assert [r["chain_carbons"] for r in DYES] == [3, 5, 7]
LAM = {r["chain_carbons"]: r["lambda_max"] for r in DYES}                 # nm, ethanol
BC = species("C40H56", "uv_vis_absorption_hexane_photochemcad")["lambda_max"]   # nm, hexane
BC_CC = int(re.search(r"(\d+) conjugated C=C", DATA["species"]["C40H56"]["_name"]).group(1))
D_CC_A = species("C6H6", "bond_length_CC_cccbdb")                         # angstrom
D_CC = D_CC_A * 1e-10                                                     # m
M_N2 = species("N2", "molar_mass") * 1e-3 / NA                            # kg per molecule
VIS = DATA["materials"]["visible_light"]["wavelength_range_nasa"]["value"]
T_ROOM = float(sig(DATA["standards"]["T_conventional"]["value"], 3))     # 298 K (25 degC)
WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine"}                                                       # counts below ten in words
EV = E                                                                    # J per eV
C0 = H ** 2 / (8 * ME)                                                    # J m2, h^2/8m_e


def e_box(n, m, L):
    """Energy of level n of a particle of mass m in a box of length L (J)."""
    return n ** 2 * H ** 2 / (8 * m * L ** 2)


# printed constants (four figures where a step prints them)
val.add("s151-h-m", sig(H / 1e-34, 4))
val.add("s151-me-m", sig(ME / 1e-31, 4))
val.add("s151-c-m", sig(C / 1e8, 4))
val.add("s151-e-m", sig(E / 1e-19, 4))
val.add("s151-NA-m", sig(NA / 1e23, 4))
H_P, ME_P, C_P, E_P, NA_P = (float(sig(H / 1e-34, 4)) * 1e-34, float(sig(ME / 1e-31, 4)) * 1e-31,
                             float(sig(C / 1e8, 4)) * 1e8, float(sig(E / 1e-19, 4)) * 1e-19,
                             float(sig(NA / 1e23, 4)) * 1e23)

# ---------------------------------------------------------------------------------------
# Lead: the three dyes
# ---------------------------------------------------------------------------------------
for k in (3, 5, 7):
    val.add(f"s151-lam-c{k}", f"{LAM[k]:.1f}")
val.add("s151-step-35", f"{LAM[5] - LAM[3]:.1f}")
val.add("s151-step-57", f"{LAM[7] - LAM[5]:.1f}")
val.add("s151-vis-lo", str(VIS[0]))
val.add("s151-vis-hi", str(VIS[1]))
assert VIS[0] < LAM[3] < LAM[7] < VIS[1]

# ---------------------------------------------------------------------------------------
# Quick example: an electron in a box 1 nm long (chosen), against k_BT at 298 K
# ---------------------------------------------------------------------------------------
L_QE = 1e-9
val.add("s151-qe-L", "1")
val.add("s151-T", "298")
val.add("s151-theta", "25")
E1_QE = e_box(1, ME, L_QE)
E1J = add_sci("s151-qe-E1J", E1_QE, 3)                                     # 6.02e-20 J
E1eV = addv("s151-qe-E1", E1_QE / EV, 3)                                  # 0.376 eV
same(E1J / E_P, E1eV, 3)                                                  # printed J -> printed eV
same(H_P ** 2 / (8 * ME_P * L_QE ** 2), E1J, 3)                           # printed inputs
# k_BT at 298 K in meV, as 14.4 and 16.1 print it (chapter editor, flag C22)
kT_meV = addv("s151-qe-kT", KB * T_ROOM / EV * 1e3, 3)                    # 25.7 meV
kT_eV = kT_meV / 1e3
val.add("s151-qe-ratio", sig(E1eV / kT_eV, 2))                            # about 15
same(E1eV / kT_eV, E1_QE / (KB * T_ROOM), 2)
val.add("s151-qe-gap", sig(3 * E1eV, 3))                                  # E2 - E1 = 3 E1
same(3 * E1eV, 3 * E1_QE / EV, 3)
# the uncertainty bound of 14.4 (Delta x <= L/2): hbar^2/2mL^2 = E1/pi^2 for this electron,
# against k_BT (1.5, as 14.4's prc-ch14-unc-electron finds; chapter editor, flag C1)
val.add("s151-ub-ratio", sig(E1eV / math.pi ** 2 / kT_eV, 2))
same(E1eV / math.pi ** 2 / kT_eV, E1_QE / math.pi ** 2 / (KB * T_ROOM), 2)
assert sig(E1eV / math.pi ** 2 / kT_eV, 2) == "1.5"

# Misconception: the electron's root-mean-square speed at absolute zero, <p^2>^(1/2)/m_e = h/2m_eL
v_rms0 = H / (2 * ME * L_QE)
add_sci("s151-mc-v", v_rms0, 3)                                           # 3.64e5 m s-1

# ---------------------------------------------------------------------------------------
# Correspondence: N2 in a flask 1 cm wide at 298 K
# ---------------------------------------------------------------------------------------
L_FL = 0.01
val.add("s151-n2-L", "1")
val.add("s151-n2-M", sig(species("N2", "molar_mass"), 4))                 # 28.01 g mol-1
m_n2 = add_sci("s151-n2-m", M_N2, 3)                                      # 4.65e-26 kg
E1_N2 = e_box(1, M_N2, L_FL)
E1n2 = add_sci("s151-n2-E1", E1_N2, 3)                                    # 1.18e-38 J
same(H_P ** 2 / (8 * m_n2 * L_FL ** 2), E1n2, 3)
half_kT = add_sci("s151-n2-kT", 0.5 * KB * T_ROOM, 3)                     # 2.06e-21 J
n_th = add_sci("s151-n2-n", math.sqrt(half_kT / E1n2), 2)                 # 4.2e8
same(math.sqrt(0.5 * KB * T_ROOM / E1_N2), n_th, 2)
add_sci("s151-n2-gap", 2 / n_th, 2)                                       # (2n+1)/n^2 ~ 2/n
same(2 / n_th, (2 * math.sqrt(0.5 * KB * T_ROOM / E1_N2) + 1) / (0.5 * KB * T_ROOM / E1_N2), 2)
N_FIG2 = 20
val.add("s151-fig2-n", str(N_FIG2))


def p_stretch(n, a, b):
    """Probability between a and b (fractions of L) in state n."""
    return (b - a) - (math.sin(2 * n * math.pi * b) - math.sin(2 * n * math.pi * a)) / (2 * n * math.pi)


# Largest departure of the share of any stretch from the classical (b - a): 1/(n pi). It is reached
# for n = 1 by the middle half (0.818 against 0.5); for n = 20 it is 0.016.
val.add("s151-dv-1", sig(1 / math.pi, 2))                                 # 0.32
val.add("s151-dv-20", sig(1 / (N_FIG2 * math.pi), 2))                     # 0.016
assert abs(p_stretch(1, 0.25, 0.75) - 0.5 - 1 / math.pi) < 1e-12
grid = np.linspace(0, 1, 401)
worst = max(abs(p_stretch(N_FIG2, a, b) - (b - a)) for a in grid for b in grid if b > a)
assert worst <= 1 / (N_FIG2 * math.pi) + 1e-12

# Mass dependence: proton against electron in the same box
MP = const("m_p")
val.add("s151-mpme", str(int(sig(MP / ME, 4))))                           # 1836 (ungrouped, as 14.1)
# Uncertainty bound hbar^2/2mL^2 against E1 = h^2/8mL^2: the factor pi^2
val.add("s151-fp", sig(math.pi ** 2, 1))                                  # about 10

# ---------------------------------------------------------------------------------------
# Free-electron model of the dyes (Worked example, Your turn, Table 1, Practice item)
# ---------------------------------------------------------------------------------------
val.add("s151-d-pm", sig(D_CC * 1e12, 4))                                 # 139.7 pm
D_P = float(sig(D_CC * 1e12, 4)) * 1e-12


def dye(k):
    """Model for the dye with k methine carbons: atoms, electrons, L, gap, wavelength."""
    atoms = k + 4
    N = k + 5
    L = N * D_CC
    dE = (N + 1) * C0 / L ** 2
    return dict(atoms=atoms, N=N, L=L, dE=dE, lam=H * C / dE)


MODEL = {k: dye(k) for k in (3, 5, 7)}
assert [MODEL[k]["N"] for k in (3, 5, 7)] == [8, 10, 12]
for k in (3, 5, 7):
    m = MODEL[k]
    val.add(f"s151-tab-c{k}-k", str(k))
    val.add(f"s151-tab-c{k}-N", str(m["N"]))
    val.add(f"s151-tab-c{k}-L", sig(m["L"] * 1e9, 4))                     # nm
    val.add(f"s151-tab-c{k}-calc", sig(m["lam"] * 1e9, 3))                # nm
    val.add(f"s151-tab-c{k}-meas", f"{LAM[k]:.1f}")
lam_c = {k: float(sig(MODEL[k]["lam"] * 1e9, 3)) for k in (3, 5, 7)}
val.add("s151-mstep-35", sig(lam_c[5] - lam_c[3], 3))                     # 127
val.add("s151-mstep-57", sig(lam_c[7] - lam_c[5], 3))                     # 128
dev = {k: 100 * (lam_c[k] - LAM[k]) / LAM[k] for k in (3, 5, 7)}
val.add("s151-dev-max", sig(max(abs(d) for d in dev.values()), 1))         # within about 6 percent
val.add("s151-gap-c3", sig(MODEL[3]["dE"] / EV, 3))                       # 2.71 eV
val.add("s151-gap-c7", sig(MODEL[7]["dE"] / EV, 3))                       # 1.74 eV
val.add("s151-vis-Ehi", sig(H * C / (VIS[0] * 1e-9) / EV, 3))             # 3.26 eV
val.add("s151-vis-Elo", sig(H * C / (VIS[1] * 1e-9) / EV, 3))             # 1.77 eV
val.add("s151-c3-atoms", WORDS[MODEL[3]["atoms"]])                        # seven atoms on the path
val.add("s151-c3-C", WORDS[MODEL[3]["atoms"] - 2])                        # five carbons
val.add("s151-c3-bonds", WORDS[MODEL[3]["atoms"] - 1])                    # six bonds between them
val.add("s151-c3-Nw", WORDS[MODEL[3]["atoms"] + 1])                       # plus two: eight = N
assert MODEL[3]["atoms"] + 1 == MODEL[3]["N"]
# a chain with a single CH group, by the same model (ultraviolet)
lam_c1 = addv("s151-lam-c1", dye(1)["lam"] * 1e9, 3)                      # 331 nm
assert lam_c1 < VIS[0]

# Worked example: the pentamethine dye
m5 = MODEL[5]
val.add("s151-ex-N", str(m5["N"]))
val.add("s151-ex-nH", str(m5["N"] // 2))
val.add("s151-ex-nL", str(m5["N"] // 2 + 1))
val.add("s151-ex-Np1", str(m5["N"] + 1))
val.add("s151-ex-L-pm", sig(m5["N"] * D_P * 1e12, 4))                     # 1397 pm
L5 = float(val.add("s151-ex-L-nm", sig(m5["L"] * 1e9, 4))) * 1e-9         # 1.397 nm
C0P = add_sci("s151-ex-c0", C0, 4)                                        # 6.025e-38 J m2
same(H_P ** 2 / (8 * ME_P), C0P, 4)
dE5 = add_sci("s151-ex-dE", m5["dE"], 4)                                  # 3.396e-19 J
same((m5["N"] + 1) * C0P / L5 ** 2, dE5, 4)
dE5eV = addv("s151-ex-dEeV", m5["dE"] / EV, 3)                            # 2.12 eV
same(dE5 / E_P, dE5eV, 3)
# hc printed once in the chapter's form, 1239.8 eV nm, as 13.2 and 15.2 (chapter editor, flag C10)
hcP = float(val.add("s151-hc", sig(H * C / EV * 1e9, 5)))                 # 1239.8 eV nm
lam5 = addv("s151-ex-lam", hcP / dE5eV, 3)                                # 585 nm, from printed eV
same(lam5, m5["lam"] * 1e9, 3)
val.add("s151-ex-meas", f"{LAM[5]:.1f}")
val.add("s151-ex-dev", sig(100 * (lam5 - LAM[5]) / LAM[5], 2))            # 0.52 percent above
assert lam5 > LAM[5]
val.add("s151-yt-N", str(MODEL[7]["N"]))
val.add("s151-yt-lam", sig(MODEL[7]["lam"] * 1e9, 3))
val.add("s151-yt-meas", f"{LAM[7]:.1f}")

# beta-carotene with the same model: the dyes' rule (the bonds of the path plus one bond length
# beyond each end atom) gives 21 + 2 = 23 bond lengths for a 22-carbon chain
N_BC = 2 * BC_CC
NB_BC = (N_BC - 1) + 2
L_BC = NB_BC * D_CC
lam_bc = H * C / ((N_BC + 1) * C0 / L_BC ** 2)
val.add("s151-bc-cc", str(BC_CC))
val.add("s151-bc-N", str(N_BC))
val.add("s151-bc-bonds", str(N_BC - 1))                                   # 21 bonds in the chain
val.add("s151-bc-nb", str(NB_BC))                                         # 23 bond lengths
val.add("s151-bc-L", sig(L_BC * 1e9, 3))                                  # 3.21 nm
val.add("s151-bc-lam", sig(lam_bc * 1e9, 3))                              # 1480 nm (ungrouped)
assert 1000 <= lam_bc * 1e9 < 2500                                        # near infrared
val.add("s151-bc-meas", f"{BC:.1f}")
val.add("s151-bc-ratio", sig(lam_bc * 1e9 / BC, 2))                       # 3.3

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P: an electron in a box 0.500 nm long (chosen)
L_P1 = 0.500e-9
val.add("s151-p1-L", "0.500")
p1 = [e_box(n, ME, L_P1) / EV for n in (1, 2, 3)]
p1E1J = add_sci("s151-p1-E1J", e_box(1, ME, L_P1), 4)                    # 2.410e-19 J
same(H_P ** 2 / (8 * ME_P * L_P1 ** 2), p1E1J, 4)
p1E1 = addv("s151-p1-E1", p1[0], 4)                                       # 1.504 eV (one guard digit)
same(p1E1J / E_P, p1E1, 4)
# v2 (PC-031, D24): E2, E3, Delta E and the wavelength from the unrounded E1, rounded once; E1
# prints with one guard digit so that 4E1, 9E1 and 3E1 reproduce them (v1: 6.00 eV, 4.50 eV, 276 nm)
val.add("s151-p1-E2", sig(p1[1], 3))                                      # 6.02 eV
val.add("s151-p1-E3", sig(p1[2], 3))                                      # 13.5 eV
p1dE = float(val.add("s151-p1-dE", sig(p1[1] - p1[0], 3)))                 # 4.51 eV
p1lam = addv("s151-p1-lam", H * C / ((p1[1] - p1[0]) * EV) * 1e9, 3)      # 275 nm
for k_, x_ in (("E2", 4 * p1E1), ("E3", 9 * p1E1), ("dE", 3 * p1E1)):     # the printed steps
    assert sig(x_, 3) == dict(val.items)["s151-p1-" + k_], k_
same(hcP / p1dE, p1lam, 3)
assert p1lam < VIS[0]                                                     # ultraviolet

# P (Math skill): probability in the middle third for n = 1 and n = 2


def p_third(n):
    a, b = 1 / 3, 2 / 3
    return (b - a) - (math.sin(2 * n * math.pi * b) - math.sin(2 * n * math.pi * a)) / (2 * n * math.pi)


val.add("s151-p2-P1", sig(p_third(1), 4))                                 # 0.6090
val.add("s151-p2-P2", sig(p_third(2), 4))                                 # 0.1955
val.add("s151-p2-cl", sig(1 / 3, 4))                                      # 0.3333
val.add("s151-p2-s1", sig(math.sqrt(3) / (2 * math.pi), 4))               # sqrt3/2pi = 0.2757
val.add("s151-p2-s2", sig(math.sqrt(3) / (4 * math.pi), 4))               # sqrt3/4pi = 0.1378
same(float(sig(1 / 3, 4)) + float(sig(math.sqrt(3) / (2 * math.pi), 4)), p_third(1), 4)
same(float(sig(1 / 3, 4)) - float(sig(math.sqrt(3) / (4 * math.pi), 4)), p_third(2), 4)

# P: the trimethine dye with a box that ends at the nitrogens (no end allowance): the six bonds of
# the seven-atom path, L = 6 d, instead of L = N d = 8 d (the Table 15.1 value is 458 nm)
m3 = MODEL[3]
nb_end = m3["atoms"] - 1                                                  # 6 bonds
val.add("s151-p4-N", str(m3["N"]))
val.add("s151-p4-Np1", str(m3["N"] + 1))
val.add("s151-p4-nb", WORDS[nb_end])                                      # six
val.add("s151-p4-nbd", str(nb_end))
L3pm = nb_end * float(sig(D_CC * 1e12, 4))                                # 6 x 139.7 pm, exact
val.add("s151-p4-L", f"{L3pm:.1f}")                                       # 838.2 pm (four figures)
dE3 = add_sci("s151-p4-dE", (m3["N"] + 1) * C0P / (L3pm * 1e-12) ** 2, 4)  # from printed
same(dE3, (m3["N"] + 1) * C0 / (nb_end * D_CC) ** 2, 4)
dE3eV = addv("s151-p4-dEeV", dE3 / E_P, 4)                                # eV, from printed J
lam3 = addv("s151-p4-lam", hcP / dE3eV, 3)                                # 257 nm
same(lam3, H * C / ((m3["N"] + 1) * C0 / (nb_end * D_CC) ** 2) * 1e9, 3)
assert lam3 < VIS[0]                                                      # ultraviolet

# P: the box length that beta-carotene's measured maximum would need
L_req = math.sqrt((N_BC + 1) * H * BC * 1e-9 / (8 * ME * C))
val.add("s151-p5-Np1", str(N_BC + 1))
Lreq = addv("s151-p5-L", L_req * 1e9, 3)                                  # 1.77 nm
LbcP = float(sig(L_BC * 1e9, 3))
val.add("s151-p5-ratio", sig(Lreq / LbcP, 2))                             # 0.55 of the 23-bond box
val.add("s151-p5-bonds", sig(Lreq / (D_P * 1e9), 2))                      # about 13 bond lengths
add_sci("s151-p5-num", (N_BC + 1) * H * BC * 1e-9, 4)
add_sci("s151-p5-den", 8 * ME * C, 4)
same(math.sqrt((N_BC + 1) * H_P * BC * 1e-9 / (8 * ME_P * C_P)) * 1e9, Lreq, 3)

# P: the box length at which E1 equals k_BT at 298 K; the factor for a tenfold lower E1
kT = KB * T_ROOM
kTJ = add_sci("s151-p6-kT", kT, 4)                                        # 4.114e-21 J, as 15.3 (flag C22)
L_th = H / math.sqrt(8 * ME * kT)
Lth = addv("s151-p6-L", L_th * 1e9, 3)                                    # 3.83 nm
same(H_P / math.sqrt(8 * ME_P * kTJ) * 1e9, Lth, 3)
val.add("s151-p6-f", sig(math.sqrt(10), 3))                               # 3.16

# P (correspondence; replaces the H2-in-a-pore item, which repeated 14.4): a helium atom in a
# balloon, its motion along one diameter as a box exactly 30 cm long (chosen), at 298 K
L_HE = 0.30
val.add("s151-p7-Lcm", "30")
val.add("s151-p7-Lm", "0.30")
MHE = float(val.add("s151-p7-M", sig(species("He", "molar_mass"), 4)))    # 4.003 g mol-1, as 1.1
mhe = add_sci("s151-p7-m", MHE * 1e-3 / NA_P, 3)                           # 6.65e-27 kg
same(MHE * 1e-3 / NA_P, species("He", "molar_mass") * 1e-3 / NA, 3)
E1he = add_sci("s151-p7-E1", H_P ** 2 / (8 * mhe * L_HE ** 2), 3)         # 9.17e-41 J, from printed
E1he_x = e_box(1, species("He", "molar_mass") * 1e-3 / NA, L_HE)           # 9.18e-41 J unrounded
assert abs(E1he / E1he_x - 1) < 2e-3
# v2 (PC-031, D24): n, the gap, the hump width and the count per wavelength from the unrounded n,
# rounded once; n prints with one guard digit (v1: 4.7e9, 4.3e-10, 64 pm, 5.9e3 from the printed n)
n_he_x = math.sqrt(0.5 * KB * T_ROOM / E1he_x)                            # 4.735e9
n_he = add_sci("s151-p7-n", n_he_x, 3)                                    # 4.74e9, with 1/2 k_BT
same(math.sqrt(half_kT / E1he), n_he, 3)                                  # the printed step
gap_he = add_sci("s151-p7-gap", 2 / n_he_x, 2)                            # 4.2e-10
same(2 / n_he, gap_he, 2)
w_he = add_sci("s151-p7-w", L_HE / n_he_x, 2)                             # 6.3e-11 m
same(L_HE / n_he, w_he, 2)
val.add("s151-p7-wpm", sig(L_HE / n_he_x * 1e12, 2))                      # 63 pm
vis_he = add_sci("s151-p7-vis", VIS[0] * 1e-9 / (L_HE / n_he_x), 2)       # 380 nm is 6.0e3 humps
same(VIS[0] * 1e-9 / w_he, vis_he, 2)
assert L_HE / n_he < VIS[0] * 1e-9

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C: uncertainty product for n = 1
x2 = 1 / 3 - 1 / (2 * math.pi ** 2)                                       # <x^2>/L^2
dx = math.sqrt(x2 - 0.25)
x2P = addv("s151-c2-x2", x2, 4)                                           # 0.2827
dx2P = addv("s151-c2-dx2", x2P - 0.25, 3)                                 # 0.0327, from printed
dxP = addv("s151-c2-dx", dx, 4)                                           # 0.1808
same(math.sqrt(dx2P), dxP, 4)
val.add("s151-c2-prod", sig(dxP * math.pi, 3))                            # 0.568 (times hbar)
same(dxP * math.pi, dx * math.pi, 3)
val.add("s151-c2-excess", sig(100 * (float(sig(dxP * math.pi, 3)) / 0.5 - 1), 2))   # 14 percent

# C: the dye series, lambda = lambda0 N^2/(N+1), lambda0 = 8 m_e c d^2/h
lam0 = 8 * ME * C * D_CC ** 2 / H
l0 = addv("s151-c3-l0", lam0 * 1e9, 4)                                    # 64.35 nm
for N in (8, 10):
    f = (N + 2) ** 2 / (N + 3) - N ** 2 / (N + 1)
    fp = addv(f"s151-c3-f{N}", f, 4)
    st = addv(f"s151-c3-st{N}", l0 * fp, 4)
    same(st, lam0 * 1e9 * f, 4)
val.add("s151-c3-lim", sig(2 * l0, 4))                                    # 128.7 nm
same(float(sig(l0 * float(sig((8 + 2) ** 2 / (8 + 3) - 8 ** 2 / 9, 4)), 4)), lam_c[5] - lam_c[3], 3)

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
COLORS = [GARNET, BLUE, DGOLD, NAVY]
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]
xs = np.linspace(0, 1, 801)                                               # x/L

# Figure 1: levels n = 1-4 at heights n^2, each psi_n drawn on its own level ------------
AMP = 1.15                                                                # drawing scale of psi
fig, ax = plt.subplots(figsize=(3.25, 3.0))
ax.axvspan(-0.12, 0, color=GOLD_TINT, lw=0)
ax.axvspan(1, 1.12, color=GOLD_TINT, lw=0)
ax.plot([0, 0], [0, 18.2], color=SLATE, lw=1.4)
ax.plot([1, 1], [0, 18.2], color=SLATE, lw=1.4)
for n in (1, 2, 3, 4):
    En = n ** 2
    ax.plot([0, 1], [En, En], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
    psi = AMP * np.sin(n * np.pi * xs) / math.sqrt(2)                     # (L/2)^(1/2) psi_n, scaled
    ax.plot(xs, En + psi, color=COLORS[n - 1], lw=1.4, ls=DASHES[n - 1])
    for j in range(1, n):                                                 # interior nodes
        ax.plot([j / n], [En], "o", ms=3.0, mfc="white", mec=COLORS[n - 1], mew=1.0)
    ax.text(1.15, En, f"n = {n}", color=COLORS[n - 1], ha="left", va="center")
ax.set_xlim(-0.12, 1.42)
ax.set_ylim(0, 18.2)
ax.set_xticks([0, 0.5, 1])
ax.set_xticklabels(["0", "L/2", "L"])
ax.set_yticks([1, 4, 9, 16])
ax.set_xlabel("Position in the box, x")
ax.set_ylabel("Energy, E/(h²/8mL²)")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_01_levels." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch15_01_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/L", "ψ1 (L/2)^1/2", "ψ2 (L/2)^1/2", "ψ3 (L/2)^1/2", "ψ4 (L/2)^1/2"])
    for xx in np.arange(0, 1.0001, 0.05):
        wtr.writerow([f"{xx:.2f}"] + [f"{math.sin(n * math.pi * xx):.4f}" for n in (1, 2, 3, 4)])

val.add("s151-fig1-alt", (
    "Energy-level diagram of a particle in a box: levels at 1, 4, 9, and 16 units, each drawn with "
    "its wave, which has one more node per step."))
assert len(dict(val.items)["s151-fig1-alt"]) <= 150
val.add("s151-fig1-long", (
    "The horizontal axis is the position x across the box, from the wall at 0 through L/2 to the "
    "wall at L; shaded strips beyond the walls mark the region the particle cannot enter. The "
    "vertical axis is the energy in units of h²/8mL², from 0 to 18. Four dotted horizontal lines "
    "mark the levels n = 1 to 4 at 1, 4, 9, and 16 units, so the gaps grow as 3, 5, and 7 units. On "
    "each level its wavefunction is drawn as a sine wave that is zero at both walls: half a "
    "wavelength for n = 1 (solid), one full wavelength for n = 2 (dashed), one and a half for n = 3 "
    "(dash-dot), and two for n = 4 (dotted). Each curve's height is drawn to an arbitrary scale, "
    "separate from the energy axis. Open circles mark the nodes inside the box: none for "
    "n = 1, one at L/2 for n = 2, two at L/3 and 2L/3 for n = 3, and three at L/4, L/2, and 3L/4 "
    "for n = 4."))

# Figure 2: |psi_n|^2 L for n = 1 and n = 20, with the classical uniform density -------
fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.25, 3.5), sharex=True)
xs2 = np.linspace(0, 1, 4001)
for ax, n, col, ls, tag in ((a1, 1, GARNET, DASHES[0], "(a)"), (a2, N_FIG2, BLUE, DASHES[1], "(b)")):
    ax.plot(xs2, 2 * np.sin(n * np.pi * xs2) ** 2, color=col, lw=1.3 if n == 1 else 0.9, ls=ls)
    ax.plot([0, 1], [1, 1], color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)))
    ax.set_ylim(0, 2.45)
    ax.set_xlim(0, 1)
    ax.set_yticks([0, 1, 2])
    ax.text(0.015, 2.33, tag, ha="left", va="center", fontweight="bold")
    ax.text(0.10, 2.33, f"n = {n}", color=col, ha="left", va="center")
    ax.text(0.985, 2.33, "dotted: classical, 1/L", color=SLATEB, ha="right", va="center")
# one label for both panels, with the quantity named and the subscript n (build flag B2)
fig.supylabel("Probability density, |ψ$_n$|²L", fontsize=8, color=SLATE, x=0.02)
a2.set_xticks([0, 0.25, 0.5, 0.75, 1])
a2.set_xticklabels(["0", "L/4", "L/2", "3L/4", "L"])
a2.set_xlabel("Position in the box, x")
fig.subplots_adjust(hspace=0.12)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_01_classical." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch15_01_classical.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/L", "|ψ1|² L", f"|ψ{N_FIG2}|² L", "classical, 1"])
    for xx in np.arange(0, 1.0001, 0.0125):
        wtr.writerow([f"{xx:.4f}", f"{2 * math.sin(math.pi * xx) ** 2:.4f}",
                      f"{2 * math.sin(N_FIG2 * math.pi * xx) ** 2:.4f}", "1"])

val.add("s151-fig2-alt", (
    f"Two graphs of probability density across a box: for n = 1, one hump at the center; for "
    f"n = {N_FIG2}, fast ripples that average to the flat classical value."))
assert len(dict(val.items)["s151-fig2-alt"]) <= 150
val.add("s151-fig2-long", (
    "Both panels share a horizontal axis, the position x across the box from 0 to L, and plot the "
    "probability density times L, from 0 to 2, with a dotted horizontal line at 1 for the classical "
    "particle, which is equally likely to be anywhere in the box. Panel (a), n = 1: a single smooth "
    "hump, zero at both walls and 2 at the center, so the particle is found near the center twice "
    "as often as the classical particle and rarely near the walls. Panel (b), "
    f"n = {N_FIG2}, dashed: {N_FIG2} narrow humps of the same height 2, separated by {N_FIG2 - 1} zeros inside "
    "the box. Averaged over any interval wider than a few humps, the density lies close to the "
    "dotted line at 1."))

val.write()
print("ch15_01: %d values written" % len(val.items))
