"""Section 26.3 Equilibrium constants from partition functions: every number, both figures, the
practice items, the challenges and their solutions.

Writes compute/out/ch26_03.tex (values for the text, boxes, alt text, long descriptions, practice
items and solutions) and figures/ch26_03_iodine.{pdf,svg,csv}, figures/ch26_03_exchange.{pdf,svg,csv}.

Registry values used (registry/data.json):
  constants k_B, h, c, N_A, m_u; standards.p_standard; nuclides H-1, H-2, C-12, O-16, O-18
  (mass and isotopic composition), Cl-35, I-127 (relative atomic masses);
  species.{I2, Cl2, CO, H2, D2, HD, O2}.diatomic_constants_X_huber_herzberg;
  species.{I, I2, Cl}.dHf_0_g_cccbdb (Delta E0 = Delta_r H(0); Cl2 is the element, zero);
  species.{I, Cl}.energy_levels_asd (fine-structure doublets);
  species.{I, I2, Cl, Cl2}.janaf_table_* (tabulated K = 10^(2 logKf(atom) - logKf(molecule)));
  species.CO.janaf_table_gas_rows (added by this writer: JANAF C-093 gef and H - H(298.15 K));
  species.{H2, D2, HD}.zero_point_energy_huber_herzberg (Y00 included);
  species.HD.equilibrium_constant_measured_ucrl52391 (added by this writer: the sector values);
  species.Ar.molar_mass, S_298_g; materials.flat_flame_ch4_air (T_CARS of flame 22);
  materials.calcite_water_18O_daeron2019 (added by this writer); history.urey-1947-carbonate-thermometry.

Models (said in the text): rigid rotor with B_e and harmonic oscillator with omega_e
(Theta_R = hcB_e/k_B, Theta_V = hc omega_e/k_B, the Part V convention); the iodine anharmonic sum
(levels of Section 22.3 up to the dissociation limit) is computed only to state its size.
The H2 + D2 = 2 HD exchange is computed in full (exact rotational sums with nuclear-spin weights,
B_0 = B_e - alpha_e/2 and the centrifugal term; anharmonic vibrational levels; Huber-Herzberg
zero-point energies), the "full model" of Figure 2 and of the printed K; the factor form of the text
(high-temperature rotation with B_e, vibration 1) is asserted to agree with it to the printed figures.

Registry numbers check (work/ch25/flags_registry.json), handled here:
  N4: the measured K of the exchange is stored from UCRL-52391 Table 5 (sector values, read on the page
      images; the third quadrupole value is 3.51, not 3.31 as N4 quotes) and printed as measured.
  N5: q_V of all three hydrogen isotopologues is included in the full model.
  N9: one table per comparison: JANAF for every K, gef and entropy compared here.
  N1-N3, N6-N8, N10: no value of this section is affected.

Rounding with the shared sig(); every printed result in a worked step is computed from the rounded
values printed before it (v1). Version 2 (PC-031, D24): the Example, P2, P3, P4 and C1 are carried at
full precision and rounded once; where a step prints its inputs, they carry the figures that reproduce it.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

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
MINUS = "−"

k_B, h, c, N_A, m_u = (const(n) for n in ("k_B", "h", "c", "N_A", "m_u"))
R = k_B * N_A
P0 = DATA["standards"]["p_standard"]["value"]          # Pa
HCK = h * c * 100 / k_B                                 # K cm (second radiation constant)
CM_J = h * c * 100 * N_A                                # J mol-1 per cm-1


def nuc(n):
    return DATA["nuclides"][n]["relative_atomic_mass"]["value"]


def fx(x, d):
    """x with d decimal places, rounded half up."""
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def mant_exp(x, n):
    """x as (mantissa string with n significant figures, exponent) for a x 10^e."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), e


def um(s):
    return s.replace("-", MINUS)


BOOK_OUT = os.path.join(ROOT, "..", "..", "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")


def earlier(fname, key):
    """A value an earlier chapter printed (book/compute/out), for the asserts below."""
    tag = "\\opchemsetval{%s}{" % key
    with open(os.path.join(BOOK_OUT, fname), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith(tag):
                return line[len(tag):].rstrip().rstrip("}")
    raise KeyError((fname, key))


F = float
val = Values("ch26_03")


def sci(key, x, n=3):
    """Write key-m (mantissa) and key-e (exponent); return the printed number."""
    m, e = mant_exp(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", str(e))
    return F(m) * 10 ** e


s_R = val.add("s263-R", sig(R, 5))                      # 8.3145, as Sections 8.2 and 8.3
s_k = val.add("s263-kB", sig(k_B * 1e23, 4))            # 1.381 (x 10^-23 J/K)
s_hck = val.add("s263-hck", sig(HCK, 4))                # 1.439 K cm
assert s_hck == earlier("ch22_01.tex", "s221-c2"), s_hck  # as Section 22.1 prints it
val.add("s263-p0", fx(P0 / 1e5, 0))                     # 1 bar


# ---------------------------------------------------------------------------------------------
# Partition functions per molecule at the standard pressure, zero at the lowest level
# ---------------------------------------------------------------------------------------------
def qt(m_rel, T):
    """Translational q per molecule at p0: (k_B T/p0)/Lambda^3."""
    lam = h / math.sqrt(2 * math.pi * m_rel * m_u * k_B * T)
    return k_B * T / P0 / lam ** 3


def qv_h(w, T):
    return 1 / (1 - math.exp(-HCK * w / T))


def qe2(split, T, g0=4, g1=2):
    return g0 + g1 * math.exp(-HCK * split / T)


# ---------------------------------------------------------------------------------------------
# Iodine: I2(g) <=> 2 I(g)
# ---------------------------------------------------------------------------------------------
mI = nuc("I-127")
I2C = species("I2", "diatomic_constants_X_huber_herzberg")
we_I2, wx_I2, Be_I2 = I2C["omega_e"], I2C["omega_e_x_e"], I2C["B_e"]
hf_I, hf_I2 = species("I", "dHf_0_g_cccbdb"), species("I2", "dHf_0_g_cccbdb")
s_hfI = val.add("s263-hfI", fx(hf_I, 2))                # 107.16
s_hfI2 = val.add("s263-hfI2", fx(hf_I2, 2))             # 65.50
s_dE0I = val.add("s263-dE0I", fx(2 * F(s_hfI) - F(s_hfI2), 2))     # 148.82 kJ/mol
dE0I = F(s_dE0I) * 1e3
val.add("s263-dE0I-1", fx(F(s_dE0I), 1))                # 148.8 (running text)
D0cm_I2 = dE0I / CM_J
val.add("s263-D0I-cm", sig(D0cm_I2, 4))                 # 12440 cm-1
lev_I = species("I", "energy_levels_asd")
split_I = lev_I[1]["level"]
assert lev_I[0]["J"] == "3/2" and lev_I[1]["J"] == "1/2"
val.add("s263-I-split", fx(split_I, 0))                 # 7603 cm-1
val.add("s263-I-we", fx(we_I2, 1))                      # 214.5 cm-1
val.add("s263-I-Be", sig(Be_I2, 4))                     # 0.03737 cm-1
val.add("s263-I-re", sig(I2C["r_e"] * 100, 4))          # 266.6 pm
JI = {r["T"]: r for r in species("I", "janaf_table_gas")}
JI2 = {r["T"]: r for r in species("I2", "janaf_table_gas_to_6000K")}


def lnK_I2(T, vib="h"):
    qI = qt(mI, T) * qe2(split_I, T)
    qR = T / (2 * HCK * Be_I2)
    if vib == "h":
        qV = qv_h(we_I2, T)
    else:
        qV = qv_anh(we_I2, wx_I2, T, D0cm_I2)
    return 2 * math.log(qI) - math.log(qt(2 * mI, T) * qR * qV) - dE0I / (R * T)


def qv_anh(w, wxe, T, Dcm):
    """Sum over the anharmonic levels G(v) - G(0) below the dissociation limit Dcm."""
    G0 = 0.5 * w - 0.25 * wxe
    s, v, Gp = 0.0, 0, -1.0
    while True:
        G = w * (v + 0.5) - wxe * (v + 0.5) ** 2 - G0
        if G > Dcm or G < Gp:
            return s
        s += math.exp(-HCK * G / T)
        Gp, v = G, v + 1


def lnK_I2_tab(T):
    """Tabulated (JANAF): log10 K = 2 logKf(I) - logKf(I2(g)) at every T (reference-state jumps)."""
    lk = (2 * JI[T]["logKf"] - JI2[T]["logKf"]) * math.log(10)
    # the same K from the Gibbs-energy functions (no reference state involved)
    dH298 = 2 * JI[298.15]["dHf"] - JI2[298.15]["dHf"]
    lg = (2 * JI[T]["gef"] - JI2[T]["gef"]) / R - dH298 * 1e3 / (R * T)
    assert abs(lk - lg) < 0.01, (T, lk, lg)
    return lk


def frac_diss(K, p_bar=1.0):
    """Fraction of A2 dissociated, A2 <=> 2A at total pressure p: K = 4x^2/(1-x^2) p/p0."""
    return math.sqrt(K / (K + 4 * p_bar))


# Entry: iodine at 1500 K and 1 bar
T_EN = 1500.0
K_en, K_en_tab = math.exp(lnK_I2(T_EN)), math.exp(lnK_I2_tab(T_EN))
val.add("s263-en-T", fx(T_EN, 0))
val.add("s263-en-K", sig(K_en, 3))                      # 1.60
val.add("s263-en-Ktab", sig(K_en_tab, 3))               # 1.51
val.add("s263-en-x", sig(100 * frac_diss(K_en), 2))     # 53 percent
val.add("s263-en-xtab", sig(100 * frac_diss(K_en_tab), 2))   # 52 percent

# Worked example: 1000 K, 1 bar. v2 (PC-031, D24): every step is carried at full precision and
# rounded once, for printing (v1 chained the printed factors and printed K = 3.18 x 10^-3 for
# the full-precision 3.19 x 10^-3)
T_WE = 1000.0
val.add("s263-we-T", fx(T_WE, 0))
lamI = h / math.sqrt(2 * math.pi * mI * m_u * k_B * T_WE)
val.add("s263-we-mI", fx(mI, 1))                        # 126.9
s_lam = val.add("s263-we-lam", sig(lamI * 1e12, 4))     # 4.901 pm (v2: four figures, so that the
# printed steps of the Example reproduce one another; numbers flags N3, N6)
s_kTp = sci("s263-we-kTp", k_B * T_WE / P0, 4)          # 1.381 x 10^-25 m3
qtI_we = qt(mI, T_WE)
s_qtI = sci("s263-we-qtI", qtI_we, 4)                   # 1.173 x 10^9
qtr_we = qtI_we ** 2 / qt(2 * mI, T_WE)                 # q_T(I)^2/q_T(I2) = q_T(I)/2^{3/2}
assert abs(qtr_we / (qtI_we / 2 ** 1.5) - 1) < 1e-12
s_qtr = sci("s263-we-qtr", qtr_we, 4)                   # 4.147 x 10^8
qE_we = qe2(split_I, T_WE)
s_qE = val.add("s263-we-qE", fx(qE_we, 3))              # 4.000
val.add("s263-we-pop", sig(100 * 2 * math.exp(-HCK * split_I / T_WE) / qE_we, 1))   # upper level, %
ThR_we = HCK * Be_I2
s_ThR = val.add("s263-we-ThR", sig(ThR_we, 4))          # 0.05377 K, from the printed 1.4388 K cm
val.add("s263-hck5", sig(HCK, 5))                       # 1.4388 K cm (science flag S2)
assert sig(F(sig(HCK, 5)) * Be_I2, 4) == s_ThR
qR_we = T_WE / (2 * ThR_we)
s_qR = val.add("s263-we-qR", sig(qR_we, 4))             # 9299
ThV_we = HCK * we_I2
s_ThV = val.add("s263-we-ThV", sig(ThV_we, 4))          # 308.6 K
qV_we = 1 / (1 - math.exp(-ThV_we / T_WE))
s_qV = val.add("s263-we-qV", sig(qV_we, 4))             # 3.766
RT_we = R * T_WE / 1e3
s_RT = val.add("s263-we-RT", sig(RT_we, 4))             # 8.314 kJ/mol (prose, P26.19)
val.add("s263-we-RT5", sig(RT_we, 5))                   # 8.3145 kJ/mol, for Delta E0/RT in the Example (S3)
assert sig(dE0I / 1e3 / F(sig(RT_we, 5)), 5) == sig(dE0I / 1e3 / RT_we, 5)
x_bf = dE0I / 1e3 / RT_we
s_x = val.add("s263-we-dERT", sig(x_bf, 5))             # 17.899 (it sits in an exponent)
bf_we = math.exp(-x_bf)
s_bf = sci("s263-we-bf", bf_we, 4)                      # 1.685 x 10^-8
count_we = qtr_we * qE_we ** 2 / (qR_we * qV_we)
s_count = sci("s263-we-count", count_we, 4)             # 1.895 x 10^5
K_we = math.exp(lnK_I2(T_WE))
assert sig(s_count * s_bf, 3) == sig(K_we, 3)           # the printed count and factor give the printed K
assert sig(s_qtr * F(s_qE) ** 2 / (F(s_qR) * F(s_qV)), 4) == sig(count_we, 4)   # and the count its factors
assert sig(s_qtI / 2 ** 1.5, 4) == sig(qtr_we, 4) and sig(s_kTp / (F(s_lam) * 1e-12) ** 3, 4) == sig(qtI_we, 4)
# the same two numbers in the running prose after the Example, at three figures (as in v1)
val.add("s263-we-dERT-p", sig(x_bf, 4))                 # 17.90
sci("s263-we-bfp", bf_we, 3)                            # 1.68 x 10^-8
assert abs(count_we * bf_we / K_we - 1) < 1e-9
K_we_print = sci("s263-we-K", K_we, 3)                  # 3.19 x 10^-3
K_we_tab = math.exp(lnK_I2_tab(T_WE))
K_we_tab_print = sci("s263-we-Ktab", K_we_tab, 3)       # 3.08 x 10^-3
# tabulated value below the computed one (editor, flag N3)
val.add("s263-we-gap", sig(100 * (1 - K_we_tab / K_we), 1))      # 4 percent
K_we_anh = math.exp(lnK_I2(T_WE, "anh"))
val.add("s263-we-anh", sig(100 * (1 - K_we_anh / K_we), 2))       # lowers K by 1.9 percent
val.add("s263-we-anhgap", sig(100 * (K_we_anh / K_we_tab - 1), 1))   # 2 percent


def qvr_anh(T):
    """Vibration-rotation sum of I2 with B_v = B_e - alpha_e (v + 1/2) in each anharmonic level."""
    G0 = 0.5 * we_I2 - 0.25 * wx_I2
    s, v, Gp = 0.0, 0, -1.0
    while True:
        G = we_I2 * (v + 0.5) - wx_I2 * (v + 0.5) ** 2 - G0
        if G > D0cm_I2 or G < Gp:
            return s
        Bv = Be_I2 - I2C["alpha_e"] * (v + 0.5)
        s += math.exp(-HCK * G / T) * T / (2 * HCK * Bv)
        Gp, v = G, v + 1


# The text says that most of the gap left after the anharmonic sum comes from B_v (flag S8):
_lnK_vr = (2 * math.log(qt(mI, T_WE) * qe2(split_I, T_WE)) - math.log(qt(2 * mI, T_WE) * qvr_anh(T_WE))
           - dE0I / (R * T_WE))
_rest = K_we_anh / K_we_tab - 1
_bv = 1 - math.exp(_lnK_vr) / K_we_anh
assert _bv > 0.5 * _rest, (_bv, _rest)
x_we = frac_diss(K_we)
val.add("s263-we-c", sig(4 + K_we, 4))                       # 4.003 (coefficient of x^2)
val.add("s263-we-x", sig(x_we, 3))                                 # 0.0282
val.add("s263-we-xpct", sig(100 * x_we, 2))                        # 2.8
val.add("s263-we-xtab", sig(100 * frac_diss(K_we_tab), 2))         # 2.8
# twice as many particles: translational count of the pair against one molecule
val.add("s263-we-mI2", fx(2 * mI, 1))
# Your turn: 1200 K
T_YT = 1200.0
val.add("s263-yt-T", fx(T_YT, 0))
K_yt, K_yt_tab = math.exp(lnK_I2(T_YT)), math.exp(lnK_I2_tab(T_YT))
sci("s263-yt-K", K_yt, 3)                                          # 7.08 x 10^-2
sci("s263-yt-Ktab", K_yt_tab, 3)
val.add("s263-yt-x", sig(100 * frac_diss(K_yt), 2))                # 13 percent

# Figure 1 range and the deviation at the ends
TFIG1 = [T for T in sorted(JI2) if 500 <= T <= 2500 and T % 100 == 0]
dev = {T: math.exp(lnK_I2(T) - lnK_I2_tab(T)) for T in TFIG1}
val.add("s263-f1-Tlo", fx(TFIG1[0], 0))
val.add("s263-f1-Thi", fx(TFIG1[-1], 0))
val.add("s263-f1-devlo", sig(100 * (dev[TFIG1[0]] - 1), 1))        # 2 percent at 500 K
val.add("s263-f1-devhi", sig(100 * (dev[TFIG1[-1]] - 1), 2))       # at 2500 K
val.add("s263-f1-span", fx(math.log10(math.exp(lnK_I2_tab(TFIG1[-1]) - lnK_I2_tab(TFIG1[0]))), 0))  # decades
T_BP = 457.666                                                      # JANAF transition row (I2 fugacity 1 bar)
val.add("s263-I2-Tb", fx(T_BP, 0))

# ---------------------------------------------------------------------------------------------
# CO: the Gibbs-energy function -[G(T) - H(0)]/T against JANAF
# ---------------------------------------------------------------------------------------------
COC = species("CO", "diatomic_constants_X_huber_herzberg")
mCO = nuc("C-12") + nuc("O-16")
JC = {r["T"]: r for r in species("CO", "janaf_table_gas_rows")}
assert all(abs(JC[r["T"]]["dHf"] - r["dHf"]) < 1e-9 for r in species("CO", "janaf_gibbs_table") if r["T"] in JC)
H298_H0 = -JC[0.0]["H_minus_H298"]                     # 8.671 kJ/mol
s_HH = val.add("s263-co-HH", fx(H298_H0, 3))


def gfun_CO(T):
    q = qt(mCO, T) * T / (HCK * COC["B_e"]) * qv_h(COC["omega_e"], T)
    return R * math.log(q)


for tag, T in (("a", 298.15), ("b", 1000.0)):
    val.add(f"s263-co-T{tag}", fx(T, 2) if T == 298.15 else fx(T, 0))
    s_c = val.add(f"s263-co-c{tag}", fx(gfun_CO(T), 2))
    s_gef = val.add(f"s263-co-gef{tag}", fx(JC[T]["gef"], 3))
    s_corr = val.add(f"s263-co-corr{tag}", fx(F(s_HH) * 1e3 / T, 3))
    s_t = val.add(f"s263-co-t{tag}", fx(F(s_gef) - F(s_corr), 2))
    val.add(f"s263-co-d{tag}", fx(F(s_t) - F(s_c), 2))
    assert abs(F(s_t) - F(s_c)) < 0.15
# G - H(0) of CO at 298.15 K in kJ/mol
val.add("s263-co-G", fx(-298.15 * gfun_CO(298.15) / 1e3, 2))      # -50.24
# its factors at 298.15 K (per molecule at p0)
sci("s263-co-qT", qt(mCO, 298.15), 3)                            # 5.90 x 10^6
val.add("s263-co-qR", sig(298.15 / (HCK * COC["B_e"]), 4))
val.add("s263-co-qV", fx(qv_h(COC["omega_e"], 298.15), 3))

# ---------------------------------------------------------------------------------------------
# H2 + D2 <=> 2 HD
# ---------------------------------------------------------------------------------------------
mH, mD = nuc("H-1"), nuc("H-2")
MASS = {"H2": 2 * mH, "D2": 2 * mD, "HD": mH + mD}
CONS = {m: species(m, "diatomic_constants_X_huber_herzberg") for m in MASS}
ZPE = {m: species(m, "zero_point_energy_huber_herzberg") for m in MASS}
SPIN = {"H2": (1, 3, 4), "D2": (6, 3, 9), "HD": (6, 6, 6)}   # even-J, odd-J weights, total
dE0x = 2 * ZPE["HD"] - ZPE["H2"] - ZPE["D2"]               # cm-1
for m in MASS:
    val.add(f"s263-zpe-{m}", fx(ZPE[m], 2))
# Section 19.1 prints the same zero-point energy of H2 to one decimal; two are needed here
# because Delta E0 is a small difference (said in the text).
assert fx(ZPE["H2"], 1) == earlier("ch19_01.tex", "s191-zpe-cm")
s_dE0x = val.add("s263-x-dE0", fx(2 * F(fx(ZPE["HD"], 2)) - F(fx(ZPE["H2"], 2)) - F(fx(ZPE["D2"], 2)), 2))  # 54.76
assert abs(F(s_dE0x) - dE0x) < 1e-6
val.add("s263-x-dE0kJ", sig(F(s_dE0x) * CM_J / 1e3, 3))           # 0.655 kJ/mol
harm = 0.5 * (2 * CONS["HD"]["omega_e"] - CONS["H2"]["omega_e"] - CONS["D2"]["omega_e"])
val.add("s263-x-harm", fx(harm, 2))                               # 54.79
val.add("s263-x-zpepct", sig(100 * F(s_dE0x) / ZPE["H2"], 2))     # 2.5 percent of ZPE(H2)


def qrot_ns(m, T):
    """Rotational sum with nuclear-spin weights, divided by the total spin degeneracy (B_0, D)."""
    cc = CONS[m]
    B = cc["B_e"] - cc["alpha_e"] / 2
    Dd = cc["D_e_centrifugal"]
    ge, go, tot = SPIN[m]
    s, Fp = 0.0, -1.0
    for J in range(30):
        Fj = B * J * (J + 1) - Dd * (J * (J + 1)) ** 2
        if Fj <= Fp:          # the truncated term formula turns over (H2 near J = 25): stop
            break
        s += (ge if J % 2 == 0 else go) * (2 * J + 1) * math.exp(-HCK * Fj / T)
        Fp = Fj
    return s / tot


def qvib(m, T):
    cc = CONS[m]
    w, x, y = cc["omega_e"], cc["omega_e_x_e"], cc.get("omega_e_y_e", 0.0)

    def G(v):
        return w * (v + 0.5) - x * (v + 0.5) ** 2 + y * (v + 0.5) ** 3
    s, v = 0.0, 0
    while v < 40 and (v == 0 or G(v) > G(v - 1)):
        s += math.exp(-HCK * (G(v) - G(0)) / T)
        v += 1
    return s


def ex_terms(T):
    """ln K split into ln 4, translation + rotation mass terms, vibration, zero-point term."""
    tr = 1.5 * math.log(MASS["HD"] ** 2 / (MASS["H2"] * MASS["D2"]))
    rot = math.log(qrot_ns("HD", T) ** 2 / (qrot_ns("H2", T) * qrot_ns("D2", T))) - math.log(4)
    vib = math.log(qvib("HD", T) ** 2 / (qvib("H2", T) * qvib("D2", T)))
    zp = -HCK * dE0x / T
    return math.log(4), tr + rot, vib, zp


def lnK_ex(T):
    return sum(ex_terms(T))


T0 = 298.15
val.add("s263-x-T", fx(T0, 2))
f_tr = (MASS["HD"] ** 2 / (MASS["H2"] * MASS["D2"])) ** 1.5
f_rot = CONS["H2"]["B_e"] * CONS["D2"]["B_e"] / CONS["HD"]["B_e"] ** 2
f_vib_cl = CONS["H2"]["omega_e"] * CONS["D2"]["omega_e"] / CONS["HD"]["omega_e"] ** 2
s_ftr = val.add("s263-x-ftr", sig(f_tr, 4))            # 1.193
# rotational constants printed with the registry's digits, so the factor follows (flag N4)
s_B = {m: val.add(f"s263-x-B-{m}", sig(CONS[m]["B_e"], 5)) for m in MASS}   # 60.853, 45.655, 30.444
s_frot = val.add("s263-x-frot", sig(F(s_B["H2"]) * F(s_B["D2"]) / F(s_B["HD"]) ** 2, 3))   # 0.889
assert s_frot == sig(f_rot, 3)
s_fv = val.add("s263-x-fv", fx(qvib("HD", T0) ** 2 / (qvib("H2", T0) * qvib("D2", T0)), 3))   # 1.000
s_arg = val.add("s263-x-arg", sig(F(s_hck) * F(s_dE0x) / T0, 3))  # 0.264
s_zf = val.add("s263-x-zf", sig(math.exp(-F(s_arg)), 3))         # 0.768
K_fac = 4 * F(s_ftr) * F(s_frot) * F(s_fv) * F(s_zf)
s_Kfac = val.add("s263-x-Kfac", sig(K_fac, 3))                    # 3.26
K_full = math.exp(lnK_ex(T0))
s_Kfull = val.add("s263-x-K", sig(K_full, 3))                     # 3.26
assert s_Kfac == s_Kfull, (s_Kfac, s_Kfull)
val.add("s263-x-mH2", fx(MASS["H2"], 3))
val.add("s263-x-mHD", fx(MASS["HD"], 3))
val.add("s263-x-mD2", fx(MASS["D2"], 3))
for m in MASS:
    val.add(f"s263-x-w-{m}", sig(CONS[m]["omega_e"], 5))
s_fvcl = val.add("s263-x-fvcl", sig(f_vib_cl, 3))                 # 0.943
val.add("s263-x-prod", fx(f_tr * f_rot * f_vib_cl, 3))            # 1.000
assert fx(f_tr * f_rot * f_vib_cl, 3) == "1.000"
# measured (UCRL-52391, sector instrument)
MEAS = species("HD", "equilibrium_constant_measured_ucrl52391")
Km = MEAS["K1_sector"]
theta = MEAS["theta_C"]
T_meas = float(Decimal(str(theta)) + Decimal("273.15"))           # 298.55 K
s_Tm = val.add("s263-x-Tm", fx(T_meas, 1))                        # 298.6 K (one decimal, as the input)
val.add("s263-x-thm", fx(theta, 1))
val.add("s263-x-Kmlo", fx(min(Km), 2))
val.add("s263-x-Kmhi", fx(max(Km), 2))
s_Kmean = val.add("s263-x-Kmean", fx(sum(Km) / len(Km), 2))       # 3.27
val.add("s263-x-Kmunc", fx(MEAS["K1_sector_unc_1sigma"][0], 2))
s_KTm = val.add("s263-x-KTm", sig(math.exp(lnK_ex(T_meas)), 3))   # 3.26
# high temperatures
for T in (1000.0, 3000.0):
    val.add(f"s263-x-T{int(T)}", fx(T, 0))
    val.add(f"s263-x-K{int(T)}", sig(math.exp(lnK_ex(T)), 3))
# dry ice: the sublimation temperature at 1 atm, rounded as Section 4.2 prints it (flag N5)
s_T195 = val.add("s263-x-T195", sig(species("CO2", "T_sublimation_1atm"), 3))   # 195
assert s_T195 == earlier("ch04_02.tex", "s42-sub-T"), s_T195
val.add("s263-x-K195", sig(math.exp(lnK_ex(F(s_T195))), 3))
# Quick example: ln 4 limit; ratio of the room-temperature K to 4
val.add("s263-x-ln4", fx(math.log(4), 3))
val.add("s263-x-Rln4", fx(F(s_R) * math.log(4), 2))                 # J/K/mol, high-T reaction entropy
val.add("s263-x-Kpct", sig(100 * (1 - K_full / 4), 2))            # 18 percent below 4
# ortho/para check that the high-T rotational factor is fine at 298 K
assert abs(4 * f_tr * f_rot * math.exp(-HCK * dE0x / T0) / K_full - 1) < 0.003

# Where the count balances the energy: ln(count) at 1000 K and the temperature of K = 1
val.add("s263-k1-lncount", fx(math.log(s_count), 1))              # 12.2 (from the printed count)
lo_t, hi_t = 1000.0, 2000.0
for _ in range(80):
    mid = 0.5 * (lo_t + hi_t)
    lo_t, hi_t = (mid, hi_t) if lnK_I2(mid) < 0 else (lo_t, mid)
val.add("s263-k1-T", sig(0.5 * (lo_t + hi_t), 3))                  # computed K = 1
TJ = sorted(T for T in JI2 if 1000 <= T <= 2000)
for T1, T2 in zip(TJ[:-1], TJ[1:]):
    if lnK_I2_tab(T1) < 0 <= lnK_I2_tab(T2):
        u = lnK_I2_tab(T1) / (lnK_I2_tab(T1) - lnK_I2_tab(T2))
        T_k1tab = 1 / (1 / T1 + u * (1 / T2 - 1 / T1))
val.add("s263-k1-Ttab", sig(T_k1tab, 3))
val.add("s263-k1-ratio", sig(dE0I / (R * F(dict(val.items)["s263-k1-T"])), 3))   # Delta E0/RT at K = 1
_v = dict(val.items)
sci("s263-co-q", F(_v["s263-co-qT-m"]) * 10 ** int(_v["s263-co-qT-e"])
    * F(_v["s263-co-qR"]) * F(_v["s263-co-qV"]), 3)   # from the printed factors

# ---------------------------------------------------------------------------------------------
# K and temperature: Delta_r H(T) of the iodine dissociation from the molecules
# ---------------------------------------------------------------------------------------------
T_H = 1000.0
s_RTk = val.add("s263-h-RT", sig(R * T_H / 1e3, 4))                # 8.314 (v2: full R, as the Example)
s_tr = val.add("s263-h-tr", fx(1.5 * F(s_RTk), 2))                  # 3/2 RT = 12.47
uvib = R * F(s_ThV) / (math.exp(F(s_ThV) / T_H) - 1) / 1e3
s_uv = val.add("s263-h-uv", fx(uvib, 2))                            # 7.10
uel = 2 * R * T_H ** 2 * (HCK * split_I / T_H ** 2) * 2 * math.exp(-HCK * split_I / T_H) / qE_we / 1e3
assert uel < 0.01
s_dH = val.add("s263-h-dH", fx(F(s_dE0I) + F(s_tr) - F(s_uv), 1))   # 154.2
dH_tab = 2 * JI[T_H]["dHf"] - JI2[T_H]["dHf"]
s_dHt = val.add("s263-h-dHtab", fx(dH_tab, 1))
assert s_RTk == s_RT                                                # the text prints RT once, 8.314
val.add("s263-h-pct", sig(100 * F(s_dH) * 1e3 / (F(s_R) * T_H ** 2), 2))    # percent per kelvin
val.add("s263-dec", "0.01")                                         # kJ/mol kept in the exponent                         # classical limit RT
# slope of the computed ln K against 1/T at 1000 K (numerical), as Delta_r H
d = 1.0
slope = (lnK_I2(T_H + d) - lnK_I2(T_H - d)) / (1 / (T_H + d) - 1 / (T_H - d))
assert abs(-R * slope / 1e3 - (dE0I / 1e3 + 1.5 * R * T_H / 1e3 - uvib)) < 0.05

# the exchange: Delta_r H at 298.15 K from the slope of the full ln K, and percent per kelvin
dT = 0.5
slx = (lnK_ex(T0 + dT) - lnK_ex(T0 - dT)) / (2 * dT)
val.add("s263-x-dH", sig(R * T0 ** 2 * slx / 1e3, 2))               # kJ/mol
val.add("s263-x-pct", sig(100 * slx, 2))                           # percent per kelvin

# ---------------------------------------------------------------------------------------------
# In practice: the calcite-water oxygen-isotope thermometer
# ---------------------------------------------------------------------------------------------
CAL = DATA["materials"]["calcite_water_18O_daeron2019"]["fractionation_equation"]["value"]
A_cal, B_cal = CAL["A"], CAL["B"]
TH_C = 20                                                           # deg C, the paper's reference
T_cal = float(Decimal(TH_C) + Decimal("273.15"))
T_cal = round(T_cal)                                                # 293 K, decimals of the input
val.add("s263-ip-th", str(TH_C))
val.add("s263-ip-T", str(T_cal))
val.add("s263-ip-enr", sig(A_cal * 1000 / T_cal + B_cal, 2))        # 31 per thousand
s_sl = val.add("s263-ip-slope", sig(A_cal * 1000 / T_cal ** 2, 2))  # 0.20 per thousand per K
assert s_sl == fx(CAL["sensitivity_per_K_at_20C"], 2)
HIST = DATA["history"]["urey-1947-carbonate-thermometry"]
assert "1947" in HIST["statement"]
val.add("s263-ip-year", "1947")

# ---------------------------------------------------------------------------------------------
# Figure 1: ln K of I2 <=> 2 I against 1000 K/T, computed line and JANAF points
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XS = 1000.0
Tl = np.linspace(TFIG1[0], TFIG1[-1], 200)
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.plot(XS / Tl, [lnK_I2(T) for T in Tl], color=GARNET, lw=1.4, zorder=2)
TP = TFIG1[::2]
ax.plot([XS / T for T in TP], [lnK_I2_tab(T) for T in TP], "o", ms=4.0, mfc="white", mec=BLUE,
        mew=1.1, zorder=3)
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)), zorder=1)
XL1, YL1 = (0.35, 2.05), (-26, 8)
ax.text(0.40, -11.0, "line: computed from\npartition functions", color=GARNET, fontsize=8, ha="left",
        va="center")
ax.text(0.40, -17.5, "circles: tabulated\n(JANAF)", color=BLUE, fontsize=8, ha="left", va="center")
ax.set_xlim(*XL1)
ax.set_ylim(*YL1)
ax.set_xlabel("Inverse temperature, 1000 K/$T$")
ax.set_ylabel("Equilibrium constant, ln $K$")
top = ax.secondary_xaxis("top", functions=(lambda x: x, lambda x: x))
TT = [500, 700, 1000, 1500, 2500]
top.set_xticks([XS / T for T in TT])
top.set_xticklabels([str(T) for T in TT])
top.set_xlabel("Temperature, $T$/K")
top.tick_params(direction="in", color=SLATE, labelcolor=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch26_03_iodine." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch26_03_iodine.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "1000 K/T", "ln K, computed from partition functions",
                "ln K, tabulated (JANAF)"])
    for T in TFIG1:
        w.writerow([fx(T, 0), fx(XS / T, 4), fx(lnK_I2(T), 3), fx(lnK_I2_tab(T), 3)])
val.add("s263-f1-alt", (
    "Graph of ln K for iodine dissociation against 1/T: a line computed from partition functions "
    f"runs through the tabulated points over {sig(lnK_I2_tab(TFIG1[-1]) - lnK_I2_tab(TFIG1[0]), 2)} units of ln K."))
assert len(val.items[-1][1]) <= 150
lo, hi = TFIG1[0], TFIG1[-1]
val.add("s263-f1-long", (
    f"The horizontal axis is the inverse temperature, 1000 kelvin divided by T, from {XL1[0]} to {XL1[1]}; a "
    f"second scale along the top gives the temperature, {', '.join(str(T) for T in TT[:-1])} and {TT[-1]} kelvin. The "
    f"vertical axis is the natural logarithm of the equilibrium constant K of I2(g) to 2 I(g), from "
    f"{um(str(YL1[0]))} to {YL1[1]}. A solid line computed from partition functions falls from {fx(lnK_I2(hi), 1)} at "
    f"{fx(hi, 0)} kelvin (left) to {um(fx(lnK_I2(lo), 1))} at {fx(lo, 0)} kelvin (right) and crosses "
    f"zero between 1400 and 1500 kelvin, nearly a straight line. Open circles, tabulated values every "
    f"200 kelvin, lie on the line within the width of the markers; the line is "
    f"{sig(100 * (dev[lo] - 1), 1)} percent high at {fx(lo, 0)} kelvin and "
    f"{sig(100 * (dev[hi] - 1), 2)} percent high at {fx(hi, 0)} kelvin. A dotted horizontal line "
    f"marks ln K = 0."))
# where ln K computed crosses zero
assert lnK_I2(1400) < 0 < lnK_I2(1500)

# ---------------------------------------------------------------------------------------------
# Figure 2: contributions to ln K of H2 + D2 <=> 2 HD
# ---------------------------------------------------------------------------------------------
Tg = np.geomspace(150, 3000, 160)
terms = np.array([ex_terms(T) for T in Tg])
fig, ax = plt.subplots(figsize=(3.25, 2.7))
ax.axhline(math.log(4), color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
ax.axhline(0, color=SLATEB, lw=0.5, zorder=1)
ax.plot(Tg, terms.sum(axis=1), color=GARNET, lw=1.5, zorder=3)
ax.plot(Tg, terms[:, 1], color=BLUE, lw=1.3, ls=(0, (5, 2)), zorder=2)
ax.plot(Tg, terms[:, 2], color=DGOLD, lw=1.3, ls=(0, (6, 2, 1.5, 2)), zorder=2)
ax.plot(Tg, terms[:, 3], color=NAVY, lw=1.5, ls=(0, (1.2, 1.6)), zorder=2)
Kmn = F(s_Kmean)
ax.errorbar([T_meas], [math.log(Kmn)],
            yerr=[[math.log(Kmn) - math.log(min(Km))], [math.log(max(Km)) - math.log(Kmn)]],
            fmt="s", ms=4.2, mfc="white", mec=GARNET, mew=1.1, ecolor=GARNET, elinewidth=0.9,
            capsize=2, zorder=4)
ax.set_xscale("log")
ax.set_xlim(150, 3000)
ax.set_ylim(-0.6, 1.65)
ax.set_xticks([200, 300, 500, 1000, 2000, 3000])
ax.set_xticklabels(["200", "300", "500", "1000", "2000", "3000"])
ax.minorticks_off()
ax.text(600, 1.47, "ln 4", color=SLATEB, fontsize=8, ha="left", va="bottom")
ax.text(1000, 1.22, "ln $K$ (sum)", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(330, 1.07, "measured", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(1100, 0.13, "translation + rotation", color=BLUE, fontsize=8, ha="center", va="bottom")
# below the zero line, where the dash-dot vibration line lies on it and the dotted line is far lower
ax.text(250, -0.035, "vibration", color=DGOLD, fontsize=8, ha="center", va="top")
ax.text(420, -0.42, "zero-point term", color=NAVY, fontsize=8, ha="left", va="center")
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Contribution to ln $K$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch26_03_exchange." + ext))
plt.close(fig)
TCSV = [150, 200, 250, 298.15, 400, 500, 700, 1000, 1500, 2000, 3000]
with open(os.path.join(FIG, "ch26_03_exchange.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "ln 4 (symmetry numbers)", "translation and rotation mass terms",
                "vibration term", "zero-point term", "ln K (sum)", "K",
                "measured ln K (open square, mean of three)", "measured ln K, lowest of three",
                "measured ln K, highest of three"])
    # the plotted measured point and its spread (PC-362) get their own row at their temperature
    for T in sorted(TCSV + [T_meas]):
        t = ex_terms(T)
        meas = ([fx(math.log(Kmn), 3), fx(math.log(min(Km)), 3), fx(math.log(max(Km)), 3)]
                if T == T_meas else ["", "", ""])
        w.writerow([fx(T, 2) if T in (298.15, T_meas) else str(T), fx(t[0], 4), fx(t[1], 4),
                    fx(t[2], 4).replace("-0.0000", "0.0000"),       # no negative zero (flag N12)
                    fx(t[3], 4), fx(sum(t), 4), fx(math.exp(sum(t)), 3)] + meas)
t150, t298, t3000 = ex_terms(150.0), ex_terms(T0), ex_terms(3000.0)
lnK3000 = sum(t3000)
near4 = "just below" if fx(lnK3000, 3) < fx(math.log(4), 3) else (
    "equal to" if fx(lnK3000, 3) == fx(math.log(4), 3) else "just above")
val.add("s263-f2-alt", (
    "Graph of the contributions to ln K of H2 + D2 to 2 HD against temperature: the zero-point term "
    "fades and ln K rises toward ln 4."))
assert len(val.items[-1][1]) <= 150
val.add("s263-f2-long", (
    f"The horizontal axis is the temperature on a logarithmic scale from 150 to 3000 kelvin; the "
    f"vertical axis is a contribution to ln K, from {MINUS}0.6 to 1.65. A dotted horizontal line marks "
    f"ln 4 = {fx(math.log(4), 3)}, the symmetry-number value, and a thin solid line marks zero. The "
    f"dashed translation and rotation line falls from {fx(t150[1], 3)} at 150 kelvin to "
    f"{fx(t298[1], 3)} at 298 kelvin and stays there. The dash-dot vibration line lies on zero up to "
    f"about 500 kelvin and falls to {um(fx(t3000[2], 2))} at 3000 kelvin. The dotted zero-point line rises from "
    f"{um(fx(t150[3], 2))} at 150 kelvin through {um(fx(t298[3], 2))} at 298 kelvin to "
    f"{um(fx(t3000[3], 2))} at 3000 kelvin. The solid line, ln K, the sum of all four, rises "
    f"from {fx(sum(t150), 2)} at 150 kelvin through {fx(sum(t298), 2)} at 298 kelvin to "
    f"{fx(lnK3000, 3)} at 3000 kelvin, {near4} ln 4. An open square at {s_Tm} kelvin, the mean of "
    f"three measurements, lies on it."))

# ---------------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------------
# P2 argon: G - H(0) at 298.15 K from q, against CODATA S and H(298.15) - H(0) = 5/2 RT
mAr = species("Ar", "molar_mass")
SAr = species("Ar", "S_298_g")
val.add("s263-p2-M", fx(mAr, 3))
lamAr = h / math.sqrt(2 * math.pi * mAr / 1000 / N_A * k_B * T0)
s_lAr = val.add("s263-p2-lam", sig(lamAr * 1e12, 5))              # 15.997 pm (v2: five figures,
s_kT0 = sci("s263-p2-kTp", k_B * T0 / P0, 5)                       # 4.1164 x 10^-26 m3, so they give q)
# v2 (PC-031, D24): full precision, rounded once (v1 chained the printed q, ln q and RT and
# printed -39.96 and -39.95 for the two routes instead of -39.97 and -39.96)
qAr = k_B * T0 / P0 / lamAr ** 3
s_qAr = sci("s263-p2-q", qAr, 4)                                    # 1.006 x 10^7
s_lnq = val.add("s263-p2-lnq", sig(math.log(qAr), 5))              # 16.124 (five figures: a log)
s_RT0 = val.add("s263-RT0", sig(F(s_R) * T0 / 1e3, 4))             # 2.479 kJ/mol
assert s_RT0 == earlier("ch05_03.tex", "s53-RT0"), s_RT0
G_ar = -R * T0 * math.log(qAr) / 1e3
s_GAr = val.add("s263-p2-G", fx(G_ar, 2))                           # -39.97
s_SAr = val.add("s263-p2-S", fx(SAr, 1))                            # 154.8, as Section 4.4 prints it
assert s_SAr == earlier("ch04_04.tex", "s44-tab-ar"), s_SAr
H_ar = 2.5 * R * T0 / 1e3
TS_ar = T0 * F(s_SAr) / 1e3                                         # with the 154.8 the item gives
s_HAr = val.add("s263-p2-H", fx(H_ar, 3))                           # 6.197
s_TS = val.add("s263-p2-TS", fx(TS_ar, 3))                          # 46.154
s_GArt = val.add("s263-p2-Gt", fx(H_ar - TS_ar, 2))                 # -39.96
assert fx(F(s_HAr) - F(s_TS), 2) == s_GArt and fx(-F(s_RT0) * F(s_lnq), 2) == s_GAr
assert sig(s_kT0 / (F(s_lAr) * 1e-12) ** 3, 4) == sig(qAr, 4)
assert abs(F(s_GAr) - F(s_GArt)) < 0.03

# P3 chlorine at a flame temperature
FL = DATA["materials"]["flat_flame_ch4_air"]["cars_temperatures_dlr"]["value"]
T_fl = float(max(r["T_CARS"] for r in FL))                          # 2100 K, flame 22
val.add("s263-p3-T", fx(T_fl, 0))
mCl = nuc("Cl-35")
ClC = species("Cl2", "diatomic_constants_X_huber_herzberg")
hf_Cl = species("Cl", "dHf_0_g_cccbdb")
s_hfCl = val.add("s263-p3-hf", fx(hf_Cl, 2))                       # 119.63
assert s_hfCl == earlier("ch22_03.tex", "s223-cl-dhf"), s_hfCl
s_dECl = val.add("s263-p3-dE0", fx(2 * F(s_hfCl), 2))               # 239.26
split_Cl = species("Cl", "energy_levels_asd")[1]["level"]
val.add("s263-p3-split", fx(split_Cl, 1))                          # 882.4 cm-1
val.add("s263-p3-mCl", fx(mCl, 2))
val.add("s263-p3-Be", sig(ClC["B_e"], 4))                          # 0.2440 cm-1
val.add("s263-p3-we", fx(ClC["omega_e"], 1))                       # 559.7 cm-1
# v2 (PC-031, D24): from the data the item prints (mass, B_e, omega_e, the doublet splitting,
# Delta_f H), every step at full precision and rounded once (v1 chained the printed factors and
# printed K = 1.19 for the full-precision 1.18); the factors print with four figures and the
# count and the Boltzmann factor with five, so that the printed steps reproduce one another
# (numbers flag N4, science flag S3)
mCl_i = F(fx(mCl, 2))
Be_i, we_i, sp_i = F(sig(ClC["B_e"], 4)), F(fx(ClC["omega_e"], 1)), F(fx(split_Cl, 1))
qtCl = qt(mCl_i, T_fl)
s_qtCl = sci("s263-p3-qt", qtCl, 5)                                  # 1.0844 x 10^9
qtr3 = qtCl ** 2 / qt(2 * mCl_i, T_fl)
s_qtr3 = sci("s263-p3-qtr", qtr3, 4)                                 # 3.834 x 10^8
assert sig(s_qtCl / 2 ** 1.5, 4) == sig(qtr3, 4)
qE3 = qe2(sp_i, T_fl)
s_qE3 = val.add("s263-p3-qE", fx(qE3, 3))                          # 5.093
ThR3 = HCK * Be_i
s_ThR3 = val.add("s263-p3-ThR", sig(ThR3, 4))                       # 0.3511 K
qR3 = T_fl / (2 * ThR3)
s_qR3 = val.add("s263-p3-qR", sig(qR3, 4))                          # 2991
ThV3 = HCK * we_i
s_ThV3 = val.add("s263-p3-ThV", sig(ThV3, 4))                       # 805.3 K
qV3 = 1 / (1 - math.exp(-ThV3 / T_fl))
s_qV3 = val.add("s263-p3-qV", sig(qV3, 4))                          # 3.140
RT3 = R * T_fl / 1e3
s_RT3 = val.add("s263-p3-RT", sig(RT3, 5))                          # 17.460 kJ/mol
x3 = F(s_dECl) / RT3
s_x3 = val.add("s263-p3-dERT", sig(x3, 5))                          # 13.703
assert sig(F(s_dECl) / F(s_RT3), 5) == s_x3
s_bf3 = sci("s263-p3-bf", math.exp(-x3), 5)                         # 1.1191 x 10^-6
cnt3 = qtr3 * qE3 ** 2 / (qR3 * qV3)
s_cnt3 = sci("s263-p3-count", cnt3, 5)                              # 1.0588 x 10^6
K3 = cnt3 * math.exp(-x3)
s_K3 = val.add("s263-p3-K", sig(K3, 3))                             # 1.18
assert sig(s_cnt3 * s_bf3, 3) == s_K3
assert abs(s_qtr3 * F(s_qE3) ** 2 / (F(s_qR3) * F(s_qV3)) / s_cnt3 - 1) < 2e-4
qCl_full = qt(mCl, T_fl) * qe2(split_Cl, T_fl)
qCl2_full = qt(2 * mCl, T_fl) * T_fl / (2 * HCK * ClC["B_e"]) * qv_h(ClC["omega_e"], T_fl)
K3_full = qCl_full ** 2 / qCl2_full * math.exp(-F(s_dECl) * 1e3 / (R * T_fl))
assert sig(K3_full, 3) == s_K3                                       # the registry constants agree
JCl = {r["T"]: r for r in species("Cl", "janaf_table_gas")}
JCl2 = {r["T"]: r for r in species("Cl2", "janaf_table_gas")}
K3t = 10 ** (2 * JCl[T_fl]["logKf"] - JCl2[T_fl]["logKf"])
val.add("s263-p3-Ktab", sig(K3t, 3))
val.add("s263-p3-c", sig(K3 + 4, 4))
val.add("s263-p3-x", sig(frac_diss(K3), 2))
val.add("s263-p3-xtab", sig(frac_diss(K3t), 2))
val.add("s263-p3-pop", sig(100 * 2 * math.exp(-HCK * split_Cl / T_fl) / qe2(split_Cl, T_fl), 2))

# P4 leaving out the iodine atoms' electronic factor (at the Worked example's 1000 K)
s_qE2 = val.add("s263-p4-qE2", fx(F(s_qE) ** 2, 2))                # 16.00
# v2 (numbers flag N5): from the full-precision K; the solution divides the Example K with a guard
# figure, 3.193 x 10^-3, so that the printed division gives the printed result
sci("s263-p4-K", K_we / qE_we ** 2, 3)                              # 2.00 x 10^-4
Kw4 = sci("s263-p4-Kw", K_we, 4)                                     # 3.193 x 10^-3
assert sig(Kw4 / F(s_qE2), 3) == sig(K_we / qE_we ** 2, 3)
val.add("s263-p4-g0", "4")

# P5 the exchange at 500 K from the factors
T5 = 500.0
val.add("s263-p5-T", fx(T5, 0))
s_fv5 = val.add("s263-p5-fv", fx(qvib("HD", T5) ** 2 / (qvib("H2", T5) * qvib("D2", T5)), 3))
s_arg5 = val.add("s263-p5-arg", sig(F(s_hck) * F(s_dE0x) / T5, 3))
s_zf5 = val.add("s263-p5-zf", sig(math.exp(-F(s_arg5)), 3))
K5 = 4 * F(s_ftr) * F(s_frot) * F(s_fv5) * F(s_zf5)
s_K5 = val.add("s263-p5-K", sig(K5, 3))
s_K5f = val.add("s263-p5-Kfull", sig(math.exp(lnK_ex(T5)), 3))
assert abs(F(s_K5) - F(s_K5f)) <= 0.011
# (b) equal amounts of H2 and D2: xi of each consumed, 2 xi of HD, K = (2 xi)^2/(1 - xi)^2,
# so 2 xi/(1 - xi) = sqrt(K) and the fraction of molecules that is HD is 2 xi/2 = xi
s_rK5 = val.add("s263-p5-rK", sig(math.sqrt(F(s_K5)), 4))
val.add("s263-p5-xi", sig(F(s_rK5) / (2 + F(s_rK5)), 3))

# P6 D_e in place of D_0 for iodine at 1000 K
zpe_I2 = 0.5 * we_I2 - 0.25 * wx_I2
s_zI = val.add("s263-p6-zpe", fx(zpe_I2, 1))                       # 107.1 cm-1
s_zIk = val.add("s263-p6-zpekJ", fx(F(s_zI) * CM_J / 1e3, 3))      # 1.281 kJ/mol
s_dl = val.add("s263-p6-dln", fx(F(s_zIk) / F(s_RT), 3))           # 0.154
val.add("s263-p6-f", fx(math.exp(-F(s_dl)), 3))                    # 0.857
val.add("s263-p6-pct", sig(100 * (1 - math.exp(-F(s_dl))), 2))     # 14 percent
val.add("s263-p6-cmJ", sig(CM_J, 4))                                # 11.96 J/mol per cm-1

# C1 Delta_r H and Delta_r S of iodine dissociation from the computed K
T1c, T2c = 900.0, 1100.0
val.add("s263-c1-T1", fx(T1c, 0))
val.add("s263-c1-T2", fx(T2c, 0))
s_l1 = val.add("s263-c1-ln1", fx(lnK_I2(T1c), 3))
s_l2 = val.add("s263-c1-ln2", fx(lnK_I2(T2c), 3))
s_dl12 = val.add("s263-c1-dln", fx(F(s_l2) - F(s_l1), 3))
dinv = 1 / T2c - 1 / T1c
m_d, e_d = mant_exp(abs(dinv), 4)
val.add("s263-c1-dinv-m", m_d)
val.add("s263-c1-dinv-e", str(e_d))
dinv_p = -F(m_d) * 10 ** e_d
# v2 (PC-031, D24): full precision, rounded once (v1 took ln of the Example's printed K and
# chained the printed values)
H_c1 = -R * (lnK_I2(T2c) - lnK_I2(T1c)) / dinv / 1e3                       # kJ/mol
G_c1 = -R * T_WE * lnK_I2(T_WE) / 1e3                                       # Delta_r G at 1000 K
s_Hc = val.add("s263-c1-H", fx(H_c1, 1))                                    # kJ/mol
s_l1000 = val.add("s263-c1-ln", fx(lnK_I2(T_WE), 3))
s_G1000 = val.add("s263-c1-G", fx(G_c1, 2))
s_Sc = val.add("s263-c1-S", fx((H_c1 - G_c1) * 1e3 / T_H, 1))              # J/K/mol
S_tab = 2 * JI[T_H]["S"] - JI2[T_H]["S"]
val.add("s263-c1-Stab", fx(S_tab, 1))
val.add("s263-c1-SI", fx(JI[T_H]["S"], 3))
val.add("s263-c1-SI2", fx(JI2[T_H]["S"], 3))
assert abs(F(s_Sc) - S_tab) < 1.5, (s_Sc, S_tab)

# C2 16O18O in air: 16O2 + 18O2 <=> 2 16O18O at 298.15 K by reduced-mass scaling
O2C = species("O2", "diatomic_constants_X_huber_herzberg")
m16, m18 = nuc("O-16"), nuc("O-18")
f18 = DATA["nuclides"]["O-18"]["isotopic_composition"]["value"]


def red(a, b):
    return a * b / (a + b)


mu = {"66": red(m16, m16), "68": red(m16, m18), "88": red(m18, m18)}
mO = {"66": 2 * m16, "68": m16 + m18, "88": 2 * m18}
w66, x66, B66 = O2C["omega_e"], O2C["omega_e_x_e"], O2C["B_bracketed"]
w = {k: w66 * math.sqrt(mu["66"] / mu[k]) for k in mu}
xx = {k: x66 * mu["66"] / mu[k] for k in mu}
B = {k: B66 * mu["66"] / mu[k] for k in mu}
z = {k: 0.5 * w[k] - 0.25 * xx[k] for k in mu}
s_wO = val.add("s263-c2-w66", fx(w66, 1))
val.add("s263-c2-w68", fx(w["68"], 1))
val.add("s263-c2-w88", fx(w["88"], 1))
s_dEO = val.add("s263-c2-dE0", fx(2 * z["68"] - z["66"] - z["88"], 2))     # cm-1
s_ftrO = val.add("s263-c2-ftr", sig((mO["68"] ** 2 / (mO["66"] * mO["88"])) ** 1.5, 5))
s_frO = val.add("s263-c2-frot", sig(B["66"] * B["88"] / B["68"] ** 2, 5))
s_argO = val.add("s263-c2-arg", sig(F(s_hck) * F(s_dEO) / T0, 3))
s_zfO = val.add("s263-c2-zf", sig(math.exp(-F(s_argO)), 4))
qvO = {k: qv_h(w[k], T0) for k in mu}
s_fvO = val.add("s263-c2-fv", fx(qvO["68"] ** 2 / (qvO["66"] * qvO["88"]), 4))
KO = 4 * F(s_ftrO) * F(s_frO) * F(s_fvO) * F(s_zfO)
s_KO = val.add("s263-c2-K", sig(KO, 4))
val.add("s263-c2-f18", fx(f18, 5))
# equilibrium: fractions a (66), b (88), m (68); b + m/2 = f; a + b + m = 1; m^2 = K a b
lo_, hi_ = 0.0, 2 * f18
for _ in range(200):
    mm = 0.5 * (lo_ + hi_)
    bb = f18 - mm / 2
    aa = 1 - bb - mm
    if mm ** 2 - F(s_KO) * aa * bb > 0:
        hi_ = mm
    else:
        lo_ = mm
m68 = 0.5 * (lo_ + hi_)
val.add("s263-c2-m", sig(100 * m68, 3))                             # percent
val.add("s263-c2-mrand", sig(100 * 2 * f18 * (1 - f18), 3))        # random (K = 4)
val.add("s263-c2-b", sig((f18 - m68 / 2) * 1e6, 2))                # 18O2 in parts per million
val.add("s263-c2-clump", sig(100 * (4 / F(s_KO) - 1), 2))          # 18O2 above random, percent
val.add("s263-c2-wx", fx(x66, 3))
val.add("s263-c2-B", sig(B66, 5))
val.add("s263-c2-m16", fx(m16, 3))
val.add("s263-c2-m18", fx(m18, 3))
assert 3.9 < KO < 4.0

val.write()
