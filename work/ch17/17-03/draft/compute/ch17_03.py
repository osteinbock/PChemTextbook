"""Section 17.3 Electron spin and the fine structure of spectra: every number, Figure 17.x
(levels) and its data.

Writes compute/out/ch17_03.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch17_03_levels.{pdf,svg,csv}.
The Stern-Gerlach schematic (figures/src/ch17_03_sg.tex) carries no numbers.

Registry inputs: constants h, c, e, m_e, epsilon_0, k_B, mu_B, g_e, alpha, R_inf (CODATA);
species.H.energy_levels_asd (fine-structure rows of n = 2 and 3 only, never the shell rows);
species.Na.energy_levels_asd and species.Na.d_lines_asd (A values); the Ag row of
atomic_data.ionization_energies_asd; history.stern-gerlach-1922, -cigar, -postcard.

How this script handles the registry check (work/ch17/flags_registry.json):
- N1 (sign of the spin moment): the moment is mu_z = g_e mu_B m_s with CODATA's negative g_e;
  the derive string of constants.mu_B is not used. Asserted below.
- N2 (shell rows of H): only the fine-structure rows (2s, 2p, 3p) are used; the bare-n rows
  never enter a number.
- N4 (shell-row A values are averages): only the per-line sodium A values are used.
- N7 (width of the split trace): the text says "about 0.1 to 0.2 mm", both widths of the paper.
- N8 (the 10 percent moment): attributed to a second paper that spring, not to the plate.
- N10 (cigar episode undated): told as Stern's later recollection, with no date.
- N3, N5, N6, N9, N11, N12 concern entries this section does not use.
Vacuum and air (Chapter 17 rule): every wavelength printed here is a vacuum wavelength computed
from the stored levels (1/wavenumber); the stored air wavelengths are only checked against them.
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch17_03")

H, C, E, ME = const("h"), const("c"), const("e"), const("m_e")
EPS0, KB = const("epsilon_0"), const("k_B")
MUB, GE, ALPHA, RINF = const("mu_B"), const("g_e"), const("alpha"), const("R_inf")
HBAR = H / (2 * math.pi)
HC_EV_CM = H * C * 100 / E          # eV per cm-1 (E = h c nu~, nu~ in cm-1)


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def level(sp, conf, J):
    for row in species(sp, "energy_levels_asd"):
        if row["conf"] == conf and row["J"] == J:
            return row["level"]
    raise KeyError((sp, conf, J))


def fmt(x, d):
    """Fixed-point string with d decimals (no grouping; LaTeX \\num groups thousands)."""
    return f"{x:.{d}f}"


# ---------------------------------------------------------------------------------------
# History (checked against the registry statements; the text prints these strings)
# ---------------------------------------------------------------------------------------
HIST = DATA["history"]
sg, cigar, card = (HIST[k]["statement"] for k in
                   ("stern-gerlach-1922", "stern-gerlach-cigar", "stern-gerlach-postcard"))
for phrase in ("February 7 to 8, 1922", "eight hours", "March 1, 1922", "two discrete beams",
               "no undeflected atoms", "Rostock", "had to be developed", "10 percent"):
    assert phrase in sg, phrase
assert "silver sulfide" in cigar and "cheap cigars" in cigar
assert "postcard" in card and "congratulating him" in card
assert "0.20 mm" in sg and "0.1 mm" in HIST["stern-gerlach-1922"]["note"]   # N7: two widths
val.add("s173-sg-night", "February 7 to 8, 1922")
val.add("s173-sg-year", "1922")
val.add("s173-sg-hours", "eight")
val.add("s173-sg-recv", "March 1, 1922")
val.add("s173-sg-wlo", "0.1")       # mm, width a of the 1922 paper (0.11 mm, N7)
val.add("s173-sg-whi", "0.2")       # mm, width b (0.20 mm)
val.add("s173-sg-pct", "10")        # moment = one Bohr magneton within about 10 percent (N8)
assert "length 1.1 mm" in sg
val.add("s173-sg-len", "1.1")       # mm, length of the split deposit (1922 paper)

# Silver: one electron outside closed shells, ground level 2S1/2
ag = [r for r in DATA["atomic_data"]["ionization_energies_asd"]["value"] if r["spectrum"] == "Ag I"][0]
assert ag["ground_level"] == "2S<1/2>" and ag["ground_shells"].endswith("4d10.5s")
val.add("s173-ag-Z", str(ag["Z"]))
val.add("s173-ag-core", str(ag["Z"] - 1))

# ---------------------------------------------------------------------------------------
# Spin and the magnetic moments
# ---------------------------------------------------------------------------------------
mub_calc = E * HBAR / (2 * ME)
assert abs(mub_calc / MUB - 1) < 1e-9
add_sci("s173-mub", MUB, 3)                        # 9.27e-24 J T-1
val.add("s173-mub-ev", sig(MUB / E * 1e5, 3))      # in 10^-5 eV T-1 (not printed unless needed)
val.add("s173-spin-mag", sig(math.sqrt(0.75), 3))  # (s(s+1))^1/2 = 0.866
val.add("s173-spin-angle", sig(math.degrees(math.acos(0.5 / math.sqrt(0.75))), 3))   # 54.7 deg
# angle between l and s in the two levels of a p electron: cos = (l.s)/(|l||s|)
L1, S12 = math.sqrt(2.0), math.sqrt(0.75)
val.add("s173-ang-32", sig(math.degrees(math.acos(0.5 / (L1 * S12))), 3))    # 65.9
val.add("s173-ang-12", sig(math.degrees(math.acos(-1.0 / (L1 * S12))), 4))   # 144.7
val.add("s173-ge", sig(GE, 5))                    # -2.0023
val.add("s173-ge-abs", sig(abs(GE), 5))           # 2.0023
val.add("s173-ge-half", sig(abs(GE) / 2, 6))      # 1.00116
# N1: mu_z = g_e mu_B m_s, g_e < 0: for m_s = +1/2 the moment points along -z (opposite to spin)
mu_up = GE * MUB * 0.5
assert mu_up < 0 and abs(mu_up / MUB + 1.00115965218046) < 1e-12
add_sci("s173-muz", abs(mu_up), 4)               # 9.285e-24 J T-1 (size)

# Misconception: a uniform sphere of radius r_e = e^2/(4 pi eps0 m_e c^2) carrying hbar/2
r_e = E ** 2 / (4 * math.pi * EPS0 * ME * C ** 2)
v_surf = 5 * HBAR / (4 * ME * r_e)                # L = (2/5) m r^2 omega = hbar/2, v = omega r
val.add("s173-re-fm", sig(r_e * 1e15, 3))         # 2.82 fm
val.add("s173-mc-vc", sig(v_surf / C, 2))         # about 170 times c
assert abs(v_surf / C - 1.25 / ALPHA) / (1.25 / ALPHA) < 1e-8      # hbar/(m_e r_e) = c/alpha

# ---------------------------------------------------------------------------------------
# Hydrogen n = 2 (fine-structure rows only, N2)
# ---------------------------------------------------------------------------------------
h2s = level("H", "2s", "1/2")
h2p1 = level("H", "2p", "1/2")
h2p3 = level("H", "2p", "3/2")
h_split = h2p3 - h2p1                                  # cm-1, measured
h_lamb = h2s - h2p1
h_mean = (4 * h2p3 + 2 * h2p1) / 6
val.add("s173-h-split", sig(h_split, 3))               # 0.366 cm-1
val.add("s173-h-split5", sig(h_split, 5))              # 0.36589 cm-1 (Your turn, C3)
val.add("s173-h-ppm", sig(h_split / h2p1 * 1e6, 2))    # parts per million of the 2p level
na_row = [r for r in DATA["atomic_data"]["ionization_energies_asd"]["value"] if r["spectrum"] == "Na I"][0]
val.add("s173-na-Z", str(na_row["Z"]))                  # 11
val.add("s173-h-ghz", sig(h_split * 100 * C / 1e9, 4))     # 10.97 GHz
val.add("s173-h-lamb", sig(h_lamb, 3))                  # 0.0353 cm-1
val.add("s173-h-lamb-ghz", sig(h_lamb * 100 * C / 1e9, 3))   # 1.06 GHz
# relativistic estimate alpha^2 R_inf / 16 from the printed inputs 1/alpha and R_inf in cm-1
ainv_p = float(sig(1 / ALPHA, 6))                       # 137.036
rinf_cm_p = float(sig(RINF / 100, 6))                    # 109737 cm-1
val.add("s173-alpha-inv", sig(1 / ALPHA, 6))
val.add("s173-alpha-inv3", sig(1 / ALPHA, 3))            # 137 (rms speed of 1s is alpha c)
val.add("s173-alpha2-m", sci(ALPHA ** 2, 1)[0])          # 5
val.add("s173-alpha2-e", sci(ALPHA ** 2, 1)[1])          # -5
# n = 3: levels depend on n and j alone (3p 2P3/2 against 3d 2D3/2)
h3p3_ = level("H", "3p", "3/2")
h3d3_ = level("H", "3d", "3/2")
val.add("s173-h3-pd", sig(abs(h3p3_ - h3d3_), 2))        # 0.00018 cm-1
val.add("s173-alpha-m", sci(ALPHA, 4)[0])                # 7.297
val.add("s173-alpha-e", sci(ALPHA, 4)[1])                # -3
val.add("s173-rinf-cm", sig(RINF / 100, 6))              # 109737 (\num groups it)
dirac = rinf_cm_p / ainv_p ** 2 / 16
assert abs(dirac - ALPHA ** 2 * RINF / 100 / 16) < 1e-5
val.add("s173-h-dirac", sig(dirac, 3))                   # 0.365 cm-1
val.add("s173-h-dirac-pct", sig(100 * (h_split / dirac - 1), 1))   # 0.2 percent
# Your turn: zeta of hydrogen 2p from the printed 5-figure splitting
h_split_p = float(sig(h_split, 5))
zeta_h = 2 / 3 * h_split_p
val.add("s173-h-zeta", sig(zeta_h, 3))                   # 0.244 cm-1

# ---------------------------------------------------------------------------------------
# Sodium 3p (worked example) and the D lines
# ---------------------------------------------------------------------------------------
na3p1 = level("Na", "2p6.3p", "1/2")
na3p3 = level("Na", "2p6.3p", "3/2")
val.add("s173-na-p1", fmt(na3p1, 5))                     # 16956.17025
val.add("s173-na-p3", fmt(na3p3, 5))                     # 16973.36619
na_split = round(na3p3 - na3p1, 5)                        # 17.19594 cm-1, from the printed levels
val.add("s173-na-split", fmt(na_split, 5))
val.add("s173-na-split3", sig(na_split, 3))               # 17.2
hc_mev = HC_EV_CM * 1e3                                   # meV per cm-1
val.add("s173-hc-mev", sig(hc_mev, 6))                   # 0.123984
na_split_mev = na_split * float(sig(hc_mev, 6))
val.add("s173-na-mev", sig(na_split_mev, 5))              # 2.1320 meV
val.add("s173-na-mev3", sig(na_split_mev, 3))             # 2.13 meV
zeta_na = 2 / 3 * na_split
val.add("s173-na-zeta", sig(zeta_na, 5))                  # 11.464 cm-1
val.add("s173-na-zeta-half", sig(zeta_na / 2, 4))          # 5.732 cm-1
na_mean = (4 * na3p3 + 2 * na3p1) / 6
assert abs(na_mean - (na3p3 - zeta_na / 2)) < 1e-9 and abs(na_mean - (na3p1 + zeta_na)) < 1e-9
val.add("s173-na-mean", fmt(na_mean, 3))                  # 16967.634
# printed check: 16973.366 - 5.732 and 16956.170 + 11.464 give the printed mean
assert fmt(round(na3p3, 3) - float(sig(zeta_na / 2, 4)), 3) == fmt(na_mean, 3)
assert fmt(round(na3p1, 3) + float(sig(zeta_na, 5)), 3) == fmt(na_mean, 3)
val.add("s173-na-p1-3", fmt(na3p1, 3))
val.add("s173-na-p3-3", fmt(na3p3, 3))
# vacuum wavelengths from the levels; air wavelengths of the registry checked against them
lam_d2 = 1e7 / na3p3                                     # nm
lam_d1 = 1e7 / na3p1
dl = DATA["species"]["Na"]["d_lines_asd"]["value"]
air_d2 = [r for r in dl if "3/2" in r["upper"]][0]
air_d1 = [r for r in dl if "1/2" in r["upper"]][0]
for lv, row in ((lam_d2, air_d2), (lam_d1, air_d1)):
    assert row["medium"] == "air" and 1.00026 < lv / (row["obs_wl"] / 10) < 1.00029
val.add("s173-d2-vac", fmt(lam_d2, 3))                    # 589.158
val.add("s173-d1-vac", fmt(lam_d1, 3))                    # 589.756
d_sep = round(lam_d1, 3) - round(lam_d2, 3)
val.add("s173-d-sep", fmt(d_sep, 3))                      # 0.598 nm (vacuum)
val.add("s173-d-sep1", sig(d_sep, 1))                     # 0.6 nm
# photon energy and the ratio of the splitting to it
e_photon = na_mean * HC_EV_CM                             # eV, at the mean of the doublet
val.add("s173-na-photon", sig(e_photon, 3))               # 2.10 eV
val.add("s173-na-ratio", sig(float(sig(na_split_mev, 3)) / 1e3 / float(sig(e_photon, 3)), 2))  # 0.0010
# sodium against hydrogen
val.add("s173-na-h-ratio", sig(na_split / h_split, 2))     # 47
assert abs(zeta_na / zeta_h - na_split / h_split_p) < 1e-9
# A values of the two lines (per line, N4)
a2, a1 = air_d2["Aki"], air_d1["Aki"]
add_sci("s173-a-d2", a2, 3)
add_sci("s173-a-d1", a1, 3)
val.add("s173-a-ratio", sig(a2 / a1, 4))                  # 1.003
# thermal energy at 298 K (Section 0.1 comparison)
T_room = 298.0
val.add("s173-T", "298")
kT_mev = KB * T_room / E * 1e3
val.add("s173-kt-mev", sig(kT_mev, 3))                    # 25.7 meV

# ---------------------------------------------------------------------------------------
# Table: sodium levels (two decimals throughout), and the selection-rule examples
# ---------------------------------------------------------------------------------------
NA_ROWS = [("2p6.3s", "1/2", "3s", 0, "S"), ("2p6.3p", "1/2", "3p", 1, "P"),
           ("2p6.3p", "3/2", "3p", 1, "P"), ("2p6.4s", "1/2", "4s", 0, "S"),
           ("2p6.3d", "5/2", "3d", 2, "D"), ("2p6.3d", "3/2", "3d", 2, "D"),
           ("2p6.4p", "1/2", "4p", 1, "P"), ("2p6.4p", "3/2", "4p", 1, "P")]
tab = {}
for conf, J, short, l, letter in NA_ROWS:
    key = f"s173-tab-{short}{J.replace('/', '')}"
    tab[(short, J)] = round(level("Na", conf, J), 2)
    val.add(key, fmt(tab[(short, J)], 2))
d3_gap = tab[("3d", "3/2")] - tab[("3d", "5/2")]
assert d3_gap > 0                                          # 3d is inverted in sodium
val.add("s173-tab-3d-gap", fmt(d3_gap, 2))                 # 0.05 cm-1


def lam_nm(upper, lower):
    """Vacuum wavelength (nm) of a line between two table levels, from the printed values."""
    return 1e7 / (tab[upper] - tab[lower])


lam_4p_3s = lam_nm(("4p", "3/2"), ("3s", "1/2"))
lam_3d_3p = lam_nm(("3d", "5/2"), ("3p", "3/2"))
lam_4s_3p = lam_nm(("4s", "1/2"), ("3p", "3/2"))
val.add("s173-sr-4p3s", sig(lam_4p_3s, 3))                 # 330 nm
val.add("s173-sr-3d3p", sig(lam_3d_3p, 3))                 # 820 nm
val.add("s173-sr-4s3p", sig(lam_4s_3p, 3))                 # 1140 nm

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P3: the sodium 3p splitting against k_B T at 298 K
split_J = na_split * 100 * H * C
add_sci("s173-p3-splitJ", split_J, 4)                       # 3.416e-22 J
add_sci("s173-p3-kT", KB * T_room, 4)                       # 4.114e-21 J
val.add("s173-p3-ratio", sig(float(sci(split_J, 4)[0]) * 10 ** int(sci(split_J, 4)[1])
                             / (float(sci(KB * T_room, 4)[0]) * 10 ** int(sci(KB * T_room, 4)[1])), 3))
add_sci("s173-hc", H * C * 100, 5)                          # J cm (h c with c in cm s-1)

# P4: photon energies of D2 and D1 from the levels, and their difference
hc_ev = float(sig(HC_EV_CM, 6))                             # 1.23984e-4 eV cm
val.add("s173-p4-hcev-m", sci(HC_EV_CM, 6)[0])
val.add("s173-p4-hcev-e", sci(HC_EV_CM, 6)[1])
e_d2 = na3p3 * hc_ev
e_d1 = na3p1 * hc_ev
val.add("s173-p4-ed2", sig(e_d2, 5))                        # 2.1044 eV
val.add("s173-p4-ed1", sig(e_d1, 5))                        # 2.1023 eV
diff_rounded = float(sig(e_d2, 5)) - float(sig(e_d1, 5))
val.add("s173-p4-diff-rounded", sig(diff_rounded * 1e3, 2))  # 2.1 meV
val.add("s173-p4-diff", sig(na_split * hc_ev * 1e3, 5))    # 2.1320 meV
assert sig(na_split * hc_ev * 1e3, 5) == sig(na_split_mev, 5)

# P5: hydrogen 3p, its constant and the ratio to 2p's
h3p1 = level("H", "3p", "1/2")
h3p3 = level("H", "3p", "3/2")
val.add("s173-p5-p1", fmt(h3p1, 6))                         # 97492.211200
val.add("s173-p5-p3", fmt(h3p3, 6))                         # 97492.319611
h3_split = round(h3p3 - h3p1, 6)
val.add("s173-p5-split", fmt(h3_split, 6))                  # 0.108411
zeta_h3 = 2 / 3 * h3_split
val.add("s173-p5-zeta", sig(zeta_h3, 5))                    # 0.072274
zeta_h2 = 2 / 3 * h_split_p
val.add("s173-p5-zeta2", sig(zeta_h2, 5))                   # 0.24393
ratio23 = float(sig(zeta_h2, 5)) / float(sig(zeta_h3, 5))
val.add("s173-p5-ratio", sig(ratio23, 4))                   # 3.375
val.add("s173-p5-cube", sig(1.5 ** 3, 4))                   # 3.375

# P6: four sodium transitions (from the table's printed levels)
lam_p6a = lam_nm(("4p", "3/2"), ("3s", "1/2"))
lam_p6d = lam_nm(("3d", "3/2"), ("3p", "1/2"))
val.add("s173-p6-a-wn", fmt(tab[("4p", "3/2")] - tab[("3s", "1/2")], 2))
val.add("s173-p6-a", sig(lam_p6a, 5))                       # 330.33 nm
val.add("s173-p6-d-wn", fmt(tab[("3d", "3/2")] - tab[("3p", "1/2")], 2))
val.add("s173-p6-d", sig(lam_p6d, 5))                       # 818.55 nm
# (b) the three lines of 3d -> 3p
l1 = lam_nm(("3d", "5/2"), ("3p", "3/2"))
l2 = lam_nm(("3d", "3/2"), ("3p", "3/2"))
val.add("s173-p6-b1-wn", fmt(tab[("3d", "5/2")] - tab[("3p", "3/2")], 2))
val.add("s173-p6-b2-wn", fmt(tab[("3d", "3/2")] - tab[("3p", "3/2")], 2))
val.add("s173-p6-b1", sig(l1, 6))                           # 819.708 nm
val.add("s173-p6-b2", sig(l2, 6))                           # 819.705 nm
val.add("s173-p6-b12", fmt(round(l1, 3) - round(l2, 3), 3))  # 0.003 nm

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2: the spinning sphere
add_sci("s173-c2-hbar", HBAR, 4)                            # 1.055e-34 J s
add_sci("s173-c2-me", ME, 4)                                # 9.109e-31 kg
add_sci("s173-c2-re", r_e, 4)                               # 2.818e-15 m
hbar_p = float(sci(HBAR, 4)[0]) * 10 ** int(sci(HBAR, 4)[1])
me_p = float(sci(ME, 4)[0]) * 10 ** int(sci(ME, 4)[1])
re_p = float(sci(r_e, 4)[0]) * 10 ** int(sci(r_e, 4)[1])
v_p = 5 * hbar_p / (4 * me_p * re_p)
add_sci("s173-c2-v", v_p, 3)                                # 5.14e10 m s-1
val.add("s173-c2-vc", sig(v_p / C, 3))                      # 171
r_c = 5 * hbar_p / (4 * me_p * C)
add_sci("s173-c2-rc", r_c, 3)                               # 4.83e-13 m
val.add("s173-c2-rc-fm", sig(r_c * 1e15, 3))                # 483 fm
val.add("s173-c2-rc-ratio", sig(r_c / re_p, 3))             # 171
val.add("s173-c-ms", "299792458")                           # exact

# C3: hydrogen n = 2, 2p mean
val.add("s173-c3-2s", fmt(h2s, 7))                          # 82258.9543993
val.add("s173-c3-2p1", fmt(h2p1, 7))                        # 82258.9191133
val.add("s173-c3-2p3", fmt(h2p3, 7))                        # 82259.2850014
val.add("s173-c3-mean", fmt(h_mean, 4))                     # 82259.1630
val.add("s173-c3-lamb5", sig(h_lamb, 5))                    # 0.035286 cm-1
val.add("s173-c3-below", fmt(round(h_mean, 4) - round(h2s, 7), 4))   # 0.2086 cm-1, printed inputs
assert abs((h_mean - h2s) - 0.2086) < 1e-4
val.add("s173-kB-m", "1.380649")                            # exact (SI defining constant)
val.add("s173-kB-e", "-23")
assert KB == 1.380649e-23

# ---------------------------------------------------------------------------------------
# Figure: the two p levels of sodium 3p and hydrogen n = 2, relative to their weighted mean
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
na_r3, na_r1 = na3p3 - na_mean, na3p1 - na_mean          # +5.732, -11.464
h_r3, h_r1, h_rs = h2p3 - h_mean, h2p1 - h_mean, h2s - h_mean

fig, (axa, axb) = plt.subplots(1, 2, figsize=(3.25, 2.55),
                               gridspec_kw={"width_ratios": [1.15, 1.0], "wspace": 0.55})
LW = 1.6


def lev(ax, x0, x1, y, color=GARNET, ls="-", lw=LW):
    ax.plot([x0, x1], [y, y], color=color, lw=lw, ls=ls, solid_capstyle="butt")


# (a) sodium
ax = axa
lev(ax, 0.02, 0.30, 0.0, color=SLATEB, ls=(0, (2, 1.5)), lw=1.0)
lev(ax, 0.50, 0.98, na_r3)
lev(ax, 0.42, 0.80, na_r1)
ax.plot([0.30, 0.50], [0.0, na_r3], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot([0.30, 0.42], [0.0, na_r1], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
YB_A = -24.0
ax.annotate("", xy=(0.90, YB_A), xytext=(0.90, na_r3),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=7, shrinkA=0, shrinkB=0))
ax.annotate("", xy=(0.58, YB_A), xytext=(0.58, na_r1),
            arrowprops=dict(arrowstyle="-|>", color=DGOLD, lw=1.2, mutation_scale=7, shrinkA=0, shrinkB=0))
ax.text(0.98, na_r3 + 0.8, r"$^{2}$P$_{3/2}$", ha="right", va="bottom", color=GARNET)
ax.text(0.80, na_r1 + 0.8, r"$^{2}$P$_{1/2}$", ha="right", va="bottom", color=GARNET)
ax.text(0.16, 0.8, "mean", ha="center", va="bottom", color=SLATEB)
ax.text(0.86, -4.5, "D2\n%s nm" % fmt(lam_d2, 3), ha="right", va="center", color=BLUE, fontsize=7)
ax.text(0.54, -18.5, "D1\n%s nm" % fmt(lam_d1, 3), ha="right", va="center", color=DGOLD, fontsize=7)
ax.text(0.74, YB_A + 0.4, "to 3s", ha="center", va="bottom", color=SLATE, fontsize=7)
ax.set_ylim(YB_A, 10.0)
ax.set_yticks([-20, -10, 0, 10])
ax.set_ylabel(r"Relative level, $\Delta\tilde{\nu}$/cm$^{-1}$")
ax.text(0.0, 1.03, "(a) sodium 3p", ha="left", va="bottom", fontweight="bold", transform=ax.transAxes)

# (b) hydrogen n = 2
ax = axb
lev(ax, 0.02, 0.30, 0.0, color=SLATEB, ls=(0, (2, 1.5)), lw=1.0)
lev(ax, 0.50, 0.98, h_r3)
lev(ax, 0.50, 0.98, h_r1)
lev(ax, 0.02, 0.30, h_rs, color=NAVY)
ax.plot([0.30, 0.50], [0.0, h_r3], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot([0.30, 0.50], [0.0, h_r1], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.text(0.98, h_r3 + 0.008, r"2p $^{2}$P$_{3/2}$", ha="right", va="bottom", color=GARNET)
ax.text(0.98, h_r1 - 0.008, r"2p $^{2}$P$_{1/2}$", ha="right", va="top", color=GARNET)
ax.text(0.02, h_rs + 0.008, r"2s $^{2}$S$_{1/2}$", ha="left", va="bottom", color=NAVY)
ax.text(0.16, 0.008, "mean", ha="center", va="bottom", color=SLATEB)
ax.set_ylim(-0.30, 0.20)
ax.set_yticks([-0.3, -0.2, -0.1, 0.0, 0.1, 0.2])
ax.text(0.0, 1.03, r"(b) hydrogen, $\mathbf{\mathit{n}}$ = 2", ha="left", va="bottom", fontweight="bold", transform=ax.transAxes)
for ax in (axa, axb):
    ax.set_xlim(0, 1)
    ax.set_xticks([])
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch17_03_levels." + ext))

with open(os.path.join(FIG, "ch17_03_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Atom", "Level", "Measured level/cmâˆ’1", "Relative to the p mean/cmâˆ’1"])
    w.writerow(["sodium", "3p 2P1/2", fmt(na3p1, 5), fmt(na_r1, 3)])
    w.writerow(["sodium", "3p 2P3/2", fmt(na3p3, 5), fmt(na_r3, 3)])
    w.writerow(["sodium", "3p mean (weighted 2:4)", fmt(na_mean, 5), "0.000"])
    w.writerow(["hydrogen", "2s 2S1/2", fmt(h2s, 7), fmt(h_rs, 4)])
    w.writerow(["hydrogen", "2p 2P1/2", fmt(h2p1, 7), fmt(h_r1, 4)])
    w.writerow(["hydrogen", "2p 2P3/2", fmt(h2p3, 7), fmt(h_r3, 4)])
    w.writerow(["hydrogen", "2p mean (weighted 2:4)", fmt(h_mean, 7), "0.0000"])

val.add("s173-fig-na-r3", sig(na_r3, 4))     # +5.732
val.add("s173-fig-na-r1", sig(na_r1, 5))     # -11.464
val.add("s173-fig-h-r3", sig(h_r3, 3))       # 0.122
val.add("s173-fig-h-r1", sig(h_r1, 3))       # -0.244
val.add("s173-fig-h-rs", sig(h_rs, 3))       # -0.209
val.add("s173-fig-alt", (
    f"Level diagrams: sodium's 3p splits into two levels {sig(na_split, 3)} reciprocal "
    f"centimeters apart, hydrogen's 2p into two levels {sig(h_split, 3)} apart."))
val.add("s173-fig-long", (
    "Each panel plots levels relative to the weighted mean of the two p levels, marked by a short "
    "dashed line at zero on the left. Panel a, sodium 3p, has a vertical axis from minus 24 to "
    f"plus 10 reciprocal centimeters. The level with j = 3/2 lies at plus {sig(na_r3, 4)} and the "
    f"level with j = 1/2 at minus {sig(abs(na_r1), 5)}. A downward arrow labeled D2, "
    f"{fmt(lam_d2, 3)} nanometers, leaves the j = 3/2 level, and an arrow labeled D1, "
    f"{fmt(lam_d1, 3)} nanometers, leaves the j = 1/2 level; both point toward the 3s ground "
    "level below the panel. Panel b, hydrogen n = 2, has an axis from minus 0.3 to plus 0.2 "
    f"reciprocal centimeters. The 2p level with j = 3/2 lies at plus {sig(h_r3, 3)} and the 2p "
    f"level with j = 1/2 at minus {sig(abs(h_r1), 3)}; the single 2s level, drawn on the left, "
    f"lies at minus {sig(abs(h_rs), 3)}, just above the 2p level with j = 1/2."))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("mu_B %.6e (calc %.6e); g_e/2 %.8f; r_e %.4e m; v/c %.2f" % (MUB, mub_calc, GE / 2, r_e, v_surf / C))
print("H 2p split %.7f cm-1 (%.4f GHz); Dirac %.6f; Lamb %.6f; mean %.5f" % (
    h_split, h_split * 100 * C / 1e9, ALPHA ** 2 * RINF / 100 / 16, h_lamb, h_mean))
print("Na split %.5f cm-1 = %.5f meV; zeta %.5f; mean %.5f; D2 %.4f D1 %.4f nm; ratio Na/H %.3f" % (
    na_split, na_split_mev, zeta_na, na_mean, lam_d2, lam_d1, na_split / h_split))
print("photon %.5f eV; P4 %.5f %.5f eV; P3 ratio %.4f; H3p ratio %.4f" % (
    e_photon, e_d2, e_d1, split_J / (KB * T_room), ratio23))
print("lines: 4p-3s %.3f, 3d-3p %.3f, 4s-3p %.2f, 3d3/2-3p1/2 %.3f, 3d3/2-3p3/2 %.3f nm" % (
    lam_4p_3s, lam_3d_3p, lam_4s_3p, lam_p6d, l2))
print("C2: v %.4e m/s = %.2f c; r_c %.4e m" % (v_p, v_p / C, r_c))
