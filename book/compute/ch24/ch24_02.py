"""Section 24.2 Chemical shifts and spin-spin coupling: every number, Table 1, Figures 1 and 2, the
Quick example, the Worked example, the In practice box, the Practice items, the Challenges and their
solutions.

Writes compute/out/ch24_02.tex (\\opchemsetval lines, keys s242-...) and
figures/ch24_02_ethanol.{pdf,svg,csv}, figures/ch24_02_coal.{pdf,svg,csv}.

Registry values used (registry/data.json, all read here, none typed):
  species.C2H5OH.h1_nmr_fulmer      ethanol 1H shifts (CDCl3, (CD3)2SO, D2O), J_HH, footnote J(CH2-OH)
  species.C4H8O2.h1_nmr_fulmer      ethyl acetate 1H shifts (CDCl3)
  species.C3H7NO.h1_nmr_fulmer      DMF 1H shifts (CDCl3)
  materials.nmr_typical_1H_shifts.cdcl3_fulmer   shifts of named compounds in CDCl3 (Table 1)
  species.C12H17NO.amide_rotation_eyring_krishnan  m-DEET Eyring parameters (In practice, C2)
  constants h, k_B, N_A (R = k_B N_A), gamma_p, gamma_p_shielded (shielding of the water proton)

Chosen parameters (not data; the text says so wherever they appear): the spectrometer frequencies
(60, 300, 400, 600 and 800 MHz), the line width of the computed spectra (1 Hz) and the exchange
rate constants of Figure 2.

**Printed inputs give printed results.** Every chain that the text prints is computed from the
rounded values the text shows, and an assert checks it against the full-precision result.

**Findings of the registry numbers check (work/ch23/flags_registry.json) and how this script
handles them.**
  N4 (DEET is not a sourced coalescence case: Krishnan et al. print no line separation and no
     coalescence temperature): the coalescence rate constant k_c is computed only for DMF, whose two
     methyl shifts are stored; DMF's own barrier and coalescence temperature are not stored, so no
     temperature is attached to it. DEET enters only through its measured Eyring parameters (the
     In practice box and Challenge 2), never with a coalescence temperature.
  "J = 7 Hz is stored as an integer" (registry_values.md): J is printed as 7 Hz and has one figure;
     J in ppm is printed to one figure, the ratios of shift difference to J to two with "about"
     (editor, 2026-11-15). DMF's 0.08 ppm also has one figure: products are carried inside a chain,
     stated results get one figure.
  N1 (gamma_p uncertainty) does not affect the value used here; N2, N3, N5-N8 concern other
     sections' values; none of them is read here.
"""
import csv
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch24_02")


def fx(x, d):
    """x rounded half-up to d decimals (through the shared sig()), as a string."""
    if x == 0:
        return f"{0:.{d}f}"
    n = math.floor(math.log10(abs(x))) + 1 + d
    if n < 1:
        return f"{0:.{d}f}"
    return f"{float(sig(x, n)):.{d}f}"


def num(s):
    return float(s)


def mant_exp(x, n):
    """x as (mantissa string with n figures, exponent string) for a x 10^e display."""
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    ms = sig(m, n)
    if num(ms) >= 10:                       # rounding carried to the next decade
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def ratio_str(seq):
    return ":".join(str(int(s)) for s in seq)


# ---------------------------------------------------------------------------------------------
# Constants and chosen spectrometer frequencies
# ---------------------------------------------------------------------------------------------
H = const("h")
KB = const("k_B")
NA = const("N_A")
R = KB * NA                                      # J K-1 mol-1
GP = const("gamma_p")
GPS = const("gamma_p_shielded")

NU0 = 400        # MHz, the spectrometer of the text and the figures (chosen)
NU_HI = 800      # MHz, Quick example (chosen)
NU_BENCH = 60    # MHz, a benchtop spectrometer (Practice items; chosen)
NU_300, NU_600 = 300, 600   # MHz (Practice items; chosen)
for k, v in (("nu0", NU0), ("nu-hi", NU_HI), ("nu-bench", NU_BENCH), ("nu-300", NU_300),
             ("nu-600", NU_600)):
    val.add(f"s242-{k}", str(v))

# shielding of the protons of water (CODATA's shielded proton): sigma = 1 - gamma'/gamma
SIG_W = 1 - GPS / GP
assert 2.56e-5 < SIG_W < 2.58e-5
m, e = mant_exp(SIG_W, 3)
val.add("s242-sigw-man", m)                      # 2.57
val.add("s242-sigw-exp", e)                      # -5
val.add("s242-sigw-ppm", sig(SIG_W * 1e6, 3))    # 25.7
mW = re.search(r"H2O at (\d+) degC", DATA["constants"]["gamma_p_shielded"]["conditions"])
assert mW
val.add("s242-sigw-tc", mW.group(1))             # 25 degC

# ---------------------------------------------------------------------------------------------
# Ethanol (entry, Figure 1)
# ---------------------------------------------------------------------------------------------
ETH = DATA["species"]["C2H5OH"]["h1_nmr_fulmer"]
eth = {r["solvent"]: r for r in ETH["value"]}
E_CDCL3, E_DMSO, E_D2O = eth["CDCl3"], eth["(CD3)2SO"], eth["D2O"]
J = ETH["J_HH"]
assert J == 7 and isinstance(J, int)
val.add("s242-J", str(J))
dCH3, dCH2 = E_CDCL3["CH3"], E_CDCL3["CH2"]
# version 2 (OS [061]): the OH line of the entry and of Figure 1 at its shift in an ordinary sample of
# ethanol in CDCl3 (SDBS, species.C2H5OH.h1_nmr_oh_sdbs); Fulmer's 1.32 ppm is a trace of ethanol and
# is printed beside it in the exchange paragraph as the concentration effect
dOH_TRACE = E_CDCL3["OH"]
dOH = DATA["species"]["C2H5OH"]["h1_nmr_oh_sdbs"]["value"]
assert dCH3 < dOH < dCH2 and dOH > dOH_TRACE
val.add("s242-eth-ch3", fx(dCH3, 2))             # 1.25
val.add("s242-eth-ch2", fx(dCH2, 2))             # 3.72
val.add("s242-eth-oh", fx(dOH, 2))               # 2.60 (SDBS)
val.add("s242-eth-oh-trace", fx(dOH_TRACE, 2))   # 1.32 (Fulmer, trace)
val.add("s242-eth-oh-dmso", fx(E_DMSO["OH"], 2))  # 4.63
val.add("s242-eth-d2o-ch3", fx(E_D2O["CH3"], 2))  # 1.17
val.add("s242-eth-d2o-ch2", fx(E_D2O["CH2"], 2))  # 3.65
assert E_D2O["OH"] is None
NH = {"CH3": 3, "CH2": 2, "OH": 1}
val.add("s242-eth-ratio", ratio_str([NH["CH3"], NH["CH2"], NH["OH"]]))   # 3:2:1
val.add("s242-eth-2h", str(NH["CH2"]))           # two CH2 protons
val.add("s242-eth-3h", str(NH["CH3"]))

# the CH2-OH coupling of footnote d, read from the stored conditions (not a separate field)
mJ = re.search(r"\(J = (\d+) Hz\)", ETH["conditions"])
assert mJ and "CH2 and the OH protons" in ETH["conditions"]
J_OH = int(mJ.group(1))
assert J_OH == 5
val.add("s242-J-oh", str(J_OH))

# shift differences of ethanol in Hz at the chosen field, and against J
dd_eth = num(fx(dCH2 - dCH3, 2))                 # 2.47 ppm
val.add("s242-eth-dd", fx(dd_eth, 2))
dnu_eth = dd_eth * NU0                           # 988 Hz
val.add("s242-eth-dnu", fx(dnu_eth, 0))
val.add("s242-eth-dnu-J", sig(dnu_eth / J, 2))   # about 140 (J has one figure)
# (v1 keys s242-eth-oh-ch3-dd and -hz, the OH line 28 Hz from the triplet, are gone with OS [061])

# ---------------------------------------------------------------------------------------------
# Quick example: a shift in hertz at two spectrometers
# ---------------------------------------------------------------------------------------------
q_lo = dCH2 * NU0
q_hi = dCH2 * NU_HI
# three figures, as the shift has (editor, numbers N5): printed in kHz so that no zero looks significant
val.add("s242-q-lo", sig(q_lo / 1000, 3))        # 1.49 kHz
val.add("s242-q-hi", sig(q_hi / 1000, 3))        # 2.98 kHz
assert abs(q_hi - 2 * q_lo) < 1e-9 and abs(2 * num(sig(q_lo / 1000, 3)) - num(sig(q_hi / 1000, 3))) < 1e-9
# J = 7 Hz has one significant figure (registry derive note), so J in ppm gets one (editor, numbers N2)
val.add("s242-q-Jppm-lo", sig(J / NU0, 1))       # 0.02 ppm
val.add("s242-q-Jppm-hi", sig(J / NU_HI, 1))     # 0.009 ppm

# ---------------------------------------------------------------------------------------------
# Table 1: measured shifts of named molecules in CDCl3 (one source)
# ---------------------------------------------------------------------------------------------
TYP = DATA["materials"]["nmr_typical_1H_shifts"]["cdcl3_fulmer"]["value"]
typ = {r["compound"]: r for r in TYP}
TAB = [  # key, compound name in the registry
    ("ch4", "methane"), ("meoh", "methanol"), ("meno2", "nitromethane"),
    ("ch2cl2", "dichloromethane"), ("chcl3", "chloroform"), ("c2h4", "ethylene"),
    ("c6h6", "benzene"), ("dmf", "N,N-dimethylformamide"),
]
D = {}
for k, name in TAB:
    D[k] = typ[name]["delta"]
    val.add(f"s242-t-{k}", fx(D[k], 2))
assert D["ch4"] < D["meoh"] < D["meno2"] < D["ch2cl2"] < D["chcl3"]
assert D["c2h4"] < D["c6h6"] < D["dmf"]
# the same registry, for comparison in the text (ethanol's CH2 row of the same table)
assert abs(typ["ethanol"]["delta"] - dCH2) < 1e-9
val.add("s242-t-diff-meoh", fx(D["meoh"] - D["ch4"], 2))     # 3.27
val.add("s242-t-diff-ch2cl2", fx(D["ch2cl2"] - D["ch4"], 2))  # 5.08
val.add("s242-t-diff-chcl3", fx(D["chcl3"] - D["ch4"], 2))   # 7.04
val.add("s242-t-diff-3rd", fx(D["chcl3"] - D["ch2cl2"], 2))  # 1.96: the third chlorine
val.add("s242-t-diff-ring", fx(D["c6h6"] - D["c2h4"], 2))    # 1.96: benzene against ethylene
val.add("s242-t-acetone", fx(typ["acetone"]["delta"], 2))    # 2.17 (Worked example)

# ---------------------------------------------------------------------------------------------
# Pascal's triangle (Math note, Practice items)
# ---------------------------------------------------------------------------------------------
def row(n):
    return [math.comb(n, k) for k in range(n + 1)]


for n in range(0, 7):
    val.add(f"s242-pascal-{n}", r"\quad ".join(str(c) for c in row(n)))
    val.add(f"s242-ratio-{n}", ratio_str(row(n)))
# the worked count in the Math note: 3 neighbors, one beta among three (index r, not k: k is the
# exchange rate constant later in the section; editor, pedagogy G3), with the factorials written out (G2)
BN, BR = 3, 1
val.add("s242-binom-n", str(BN))
val.add("s242-binom-r", str(BR))
val.add("s242-binom-nr", str(BN - BR))


def fact_str(m):
    return r"\times".join(str(i) for i in range(m, 0, -1))


val.add("s242-binom-num", fact_str(BN))                              # 3 x 2 x 1
val.add("s242-binom-den", fact_str(BR) + r"\times(" + fact_str(BN - BR) + ")")   # 1 x (2 x 1)
val.add("s242-binom-31", str(math.comb(BN, BR)))                     # 3
val.add("s242-binom-6", str(math.factorial(BN)))                     # 3! = 6
val.add("s242-binom-2", str(math.factorial(BR) * math.factorial(BN - BR)))   # 1! 2! = 2
assert math.factorial(BN) // (math.factorial(BR) * math.factorial(BN - BR)) == math.comb(BN, BR)

# ---------------------------------------------------------------------------------------------
# Worked example: which C4H8O2 ester gives the stored spectrum?
# ---------------------------------------------------------------------------------------------
EA = {r["solvent"]: r for r in DATA["species"]["C4H8O2"]["h1_nmr_fulmer"]["value"]}["CDCl3"]
assert DATA["species"]["C4H8O2"]["h1_nmr_fulmer"]["J_HH"] == J
val.add("s242-ea-s", fx(EA["CH3CO"], 2))          # 2.05 singlet
val.add("s242-ea-q", fx(EA["OCH2"], 2))           # 4.12 quartet
val.add("s242-ea-t", fx(EA["CH2CH3"], 2))         # 1.26 triplet
val.add("s242-ea-ratio", ratio_str([3, 2, 3]))    # integrals of s, q, t
assert abs(typ["ethyl acetate"]["delta"] - EA["OCH2"]) < 1e-9
# the quartet on oxygen lies near ethanol's OCH2 and methanol's OCH3, the singlet near acetone's CH3
assert EA["OCH2"] > D["meoh"] and abs(EA["CH3CO"] - typ["acetone"]["delta"]) < 0.2

# ---------------------------------------------------------------------------------------------
# Coalescence: DMF's two methyl lines (k_c), Figure 2
# ---------------------------------------------------------------------------------------------
DMF = {r["solvent"]: r for r in DATA["species"]["C3H7NO"]["h1_nmr_fulmer"]["value"]}["CDCl3"]
val.add("s242-dmf-cho", fx(DMF["CHO"], 2))        # 8.02
val.add("s242-dmf-a", fx(DMF["CH3_a"], 2))        # 2.96
val.add("s242-dmf-b", fx(DMF["CH3_b"], 2))        # 2.88
dd_dmf = num(fx(DMF["CH3_a"] - DMF["CH3_b"], 2))  # 0.08 ppm
val.add("s242-dmf-dd", fx(dd_dmf, 2))
val.add("s242-dmf-ratio", ratio_str([1, 3, 3]))


def kc(dnu):
    return math.pi * dnu / math.sqrt(2)


# The shift difference 0.08 ppm has ONE significant figure (2.96 - 2.88, each to 0.01 ppm; editor,
# numbers N1/N2). Inside a chain the exact products are carried (32 Hz, 71 s-1, said in the text), and
# every result the text states as a result gets one figure (about 70 s-1, about 0.01 s).
DNU = dd_dmf * NU0                                # 32 Hz, carried inside the chain (also Figure 2's chosen separation)
val.add("s242-dmf-dnu", fx(DNU, 0))
KC = kc(num(fx(DNU, 0)))                          # 71.1 s-1
val.add("s242-dmf-kc", sig(KC, 2))                # 71, carried
val.add("s242-dmf-kc1", sig(KC, 1))               # 70, the result to one figure
val.add("s242-pi-sqrt2", fx(math.pi / math.sqrt(2), 3))   # 2.221
val.add("s242-dmf-tau-s", sig(1 / num(sig(KC, 1)), 1))    # 1/k_c = 0.01 s
assert sig(num(fx(math.pi / math.sqrt(2), 3)) * num(fx(DNU, 0)), 2) == sig(KC, 2)
# Practice item: 300 and 600 MHz
for key, nu in (("300", NU_300), ("600", NU_600)):
    dn = dd_dmf * nu
    val.add(f"s242-dmf-dnu-{key}", fx(dn, 0))     # 24, 48 Hz (carried)
    kcv = num(fx(math.pi / math.sqrt(2), 3)) * num(fx(dn, 0))
    val.add(f"s242-dmf-kc-{key}", fx(kcv, 0))      # 53, 107 s-1 (carried)
    m_, e_ = mant_exp(kcv, 1)                      # one figure: 5 x 10^1, 1 x 10^2
    val.add(f"s242-dmf-kc-{key}-man", m_)
    val.add(f"s242-dmf-kc-{key}-exp", e_)
    val.add(f"s242-dmf-kc-{key}-1", sig(kcv, 1))   # 50, 100
assert sig(kc(dd_dmf * NU_300), 2) == "53"

# ---------------------------------------------------------------------------------------------
# In practice: m-DEET, the insect repellent (Krishnan et al., measured Eyring parameters)
# ---------------------------------------------------------------------------------------------
DEET = [r for r in DATA["species"]["C12H17NO"]["amide_rotation_eyring_krishnan"]["value"]
        if r["compound"].startswith("m-DEET")][0]
dH, dS = DEET["dH_act"], DEET["dS_act"]          # kJ/mol, J/(K mol)
val.add("s242-deet-dH", fx(dH, 1))               # 59.8
val.add("s242-deet-dH-unc", fx(DEET["dH_act_unc"], 1))
val.add("s242-deet-dS", fx(dS, 1))               # 10.9
val.add("s242-deet-dS-unc", fx(DEET["dS_act_unc"], 1))
COND = DATA["species"]["C12H17NO"]["amide_rotation_eyring_krishnan"]["conditions"]
mT = re.search(r"(\d+)-(\d+) degC", COND)
mF = re.search(r"(\d+) MHz", COND)
assert mT and mF
val.add("s242-deet-tlo", mT.group(1))            # 1 degC
val.add("s242-deet-thi", mT.group(2))            # 55 degC
val.add("s242-deet-mhz", mF.group(1))            # 400 MHz
TC25 = 25                                        # degC, room temperature (chosen)
T25 = round(TC25 + 273.15)                       # 298 K (a converted temperature keeps its decimals)
val.add("s242-deet-tc", str(TC25))
val.add("s242-deet-T", str(T25))
TdS = num(fx(T25 * dS / 1000, 2))                # 3.25 kJ/mol
val.add("s242-deet-TdS", fx(TdS, 2))
dG = num(fx(dH - TdS, 2))                        # 56.55 kJ/mol (two decimals: the exponent needs them)
val.add("s242-deet-dG", fx(dG, 2))
val.add("s242-deet-dG1", fx(dH - T25 * dS / 1000, 1))   # 56.6 for prose
# RT at 298 K is formed from R and T in the text (version 2: Section 24.1 also uses 298 K, D24,
# where it prints RT = 2.48 kJ/mol; v1 printed Section 0.1's 2.479 kJ/mol at 298.15 K)
R_P = num(val.add("s242-deet-R", sig(R, 4)))     # 8.314 J K-1 mol-1
x = num(fx(dG * 1000 / (R_P * T25), 2))          # 22.82
assert x == num(fx(dG / (R * T25 / 1000), 2))
val.add("s242-deet-x", fx(x, 2))
pre = KB * T25 / H
pm, pe = mant_exp(pre, 3)                        # 6.21e12 s-1
val.add("s242-deet-pre-man", pm)
val.add("s242-deet-pre-exp", pe)
ex_m, ex_e = mant_exp(math.exp(-x), 3)           # 1.23e-10
val.add("s242-deet-ex-man", ex_m)
val.add("s242-deet-ex-exp", ex_e)
k25 = num(pm) * 10 ** int(pe) * num(ex_m) * 10 ** int(ex_e)
k25_full = pre * math.exp(dS / R) * math.exp(-dH * 1000 / (R * T25))
km, ke = mant_exp(k25, 2)
assert (km, ke) == mant_exp(k25_full, 2), (k25, k25_full)
val.add("s242-deet-k-man", km)                   # 7.6
val.add("s242-deet-k-exp", ke)                   # 2


def k_eyring(T):
    return KB * T / H * math.exp(dS / R) * math.exp(-dH * 1000 / (R * T))


# Challenge 2 (editor, pedagogy G5: replaces an Arrhenius exercise that repeated Chapter 11):
# (a) the line separation for which m-DEET's k at 25 degC is the coalescence rate constant; (b) the
# coalescence temperature of the same lines on an 800 MHz spectrometer, from the split Eyring form
# (Eq. 11.6), solved by bisection (Section 13.2). Only measured parameters enter; the separation is derived.
FR = NU_HI // NU0                                # the field doubles
assert FR * NU0 == NU_HI
val.add("s242-c-fr", str(FR))
k25p = num(km) * 10 ** int(ke)                   # 7.6e2 s-1, as printed in the In practice box
PS2 = num(fx(math.pi / math.sqrt(2), 3))         # 2.221, as printed
dnu_c = num(sig(k25p / PS2, 2))                  # 340 Hz (two figures, as k)
dm, de = mant_exp(dnu_c, 2)
val.add("s242-c-dnu-man", dm)                    # 3.4
val.add("s242-c-dnu-exp", de)                    # 2
ppm_c = num(sig(dnu_c / NU0, 2))                 # 0.85 ppm
val.add("s242-c-ppm", sig(ppm_c, 2))
dnu_hi = ppm_c * NU_HI                           # 680 Hz
hm, he = mant_exp(dnu_hi, 2)
val.add("s242-c-dnuhi-man", hm)
val.add("s242-c-dnuhi-exp", he)
kc_hi = PS2 * num(sig(dnu_hi, 2))                # 1.5e3 s-1
cm, ce = mant_exp(kc_hi, 2)
assert (cm, ce) == mant_exp(FR * k25p, 2)         # twice k at 25 degC
val.add("s242-c-kchi-man", cm)
val.add("s242-c-kchi-exp", ce)
HR = num(sig(dH * 1000 / R, 3))                  # Delta H / R = 7.19e3 K (printed)
hrm, hre = mant_exp(HR, 3)
val.add("s242-c-hr-man", hrm)
val.add("s242-c-hr-exp", hre)
LN2 = num(fx(math.log(FR), 3))                   # ln 2 = 0.693
val.add("s242-c-ln2", fx(LN2, 3))


def f_coal(T, hr=HR, ln2=LN2):
    """ln[k(T)/k(298 K)] - ln 2 from the split Eyring form; the entropy factor cancels."""
    return math.log(T / T25) + hr * (1 / T25 - 1 / T) - ln2


TLO, THI = 300, 310                              # K, the starting bracket of the bisection (chosen)
assert f_coal(TLO) < 0 < f_coal(THI)
val.add("s242-c-tlo", str(TLO))
val.add("s242-c-thi", str(THI))
val.add("s242-c-flo", fx(f_coal(TLO), 3))        # negative, with a true minus via math mode
val.add("s242-c-fhi", fx(f_coal(THI), 3))
a_, b_ = float(TLO), float(THI)
while b_ - a_ > 0.1:                              # bisection
    mid = (a_ + b_) / 2
    if f_coal(mid) < 0:
        a_ = mid
    else:
        b_ = mid
TC_HI = round((a_ + b_) / 2)                     # 306 K
# the full-precision root (unrounded Delta H / R, ln 2, and the Eyring rate itself) agrees
lo_, hi_ = 300.0, 310.0
for _ in range(60):
    mid = (lo_ + hi_) / 2
    if k_eyring(mid) < FR * k_eyring(T25):
        lo_ = mid
    else:
        hi_ = mid
assert round(lo_) == TC_HI, (lo_, TC_HI)
val.add("s242-c-Tc", str(TC_HI))
val.add("s242-c-dT", str(TC_HI - T25))           # 8 K higher
val.add("s242-c-tc-degc", str(round(TC_HI - 273.15)))   # 33 degC (a whole-kelvin input keeps no decimals)

# ---------------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------------
# P: ethyl acetate in hertz at 60 and 600 MHz
# three figures, as the shifts have; four-digit hertz values print in kHz (editor, numbers N5)
for key, nu in (("60", NU_BENCH), ("600", NU_600)):
    s_ = EA["CH3CO"] * nu
    q_ = EA["OCH2"] * nu
    if nu == NU_600:
        val.add(f"s242-p-ea-s-{key}", sig(s_ / 1000, 3))       # kHz
        val.add(f"s242-p-ea-q-{key}", sig(q_ / 1000, 3))
        val.add(f"s242-p-ea-sep-{key}", sig((q_ - s_) / 1000, 3))
        assert abs(num(sig(q_ / 1000, 3)) - num(sig(s_ / 1000, 3))
                   - num(sig((q_ - s_) / 1000, 3))) < 1e-9
    else:
        val.add(f"s242-p-ea-s-{key}", fx(s_, 0))               # Hz
        val.add(f"s242-p-ea-q-{key}", fx(q_, 0))
        val.add(f"s242-p-ea-sep-{key}", fx(q_ - s_, 0))
    val.add(f"s242-p-Jppm-{key}", sig(J / nu, 1))   # one figure, as J has
val.add("s242-p-ea-dd", fx(EA["OCH2"] - EA["CH3CO"], 2))   # 2.07 ppm
assert NU_600 % NU_BENCH == 0
val.add("s242-p-fratio", str(NU_600 // NU_BENCH))          # 10: ratio of the two fields
# P: ethanol first order at 60 and 600 MHz
for key, nu in (("60", NU_BENCH), ("600", NU_600)):
    dn = dd_eth * nu
    if nu == NU_600:
        val.add(f"s242-p-eth-dnu-{key}", sig(dn / 1000, 3))    # 1.48 kHz
        dn = num(sig(dn / 1000, 3)) * 1000
    else:
        val.add(f"s242-p-eth-dnu-{key}", fx(dn, 0))            # 148 Hz
    val.add(f"s242-p-eth-r-{key}", sig(dn / J, 2))  # printed with "about" (J has one figure)
# Challenge 1: ethanol's CH2 coupled to CH3 (J) and to OH (J_OH): a quartet of doublets
lines = []
for i, c in enumerate(row(3)):
    for s_ in (-0.5, 0.5):
        lines.append(((i - 1.5) * J + s_ * J_OH, c))
lines.sort()
offs = [o for o, _ in lines]
assert all(b - a > 1.0 for a, b in zip(offs, offs[1:]))     # eight resolved lines


def sgn(o):
    return ("+" if o > 0 else "-") + fx(abs(o), 0)


val.add("s242-c-qd-pos", ", ".join(f"${sgn(o)}$" for o in offs))
val.add("s242-c-qd-int", ratio_str([c for _, c in lines]))
val.add("s242-c-qd-n", str(len(lines)))
val.add("s242-c-qd-span", fx(offs[-1] - offs[0], 0))
val.add("s242-c-qd-a", fx(1.5 * J, 1))            # 10.5 Hz, outer quartet line
val.add("s242-c-qd-b", fx(0.5 * J, 1))            # 3.5 Hz, inner quartet line
val.add("s242-c-qd-h", fx(0.5 * J_OH, 1))         # 2.5 Hz, half the OH coupling
val.add("s242-c-oh-t", ratio_str(row(2)))         # OH triplet 1:2:1

# ---------------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

WIDTH = 1.0      # Hz, chosen full width at half height of every computed line
val.add("s242-width", fx(WIDTH, 0))


def lorentz(x_hz, x0_hz, area, w=WIDTH):
    hw = w / 2
    return area * hw / math.pi / ((x_hz - x0_hz) ** 2 + hw ** 2)


# Figure 1: ethanol in CDCl3 at 400 MHz, first order, computed from the stored shifts and J
STICKS = []      # (group, delta/ppm, area in protons)
for i, c in enumerate(row(2)):                       # CH3: triplet from two CH2 neighbors
    STICKS.append(("CH3", dCH3 + (i - 1) * J / NU0, NH["CH3"] * c / 4))
for i, c in enumerate(row(3)):                       # CH2: quartet from three CH3 neighbors
    STICKS.append(("CH2", dCH2 + (i - 1.5) * J / NU0, NH["CH2"] * c / 8))
STICKS.append(("OH", dOH, NH["OH"]))                 # single line (exchange)
assert abs(sum(a for g, _, a in STICKS) - 6) < 1e-12


def spectrum(delta):
    hz = delta * NU0
    return sum(lorentz(hz, d * NU0, a) for _, d, a in STICKS)


XLO, XHI = 0.8, 4.2                                  # ppm, plotted range (a plot setting)
dgrid = np.linspace(XLO, XHI, 40001)
yfull = np.array([0.0] * len(dgrid))
for _, d, a in STICKS:
    yfull += lorentz(dgrid * NU0, d * NU0, a)
YMAX = yfull.max()
yfull /= YMAX

fig, ax = plt.subplots(figsize=(3.25, 2.9))
# the axes fill the column, so the tight crop leaves the figure one column wide and the 8 pt text
# prints at 8 pt (editor, build B2: the old crop was scaled up by 1.33)
fig.subplots_adjust(left=0.035, right=0.965)
ax.plot(dgrid, yfull, color=GARNET, lw=0.9)
ax.set_xlim(XHI, XLO)
ax.set_ylim(0, 2.55)
ax.set_yticks([])
ax.set_xlabel("Chemical shift, δ/ppm")
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)


def inset(rect, lo, hi, ticks, labels):
    ia = ax.inset_axes(rect)
    g = np.linspace(lo, hi, 4001)
    y = np.array([0.0] * len(g))
    for _, d, a in STICKS:
        y += lorentz(g * NU0, d * NU0, a)
    y /= YMAX
    ia.plot(g, y, color=GARNET, lw=1.0)
    ia.set_xlim(hi, lo)
    ia.set_ylim(0, 1.45)
    ia.set_yticks([])
    ia.set_xticks(ticks)
    ia.set_xticklabels([f"{t:.2f}" for t in ticks], fontsize=8)
    ia.tick_params(length=2, pad=1.5)
    for side in ("top", "right", "left"):
        ia.spines[side].set_visible(False)
    for (x0, y0, s, ha) in labels:
        ia.text(x0, y0, s, ha=ha, va="bottom", fontsize=8, color=SLATE)
    return ia


# quartet: outer lines at dCH2 -+ 1.5 J/NU0; bracket between two inner lines
iq = inset([0.0, 0.50, 0.40, 0.50], dCH2 - 0.05, dCH2 + 0.05,
           [dCH2 - 0.04, dCH2, dCH2 + 0.04],
           [(dCH2, 0.98, "CH$_2$, 2H, quartet", "center")])
ytop = max(a for g, _, a in STICKS if g == "CH2") / YMAX * (YMAX / YMAX)
# peak height of a line of area a: a * 2/(pi w) before normalization
h_q = (NH["CH2"] * 3 / 8) * 2 / (math.pi * WIDTH) / YMAX
xa, xb = dCH2 - 0.5 * J / NU0, dCH2 + 0.5 * J / NU0
iq.annotate("", xy=(xa, h_q + 0.08), xytext=(xb, h_q + 0.08),
            arrowprops=dict(arrowstyle="<->", lw=0.6, color=SLATE, shrinkA=0, shrinkB=0))
iq.text(dCH2, h_q + 0.12, f"{J} Hz", ha="center", va="bottom", fontsize=8)

# version 2 (OS [061]): the OH line now sits apart at 2.60 ppm, so the right panel shows the triplet
# alone, with the same half-range as the quartet panel
it = inset([0.56, 0.50, 0.44, 0.50], dCH3 - 0.05, dCH3 + 0.05,
           [dCH3 - 0.04, dCH3, dCH3 + 0.04],
           [(dCH3, 1.36, "CH$_3$, 3H,\ntriplet", "center")])
it.set_ylim(0, 1.85)
h_t = (NH["CH3"] * 2 / 4) * 2 / (math.pi * WIDTH) / YMAX
assert abs(h_t - 1) < 0.02           # the triplet's middle line is the tallest line (tails aside)
# bracket above the triplet, from its middle line to the line on the OH side
xa, xb = dCH3, dCH3 + J / NU0
it.annotate("", xy=(xa, 1.08), xytext=(xb, 1.08),
            arrowprops=dict(arrowstyle="<->", lw=0.6, color=SLATE, shrinkA=0, shrinkB=0))
it.text(dCH3 + 0.5 * J / NU0, 1.11, f"{J} Hz", ha="center", va="bottom", fontsize=8)
# group labels in the main panel, beside the spikes
ax.text(dCH2 - 0.08, 0.15, "CH$_2$", ha="left", va="bottom", fontsize=8)
ax.text(dOH - 0.08, 0.15, "OH, 1H,\nsingle line", ha="left", va="bottom", fontsize=8)
ax.text(dCH3 + 0.08, 0.15, "CH$_3$", ha="right", va="bottom", fontsize=8)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch24_02_ethanol." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch24_02_ethanol.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Group", "Line position δ/ppm", "Relative area (protons)"])
    for g, d, a in sorted(STICKS, key=lambda s: -s[1]):
        w.writerow([g, fx(d, 4), fx(a, 3)])

pos_q = [fx(d, 3) for g, d, _ in STICKS if g == "CH2"]
pos_t = [fx(d, 3) for g, d, _ in STICKS if g == "CH3"]
val.add("s242-f1-alt",
        f"Computed proton spectrum of ethanol: a quartet of area {NH['CH2']} near {fx(dCH2, 1)} ppm, "
        f"a single line of area {NH['OH']} near {fx(dOH, 1)} ppm, and a triplet of area {NH['CH3']} near "
        f"{fx(dCH3, 1)} ppm.")
assert len(dict(val.items)["s242-f1-alt"]) <= 150
F1_LONG = (
    f"Computed first-order proton NMR spectrum of ethanol in CDCl3 on a {NU0} MHz spectrometer, with "
    f"chemical shift on the horizontal axis increasing to the left from {XLO} to {XHI} ppm; no vertical "
    f"axis is drawn. Every line has a chosen width of "
    f"{fx(WIDTH, 0)} Hz. On the full axis, the CH2 signal at {fx(dCH2, 2)} ppm, the OH single line "
    f"of area {NH['OH']} at {fx(dOH, 2)} ppm, and the CH3 signal at {fx(dCH3, 2)} ppm look like narrow "
    f"spikes. Two expanded panels above them show the structure of the multiplets. The left panel shows "
    f"the CH2 quartet: four lines at {', '.join(pos_q)} "
    f"ppm with heights in the ratio {ratio_str(row(3))}, {J} Hz apart, total area {NH['CH2']}. The right "
    f"panel shows the CH3 triplet, three lines at {', '.join(pos_t)} ppm in the ratio {ratio_str(row(2))}, "
    f"{J} Hz apart, total area {NH['CH3']}.")
assert len(F1_LONG.split()) <= 150, len(F1_LONG.split())
val.add("s242-f1-long", F1_LONG)

# Figure 2: two-site exchange line shapes, equal populations, no coupling
K_SET = [2.0, 20.0, KC, 300.0, 3000.0]     # s-1, chosen (k_c from Eq. coal)
R2 = math.pi * WIDTH                        # s-1, natural width of each line (chosen)
NUA, NUB = +DNU / 2, -DNU / 2                # Hz from the midpoint


def two_site(nu, k):
    out = []
    for f in nu:
        L = np.array([[R2 + k - 2j * math.pi * NUA, -k], [-k, R2 + k - 2j * math.pi * NUB]])
        M = np.linalg.solve(L + 2j * math.pi * f * np.eye(2), np.array([0.5, 0.5]))
        out.append(M.sum().real)
    return np.array(out)


# checks of the model: k = 0 gives two Lorentzians; at k_c the middle is flat (no dip, no peak)
g0 = np.array([-0.3, 0.0, 0.3])
yc = two_site(g0, KC)
assert abs((yc[0] + yc[2] - 2 * yc[1]) / yc[1]) < 0.02
y_slow = two_site(np.array([NUA, 0.0]), 2.0)
assert y_slow[0] > 10 * y_slow[1]

FMAX = 50                                    # Hz, plotted half range (a plot setting)
fgrid = np.linspace(-FMAX, FMAX, 2001)
fig, ax = plt.subplots(figsize=(3.3, 3.1))
# room on the right for the 8 pt labels, so the cropped figure stays one column wide (editor, build B3)
fig.subplots_adjust(left=0.03, right=0.69)
LBL = []
for i, k in enumerate(K_SET):
    y = two_site(fgrid, k)
    y = y / y.max()
    off = (len(K_SET) - 1 - i) * 1.15
    color = GARNET if abs(k - KC) > 1e-9 else BLUE
    ls = "-" if abs(k - KC) > 1e-9 else (0, (5, 2))
    ax.plot(fgrid, y + off, color=color, lw=1.2, ls=ls)
    # one figure for every label; k_c (71.1 s-1 for the chosen 32 Hz) is labeled "about 70", as the
    # text states it (editor, numbers N2); labels at 8 pt (editor, build B3)
    ks = sig(k, 1)
    rel = "≈" if abs(k - KC) < 1e-9 else "="
    note = {0: ", slow", 2: ",\ncoalescence", 4: ", fast"}.get(i, "")
    ax.text(-52, off + 0.18, f"$k$ {rel} {ks} s$^{{-1}}${note}", ha="left", va="bottom", fontsize=8,
            color=SLATE)
    LBL.append((ks, note))
assert LBL[2][0] == sig(KC, 1)
ax.set_xlim(50, -50)
ax.set_ylim(-0.1, len(K_SET) * 1.15 + 0.05)
ax.set_yticks([])
ax.set_xlabel("Frequency from the midpoint/Hz")
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch24_02_coal." + ext))
plt.close(fig)
cgrid = np.arange(-50, 51, 2)
with open(os.path.join(FIG, "ch24_02_coal.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Frequency from the midpoint/Hz"]
               + [f"Height at k {'about' if abs(k - KC) < 1e-9 else '='} {sig(k, 1)} per second"
                  for k in K_SET])
    cols = []
    for k in K_SET:
        y = two_site(cgrid.astype(float), k)
        yref = two_site(fgrid, k).max()
        cols.append(y / yref)
    for j, f in enumerate(cgrid):
        w.writerow([f"{f:d}"] + [fx(c[j], 3) for c in cols])
for i, (ks, _) in enumerate(LBL):
    val.add(f"s242-f2-k{i}", ks)
val.add("s242-f2-alt",
        "Computed line shapes for two exchanging sites: two sharp lines broaden, merge into one flat "
        "band at the coalescence rate constant and narrow into one line.")
# every trace is scaled to its own maximum, so the description says nothing about heights (editor,
# science S6 and build B1), and it stays within 150 words
F2_LONG = (
    "Five computed spectra, stacked from top to bottom as the exchange rate constant k increases, "
    f"each scaled to the same height. The horizontal axis runs from plus {FMAX} Hz on the left to "
    f"minus {FMAX} Hz on the right of the midpoint between two sites {fx(DNU, 0)} Hz apart; every line "
    f"has a chosen width of {fx(WIDTH, 0)} Hz without exchange. At k = {LBL[0][0]} per second, slow exchange, "
    f"two sharp lines sit at plus and minus {fx(DNU / 2, 0)} Hz. At k = {LBL[1][0]} per second they are "
    f"broader and have begun to move toward each other. At k of about {LBL[2][0]} per second, the coalescence rate "
    "constant (dashed curve), they have merged into one broad band with a flat top. At "
    f"k = {LBL[3][0]} per second one broadened line sits at the midpoint, and at "
    f"k = {LBL[4][0]} per second, fast exchange, one sharp line.")
assert len(F2_LONG.split()) <= 150, len(F2_LONG.split())
val.add("s242-f2-long", F2_LONG)

val.write()
if __name__ == "__main__":
    for k, t in val.items:
        if "-long" not in k and "-alt" not in k:
            print(k, t)
