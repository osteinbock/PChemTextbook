"""Section 24.3 Pulsed NMR, MRI and EPR: every number, Figures 2 and 3, practice items, challenges.

Writes compute/out/ch24_03.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch24_03_{fid,epr}.{pdf,svg,csv}. Figure 1
(ch24_03_frame) is a TikZ schematic in figures/src and carries no numbers.

Registry inputs (registry/data.json):
  constants gamma_p (proton magnetogyric ratio, bare), h, mu_B, g_e;
  materials.brain_tissue_relaxation.t1_t2_3T_kang (frontal cortex = gray matter, frontal white
    matter, cerebrospinal fluid; 3 T, in vivo, ms);
  materials.mri_contrast_agents.r1_relaxivity_szomolanyi (gadoterate in blood, 3 T, 37 degC);
  materials.liver_fat_1H_spectrum.shifts_hamilton (water 4.7 ppm, fat CH2 1.3 ppm, printed as stored;
    added by the writer with source);
  species.H2O.t1_pure_water_diakova (oxygen-free pure water, 37 degC; added by this writer).
Chosen values (said so in the text): the field 3.00 T (that of the tissue data); B1 = 0.500 mT
(spectrometer) and 12.0 uT (MRI, P1); the Figure 2 relaxation time 25.0 ms and the water-to-fat
ratio 2:1; the inversion-recovery delays; the gradient 10.0 mT/m; the timings 500 ms and 100 ms;
the gadoterate concentration 0.500 mmol/L (the lowest blood concentration of the relaxivity study);
the EPR frequencies 9.50 GHz (X band) and 94.0 GHz; the Figure 3 line width (0.10 a).
Methyl radical: its g-value and hyperfine coupling constant were not sourced (registry notes,
"Missing or uncertain"); Figure 3 is drawn in units of a, the splitting is a symbol, no number.

Registry-check findings (work/ch23/flags_registry.json): N1 (gamma_p uncertainty) does not touch the
value used here; N6 (Kang year) is a source-field matter, no number changes; N8 (pure water T1,
Diakova et al.) is used here and the entry was added to the sandbox registry; N2-N5, N7 concern
data this section does not use.
Constants print at four figures; printed results follow from printed inputs (asserted below).
"""
import csv
import math
import os
import re
import sys
from fractions import Fraction
from math import comb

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

val = Values("ch24_03")


def addv(key, x, n=3):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def sci(x, n=3):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def both(key, full, from_printed, n):
    """Print `full` to n figures; assert that the route through printed inputs agrees."""
    s = sig(full, n)
    assert s == sig(from_printed, n), (key, full, from_printed)
    return float(val.add(key, s))


def fixed(key, x, places):
    """A value printed with a fixed number of decimal places (true minus sign added in the text).

    Rounded half-up through Decimal, as the shared sig() does (editor, 2026-11-15)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
    return float(val.add(key, f"{q:f}"))


def mdash(x):
    """A number for alt text and long descriptions, with a true minus sign."""
    return str(x).replace("-", "−")


# ---------------------------------------------------------------------------------------
# Constants (printed at four figures)
# ---------------------------------------------------------------------------------------
GAMMA = const("gamma_p")                 # rad s-1 T-1
H = const("h")
MU_B = const("mu_B")
G_E = const("g_e")
assert G_E < 0
G_FREE = abs(G_E)
# gamma and gamma/2 pi as Section 24.1 prints them (s241-gammap-m/-e = 2.6752e8 rad s-1 T-1 and
# s241-gammap-2pi = 42.577 MHz T-1, five figures; the text uses 24.1's keys, chapter flags C2, C3)
GAM_P = float(sig(GAMMA / 1e8, 5))                         # 2.6752
H_P = float(val.add("s243-h", sig(H / 1e-34, 4)))          # 6.626
MUB_P = float(val.add("s243-muB", sig(MU_B / 1e-24, 4)))   # 9.274
G_P = float(val.add("s243-g", sig(G_FREE, 5)))             # 2.0023
GAM2PI = GAMMA / (2 * math.pi) / 1e6                       # MHz per T
GAM2PI_P = float(sig(GAM2PI, 5))                           # 42.577 MHz/T
assert sig(GAM_P * 1e8 / (2 * math.pi) / 1e6, 5) == sig(GAM2PI, 5) == "42.577"

# ---------------------------------------------------------------------------------------
# Tissue data (Kang et al., 3 T) and pure water (Diakova et al.)
# ---------------------------------------------------------------------------------------
KANG_KEY = "t1_t2_3T_kang"
KANG = DATA["materials"]["brain_tissue_relaxation"][KANG_KEY]["value"]
# the field of the measured tissue and relaxivity data, as the sources state it ("3 T"), read from
# the registry keys; 3.00 T (below) is the field chosen for the calculations (numbers flag N9)
B0_SRC = re.search(r"_(\d+)T_", KANG_KEY).group(1)
assert "r1_blood_%sT" % B0_SRC in DATA["materials"]["mri_contrast_agents"][
    "r1_relaxivity_szomolanyi"]["value"][0]
assert "%s T" % B0_SRC in DATA["materials"]["brain_tissue_relaxation"][KANG_KEY]["conditions"]
val.add("s243-B0-src", B0_SRC)
row = {r["region"]: r for r in KANG}
GM = row["frontal cortex (gray matter)"]
WM = row["frontal white matter"]
CSF = row["cerebrospinal fluid"]
T1G, T2G = GM["T1"], GM["T2"]            # ms
T1W, T2W = WM["T1"], WM["T2"]
T1C, T2C = CSF["T1"], CSF["T2"]
for k, v in (("gm-T1", T1G), ("gm-T2", T2G), ("wm-T1", T1W), ("wm-T2", T2W),
             ("csf-T1", T1C), ("csf-T2", T2C)):
    val.add("s243-" + k, str(v))
PW = {r["temperature_degC"]: r["R1"] for r in species("H2O", "t1_pure_water_diakova")}
T1_PW = 1.0 / PW[37]                     # s
addv("s243-pw-T1", T1_PW, 2)             # 4.5 s
val.add("s243-pw-R1", str(PW[37]))
addv("s243-csf-wm-ratio", T1C / T1W, 2)  # 5.6
ratio_gw = T1G / T1W
addv("s243-gw-ratio", ratio_gw, 3)       # 1.64

# ---------------------------------------------------------------------------------------
# Field, Larmor frequency, 90-degree pulse (spectrometer B1 chosen 0.500 mT)
# ---------------------------------------------------------------------------------------
B0 = 3.00
val.add("s243-B0", "3.00")
NU_L = GAM2PI * B0                       # MHz
NU_L_P = both("s243-nuL", NU_L, GAM2PI_P * B0, 4)          # 127.7 MHz
B1 = 0.500e-3
val.add("s243-B1", "0.500")              # mT
t90 = (math.pi / 2) / (GAMMA * B1) * 1e6  # us
both("s243-t90", t90, (math.pi / 2) / (GAM_P * 1e8 * B1) * 1e6, 3)   # 11.7 us
# intermediate gamma B1 (printed so the steps fit a phone screen inline), four figures
GB1 = add_sci("s243-gB1", GAM_P * 1e8 * B1, 4)                       # 1.338e5 s-1
assert sig((math.pi / 2) / GB1 * 1e6, 3) == sig(t90, 3)
# intermediate g mu_B (J/T), shared by the X-band step and P6
GMUB = add_sci("s243-gmuB", G_P * MUB_P * 1e-24, 4)                  # 1.857e-23
val.add("s243-pi2", f"{math.pi / 2:.4f}")                            # 1.5708

# ---------------------------------------------------------------------------------------
# Figure 2: water and fat at 3.00 T, in a frame turning at the frequency of delta = 0
# ---------------------------------------------------------------------------------------
SHIFTS = DATA["materials"]["liver_fat_1H_spectrum"]["shifts_hamilton"]["value"]
D_WAT = SHIFTS[0]["delta"]
D_FAT = SHIFTS[1]["delta"]
assert SHIFTS[0]["peak"] == "water" and "CH2" in SHIFTS[1]["peak"]
# printed as stored (4.7 and 1.3 ppm; editor, numbers flag N8), and the difference to the same place
D_PLACES = max(len(repr(d).split(".")[1]) if "." in repr(d) else 0 for d in (D_WAT, D_FAT))
D_WAT_S = val.add("s243-d-water", repr(D_WAT))
D_FAT_S = val.add("s243-d-fat", repr(D_FAT))
fixed("s243-d-diff", D_WAT - D_FAT, D_PLACES)              # 3.4 ppm
NU_W = D_WAT * NU_L                       # Hz (ppm x MHz = Hz)
NU_F = D_FAT * NU_L
both("s243-nu-water", NU_W, D_WAT * NU_L_P, 3)             # 600 Hz
both("s243-nu-fat", NU_F, D_FAT * NU_L_P, 3)               # 166 Hz
DNU = both("s243-nu-diff", NU_W - NU_F, (D_WAT - D_FAT) * NU_L_P, 3)   # 434 Hz
T2_FIG = 25.0e-3                          # s, chosen
val.add("s243-f2-T2", "25.0")
AMP_W, AMP_F = 2.0, 1.0                   # chosen water-to-fat ratio 2:1
val.add("s243-f2-ratio", "2")
WIDTH_FIG = 1 / (math.pi * T2_FIG)
addv("s243-f2-width", WIDTH_FIG, 3)       # 12.7 Hz
TSHOW = 0.060                             # s, the window of panel (a) (moved up in version 2)
val.add("s243-f2-tmax", f"{TSHOW * 1e3:.0f}")    # 60 ms shown (printed in the caption since version 2)

dt = 1.0e-5
T_REC = 0.400
t = np.arange(0.0, T_REC, dt)             # 400 ms record for the transform
# version 2 (PC-880): the record length and sampling interval, printed in the caption
val.add("s243-f2-trec", f"{T_REC * 1e3:.0f}")    # 400 ms
val.add("s243-f2-dt", f"{dt * 1e6:.0f}")         # 10 us
fid = (AMP_W * np.cos(2 * np.pi * NU_W * t) + AMP_F * np.cos(2 * np.pi * NU_F * t)) * np.exp(-t / T2_FIG)
# discrete version of F(nu) = integral_0^inf S(t) cos(2 pi nu t) dt (trapezoid weights)
w = np.full_like(t, dt)
w[0] = dt / 2
nu_axis = np.arange(0.0, 800.01, 0.5)
F = np.array([np.sum(w * fid * np.cos(2 * np.pi * nu * t)) for nu in nu_axis])
# check against the analytic Lorentzian height at each line, A T2 / 2
iw, iff = int(round(NU_W / 0.5)), int(round(NU_F / 0.5))
peak_w = F[np.argmax(F)]
assert abs(nu_axis[np.argmax(F)] - NU_W) < 1.0
assert abs(peak_w - AMP_W * T2_FIG / 2) / (AMP_W * T2_FIG / 2) < 0.02
# half width of the water line ~ 1/(pi T2)
half = peak_w / 2
above = nu_axis[(F >= half) & (nu_axis > NU_W - 60) & (nu_axis < NU_W + 60)]
fwhm = above.max() - above.min()
assert abs(fwhm - WIDTH_FIG) < 1.2, fwhm

# ---------------------------------------------------------------------------------------
# Worked example: inversion recovery of gray matter, delays chosen; signals from stored T1
# ---------------------------------------------------------------------------------------
DELAYS = [200, 600, 1000, 1400]           # ms
sigs = []
for i, td in enumerate(DELAYS):
    s = 1 - 2 * math.exp(-td / T1G)
    st = f"{s:.3f}"
    sigs.append(float(st))
    val.add(f"s243-ex-t{i + 1}", str(td))
    val.add(f"s243-ex-s{i + 1}", st.replace("-", ""))       # sign written in the text
    val.add(f"s243-ex-sgn{i + 1}", "-" if s < 0 else "+")
assert [s < 0 for s in sigs] == [True, True, False, False]
gap1 = (1 - sigs[0]) / 2
gap4 = (1 - sigs[3]) / 2
g1 = fixed("s243-ex-gap1", gap1, 3)       # 0.847
g4 = fixed("s243-ex-gap4", gap4, 3)       # 0.313
# version 2 (PC-031, D24): T1 and the null point from the unrounded logarithms of the given signals,
# rounded once; the logarithms and T1 are shown with one guard digit (four decimals, 1205.4 ms) so
# that each printed step reproduces the next (v1 rounded the logarithms to three decimals and the
# null point to 1.20 s x 0.693 = 832 ms)
L1, L4 = math.log(gap1), math.log(gap4)
l1 = fixed("s243-ex-ln1", L1, 4)          # -0.1661 (minus in text)
l4 = fixed("s243-ex-ln4", L4, 4)          # -1.1616
dl = fixed("s243-ex-dln", L1 - L4, 4)     # 0.9955 (L1 - L4 > 0)
assert f"{l1 - l4:.4f}" == f"{dl:.4f}"
val.add("s243-ex-ln1-abs", f"{abs(l1):.4f}")
val.add("s243-ex-ln4-abs", f"{abs(l4):.4f}")
dtd = DELAYS[3] - DELAYS[0]
val.add("s243-ex-dt", str(dtd))
T1_fit = dtd / (L1 - L4)                   # ms, unrounded
both("s243-ex-T1ms", T1_fit, dtd / dl, 5)  # 1205.4 ms, one guard digit
t1fit_s = sig(T1_fit / 1000, 3)
val.add("s243-ex-T1", t1fit_s)             # 1.21 s
assert abs(float(t1fit_s) * 1000 - T1G) / T1G < 0.01
null_g = T1_fit * math.log(2)
val.add("s243-ln2", "0.693")
val.add("s243-ex-ln2", f"{math.log(2):.5f}")   # 0.69315, ln 2 with the guard digit of the null-point step
both("s243-ex-null", null_g, float(sig(T1_fit, 5)) * float(f"{math.log(2):.5f}"), 3)   # 836 ms, between 600 and 1000
assert DELAYS[1] < null_g < DELAYS[2]
# Your turn: white matter's null point (from stored T1) and T1 back from it
null_w = T1W * math.log(2)
NW = addv("s243-yt-null", null_w, 3)       # 509 ms
both("s243-yt-T1", NW / math.log(2), NW / 0.693, 3)              # 734 ms

# ---------------------------------------------------------------------------------------
# MRI: gradient and contrast (timings chosen)
# ---------------------------------------------------------------------------------------
GRAD = 10.0                                # mT per m
val.add("s243-grad", "10.0")
per_cm = GAM2PI * 1e6 * GRAD * 1e-3 * 1e-2  # Hz per cm
both("s243-grad-cm", per_cm / 1e3, GAM2PI_P * 1e6 * GRAD * 1e-5 / 1e3, 3)   # 4.26 kHz per cm
both("s243-grad-m", per_cm * 100 / 1e3, GAM2PI_P * GRAD, 3)                 # 426 kHz per m
TR = 500
val.add("s243-TR", str(TR))
sw = 1 - math.exp(-TR / T1W)
sg = 1 - math.exp(-TR / T1G)
sc = 1 - math.exp(-TR / T1C)
addv("s243-t1w-wm", sw, 3)                 # 0.494
addv("s243-t1w-gm", sg, 3)                 # 0.339
addv("s243-t1w-csf", sc, 3)                # 0.115
assert sw > sg > sc
TE = 100
val.add("s243-TE", str(TE))
ew, eg, ec = math.exp(-TE / T2W), math.exp(-TE / T2G), math.exp(-TE / T2C)
# two figures where T2 has two (68 and 82 ms; numbers flag N5), three from the CSF's 1359 ms
addv("s243-t2w-wm", ew, 2)                 # 0.23
addv("s243-t2w-gm", eg, 2)                 # 0.30
addv("s243-t2w-csf", ec, 3)                # 0.929
assert ec > eg > ew

# ---------------------------------------------------------------------------------------
# In practice: gadoterate in blood at 3 T (relaxivity stored), concentration chosen
# ---------------------------------------------------------------------------------------
RELAX = DATA["materials"]["mri_contrast_agents"]["r1_relaxivity_szomolanyi"]["value"]
gado = {r["agent"]: r for r in RELAX}["gadoterate"]
R1GD = gado["r1_blood_3T"]                 # L mmol-1 s-1
val.add("s243-gd-r1", f"{R1GD:.2f}")
CGD = 0.500                                # chosen at three figures (numbers flag N2)
val.add("s243-gd-c", "0.500")
add_rate = both("s243-gd-add", R1GD * CGD, R1GD * CGD, 3)      # 1.36 s-1
r_g = 1000.0 / T1G
rg = addv("s243-gd-rgm", r_g, 3)           # 0.829 s-1
r_tot = both("s243-gd-rtot", r_g + R1GD * CGD, rg + add_rate, 3)   # 2.19 s-1
both("s243-gd-T1", 1000.0 / (r_g + R1GD * CGD), 1000.0 / r_tot, 3)  # 457 ms

# ---------------------------------------------------------------------------------------
# EPR: g positive, frequency ratio, X band
# ---------------------------------------------------------------------------------------
HBAR = H / (2 * math.pi)
ratio = G_FREE * MU_B / (HBAR * GAMMA)
both("s243-epr-ratio", ratio, G_P * MUB_P * 1e-24 / (H_P * 1e-34 / (2 * math.pi) * GAM_P * 1e8), 3)  # 658
NU_X = 9.50                                 # GHz, chosen
val.add("s243-nuX", "9.50")
B_X = H * NU_X * 1e9 / (G_FREE * MU_B)      # T
BX = both("s243-BX", B_X * 1e3, H_P * 1e-34 * NU_X * 1e9 / (G_P * MUB_P * 1e-24) * 1e3, 3)  # 339 mT
HNUX = add_sci("s243-hnuX", H_P * 1e-34 * NU_X * 1e9, 4)              # 6.295e-24 J
assert sig(HNUX / GMUB * 1e3, 3) == sig(B_X * 1e3, 3)
both("s243-BX-H", GAM2PI * B_X, GAM2PI_P * BX * 1e-3, 3)      # 14.4 MHz
both("s243-epr-3T", G_FREE * MU_B * B0 / H / 1e9, G_P * MUB_P * 1e-24 * B0 / (H_P * 1e-34) / 1e9, 3)  # 84.1 GHz

# ---------------------------------------------------------------------------------------
# Figure 3: methyl radical, 1:3:3:1, in units of the hyperfine coupling constant a
# ---------------------------------------------------------------------------------------
N_H = 3
INT = [comb(N_H, k) for k in range(N_H + 1)]
assert INT == [1, 3, 3, 1]
POS = [k - N_H / 2 for k in range(N_H + 1)]          # -1.5 ... 1.5 (units of a)
GAMMA_L = 0.10                                        # Lorentzian half width, units of a (chosen)
val.add("s243-f3-width", "0.10")
xb = np.linspace(-2.5, 2.5, 2001)


def lor(x, x0, g):
    return g / np.pi / ((x - x0) ** 2 + g ** 2)


absorb = sum(i * lor(xb, p, GAMMA_L) for i, p in zip(INT, POS))
deriv = np.gradient(absorb, xb)
# derivative crosses zero at each line center
for p in POS:
    j = int(np.argmin(np.abs(xb - p)))
    assert abs(deriv[j]) < 0.02 * np.max(np.abs(deriv))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 MRI pulse, B1 = 12.0 uT
P1_B1 = 12.0e-6
val.add("s243-p1-B1", "12.0")
p1_t90 = (math.pi / 2) / (GAMMA * P1_B1) * 1e3     # ms
both("s243-p1-t90", p1_t90, (math.pi / 2) / (GAM_P * 1e8 * P1_B1) * 1e3, 3)   # 0.489 ms
P1_TP = 0.200e-3
val.add("s243-p1-tp", "0.200")
th = GAMMA * P1_B1 * P1_TP
th_p = both("s243-p1-theta", th, GAM_P * 1e8 * P1_B1 * P1_TP, 3)            # 0.642 rad
P1GB = add_sci("s243-p1-gB1", GAM_P * 1e8 * P1_B1, 4)                       # 3.210e3 s-1
assert sig((math.pi / 2) / P1GB * 1e3, 3) == sig(p1_t90, 3)
assert sig(P1GB * P1_TP, 3) == sig(th, 3)
both("s243-p1-deg", math.degrees(th), th_p * 180 / math.pi, 3)               # 36.8 degrees
# P2 line widths
both("s243-p2-wcsf", 1 / (math.pi * T2C / 1000), 1 / (math.pi * T2C / 1000), 3)   # 0.234 Hz
both("s243-p2-wwm", 1 / (math.pi * T2W / 1000), 1 / (math.pi * T2W / 1000), 2)    # 4.7 Hz (T2 68 ms)
P2_W = 2.50
val.add("s243-p2-width", "2.50")
both("s243-p2-T2", 1 / (math.pi * P2_W) * 1000, 1 / (math.pi * P2_W) * 1000, 3)    # 127 ms
# P3 recovery after a 90-degree pulse
P3_T = 300
val.add("s243-p3-t", str(P3_T))
addv("s243-p3-wm", 1 - math.exp(-P3_T / T1W), 3)       # 0.335
addv("s243-p3-csf", 1 - math.exp(-P3_T / T1C), 3)      # 0.0708
val.add("s243-p3-pct", "95")                            # percent recovered (chosen)
val.add("s243-p3-left", "0.05")                         # fraction of the gap left
val.add("s243-p3-ln20", f"{math.log(20):.3f}")          # 2.996 = ln(1/0.05)
# (b) pure water in a spectrometer, T1 = 4.5 s as printed (two figures); from the printed inputs
T1_PW_P = float(dict(val.items)["s243-pw-T1"])
LN20_P = float(dict(val.items)["s243-p3-ln20"])
val.add("s243-p3-t95", sig(T1_PW_P * LN20_P, 2))                  # 13 s
# P4 gradient across a head
P4_W = 0.180
val.add("s243-p4-w", "0.180")
dB = GRAD * P4_W                                         # mT
val.add("s243-p4-dB", sig(dB, 3))                        # 1.80 mT
dnu = both("s243-p4-dnu", GAM2PI * dB, GAM2PI_P * float(sig(dB, 3)), 3)  # kHz 76.6 (MHz/T x mT)
both("s243-p4-ppm", dnu * 1e3 / (NU_L * 1e6) * 1e6, dnu * 1e3 / (NU_L_P * 1e6) * 1e6, 3)  # 600 ppm
# P5 contrast agent: rates add (gadoterate relaxivity in blood applied to tissue water, as in the box)
r_csf = 1000.0 / T1C                                                # s-1
RCSF = float(val.add("s243-p5-rcsf", sig(r_csf, 4)))                 # 0.2446 (T1 has four figures)
both("s243-p5-c", r_csf / R1GD, RCSF / R1GD, 3)                     # 0.0899 mmol/L
r_wm = 1000.0 / T1W
RWM = float(val.add("s243-p5-rwm", sig(r_wm, 4)))                    # 1.362 s-1
RT5 = both("s243-p5-rtot", r_wm + r_csf, RWM + RCSF, 4)              # 1.607 s-1
both("s243-p5-T1wm", 1000.0 / (r_wm + r_csf), 1000.0 / RT5, 3)      # 622 ms
both("s243-p5-pct", 100 * r_csf / r_wm, 100 * RCSF / RWM, 2)        # 18 percent
# P6 EPR at 94.0 GHz
P6_NU = 94.0
val.add("s243-p6-nu", "94.0")
B6 = H * P6_NU * 1e9 / (G_FREE * MU_B)
# three figures, as the 94.0 GHz input (numbers flag N3); h nu and g mu_B keep a guard figure
b6 = both("s243-p6-B", B6, H_P * 1e-34 * P6_NU * 1e9 / (G_P * MUB_P * 1e-24), 3)   # 3.35 T
HNU6 = add_sci("s243-p6-hnu", H_P * 1e-34 * P6_NU * 1e9, 4)                         # 6.228e-23 J
assert sig(HNU6 / GMUB, 3) == sig(B6, 3)
both("s243-p6-nuH", GAM2PI * B6, GAM2PI_P * b6, 3)                                  # 143 MHz
# P7 nitroxide made with 15N (I = 1/2, from the registry) and 13CH3 (one 13C and three 1H)
I_N = Fraction(DATA["nuclides"]["N-15"]["nmr_ground_state_iaea"]["value"]["I"])
assert I_N == Fraction(1, 2)
n_lines_N = int(2 * I_N + 1)
val.add("s243-p7-nN", str(n_lines_N))
patt_13 = sorted(INT + INT)
assert len(patt_13) == 8

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 resolving two lines 0.0200 ppm apart at 9.40 T
C1_B = 9.40
C1_D = 0.0200
val.add("s243-c1-B", "9.40")
val.add("s243-c1-dd", "0.0200")
nu0 = both("s243-c1-nu0", GAM2PI * C1_B, GAM2PI_P * C1_B, 4)        # 400.2 MHz, as in 24.1 (flag C3)
dnu1 = both("s243-c1-dnu", C1_D * GAM2PI * C1_B, C1_D * nu0, 3)    # 8.00 Hz
both("s243-c1-tmin", 1 / (C1_D * GAM2PI * C1_B), 1 / dnu1, 3)      # 0.125 s
both("s243-c1-T2", 1000 / (math.pi * C1_D * GAM2PI * C1_B), 1000 / (math.pi * dnu1), 3)  # 39.8 ms
# C2 the repetition time that maximizes the gray-white difference
a_w, a_g = 1 / T1W, 1 / T1G
tr_opt = math.log(a_w / a_g) / (a_w - a_g)
# TR = T1w T1g ln(T1g/T1w)/(T1g - T1w), printed with the logarithm to four figures (guard figure)
LNR = float(val.add("s243-c2-lnratio", sig(math.log(T1G / T1W), 4)))   # 0.4966
val.add("s243-c2-dT", str(T1G - T1W))                                # 472 ms
TRO = both("s243-c2-TR", tr_opt, T1W * T1G * LNR / (T1G - T1W), 3)   # 931 ms
assert abs(T1W * T1G * math.log(T1G / T1W) / (T1G - T1W) - tr_opt) < 1e-9
diff_opt = math.exp(-tr_opt / T1G) - math.exp(-tr_opt / T1W)
addv("s243-c2-diff", diff_opt, 3)                                  # 0.181
addv("s243-c2-diff500", sw - sg, 3)                                # 0.155 at 500 ms
addv("s243-c2-sw", 1 - math.exp(-tr_opt / T1W), 3)
addv("s243-c2-sg", 1 - math.exp(-tr_opt / T1G), 3)
# check the maximum numerically
trs = np.linspace(10, 4000, 40000)
dd = np.exp(-trs / T1G) - np.exp(-trs / T1W)
assert abs(trs[np.argmax(dd)] - tr_opt) < 1.0
# (C3, the ethyl-radical pattern, was cut by the chapter editor: it repeated 24.2's splitting
# challenge, chapter flag C15)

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

# Figure 2 -------------------------------------------------------------------------------
mask = t <= TSHOW + 1e-12
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 3.6))
fig.subplots_adjust(hspace=0.42)
axa.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
env = (AMP_W + AMP_F) * np.exp(-t[mask] / T2_FIG)
axa.plot(t[mask] * 1e3, fid[mask], color=GARNET, lw=0.8, ls="-")
axa.plot(t[mask] * 1e3, env, color=BLUE, lw=0.9, ls=(0, (5, 2)))
axa.text(13.0, 2.25, f"envelope, decay time {T2_FIG * 1e3:.1f} ms", color=BLUE, ha="left", va="bottom")
axa.set_xlim(0, TSHOW * 1e3)
axa.set_ylim(-2.9, 3.4)                   # deepest trough -2.59 clears the frame (build flag B2)
axa.set_yticks([-2, 0, 2])
axa.set_xlabel(r"Time after the pulse, $t$/ms")
axa.set_ylabel("Signal (arbitrary units)")
axa.text(0.985, 0.96, "(a)", transform=axa.transAxes, ha="right", va="top", fontweight="bold")

Fn = F / (AMP_W * T2_FIG / 2)             # water line height = 1
axb.plot(nu_axis, Fn * 2, color=GARNET, lw=1.3, ls="-")
axb.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axb.text(NU_W, 2.12, f"water\n{D_WAT_S} ppm, {sig(NU_W, 3)} Hz", ha="center", va="bottom", color=SLATE)
axb.text(NU_F, 1.12, f"fat (CH$_2$)\n{D_FAT_S} ppm, {sig(NU_F, 3)} Hz", ha="center", va="bottom", color=SLATE)
axb.set_xlim(0, 800)
axb.set_ylim(-0.25, 3.3)
axb.set_yticks([0, 1, 2])
# build flag B3: Arial draws the Greek nu exactly like a Latin v, in mathtext and as plain Unicode,
# so the quantity is named in words (quantity calculus, name/unit)
axb.set_xlabel("Frequency in the rotating frame/Hz")
axb.set_ylabel("Fourier transform (relative)")
axb.text(0.985, 0.96, "(b)", transform=axb.transAxes, ha="right", va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch24_03_fid." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch24_03_fid.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["panel", "t/ms or ν/Hz", "signal or transform (relative)"])
    for i in range(0, int(TSHOW / dt) + 1, 25):          # every 0.25 ms
        wtr.writerow(["(a) FID", f"{t[i] * 1e3:.2f}", f"{fid[i]:.4f}"])
    for i in range(0, len(nu_axis), 10):                 # every 5 Hz
        wtr.writerow(["(b) transform", f"{nu_axis[i]:.1f}", f"{2 * Fn[i]:.4f}"])

val.add("s243-fig2-alt", (
    "Graph of a computed free-induction decay of water and fat and its Fourier transform, "
    "which shows two separate lines."))
assert len(dict(val.items)["s243-fig2-alt"]) <= 150
val.add("s243-fig2-long", (
    f"Two computed panels, at {dict(val.items)['s243-B0']} T in a frame turning at the δ = 0 frequency. "
    "Panel (a) plots the signal against the time after the pulse, from 0 to "
    f"{int(TSHOW * 1e3)} ms. The solid curve oscillates rapidly and irregularly, because it is the sum "
    f"of two cosines, at {sig(NU_W, 3)} Hz for water and {sig(NU_F, 3)} Hz for fat with twice as much "
    "water as fat; a dashed envelope shows that the oscillation shrinks exponentially with a decay "
    f"time of {T2_FIG * 1e3:.1f} ms and has nearly vanished at the right edge. Panel (b) plots the "
    f"Fourier transform of the full {T_REC * 1e3:.0f} ms record against frequency in the rotating "
    "frame, from 0 to 800 Hz. It is flat except "
    f"for two narrow peaks: the water line at {sig(NU_W, 3)} Hz ({D_WAT_S} ppm) and the fat line, "
    f"half as tall, at {sig(NU_F, 3)} Hz ({D_FAT_S} ppm). Each peak is about "
    f"{sig(WIDTH_FIG, 3)} Hz wide at half height."))
assert len(dict(val.items)["s243-fig2-long"].split()) <= 150

# Figure 3 -------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.3))
dn = deriv / np.max(np.abs(deriv))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(xb, dn, color=GARNET, lw=1.3, ls="-")
for i, p in zip(INT, POS):
    ax.plot([p, p], [-1.32, -1.18], color=NAVY, lw=1.0)
    ax.text(p, -1.36, str(i), ha="center", va="top", color=NAVY)
ax.text(-2.45, -1.36, "intensity", ha="left", va="top", color=NAVY)
for k in range(3):
    xm = 0.5 * (POS[k] + POS[k + 1])
    ax.annotate("", xy=(POS[k + 1], 1.18), xytext=(POS[k], 1.18),
                arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
    ax.text(xm, 1.22, "a", ha="center", va="bottom", color=SLATE, style="italic")
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-1.75, 1.55)
ax.set_xticks([-2, -1, 0, 1, 2])
ax.set_xticklabels(["−2", "−1", "0", "1", "2"])
ax.set_yticks([])
ax.set_xlabel(r"Field from the center of the pattern, ($B$ − $B_\mathrm{c}$)/$a$")
ax.set_ylabel("First derivative of absorption")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch24_03_epr." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch24_03_epr.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["(B - Bc)/a", "first derivative of absorption (relative)"])
    for i in range(0, len(xb), 20):
        wtr.writerow([f"{xb[i]:.3f}", f"{dn[i]:.4f}"])

val.add("s243-fig3-alt", (
    "Graph of a computed EPR spectrum of the methyl radical: four derivative lines, equally spaced "
    "by a, with intensities 1:3:3:1."))
assert len(dict(val.items)["s243-fig3-alt"]) <= 150
val.add("s243-fig3-long", (
    "Computed first-derivative EPR spectrum. The horizontal axis is the field measured from the "
    "center of the pattern in units of the hyperfine coupling constant a, from −2.5 to 2.5; the "
    "vertical axis is the derivative of the absorption, in relative units. Four lines appear at "
    "−1.5, −0.5, 0.5, and 1.5, each drawn as an up-and-down swing that crosses zero at the line "
    "position. The outer two swings are small and the inner two are three times larger, and marks "
    "under the axis label the intensities 1, 3, 3, and 1. These intensities are the areas under the "
    "absorption lines; because all lines have the same width, the derivative swings scale in the "
    "same ratio. Arrows above the curve show that neighboring lines are separated by a."))
assert len(dict(val.items)["s243-fig3-long"].split()) <= 150

val.write()
print("ch24_03: %d values" % len(val.items))
