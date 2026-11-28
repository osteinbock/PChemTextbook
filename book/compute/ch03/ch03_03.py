"""Section 3.3 Calorimetry and Kirchhoff's law.

Writes compute/out/ch03_03.tex (every value for the text, table, boxes, exercises, solutions,
alt text and long descriptions) and figures/ch03_03_dsc.{pdf,svg,csv}.

Registry values used (registry/data.json): gas constant (k_B N_A); thermochemical calorie;
benzoic acid (SRM 39j energy of combustion under bomb conditions); combustion enthalpies of
ethanol, glucose and tristearin; formation enthalpies of NH3(g), H2O(l), H2O(g), CH4(g), CO2(g),
H+(aq), OH-(aq); molar masses; Cp,m of liquid water at 298.15 K; the JANAF tables of
NH3(g) and H2O(g); the saturation enthalpies of water; the Shomate fits of N2, H2, O2 and NH3; and
the lysozyme unfolding parameters.

The bomb and coffee-cup experiments are constructed examples, not measurements: the temperature
rises are computed here from registry data and chosen inputs (masses, calorimeter heat capacity),
rounded as a thermometer would read them, and the text then works back from the rounded readings.
The DSC curve is computed from a two-state unfolding model with the registry's lysozyme
parameters. In the book the Shomate letters A-E are written c_0, c_1, c_2, c_3, c_-2 (Section 2.3).
"""
import csv
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, species  # noqa: E402

R = gas_constant()                     # J K-1 mol-1
TREF = 1000.0                          # K, the Shomate scale tau = T/(1000 K)
T0 = DATA["standards"]["T_conventional"]["value"]   # K, 298.15, the conventional temperature
CAL = DATA["standards"]["cal_th"]["value"]          # J per thermochemical calorie
TC0 = DATA["standards"]["T_celsius_zero"]["value"]  # 273.15 K

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"
GOLDB = "#E7DCC4"


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    r = round(x, d)
    if d <= 0:                         # 459.3 to two figures is 460, not 459
        return f"{r:.0f}"
    return f"{r:.{d}f}"


def dec(x, d):
    return f"{x:.{d}f}"


def mag(s):
    """Magnitude of a signed decimal string (the TeX source writes the sign)."""
    return s.lstrip("-")


def r1(x):
    """x rounded half-up to 0.1, as Table tab-ch03-frm-table (ch03_02.py) prints every standard
    enthalpy of formation; the chapter quotes each formation enthalpy at that one precision
    (chapter editor, flag C3)."""
    return float(Decimal(repr(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def dfh(sp, key):
    """Standard enthalpy of formation at 298.15 K (kJ mol-1) as Table tab-ch03-frm-table prints it."""
    return r1(species(sp, key))


def thousands(s):
    """Insert a thousands separator for the integer part (TeX source: {,} keeps the spacing)."""
    sign = "-" if s.startswith("-") else ""
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) > 4:
        groups = []
        while len(ip) > 3:
            groups.insert(0, ip[-3:])
            ip = ip[:-3]
        groups.insert(0, ip)
        ip = ",".join(groups)
    return sign + ip + ("." + fp if fp else "")


val = Values("ch03_03")
val.add("s33-T0", dec(T0, 2))
val.add("s33-T0-room", f"{T0:.0f}")    # room temperature, 298 K, where 298.15 K is not meant (D24)
val.add("s33-R", sig(R, 4))
RT0 = R * T0                       # J mol-1
val.add("s33-RT0", sig(RT0 / 1e3, 4))   # kJ mol-1

# =========================================================================================
# 1. Bomb calorimetry: calibration with benzoic acid, then a burn of ethanol
# =========================================================================================
u_ba = species("C7H6O2", "massic_energy_combustion_srm39j")     # J g-1, energy evolved
M_ba = species("C7H6O2", "molar_mass")
val.add("s33-ba-u", thousands(f"{u_ba:.0f}"))                   # 26,434 J g-1
val.add("s33-ba-u-kJ", f"{u_ba / 1e3:.3f}")                     # 26.434 kJ g-1
cond = DATA["species"]["C7H6O2"]["massic_energy_combustion_srm39j"]["conditions"]
assert "initial pressure of 3.0 MPa" in cond
val.add("s33-bomb-p", "30")                                     # 3.0 MPa = 30 bar (registry conditions)
val.add("s33-tref", f"{TREF:.0f}")

# Lead: one gram of benzoic acid in a calorimeter of heat capacity C_cal (chosen, typical size)
C_CAL_TRUE = 10.20e3            # J K-1, chosen for the constructed example
lead_m = 1.000
lead_dT = lead_m * u_ba / C_CAL_TRUE
val.add("s33-lead-m", "1.000")
val.add("s33-lead-q", f"{lead_m * u_ba / 1e3:.2f}")             # kJ
val.add("s33-lead-dT", f"{lead_dT:.2f}")
val.add("s33-lead-Ccal", sig(C_CAL_TRUE / 1e3, 4))

# Worked example: calibration burn
cal_m = 0.8500                  # g benzoic acid
cal_q = cal_m * u_ba            # J released
cal_dT = round(cal_q / C_CAL_TRUE, 3)                   # thermometer reading, 0.001 K
Ccal = cal_q / cal_dT           # J K-1, from the printed reading
val.add("s33-ex-mba", f"{cal_m:.4f}")
val.add("s33-ex-qba", f"{cal_q / 1e3:.3f}")
val.add("s33-ex-dTba", f"{cal_dT:.3f}")
Ccal_print = float(sig(Ccal / 1e3, 4))                  # kJ K-1, printed and reused
val.add("s33-ex-Ccal", sig(Ccal / 1e3, 4))

# Worked example: ethanol, C2H5OH(l) + 3 O2 -> 2 CO2 + 3 H2O(l), dnu_g = 2 - 3 = -1
dcH_eth = species("C2H5OH", "dHc_298_l") * 1e3          # J mol-1
M_eth = species("C2H5OH", "molar_mass")
dnu_eth = 2 - 3
dcU_eth = dcH_eth - dnu_eth * RT0
eth_m = 0.7000
eth_dT = round(-eth_m / M_eth * dcU_eth / C_CAL_TRUE, 3)  # thermometer reading
eth_n = eth_m / round(M_eth, 2)                          # from the printed molar mass
eth_q = Ccal_print * 1e3 * eth_dT                        # J taken up by the calorimeter
eth_dcU = -eth_q / eth_n                                 # J mol-1
eth_dcU_r = float(sig(eth_dcU / 1e3, 4))
eth_corr = dnu_eth * RT0 / 1e3                           # kJ mol-1
eth_dcH = eth_dcU / 1e3 + eth_corr          # unrounded Delta_c U (D24, PC-031)
val.add("s33-ex-meth", f"{eth_m:.4f}")
val.add("s33-ex-Meth", f"{M_eth:.2f}")
val.add("s33-ex-neth", sig(eth_n, 5))                   # one guard digit
val.add("s33-ex-dTeth", f"{eth_dT:.3f}")
val.add("s33-ex-qeth", sig(eth_q / 1e3, 5))
val.add("s33-ex-dcU", mag(f"{eth_dcU / 1e3:.1f}"))        # magnitude, sign in TeX; 0.1 kJ/mol (D24, flags S2/N1)
val.add("s33-ex-corr", mag(sig(eth_corr, 3)))             # dnu RT = -2.48 kJ/mol
val.add("s33-ex-dcH", mag(f"{eth_dcH:.1f}"))              # 0.1 kJ/mol, like the tabulated value
val.add("s33-ex-dcH-tab", mag(f"{dcH_eth / 1e3:.1f}"))
val.add("s33-ex-corr-pct", sig(100 * abs(eth_corr) / abs(eth_dcH), 2))
assert abs(eth_dcH - dcH_eth / 1e3) < 1.0, (eth_dcH, dcH_eth)

# Your turn: glucose, C6H12O6(s) + 6 O2 -> 6 CO2 + 6 H2O(l), dnu_g = 0
dcH_glu = species("C6H12O6", "dHc_298_s") * 1e3
M_glu = species("C6H12O6", "molar_mass")
glu_m = 1.2000
glu_n = glu_m / M_glu
glu_dT = round(-glu_n * dcH_glu / C_CAL_TRUE, 3)
glu_dcU = -Ccal_print * 1e3 * glu_dT / glu_n
val.add("s33-yt-mglu", f"{glu_m:.4f}")
val.add("s33-yt-dTglu", f"{glu_dT:.3f}")
val.add("s33-yt-dcU", mag(sig(glu_dcU / 1e3, 4)))
val.add("s33-yt-Mglu", f"{M_glu:.2f}")

# Misconception: hydrogen, H2 + 1/2 O2 -> H2O(l), dnu_g = -3/2
dfH_h2o_l = dfh("H2O", "dHf_298_l")                      # kJ mol-1, -285.8 as in Table 3.2
h2_dcU = dfH_h2o_l - (-1.5) * RT0 / 1e3
val.add("s33-mc-h2-dH", mag(f"{dfH_h2o_l:.1f}"))
val.add("s33-mc-h2-dU", mag(f"{h2_dcU:.1f}"))
val.add("s33-mc-h2-pct", sig(100 * 1.5 * RT0 / 1e3 / abs(dfH_h2o_l), 2))
val.add("s33-mc-h2-corr", sig(1.5 * RT0 / 1e3, 3))

# =========================================================================================
# 2. Constant-pressure (coffee-cup) calorimetry: neutralization H+(aq) + OH-(aq) -> H2O(l)
#    (CODATA values only; the KCl dissolution cycle was dropped after registry flag N1, which
#    found that CODATA ions with the JANAF solid miss the measured enthalpy of solution)
# =========================================================================================
cp_w = species("H2O", "cp_liquid_298K_1bar")             # J K-1 mol-1
M_w = species("H2O", "molar_mass")
cs_w = cp_w / M_w                                        # J K-1 g-1
dneutH = (species("H2O", "dHf_298_l") - species("H+", "dHf_298_aq")
          - species("OH-", "dHf_298_aq")) * 1e3        # CODATA values (no formation enthalpy is printed)
qe_mw, qe_n = 200.0, 0.0250                              # g of solution, mol of acid and of base
qe_C = qe_mw * cs_w                                      # J K-1 (solution taken as water)
qe_dT = round(-qe_n * dneutH / qe_C, 2)                  # thermometer reading, 0.01 K
qe_C_print = float(sig(qe_mw * float(sig(cs_w, 4)), 4))   # from the printed specific heat
qe_dH = -qe_C_print * qe_dT / qe_n
val.add("s33-qe-mw", f"{qe_mw:.1f}")
val.add("s33-qe-cs", sig(cs_w, 4))
val.add("s33-qe-C", sig(qe_C_print, 4))
val.add("s33-qe-dT", f"{qe_dT:.2f}")                     # the temperature rises
val.add("s33-qe-n", f"{qe_n:.4f}")
val.add("s33-qe-q", f"{qe_C_print * qe_dT / 1e3:.3f}")     # kJ taken up by the solution (guard digit)
val.add("s33-qe-dH", mag(sig(qe_dH / 1e3, 3)))
val.add("s33-qe-dH-tab", mag(f"{dneutH / 1e3:.1f}"))
val.add("s33-cpw", sig(cp_w, 4))
assert qe_dT > 0 and dneutH < 0

# =========================================================================================
# 3. Differential scanning calorimetry: two-state unfolding of lysozyme
# =========================================================================================
Tm_C = species("lysozyme", "Tm")                          # degC
Tm = Tm_C + TC0                                           # K
dHu = species("lysozyme", "dH_unfold") * CAL              # kJ mol-1 (kcal x 4.184)
dCpu = species("lysozyme", "dCp_unfold") * CAL            # kJ K-1 mol-1
dHu_J, dCpu_J = dHu * 1e3, dCpu * 1e3
val.add("s33-lys-TmC", f"{Tm_C:.0f}")
val.add("s33-lys-Tm", f"{Tm:.0f}")                        # 62 degC -> 335 K (keeps decimals)
val.add("s33-lys-dH", sig(dHu, 2))                        # 110 kcal: two significant figures
val.add("s33-lys-dHkcal", f"{species('lysozyme', 'dH_unfold'):.0f}")
val.add("s33-lys-dCp", sig(dCpu, 2))
val.add("s33-lys-dCpkcal", f"{species('lysozyme', 'dCp_unfold'):.1f}")


def dsc(T):
    """Two-state unfolding with constant dCp: fraction unfolded f, enthalpy dH(T) (J mol-1),
    excess heat capacity above the native baseline (J K-1 mol-1), and its peak part."""
    lnK = (-(dHu_J / R) * (1 / T - 1 / Tm)
           + (dCpu_J / R) * (np.log(T / Tm) + Tm / T - 1))
    K = np.exp(lnK)
    f = K / (1 + K)
    dH = dHu_J + dCpu_J * (T - Tm)
    peak = dH**2 * f * (1 - f) / (R * T**2)
    return f, dH, f * dCpu_J + peak, peak


TLO, THI = 315.0, 355.0
Tg = np.linspace(TLO, THI, 4001)
f_g, dH_g, cex_g, peak_g = dsc(Tg)
# area under the peak above the progress baseline f dCp: the enthalpy of unfolding
area = np.sum(0.5 * (peak_g[1:] + peak_g[:-1]) * np.diff(Tg))         # J mol-1
# total area under the curve from TLO to THI: f dH at THI minus at TLO (d(f dH)/dT = curve)
tot = np.sum(0.5 * (cex_g[1:] + cex_g[:-1]) * np.diff(Tg))
assert abs(tot - (f_g[-1] * dH_g[-1] - f_g[0] * dH_g[0])) < 1e-3 * tot
assert abs(area / dHu_J - 1) < 0.02, area / dHu_J
i_max = int(np.argmax(cex_g))
val.add("s33-dsc-area", sig(area / 1e3, 2))
val.add("s33-dsc-peak", sig(cex_g[i_max] / 1e3, 2))
val.add("s33-dsc-Tpeak", f"{Tg[i_max]:.0f}")
val.add("s33-dsc-Tlo", f"{TLO:.0f}")
val.add("s33-dsc-Thi", f"{THI:.0f}")
# full width at half height of the peak part
half = peak_g.max() / 2
above = Tg[peak_g >= half]
val.add("s33-dsc-fwhm", sig(above[-1] - above[0], 2))

# scan rate and the meaning of an extra heat flow
scan = 1.0                    # K per minute (chosen example)
flow = 1.0e-3                 # W, an extra heat flow of 1 mW
val.add("s33-dsc-scan", f"{scan:.0f}")
val.add("s33-dsc-flow", f"{flow * 1e3:.0f}")
t_per_K = 60.0 / scan          # s per kelvin of warming (60 s per minute)
val.add("s33-dsc-tperK", f"{t_per_K:.0f}")
val.add("s33-dsc-flow-C", f"{flow * t_per_K * 1e3:.0f}")          # mJ K-1

# IUPAC interlaboratory study: mean and ranges read from the registry entries
unc = DATA["species"]["lysozyme"]


def lab_range(key):
    """Lower and upper laboratory means, parsed from the entry's uncertainty string."""
    m = re.search(r"range of laboratory means ([0-9.]+)-([0-9.]+)", unc[key]["uncertainty"])
    assert m, unc[key]["uncertainty"]
    return m.group(1), m.group(2)


Tm_il = species("lysozyme", "Tm_interlab")
dH_il = species("lysozyme", "dH_unfold_interlab")
Tm_lo, Tm_hi = lab_range("Tm_interlab")
dH_lo, dH_hi = lab_range("dH_unfold_interlab")
val.add("s33-lys-Tm-il", f"{Tm_il:.1f}")
val.add("s33-lys-dH-il", f"{dH_il:.0f}")
val.add("s33-lys-Tm-il-lo", Tm_lo)
val.add("s33-lys-Tm-il-hi", Tm_hi)
val.add("s33-lys-dH-il-lo", dH_lo)
val.add("s33-lys-dH-il-hi", dH_hi)
val.add("s33-lys-dH-il-spread", f"{100 * (float(dH_hi) - float(dH_lo)) / dH_il:.0f}")
val.add("s33-lys-dTm-il", f"{Tm - Tm_il:.0f}")        # K by which the six midpoints lie lower
assert "pH 2.5" in unc["Tm"]["conditions"] and "pH 2.4" in unc["Tm_interlab"]["conditions"]
assert "six DSC laboratories" in unc["Tm_interlab"]["conditions"]
val.add("s33-lys-pH", "2.5")
val.add("s33-lys-pH-il", "2.4")
val.add("s33-lys-nlabs", "six")

# =========================================================================================
# 4. Kirchhoff's law: N2 + 3 H2 -> 2 NH3, from 298.15 K to a converter at 700 K
# =========================================================================================
SH = {g: species(g, "cp_shomate") for g in ("N2", "H2", "NH3", "O2")}
LET = ("A", "B", "C", "D", "E")


def cset(gas, T):
    """Shomate set of gas valid on the interval that starts at T (a set ends where the next
    begins)."""
    for s in SH[gas]:
        if s["T_min"] - 1e-9 <= T < s["T_max"] - 1e-9:
            return s
    raise ValueError(f"{gas}: no Shomate set starting at {T} K")


def cp(gas, T):
    """Molar heat capacity (J K-1 mol-1) from the set valid at T."""
    s, t = cset(gas, T), T / TREF
    return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2


def integ(coef, Ti, Tf):
    """Integral of c0 + c1 tau + c2 tau^2 + c3 tau^3 + c_-2/tau^2 dT from Ti to Tf (J mol-1),
    as the five terms of Eq. 2.x (eq-ch02-cap-dh-poly)."""
    a, b = Ti / TREF, Tf / TREF
    c0, c1, c2, c3, cm2 = coef
    return [TREF * c0 * (b - a), TREF * c1 * (b**2 - a**2) / 2, TREF * c2 * (b**3 - a**3) / 3,
            TREF * c3 * (b**4 - a**4) / 4, -TREF * cm2 * (1 / b - 1 / a)]


NU = {"N2": -1, "H2": -3, "NH3": 2}


def dcoef(T):
    """Signed sums Delta c_k = sum nu_B c_k(B) on the interval starting at T."""
    return [sum(nu * cset(g, T)[L] for g, nu in NU.items()) for L in LET]


def kirch(Tf):
    """Delta_r H(Tf) - Delta_r H(T0) for the ammonia synthesis, split at 500 K (N2 fit break)."""
    pieces = []
    edges = [T0] + [x for x in (500.0,) if T0 < x < Tf] + [Tf]
    for Ta, Tb in zip(edges[:-1], edges[1:]):
        pieces.append(sum(integ(dcoef(Ta), Ta, Tb)))
    return pieces


# Ranges: N2 100-500 and 500-2000 K; H2 298-1000 K; NH3 298-1400 K. The Shomate fits for H2 and
# NH3 start at 298 K, 0.15 K below T0 (the WebBook's own fits are quoted from 298 K).
assert SH["N2"][0]["T_max"] == 500.0 and SH["N2"][1]["T_min"] == 500.0
assert SH["H2"][0]["T_min"] <= T0 and SH["H2"][0]["T_max"] >= 1000.0
assert SH["NH3"][0]["T_min"] <= T0 and SH["NH3"][0]["T_max"] >= 1000.0

dfH_nh3 = dfh("NH3", "dHf_298_g")                           # kJ mol-1, -45.9 as in Table 3.2
dH0 = 2 * dfH_nh3                                           # kJ mol-1, -91.8
# results that start from a 0.1 kJ/mol formation enthalpy are printed to 0.1 kJ/mol, and the
# JANAF values they are compared with at the same precision
TR = 700.0                                                  # K, converter temperature (chosen)
p_lo = sum(integ(dcoef(T0), T0, 500.0))
p_hi = sum(integ(dcoef(500.0), 500.0, TR))
dH_TR = dH0 + (p_lo + p_hi) / 1e3
dCp0 = sum(nu * cp(g, T0) for g, nu in NU.items())          # J K-1 mol-1
dH_TR_const = dH0 + dCp0 * (TR - T0) / 1e3
janaf = {row["T"]: row for row in species("NH3", "janaf_table")}
dH_TR_janaf = 2 * janaf[TR]["dHf"]
val.add("s33-k-dfH", mag(f"{dfH_nh3:.1f}"))
val.add("s33-k-dH0", mag(f"{dH0:.1f}"))
val.add("s33-k-TR", f"{TR:.0f}")
val.add("s33-k-Tbreak", "500")
val.add("s33-k-plo", mag(dec(p_lo / 1e3, 3)))
val.add("s33-k-phi", mag(dec(p_hi / 1e3, 3)))
val.add("s33-k-dHTR", mag(dec(dH_TR, 1)))
val.add("s33-k-dCp0", mag(sig(dCp0, 4)))
val.add("s33-k-dT", dec(TR - T0, 2))
val.add("s33-k-const-int", mag(dec(dCp0 * (TR - T0) / 1e3, 2)))
val.add("s33-k-dHTR-const", mag(dec(dH_TR_const, 1)))
val.add("s33-k-dHTR-janaf", mag(dec(dH_TR_janaf, 1)))
val.add("s33-k-const-err", mag(dec(dH_TR_const - dH_TR, 1)))
val.add("s33-k-const-err-pct", sig(100 * abs(dH_TR_const - dH_TR) / abs(dH_TR), 1))
val.add("s33-k-change", mag(dec(dH_TR - dH0, 2)))
val.add("s33-k-change-pct", f"{100 * abs(dH_TR - dH0) / abs(dH0):.0f}")
val.add("s33-k-corr-over-pct", f"{100 * (abs(dCp0 * (TR - T0) / 1e3) / abs(dH_TR - dH0) - 1):.0f}")
assert p_lo < 0 and p_hi < 0 and dCp0 < 0
assert abs(dH_TR - (-105.24)) < 0.01 and abs(dH_TR_const - (-109.62)) < 0.01
# heat removed per kilogram of ammonia at the converter temperature
M_nh3 = species("NH3", "molar_mass")
heat_per_kg = -dH_TR / 2 / M_nh3                            # kJ g-1 = MJ kg-1
val.add("s33-k-perNH3", mag(dec(dH_TR / 2, 1)))
val.add("s33-k-perkg", sig(heat_per_kg, 3))
# Cp,m of each gas at T0 (for the constant estimate)
for g in NU:
    val.add(f"s33-k-cp-{g.lower()}", sig(cp(g, T0), 4))

# Table of coefficients: H2, NH3 and the signed sums on 298.15-500 K and 500-1000 K
dlo, dhi = dcoef(T0), dcoef(500.0)
KEYS = ("c0", "c1", "c2", "c3", "cm2")
for key, L, a, b in zip(KEYS, LET, dlo, dhi):
    for tag, x in (("h2", SH["H2"][0][L]), ("nh3", SH["NH3"][0][L]), ("dlo", a), ("dhi", b)):
        x = round(x, 4)
        val.add(f"s33-tab-{tag}-{key}", ("-" if x < 0 else "") + dec(abs(x), 4))
val.add("s33-tab-h2-Tmin", f"{SH['H2'][0]['T_min']:.0f}")
val.add("s33-tab-h2-Tmax", f"{SH['H2'][0]['T_max']:.0f}")
val.add("s33-tab-nh3-Tmin", f"{SH['NH3'][0]['T_min']:.0f}")
val.add("s33-tab-nh3-Tmax", f"{SH['NH3'][0]['T_max']:.0f}")
val.add("s33-tab-dhi-Tmax", "1000")

# the five terms of each piece (kJ mol-1), for the worked example
for tag, (Ta, Tb) in (("lo", (T0, 500.0)), ("hi", (500.0, TR))):
    for k, t in enumerate(integ(dcoef(Ta), Ta, Tb)):
        val.add(f"s33-k-{tag}-t{k}", ("-" if t < 0 else "") + dec(abs(t) / 1e3, 3))
    _terms = [round(t / 1e3, 3) for t in integ(dcoef(Ta), Ta, Tb)]
    assert abs(sum(_terms) - round(sum(integ(dcoef(Ta), Ta, Tb)) / 1e3, 3)) < 0.0015, _terms
    val.add(f"s33-k-{tag}-taui", dec(Ta / TREF, 5 if tag == "lo" else 3))
    val.add(f"s33-k-{tag}-tauf", dec(Tb / TREF, 3))

# Your turn: the same reaction at 600 K (crosses the 500 K break, like the example)
yt_T = 600.0
yt_dH = dH0 + sum(kirch(yt_T)) / 1e3
val.add("s33-k-yt-T", f"{yt_T:.0f}")
val.add("s33-k-yt-dH", mag(dec(yt_dH, 1)))
val.add("s33-k-yt-janaf", mag(dec(2 * janaf[yt_T]["dHf"], 1)))

# Kirchhoff at 1000 K for the closing comparison
p_1000 = sum(integ(dcoef(500.0), 500.0, 1000.0))
dH_1000 = dH0 + (p_lo + p_1000) / 1e3
dH_1000_c = dH0 + dCp0 * (1000.0 - T0) / 1e3
val.add("s33-k-1000", "1000")
val.add("s33-k-400", "400")
val.add("s33-k-1000-err", dec(abs(dH_1000_c - dH_1000), 0))
val.add("s33-k-400-err", dec(abs(dH0 + dCp0 * (400.0 - T0) / 1e3
                                  - dH0 - sum(integ(dcoef(T0), T0, 400.0)) / 1e3), 2))
assert abs(dH_1000 - (-110.02)) < 0.01

# Sensitivity to temperature: change of each enthalpy over 10 K, relative to its size
SENS_DT = 10.0
jw0 = {row["T"]: row for row in species("H2O", "janaf_table_gas")}
w_dCp = jw0[T0]["Cp"] - cp("H2", T0) - 0.5 * cp("O2", T0)        # H2 + 1/2 O2 -> H2O(g)
w_dH0 = dfh("H2O", "dHf_298_g")                                    # -241.8 as in Table 3.2
val.add("s33-sens-dT", f"{SENS_DT:.0f}")
val.add("s33-sens-nh3", sig(abs(dCp0) * SENS_DT / 1e3, 2))          # kJ mol-1
val.add("s33-sens-nh3-pct", sig(100 * abs(dCp0) * SENS_DT / 1e3 / abs(dH0), 1))
val.add("s33-sens-w", sig(abs(w_dCp) * SENS_DT / 1e3, 2))
val.add("s33-sens-w-pct", sig(100 * abs(w_dCp) * SENS_DT / 1e3 / abs(w_dH0), 1))
val.add("s33-sens-w-dH", mag(f"{w_dH0:.1f}"))               # same precision as E5 and Table 3.2
val.add("s33-sens-lys", sig(dCpu * SENS_DT, 2))
val.add("s33-sens-lys-pct", f"{100 * dCpu * SENS_DT / dHu:.0f}")

# =========================================================================================
# 5. Exercises and problems
# =========================================================================================
# E1: electrical calibration, voltage x current x time
e1_V, e1_I, e1_t = 12.00, 2.500, 300.0
e1_q = e1_V * e1_I * e1_t                         # J
e1_dT = round(e1_q / C_CAL_TRUE, 3)
val.add("s33-e1-V", f"{e1_V:.2f}")
val.add("s33-e1-I", f"{e1_I:.3f}")
val.add("s33-e1-t", f"{e1_t:.1f}")
val.add("s33-e1-q", thousands(f"{e1_q:.0f}"))
val.add("s33-e1-dT", f"{e1_dT:.3f}")
val.add("s33-e1-C", sig(e1_q / e1_dT / 1e3, 3))       # the 0.882 K reading has three figures

# E2: Delta_c H - Delta_c U = dnu_g RT for n-octane(l), n-butane(g), oxalic acid(s)
#   C8H18(l) + 25/2 O2 -> 8 CO2 + 9 H2O(l): dnu_g = 8 - 25/2;
#   C4H10(g) + 13/2 O2 -> 4 CO2 + 5 H2O(l): 4 - 1 - 13/2 (butane replaces methane, whose conversion
#   Section 3.1 works out in the text; chapter flags C1 and C5);
#   H2C2O4(s) + 1/2 O2 -> 2 CO2 + H2O(l): 2 - 1/2 (a combustion that forms more gas than it uses)
DNU_BUT = 4 - 1 - 13 / 2
for tag, dnu in (("oct", 8 - 25 / 2), ("but", DNU_BUT), ("ox", 2 - 1 / 2)):
    val.add(f"s33-e2-{tag}-dnu", ("-" if dnu < 0 else "") + (f"{abs(dnu):.0f}" if dnu == int(dnu) else f"{abs(dnu):.1f}"))
    val.add(f"s33-e2-{tag}-diff", mag(sig(dnu * RT0 / 1e3, 3)))
# (d) Delta_c H of butane from the formation enthalpies of Table 3.2 (printed at 0.1 kJ/mol)
e2_co2, e2_h2o, e2_but = dfh("CO2", "dHf_298_g"), dfH_h2o_l, dfh("C4H10", "dHf_298_g")
e2_4co2, e2_5h2o = r1(4 * e2_co2), r1(5 * e2_h2o)
dcH_but = r1(e2_4co2 + e2_5h2o - e2_but)
e2_corr = float(sig(DNU_BUT * RT0 / 1e3, 3))                 # -8.68, as printed in (b)
dcU_but = r1(dcH_but - e2_corr)
val.add("s33-e2-co2", mag(f"{e2_co2:.1f}"))
val.add("s33-e2-h2o", mag(f"{e2_h2o:.1f}"))
val.add("s33-e2-but", mag(f"{e2_but:.1f}"))
val.add("s33-e2-4co2", mag(f"{e2_4co2:.1f}"))
val.add("s33-e2-5h2o", mag(f"{e2_5h2o:.1f}"))
val.add("s33-e2-but-dH", mag(f"{dcH_but:.1f}"))
val.add("s33-e2-but-dU", mag(f"{dcU_but:.1f}"))
assert dcH_but < 0 and dcU_but > dcH_but

# E3: unfolding enthalpy of lysozyme at body temperature, 37 degC
e3_TC = 37.0
e3_T = e3_TC + TC0
e3_dH = dHu + dCpu * (e3_T - Tm)
val.add("s33-e3-TC", f"{e3_TC:.0f}")
val.add("s33-e3-T", f"{e3_T:.0f}")
val.add("s33-e3-dT", f"{abs(e3_T - Tm):.0f}")          # below the midpoint
val.add("s33-e3-dH", sig(e3_dH, 2))
val.add("s33-e3-corr", mag(sig(dCpu * (e3_T - Tm), 2)))

# E-dsc: heat flow at the top of the lysozyme peak -> excess heat capacity; triangle estimate
# of the peak area (constructed reading from the two-state curve of the figure)
ed_n = 30.0e-9                 # mol of protein in the sample cell (chosen)
ed_scan = 1.00                 # K per minute (chosen)
# version 2 (PC-150): the reading is the height of the peak above the dashed progress baseline,
# the same peak part whose width at half height the text gives, so height and width match
ed_flow = round(peak_g.max() * ed_n * ed_scan / 60.0 * 1e6, 1)      # microwatt reading
ed_C = ed_flow * 1e-6 / (ed_n * ed_scan / 60.0)                      # J K-1 mol-1
ed_fwhm = float(sig(above[-1] - above[0], 2))                        # K, as printed in the text
ed_area = ed_C / 1e3 * ed_fwhm                                       # kJ mol-1 (D24: unrounded height)
assert ed_area < dHu                     # the triangle misses the wings of the peak
val.add("s33-ed-n", f"{ed_n * 1e9:.1f}")
val.add("s33-ed-scan", f"{ed_scan:.2f}")
val.add("s33-ed-flow", f"{ed_flow:.1f}")
val.add("s33-ed-tperK", f"{60.0 / ed_scan:.1f}")                    # s per kelvin
val.add("s33-ed-qK", sig(ed_flow * 1e-6 * 60.0 / ed_scan * 1e3, 3))  # mJ per kelvin
val.add("s33-ed-C", sig(ed_C / 1e3, 3))
val.add("s33-ed-fwhm", sig(ed_fwhm, 2))
val.add("s33-ed-area", sig(ed_area, 2))
assert 10 < ed_flow < 100

# E5: H2 + 1/2 O2 -> H2O(g) at 500 K with a constant Delta_r Cp (JANAF Cp of the vapor at T0)
jw = {row["T"]: row for row in species("H2O", "janaf_table_gas")}
dfH_h2o_g = dfh("H2O", "dHf_298_g")                          # -241.8 as in Table 3.2
e5_dCp = jw[T0]["Cp"] - cp("H2", T0) - 0.5 * cp("O2", T0)
e5_T = 500.0
e5_corr = round(e5_dCp * (e5_T - T0) / 1e3, 2)               # printed step, 0.01 kJ/mol
e5_dH = dfH_h2o_g + e5_corr
val.add("s33-e5-cpw", sig(jw[T0]["Cp"], 4))
val.add("s33-e5-cph2", sig(cp("H2", T0), 4))
val.add("s33-e5-cpo2", sig(cp("O2", T0), 4))
val.add("s33-e5-dCp", mag(sig(e5_dCp, 3)))
val.add("s33-e5-T", f"{e5_T:.0f}")
val.add("s33-e5-dT", dec(e5_T - T0, 2))
val.add("s33-e5-dH0", mag(f"{dfH_h2o_g:.1f}"))
val.add("s33-e5-corr", mag(dec(e5_corr, 2)))
val.add("s33-e5-dH", mag(dec(e5_dH, 1)))
val.add("s33-e5-janaf", mag(dec(jw[e5_T]["dHf"], 1)))
assert e5_dCp < 0
assert dec(e5_dH, 1) == dec(jw[e5_T]["dHf"], 1)               # "the same to the digits shown"

# P1: tristearin burned in the calibrated bomb of the worked example; food energy
dcH_tri = species("C57H110O6", "dHc_298_s") * 1e3
M_tri = species("C57H110O6", "molar_mass")
dnu_tri = 57 - 163 / 2                                   # C57H110O6 + 81.5 O2 -> 57 CO2 + 55 H2O(l)
dcU_tri = dcH_tri - dnu_tri * RT0
p1_m = 0.5000
p1_n = p1_m / M_tri
p1_dT = round(-p1_n * dcU_tri / C_CAL_TRUE, 3)
p1_q = Ccal_print * 1e3 * p1_dT
p1_dcU = -p1_q / p1_n
p1_dcU_r = round(p1_dcU / 1e3, -1)          # four significant figures
p1_corr = dnu_tri * RT0 / 1e3
p1_dcH = round(p1_dcU / 1e3 + p1_corr, -1)   # unrounded Delta_c U (D24, PC-031)
val.add("s33-p1-m", f"{p1_m:.4f}")
val.add("s33-p1-M", f"{M_tri:.2f}")
val.add("s33-p1-n", sig(p1_n * 1e4, 4))                 # in units of 1e-4 mol
val.add("s33-p1-dT", f"{p1_dT:.3f}")
val.add("s33-p1-q", sig(p1_q / 1e3, 4))
val.add("s33-p1-dcU", thousands(mag(f"{p1_dcU_r:.0f}")))
val.add("s33-p1-dnu", mag(f"{dnu_tri:.1f}"))
val.add("s33-p1-corr", mag(sig(p1_corr, 3)))
val.add("s33-p1-dcH", thousands(mag(f"{p1_dcH:.0f}")))
val.add("s33-p1-dcH-tab", thousands(mag(f"{dcH_tri / 1e3:.1f}")))
val.add("s33-p1-corr-pct", sig(100 * abs(p1_corr) / abs(p1_dcH), 2))
# (part (c), the energy per gram in kJ and kcal, was dropped: Section 3.2 prints it; flag C14)
assert abs(p1_dcH - dcH_tri / 1e3) < 10

# P2: Delta_vap H of water carried from 298.15 K to the normal boiling point (constant Cp)
sat = {round(r["T"], 4): r for r in species("H2O", "saturation_enthalpies")}
r298, rb = sat[298.15], sat[373.1243]
vap298 = r298["h_vapor"] - r298["h_liquid"]
vapb = rb["h_vapor"] - rb["h_liquid"]
Tb = rb["T"]
cpg = jw[T0]["Cp"]
p2_dCp = cpg - cp_w
p2_vap = vap298 + p2_dCp * (Tb - T0) / 1e3
val.add("s33-p2-vap298", dec(vap298, 2))
val.add("s33-p2-Tb", dec(Tb, 2))
val.add("s33-p2-cpl", sig(cp_w, 4))
val.add("s33-p2-cpg", sig(cpg, 4))
val.add("s33-p2-dCp", mag(sig(p2_dCp, 4)))
val.add("s33-p2-dT", dec(Tb - T0, 2))
val.add("s33-p2-corr", mag(dec(p2_dCp * (Tb - T0) / 1e3, 2)))
val.add("s33-p2-vap", dec(p2_vap, 2))
val.add("s33-p2-vapb", dec(vapb, 2))
val.add("s33-p2-err-pct", sig(100 * (p2_vap - vapb) / vapb, 1))
assert p2_vap > vapb

# P3: formation enthalpy of water vapor at 400 K from that of the liquid at 298.15 K,
# through the normal boiling point; constant Cp for every species (values at 298.15 K)
p3_T = 400.0
cph2, cpo2 = cp("H2", T0), cp("O2", T0)
p3_dCp_l = cp_w - cph2 - 0.5 * cpo2
p3_dCp_g = cpg - cph2 - 0.5 * cpo2
s1 = p3_dCp_l * (Tb - T0) / 1e3
s3 = p3_dCp_g * (p3_T - Tb) / 1e3
# the chain is carried with the printed (rounded) step values, so that the printed sums add up;
# it starts from -285.8 (Table 3.2), so the final result is printed to 0.1 kJ/mol
p3_T1 = round(dfH_h2o_l + round(s1, 2), 2)
p3_T2 = round(p3_T1 + round(vapb, 2), 2)
p3_dH = round(p3_T2 + round(s3, 2), 2)
assert abs(p3_dH - (dfH_h2o_l + s1 + vapb + s3)) < 0.02
val.add("s33-p3-T", f"{p3_T:.0f}")
val.add("s33-p3-dH0", mag(f"{dfH_h2o_l:.1f}"))
val.add("s33-p3-dCpl", sig(p3_dCp_l, 4))
val.add("s33-p3-dCpg", mag(sig(p3_dCp_g, 3)))
val.add("s33-p3-s1", dec(s1, 2))
val.add("s33-p3-T1", mag(dec(p3_T1, 2)))
val.add("s33-p3-T2", mag(dec(p3_T2, 2)))
val.add("s33-p3-dT2", dec(p3_T - Tb, 2))
val.add("s33-p3-s3", mag(dec(s3, 2)))
val.add("s33-p3-dH", mag(dec(p3_dH, 1)))
val.add("s33-p3-diff", dec(abs(float(dec(p3_dH, 1)) - float(dec(jw[p3_T]["dHf"], 1))), 1))
val.add("s33-p3-janaf", mag(dec(jw[p3_T]["dHf"], 1)))
val.add("s33-p3-naive", mag(dec(dfH_h2o_l + p3_dCp_l * (p3_T - T0) / 1e3, 1)))
assert s3 < 0 and p3_dCp_g < 0

# =========================================================================================
# 6. Figure: DSC thermogram of lysozyme, computed from the two-state model
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
YLIM = (-5, 70)
Tp = np.linspace(TLO, THI, 401)
fp, dHp, cexp, peakp = dsc(Tp)
base = fp * dCpu_J
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.fill_between(Tp, base / 1e3, cexp / 1e3, color=GOLDB, lw=0)
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.axhline(dCpu, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(Tp, base / 1e3, color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.plot(Tp, cexp / 1e3, color=GARNET, lw=1.5)
# baseline step, marked at the high-temperature end
xs = 348.0                     # baseline step: double arrow, label to its right
ax.annotate("", xy=(xs, dCpu), xytext=(xs, 0),
            arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.7, shrinkA=0, shrinkB=0))
ax.text(xs + 0.6, dCpu / 2, "$\\Delta_\\mathrm{unf}C_p$", ha="left", va="center", fontsize=7.5)
# peak area: label left of the peak with a thin leader into the shaded region
ax.text(316.5, 40, "shaded area\n= $\\Delta_\\mathrm{unf}H$", ha="left", va="center", fontsize=7.5)
ax.plot([324.6, 332.5], [37.5, 22], color=SLATE, lw=0.45)
ax.text(TLO + 1, 1.5, "native", ha="left", va="bottom", fontsize=7.5)
ax.text(THI - 0.6, dCpu + 1.5, "unfolded", ha="right", va="bottom", fontsize=7.5)
ax.set_xlim(TLO, THI)
ax.set_ylim(*YLIM)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Excess heat capacity/(kJ K$^{-1}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch03_03_dsc." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch03_03_dsc.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Excess heat capacity/(kJ K-1 mol-1)",
                "Baseline/(kJ K-1 mol-1)",
                "Fraction unfolded"])
    for x in np.arange(TLO, THI + 0.1, 1.0):
        a, _, c, _ = dsc(np.array([x]))
        w.writerow([f"{x:.0f}", f"{c[0] / 1e3:.2f}", f"{a[0] * dCpu:.2f}", f"{a[0]:.3f}"])

val.add("s33-fig-dsc-alt", (
    "Graph of excess heat capacity of lysozyme against temperature: a tall peak near "
    f"{Tm:.0f} K, with the baseline after it higher than before."))
val.add("s33-fig-dsc-long", (
    f"The horizontal axis shows temperature from {TLO:.0f} to {THI:.0f} K, the vertical axis the "
    f"excess heat capacity of the protein from −{abs(YLIM[0])} to {YLIM[1]} kJ per kelvin per mole. "
    "Below the transition the solid curve lies on the native baseline at zero. It rises into a "
    f"peak at {Tg[i_max]:.0f} K, about {sig(cex_g[i_max] / 1e3, 2)} kJ per kelvin per mole above "
    f"the native baseline, and falls back to the unfolded baseline, {sig(dCpu, 2)} kJ per kelvin "
    "per mole above the native one; a double arrow marks this step. A dashed curve rises from the "
    "native to the unfolded baseline in step with the fraction of unfolded protein. Above the dashed "
    f"curve the peak is {sig(peak_g.max() / 1e3, 2)} kJ per kelvin per mole high and about "
    f"{sig(above[-1] - above[0], 2)} K wide at half height. The shaded area between the solid and the "
    f"dashed curve is {sig(area / 1e3, 2)} kJ per mole, the enthalpy of unfolding."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("C_cal %.4f kJ/K (printed %s); ethanol dT %.3f, dcU %.1f, dcH %.1f (tab %.1f)" % (
    Ccal / 1e3, Ccal_print, eth_dT, eth_dcU / 1e3, eth_dcH, dcH_eth / 1e3))
print("neutralization dT %.2f K, dH %.2f kJ/mol (tab %.3f)" % (qe_dT, qe_dH / 1e3, dneutH / 1e3))
print("DSC: area %.1f kJ/mol vs dH %.1f; peak %.1f at %.1f K; fwhm %.2f" % (
    area / 1e3, dHu, cex_g[i_max] / 1e3, Tg[i_max], above[-1] - above[0]))
print("Kirchhoff: lo %.3f hi %.3f -> %.3f ; const %.3f ; janaf %.3f; dCp0 %.3f" % (
    p_lo / 1e3, p_hi / 1e3, dH_TR, dH_TR_const, dH_TR_janaf, dCp0))
print("dlo", [round(x, 4) for x in dlo], "dhi", [round(x, 4) for x in dhi])
print("E5 %.3f (janaf %.3f); P1 dT %.3f dcU %.1f dcH %.1f; P2 %.3f vs %.3f; P3 %.3f vs %.3f" % (
    e5_dH, jw[e5_T]["dHf"], p1_dT, p1_dcU_r, p1_dcH, p2_vap, vapb, p3_dH, jw[p3_T]["dHf"]))
