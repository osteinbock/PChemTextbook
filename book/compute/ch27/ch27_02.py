"""Section 27.2 Entropy of activation and isotope effects: every number, both figures, data.

Writes compute/out/ch27_02.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch27_02_zpe.{pdf,svg,csv} and
figures/ch27_02_temperature.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants k_B, N_A, h, c; standards.c_standard, p_standard
  kinetics.OH_CH4.arrhenius_jpl (A and E/R; one evaluation, as Sections 11.1 and 27.1)
  kinetics.F_CH4.arrhenius_jpl (P1)
  kinetics.N2O5_dissociation.kinf_iupac (P1, unimolecular)
  kinetics.OH_CH4.three_parameter_atkinson2003 and kinetics.OH_CD4.three_parameter_atkinson2003 (C1;
      one review for both, as the registry notes ask)
  kinetics.OH_C2H6.isotope_effect_atkinson2003 (the measured primary effect of the Worked example
      and Figure 2)
  kinetics.soybean_lipoxygenase.hu_2014_table1 (tunneling paragraph, P5)
  kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden (C2)
  species.CH4 and CD4 .vibrational_frequencies_cccbdb (measured fundamentals, band centers, not
      harmonic wavenumbers); species.H2O.vibrational_frequencies_cccbdb (P3)
  species.{O, H, CH4}.molar_mass; species.H2O ice and saturation enthalpies (C2)
  nuclides H-1, H-2, C-12, O-16 relative atomic masses
  materials.deutetrabenazine (entry; the two labels' half-lives, no ratio: registry note)
  materials.human_body.temperature_normal (P3)

Decisions on the registry check (work/ch25/flags_registry.json):
  N6  E_a = Delta-H + 2RT is checked here numerically, by differentiating ln k, with a concentration
      and with a pressure standard state: both give the same k and the same 2RT; only Delta-S and
      Delta-G depend on the standard state. The text says so.
  N8  locator only (Table 1 page of Atkinson 2003); no number affected.
  The other findings (N1-N5, N7, N9, N10) concern other sections' values; none is used here.
Values that earlier chapters print are recomputed here with the same keys and rounding and
asserted against book/compute/out (11.1, 10.5, 15.2, 22.5, 4.2).
Rounding: every chain of printed steps is computed from the rounded values it prints. Version 2
(PC-031, D24, formatting.md section 7): the zero-point chains (Example 27.2, the shared limit
function, P27.8-P27.10 and C27.4 of version 1) are carried at full precision and rounded once, and
the printed steps carry guard figures, each reproducing within one unit of its last figure.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()                        # J K-1 mol-1
KB, NA, H, C = const("k_B"), const("N_A"), const("h"), const("c")
KIN, MAT, NUC = DATA["kinetics"], DATA["materials"], DATA["nuclides"]
CSTD = DATA["standards"]["c_standard"]["value"]       # mol L-1 (exact, a convention)
PSTD = DATA["standards"]["p_standard"]["value"]       # bar or Pa, see below
assert DATA["standards"]["c_standard"]["unit"] == "mol L-1"
CM3_PER_L = 1000.0                        # definition
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, GOLDD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"
BOOK_OUT = os.path.join(ROOT, "..", "..", "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")

val = Values("ch27_02")


def printed(name, key):
    """A value that an earlier chapter prints, read from the book's compute output."""
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"\\opchemsetval\{%s\}\{(.*)\}\s*$" % re.escape(key), line)
            if m:
                return m.group(1)
    raise KeyError(key)


def rnd(x, n):
    return float(sig(x, n))


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add(key, x, n):
    s = sig(x, n)
    val.add(key, s)
    return float(s)


def add_sci(key, x, n):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def same(mine, book, key):
    assert mine == book, (key, mine, book)


def near_(a, b, n):
    """a and b agree within one unit of the n-th significant figure (a printed step)."""
    return abs(a - b) <= 1.0001 * 10 ** (math.floor(math.log10(abs(b))) - n + 1)


def chain_exp(key, num_p, den_p, x_full, res_p, nres):
    """Version 2 (PC-031, D24): print the exponent x of a step 'num/den = x, e^x = result'.

    x and the result are computed at full precision and rounded once; x is printed as the quotient of
    the printed inputs (numbers flag N3), with the fewest figures (3 to 5) for which it lies within
    one unit of its last figure of the unrounded x and e^x rounds to the printed result."""
    for n in (3, 4, 5):
        xs = sig(float(num_p) / float(den_p), n)
        ulp = 10 ** (math.floor(math.log10(abs(x_full))) - n + 1)
        if (abs(float(sig(x_full, n)) - float(xs)) <= 1.0001 * ulp
                and sig(math.exp(float(xs)), nres) == res_p):
            val.add(key, xs)
            return xs
    raise AssertionError((key, num_p, den_p, x_full, res_p))


# ---------------------------------------------------------------------------------------
# Common values
# ---------------------------------------------------------------------------------------
T = 298.0                                  # K, as Section 11.1 (its OH + CH4 and sucrose numbers)
same("298", printed("ch11_01", "s111-T"), "s111-T")
val.add("s272-T", "298")
Rp = add("s272-R", R, 4)                   # 8.314
RT = add("s272-RT", R * T / 1000, 4)       # 2.478 kJ mol-1
same(sig(R * T / 1000, 4), printed("ch11_01", "s111-RT"), "s111-RT")
kTh = add_sci("s272-kTh", KB * T / H, 3)   # 6.21e12 s-1
same(sci(KB * T / H, 3), (printed("ch11_01", "s111-kTh-m"), printed("ch11_01", "s111-kTh-e")),
     "s111-kTh")
val.add("s272-cstd", sig(CSTD, 1))         # 1 mol L-1
NAp = add_sci("s272-NA", NA, 4)            # 6.022e23
e2 = add("s272-e2", math.e ** 2, 4)        # 7.389
same(sig(math.e ** 2, 4), printed("ch13_02", "s132-p6-exb"), "s132-p6-exb")
CMJ = NA * H * C * 100                     # J mol-1 per cm-1, full precision (version 2, D24)
val.add("s272-cmJ", sig(CMJ, 5))           # 11.963, a guard figure for the printed steps (v1 11.96)
val.add("s272-cm3L", "1000")               # cm3 per L (definition; Section 10.1's conversion)
same("1000", printed("ch11_01", "s111-cm3L"), "s111-cm3L")

# ---------------------------------------------------------------------------------------
# Entry: the deuterated drug (two labels, two different measures: no ratio, registry note)
# ---------------------------------------------------------------------------------------
dd = MAT["deutetrabenazine"]
src = dd["metabolite_half_life_fda_label"]["source"]
year = re.search(r"Initial U\.S\. Approval: (\d{4})", src).group(1)
assert year == re.search(r"Initial U\.S\. Approval (\d{4})", dd["_name"]).group(1)
val.add("s272-drug-year", year)
hl = dd["metabolite_half_life_fda_label"]["value"]
val.add("s272-drug-d-lo", str(hl["total_HTBZ_low"]))
val.add("s272-drug-d-hi", str(hl["total_HTBZ_high"]))
ht = dd["tetrabenazine_metabolite_half_life_fda_label"]["value"]
val.add("s272-drug-h-lo", str(min(ht["alpha_HTBZ"], ht["beta_HTBZ"])))
val.add("s272-drug-h-hi", str(max(ht["alpha_HTBZ"], ht["beta_HTBZ"])))

# ---------------------------------------------------------------------------------------
# Quick example: Delta-S of OH + CH4 from its measured (JPL) A at 298 K
# ---------------------------------------------------------------------------------------
jpl = KIN["OH_CH4"]["arrhenius_jpl"]["value"]
A_oh = add_sci("s272-q-A", jpl["A"], 3)                  # 2.45e-12 cm3 molecule-1 s-1
same(sci(jpl["A"], 3), (printed("ch11_01", "s111-A-oh-m"), printed("ch11_01", "s111-A-oh-e")),
     "s111-A-oh")
EoR_oh = jpl["E_over_R"]
same(str(EoR_oh), printed("ch11_01", "s111-EoR-oh"), "s111-EoR-oh")
val.add("s272-q-EoR", str(EoR_oh))
A_L = add_sci("s272-q-AL", A_oh * NAp / CM3_PER_L, 3)    # 1.48e9 L mol-1 s-1
Sfac = add_sci("s272-q-Sfac", A_L * CSTD / (e2 * kTh), 3)  # 3.23e-5
lnS = add("s272-q-ln", math.log(Sfac), 4)                # -10.34
dS_oh = add("s272-q-dS", Rp * lnS, 3)                    # -86.0 J K-1 mol-1
val.add("s272-q-dS-mag", sig(-dS_oh, 3))

# the count read after the box: the relative translation lost, confined to the standard volume
M_O = species("O", "molar_mass")
M_H = species("H", "molar_mass")
M_OH = M_O + M_H
same(sig(M_OH, 5), printed("ch11_01", "s111-p7-MOH"), "s111-p7-MOH")
M_CH4 = species("CH4", "molar_mass")
mu_rel = M_OH * M_CH4 / (M_OH + M_CH4)                   # g mol-1
mu_p = add("s272-q-mu", mu_rel, 3)                       # 8.26 g mol-1
V0 = 1.0 / (CSTD * 1000 * NA)                            # m3 per molecule at c-standard
V0nm = add("s272-v0", V0 * 1e27, 3)                      # 1.66 nm3
Lam = H / math.sqrt(2 * math.pi * (mu_p / 1000 / NA) * KB * T)
Lam_pm = add("s272-q-lam", Lam * 1e12, 3)                # pm
count = add_sci("s272-q-count", V0nm / (Lam_pm / 1000) ** 3, 2)
add("s272-q-Str", Rp * math.log(count), 2)               # about 88 J K-1 mol-1
assert 0.8 < Rp * math.log(count) / (-dS_oh) < 1.2
# counted in full (Sackur-Tetrode form: the bracket's terms of order R, 3/2 R thermal + R from
# the change in the amount of gas), the relative translation loses more than the measured 86.0
Str5 = add("s272-q-Str5", Rp * (math.log(count) + 2.5), 3)   # 108 J K-1 mol-1
add("s272-q-back", Str5 - (-dS_oh), 2)                   # 22: what the other motions give back
assert Str5 > -dS_oh

# ---------------------------------------------------------------------------------------
# E_a = Delta-H + 2RT for a bimolecular gas reaction: numerical check (registry check N6)
# ---------------------------------------------------------------------------------------
dH_t, dSp_t = 10.0e3, -110.0               # J mol-1, J K-1 mol-1 (test values; any will do)
P0 = 1.0e5                                 # Pa (1 bar)
C0 = CSTD * 1000.0                         # mol m-3


def lnk_conc(t):
    """ln k (k in m3 mol-1 s-1) from a concentration standard state: k = (kT/h)(1/c0) K_c."""
    lnKp = -dH_t / (R * t) + dSp_t / R     # pressure standard state, constant Delta-H, Delta-S
    lnKc = lnKp + math.log(C0 * R * t / P0)  # Delta-nu = -1 (two molecules become one)
    return math.log(KB * t / H) - math.log(C0) + lnKc


def lnk_pres(t):
    """ln k from a pressure standard state: k = (kT/h)(RT/p0) K_p."""
    return math.log(KB * t / H) + math.log(R * t / P0) - dH_t / (R * t) + dSp_t / R


for t in (250.0, 298.0, 500.0, 1000.0):
    assert abs(lnk_conc(t) - lnk_pres(t)) < 1e-12        # one k, whatever the standard state
    dt = 1e-3
    for f in (lnk_conc, lnk_pres):
        Ea_num = R * t ** 2 * (f(t + dt) - f(t - dt)) / (2 * dt)
        assert abs(Ea_num - (dH_t + 2 * R * t)) < 1e-4 * R * t, (t, Ea_num)
    # Delta-S differs between the two standard states by R ln(c0 RT/p0); E_a does not
twoRT = add("s272-2RT", 2 * RT, 3)                       # 4.96 kJ mol-1
Ea_oh = R * EoR_oh / 1000
same(sig(Ea_oh, 3), printed("ch11_01", "s111-Emin-oh"), "s111-Emin-oh")
val.add("s272-ea-oh", sig(Ea_oh, 3))                     # 14.8 kJ mol-1
add("s272-ea-pct", 100 * twoRT / rnd(Ea_oh, 3), 2)       # 34%

# ---------------------------------------------------------------------------------------
# The primary isotope effect: zero-point limit for a C-H stretch (Worked example, Figure 1)
# ---------------------------------------------------------------------------------------
fch4 = {m["mode"]: m["fundamental"] for m in species("CH4", "vibrational_frequencies_cccbdb")}
fcd4 = {m["mode"]: m["fundamental"] for m in species("CD4", "vibrational_frequencies_cccbdb")}
nu_ch = fch4[1]                                          # 2917 cm-1, symmetric stretch (A1)
same(str(nu_ch), printed("ch22_05", "s225-t-ch-ch4-lo"), "s225-t-ch-ch4-lo")
val.add("s272-nu-ch", str(nu_ch))
val.add("s272-nu-ch-hi", str(fch4[3]))
same(str(fch4[3]), printed("ch22_05", "s225-t-ch-ch4-hi"), "s225-t-ch-ch4-hi")
mH = add("s272-mH", NUC["H-1"]["relative_atomic_mass"]["value"], 6)    # 1.00783
mD = add("s272-mD", NUC["H-2"]["relative_atomic_mass"]["value"], 6)    # 2.01410
same(sig(mH, 6), printed("ch15_03", "s153-hd-mh"), "s153-hd-mh")
same(sig(mD, 6), printed("ch15_03", "s153-hd-md"), "s153-hd-md")
mC = NUC["C-12"]["relative_atomic_mass"]["value"]
assert mC == 12
val.add("s272-mC", "12")                                 # exact (definition of the atomic mass unit)
mO = add("s272-mO", NUC["O-16"]["relative_atomic_mass"]["value"], 6)   # 15.9949
same(sig(mO, 6), printed("ch15_03", "s153-yt-mo"), "s153-yt-mo")
# Version 2 (PC-031, D24): the chain of Example 27.2 is carried at full precision and rounded once;
# the printed steps carry guard figures (2141.7, 775.3, 387.6, 11.963, 4.637) so that each step
# reproduces. v1 chained the rounded values (limit 6.72 at 293 K; now 6.71).
mu_ch = add("s272-mu-ch", mC * mH / (mC + mH), 4)        # 0.9297 u (printed)
mu_cd = add("s272-mu-cd", mC * mD / (mC + mD), 4)        # 1.725 u (printed)
mH_f = NUC["H-1"]["relative_atomic_mass"]["value"]       # registry values, not the printed six figures
mD_f = NUC["H-2"]["relative_atomic_mass"]["value"]
mO_f = NUC["O-16"]["relative_atomic_mass"]["value"]
mu_ch_f, mu_cd_f = mC * mH_f / (mC + mH_f), mC * mD_f / (mC + mD_f)
rmu = math.sqrt(mu_cd_f / mu_ch_f)                       # full precision
val.add("s272-rmu", sig(rmu, 4))                         # 1.362
assert sig(math.sqrt(mu_cd / mu_ch), 4) == sig(rmu, 4)
add("s272-r2", math.sqrt(mD / mH), 4)                    # 1.414, H against an immovable rest
nu_cd = nu_ch / rmu                                      # 2141.75 cm-1, full precision
val.add("s272-nu-cd", sig(nu_cd, 5))                     # 2141.7 (guard figure)
assert sig(nu_ch / float(sig(rmu, 4)), 5) == sig(nu_cd, 5)
nu_cd_meas = fcd4[1]                                     # 2109 cm-1, CD4 symmetric stretch
val.add("s272-nu-cd-meas", str(nu_cd_meas))
add("s272-nu-cd-pct", 100 * (nu_cd - nu_cd_meas) / nu_cd_meas, 2)  # 1.6%
add("s272-r-meas", nu_ch / nu_cd_meas, 4)                # 1.383
dnu = nu_ch - nu_cd
val.add("s272-dnu", sig(dnu, 4))                         # 775.3 cm-1
hdnu = dnu / 2
val.add("s272-hdnu", sig(hdnu, 4))                       # 387.6 cm-1
dzpe = hdnu * CMJ / 1000                                 # kJ mol-1, full precision
val.add("s272-dzpe", sig(dzpe, 4))                       # 4.637 (Example, P10)
assert sig(float(sig(hdnu, 4)) * float(sig(CMJ, 5)) / 1000, 4) == sig(dzpe, 4)
zpe_h = add("s272-zpe-h", nu_ch / 2 * CMJ / 1000, 3)     # 17.4 kJ mol-1
zpe_d = add("s272-zpe-d", nu_cd / 2 * CMJ / 1000, 3)     # 12.8 kJ mol-1


def kie_limit(prefix, t, nT=3):
    """Zero-point limit exp(dZPE/RT) at temperature t; version 2 (D24): full precision, rounded
    once; the printed exponent reproduces from the printed dZPE and RT (chain_exp)."""
    rt = R * t / 1000
    val.add(prefix + "-RT", sig(rt, 4))
    lim_ = math.exp(dzpe / rt)
    res = sig(lim_, nT)
    val.add(prefix + "-kie", res)
    chain_exp(prefix + "-x", sig(dzpe, 4), sig(rt, 4), dzpe / rt, res, nT)
    return lim_


eth = KIN["OH_C2H6"]["isotope_effect_atkinson2003"]["value"]
Tw = float(eth["T_range"][0])                            # 293 K, the measured point
assert eth["T_range"][0] == 293
val.add("s272-w-T", "293")
kie_w = kie_limit("s272-w", Tw)                          # 6.72
meas = eth["kH_kD_293"]
val.add("s272-w-meas", sig(meas, 3))                     # 4.61
val.add("s272-w-meas-unc", sig(eth["kH_kD_293_uncertainty"], 2))   # 0.56
w_Em = add("s272-w-Emeas", R * Tw / 1000 * math.log(meas), 3)  # 3.72 kJ mol-1 (full, D24)
add("s272-w-pct", 100 * (R * Tw / 1000 * math.log(meas)) / dzpe, 2)   # 80%
nu_as = fch4[3]                                          # 3019 cm-1, antisymmetric stretch
nu_as_d = nu_as / rmu                                    # full precision (version 2, D24)
add("s272-as-nucd", nu_as_d, 4)                          # 2217
as_h = add("s272-as-hdnu", (nu_as - nu_as_d) / 2, 3)     # 401
as_z = (nu_as - nu_as_d) / 2 * CMJ / 1000
add("s272-as-dzpe", as_z, 3)                             # 4.80
as_x = as_z / (R * Tw / 1000)
add("s272-as-x", as_x, 4)
add("s272-as-kie", math.exp(as_x), 3)                    # 7.17
# "about 7": the limit at room temperature to one figure, the same from either stretch (lead, and
# the sentence after the antisymmetric check)
assert sig(kie_w, 1) == sig(math.exp(as_x), 1)
val.add("s272-lim-1", sig(kie_w, 1))                      # 7
Ty = 500.0                                               # K, the Your turn (a chosen condition)
val.add("s272-y-T", "500")
kie_y = kie_limit("s272-y", Ty)                          # 3.05

# measured temperature dependence (Figure 2)
val.add("s272-e-A", sig(eth["A_ratio"], 3))              # 1.01
val.add("s272-e-A-unc", sig(eth["A_ratio_uncertainty"], 1))  # 0.06
val.add("s272-e-B", str(eth["B"]))                       # 456 K
val.add("s272-e-Tlo", str(eth["T_range"][0]))
val.add("s272-e-Thi", str(eth["T_range"][1]))
e_RB = add("s272-e-RB", R * eth["B"] / 1000, 3)          # 3.79 kJ mol-1
add("s272-e-pct", 100 * e_RB / dzpe, 2)                  # 82%
lim_hi = kie_limit("s272-hi", float(eth["T_range"][1]))  # limit at 705 K
e_hi = add("s272-e-hi", eth["A_ratio"] * math.exp(eth["B"] / eth["T_range"][1]), 3)   # 1.93
e_lo = add("s272-e-lo", eth["A_ratio"] * math.exp(eth["B"] / eth["T_range"][0]), 3)   # 4.79
assert e_hi < lim_hi and e_lo < kie_w

# ---------------------------------------------------------------------------------------
# Tunneling: lipoxygenase against the limit (Section 15.2's printed numbers, asserted)
# ---------------------------------------------------------------------------------------
slo = KIN["soybean_lipoxygenase"]["hu_2014_table1"]["value"]
wt, dm = slo[0], slo[1]
same(str(wt["KIE_kcat"]), printed("ch15_02", "s152-slo-kie"), "s152-slo-kie")
same(str(wt["T_C"]), printed("ch15_02", "s152-slo-c"), "s152-slo-c")
T_slo = wt["T_C"] + 273.15
same(sig(T_slo, 3), printed("ch15_02", "s152-slo-T"), "s152-slo-T")
val.add("s272-slo-kie", str(wt["KIE_kcat"]))
val.add("s272-slo-c", str(wt["T_C"]))
val.add("s272-slo-T", sig(T_slo, 3))
lim_slo = kie_limit("s272-sl", rnd(T_slo, 3))           # 6.30 at 303 K (30 degC, as 15.2)
add("s272-slo-ratio", wt["KIE_kcat"] / lim_slo, 2)       # 13
need = add("s272-slo-need", rnd(R * rnd(T_slo, 3) / 1000, 4) * math.log(wt["KIE_kcat"]), 3)  # 11.1
assert need > 2 * dzpe
dmk = dm["KIE_kcat_30C_steady_state"]
same(str(dmk), printed("ch15_02", "s152-slo-dm-kie"), "s152-slo-dm-kie")
val.add("s272-p5-dm", str(dmk))
add("s272-p5-ratio", dmk / lim_slo, 3)                   # 116
# P5 (b): the zero-point difference the double mutant's effect would need without tunneling, and
# the C-H zero-point energy that would give it (the difference is the fraction 1 - 1/rmu of it)
need_dm = add("s272-p5-need", rnd(R * rnd(T_slo, 3) / 1000, 4) * math.log(dmk), 3)  # 16.6
p5frac = add("s272-p5-frac", 1 - 1 / rmu, 3)             # 0.266
p5z = add("s272-p5-zch", need_dm / p5frac, 3)            # 62.4 kJ mol-1
add("s272-p5-times", p5z / zpe_h, 2)                     # 3.6 times methane's 17.4
assert abs(p5frac * zpe_h - dzpe) < 0.05                 # the fraction reproduces the 4.64

# ---------------------------------------------------------------------------------------
# Figure 1: zero-point levels of C-H and C-D on a schematic profile
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    # Arial, with DejaVu Sans as the per-glyph fallback for ₀ and ⁻ (plain-text labels, no mathtext)
    "font.family": ["Arial", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
VB, VP, VW, XW, XR, XF = 40.0, -8.0, 50.0, 0.95, 1.2, 0.75   # schematic shape (no numbers on it)


def profile(x):
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    left = x < 0
    out[left] = VW * (x[left] / XW) ** 2
    up = (x >= 0) & (x <= XR)
    s = x[up] / XR
    out[up] = VB * (3 * s ** 2 - 2 * s ** 3)
    down = (x > XR) & (x <= XR + XF)
    t = (x[down] - XR) / XF
    out[down] = VB - (VB - VP) * (3 * t ** 2 - 2 * t ** 3)
    out[x > XR + XF] = VP
    return out


def crossings(e):
    xl = -XW * math.sqrt(e / VW)
    lo, hi = 0.0, 1.0                      # bisection for the right-hand crossing
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if VB * (3 * mid ** 2 - 2 * mid ** 3) < e:
            lo = mid
        else:
            hi = mid
    return xl, lo * XR


xs = np.linspace(-0.90, XR + XF + 0.45, 600)
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.plot(xs, profile(xs), color=SLATE, lw=1.2)
xlh, xrh = crossings(zpe_h)
xld, xrd = crossings(zpe_d)
ax.plot([xlh, xrh], [zpe_h, zpe_h], color=GARNET, lw=1.5)
ax.plot([xld, xrd], [zpe_d, zpe_d], color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot([XR - 0.16, XR + 0.16], [VB, VB], color=NAVY, lw=1.5)
XAD, XAH = xld + 0.05, xrh - 0.04          # arrows near the two ends of the levels
ax.plot([XAD - 0.04, XR - 0.16], [VB, VB], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.annotate("", xy=(XAD, VB), xytext=(XAD, zpe_d),
            arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=0.8, shrinkA=0, shrinkB=0,
                            mutation_scale=6))
ax.annotate("", xy=(XAH, VB), xytext=(XAH, zpe_h),
            arrowprops=dict(arrowstyle="<|-|>", color=GARNET, lw=0.8, shrinkA=0, shrinkB=0,
                            mutation_scale=6))
# plain-text labels (Unicode, no mathtext), both between the two arrows inside the well, at
# different heights, so that no label meets an arrow or the curve
ax.text(XAD + 0.04, 33.0, "Δ‡E₀(D)", color=BLUE, ha="left", va="center")
ax.text(XAH - 0.04, 24.0, "Δ‡E₀(H)", color=GARNET, ha="right", va="center")
ax.text(xlh - 0.08, zpe_h + 0.6, "C–H, v = 0", color=GARNET, ha="right", va="bottom")
ax.text(xld - 0.08, zpe_d - 0.6, "C–D, v = 0", color=BLUE, ha="right", va="top")
ax.text(XR, VB + 2.0, "complex, H and D", color=NAVY, ha="center", va="bottom")
ax.text(0.0, -3.0, "reactants", ha="center", va="top")
ax.text(XR + XF + 0.27, VP - 1.5, "products", ha="center", va="top")
ax.set_xlim(-1.85, XR + XF + 0.50)
ax.set_ylim(-14, 48)
ax.set_xticks([])
ax.set_yticks([0, zpe_d, zpe_h])
ax.set_yticklabels(["0", sig(zpe_d, 3), sig(zpe_h, 3)])
ax.set_xlabel("Reaction coordinate")
ax.set_ylabel("Molar energy/(kJ mol⁻¹)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch27_02_zpe." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch27_02_zpe.csv"), "w", newline="", encoding="utf-8") as fh_:
    w = csv.writer(fh_)
    w.writerow(["Level", "Wavenumber of the stretch/cm−1", "Zero-point energy/(kJ mol−1)"])
    w.writerow(["C–H stretch, v = 0", str(nu_ch), sig(zpe_h, 3)])
    w.writerow(["C–D stretch, v = 0", sig(nu_cd, 4), sig(zpe_d, 3)])
    w.writerow(["Difference", sig(dnu, 3), sig(dzpe, 3)])
alt1 = ("Energy profile with the C–D zero-point level lower in the reactant well than the C–H "
        "level and one shared complex level at the top.")
assert len(alt1) <= 150, len(alt1)
val.add("s272-fig1-alt", alt1)
long1 = (
    "A smooth schematic curve of energy along the reaction coordinate starts in a reactant well on "
    "the left, rises to a single top, and falls to a lower product level on the right; the curve "
    "itself carries no numbers. In the well, two horizontal lines mark the lowest vibrational levels "
    f"of the stretch: the solid C–H level at {sig(zpe_h, 3)} kilojoules per mole above the bottom "
    f"and the dashed C–D level lower, at {sig(zpe_d, 3)} kilojoules per mole. At the top one short "
    "line marks the level of the activated complex, the same for both isotopes because the stretch "
    "has become the motion over the pass. Vertical double arrows from each well level to the top "
    "mark the two barriers measured from the lowest levels; the arrow for deuterium is longer by "
    f"{sig(dzpe, 3)} kilojoules per mole.")
assert len(long1.split()) <= 150, len(long1.split())
val.add("s272-fig1-long", long1)

# ---------------------------------------------------------------------------------------
# Figure 2: temperature dependence, zero-point limit against the measured ethane effect
# ---------------------------------------------------------------------------------------
TT = np.linspace(240.0, 800.0, 300)
lim = np.exp(dzpe * 1000 / (R * TT))
TE = np.linspace(eth["T_range"][0], eth["T_range"][1], 200)
meas_line = eth["A_ratio"] * np.exp(eth["B"] / TE)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.semilogy(1000 / TT, lim, color=GARNET, lw=1.5)
ax.semilogy(1000 / TE, meas_line, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.errorbar([1000 / Tw], [meas], yerr=[[eth["kH_kD_293_uncertainty"]], [eth["kH_kD_293_uncertainty"]]],
            fmt="s", ms=3.5, color=BLUE, elinewidth=0.8, capsize=2)
ax.text(1.35, 4.2, "zero-point limit,\ncomputed", color=GARNET, ha="left", va="bottom")
ax.text(1000 / 330, 2.55, "ethane, measured\n(evaluated)", color=BLUE, ha="left", va="top")
ax.set_xlim(1.2, 4.25)
ax.set_ylim(1, 15)
ax.set_yticks([1, 2, 5, 10])
ax.set_yticklabels(["1", "2", "5", "10"])
ax.minorticks_off()
ax.set_xlabel("Inverse temperature, 1000 K/T")
ax.set_ylabel("Isotope effect, H/D ratio")
top = ax.secondary_xaxis("top", functions=(lambda u: 1000 / np.maximum(u, 1e-9),
                                           lambda u: 1000 / np.maximum(u, 1e-9)))
top.set_xticks([800, 500, 400, 300, 250])
top.set_xlabel("Temperature, T/K")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch27_02_temperature." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch27_02_temperature.csv"), "w", newline="", encoding="utf-8") as fh_:
    w = csv.writer(fh_)
    w.writerow(["T/K", "1000 K/T", "Zero-point limit (computed)", "Ethane, measured (evaluated fit)",
                "Ethane, measured point", "Uncertainty of the measured point"])
    for t in (240, 293, 350, 400, 450, 500, 600, 705, 800):
        e_ = eth["A_ratio"] * math.exp(eth["B"] / t) if eth["T_range"][0] <= t <= eth["T_range"][1] else None
        pt = (sig(meas, 3), sig(eth["kH_kD_293_uncertainty"], 2)) if t == Tw else ("", "")
        w.writerow([str(t), sig(1000 / t, 3), sig(math.exp(dzpe * 1000 / (R * t)), 3),
                    sig(e_, 3) if e_ else "", pt[0], pt[1]])
alt2 = ("Graph of the H/D isotope effect against inverse temperature: the measured ethane line falls "
        "on heating like the zero-point limit, and stays below it.")
assert len(alt2) <= 150, len(alt2)
val.add("s272-fig2-alt", alt2)
lim240, lim800 = math.exp(dzpe * 1000 / (R * TT[0])), math.exp(dzpe * 1000 / (R * TT[-1]))
long2 = (
    "The horizontal axis shows the inverse temperature, 1000 kelvin divided by T, from 1.2 to 4.25, "
    "with a top axis marking 800 to 250 kelvin; the vertical axis shows the ratio of the rate constants "
    "for hydrogen and deuterium on a logarithmic scale from 1 to 15. The solid computed zero-point "
    f"limit is a straight line that rises from {sig(lim800, 3)} at {TT[-1]:.0f} kelvin to "
    f"{sig(lim240, 3)} at {TT[0]:.0f} kelvin. The dashed measured line for ethane, drawn over the measured range from "
    f"{eth['T_range'][0]} to {eth['T_range'][1]} kelvin, is also straight and lies below it, from "
    f"{sig(e_hi, 3)} at {eth['T_range'][1]} kelvin to {sig(e_lo, 3)} at {eth['T_range'][0]} kelvin. "
    f"A square with an error bar marks the measured value {sig(meas, 3)} plus or minus "
    f"{sig(eth['kH_kD_293_uncertainty'], 2)} at {eth['T_range'][0]} kelvin.")
assert len(long2.split()) <= 150, len(long2.split())
val.add("s272-fig2-long", long2)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (a) N2O5 dissociation in the high-pressure limit (first order, no c-standard)
n5 = KIN["N2O5_dissociation"]["kinf_iupac"]["value"]
kinf = n5["C"] * (T / 300.0) ** n5["n"] * math.exp(-n5["E_over_R"] / T)
kinf_p = add_sci("s272-p1-kinf", kinf, 3)                # 6.90e-2 s-1
same(sci(kinf, 3), (printed("ch10_05", "s105-n5-kinf-m"), printed("ch10_05", "s105-n5-kinf-e")),
     "s105-n5-kinf")
Ea_n5 = add("s272-p1-Ea", R * (n5["E_over_R"] + n5["n"] * T) / 1000, 3)   # 92.4 kJ mol-1, as 10.4
same(sig(R * (n5["E_over_R"] + n5["n"] * T) / 1000, 3), printed("ch10_04", "s104-n5-Eaf"),
     "s104-n5-Eaf")
p1x = add("s272-p1-x", Ea_n5 / RT, 4)                    # 37.29
p1ex = add_sci("s272-p1-ex", math.exp(p1x), 3)           # 1.55e16
p1A = add_sci("s272-p1-A", kinf_p * p1ex, 3)             # 1.07e15 s-1
ekTh = add_sci("s272-ekTh", math.e * kTh, 3)             # 1.69e13 s-1
p1f = add("s272-p1-f", p1A / ekTh, 3)                    # 63.3
add("s272-p1-dS", Rp * math.log(p1f), 3)                 # 34.5 J K-1 mol-1
# P1 (b) F + CH4 (bimolecular)
fj = KIN["F_CH4"]["arrhenius_jpl"]["value"]
A_f = add_sci("s272-p1-Af", fj["A"], 2)                  # 1.6e-10
same(sci(fj["A"], 2), (printed("ch11_01", "s111-A-fch4-m"), printed("ch11_01", "s111-A-fch4-e")),
     "s111-A-fch4")
A_fL = add_sci("s272-p1-AfL", A_f * NAp / CM3_PER_L, 2)  # 9.6e10 L mol-1 s-1
p1ff = add_sci("s272-p1-ff", A_fL * CSTD / (e2 * kTh), 2)
add("s272-p1-dSf", Rp * math.log(p1ff), 2)               # about -60 J K-1 mol-1

# P2 Delta-H and Delta-G of OH + CH4 from E_a, and k back from Eyring
# Version 2 (PC-031, D24): carried at full precision from the item's inputs, E_a = R x 1775 K and the
# stated entropy of activation, -86.0 J K-1 mol-1, and rounded once (v1 chained 14.8, 9.8, -25.6 and
# 35.4 and printed k = 6.41e-15; now 6.35e-15). The printed steps carry guard figures (E_a 14.76,
# T dS -25.63, dG 35.43, k 3.826e6 L mol-1 s-1); each step reproduces within one unit of its last
# printed figure.
Ea2 = Ea_oh                                              # 14.758 kJ mol-1, full precision
val.add("s272-p2-Ea", sig(Ea2, 4))                       # 14.76 (step)
RTf = R * T / 1000
dH2 = Ea2 - 2 * RTf
add("s272-p2-dH", dH2, 3)                                # 9.80 kJ mol-1
assert sig(float(sig(Ea2, 4)) - twoRT, 3) == sig(dH2, 3)
add("s272-p2-dH1", Ea2 - RTf, 3)                         # 12.3 (the first-order rule, wrong here)
TdS2 = T * dS_oh / 1000                                  # the item states dS = -86.0 (s272-q-dS)
val.add("s272-p2-TdS", sig(TdS2, 4))                     # -25.63 kJ mol-1
dG2 = dH2 - TdS2
val.add("s272-p2-dG", sig(dG2, 4))                       # 35.43 kJ mol-1
x2 = dG2 / RTf
val.add("s272-p2-x", sig(x2, 4))                         # 14.30
f2 = math.exp(-x2)
add_sci("s272-p2-f", f2, 3)
k2L_f = KB * T / H / CSTD * f2                           # L mol-1 s-1, full precision
# the step value is the one the printed step gives, 6.21e12 x e^-14.30 (numbers flag N3: 3.825e6;
# the unrounded value is 3.8258e6); both lead to the printed 6.35e-15
k2L = add_sci("s272-p2-kL", kTh / CSTD * math.exp(-float(sig(x2, 4))), 4)   # 3.825e6 (step)
assert near_(k2L, k2L_f, 4)
k2c = add_sci("s272-p2-kc", k2L_f * CM3_PER_L / NA, 3)   # 6.35e-15 cm3 molecule-1 s-1


near = near_
assert near(float(sig(dH2, 3)) - float(sig(TdS2, 4)), float(sig(dG2, 4)), 4)
assert near(float(sig(dG2, 4)) / float(sig(RTf, 4)), float(sig(x2, 4)), 4)
assert near(kTh / CSTD * math.exp(-float(sig(x2, 4))), k2L, 4)
assert near(k2L * CM3_PER_L / NAp, k2c, 3)
k298 = KIN["OH_CH4"]["k_298_jpl"]["value"]
add_sci("s272-p2-kmeas", k298, 2)                        # 6.3e-15
same(sci(k298, 2), (printed("ch11_01", "s111-k-oh-m"), printed("ch11_01", "s111-k-oh-e")),
     "s111-k-oh")
assert abs(k2c / k298 - 1) < 0.03

# P3 O-H against O-D at body temperature (water's symmetric stretch, a measured fundamental)
fh2o = {m["mode"]: m["fundamental"] for m in species("H2O", "vibrational_frequencies_cccbdb")}
nu_oh = fh2o[1]
val.add("s272-p3-nuoh", str(nu_oh))                      # 3657 cm-1
Tb_c = MAT["human_body"]["temperature_normal"]["value"]
val.add("s272-p3-c", str(Tb_c))
Tb = add("s272-p3-T", Tb_c + 273.15, 3)                  # 310 K (input in whole degrees)
same(sig(Tb_c + 273.15, 3), printed("ch08_03", "s83-Tbody"), "s83-Tbody")
# Version 2 (PC-031, D24): full precision, rounded once (v1 chained 995, 498 and printed 5.96 kJ/mol
# and the exponent 2.313; now 5.95 and 2.31); the steps carry guard figures (2662.3, 497.3, 11.963)
mu_oh = add("s272-p3-muoh", mO * mH / (mO + mH), 4)      # 0.9481
# numbers flag N1: mu(O-D) and the ratio carry a guard figure (1.7888, 1.3736), so that the printed
# steps 1.7888/0.9481 and 3657/1.3736 give the printed 1.3736 and 2662.3
mu_od_f = mO_f * mD_f / (mO_f + mD_f)
val.add("s272-p3-muod", sig(mu_od_f, 5))                 # 1.7888
r3 = math.sqrt(mu_od_f / (mO_f * mH_f / (mO_f + mH_f)))
val.add("s272-p3-r", sig(r3, 5))                         # 1.3736
assert sig(math.sqrt(float(sig(mu_od_f, 5)) / mu_oh), 5) == sig(r3, 5)
nu_od = nu_oh / r3
val.add("s272-p3-nuod", sig(nu_od, 5))                   # 2662.3 (guard figure)
assert sig(nu_oh / float(sig(r3, 5)), 5) == sig(nu_od, 5)
d3 = nu_oh - nu_od
add("s272-p3-dnu", d3, 4)                                # 994.7
h3 = d3 / 2
val.add("s272-p3-hdnu", sig(h3, 4))                      # 497.3
z3 = h3 * CMJ / 1000
add("s272-p3-dzpe", z3, 3)                               # 5.95
assert sig(float(sig(h3, 4)) * float(sig(CMJ, 5)) / 1000, 3) == sig(z3, 3)
rt3 = R * Tb / 1000
val.add("s272-p3-RT", sig(rt3, 4))                       # 2.577
same(sig(R * Tb / 1000, 4), printed("ch08_03", "s83-RT310"), "s83-RT310")
x3 = z3 / rt3
kie3 = sig(math.exp(x3), 3)
val.add("s272-p3-kie", kie3)                             # 10.1
chain_exp("s272-p3-x", sig(z3, 3), sig(rt3, 4), x3, kie3, 3)

# P4 (Math skill) the limit at two temperatures and their ratio
# chosen conditions: the cold upper troposphere (about 220 K) and air near the ground (300 K)
T1p4, T2p4 = 220.0, 300.0
val.add("s272-p4-T1", "220")
val.add("s272-p4-T2", "300")
# Version 2 (PC-031, D24): the two limits at full precision and printed with four figures, so that
# their printed ratio gives the ratio from unrounded limits (v1 divided the three-figure limits and
# printed 1.96 against 1.97 from the exponential form; now 1.97 both ways)
k_t1 = kie_limit("s272-p4a", T1p4, 4)                    # 12.62
k_t2 = kie_limit("s272-p4b", T2p4, 4)                    # 6.417
rdir = add("s272-p4-ratio-direct", k_t1 / k_t2, 3)
assert sig(float(sig(k_t1, 4)) / float(sig(k_t2, 4)), 3) == sig(rdir, 3)
zr_f = dzpe * 1000 / R
zr = add("s272-p4-zR", zr_f, 3)                          # 558 K
inv = add_sci("s272-p4-inv", 1 / T1p4 - 1 / T2p4, 4)     # 1.212e-3 K-1
px_f = zr_f * (1 / T1p4 - 1 / T2p4)
px = add("s272-p4-x", px_f, 3)
assert sig(zr * inv, 3) == sig(px_f, 3)
rexp = add("s272-p4-ratio", math.exp(px_f), 3)
assert sig(math.exp(px), 3) == sig(rexp, 3) == sig(rdir, 3)   # the same ratio both ways

# P6 a standard concentration of 1 mol m-3
val.add("s272-p6-cm3", "1")                              # 1 mol m-3, the alternative scale
add("s272-p6-cnew", CSTD / 1000, 1)                      # 0.001 mol L-1
RL = add("s272-p6-Rln", Rp * math.log(1000), 3)          # 57.4
add("s272-p6-dS", dS_oh - RL, 4)                         # -143.4

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 OH + CH4 against OH + CD4 (one review for both)
a1 = KIN["OH_CH4"]["three_parameter_atkinson2003"]["value"]
a4 = KIN["OH_CD4"]["three_parameter_atkinson2003"]["value"]
val.add("s272-c1-C1-m", sci(a1["C"], 3)[0]); val.add("s272-c1-C1-e", sci(a1["C"], 3)[1])
val.add("s272-c1-n1", sig(a1["n"], 3)); val.add("s272-c1-D1", str(a1["D"]))
val.add("s272-c1-C4-m", sci(a4["C"], 3)[0]); val.add("s272-c1-C4-e", sci(a4["C"], 3)[1])
val.add("s272-c1-n4", str(a4["n"])); val.add("s272-c1-D4", str(a4["D"]))
val.add("s272-c1-T4lo", str(a4["T_range"][0])); val.add("s272-c1-T4hi", str(a4["T_range"][1]))
c1_dnu = nu_ch - nu_cd_meas
val.add("s272-c1-dnu", str(c1_dnu))                      # 808
# Version 2 (PC-031, D24): full precision, rounded once (v1 chained 4.83 kJ/mol and printed the
# limits 7.02 and 4.27, now 7.03 and 4.28; the zero-point step carries a guard figure, 4.833)
c1_h = add("s272-c1-hdnu", c1_dnu / 2, 3)                # 404 (exact)
c1_z = c1_dnu / 2 * CMJ / 1000                           # kJ mol-1, full precision
val.add("s272-c1-dzpe", sig(c1_z, 4))                    # 4.833
for tag, t in (("a", 298.0), ("b", 400.0)):
    val.add(f"s272-c1{tag}-T", sig(t, 3))
    rt_ = R * t / 1000
    val.add(f"s272-c1{tag}-RT", sig(rt_, 4))
    lim_ = sig(math.exp(c1_z / rt_), 3)
    val.add(f"s272-c1{tag}-lim", lim_)
    chain_exp(f"s272-c1{tag}-x", sig(c1_z, 4), sig(rt_, 4), c1_z / rt_, lim_, 3)
    kh_ = a1["C"] * t ** a1["n"] * math.exp(-a1["D"] / t)
    kd_ = a4["C"] * t ** a4["n"] * math.exp(-a4["D"] / t)
    # numbers flag N2: the two rate constants carry a guard figure, so that their printed ratio
    # gives the printed ratio (v1 three figures; 3.41/0.825 gave 4.13 against 4.14 unrounded)
    add_sci(f"s272-c1{tag}-kh", kh_, 4)
    add_sci(f"s272-c1{tag}-kd", kd_, 4)
    assert sig(float(sci(kh_, 4)[0]) / float(sci(kd_, 4)[0])
               * 10 ** (int(sci(kh_, 4)[1]) - int(sci(kd_, 4)[1])), 3) == sig(kh_ / kd_, 3)
    rat_ = add(f"s272-c1{tag}-ratio", kh_ / kd_, 3)      # from the unrounded rate constants
    # the printed step (ratio of the printed rate constants) agrees within one unit of the last figure
    assert near(float(sci(kh_, 3)[0]) / float(sci(kd_, 3)[0])
                * 10 ** (int(sci(kh_, 3)[1]) - int(sci(kd_, 3)[1])), rat_, 3)
assert sig(a1["k_298"] / a4["k_298"], 3) == "6.99"
u1 = re.search(r"\+/- (\d+)%", KIN["OH_CH4"]["three_parameter_atkinson2003"]["conditions"]).group(1)
u4 = re.search(r"\+/- (\d+)%", KIN["OH_CD4"]["three_parameter_atkinson2003"]["conditions"]).group(1)
assert u1 == u4
val.add("s272-c1-unc1", u1)                              # 20% each at 298 K
add("s272-c1-unc", math.sqrt(2) * float(u1), 2)          # about 28% for the ratio

# C2 sucrose read as a count (Section 11.1's numbers, asserted)
suc = KIN["sucrose_hydrolysis"]["uncatalyzed_wolfenden"]["value"][0]
assert suc["compound"] == "sucrose"
CAL = DATA["standards"]["cal_th"]["value"]
dS_suc = suc["TdS_act_25C"] * CAL * 1000 / T             # J K-1 mol-1, as 11.1 (T = 298 K)
same(sig(dS_suc, 3), printed("ch11_01", "s111-q-dS"), "s111-q-dS")
dSs = add("s272-c2-dS", dS_suc, 3)                       # -57.6
val.add("s272-c2-dS-mag", sig(-dSs, 3))
c2x = add("s272-c2-x", dSs / Rp, 4)                      # -6.928
c2f = add_sci("s272-c2-f", math.exp(c2x), 2)             # 9.8e-4
same(sci(math.exp(c2x), 2), (printed("ch11_01", "s111-q-Sfac-m"), printed("ch11_01", "s111-q-Sfac-e")),
     "s111-q-Sfac")
add("s272-c2-inv", 1 / c2f, 2)                           # 1000
w_ = species("H2O", "saturation_enthalpies")[0]
assert abs(w_["T"] - 273.16) < 1e-9
dfusH = (w_["h_liquid"] * 1000 - species("H2O", "ice_enthalpy_triple_point")
         * species("H2O", "molar_mass") / 1000)          # J mol-1
dfusS = dfusH / 273.15
same(sig(dfusS, 4), printed("ch04_02", "s42-w-dfusS"), "s42-w-dfusS")
dfS = add("s272-c2-fusS", dfusS, 4)                      # 21.99
add("s272-c2-n", -dSs / dfS, 2)                          # 2.6
step = float(printed("ch11_01", "s111-q-kcalstep"))       # 0.1 kcal, the rounding step of the source
val.add("s272-c2-step", sig(step, 1))
add("s272-c2-unc", step / 2 * CAL * 1000 / T, 1)          # 0.7 J K-1 mol-1: half the 0.1 kcal step

keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()
