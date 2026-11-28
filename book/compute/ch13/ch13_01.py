"""Section 13.1 Waves: wavelength, frequency and speed: every number, all four figures.

Writes compute/out/ch13_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch13_01_{snaphist,twosource,standing,
spectrum}.{pdf,svg} with figures/ch13_01_{snaphist,twosource,spectrum}.csv. The two-source
figure was added at the editor-in-chief's request (2026-11-15).

Registry inputs (registry/data.json):
  constants.c, constants.Delta_nu_Cs (both exact);
  materials.visible_light.wavelength_range_nasa (380-700 nm);
  species.Na.D_lines_nist_handbook (D2, 5889.950 A in air) and species.Na.energy_levels_asd
  (3s and 3p 2P3/2 levels, for the vacuum wavenumber of D2);
  species.Ne.line_6328_nist_handbook (6328.1646 A in air);
  species.Cu.K_alpha1_xray_nist (1.5405929 A, vacuum);
  materials.fm_broadcast_band_us.frequency_range_47cfr73201 (88-108 MHz; added by this writer).
Chosen, illustrative numbers (said so in the text): the lake wave (6.0 m, 2.0 s, 0.20 m),
the string of 0.600 m, and the numbers of the practice items and challenges.

Editor (2026-11-14): string length 0.600 m so that 220, 440 and 660 Hz carry three figures;
large ratios in scientific notation (no trailing zeros that look significant); the misconception
box uses the sodium light, not Example 13.1's answers; P13.7 computes lambda = 2 pi c/omega;
P13.6 is set on a laser beam in an interferometer; a new practice item reads the wave of P13.4
at a fixed time and at a fixed place; alt texts, long descriptions and CSV headers are built
from the plotted variables.

Registry-check findings handled here (work/ch13/flags_registry.json):
  N1  air against vacuum: frequencies, wavenumbers, omega and k of the sodium and He-Ne lines
      are printed to three figures only. For sodium the vacuum wavenumber is taken from the
      NIST ASD levels (upper minus lower), and the script asserts that the air and vacuum
      values agree at the printed figures. For He-Ne no vacuum value is stored; the script
      applies sodium's air/vacuum ratio as an estimate (assertion only, never printed) and
      asserts three-figure agreement. No photon energy is computed.
  N8  printed decimals: line wavelengths are formatted here, never with repr(); in the text
      they are rounded to four figures and said to be "in air" (589.0 nm, 632.8 nm).
  N12 no region boundaries are stored; Figure 3 names the regions in order without limits.
  N2-N7, N9-N11 concern Sections 13.2-13.4 only (no value used here).
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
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
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"
TWOPI = 2 * math.pi

val = Values("ch13_01")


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


def same3(a, b, n=3):
    return sig(a, n) == sig(b, n)


def sup(e):
    """An exponent string as Unicode superscripts, for alt text and long descriptions."""
    return str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def commas(s):
    """Thousands commas for an integer string (style rule: 10,000 or more)."""
    return f"{int(s):,}"


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
C = const("c")                                         # m s-1, exact
DNU_CS = const("Delta_nu_Cs")                          # Hz, exact
VIS_LO, VIS_HI = DATA["materials"]["visible_light"]["wavelength_range_nasa"]["value"]   # nm
NA_D = {r["line"]: r for r in species("Na", "D_lines_nist_handbook")}
NA_D2_AIR_A = NA_D["D2"]["lambda_air"]                 # angstrom, air (printed 5889.950)
assert f"{NA_D2_AIR_A:.3f}" == "5889.950"              # flag N8: NIST prints three decimals
LEV = species("Na", "energy_levels_asd")
E_3S = [r["level"] for r in LEV if r["conf"] == "2p6.3s"][0]
E_3P32 = [r["level"] for r in LEV if r["conf"] == "2p6.3p" and r["J"] == "3/2"][0]
NA_D2_WN_VAC = E_3P32 - E_3S                           # cm-1, vacuum wavenumber of D2
NE_AIR_A = species("Ne", "line_6328_nist_handbook")    # angstrom, air (printed 6328.1646)
assert f"{NE_AIR_A:.4f}" == "6328.1646"
CU_A = species("Cu", "K_alpha1_xray_nist")             # angstrom, vacuum
FM_LO, FM_HI = DATA["materials"]["fm_broadcast_band_us"]["frequency_range_47cfr73201"]["value"]  # MHz

# ---------------------------------------------------------------------------------------
# Shared printed constants
# ---------------------------------------------------------------------------------------
c4 = float(val.add("s131-c4", sig(C / 1e8, 4)))        # 2.998 (times 10^8 m s-1)
val.add("s131-c-e", "8")
C4 = c4 * 1e8
val.add("s131-c-cm", sig(C * 100 / 1e10, 4))           # 2.998 (times 10^10 cm s-1)
val.add("s131-c-cm-e", "10")
val.add("s131-twopi", sig(TWOPI, 3))                   # 6.28
val.add("s131-turn-deg", "360")                        # a full turn in degrees (definition)
val.add("s131-quarter-deg", "90")

# ---------------------------------------------------------------------------------------
# The lake wave (chosen numbers): snapshot and history, speed, k and omega
# ---------------------------------------------------------------------------------------
LAM, PER, AMP = 6.0, 2.0, 0.20                         # m, s, m (chosen, two figures)
XB = 4.5                                               # m, the buoy's position in Figure 1
val.add("s131-lk-lam", "6.0")
val.add("s131-lk-T", "2.0")
val.add("s131-lk-A", "0.20")
lk_nu = addv("s131-lk-nu", 1 / PER, 2)                 # 0.50 Hz
lk_v = addv("s131-lk-v", LAM / PER, 2)                 # 3.0 m s-1
assert sig(LAM * lk_nu, 2) == sig(lk_v, 2)
val.add("s131-lk-k", sig(TWOPI / LAM, 2))              # 1.0 m-1
val.add("s131-lk-w", sig(TWOPI * lk_nu, 2))            # 3.1 rad s-1
val.add("s131-lk-xb", "4.5")                           # buoy position (Figure 1)
X_CREST = LAM / 4                                      # first crest at t = 0
val.add("s131-lk-xc", sig(X_CREST, 2))                 # 1.5 m
t_arr = (XB - X_CREST) / (LAM / PER)
val.add("s131-lk-tc", sig(t_arr, 2))                   # 1.0 s, its arrival at the buoy
val.add("s131-lk-xc2", sig(X_CREST + LAM, 2))          # 7.5 m, next crest
val.add("s131-lk-tc2", sig(t_arr + PER, 2))            # 3.0 s, next crest at the buoy
val.add("s131-lk-half", sig(PER / 2, 2))               # 1.0 s: trough to crest
# speeds of the snapshot: a crest moves lambda in T
val.add("s131-lk-n10", "10")                           # periods counted at the buoy
val.add("s131-lk-t10", sig(10 * PER, 2))               # 20 s

# ---------------------------------------------------------------------------------------
# Sodium D2 (Quick example and wavenumber); flag N1
# ---------------------------------------------------------------------------------------
na_air_nm = NA_D2_AIR_A / 10                           # 588.9950 nm, air
na_vac_nm = 1e7 / NA_D2_WN_VAC                         # vacuum wavelength from the ASD levels
val.add("s131-na-nm", f"{na_air_nm:.1f}")              # 589.0 (four figures, "in air")
na_p = float(f"{na_air_nm:.1f}") * 1e-9                # printed wavelength, m
val.add("s131-na-m", sig(na_p * 1e7, 4))               # 5.890 (times 10^-7 m)
val.add("s131-na-e", "-7")
na_nu = add_sci("s131-na-nu", C4 / na_p, 3)            # 5.09e14 Hz from the printed inputs
val.add("s131-na-thz", sig(na_nu / 1e12, 3))           # 509 THz
assert same3(C / na_p, C * NA_D2_WN_VAC * 100)         # air and vacuum agree at three figures
val.add("s131-na-mdiv", sig(c4 / float(sig(na_p * 1e7, 4)), 4))   # 0.5090
val.add("s131-airvac-pct", sig(100 * (na_vac_nm / na_air_nm - 1), 1))  # 0.03 percent
RATIO_AV = na_vac_nm / na_air_nm                       # used below as an estimate only
# wavenumber
na_cm = float(sig(na_p * 100 * 1e5, 4)) * 1e-5         # 5.890e-5 cm
val.add("s131-na-cm-m", sig(na_cm * 1e5, 4))           # 5.890
val.add("s131-na-cm-e", "-5")
na_wn = add_sci("s131-na-wn", 1 / na_cm, 3)            # 1.70e4 cm-1
assert same3(1 / na_cm, NA_D2_WN_VAC)                  # flag N1: vacuum wavenumber agrees
assert same3(na_nu / (C4 * 100), na_wn)                # nu/c gives the same printed value
na_k = add_sci("s131-na-k", TWOPI / na_p, 3)           # 1.07e7 m-1 from the printed 5.890e-7 m
assert same3(na_k, TWOPI / (na_vac_nm * 1e-9))
na_w = add_sci("s131-na-w", TWOPI * na_nu, 3)          # 3.20e15 rad s-1 from the printed 5.09e14 Hz
assert same3(na_w, TWOPI * C * NA_D2_WN_VAC * 100)     # vacuum value agrees at three figures

# ---------------------------------------------------------------------------------------
# Worked example: the cesium microwave; Your turn: the He-Ne line
# ---------------------------------------------------------------------------------------
val.add("s131-cs-hz", f"{DNU_CS:,}")                   # 9,192,631,770 (exact)
cs_m = float(val.add("s131-cs-m", sig(DNU_CS / 1e9, 4)))   # 9.193 (times 10^9 Hz)
val.add("s131-cs-e", "9")
val.add("s131-cs-ghz", sig(DNU_CS / 1e9, 3))           # 9.19 GHz
cs_lam = add_sci("s131-cs-lam", C4 / (cs_m * 1e9), 3)  # 3.26e-2 m
assert same3(cs_lam, C / DNU_CS)
val.add("s131-cs-cm", sig(cs_lam * 100, 3))            # 3.26 cm
cs_lam_cm = float(sig(cs_lam * 100, 3))
val.add("s131-cs-wn", sig(1 / cs_lam_cm, 3))           # 0.307 cm-1
assert same3(1 / cs_lam_cm, DNU_CS / (C * 100))
cs_w = add_sci("s131-cs-w", TWOPI * cs_m * 1e9, 3)     # 5.78e10 rad s-1
assert same3(cs_w, TWOPI * DNU_CS)
val.add("s131-cs-k", sig(TWOPI / cs_lam, 3))           # 193 m-1
assert same3(TWOPI / cs_lam, TWOPI * DNU_CS / C)
add_sci("s131-cs-na", cs_lam / na_p, 2)                # 5.5e4: microwave against sodium
# Your turn: He-Ne at 632.8 nm (in air), three figures (flag N1)
ne_air_nm = NE_AIR_A / 10
val.add("s131-ne-nm", f"{ne_air_nm:.1f}")              # 632.8
ne_p = float(f"{ne_air_nm:.1f}") * 1e-9
ne_vac_est = ne_air_nm * RATIO_AV * 1e-9               # estimate for the assertion only
ne_nu = add_sci("s131-ne-nu", C4 / ne_p, 3)            # 4.74e14 Hz
val.add("s131-ne-thz", sig(ne_nu / 1e12, 3))
ne_wn = add_sci("s131-ne-wn", 1 / (ne_p * 100), 3)     # 1.58e4 cm-1
ne_w = add_sci("s131-ne-w", TWOPI * ne_nu, 3)          # 2.98e15 rad s-1, from the printed nu
ne_k = add_sci("s131-ne-k", TWOPI / ne_p, 3)           # 9.93e6 m-1
for a, b in ((C / ne_p, C / ne_vac_est), (1 / ne_p, 1 / ne_vac_est),
             (TWOPI * C / ne_p, TWOPI * C / ne_vac_est), (TWOPI / ne_p, TWOPI / ne_vac_est)):
    assert same3(a, b)
assert same3(ne_w, TWOPI * C / ne_p)

# ---------------------------------------------------------------------------------------
# Standing waves (Figure 2): L = 0.600 m (chosen, three figures)
# ---------------------------------------------------------------------------------------
L_STR = 0.600
val.add("s131-st-L", "0.600")
for n in (1, 2, 3):
    val.add(f"s131-st-lam{n}", sig(2 * L_STR / n, 3))  # 1.20, 0.600, 0.400 m

# ---------------------------------------------------------------------------------------
# The spectrum (Figure 3)
# ---------------------------------------------------------------------------------------
val.add("s131-fm-lo", f"{FM_LO:.0f}")
val.add("s131-fm-hi", f"{FM_HI:.0f}")
fm_l_hi = C / (FM_LO * 1e6)                            # longest wavelength, m
fm_l_lo = C / (FM_HI * 1e6)
val.add("s131-fm-lam-hi", sig(fm_l_hi, 3))             # 3.41 m
val.add("s131-fm-lam-lo", sig(fm_l_lo, 3))             # 2.78 m
val.add("s131-vis-lo", f"{VIS_LO:.0f}")
val.add("s131-vis-hi", f"{VIS_HI:.0f}")
val.add("s131-vis-nu-hi", sig(C / (VIS_LO * 1e-9) / 1e12, 3))   # 789 THz
val.add("s131-vis-nu-lo", sig(C / (VIS_HI * 1e-9) / 1e12, 3))   # 428 THz
cu_nm = CU_A / 10
val.add("s131-cu-nm", sig(cu_nm, 3))                   # 0.154 nm
cu_nu = add_sci("s131-cu-nu", C / (cu_nm * 1e-9), 3)   # 1.95e18 Hz
span = fm_l_hi / (cu_nm * 1e-9)
val.add("s131-span-e", str(int(math.floor(math.log10(span)))))  # 11 powers of ten
cu_fm = fm_l_hi / (cu_nm * 1e-9)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 an FM station at 100.0 MHz (chosen, inside the 88-108 MHz band): period and wavelength
P1_MHZ = 100.0
assert FM_LO < P1_MHZ < FM_HI
val.add("s131-p1-mhz", "100.0")
val.add("s131-p1-hz-m", "1.000")
val.add("s131-p1-hz-e", "8")
val.add("s131-p1-T-ns", sig(1 / (P1_MHZ * 1e6) * 1e9, 4))      # 10.00 ns
val.add("s131-p1-lam", sig(C4 / (P1_MHZ * 1e6), 4))           # 2.998 m
val.add("s131-p1-T-e", "-8")
val.add("s131-p1-T-m", sig(1 / (P1_MHZ * 1e6) * 1e8, 4))       # 1.000 (times 10^-8 s)

# P2 Cu K-alpha1: frequency, wavenumber, and the ratio to the sodium line's frequency
val.add("s131-p2-nm", f"{cu_nm:.5f}")                  # 0.15406 nm (vacuum), as Section 13.4 prints it (flag C14)
p2_nu = add_sci("s131-p2-nu", C / (cu_nm * 1e-9), 3)   # 1.95e18 Hz
p2_wn = add_sci("s131-p2-wn", 1 / (cu_nm * 1e-7), 3)   # 6.49e7 cm-1
# (b) frequency ratio = inverse wavelength ratio, from the printed 589.0 nm and 0.1541 nm
val.add("s131-p2-lam-nm4", sig(cu_nm, 4))              # 0.1541 nm
p2_ratio = add_sci("s131-p2-ratio", float(f"{na_air_nm:.1f}") / float(sig(cu_nm, 4)), 3)  # 3.82e3
assert same3(p2_ratio, (C / (cu_nm * 1e-9)) / (C * NA_D2_WN_VAC * 100))   # vacuum values agree
val.add("s131-p2-lam-cm-m", sig(cu_nm * 10, 4))        # 1.541 (times 10^-8 cm)
val.add("s131-p2-lam-cm-e", "-8")
val.add("s131-p2-lam-m-m", sig(cu_nm * 10, 4))         # 1.541 (times 10^-10 m)
val.add("s131-p2-lam-m-e", "-10")
assert same3(c4 / float(sig(cu_nm * 10, 4)) * 1e18, p2_nu)
assert same3(1 / float(sig(cu_nm * 10, 4)) * 1e8, p2_wn)

# P3 an infrared band at 1,715 cm-1 (chosen): wavelength, frequency, ratio to the cesium frequency
P3_WN = 1715.0
val.add("s131-p3-wn", "1715")     # four digits: no comma (commas from 10,000 on)
val.add("s131-p3-lam-um", sig(1 / P3_WN * 1e4, 3))     # 5.83 um
p3_nu = add_sci("s131-p3-nu", float(sig(C * 100 / 1e10, 4)) * 1e10 * P3_WN, 3)   # 5.14e13 Hz
val.add("s131-p3-thz", sig(p3_nu / 1e12, 3))           # 51.4 THz
add_sci("s131-p3-ratio", p3_nu / (float(sig(DNU_CS / 1e9, 3)) * 1e9), 3)   # 5.59e3
val.add("s131-p3-cnu", sig(float(sig(C * 100 / 1e10, 4)) * P3_WN / 1e3, 4))   # 5.141 (x 10^13)

# P4 (Math skill) reading y = A sin(kx - omega t) with k = 4.00 m-1, omega = 10.0 rad s-1 (chosen)
P4_K, P4_W = 4.00, 10.0
val.add("s131-p4-k", "4.00")
val.add("s131-p4-w", "10.0")
p4_lam = addv("s131-p4-lam", TWOPI / P4_K, 3)          # 1.57 m
p4_T = addv("s131-p4-T", TWOPI / P4_W, 3)              # 0.628 s
p4_nu = addv("s131-p4-nu", P4_W / TWOPI, 3)            # 1.59 Hz
p4_v = addv("s131-p4-v", P4_W / P4_K, 3)               # 2.50 m s-1
assert sig(p4_lam * p4_nu, 3) == sig(p4_v, 3)          # lambda nu from the printed values
val.add("s131-p4-lamnu", sig(p4_lam * p4_nu, 3))

# P4b (Math skill) the same wave at a fixed time and at a fixed place, x = 0.500 m (chosen)
P4B_X = 0.500
val.add("s131-p4b-x", "0.500")
half_pi = float(val.add("s131-halfpi", sig(math.pi / 2, 4)))       # 1.571
val.add("s131-p4b-xc", sig(half_pi / P4_K, 3))                     # 0.393 m, first crest at t = 0
p4b_kx = float(val.add("s131-p4b-kx", sig(P4_K * P4B_X, 3)))       # 2.00 rad at x = 0.500 m
p4b_d = float(val.add("s131-p4b-d", sig(p4b_kx - half_pi, 3)))     # 0.429 rad
val.add("s131-p4b-t", sig(p4b_d / P4_W, 3))                        # 0.0429 s, first crest there
assert same3(p4b_d / P4_W, (P4_K * P4B_X - math.pi / 2) / P4_W)
assert P4_K * P4B_X > math.pi / 2                                  # the angle falls to pi/2 first

# P5 standing waves on a string 0.80 m long (chosen) and on one half as long
P5_L = 0.80
val.add("s131-p5-L", "0.80")
val.add("s131-p5-Lh", "0.40")
for n in (1, 2, 3, 4):
    val.add(f"s131-p5-a{n}", sig(2 * P5_L / n, 2))
    val.add(f"s131-p5-b{n}", sig(2 * (P5_L / 2) / n, 2))

# P6 the He-Ne beam split and recombined in an interferometer (wavelength in air, as printed)
P6_LAM = float(f"{ne_air_nm:.1f}")                     # 632.8 nm, in air
val.add("s131-p6-d1", f"{P6_LAM / 2:.1f}")             # 316.4 nm, first cancellation
val.add("s131-p6-d2", f"{1.5 * P6_LAM:.1f}")           # 949.2 nm, next one
val.add("s131-p6-c1", f"{P6_LAM:.1f}")                 # 632.8 nm, first reinforcement besides zero

# P7 the 2 pi slip: omega = 2.00e15 rad s-1 (chosen) read as a frequency
P7_W = 2.00e15
val.add("s131-p7-w-m", "2.00")
val.add("s131-p7-w-e", "15")
p7_nu = add_sci("s131-p7-nu", P7_W / TWOPI, 3)         # 3.18e14 Hz
p7_lam = TWOPI * C4 / P7_W                             # lambda = 2 pi c/omega from the given omega
val.add("s131-p7-lam", sig(p7_lam * 1e9, 3))           # 942 nm
val.add("s131-p7-wrong", sig(C4 / P7_W * 1e9, 3))      # 150 nm
assert float(sig(p7_lam * 1e9, 3)) > VIS_HI            # longer than visible: infrared
assert float(sig(C4 / P7_W * 1e9, 3)) < VIS_LO         # shorter than visible: ultraviolet
val.add("s131-p7-wrong-m", sig(C4 / P7_W * 1e7, 3))    # 1.50 (times 10^-7 m)
val.add("s131-p7-lam-m", sig(p7_lam * 1e7, 3))         # 9.42 (times 10^-7 m)
val.add("s131-p7-e", "-7")

# Interference in the text: ripples of 2.0 cm from two dippers (chosen); two points
R_LAM = 2.0                                            # cm
val.add("s131-rp-lam", "2.0")
for tag, (s1, s2) in (("a", (10.0, 13.0)), ("b", (12.0, 14.0))):
    val.add(f"s131-rp-{tag}1", f"{s1:.1f}")
    val.add(f"s131-rp-{tag}2", f"{s2:.1f}")
    val.add(f"s131-rp-{tag}d", f"{s2 - s1:.1f}")
    val.add(f"s131-rp-{tag}n", sig((s2 - s1) / R_LAM, 2))   # path difference in wavelengths
assert (13.0 - 10.0) / R_LAM == 1.5 and (14.0 - 12.0) / R_LAM == 1.0
# Figure of two sources in step (OS, 2026-11-15): the rods 6.0 cm apart (chosen, three wavelengths)
R_D = 6.0                                              # cm
val.add("s131-rp-d", f"{R_D:.1f}")
assert R_D >= 13.0 - 10.0 and R_D >= 14.0 - 12.0       # both text points exist for this spacing
# Standing waves: frequencies on the string of Figure 2 with a chosen wave speed of 264 m s-1
V_STR = 264.0
val.add("s131-st-v", "264")
for n in (1, 2, 3):
    val.add(f"s131-st-nu{n}", sig(n * V_STR / (2 * L_STR), 3))   # 220, 440, 660 Hz (three figures)
# Visible band in wavenumbers
add_sci("s131-vis-wn-hi", 1 / (VIS_LO * 1e-7), 3)      # 2.63e4 cm-1
add_sci("s131-vis-wn-lo", 1 / (VIS_HI * 1e-7), 3)      # 1.43e4 cm-1

# Other text values
val.add("s131-lk-dx", sig(XB - X_CREST, 2))            # 3.0 m, the crest's run to the buoy
val.add("s131-k-wn-ratio", sig(TWOPI * 100, 3))        # 628: k in m-1 against nu-tilde in cm-1
val.add("s131-vis-ratio", sig(VIS_HI / VIS_LO, 2))     # 1.8: the visible band's two ends

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 nodes of 2 sin kx cos wt on the string of Figure 2, n = 3
val.add("s131-c1-n", "3")
for j in range(4):
    val.add(f"s131-c1-x{j}", sig(j * L_STR / 3, 3) if j else "0")   # 0, 0.200, 0.400, 0.600 m
# C2 two dippers in step, 2.00 m apart, wavelength 0.800 m (chosen): cancellation points
C2_D, C2_LAM = 2.00, 0.800
val.add("s131-c2-d", "2.00")
val.add("s131-c2-lam", "0.800")
val.add("s131-c2-half", sig(C2_LAM / 2, 3))            # 0.400 m
pts = []
m = 0
while (m + 0.5) * C2_LAM < C2_D - 1e-9:
    dd = (m + 0.5) * C2_LAM
    pts += [(C2_D - dd) / 2, (C2_D + dd) / 2]
    m += 1
pts = sorted(pts)
assert len(pts) == 4
for j, p in enumerate(pts, 1):
    val.add(f"s131-c2-x{j}", sig(p, 3))                # 0.400, 0.800, 1.20, 1.60 m
val.add("s131-c2-pd1", sig(0.5 * C2_LAM, 3))           # 0.400
val.add("s131-c2-pd2", sig(1.5 * C2_LAM, 3))           # 1.20
val.add("s131-c2-pd3", sig(2.5 * C2_LAM, 3))           # 2.00 (at the sources)
val.add("s131-c2-mid", sig(C2_D / 2, 3))               # 1.00
# C3 sodium light in a medium where it travels 1.50 times more slowly (chosen factor)
C3_F = 1.50
val.add("s131-c3-f", "1.50")
val.add("s131-c3-lam", sig(float(f"{na_air_nm:.1f}") / C3_F, 3))   # 393 nm
val.add("s131-c3-wn-m", sig(na_wn * C3_F / 1e4, 3))    # 2.55 (times 10^4 cm-1), from printed 1.70e4
val.add("s131-c3-v-m", sig(c4 / C3_F, 3))              # 2.00 (times 10^8 m s-1)
# (c) wavelengths in a layer 10.0 um thick (chosen), from the printed 1/lambda values (chapter
# editor, flag C3: replaces the air-vacuum part, which Section 13.3's Practice item drills)
C3_THICK_UM = 10.0
val.add("s131-c3-thick", "10.0")
val.add("s131-c3-thick-cm", "1.00")                    # 1.00 x 10^-3 cm
c3_wn_mat = float(sig(na_wn * C3_F / 1e4, 3)) * 1e4    # printed 2.55e4 cm-1
c3_wn_vac = float(sig(na_wn / 1e4, 3)) * 1e4           # printed 1.70e4 cm-1
val.add("s131-c3-nmat", sig(C3_THICK_UM * 1e-4 * c3_wn_mat, 3))   # 25.5
val.add("s131-c3-nvac", sig(C3_THICK_UM * 1e-4 * c3_wn_vac, 3))   # 17.0
assert sig(C3_THICK_UM * 1e-4 * c3_wn_mat / (C3_THICK_UM * 1e-4 * c3_wn_vac), 3) == "1.50"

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


def yw(x, t):
    """Displacement of the lake wave, y = A sin(kx - omega t), in m."""
    return AMP * np.sin(TWOPI / LAM * x - TWOPI / PER * t)


def dim_arrow(ax, x0, x1, y, text):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + 0.025, text, ha="center", va="bottom", color=SLATE)


# Figure 1: snapshot (a) and history (b) ------------------------------------------------
F1_X, F1_T, F1_Y = (0, 18), (0, 6), (-0.4, 0.4)      # axis limits of Figure 1 (m, s, m)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.5))
fig.subplots_adjust(hspace=0.55)
xs = np.linspace(*F1_X, 721)
ax1.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax1.plot(xs, yw(xs, 0), color=GARNET, lw=1.4)
ax1.axvline(XB, color=BLUE, lw=0.8, ls=(0, (5, 2)))
ax1.text(XB + 0.25, -0.33, "buoy", color=BLUE, ha="left", va="center")
ax1.plot([X_CREST], [AMP], "o", ms=4.5, color=DGOLD, mec=DGOLD)
dim_arrow(ax1, X_CREST + LAM, X_CREST + 2 * LAM, 0.27, f"wavelength $λ$ = {sig(LAM, 2)} m")
ax1.annotate("", xy=(17.2, -0.31), xytext=(13.6, -0.31),
             arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.8))
ax1.text(13.4, -0.31, "travels", ha="right", va="center", color=SLATE)
ax1.set_xlim(*F1_X)
ax1.set_ylim(*F1_Y)
ax1.set_xticks([0, 3, 6, 9, 12, 15, 18])
ax1.set_yticks([-0.2, 0, 0.2])
ax1.set_xlabel("Position, $x$/m")
ax1.set_ylabel("Height, $y$/m")
ax1.text(-0.16, 1.04, "(a)", transform=ax1.transAxes, ha="left", va="bottom", fontweight="bold")
ax1.text(1.0, 1.04, "snapshot at $t$ = 0", transform=ax1.transAxes, ha="right", va="bottom")

ts = np.linspace(*F1_T, 601)
ax2.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax2.plot(ts, yw(XB, ts), color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax2.plot([t_arr], [AMP], "o", ms=4.5, color=DGOLD, mec=DGOLD)
dim_arrow(ax2, t_arr, t_arr + PER, 0.27, f"period $T$ = {sig(PER, 2)} s")
ax2.set_xlim(*F1_T)
ax2.set_ylim(*F1_Y)
ax2.set_xticks([0, 1, 2, 3, 4, 5, 6])
ax2.set_yticks([-0.2, 0, 0.2])
ax2.set_xlabel("Time, $t$/s")
ax2.set_ylabel("Height, $y$/m")
ax2.text(-0.16, 1.04, "(b)", transform=ax2.transAxes, ha="left", va="bottom", fontweight="bold")
ax2.text(1.0, 1.04, f"history at the buoy, $x$ = {sig(XB, 2)} m", transform=ax2.transAxes, ha="right",
         va="bottom")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_01_snaphist." + ext))
plt.close(fig)


def num(x):
    """A plotted number as text with a true minus sign (alt text, long descriptions)."""
    return f"{x:g}".replace("-", "−")


with open(os.path.join(FIG, "ch13_01_snaphist.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/m", "y/m at t = 0", "t/s", f"y/m at the buoy (x = {sig(XB, 2)} m)"])
    for i in range(25):
        xx, tt = 0.75 * i, 0.25 * i
        y_snap = round(float(yw(xx, 0)), 3) + 0.0     # + 0.0 turns -0.0 into 0.0
        y_hist = round(float(yw(XB, tt)), 3) + 0.0
        wtr.writerow([f"{xx:.2f}", f"{y_snap:.3f}", f"{tt:.2f}", f"{y_hist:.3f}"])

f1 = lambda x: sig(x, 2)   # noqa: E731  (two figures, as the chosen inputs)
val.add("s131-fig1-alt", (
    f"Two graphs of one water wave: in space its crests repeat every {f1(LAM)} m, and at the "
    f"buoy its height repeats every {f1(PER)} s."))
assert len(dict(val.items)["s131-fig1-alt"]) <= 150
val.add("s131-fig1-long", (
    f"Panel a plots the height of the water surface, from {num(F1_Y[0])} to {num(F1_Y[1])} meters, "
    f"against position from {num(F1_X[0])} to {num(F1_X[1])} meters at the instant t = 0. The solid "
    f"curve is a sine of amplitude "
    f"{sig(AMP, 2)} meters with crests at {f1(X_CREST)}, {f1(X_CREST + LAM)}, and "
    f"{sig(X_CREST + 2 * LAM, 3)} meters; a double arrow between the second and third crests marks "
    f"the wavelength, {f1(LAM)} meters, and an arrow shows that the wave travels toward larger x. A "
    f"dashed vertical line marks the buoy at {f1(XB)} meters, where the surface is at a trough "
    f"at t = 0, and a dot marks the crest at {f1(X_CREST)} meters. Panel b plots the height at "
    f"the buoy against time from {num(F1_T[0])} to {num(F1_T[1])} seconds. The dashed curve starts "
    f"at the trough, reaches "
    f"a crest at {f1(t_arr)} second, marked by a dot because it is the crest of panel a "
    f"arriving, and the next crests at {f1(t_arr + PER)} and {f1(t_arr + 2 * PER)} seconds; a "
    f"double arrow between the crests at {f1(t_arr)} and {f1(t_arr + PER)} seconds marks the "
    f"period, {f1(PER)} seconds."))

# Figure 2: standing waves on a string ---------------------------------------------------
F2_XMAX = 0.80                                         # room for the labels right of the string
fig, ax = plt.subplots(figsize=(4.15, 2.8))
xs = np.linspace(0, L_STR, 401)
for row, n in enumerate((1, 2, 3)):
    y0 = 2.2 * (2 - row)
    ax.plot([0, L_STR], [y0, y0], color=SLATEB, lw=0.5, ls=(0, (1.2, 1.6)))
    shape = np.sin(n * math.pi * xs / L_STR)
    ax.plot(xs, y0 + shape, color=GARNET, lw=1.4)
    ax.plot(xs, y0 - shape, color=BLUE, lw=1.2, ls=(0, (5, 2)))
    nodes = [j * L_STR / n for j in range(n + 1)]
    ax.plot(nodes, [y0] * len(nodes), "o", ms=4, color=SLATE, mec=SLATE, clip_on=False, zorder=5)
    lam_txt = sig(2 * L_STR / n, 3)
    ax.text(L_STR + 0.025, y0, f"$n$ = {n}\n$λ$ = {lam_txt} m", ha="left", va="center", color=SLATE)
ax.set_xlim(0, F2_XMAX)
ax.set_ylim(-1.4, 5.8)
ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
ax.set_yticks([])
for side in ("left", "right", "top"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_bounds(0, L_STR)
ax.set_xlabel("Position along the string, $x$/m")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_01_standing." + ext))
plt.close(fig)
f3 = lambda x: sig(x, 3) if x else "0"   # noqa: E731  (three figures, as L)
val.add("s131-fig2-alt", (
    f"Three standing waves on a string {f3(L_STR)} m long, with one, two, and three "
    f"half-wavelengths between the fixed ends and dots at the nodes."))
assert len(dict(val.items)["s131-fig2-alt"]) <= 150
val.add("s131-fig2-long", (
    f"The horizontal axis shows the position along a string held at both ends, from 0 to "
    f"{f3(L_STR)} meters. Three rows, one above the other, show the first three standing waves, "
    f"each drawn at its two extremes, one solid and one dashed, which are mirror images about the "
    f"string's rest line. The top row, n = 1, is a single arch with wavelength "
    f"{f3(2 * L_STR)} meters and nodes only at the two ends. The middle row, n = 2, has two arches "
    f"of opposite sign, wavelength {f3(L_STR)} meters, and a third node at the center, "
    f"{f3(L_STR / 2)} meters. The bottom row, n = 3, has three arches, wavelength "
    f"{f3(2 * L_STR / 3)} meters, and nodes at "
    f"{', '.join(f3(j * L_STR / 3) for j in range(3))}, and {f3(L_STR)} meters. Dots mark the "
    f"nodes, where the string never moves."))

# Figure: two sources in step and the pattern of their summed ripples (OS, 2026-11-15) --------
# A snapshot of y1 + y2 = A sin(k r1) + A sin(k r2), in units of A, for two equal waves of the
# text's 2.0 cm ripples from rods 6.0 cm apart; losses with distance neglected.
IF_X, IF_Y = (-2.0, 18.0), (-10.0, 10.0)               # plotted region, cm
S_UP, S_DN = (0.0, R_D / 2), (0.0, -R_D / 2)           # the two sources
K_R = TWOPI / R_LAM


def dpath(x, y):
    """Path difference r(lower source) - r(upper source), cm (positive above the center line)."""
    return np.hypot(x - S_DN[0], y - S_DN[1]) - np.hypot(x - S_UP[0], y - S_UP[1])


def exit_point(ds):
    """Where the line of path difference ds > 0 leaves the plotted region (right or top edge)."""
    if ds == 0:
        return IF_X[1], 0.0
    path = [(IF_X[1], y) for y in np.linspace(0, IF_Y[1], 4001)]
    path += [(x, IF_Y[1]) for x in np.linspace(IF_X[1], S_UP[0], 8001)]
    for (xa, ya), (xb, yb) in zip(path, path[1:]):
        da, db = dpath(xa, ya) - ds, dpath(xb, yb) - ds
        if da <= 0 < db:
            f = -da / (db - da)
            return xa + f * (xb - xa), ya + f * (yb - ya)
    raise ValueError(ds)


IF_N = 800
gx, gy = np.linspace(*IF_X, IF_N), np.linspace(*IF_Y, IF_N)
GX, GY = np.meshgrid(gx, gy)
ZSUM = (np.sin(K_R * np.hypot(GX - S_UP[0], GY - S_UP[1]))
        + np.sin(K_R * np.hypot(GX - S_DN[0], GY - S_DN[1])))
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
CM_DIV = LinearSegmentedColormap.from_list("bwg", [BLUE, "#FFFFFF", GARNET])
fig = plt.figure(figsize=(3.25, 3.3))
ax = fig.add_axes([0.14, 0.12, 0.62, 0.62 * 3.25 / 3.3])
im = ax.imshow(ZSUM, extent=(*IF_X, *IF_Y), origin="lower", cmap=CM_DIV, vmin=-2, vmax=2,
               interpolation="bilinear", rasterized=True)
for sx, sy in (S_UP, S_DN):
    ax.plot([sx], [sy], "o", ms=5, color=SLATE, mec="white", mew=0.9, zorder=5)
ax.text(IF_X[0] + 0.4, 0, "two\nsources", ha="left", va="center", color=SLATE, fontsize=7.5,
        bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
# directions of the lines of constructive interference: marks and labels outside the frame
IF_LINES = []
for n in (0, 1, 2):
    for sgn in ((1,) if n == 0 else (1, -1)):
        xe, ye = exit_point(n * R_LAM)
        ye *= sgn
        IF_LINES.append((n, sgn, xe, ye))
        lab = "Δ$s$ = 0" if n == 0 else ("Δ$s$ = $λ$" if n == 1 else "Δ$s$ = 2$λ$")
        if xe >= IF_X[1] - 1e-9:                       # right edge
            ax.annotate(lab, xy=(xe, ye), xytext=(xe + 0.9, ye), ha="left", va="center",
                        color=SLATE, annotation_clip=False,
                        arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
        elif sgn > 0:                                  # top edge: label above the frame
            ax.annotate(lab, xy=(xe, ye), xytext=(xe, ye + 0.9), ha="center", va="bottom",
                        color=SLATE, annotation_clip=False,
                        arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
        else:                                          # bottom edge: label inside, clear of ticks
            ax.text(xe, ye + 0.5, lab, ha="center", va="bottom", color=SLATE,
                    bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
ax.set_xlim(*IF_X)
ax.set_ylim(*IF_Y)
ax.set_xticks([0, 5, 10, 15])
ax.set_yticks([-10, -5, 0, 5, 10])
ax.set_xlabel("Distance/cm")
ax.set_ylabel("Distance/cm")
cax = fig.add_axes([0.14, 0.86, 0.62, 0.027])
cb = fig.colorbar(im, cax=cax, orientation="horizontal", ticks=[-2, -1, 0, 1, 2])
cb.ax.xaxis.set_ticks_position("top")
cb.ax.xaxis.set_label_position("top")
cb.ax.set_xticklabels(["−2", "−1", "0", "1", "2"])
cb.set_label("Height of the water, $y$/$A$ (trough to crest)")
cb.outline.set_linewidth(0.6)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_01_twosource." + ext), dpi=300)
plt.close(fig)

# CSV: the lines of constructive (whole wavelengths) and destructive (odd half-wavelengths)
# interference, with their direction far from the sources, sin(phi) = ds/d
IF_ROWS = []
for m2 in range(0, 6):                                 # ds = m2 * lambda/2, up to 2.5 wavelengths
    ds = m2 * R_LAM / 2
    kind = "constructive" if m2 % 2 == 0 else "destructive"
    phi = math.degrees(math.asin(ds / R_D))
    IF_ROWS.append((ds, m2 / 2, kind, phi))
with open(os.path.join(FIG, "ch13_01_twosource.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Path difference, Δs/cm", "Δs in wavelengths", "Interference",
                  "Direction far from the sources, degrees from the center line"])
    for ds, nl, kind, phi in IF_ROWS:
        wtr.writerow([f"{ds:.1f}", f"{nl:g}", kind, f"{phi:.1f}"])
phi1, phi2 = IF_ROWS[2][3], IF_ROWS[4][3]
val.add("s131-fig-if-alt", (
    f"Map of the summed ripples from two sources in step: lines of strong waves fan out where "
    f"crests meet crests, with still water between them."))
assert len(dict(val.items)["s131-fig-if-alt"]) <= 150
val.add("s131-fig-if-long", (
    f"A square map, {num(IF_X[1] - IF_X[0])} centimeters on a side, shows the height of the water "
    f"at one instant, in units of the amplitude A of one wave, from −2 (trough, blue) through 0 "
    f"(white) to 2 (crest, garnet). Two dots on the left, {sig(R_D, 2)} centimeters apart, mark "
    f"the sources, which send out ripples of wavelength {sig(R_LAM, 2)} centimeters in step. "
    f"From the sources a fan of lines spreads to the right, along which strong crests and troughs "
    f"alternate. They are labeled by the path difference: Δs = 0 on the center line, Δs = λ about "
    f"{phi1:.0f} degrees above and below it, and Δs = 2λ about {phi2:.0f} degrees above and below. "
    f"Between these lines run white bands where the water stays still, because there the path "
    f"difference is an odd number of half-wavelengths and a crest from one source meets a trough "
    f"from the other."))

# Figure 3: the electromagnetic spectrum -------------------------------------------------
SP_LIM = (1e-12, 1e1)                                  # wavelength axis, m
fig, ax = plt.subplots(figsize=(3.3, 2.2))
fig.subplots_adjust(left=0.03, right=0.97, top=0.80, bottom=0.20)
ax.set_xscale("log")
ax.set_xlim(*SP_LIM)
ax.set_ylim(0, 1)
ax.set_yticks([])
for side in ("left", "right"):
    ax.spines[side].set_visible(False)
ax.axvspan(VIS_LO * 1e-9, VIS_HI * 1e-9, color=GOLD, lw=0)
STEM0, TOP = 0.20, 0.58                                # stems rise above the region names
EX = [  # (wavelengths in m, label, color, marker, label position (x factor, y, ha))
    ((fm_l_lo, fm_l_hi), "FM\nradio", GARNET, "s", (1.0, TOP + 0.05, "center")),
    ((cs_lam,), "cesium\nclock", BLUE, "D", (1.0, TOP + 0.05, "center")),
    ((na_p, ne_p), "visible:\nsodium and\nHe–Ne lines", NAVY, "o", (2.2, TOP - 0.08, "left")),
    ((cu_nm * 1e-9,), "Cu K$\\alpha_1$", DGOLD, "^", (1.0, TOP + 0.05, "center")),
]
for xsv, lab, col, mk, (fx, ly, ha) in EX:
    for xv in xsv:
        ax.plot([xv, xv], [STEM0, TOP], color=col, lw=0.8)
        ax.plot([xv], [TOP], mk, ms=4, color=col, mec=col)
    xm = math.sqrt(xsv[0] * xsv[-1])
    ax.text(xm * fx, ly, lab, ha=ha, va="bottom", color=col, fontsize=8)
# region names in order, each under its example (no boundaries are drawn; flag N12)
REG = [(5e-11, "X-rays"), (1.4e-8, "ultraviolet"), (1.6e-5, "infrared"), (1e-2, "microwave"),
       (2.8, "radio")]
for xr, name in REG:
    ax.text(xr, 0.04, name, ha="center", va="bottom", color=SLATE, fontsize=8, style="italic")
ax.set_xticks([1e-12, 1e-9, 1e-6, 1e-3, 1e0])
ax.set_xticklabels(["1 pm", "1 nm", "1 µm", "1 mm", "1 m"])
ax.minorticks_off()
ax.set_xlabel("Wavelength, $λ$")
def _inv(z):
    z = np.asarray(z, dtype=float)
    with np.errstate(divide="ignore"):
        return C / z


sec = ax.secondary_xaxis("top", functions=(_inv, _inv))
sec.set_xticks([1e20, 1e17, 1e14, 1e11, 1e8])
sec.set_xticklabels(["10²⁰", "10¹⁷", "10¹⁴", "10¹¹", "10⁸"])
sec.minorticks_off()
sec.set_xlabel("Frequency/Hz")   # an italic Arial ν reads as v
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_01_spectrum." + ext))
plt.close(fig)


def sci_u(x, n=3):
    """x in scientific notation with Unicode superscripts (CSV cells)."""
    m, e = sci(x, n)
    return m if e == "0" else f"{m} × 10{sup(e)}"


with open(os.path.join(FIG, "ch13_01_spectrum.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Example", "Region", "Wavelength, λ/m", "Frequency, ν/Hz"])
    rows = [("FM band, lower end", "radio", fm_l_hi, FM_LO * 1e6),
            ("FM band, upper end", "radio", fm_l_lo, FM_HI * 1e6),
            ("cesium clock", "microwave", C / DNU_CS, DNU_CS),
            ("visible, red end", "visible", VIS_HI * 1e-9, C / (VIS_HI * 1e-9)),
            ("He–Ne laser line (in air)", "visible", ne_p, C / ne_p),
            ("sodium D2 line (in air)", "visible", na_p, C / na_p),
            ("visible, violet end", "visible", VIS_LO * 1e-9, C / (VIS_LO * 1e-9)),
            ("Cu Kα₁", "X-ray", cu_nm * 1e-9, C / (cu_nm * 1e-9))]
    for ex, reg, lam, nu in rows:
        # line wavelengths in air keep the four printed figures; everything else three
        wtr.writerow([ex, reg, sci_u(lam, 4 if "in air" in ex else 3), sci_u(nu, 3)])
SP_E = [int(round(math.log10(v))) for v in SP_LIM]
span_e = val.items[[k for k, _ in val.items].index("s131-span-e")][1]
val.add("s131-fig3-alt", (
    f"Logarithmic wavelength scale: FM radio, the cesium clock's microwave, visible light, and a "
    f"copper X-ray line span a factor of more than 10{sup(span_e)}."))
assert len(dict(val.items)["s131-fig3-alt"]) <= 150
cu_m, cu_e = sci(cu_nu)
nu_hi, nu_lo = sci(C / SP_LIM[0], 1), sci(C / SP_LIM[1], 1)
val.add("s131-fig3-long", (
    f"The bottom axis shows wavelength on a logarithmic scale from 10{sup(SP_E[0])} to "
    f"10{sup(SP_E[1])} meters, "
    f"and the top axis the matching frequency, ν = c/λ, from about {nu_hi[0]} × 10{sup(nu_hi[1])} "
    f"hertz at the left to about {nu_lo[0]} × 10{sup(nu_lo[1])} hertz at the right. Region names "
    f"are written in order along the bottom, from X-rays through ultraviolet, infrared, and "
    f"microwave to radio, without boundaries. Four examples are marked by stems that rise above "
    f"their regions. At the right, a pair of stems ending in one square marks the FM radio band, "
    f"{FM_LO:.0f} to {FM_HI:.0f} megahertz, wavelengths {sig(fm_l_hi, 3)} to {sig(fm_l_lo, 3)} "
    f"meters. A diamond marks the cesium clock's microwave, {sig(cs_lam * 100, 3)} centimeters "
    f"and {sig(DNU_CS / 1e9, 3)} gigahertz. A narrow shaded band marks visible light, "
    f"{VIS_LO:.0f} to {VIS_HI:.0f} nanometers, and one circle in it marks both the sodium line at "
    f"{na_air_nm:.1f} nanometers in air and the helium–neon laser line at {ne_air_nm:.1f} "
    f"nanometers in air, too close to separate on this scale. At the left a triangle marks the "
    f"copper Kα₁ X-ray line at {sig(cu_nm, 3)} nanometers, {cu_m} × 10{sup(cu_e)} hertz."))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_\\{}~$"), (key, text)
val.write()

print("lake: nu %.2f v %.1f k %.3f w %.3f; crest arrives %.2f s" % (lk_nu, lk_v, TWOPI / LAM, TWOPI / PER, t_arr))
print("Na D2: air %.4f nm vac %.4f nm (%.4f%%); nu air %.3f vac %.3f THz; wn air %.1f vac %.3f"
      % (na_air_nm, na_vac_nm, 100 * (RATIO_AV - 1), C / (na_air_nm * 1e-9) / 1e12,
         C * NA_D2_WN_VAC * 100 / 1e12, 1e7 / na_air_nm, NA_D2_WN_VAC))
print("Cs: lam %.6f m, wn %.5f cm-1, w %.5e, k %.3f" % (C / DNU_CS, DNU_CS / C / 100, TWOPI * DNU_CS, TWOPI * DNU_CS / C))
print("He-Ne: nu %.4e (vac est %.4e), wn %.1f, w %.4e, k %.4e" % (C / ne_p, C / ne_vac_est, 1 / (ne_p * 100), TWOPI * C / ne_p, TWOPI / ne_p))
print("Cu: nu %.4e, wn %.4e; span FM-Cu %.3e" % (C / (cu_nm * 1e-9), 1 / (cu_nm * 1e-7), cu_fm))
print("C2 points:", pts)
