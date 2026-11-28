"""Section 10.2 Concentration as a function of time: every number, both figures and their data.

Writes compute/out/ch10_02.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch10_02_first.{pdf,svg,csv},
figures/ch10_02_orders.{pdf,svg,csv}.

Registry values used (registry/data.json):
  kinetics.amoxicillin_elimination.half_life      61.3 min, adults (FDA label)
  nuclides.C-14.half_life                         5700 a +/- 30 (registry flag N4: the Chapter 0 key,
                                                  not kinetics.C14_decay)
  kinetics.N2O5_dissociation.kinf_iupac           kinf_298 = 6.9e-2 s-1, high-pressure limit in N2
                                                  (flag N2: an exponential decay only with NO3 removed;
                                                  never the half-life of 2 N2O5 -> 4 NO2 + O2)
  kinetics.NO_O3.k_298_iupac                      1.8e-14 cm3 molecule-1 s-1 (the second-order example;
                                                  flag N3: NO2 dimerization is not used)
  kinetics.ethanol_elimination.*                  zero-order rates (adult, nontolerant, habitual) and the
                                                  switch to first order (1-3 mmol L-1, 4.6-13.8 mg dL-1)
  species.C2H5OH.molar_mass, constants.N_A, constants.k_B (R = k_B N_A), standards.p_standard

Chosen conditions (not registry data, stated as illustrative in the text): the carbon-14 fractions of
the charcoal, the linen and the bone samples; the mole fractions of NO and O3 in city air at night
(40 ppb each) and of O3 in Practice item 4 (30 ppb), at 298 K and 1 bar; the starting blood-alcohol
levels; the starting N2O5 concentration and the times of its computed data table; the dosing-interval
trough fraction; the low ethanol level of Challenge 3.

No concentration-time data are in the registry. Every curve and every "data" point here is computed
from a rate law and a registry rate constant, without noise, and the text says so.

Every worked step that prints its inputs computes its result from the printed (rounded) inputs.

Version 2 (PC-031, D24): the keys marked v2 in the comments carry unrounded intermediates and
print guard figures where the solution shows its steps.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

val = Values("ch10_02")
F = float
LN2 = math.log(2)
MINUS = "−"
KIN = DATA["kinetics"]
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def mant_exp(x, n):
    """x as (mantissa string with n significant figures, exponent) for a x 10^e."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), e


def fx(x, d):
    """x with d decimal places, rounded half up (through sig on the scaled value)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def add_sci(key, x, n):
    """Add key-m (mantissa) and key-e (exponent); return the printed value as a float."""
    m, e = mant_exp(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", str(e))
    return F(m) * 10 ** e


def um(s):
    """Unicode minus for literal text (alt text, long descriptions)."""
    return s.replace("-", MINUS)


def comma(n):
    """Integer with thousands commas, for text mode (prose)."""
    return "{:,}".format(int(n))


# ---------------------------------------------------------------------------------------
# Constants and chosen conditions printed in the text
# ---------------------------------------------------------------------------------------
R = gas_constant()
NA = const("N_A")
PSTD = DATA["standards"]["p_standard"]["value"]                     # Pa
s_T = val.add("s102-T", "298")                                      # IUPAC values are for "298 K"
s_p = val.add("s102-p", sig(PSTD / 1e5, 1))                         # 1 bar
val.add("s102-ln2", sig(LN2, 4))                                    # 0.6931
val.add("s102-ln10", sig(math.log(10), 4))                          # 2.303

# ---------------------------------------------------------------------------------------
# Amoxicillin: first-order elimination (lead, semi-log figure, Your turn, practice item)
# ---------------------------------------------------------------------------------------
AMX = KIN["amoxicillin_elimination"]["half_life"]
assert AMX["unit"] == "min"
s_amx_th = val.add("s102-amx-th", sig(AMX["value"], 3))             # 61.3 min
s_amx_k = val.add("s102-amx-k", sig(LN2 / F(s_amx_th), 3))         # 0.0113 min-1
s_amx_kh = val.add("s102-amx-kh", sig(F(s_amx_k) * 60, 3))         # 0.678 h-1
s_amx_thh = val.add("s102-amx-thh", sig(F(s_amx_th) / 60, 3))      # 1.02 h
# twice and three times the printed half-life in hours, for the figure's marks
val.add("s102-amx-th2h", fx(2 * F(s_amx_thh), 2))                  # 2.04 h
val.add("s102-amx-th3h", fx(3 * F(s_amx_thh), 2))                  # 3.06 h
# short-time limit: after 10 min the exponential against the straight line 1 - kt
s_amx_ts = val.add("s102-amx-ts", "10")                            # min, chosen
s_amx_kt = val.add("s102-amx-kt", sig(F(s_amx_k) * F(s_amx_ts), 3))  # 0.113
val.add("s102-amx-lin", fx(1 - F(s_amx_kt), 3))                    # 0.887
val.add("s102-amx-exp", fx(math.exp(-F(s_amx_kt)), 3))             # 0.893
# one decade on a base-10 axis: ln 10/ln 2 half-lives = ln 10/k
s_dec_n = val.add("s102-dec-n", sig(math.log(10) / LN2, 3))        # 3.32 half-lives
s_dec_min = val.add("s102-dec-min", sig(F(s_dec_n) * F(s_amx_th), 3))  # 204 min
val.add("s102-dec-h", sig(F(s_dec_min) / 60, 3))                   # 3.40 h
# Your turn: the next dose 8 h later
s_yt_h = val.add("s102-yt-h", "8")
s_yt_n = val.add("s102-yt-n", sig(F(s_yt_h) * 60 / F(s_amx_th), 3))   # 7.83 half-lives
yt_f = 0.5 ** F(s_yt_n)
add_sci("s102-yt-f", yt_f, 3)                                       # 4.39e-3
val.add("s102-yt-pct", sig(100 * yt_f, 3))                          # 0.439 %
val.add("s102-yt-fold", sig(1 / F(sig(yt_f, 3)), 2))                # falls about 230-fold
assert abs(yt_f - 4.39e-3) < 0.01e-3                                # registry derive

# ---------------------------------------------------------------------------------------
# N2O5 -> NO2 + NO3, high-pressure limit at 298 K, NO3 removed (flag N2)
# ---------------------------------------------------------------------------------------
N5 = KIN["N2O5_dissociation"]["kinf_iupac"]["value"]
k_n5 = N5["kinf_298"]
k_n5_expr = N5["C"] * (298 / 300) ** N5["n"] * math.exp(-N5["E_over_R"] / 298)
assert abs(k_n5_expr / k_n5 - 1) < 0.01
s_n5_k = add_sci("s102-n5-k", k_n5, 2)                              # 6.9e-2 s-1
s_n5_th = val.add("s102-n5-th", sig(LN2 / s_n5_k, 2))               # 10 s
# Practice item: 90 percent dissociated, t = ln 10/k
s_p3_pct = val.add("s102-p3-pct", "90")
val.add("s102-p3-rem", "10")
s_p3_t = val.add("s102-p3-t", sig(F(sig(math.log(10), 4)) / s_n5_k, 2))   # 33 s
val.add("s102-p3-n", sig(F(s_p3_t) / F(s_n5_th), 2))                # 3.3 half-lives

# ---------------------------------------------------------------------------------------
# Radiocarbon: Worked example (charcoal), practice item (linen, a span of years), challenge
# ---------------------------------------------------------------------------------------
C14 = DATA["nuclides"]["C-14"]["half_life"]
assert C14["unit"] == "a"
s_c_th = val.add("s102-c-th", sig(C14["value"], 4))                  # 5700 a
val.add("s102-c-thu", "30")                                          # standard uncertainty, a
assert "30" in C14["uncertainty"]
kc = add_sci("s102-c-k", LN2 / F(s_c_th), 4)                         # 1.216e-4 a-1
val.add("s102-c-ten", str(int(10 * F(s_c_th))))                      # ten half-lives, 57000 a
assert 0.5 ** 10 < 1e-3                                              # "below one thousandth"
# Worked example: charcoal holding a chosen fraction 0.350 of the carbon-14 of living wood
s_we_f = val.add("s102-we-f", "0.350")
s_we_ln = val.add("s102-we-ln", sig(math.log(1 / F(s_we_f)), 4))    # 1.050
we_t = F(s_we_ln) / kc
s_we_t = val.add("s102-we-t", sig(we_t, 3))                          # 8630 a
val.add("s102-we-pct", sig(100 * F(s_we_f), 3))                      # 35.0 %
val.add("s102-we-n", sig(F(s_we_t) / F(s_c_th), 3))                  # 1.51 half-lives
# Practice item: fraction left after 2000 years; age of linen holding 0.780
s_p1_t = val.add("s102-p1-t", "2000")
s_p1_kt = val.add("s102-p1-kt", sig(kc * F(s_p1_t), 4))              # 0.2432
s_p1_f = val.add("s102-p1-f", sig(math.exp(-F(s_p1_kt)), 3))         # 0.784
s_p1_lf = val.add("s102-p1-lf", "0.780")
s_p1_ln = val.add("s102-p1-ln", sig(math.log(1 / F(s_p1_lf)), 4))    # 0.2485
val.add("s102-p1-age", sig(F(s_p1_ln) / kc, 3))                      # 2040 a
# Challenge: age near 10,000 years with the two ends of the half-life range
s_c2_f = val.add("s102-c2-f", "0.300")
s_c2_ln = val.add("s102-c2-ln", sig(math.log(1 / F(s_c2_f)), 4))     # 1.204
th_lo = C14["value"] - 30
th_hi = C14["value"] + 30
s_c2_thlo = val.add("s102-c2-thlo", sig(th_lo, 4))                   # 5670
s_c2_thhi = val.add("s102-c2-thhi", sig(th_hi, 4))                   # 5730
# (a) the age to the three figures the fraction 0.300 supports (numbers N2), from the printed
# ln(1/0.300) and ln 2
s_c2_tmid = val.add("s102-c2-tmid", sig(F(s_c_th) * F(s_c2_ln) / F(sig(LN2, 4)), 3))   # 9900 a
# (b) the age is proportional to the half-life, so the +/- 30 a moves it by the same relative
# amount, 30/5700; one value for the shift (both ends give 52 a), and the ages carried to four
# figures only to show it, from unrounded logarithms
ages = {}
for tag, th in (("mid", F(s_c_th)), ("lo", F(s_c2_thlo)), ("hi", F(s_c2_thhi))):
    ages[tag] = th * math.log(1 / F(s_c2_f)) / LN2
    val.add("s102-c2-a" + tag, sig(ages[tag], 4))                    # 9901, 9849, 9953 a
assert sig(ages["mid"] - ages["lo"], 2) == sig(ages["hi"] - ages["mid"], 2)
val.add("s102-c2-shift", sig(ages["hi"] - ages["mid"], 2))           # 52 a either way
val.add("s102-c2-rel", sig(100 * 30 / C14["value"], 2))              # 0.53 % of the half-life

# ---------------------------------------------------------------------------------------
# NO + O3 -> NO2 + O2: second order, A + B with equal starting concentrations
# ---------------------------------------------------------------------------------------
K_NO_O3 = KIN["NO_O3"]["k_298_iupac"]["value"]                       # cm3 molecule-1 s-1
s_no_kmol = add_sci("s102-no-kmc", K_NO_O3, 2)                       # 1.8e-14 (molecule units)
k_no = add_sci("s102-no-k", s_no_kmol * NA / 1000, 2)                # 1.1e7 L mol-1 s-1
s_xppb = val.add("s102-no-ppb", "40")                                # chosen, ppb each
x_no = F(s_xppb) * 1e-9
c_air = PSTD / (R * 298) / 1000                                      # mol L-1 of air at 298 K, 1 bar
s_cair = val.add("s102-no-cair", sig(c_air, 3))                      # 0.0404 mol L-1
c0 = add_sci("s102-no-c0", x_no * F(s_cair), 2)                      # 1.6e-9 mol L-1
add_sci("s102-no-x", x_no, 2)                                        # 4.0e-8 mole fraction
s_no_th = val.add("s102-no-th", sig(1 / (k_no * c0), 2))             # 57 s
val.add("s102-no-th2", sig(2 * F(s_no_th), 3))                       # 114 s
val.add("s102-no-th3", sig(4 * F(s_no_th), 3))                       # 228 s
val.add("s102-no-thsum", sig(7 * F(s_no_th), 3))                     # 399 s to fall to 1/8
# Practice item: NO in a large excess of O3 at 30 ppb, pseudo-first-order
s_p4_ppb = val.add("s102-p4-ppb", "30")
x_p4 = add_sci("s102-p4-x", F(s_p4_ppb) * 1e-9, 2)                   # mole fraction 3.0e-8
# v2 (PC-031, D24): the solution's intermediates printed with one guard figure, so that the
# printed steps reproduce the half-life computed at full precision below
c_o3 = add_sci("s102-p4-c", x_p4 * F(s_cair), 3)                     # 1.21e-9 mol L-1 (v1: 1.2e-9)
kobs = add_sci("s102-p4-kobs", k_no * x_p4 * F(s_cair), 3)           # 1.33e-2 s-1 (v1: 1.3e-2)
add_sci("s102-p4-kobs2", k_no * x_p4 * F(s_cair), 2)                 # 1.3e-2 s-1, the asked k_obs (numbers N1)
# v2 (PC-031, D24): the half-life from the prompt's inputs (30 ppb, 0.0404 mol L-1, k) with the
# intermediates [O3] and k_obs carried at full precision, not from their printed two figures
kobs_full = k_no * F(s_p4_ppb) * 1e-9 * F(s_cair)
val.add("s102-p4-th", sig(LN2 / kobs_full, 2))                       # 52 s (v1: 53 s)

# Figure 2 data: [O3] from the integrated law, every 30 s to 300 s (registry k, unrounded c0)
k_fig = K_NO_O3 * NA / 1000
c0_fig = x_no * c_air
t_fig = np.arange(0, 301, 30.0)
c_fig = c0_fig / (1 + k_fig * c0_fig * t_fig)                         # mol L-1
cn = c_fig * 1e9                                                     # nmol L-1
val.add("s102-f2-dt", "30")
val.add("s102-f2-tmax", "300")
# Over 300 s the ozone falls by the factor 1 + k[O3]0 t (Eq. ab); for second order the successive
# half-lives double, so the number of halvings is log2 of that factor, not t divided by the first
# half-life (science S1, numbers N1).
s_f2_fold = val.add("s102-f2-fold", sig(1 + 300 * k_fig * c0_fig, 2))   # 6.3-fold
s_f2_n = val.add("s102-f2-n", sig(math.log2(F(s_f2_fold)), 2))       # 2.6 successive half-lives


def max_dev_ln(t, c):
    """Largest departure, in percent of the concentration, from the best straight line of ln c."""
    p = np.polyfit(t, np.log(c), 1)
    return 100 * np.max(np.abs(np.exp(np.log(c) - np.polyval(p, t)) - 1))


t_short = np.arange(0, 61, 10.0)
c_short = c0_fig / (1 + k_fig * c0_fig * t_short)
dev_short = max_dev_ln(t_short, c_short)
dev_long = max_dev_ln(t_fig, c_fig)
val.add("s102-f2-short", "60")                                       # s, about one half-life
val.add("s102-f2-devs", sig(dev_short, 2))                           # 3.9 % (first minute)
val.add("s102-f2-devl", sig(dev_long, 2))                            # 35 % (five half-lives)
# slope of the straight plot is k (A + B, equal concentrations) in L nmol-1 s-1
slope_inv = np.polyfit(t_fig, 1 / cn, 1)[0]
assert abs(slope_inv / (k_fig * 1e-9) - 1) < 1e-9
# reading the slope of panel (c) from its first and last points, as printed
s_f2_i0 = val.add("s102-f2-inv0", fx(1 / cn[0], 2))                  # L nmol-1
s_f2_i1 = val.add("s102-f2-inv1", fx(1 / cn[-1], 2))
s_f2_sl = val.add("s102-f2-slope", sig((F(s_f2_i1) - F(s_f2_i0)) / 300, 3))   # L nmol-1 s-1
add_sci("s102-f2-kmol", F(s_f2_sl) * 1e9, 3)                          # L mol-1 s-1
# fraction of the amoxicillin present that is removed in one minute
val.add("s102-amx-pmin", sig(100 * (1 - math.exp(-F(s_amx_k))), 2))  # 1.1 %
# rate constant read from the base-10 axis: ln 10 over the time per decade
val.add("s102-dec-k", sig(F(sig(math.log(10), 4)) / F(s_dec_min), 3))   # 0.0113 min-1

# ---------------------------------------------------------------------------------------
# Ethanol: zero-order elimination (zero-order text, In practice, practice item, challenge)
# ---------------------------------------------------------------------------------------
ETH = KIN["ethanol_elimination"]
M_ETOH = species("C2H5OH", "molar_mass")                             # g mol-1
s_M = val.add("s102-eth-M", sig(M_ETOH, 4))                          # 46.07
s_r = val.add("s102-eth-r", sig(ETH["zero_order_rate_adult"]["value"], 2))   # 20 mg dL-1 h-1
val.add("s102-eth-rgl", sig(F(s_r) / 100, 2))                        # 0.20 g L-1 h-1
add_sci("s102-eth-rmol", F(s_r) / 100 / F(s_M), 2)                   # 4.3e-3 mol L-1 h-1
lo_nt, hi_nt = ETH["zero_order_rate_nontolerant"]["value"]
s_rnt_lo = val.add("s102-eth-ntlo", str(lo_nt))                      # 10
s_rnt_hi = val.add("s102-eth-nthi", str(hi_nt))                      # 25
s_rhab = val.add("s102-eth-hab", str(ETH["zero_order_rate_habitual"]["value"]))   # 30
val.add("s102-eth-fold", sig(F(s_rhab) / F(s_rnt_lo), 1))            # time to clear differs 3-fold
SW = ETH["first_order_switch_concentration"]["value"]
val.add("s102-eth-swlo", str(SW["mM"][0]))                           # 1 mmol L-1
val.add("s102-eth-swhi", str(SW["mM"][1]))                           # 3 mmol L-1
s_sw_mglo = val.add("s102-eth-swmglo", str(SW["mg_per_dL"][0]))      # 4.6 mg dL-1
s_sw_mghi = val.add("s102-eth-swmghi", str(SW["mg_per_dL"][1]))      # 13.8 mg dL-1
assert abs(SW["mM"][1] * M_ETOH / 10 - SW["mg_per_dL"][1]) < 0.05
# In practice: a chosen starting level of 120 mg dL-1
s_e0 = val.add("s102-eth-c0", "120")
val.add("s102-eth-c0gl", sig(F(s_e0) / 100, 3))                      # 1.20 g L-1
val.add("s102-eth-c0mm", sig(F(s_e0) / 100 / F(s_M) * 1000, 2))      # 26 mmol L-1
val.add("s102-eth-thi", sig((F(s_e0) - F(s_sw_mghi)) / F(s_r), 2))   # 5.3 h to 13.8
val.add("s102-eth-tlo", sig((F(s_e0) - F(s_sw_mglo)) / F(s_r), 2))   # 5.8 h to 4.6
# successive "half-lives" at zero order: [A]0/(2k), then half of it, then a quarter
s_z1 = val.add("s102-eth-h1", sig(F(s_e0) / (2 * F(s_r)), 2))        # 3.0 h
val.add("s102-eth-h2", sig(F(s_z1) / 2, 2))                          # 1.5 h
val.add("s102-eth-h3", sig(F(s_z1) / 4, 2))                          # 0.75 h
val.add("s102-eth-h1c", sig(F(s_e0) / 2, 2))                         # 60 mg dL-1
val.add("s102-eth-h2c", sig(F(s_e0) / 4, 2))                         # 30
val.add("s102-eth-h3c", sig(F(s_e0) / 8, 2))                         # 15
val.add("s102-eth-tzero", sig(F(s_e0) / F(s_r), 2))                  # 6.0 h if it stayed zero order
# Practice item: from 80 mg dL-1 to 13.8 at 10, 20 and 30 mg dL-1 h-1
s_p5_c0 = val.add("s102-p5-c0", "80")
for tag, r in (("a", F(s_rnt_lo)), ("b", F(s_r)), ("c", F(s_rhab))):
    val.add("s102-p5-t" + tag, sig((F(s_p5_c0) - F(s_sw_mghi)) / r, 2))
val.add("s102-p5-dc", sig(F(s_p5_c0) - F(s_sw_mghi), 3))             # 66.2 mg dL-1
# Challenge: 150 mg dL-1, zero order to 13.8, then first order with a continuous rate, to 1.0
s_c3_c0 = val.add("s102-c3-c0", "150")
s_c3_end = val.add("s102-c3-end", "1.0")
# times to the two figures of the rate, as in P10.5 and the In practice box (numbers N3); k is
# carried with one guard figure (1.45) and also printed to two (1.4)
s_c3_t1 = val.add("s102-c3-t1", sig((F(s_c3_c0) - F(s_sw_mghi)) / F(s_r), 2))   # 6.8 h
s_c3_k = val.add("s102-c3-k", sig(F(s_r) / F(s_sw_mghi), 3))         # 1.45 h-1, carried
val.add("s102-c3-k2", sig(F(s_r) / F(s_sw_mghi), 2))                 # 1.4 h-1, answer
s_c3_ln = val.add("s102-c3-ln", sig(math.log(F(s_sw_mghi) / F(s_c3_end)), 3))   # 2.62
s_c3_t2 = val.add("s102-c3-t2", sig(F(s_c3_ln) / F(s_c3_k), 2))      # 1.8 h
s_c3_tot = val.add("s102-c3-tot", fx(F(s_c3_t1) + F(s_c3_t2), 1))   # 8.6 h
val.add("s102-c3-th", sig(F(sig(LN2, 4)) / F(s_c3_k), 2))            # 0.48 h, first-order half-life
s_c3_dz = val.add("s102-c3-dz", fx(F(s_c3_c0) - F(s_c3_end), 1))    # 149.0 mg dL-1
s_c3_zero = val.add("s102-c3-zero", sig(F(s_c3_dz) / F(s_r), 2))     # 7.5 h, zero order throughout
val.add("s102-c3-dc", fx(F(s_c3_c0) - F(s_sw_mghi), 1))             # 136.2 mg dL-1
# v2 (PC-031, D24): the difference of the two unrounded times (8.62 h - 7.45 h), not of the
# printed 8.6 h and 7.5 h
c3_tot_full = ((F(s_c3_c0) - F(s_sw_mghi)) / F(s_r)
               + math.log(F(s_sw_mghi) / F(s_c3_end)) / (F(s_r) / F(s_sw_mghi)))
val.add("s102-c3-extra", fx(c3_tot_full - F(s_c3_dz) / F(s_r), 1))   # 1.2 h longer (v1: 1.1 h)

# ---------------------------------------------------------------------------------------
# Practice items: amoxicillin to 10 percent; dosing interval for a trough of 20 percent
# ---------------------------------------------------------------------------------------
s_p2_f = val.add("s102-p2-pct", "10")
s_p2_rem = val.add("s102-p2-rem", sig(100 / F(s_p2_f), 2))           # 1/10 of the dose: e^-kt = 1/10
s_p2_ln = val.add("s102-p2-ln", sig(math.log(F(s_p2_rem)), 4))       # 2.303
s_p2_t = val.add("s102-p2-t", sig(F(s_p2_ln) / F(s_amx_k), 3))       # 204 min
val.add("s102-p2-th", sig(F(s_p2_t) / 60, 3))                        # 3.40 h
s_p2_tr = val.add("s102-p2-tr", "20")                                # trough, percent of the peak
s_p2_ln5 = val.add("s102-p2-ln5", sig(math.log(100 / F(s_p2_tr)), 4))   # 1.609
s_p2_ti = val.add("s102-p2-ti", sig(F(s_p2_ln5) / F(s_amx_k), 3))    # 142 min
val.add("s102-p2-tih", sig(F(s_p2_ti) / 60, 3))                      # 2.37 h

# Practice item: a computed data table for N2O5 dissociation (NO3 removed), which plot is straight
s_p6_c0 = add_sci("s102-p6-c0", 2.00e-4, 3)                          # mol L-1, chosen
P6_T = [0, 5, 10, 15, 20]
p6_rows = []
for i, t in enumerate(P6_T):
    c = s_p6_c0 * math.exp(-k_n5 * t)                                # registry k, as the "data"
    s = sig(c / 1e-4, 3)                                             # in units of 10^-4 mol L-1
    val.add("s102-p6-t%d" % i, str(t))
    val.add("s102-p6-c%d" % i, s)
    cp = F(s)
    lnc = math.log(cp)                                               # ln(c/(10^-4 mol L-1))
    inv = 1 / cp                                                     # 10^4 L mol-1
    val.add("s102-p6-ln%d" % i, fx(lnc, 3))
    val.add("s102-p6-inv%d" % i, sig(inv, 3))
    p6_rows.append((t, cp, F(fx(lnc, 3)), F(sig(inv, 3))))
# slope of ln c against t from the first and last printed points
p6_slope = (p6_rows[-1][2] - p6_rows[0][2]) / (P6_T[-1] - P6_T[0])
s_p6_k = add_sci("s102-p6-k", -p6_slope, 2)                           # 6.9e-2 s-1
val.add("s102-p6-dln", fx(p6_rows[-1][2] - p6_rows[0][2], 3).replace("-", ""))   # magnitude
# the steps between neighbors: ln steps equal, 1/c steps grow, c steps shrink
V0 = dict(val.items)


def diff(a_key, b_key):
    """|a - b| from two printed values, with the decimal places of the less precise one."""
    a, b = V0[a_key], V0[b_key]
    d = min(len(a.split(".")[1]) if "." in a else 0, len(b.split(".")[1]) if "." in b else 0)
    return fx(abs(F(a) - F(b)), d)


for i in range(1, 5):                                                # the four ln steps (magnitudes)
    val.add("s102-p6-s%d" % i, diff("s102-p6-ln%d" % i, "s102-p6-ln%d" % (i - 1)))
val.add("s102-p6-d1", diff("s102-p6-inv1", "s102-p6-inv0"))
val.add("s102-p6-d4", diff("s102-p6-inv4", "s102-p6-inv3"))
val.add("s102-p6-cd1", diff("s102-p6-c0", "s102-p6-c1"))
val.add("s102-p6-cd4", diff("s102-p6-c3", "s102-p6-c4"))

# Challenge 1: NO + O3 with unequal starting concentrations, 4.0 ppb NO in 40 ppb O3 (10 to 1)
s_c1_no = val.add("s102-c1-no", "4.0")                               # ppb NO
s_c1_o3 = val.add("s102-c1-o3", "40")                                # ppb O3
# With r = [A]0/[B]0 (A = NO, B = O3), NO is half gone when [B]/[B]0 = 1 - r/2, so the exact law
# ln([B][A]0/([A][B]0)) = ([B]0 - [A]0) k t gives t = ln(2 - r)/[(1 - r) k [B]0], against the
# pseudo-first-order ln 2/(k[B]0): the ratio ln(2 - r)/[(1 - r) ln 2] depends on r alone.
s_c1_r = val.add("s102-c1-r", sig(F(s_c1_no) / F(s_c1_o3), 2))       # 0.10
s_c1_bf = val.add("s102-c1-bf", fx(1 - F(s_c1_r) / 2, 2))            # [B]/[B]0 = 0.95
s_c1_two = val.add("s102-c1-two", fx(2 * F(s_c1_bf), 2))              # 1.90
s_c1_one = val.add("s102-c1-one", fx(1 - F(s_c1_r), 2))              # 0.90
s_c1_lnr = val.add("s102-c1-lnr", sig(math.log(F(s_c1_two)), 4))    # 0.6419
s_c1_den = val.add("s102-c1-den", sig(F(s_c1_one) * F(sig(LN2, 4)), 4))   # 0.6238
s_c1_fac = val.add("s102-c1-fac", sig(F(s_c1_lnr) / F(s_c1_den), 3))      # 1.03
val.add("s102-c1-facpct", sig(100 * (F(s_c1_fac) - 1), 1))           # 3 percent
# numbers: k_obs = k[O3]0 with the 40 ppb of the text, and the two half-lives of NO
kobs_c1 = add_sci("s102-c1-kobs", k_no * c0, 3)                      # 1.76e-2 s-1 (v1: 1.8e-2), guard figure
# v2 (PC-031, D24): both times from the prompt's k and [O3]0 with guard digits carried, not from
# the printed k_obs, ratio and approximate time (39.38 s and 40.52 s)
tp_full = LN2 / (k_no * c0)
fac_full = math.log(2 - F(s_c1_r)) / ((1 - F(s_c1_r)) * LN2)
# both times printed with one guard figure, so that they reproduce the 3 percent (numbers N2)
s_c1_tp = val.add("s102-c1-tp", sig(tp_full, 3))                     # 39.4 s (v1: 39 s)
val.add("s102-c1-t", sig(fac_full * tp_full, 3))                     # 40.5 s (v1: 40 s)
val.add("s102-c1-o3pct", sig(100 * F(s_c1_r) / 2, 1))                # 5 percent of O3 used

# ---------------------------------------------------------------------------------------
# Figure 1: fraction of an amoxicillin dose remaining, linear and semi-log axes
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
k_h = LN2 / (AMX["value"] / 60)                                      # h-1, registry half-life
th_h = AMX["value"] / 60
tt = np.linspace(0, F(s_yt_h), 321)                                  # up to the next dose
ff = np.exp(-k_h * tt)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(3.25, 3.9), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1], "hspace": 0.12})
ax.plot(tt, ff, color=GARNET, lw=1.4, zorder=3)
for n in (1, 2, 3):
    x, y = n * th_h, 0.5 ** n
    ax.plot([x, x], [0, y], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
    ax.plot([0, x], [y, y], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
    ax.plot([x], [y], "o", ms=3.4, color=GARNET, zorder=4)
ax.text(1 * th_h + 0.12, 0.5 + 0.03, "one half-life", fontsize=7.5, va="bottom", ha="left")
ax.text(2 * th_h + 0.12, 0.25 + 0.03, "two", fontsize=7.5, va="bottom", ha="left")
ax.text(3 * th_h + 0.12, 0.125 + 0.03, "three", fontsize=7.5, va="bottom", ha="left")
# headroom above the start of the curve, so the panel label sits in the upper left (build B2)
ax.set_ylim(0, 1.22)
ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_ylabel("Fraction remaining")
ax.text(0.03, 0.97, "(a)", transform=ax.transAxes, fontsize=8, fontweight="bold", va="top",
        ha="left")
t_next = F(s_yt_h)                                                   # the next dose, from the key
bx.semilogy(tt, ff, color=GARNET, lw=1.4, zorder=3)
for n in (1, 2, 3):
    bx.plot([n * th_h], [0.5 ** n], "o", ms=3.4, color=GARNET, zorder=4)
bx.plot([t_next], [math.exp(-k_h * t_next)], "o", ms=3.4, color=GARNET, zorder=4)
# label below the decay line, clear of it (build B1)
bx.annotate("next dose, %s h" % s_yt_h, xy=(t_next, math.exp(-k_h * t_next)),
            xytext=(t_next - 2.3, 0.0022), fontsize=7.5, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=2, shrinkB=3))
bx.set_ylim(1e-3, 5)
bx.yaxis.set_major_locator(FixedLocator([1e-3, 1e-2, 1e-1, 1]))
bx.set_yticklabels(["0.001", "0.01", "0.1", "1"])
bx.yaxis.set_minor_locator(NullLocator())
bx.set_xlim(0, t_next + 0.3)
bx.set_xticks(range(0, int(t_next) + 1))
bx.set_xlabel("Time, $t$/h")
bx.set_ylabel("Fraction remaining\n(logarithmic axis)")
bx.text(0.03, 0.97, "(b)", transform=bx.transAxes, fontsize=8, fontweight="bold", va="top",
        ha="left")
fig.align_ylabels((ax, bx))                                          # build B4
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_02_first." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_02_first.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/h", "Fraction of the dose remaining", "log10 of the fraction remaining"])
    for t in np.arange(0, t_next + 0.01, 0.5):
        f = math.exp(-k_h * t)
        w.writerow([fx(t, 1), sig(f, 3), fx(math.log10(f), 3)])
f8 = math.exp(-k_h * t_next)
val.add("s102-f1-alt", (
    "Two graphs of the fraction of an amoxicillin dose remaining against time: an exponential "
    "curve on linear axes, a straight line on a logarithmic axis."))
assert len(val.items[-1][1]) <= 150
val.add("s102-f1-long", (
    f"Two panels share the horizontal axis, time from 0 to {s_yt_h} hours; the model treats the "
    f"dose as absorbed at once, at time zero. Panel a: the vertical axis is "
    f"the fraction of the dose remaining, from 0 to 1, on a linear scale. The curve starts at 1 and "
    f"falls ever more slowly toward zero. Dotted lines mark the end of the first three half-lives, at "
    f"{s_amx_thh}, {dict(val.items)['s102-amx-th2h']}, and {dict(val.items)['s102-amx-th3h']} "
    f"hours, where the fraction is 0.5, 0.25, and 0.125. Panel b: the vertical axis is logarithmic, "
    f"from 0.001 to 1, with one tick per factor of ten. The same decay is a straight line falling "
    f"from 1 at time zero to {sig(f8, 3)} at {s_yt_h} hours, the time of the next dose; every factor "
    f"of ten takes the same {dict(val.items)['s102-dec-h']} hours."))

# ---------------------------------------------------------------------------------------
# Figure 2: one computed NO + O3 data set on the three kinds of axes
# ---------------------------------------------------------------------------------------
# one column wide (the print style sets every figure image to the column width): the two curved
# plots side by side, the straight one full width below, so that the figure is less tall in the
# HTML edition (build B3); panel labels in the upper left, with headroom above the first points
# (build B2)
fig = plt.figure(figsize=(3.25, 3.75))
gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.62)
axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])]
panels = [
    (cn, "Ozone,\n[O$_3$]/(nmol L$^{-1}$)", "(a)", (0, 2.4), [0, 0.5, 1.0, 1.5, 2.0]),
    (np.log(cn), "Logarithm,\nln([O$_3$]/(nmol L$^{-1}$))", "(b)", (-1.6, 1.4), [-1, 0, 1]),
    (1 / cn, "Reciprocal,\n(nmol L$^{-1}$)/[O$_3$]", "(c)", (0, 4.4), [0, 1, 2, 3, 4]),
]
for a, (y, lab, tag, ylim, yt) in zip(axs, panels):
    a.plot([t_fig[0], t_fig[-1]], [y[0], y[-1]], color=BLUE, lw=0.9, ls=(0, (5, 2)), zorder=2)
    a.plot(t_fig, y, "o", ms=3.2 if tag != "(c)" else 3.6, color=GARNET, mew=0, zorder=3)
    a.set_ylabel(lab)
    a.set_xlim(-12, 312)
    a.set_xticks([0, 100, 200, 300] if tag != "(c)" else [0, 50, 100, 150, 200, 250, 300])
    a.set_ylim(*ylim)
    a.set_yticks(yt)
    a.set_xlabel("Time, $t$/s")
    a.text(0.05, 0.96, tag, transform=a.transAxes, fontsize=8, fontweight="bold", va="top",
           ha="left")
fig.align_ylabels([axs[0], axs[2]])
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_02_orders." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_02_orders.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/s", "[O3]/(nmol L-1)", "ln([O3]/(nmol L-1))", "1/[O3] in L nmol-1"])
    for t, c in zip(t_fig, cn):
        w.writerow([fx(t, 0), fx(c, 3), fx(math.log(c), 3), fx(1 / c, 3)])
val.add("s102-f2-alt", (
    "Three graphs of one computed ozone decay: concentration and its logarithm curve against time, "
    "while the reciprocal concentration is a straight line."))
assert len(val.items[-1][1]) <= 150
val.add("s102-f2-long", (
    f"Three panels, a and b side by side above c, each with time from 0 to 300 seconds on the "
    f"horizontal axis and points every 30 "
    f"seconds. Each panel also has a dashed straight line from the first point to the last. Panel a: "
    f"ozone concentration in nanomoles per liter falls from {fx(cn[0], 2)} to {fx(cn[-1], 2)}; the "
    f"points sag well below the dashed line in the middle. Panel b: the natural logarithm of the "
    f"concentration falls from {um(fx(math.log(cn[0]), 2))} to {um(fx(math.log(cn[-1]), 2))}; the "
    f"points still sag below the line. Panel c: the reciprocal concentration, in liters per "
    f"nanomole, rises from {fx(1 / cn[0], 2)} to {fx(1 / cn[-1], 2)}, and every point lies on the "
    f"dashed line, as second order requires."))

# ---------------------------------------------------------------------------------------
# Checks and output
# ---------------------------------------------------------------------------------------
for key, text in val.items:
    if key.endswith("-alt") or key.endswith("-long"):
        assert not any(c in text for c in "%#&_^\\{}~$"), key
        continue
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), "duplicate key"
val.write()

V = dict(val.items)
print("amx k %s min-1, %s h-1; decade %s min; YT n %s f %se%s" % (
    V["s102-amx-k"], V["s102-amx-kh"], V["s102-dec-min"], V["s102-yt-n"], V["s102-yt-f-m"],
    V["s102-yt-f-e"]))
print("N2O5 k %se%s, t1/2 %s s (expr %.4g)" % (V["s102-n5-k-m"], V["s102-n5-k-e"], V["s102-n5-th"],
                                              k_n5_expr))
print("C14 k %se%s; WE t %s (n %s); P1 f %s age %s; C2 %s %s %s" % (
    V["s102-c-k-m"], V["s102-c-k-e"], V["s102-we-t"], V["s102-we-n"], V["s102-p1-f"],
    V["s102-p1-age"], V["s102-c2-alo"], V["s102-c2-tmid"], V["s102-c2-ahi"]))
print("NO+O3 k %se%s; c0 %se%s; t1/2 %s; P4 kobs %se%s th %s; C1 t %s tp %s fac %s" % (
    V["s102-no-k-m"], V["s102-no-k-e"], V["s102-no-c0-m"], V["s102-no-c0-e"], V["s102-no-th"],
    V["s102-p4-kobs-m"], V["s102-p4-kobs-e"], V["s102-p4-th"], V["s102-c1-t"], V["s102-c1-tp"],
    V["s102-c1-fac"]))
print("fig2 n %s dev short %s long %s" % (s_f2_n, V["s102-f2-devs"], V["s102-f2-devl"]))
for k_, v in val.items:
    print("  ", k_, "=", v[:80])
