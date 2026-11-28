"""Section 13.4 Electrons as waves: every number, both computed figures.

Writes compute/out/ch13_04.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch13_04_{buildup,slits}.{pdf,svg,csv}.
The schematic figures/src/ch13_04_paths.tex (TikZ) has no numbers.

Registry inputs (registry/data.json):
  constants h, e, m_e, c, N_A, k_B (R = k_B N_A), a_0;
  history.davisson-germer-1927 (data: 54 V, colatitude 50 deg, d = 2.15 A; 65 V, 1.50 A);
  materials.double_slit_electrons.parameters_bach2013 (600 eV, slits 62 nm wide, 272 nm apart as
  published, v2 PC-882; the preprint's 50 nm and 280 nm were used in v1;
  30.5 cm from the collimating slit to the double slit, about 1 Hz, about 2 h, printed spacing
  2.3e6 m); species.Cu.K_alpha1_xray_nist (vacuum wavelength); species.C2H6.bond_length_CC_cccbdb;
  species.N2, He, Ar molar_mass; materials.baseball.mass_circumference_obr2025 with
  standards.ounce_avoirdupois and standards.foot (inch = foot/12).

Registry-check findings (work/ch13/flags_registry.json) handled here:
  N2  the spacing between consecutive electrons: the paper's 2.3e6 m is printed as the authors'
      estimate; nothing here calls it wrong, and the computed v/(1 Hz) is not printed. The text
      adds the computed flight time through the stored 30.5 cm, which needs no rate, and does not
      print the 1 s between detections next to the speed (editor, 2026-11-14).
Figure 13.3 (editor, 2026-11-14): both curves for the same running time; the one-slit curve is the
  expected count per bin (smooth), half as many electrons in all.
  N1  air against vacuum wavelengths: not relevant (Cu K-alpha1 is a vacuum value; electron
      wavelengths are computed).
  N8  floats that drop printed zeros: Cu K-alpha1 is formatted here to five figures (154.06 pm),
      not through str(); the other findings do not touch this section.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

H = const("h")
E = const("e")
ME = const("m_e")
C = const("c")
NA = const("N_A")
A0 = const("a_0")
R = gas_constant()
HBAR = H / (2 * math.pi)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch13_04")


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


def addv(key, x, n=3):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def order(x):
    """Power of ten of an order-of-magnitude estimate (Section 11.1): a mantissa above
    10**0.5 rounds up to the next power of ten, which is round(log10 x)."""
    return int(round(math.log10(x)))


def lam_electron(V):
    """Nonrelativistic de Broglie wavelength (m) of an electron accelerated from rest through V."""
    return H / math.sqrt(2 * ME * E * V)


def thousands(n):
    """Commas from 10,000 only; 1000-9999 stay ungrouped in prose (formatting.md 7, D25, v2)."""
    return f"{n:,}" if abs(n) >= 10000 else f"{n}"


# Printed constants (four figures) for the worked steps
H_P = float(sig(H * 1e34, 4)) * 1e-34          # 6.626e-34 J s
ME_P = float(sig(ME * 1e31, 4)) * 1e-31        # 9.109e-31 kg
E_P = float(sig(E * 1e19, 4)) * 1e-19          # 1.602e-19 C
val.add("s134-h-m", sig(H * 1e34, 4))
val.add("s134-me-m", sig(ME * 1e31, 4))
val.add("s134-e-m", sig(E * 1e19, 4))
val.add("s134-c-m", sig(C * 1e-8, 4))          # 2.998 (x 10^8 m s-1)
val.add("s134-h2-m", sig(H * 1e34, 4))         # 6.626 in the order-of-magnitude note too (one
val.add("s134-me2-m", sig(ME * 1e31, 4))       # printing per constant, chapter flag C4); 9.109

# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
DG = DATA["history"]["davisson-germer-1927"]["data"]
DG_V, DG_THETA, DG_D_A = DG["V_volts"], DG["colatitude_deg"], DG["d_A"]
DG_V2, DG_L2_A = DG["V2_volts"], DG["lambda2_diffraction_A"]
BACH = DATA["materials"]["double_slit_electrons"]["parameters_bach2013"]["value"]
DS_E = BACH["electron_energy_eV"]                       # eV
DS_W = BACH["slit_width_nm"] * 1e-9                     # m
DS_D = BACH["slit_separation_nm"] * 1e-9                # m
DS_L = BACH["collimation_to_double_slit_cm"] * 1e-2     # m
DS_RATE = BACH["detection_rate_Hz"]                     # Hz, detected (flag N2)
DS_HOURS = BACH["buildup_time_h"]
DS_SPACING = BACH["printed_mean_spacing_between_electrons_m"]   # the authors' estimate (flag N2)
CU = species("Cu", "K_alpha1_xray_nist") * 1e-10        # m (vacuum)
CC = species("C2H6", "bond_length_CC_cccbdb") * 1e-10   # m
BB = DATA["materials"]["baseball"]["mass_circumference_obr2025"]["value"]
OZ = DATA["standards"]["ounce_avoirdupois"]["value"]
INCH = DATA["standards"]["foot"]["value"] / 12.0

# ---------------------------------------------------------------------------------------
# Lead and subsection 1: the electron accelerated through 54 V; Math note 1
# ---------------------------------------------------------------------------------------
val.add("s134-dg-V", str(DG_V))
val.add("s134-dg-theta", str(DG_THETA))
lam54 = lam_electron(DG_V)
v54 = math.sqrt(2 * E * DG_V / ME)
add_sci("s134-v54", v54, 2)                              # 4.4e6 m s-1
val.add("s134-v54-pc", sig(100 * v54 / C, 2))            # percent of c
# relativistic correction at 600 eV (registry: -0.03 percent)
EK600 = DS_E * E
lam600_rel = H / math.sqrt(2 * ME * EK600 * (1 + EK600 / (2 * ME * C ** 2)))
lam600 = lam_electron(DS_E)
rel_pct = 100 * (1 - lam600_rel / lam600)
val.add("s134-rel-pct", sig(rel_pct, 1))                 # 0.03
assert sig(rel_pct, 1) == "0.03"
# Math note 1 (orders of magnitude)
oh, ome, ov = order(H), order(ME), order(v54)
val.add("s134-mn-h-e", str(oh))                          # -33
val.add("s134-mn-me-e", str(ome))                        # -30
val.add("s134-mn-v-e", str(ov))                          # 7
val.add("s134-mn-mv-e", str(ome + ov))                   # -23
val.add("s134-mn-lam-e", str(oh - (ome + ov)))           # -10
assert oh - (ome + ov) == order(lam54) == -10
val.add("s134-sqrt10", sig(math.sqrt(10), 2))            # 3.2, the rounding threshold (11.1)
assert all(float(m) > math.sqrt(10) for m in (sig(H * 1e34, 2), sig(ME * 1e31, 2)))
val.add("s134-mn-hold-p", "1")                          # mv of a held object, about 1 kg m s-1
val.add("s134-mn-hold-e", str(oh))                       # mv ~ 1 kg m s-1 -> 10^-33 m
val.add("s134-lam54-nm", sig(lam54 * 1e9, 3))            # 0.167
val.add("s134-lam54-pm", sig(lam54 * 1e12, 3))           # 167, beside the 153.6 pm C-C bond
assert float(sig(lam54 * 1e12, 3)) == 1000 * float(sig(lam54 * 1e9, 3))
# a proton through the same potential difference: lambda scales as m^(-1/2)
MP = const("m_p")
val.add("s134-pr-fac", sig(math.sqrt(MP / ME), 2))       # 43
val.add("s134-pr-pm", sig(H / math.sqrt(2 * MP * E * DG_V) * 1e12, 2))   # 3.9 pm
# Quick example: the constants of Eq. 13.3 collected, h^2/(2 m_e e) in V nm^2; 600 V
QK = H ** 2 / (2 * ME * E) * 1e18                        # V nm2
val.add("s134-qx-k", sig(QK, 4))                         # 1.504
qk_p = float(sig(QK, 4))
val.add("s134-qx-ratio", sig(qk_p / DS_E, 3))            # 0.00251 nm2
val.add("s134-qx-lam", sig(math.sqrt(qk_p / DS_E), 3))   # 0.0501 nm
assert sig(math.sqrt(qk_p / DS_E) * 1e3, 3) == sig(lam_electron(DS_E) * 1e12, 3)
# Davisson wrote (150/V)^(1/2) angstrom (history entry's source): the same constant

# ---------------------------------------------------------------------------------------
# Worked example: Davisson and Germer at 54 V; Your turn at 65 V
# ---------------------------------------------------------------------------------------
d_nm = DG_D_A / 10
val.add("s134-ex-d", f"{d_nm:.3f}")                      # 0.215 nm (Davisson's 2.15 A)
sin_p = float(sig(math.sin(math.radians(DG_THETA)), 3))
val.add("s134-ex-sin", sig(math.sin(math.radians(DG_THETA)), 3))      # 0.766
lc = sig(d_nm * sin_p, 3)                                # from the printed 0.215 and 0.766
val.add("s134-ex-lc", lc)                                # 0.165 nm
assert lc == sig(d_nm * math.sin(math.radians(DG_THETA)), 3)
twomeV = 2 * ME_P * E_P * DG_V                           # from the printed constants
add_sci("s134-ex-2meV", twomeV, 4)                       # 1.576e-47 kg J
p_p = math.sqrt(float(sig(twomeV * 1e47, 4)) * 1e-47)
add_sci("s134-ex-p", p_p, 4)                             # 3.970e-24 kg m s-1
p_pp = float(sig(p_p * 1e24, 4)) * 1e-24
lam_p = H_P / p_pp
add_sci("s134-ex-lam", lam_p, 4)                         # 1.669e-10 m
assert sig(lam_p, 4) == sig(lam54, 4)
ld = sig(lam_p * 1e9, 3)
val.add("s134-ex-ld", ld)                                # 0.167 nm
pct = 100 * (float(ld) - float(lc)) / float(ld)
val.add("s134-ex-pct", sig(pct, 1))                      # 1 percent
# Davisson's own printed numbers (history entry) agree with the computed ones
assert abs(DG["lambda_diffraction_A"] / 10 - float(lc)) < 1e-9
assert abs(DG["lambda_de_broglie_A"] / 10 - float(ld)) < 1e-9
val.add("s134-yt-V", str(DG_V2))
val.add("s134-yt-lc", f"{DG_L2_A / 10:.3f}")             # 0.150 nm, measured
lam65 = lam_electron(DG_V2)
val.add("s134-yt-ld", sig(lam65 * 1e9, 3))               # 0.152 nm
assert abs(DG["lambda2_de_broglie_A"] / 10 - lam65 * 1e9) < 5e-4
val.add("s134-yt-pct", sig(100 * (float(sig(lam65 * 1e9, 3)) - DG_L2_A / 10)
                           / float(sig(lam65 * 1e9, 3)), 1))

# ---------------------------------------------------------------------------------------
# An X-ray photon and an electron of the same wavelength (Cu K-alpha1, vacuum)
# ---------------------------------------------------------------------------------------
val.add("s134-xr-nm", f"{CU * 1e9:.5f}")                 # 0.15406 nm (flag N8: five figures; in nm as
cu_p = float(f"{CU * 1e9:.5f}") * 1e-9                   # Section 13.1 prints it, chapter flag C14)
E_ph = H * C / cu_p / E                                  # eV
E_el = H ** 2 / (2 * ME * cu_p ** 2) / E                 # eV
val.add("s134-xr-ph", thousands(int(sig(E_ph, 4))))      # 8,048 (text mode, not in \SI)
val.add("s134-xr-el", sig(E_el, 3))                      # 63.4
assert sig(E_ph, 4) == "8048" and sig(E_el, 3) == "63.4"
val.add("s134-xr-fac", sig(float(sig(E_ph, 4)) / float(sig(E_el, 3)), 2))   # about 130

# In practice: an electron microscope (history.stm-nobel-1986: Ruska's half of the 1986 prize);
# electrons through 10 kV (chosen) against visible light (materials.visible_light, NASA)
VIS = DATA["materials"]["visible_light"]["wavelength_range_nasa"]["value"]   # nm
assert "Ernst Ruska" in DATA["history"]["stm-nobel-1986"]["statement"]
EM_V = 10000                                             # V, chosen
val.add("s134-em-kV", str(EM_V // 1000))
val.add("s134-vis-lo", str(VIS[0]))
val.add("s134-vis-hi", str(VIS[1]))
lam_em = math.sqrt(qk_p / EM_V)                          # nm, from the Quick example's constant
val.add("s134-em-pm", sig(lam_em * 1e3, 2))              # 12 pm
assert sig(lam_em * 1e3, 2) == sig(lam_electron(EM_V) * 1e12, 2)
EK_EM = EM_V * E
lam_em_rel = H / math.sqrt(2 * ME * EK_EM * (1 + EK_EM / (2 * ME * C ** 2)))
val.add("s134-em-rel", sig(100 * (1 - lam_em_rel / lam_electron(EM_V)), 1))   # 0.5 percent
val.add("s134-em-ratio", thousands(int(sig(VIS[0] / (float(sig(lam_em * 1e3, 2)) * 1e-3), 1))))

# In practice: Bragg's law and X-ray crystallography (OS 2026-11-22, follow-up of OS [018]/D16).
# The strongest line of the NBS powder pattern of NaCl (species.NaCl.xrd_200_reflection_nbs1953):
# the circular prints d = 2.821 A, measured as a Bragg angle with Cu K-alpha1 of the stated
# 1.5405 A, so inverting Bragg's law with that wavelength gives back the measured angle. The box
# then finds d from this angle with the NIST Cu K-alpha1 wavelength printed in this section
# (s134-xr-nm) and compares it with half the cube edge a of rock salt
# (species.NaCl.lattice_constant_nbs1953), the distance from each Na+ to its nearest Cl-.
NBS200 = species("NaCl", "xrd_200_reflection_nbs1953")
A_NACL = species("NaCl", "lattice_constant_nbs1953") * 1e-10            # m
th_B = math.asin(NBS200["radiation_wavelength_A"] / (2 * NBS200["d_A"]))  # rad, the measured angle
val.add("s134-br-2th", sig(math.degrees(2 * th_B), 3))                  # 31.7 degrees
th_B_p = math.radians(float(sig(math.degrees(2 * th_B), 3)) / 2)        # from the printed 31.7
val.add("s134-br-th", f"{math.degrees(th_B_p):.2f}")                    # 15.85 degrees (exact half)
val.add("s134-br-sin", sig(math.sin(th_B_p), 4))                        # 0.2731 (guard digit, D24)
d_B = cu_p / (2 * math.sin(th_B))                                       # m, full precision
val.add("s134-br-d", sig(d_B * 1e9, 3))                                 # 0.282 nm
assert sig(d_B * 1e9, 3) == sig(cu_p / (2 * float(sig(math.sin(th_B_p), 4))) * 1e9, 3)
assert sig(d_B * 1e9, 3) == sig(A_NACL / 2 * 1e9, 3)                    # a/2 = 0.2820 nm
assert abs(d_B / (A_NACL / 2) - 1) < 1e-3
XH = DATA["history"]["xray-crystallography-bragg-dna-myoglobin"]
assert "for their services in the analysis of crystal structure by means of X-rays" in XH["statement"]
assert "Rosalind Franklin's X-ray diffraction photographs" in XH["statement"]
assert "myoglobin molecule obtained by X-ray analysis" in XH["statement"]

# ---------------------------------------------------------------------------------------
# The double slit of the 2013 experiment
# ---------------------------------------------------------------------------------------
val.add("s134-ds-E", str(DS_E))
val.add("s134-ds-w", f"{DS_W * 1e9:.0f}")
val.add("s134-ds-d", f"{DS_D * 1e9:.0f}")
lam_ds = lam600
val.add("s134-ds-lam", sig(lam_ds * 1e12, 3))            # 50.1 pm
dth = float(sig(lam_ds * 1e12, 3)) * 1e-12 / DS_D        # from the printed 50.1 pm
val.add("s134-ds-dth", sig(dth * 1e6, 3))                # 184 urad (179 with v1 slits)
assert sig(dth * 1e6, 3) == sig(lam_ds / DS_D * 1e6, 3)
val.add("s134-ds-dth-deg", sig(math.degrees(lam_ds / DS_D), 3))   # 0.0105 degrees
D_MM = 1e-3                                              # m, slits a millimeter apart (chosen)
val.add("s134-ds-dmm", "1")
add_sci("s134-ds-thmm", float(sig(lam_ds * 1e12, 3)) * 1e-12 / D_MM, 2)   # 5.0e-8 rad
val.add("s134-ds-mmfac", thousands(int(sig(D_MM / DS_D, 2))))             # 3700
L_SCR = 1.0                                              # m, a screen distance chosen for illustration
val.add("s134-ds-Lscr", "1")
val.add("s134-ds-xscr", sig(L_SCR * float(sig(dth * 1e6, 3)) * 1e-6 * 1e3, 3))   # 0.184 mm
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine"}                          # numbers one to nine without a unit
val.add("s134-ds-rate-w", WORDS[int(DS_RATE)])           # about one electron per second
val.add("s134-ds-hours-w", WORDS[int(DS_HOURS)])         # about two hours
assert DS_RATE == int(DS_RATE) and DS_HOURS == int(DS_HOURS)
v600 = math.sqrt(2 * EK600 / ME)
add_sci("s134-ds-v", v600, 3)                            # 1.45e7 m s-1
val.add("s134-ds-L", f"{DS_L * 100:.1f}")                # 30.5 cm
t_flight = DS_L / v600
val.add("s134-ds-tf", sig(t_flight * 1e9, 2))            # 21 ns
# NEW-ch13-1 (v2): the spacing between consecutive electrons computed from the speed and the
# detection rate, v/(1 Hz) = 1.45e7 m; the authors' printed 2.3e6 m (DS_SPACING) is not printed
add_sci("s134-ds-sp", v600 / DS_RATE, 1)                 # 1e7 m (the rate is "about 1 Hz", one figure)
assert DS_SPACING < v600 / DS_RATE
env = lam_ds / DS_W                                      # first zero of the single-slit envelope
val.add("s134-ds-env", thousands(int(sig(env * 1e6, 2))))  # about 810 urad (62 nm slits)
n_in = int(math.floor(DS_D / DS_W))                      # bright fringes n = 0 ... n_in on each side
assert n_in == 4 and DS_D / DS_W % 1 > 0                 # published 272/62 nm (PC-882, v2)
val.add("s134-ds-dlam", thousands(int(sig(DS_D / lam_ds, 2))))   # d is about 5400 wavelengths
val.add("s134-mn2-e", str(order(dth)))                   # fringes near 10^-4 rad
add_sci("s134-mn2-rel", dth ** 2 / 6, 1)                 # sin vs theta at the first fringe, 6e-9
N_TOTAL = int(sig(DS_HOURS * 3600 * DS_RATE, 1))         # about 7000 in two hours at 1 Hz
val.add("s134-ds-ntot", thousands(N_TOTAL))

# ---------------------------------------------------------------------------------------
# Baseball
# ---------------------------------------------------------------------------------------
m_bb = (BB["mass_min"] + BB["mass_max"]) / 2 * OZ        # middle of the rule's range, kg
C_bb = (BB["circumference_min"] + BB["circumference_max"]) / 2 * INCH
D_bb = C_bb / math.pi
val.add("s134-bb-mlo", sig(BB["mass_min"] * OZ * 1e3, 4))   # 141.7 g
val.add("s134-bb-mhi", sig(BB["mass_max"] * OZ * 1e3, 4))   # 148.8 g
val.add("s134-bb-m", sig(m_bb * 1e3, 3))                 # 145 g
val.add("s134-bb-mkg", sig(m_bb, 3))                     # 0.145 kg
val.add("s134-bb-D", sig(D_bb * 100, 3))                 # 7.38 cm
val.add("s134-bb-Dm", sig(D_bb, 3))                      # 0.0738 m
BB_V = 40                                                # m s-1, chosen as illustrative
val.add("s134-bb-v", str(BB_V))
m_bb_p = float(sig(m_bb, 3))
lam_bb = H_P / (m_bb_p * BB_V)
add_sci("s134-bb-lam", lam_bb, 2)                        # 1.1e-34 m
add_sci("s134-bb-mv", m_bb_p * BB_V, 2)                  # 5.8 kg m s-1
val.add("s134-bb-ratio-e", str(order(lam_bb / D_bb)))    # about 10^-33 of its diameter
# spacing that would give the ball fringes as far apart as the electrons' 184 urad (Eq. 13.5)
val.add("s134-bb-dneed-e", str(order(float(sig(lam_bb, 2)) / (float(sig(dth * 1e6, 3)) * 1e-6))))
BB_SLIT = 1.0                                            # m, a 1 m opening (chosen), its width w
val.add("s134-bb-slit", "1")
add_sci("s134-bb-ang", float(sig(lam_bb, 2)) / BB_SLIT, 2)   # 1.1e-34 rad
# against the 184 urad of the electrons
val.add("s134-bb-vs-e", str(order(dth / (float(sig(lam_bb, 2)) / BB_SLIT))))   # 10^30
val.add("s134-cmp-e", str(order(m_bb_p * BB_V / (ME * v54))))     # momenta differ by ~10^24
# an electron as slow as the ball: wavelength in micrometers
val.add("s134-el40-um", sig(H / (ME * BB_V) * 1e6, 2))   # 18 um
val.add("s134-el40-ratio", sig(float(sig(H / (ME * BB_V) * 1e6, 2)) * 1e-6 / DS_W, 2))   # 290
assert order(m_bb_p * BB_V / (ME * v54)) == order(lam54 / lam_bb)

# Figure of the path difference (TikZ schematic): alt text and long description, no numbers
# Redrawn at the editor-in-chief's request (2026-11-15): incoming wave, outgoing crests, triangle
# v2 (OS [018], D16): the redrawn sketch has no wavefront or crest lines; the extra path is Δs
# OS 2026-11-22 (release candidate): one panel, the head-on rows only; no Bragg panel
val.add("s134-f0-alt", (
    "Sketch of a wave striking two rows of atoms d apart head-on; rays leave at the angle θ, and "
    "the left ray travels Δs = d sin θ farther."))
assert len(dict(val.items)["s134-f0-alt"]) <= 150
val.add("s134-f0-long", (
    "Two dots on a horizontal crystal face, a distance d apart, stand for two neighboring rows of "
    "atoms. From above, two parallel vertical arrows bring the incoming wave straight down onto "
    "the dots, labeled as in step at both rows. From each dot a parallel arrow leaves to the upper "
    "right, toward a distant detector, at the angle θ from the vertical; an arc at the right dot "
    "marks θ. A dotted line runs from the right dot to the left arrow and meets it at a right "
    "angle, closing a shaded right triangle whose hypotenuse is the spacing d and whose angle at "
    "the right dot is again θ. The part of the left arrow inside the triangle, drawn thick and "
    "labeled Δs = d sin θ, is the extra path of the left ray. Beyond the dotted line, both arrows "
    "run the same length and end on one line at right angles to them."))

# Figure of Bragg's reflection by planes (TikZ schematic, In practice box; OS 2026-11-22): no numbers
val.add("s134-fb-alt", (
    "Sketch of a wave reflected by two planes of atoms d apart at the angle θB; the lower ray "
    "travels 2d sin θB farther."))
assert len(dict(val.items)["s134-fb-alt"]) <= 150
val.add("s134-fb-long", (
    "Three horizontal lines of evenly spaced dots stand for parallel planes of atoms, a distance d "
    "apart, marked by a vertical double arrow at the right. From the upper left, two parallel "
    "arrows labeled incident wave slant down to the right and strike one atom in the top plane and "
    "the atom directly below it in the second plane. From these two atoms, two parallel arrows "
    "labeled diffracted wave leave to the upper right. Arcs at the top atom mark the angle θB "
    "between the incident arrow and the plane, and the same angle θB between the plane and the "
    "diffracted arrow. A dashed arrow continues the lower incident arrow beyond the second plane "
    "and is labeled direct beam; a double-headed arc between it and the lower diffracted arrow is "
    "labeled 2θB. Dotted lines run from the top atom to the lower incident and the lower "
    "diffracted arrow, meeting each at a right angle, and a third dotted line joins the two atoms. "
    "They close two shaded right triangles whose hypotenuse is the spacing d; inside the left "
    "triangle, the angle θB is marked again at the top atom. The parts of the lower arrows inside the triangles, just before and "
    "after the second plane, are drawn thick and each labeled d sin θB; together they are the "
    "extra path of the lower ray."))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 electron through 100 V (chosen); potential difference for lambda = C-C bond of ethane
P1_V = 100
val.add("s134-p1-V", str(P1_V))
add_sci("s134-p1-2meV", 2 * ME_P * E_P * P1_V, 4)
p1_p = math.sqrt(float(sig(2 * ME_P * E_P * P1_V * 1e47, 4)) * 1e-47)
add_sci("s134-p1-p", p1_p, 4)
p1_lam = H_P / (float(sig(p1_p * 1e24, 4)) * 1e-24)
val.add("s134-p1-lam", sig(p1_lam * 1e12, 3))            # 123 pm
assert sig(p1_lam * 1e12, 3) == sig(lam_electron(P1_V) * 1e12, 3)
val.add("s134-p1-cc", f"{CC * 1e12:.1f}")                # 153.6 pm
cc_p = float(f"{CC * 1e12:.1f}") * 1e-12
V_cc = H_P ** 2 / (2 * ME_P * E_P * cc_p ** 2)
add_sci("s134-p1-h2", H_P ** 2, 4)                       # 4.390e-67 J2 s2
add_sci("s134-p1-den", 2 * ME_P * E_P * cc_p ** 2, 4)
V_cc_pp = float(sig(H_P ** 2 * 1e67, 4)) * 1e-67 / (float(sci(2 * ME_P * E_P * cc_p ** 2, 4)[0])
                                                     * 10 ** int(sci(2 * ME_P * E_P * cc_p ** 2, 4)[1]))
val.add("s134-p1-Vcc", sig(V_cc_pp, 3))                  # 63.8 V
assert sig(V_cc_pp, 3) == sig(H ** 2 / (2 * ME * E * (CC) ** 2), 3)

# P2 p = hbar k for an electron accelerated through 150 V (chosen): momentum, k, lambda = 2 pi/k,
# checked against the Quick example's shortcut (replaces a nitrogen item that repeated 13.2)
P2_V = 150
val.add("s134-p2-V", str(P2_V))
two_p2 = 2 * ME_P * E_P * P2_V
add_sci("s134-p2-2meV", two_p2, 4)                       # 4.378e-47 kg J
p2_p = float(sci(two_p2, 4)[0]) * 10 ** int(sci(two_p2, 4)[1])
p2 = math.sqrt(p2_p)
add_sci("s134-p2-p", p2, 4)                              # 6.616e-24 kg m s-1
p2_pp = float(sci(p2, 4)[0]) * 10 ** int(sci(p2, 4)[1])
HBAR_P = float(sig(HBAR * 1e34, 4)) * 1e-34              # 1.055e-34 J s
val.add("s134-hbar-m", sig(HBAR * 1e34, 4))
val.add("s134-twopi", sig(2 * math.pi, 4))               # 6.283
k2 = p2_pp / HBAR_P                                      # m-1
add_sci("s134-p2-km", k2, 3)                             # 6.27e10 m-1
val.add("s134-p2-k", sig(k2 * 1e-9, 3))                  # nm-1
k2_p = float(sig(k2 * 1e-9, 3))
lam2 = float(sig(2 * math.pi, 4)) / k2_p                 # nm, from the printed k and 2 pi
val.add("s134-p2-lam", sig(lam2, 3))                     # 0.100 nm
assert sig(lam2, 3) == sig(lam_electron(P2_V) * 1e9, 3)
assert sig(k2 * 1e-9, 3) == sig(2 * math.pi / lam_electron(P2_V) * 1e-9, 3)
val.add("s134-p2-qx-ratio", sig(qk_p / P2_V, 3))         # 1.504/150 nm2
val.add("s134-p2-qx", sig(math.sqrt(qk_p / P2_V), 3))    # 0.100 nm, the shortcut
assert sig(math.sqrt(qk_p / P2_V), 3) == sig(lam2, 3)

# P3 photon and electron of 0.200 nm (chosen)
P3_L = 0.200e-9
val.add("s134-p3-l", "0.200")
C_P = float(sig(C * 1e-8, 4)) * 1e8
E3_phJ = H_P * C_P / P3_L
E3_elJ = H_P ** 2 / (2 * ME_P * P3_L ** 2)
add_sci("s134-p3-phJ", E3_phJ, 3)                        # 9.93e-16 J
add_sci("s134-p3-elJ", E3_elJ, 3)                        # 6.03e-18 J
E3_ph = float(sci(E3_phJ, 3)[0]) * 10 ** int(sci(E3_phJ, 3)[1]) / E_P
E3_el = float(sci(E3_elJ, 3)[0]) * 10 ** int(sci(E3_elJ, 3)[1]) / E_P
val.add("s134-p3-ph", thousands(int(sig(E3_ph, 3))))     # 6,200 eV (text mode)
val.add("s134-p3-ph-k", sig(E3_ph / 1000, 3))            # 6.20 keV
val.add("s134-p3-el", sig(E3_el, 3))                     # 37.6 eV
assert sig(E3_ph / 1000, 3) == sig(H * C / P3_L / E / 1000, 3)
assert sig(E3_el, 3) == sig(H ** 2 / (2 * ME * P3_L ** 2) / E, 3)
add_sci("s134-p3-ratio", float(sig(E3_el, 3)) / (float(sig(E3_ph / 1000, 3)) * 1000), 2)
add_sci("s134-p3-ratio-f", H_P / (2 * ME_P * C_P * P3_L), 2)     # h/(2 m_e c lambda)
assert sci(float(sig(E3_el, 3)) / (float(sig(E3_ph / 1000, 3)) * 1000), 2) == \
    sci(H / (2 * ME * C * P3_L), 2)
add_sci("s134-p3-num", H_P, 4)
add_sci("s134-p3-den", 2 * ME_P * C_P * P3_L, 4)

# P4 600 eV electrons: third bright fringe; energy for half the spacing; spacing for half
th3_p = 3 * float(sig(lam_ds * 1e12, 3)) * 1e-12 / DS_D * 1e6   # from the printed 50.1 pm
val.add("s134-p4-th3", sig(th3_p, 3))                    # 553 urad
assert abs(th3_p - 3 * lam_ds / DS_D * 1e6) < 1.0
val.add("s134-p4-E", thousands(4 * DS_E))                # 2400 eV
val.add("s134-p4-d", f"{2 * DS_D * 1e9:.0f}")            # 544 nm

# P5 electron whose wavelength equals the Bohr radius
val.add("s134-p5-a0", sig(A0 * 1e12, 4))                 # 52.92 pm
a0_p = float(sig(A0 * 1e12, 4)) * 1e-12
p5 = H_P / a0_p
add_sci("s134-p5-p", p5, 4)                              # 1.252e-23 kg m s-1
p5_p = float(sci(p5, 4)[0]) * 10 ** int(sci(p5, 4)[1])
v5 = p5_p / ME_P
add_sci("s134-p5-v", v5, 3)                              # 1.37e7 m s-1
assert sci(v5, 3) == sci(H / (ME * A0), 3)
val.add("s134-p5-pc", sig(100 * v5 / C, 2))              # percent of c
add_sci("s134-p5-p2", p5_p ** 2, 4)                      # p squared
Ek5 = float(sci(p5_p ** 2, 4)[0]) * 10 ** int(sci(p5_p ** 2, 4)[1]) / (2 * ME_P)
add_sci("s134-p5-EkJ", Ek5, 3)
Ek5_p = float(sci(Ek5, 3)[0]) * 10 ** int(sci(Ek5, 3)[1])
val.add("s134-p5-EkeV", sig(Ek5_p / E_P, 3))             # 537 eV
assert sig(Ek5_p / E_P, 3) == sig(H ** 2 / (2 * ME * A0 ** 2) / E, 3)

# P6 baseball at 20 m/s (a gentle toss, chosen); speed at which lambda equals its diameter
P6_V = 20
val.add("s134-p6-v", str(P6_V))
lam6 = H_P / (m_bb_p * P6_V)
add_sci("s134-p6-mv", m_bb_p * P6_V, 2)                  # 2.9 kg m s-1
add_sci("s134-p6-lam", lam6, 2)                          # 2.3e-34 m
D_bb_p = float(sig(D_bb * 100, 3)) / 100
v6 = H_P / (m_bb_p * D_bb_p)
add_sci("s134-p6-vD", v6, 2)                             # 6.2e-32 m s-1
add_sci("s134-p6-mD", m_bb_p * D_bb_p, 3)                # 1.07e-2 kg m
t6 = D_bb_p / float(sci(v6, 2)[0]) / 10 ** int(sci(v6, 2)[1])
YEAR = 365.25 * 24 * 3600.0
add_sci("s134-p6-t", t6, 2)                              # s
add_sci("s134-p6-tyr", t6 / YEAR, 2)                     # years
val.add("s134-year-m", sig(YEAR * 1e-7, 4))              # 3.156 (x 10^7 s)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 lambda = h N_A / (3 M R T)^(1/2) at the rms speed: helium and argon at 298 K, helium at 20 K
val.add("s134-c1-T1", "298")
val.add("s134-c1-T2", "20.0")                            # three figures, like 298 K (flag N5)
val.add("s134-c1-R", f"{R:.4f}")                         # 8.3145
hNA = H * NA
add_sci("s134-c1-hNA", hNA, 4)                           # 3.990e-10 J s mol-1
hNA_p = float(sci(hNA, 4)[0]) * 10 ** int(sci(hNA, 4)[1])
R_p = float(f"{R:.4f}")
for tag, sp, T_ in (("he", "He", 298), ("ar", "Ar", 298), ("he20", "He", 20.0)):
    M_txt = f"{species(sp, 'molar_mass'):.3f}"          # g mol-1, 4.003 and 39.948
    M_ = float(M_txt) / 1000
    val.add(f"s134-c1-{tag}-M", M_txt)
    x3 = 3 * M_ * R_p * T_
    val.add(f"s134-c1-{tag}-x", sig(x3, 4))              # 3MRT, kg2 m2 s-2 mol-2
    root = math.sqrt(float(sig(x3, 4)))
    val.add(f"s134-c1-{tag}-root", sig(root, 4))
    lam_c = hNA_p / float(sig(root, 4))
    val.add(f"s134-c1-{tag}-lam", sig(lam_c * 1e12, 3))   # pm, three figures (flag N5)
    assert sig(lam_c * 1e12, 3) == sig(H * NA / math.sqrt(3 * species(sp, 'molar_mass') / 1000
                                                          * R * T_) * 1e12, 3)
    # check against h/(m v_rms) directly
    m_ = species(sp, "molar_mass") / 1000 / NA
    vr = math.sqrt(3 * R * T_ / (species(sp, "molar_mass") / 1000))
    assert abs(H / (m_ * vr) - H * NA / math.sqrt(3 * species(sp, "molar_mass") / 1000 * R * T_)) < 1e-20
val.add("s134-c1-cc", f"{CC * 1e12:.1f}")
for tag in ("he", "ar", "he20"):                         # against the C-C bond, from printed values
    lam_t = float(dict(val.items)[f"s134-c1-{tag}-lam"])
    val.add(f"s134-c1-{tag}-r", sig(lam_t / float(f"{CC * 1e12:.1f}"), 2))

# C2 Davisson's surface grating in second order: sin theta = 2 lambda/d > 1; smallest V
s2 = 2 * float(lc) / d_nm
val.add("s134-c2-s", sig(s2, 3))                         # 1.53
assert s2 > 1
lam_max = d_nm * 1e-9 / 2                                # second order at 90 degrees
val.add("s134-c2-lmax", f"{d_nm / 2:.4f}")               # 0.1075 nm
val.add("s134-c2-th", "90")                              # grazing, along the surface
V2min = H ** 2 / (2 * ME * E * lam_max ** 2)
V2min_p = (H_P ** 2) / (2 * ME_P * E_P * (float(f"{d_nm / 2:.4f}") * 1e-9) ** 2)
val.add("s134-c2-V", sig(V2min_p, 3))                    # 130 V
assert sig(V2min_p, 3) == sig(V2min, 3)
add_sci("s134-c2-den", 2 * ME_P * E_P * (float(f"{d_nm / 2:.4f}") * 1e-9) ** 2, 4)
# the same from the scaling lambda ~ V^(-1/2): 54 V x (0.167/0.1075)^2
val.add("s134-c2-scale", sig(DG_V * (lam54 / lam_max) ** 2, 3))

# C3 bright fringes inside the central maximum of the single-slit envelope
val.add("s134-c3-ratio", sig(DS_D / DS_W, 2))            # 4.4
val.add("s134-c3-nmax", str(n_in))                       # 4
val.add("s134-c3-count", str(2 * n_in + 1))              # 9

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

TH_MAX = 1200e-6                                          # rad, the plotted range
BIN = 20e-6                                               # rad, histogram bins (CSV, Figure 2)
COUNTS = [10, 100, 1000, N_TOTAL]                         # chosen; the last about two hours at 1 Hz


def intensity(theta, two_slits=True):
    """Ideal far-field pattern: single-slit envelope (width w) times two-slit fringes (spacing d)."""
    s = np.sin(theta)
    env = np.sinc(DS_W * s / lam_ds) ** 2                 # np.sinc(x) = sin(pi x)/(pi x)
    return env * (np.cos(np.pi * DS_D * s / lam_ds) ** 2 if two_slits else 1.0)


def arrivals(n, two_slits, rng):
    """n arrival angles drawn from the pattern by rejection sampling inside +-TH_MAX."""
    out = []
    while len(out) < n:
        t = rng.uniform(-TH_MAX, TH_MAX, 4 * n)
        keep = t[rng.uniform(0, 1, t.size) < intensity(t, two_slits)]
        out.extend(keep.tolist())
    return np.array(out[:n])


# share of ALL electrons, over every angle, that land in the central bright fringe, between the
# first dark fringes at +-lambda/(2d) (flags S7, N6): numerical integration of the model over
# +-0.05 rad (about 50 envelope lobes), checked against the analytic total. In s = sin(theta),
# the integral of sinc^2(w s/lambda) cos^2(pi d s/lambda) over all s is lambda/(2w), because
# d/w > 1 makes the cosine term integrate to zero.
_tt = np.linspace(-0.05, 0.05, 2000001)
_ii = intensity(_tt, True)
_cen = np.abs(_tt) < lam_ds / (2 * DS_D)
_tot = _ii.sum() * (_tt[1] - _tt[0])
assert abs(_tot / (lam_ds / (2 * DS_W)) - 1) < 5e-3     # the tails beyond 0.05 rad hold ~0.2%
cfrac = 100 * _ii[_cen].sum() * (_tt[1] - _tt[0]) / (lam_ds / (2 * DS_W))
val.add("s134-ds-cfrac", sig(cfrac, 2))                  # percent, about 23
rng = np.random.default_rng(134)
th2 = arrivals(N_TOTAL, True, rng)                        # one sequence: panels show its first n
yy2 = rng.uniform(0.16, 0.93, N_TOTAL)                    # random vertical position, for display,
                                                          # kept off the strip frames (flag B5)

# Figure 1: build-up --------------------------------------------------------------------
fig, axes = plt.subplots(4, 1, figsize=(3.25, 3.3), sharex=True)
fig.subplots_adjust(hspace=0.55, left=0.04, right=0.98, top=0.95, bottom=0.13)
MS = [2.6, 1.8, 1.0, 0.6]
for i, (ax, n) in enumerate(zip(axes, COUNTS)):
    ax.plot(th2[:n] * 1e6, yy2[:n], "o", ms=MS[i], mew=0, color=GARNET,
            rasterized=n > 500)
    ax.set_xlim(-TH_MAX * 1e6, TH_MAX * 1e6)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.text(0.0, 1.06, f"({'abcd'[i]}) {thousands(n)} electrons", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=7.5)
axes[-1].set_xticks([-1200, -800, -400, 0, 400, 800, 1200])
axes[-1].set_xticklabels(["−1200", "−800", "−400", "0", "400", "800", "1200"])
axes[-1].set_xlabel(r"Angle from the straight-through direction, $\theta$/µrad")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_04_buildup." + ext), dpi=600)
plt.close(fig)

edges = np.arange(-TH_MAX, TH_MAX + BIN / 2, BIN)
centers = 0.5 * (edges[:-1] + edges[1:])
hists = [np.histogram(th2[:n], edges)[0] for n in COUNTS]
# One slit closed for the SAME running time (flags P10, P11, S11, B7): the expected counts per bin,
# a smooth curve. With the same source, one open slit gives the amplitude of one slit, so its
# intensity is env/4 in the units in which intensity() gives env cos^2 for two slits (the two
# amplitudes add, and the peak is four times one slit's). Normalized so that the two-slit curve
# holds the N_TOTAL arrivals of the run inside the plotted range.
_fine = np.linspace(-TH_MAX, TH_MAX, 240001)
_dfine = _fine[1] - _fine[0]
_norm2 = intensity(_fine, True).sum() * _dfine           # two slits, inside the range
h1 = np.array([N_TOTAL * (intensity(np.linspace(a, b, 201), False).mean() * (b - a) / 4) / _norm2
               for a, b in zip(edges[:-1], edges[1:])])
h2exp = np.array([N_TOTAL * intensity(np.linspace(a, b, 201), True).mean() * (b - a) / _norm2
                  for a, b in zip(edges[:-1], edges[1:])])
n1_total = h1.sum()                                       # about half of N_TOTAL
assert 0.45 < n1_total / N_TOTAL < 0.55
with open(os.path.join(FIG, "ch13_04_buildup.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow([f"θ/µrad (bin center, {BIN * 1e6:.0f} µrad bins)"] +
                 [f"electrons arrived, first {thousands(n)}" for n in COUNTS])
    for k, cc in enumerate(centers):
        wtr.writerow([f"{cc * 1e6:.0f}"] + [str(h[k]) for h in hists])

# counts of the long description: how many of the first 10 and the largest bins at N_TOTAL
cen_bin = int(np.argmin(np.abs(centers)))
val.add("s134-f1-n1", str(COUNTS[0]))
val.add("s134-f1-n2", str(COUNTS[1]))
val.add("s134-f1-n3", thousands(COUNTS[2]))
val.add("s134-f1-n4", thousands(COUNTS[3]))
# fringe maxima inside the plotted range near n * 184 urad: count how many are within the envelope
val.add("s134-f1-alt", (
    f"Four strips of dots for {COUNTS[0]}, {COUNTS[1]}, {thousands(COUNTS[2])}, and "
    f"{thousands(COUNTS[3])} electrons: scattered at first, the dots gather into evenly spaced "
    f"bright fringes as they add up."))
assert len(dict(val.items)["s134-f1-alt"]) <= 150
val.add("s134-f1-long", (
    f"Four horizontal strips, one above the other, share a horizontal axis: the angle from the "
    f"straight-through direction, from −{thousands(round(TH_MAX * 1e6))} to {thousands(round(TH_MAX * 1e6))} microradians. "
    f"Each dot is one computed arrival, drawn at random from the ideal two-slit pattern; its "
    f"vertical position in the strip is random. Strip (a) holds "
    f"{COUNTS[0]} dots scattered with no visible order. Strip (b), with {COUNTS[1]} dots, shows "
    f"more dots near the center but no clear fringes. Strip (c), with {thousands(COUNTS[2])} "
    f"dots, shows vertical bands of dots separated by nearly empty gaps. Strip (d), with "
    f"{thousands(COUNTS[3])} dots, shows sharp bright bands "
    f"close to {sig(dth * 1e6, 3)} microradians apart, brightest at the center and fading toward about "
    f"±{thousands(int(sig(env * 1e6, 2)))} microradians, with dark gaps between them where "
    f"almost no electron arrives."))

# Figure 2: one slit against two -----------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.2))
ax.plot(centers * 1e6, hists[-1], color=GARNET, lw=1.2, ls="-")
ax.plot(centers * 1e6, h1, color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.set_xlim(-TH_MAX * 1e6, TH_MAX * 1e6)
top = max(hists[-1].max(), h1.max())
ax.set_ylim(0, top * 1.22)
ax.set_xticks([-1200, -800, -400, 0, 400, 800, 1200])
ax.set_xticklabels(["−1200", "−800", "−400", "0", "400", "800", "1200"])
ax.set_xlabel(r"Angle from the straight-through direction, $\theta$/µrad")
ax.set_ylabel(f"Electrons per {BIN * 1e6:.0f} µrad")
# direct labels with thin leaders (flag B6): "both slits open" from the upper left to the top of
# the first side fringe on the left; "one slit closed" from above, down a dark fringe of the solid
# curve, to the dashed curve
x_b = -lam_ds / DS_D                                      # first side fringe, left
i_b = int(np.argmax(np.where(np.abs(centers - x_b) < 0.5 * lam_ds / DS_D, hists[-1], -1)))
ax.annotate("both slits open", xy=(centers[i_b] * 1e6, hists[-1][i_b]),
            xytext=(-1150, top * 1.12), color=GARNET, ha="left", va="center", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.6, shrinkA=2, shrinkB=1))
x_lab = 1.5 * lam_ds / DS_D                               # a dark fringe of the solid curve
y_cur = float(np.interp(x_lab, centers, h1))
ax.annotate("one slit closed", xy=(x_lab * 1e6, y_cur), xytext=(x_lab * 1e6, top * 1.12),
            color=BLUE, ha="center", va="center", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6, shrinkA=2, shrinkB=1))
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_04_slits." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch13_04_slits.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow([f"θ/µrad (bin center, {BIN * 1e6:.0f} µrad bins)",
                  "electrons, both slits open (computed run)",
                  "expected electrons, one slit closed, same running time"])
    for k, cc in enumerate(centers):
        wtr.writerow([f"{cc * 1e6:.0f}", str(hists[-1][k]), f"{h1[k]:.1f}"])

val.add("s134-f2-bin", f"{BIN * 1e6:.0f}")
val.add("s134-f2-max2", str(int(hists[-1].max())))
val.add("s134-f2-max1", str(int(round(h1.max()))))
val.add("s134-f2-n1", thousands(int(sig(n1_total, 2))))   # about 3500 with one slit closed
# the emptiest bin between the central and the first side fringe (both slits open)
between = (centers > 0) & (centers < lam_ds / DS_D)
gap = int(hists[-1][between].min())
val.add("s134-f2-gap", str(gap))
# the one-slit curve at that dark fringe, for the long description
i_gap = int(np.argmin(np.where(between, hists[-1], 10 ** 9)))
val.add("s134-f2-gap1", str(int(round(h1[i_gap]))))
assert h1[i_gap] > 5 * max(gap, 1)
val.add("s134-f2-alt", (
    f"Counts of electron arrivals against angle: with both slits open they rise and fall in "
    f"fringes; with one slit closed one broad hump remains."))
assert len(dict(val.items)["s134-f2-alt"]) <= 150
val.add("s134-f2-long", (
    f"The horizontal axis shows the angle from the straight-through direction from "
    f"−{thousands(round(TH_MAX * 1e6))} to {thousands(round(TH_MAX * 1e6))} microradians, and the vertical axis the number "
    f"of electrons in each bin {BIN * 1e6:.0f} microradians wide. The solid curve counts the "
    f"{thousands(N_TOTAL)} computed arrivals with both slits open; it rises and falls in "
    f"sharp fringes close to {sig(dth * 1e6, 3)} microradians apart, peaks at {int(hists[-1].max())} "
    f"electrons near the center and drops nearly to zero between fringes, to {gap} in the "
    f"emptiest bin between the central and the first side fringe. The dashed curve gives the "
    f"expected counts with one slit closed for the same running time, about "
    f"{thousands(int(sig(n1_total, 2)))} electrons in all: a single smooth hump with a maximum "
    f"of {int(round(h1.max()))} electrons per bin near the center, falling to near zero at about "
    f"±{thousands(int(sig(env * 1e6, 2)))} microradians, with no fringes. At the dark fringe "
    f"where the solid curve has {gap} electrons, the dashed curve has {int(round(h1[i_gap]))}."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("lambda 54 V %.4f nm, 65 V %.4f nm; v54 %.3e; rel600 %.4f%%" %
      (lam54 * 1e9, lam65 * 1e9, v54, rel_pct))
print("Cu: photon %.1f eV electron %.2f eV; 600 eV: lambda %.3f pm dth %.2f urad v %.4g t %.3g ns"
      % (E_ph, E_el, lam_ds * 1e12, dth * 1e6, v600, t_flight * 1e9))
print("baseball m %.4f kg D %.4f m lambda %.3e; env %.1f urad; N %d; maxima %d %d gap %d"
      % (m_bb, D_bb, lam_bb, env * 1e6, N_TOTAL, hists[-1].max(), h1.max(), gap))
