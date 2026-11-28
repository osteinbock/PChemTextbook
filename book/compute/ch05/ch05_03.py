"""Section 5.3 How Gibbs energy depends on temperature and pressure.

Writes compute/out/ch05_03.tex (every value for the text, boxes, exercises, solutions, alt text
and long description) and figures/ch05_03_pressure.{pdf,svg,csv}.

Registry values used (registry/data.json): gas constant (k_B N_A); standard pressure; the
conventional temperature 298.15 K; 0 degC in kelvin; standard molar entropies of N2, O2, H2, NH3,
H2O(l), H2O(g), Cu, graphite and diamond; formation enthalpies of NH3(g), H2O(g) and diamond;
the density isotherm of liquid water at 298.15 K and its molar mass (molar volume and isothermal
compressibility, as in Section 2.5); molar volumes of copper, graphite and diamond (USGS Bulletin
2131); the JANAF heat capacity of H2O(g) at 298.15 K; the Shomate fits of N2, H2, O2 and NH3; the
JANAF Gibbs-energy-of-formation tables of NH3(g) and H2O(g).

Standard Gibbs energies of formation are not stored in the registry; they are derived here as
dfG = dfH - T0 [S(compound) - sum nu S(elements)] (registry convention, work/ch05/registry_values.md).
Formation enthalpies are quoted at 0.1 kJ mol-1, as Table 3.2 prints them, and derived formation
Gibbs energies at the same precision (registry flag N2: the CODATA-based dfG(NH3) = -16.4 is never
printed next to the JANAF 298.15 K row). The worked example and the exercises then start from the
printed (rounded) values, so the printed steps add up.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                    # J K-1 mol-1
T0 = DATA["standards"]["T_conventional"]["value"]     # 298.15 K
P0 = DATA["standards"]["p_standard"]["value"]         # Pa (1 bar)
BAR = DATA["standards"]["bar"]["value"]               # Pa per bar
TC0 = DATA["standards"]["T_celsius_zero"]["value"]    # 273.15 K
TREF = 1000.0                                         # K, Shomate scale tau = T/(1000 K)

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB = "#782F40", "#2E6DA4", "#2C2A29", "#565554"


def dec(x, d):
    """x rounded half-up to d decimals, as a string."""
    q = Decimal(1).scaleb(-d)
    return f"{Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP):f}"


def r(x, d):
    return float(dec(x, d))


def mag(s):
    """Magnitude of a signed decimal string (the TeX source writes the sign)."""
    return s.lstrip("-")


def thousands(s):
    """Thousands commas in the integer part for numbers of 10,000 or more ({,} in TeX)."""
    sign = "-" if s.startswith("-") else ""
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) > 4:
        groups = []
        while len(ip) > 3:
            groups.insert(0, ip[-3:])
            ip = ip[:-3]
        groups.insert(0, ip)
        ip = "{,}".join(groups)
    return sign + ip + ("." + fp if fp else "")


def thousands_plain(s):
    """Thousands commas for literal text (alt text, long descriptions)."""
    return thousands(s).replace("{,}", ",")


SH = {g: species(g, "cp_shomate") for g in ("N2", "H2", "O2", "NH3")}


def cp(gas, T):
    """Molar heat capacity (J K-1 mol-1) from the Shomate set valid at T."""
    for s in SH[gas]:
        if s["T_min"] - 1e-9 <= T < s["T_max"] - 1e-9 or abs(T - T0) < 1 and s["T_min"] <= 298.0:
            t = T / TREF
            return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2
    raise ValueError(gas)


WORDS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")


val = Values("ch05_03")
val.add("s53-T0", dec(T0, 2))
RT0 = R * T0                                          # J mol-1
val.add("s53-RT0", sig(RT0 / 1e3, 4))                 # kJ mol-1

# =========================================================================================
# 1. The two slopes: -S_m and V_m for a gas, a liquid and a solid at 298.15 K and 1 bar
# =========================================================================================
S_n2 = species("N2", "S_298_g")
S_w = species("H2O", "S_298_l")
S_cu = species("Cu", "S_298_s")
val.add("s53-S-n2", sig(S_n2, 4))                     # 191.6
S_w = float(f"{S_w:.1f}")                             # chapter editor (flag C9): 70.0, as Section 4.4 prints it
val.add("s53-S-w", f"{S_w:.1f}")                      # 70.0
val.add("s53-S-cu", sig(S_cu, 4))                     # 33.15
val.add("s53-S-ratio", WORDS[int(sig(S_n2 / S_cu, 1))])   # a factor of about six (spelled out)
val.add("s53-p0", f"{P0 / BAR:.0f}")                  # the standard pressure, 1 bar

M_w = species("H2O", "molar_mass")
iso = species("H2O", "liquid_density_isotherm_298K")
rho_w = [row["rho"] for row in iso if row["p"] == 1.0][0]        # mol L-1 at 1 bar
Vm_w = 1e-3 / rho_w                                    # m3 mol-1
kappa_w = (iso[2]["rho"] - iso[0]["rho"]) / (iso[2]["p"] - iso[0]["p"]) / rho_w   # bar-1
Vm_cu = species("Cu", "Vm_298_s") * 1e-6               # m3 mol-1
Vm_gr = species("C", "Vm_298_s") * 1e-6
Vm_di = species("C", "Vm_298_s_diamond") * 1e-6
Vm_id = R * T0 / P0                                    # ideal gas at 1 bar, m3 mol-1
val.add("s53-Vm-id-L", sig(Vm_id * 1e3, 4))            # 24.79 L mol-1
val.add("s53-Vm-w", sig(Vm_w * 1e6, 4))                # 18.07 cm3 mol-1
val.add("s53-Vm-cu", sig(Vm_cu * 1e6, 4))              # 7.113
# rise of G_m for one more bar, J mol-1
val.add("s53-dGbar-id", sig(Vm_id * BAR / 1e3, 3))     # kJ mol-1, 2.48
val.add("s53-dGbar-w", sig(Vm_w * BAR, 3))             # 1.81 J mol-1
val.add("s53-dGbar-cu", sig(Vm_cu * BAR, 3))           # 0.711 J mol-1
val.add("s53-ratio-bar", thousands(sig(Vm_id / Vm_w, 2)))   # about 1,400
# pressure rise that undoes the fall of G_m on warming by 1 K, S_m/V_m (bar)
val.add("s53-offset-w", sig(S_w / Vm_w / BAR, 3))      # 38.7 bar
# for the ideal gas the slope falls with pressure: RT ln(1 + dp/p deg) = S_m x 1 K gives
# dp = p deg (exp(S_m/RT) - 1) = 0.080 bar (the linear S_m/V_m gives 0.077); one figure, about 0.08
val.add("s53-offset-n2", sig(math.expm1(S_n2 * 1.0 / RT0) * P0 / BAR, 1))   # 0.08 bar

# Misconception: water vapor at 298.15 K
S_wg = species("H2O", "S_298_g")
Cp_wg = {row["T"]: row for row in species("H2O", "janaf_table_gas")}[T0]["Cp"]
val.add("s53-mc-S", sig(S_wg, 4))                      # 188.8
val.add("s53-mc-Cp", sig(Cp_wg, 4))                    # 33.59
val.add("s53-mc-TS", sig(S_wg + Cp_wg, 4))             # 222.4

# =========================================================================================
# 2. The ideal gas: G_m - G_m deg = RT ln(p/p deg)
# =========================================================================================
p_low = 0.01                                           # bar, chosen
val.add("s53-plow", f"{p_low:.2f}")
val.add("s53-Glow", mag(sig(RT0 * math.log(p_low) / 1e3, 3)))      # 11.4 kJ mol-1 below
val.add("s53-dS-low", sig(-R * math.log(p_low), 3))           # 38.3 J K-1 mol-1
val.add("s53-p2x", "2")
val.add("s53-G2x", sig(RT0 * math.log(2) / 1e3, 3))               # 1.72 kJ mol-1
# doubling from 1 to 2 bar or from 100 to 200 bar gives the same rise
for tag, x in (("a1", 1.0), ("a2", 2.0), ("b1", 100.0), ("b2", 200.0)):
    val.add(f"s53-dbl-{tag}", f"{x:.0f}")
assert abs(math.log(2.0 / 1.0) - math.log(200.0 / 100.0)) < 1e-12
val.add("s53-p-unit", "5")                                         # the logarithm of 5 bar
val.add("s53-cm3bar", sig(1e-6 * BAR, 1))                         # 1 cm3 bar = 0.1 J

# Quick example: from 1 bar to 200 bar, gas and liquid water
QP = 200.0                                             # bar, chosen (a filled gas cylinder)
q_gas = RT0 * math.log(QP)                             # J mol-1
q_w = Vm_w * (QP - 1.0) * BAR                          # J mol-1
val.add("s53-q-p", f"{QP:.0f}")
val.add("s53-q-dp", f"{QP - 1:.0f}")
val.add("s53-q-ln", sig(math.log(QP), 4))
val.add("s53-q-gas", sig(q_gas / 1e3, 3))              # 13.1 kJ mol-1
val.add("s53-q-w", sig(q_w / 1e3, 3))                  # 0.360 kJ mol-1
val.add("s53-q-ratio", sig(float(sig(q_gas / 1e3, 3)) / float(sig(q_w / 1e3, 3)), 2))   # 36, from the printed values

# Compressibility check for liquid water
val.add("s53-kappa-w", sig(kappa_w * 1e5, 3) + "e-5")   # 4.52e-5 bar-1, as Section 2.5 prints it
assert 1e-5 < kappa_w < 1e-4
FP = 300.0                                             # bar, end of the figure
val.add("s53-fig-pmax", f"{FP:.0f}")
val.add("s53-kap-shrink", sig(100 * kappa_w * (FP - 1), 2))        # 1.4 percent
val.add("s53-kap-corr", sig(100 * kappa_w * (FP - 1) / 2, 1))      # 0.7 percent

# =========================================================================================
# 3. Graphite and diamond at 298.15 K
# =========================================================================================
dfH_di = species("C", "dHf_298_s_diamond")             # kJ mol-1, 1.9 (two figures)
S_gr = species("C", "S_298_s")
S_di = species("C", "S_298_s_diamond")
dS_di = S_di - S_gr                                    # J K-1 mol-1
dfG_di = dfH_di - T0 * dS_di / 1e3                     # kJ mol-1, 2.9018
dV_di = Vm_di - Vm_gr                                  # m3 mol-1, negative
p_eq = P0 + dfG_di * 1e3 / (-dV_di)                    # Pa
val.add("s53-di-dH", f"{dfH_di:.1f}")
val.add("s53-di-Sgr", f"{S_gr:.2f}")
val.add("s53-di-Sdi", f"{S_di:.2f}")
val.add("s53-di-dS", mag(f"{dS_di:.2f}"))              # 3.36
val.add("s53-di-TdS", mag(dec(T0 * dS_di / 1e3, 2)))   # 1.00 kJ mol-1
val.add("s53-di-dG", dec(dfG_di, 1))                   # 2.9 kJ mol-1
val.add("s53-di-Vgr", f"{Vm_gr * 1e6:.3f}")
val.add("s53-di-Vdi", f"{Vm_di * 1e6:.3f}")
val.add("s53-di-dV", mag(f"{dV_di * 1e6:.3f}"))        # 1.881 cm3 mol-1
val.add("s53-di-perbar", sig(-dV_di * BAR, 3))         # 0.188 J mol-1 per bar
val.add("s53-di-p-GPa", sig(p_eq / 1e9, 2))            # 1.5 GPa
val.add("s53-di-p-bar", thousands(sig(p_eq / BAR, 2)))  # 15,000 bar
assert abs(float(sig(dfG_di, 2)) / float(f"{-dV_di * 1e6:.3f}") - float(sig(p_eq / 1e9, 2))) < 0.05
# sensitivities (problem): +-0.05 kJ mol-1 in dfH (rounding of 1.9) and +-0.20 J K-1 mol-1 in S
u_H = 0.05e3 / (-dV_di) / BAR                          # bar
u_S = T0 * 0.20 / (-dV_di) / BAR                       # bar
val.add("s53-p1-uH", f"{0.05:.2f}")
val.add("s53-p1-round", f"{0.1:.1f}")
val.add("s53-p1-uS", f"{0.20:.2f}")
val.add("s53-p1-dpH", sig(u_H, 2))                     # 270 bar
val.add("s53-p1-dpS", sig(u_S, 2))                     # 320 bar
val.add("s53-p1-TuS", sig(T0 * 0.20, 2))               # 60 J mol-1
u_Hp, u_Sp = float(sig(u_H, 2)), float(sig(u_S, 2))   # as printed
val.add("s53-p1-dpq", sig(math.hypot(u_Hp, u_Sp), 2))  # 420 bar combined
val.add("s53-p1-uH-J", f"{0.05e3:.0f}")               # 50 J mol-1
val.add("s53-p1-dpH-J", sig(0.05e3 / (-dV_di * 1e6), 3))   # J cm-3
val.add("s53-p1-dpS-J", sig(float(sig(T0 * 0.20, 2)) / (-dV_di * 1e6), 3))
val.add("s53-Jcm3-bar", f"{1 / (1e-6 * BAR):.0f}")  # 10 bar per J cm-3
val.add("s53-p1-pct", sig(100 * math.hypot(u_Hp, u_Sp) / (p_eq / BAR), 1))   # 3 percent
val.add("s53-di-p-GPa3", sig(p_eq / 1e9, 3))           # 1.54 GPa before rounding (problem only)
val.add("s53-p1-dpq-GPa", sig(float(sig(math.hypot(u_Hp, u_Sp), 2)) * BAR / 1e9, 2))   # 0.042 GPa
assert abs(dfG_di - 2.9018) < 1e-3 and abs(p_eq / BAR - 15428) < 2

# =========================================================================================
# 4. Gibbs-Helmholtz: ammonia synthesis, N2 + 3 H2 -> 2 NH3, at 700 K
# =========================================================================================
def dfG(sp, key_H, key_S, elems):
    """Standard Gibbs energy of formation at T0 (kJ mol-1) from dfH and S (registry convention)."""
    dS = species(sp, key_S) - sum(n * species(e, "S_298_g") for e, n in elems)
    return species(sp, key_H) - T0 * dS / 1e3


dfG_nh3 = r(dfG("NH3", "dHf_298_g", "S_298_g", (("N2", 0.5), ("H2", 1.5))), 1)   # -16.4
dfH_nh3 = r(species("NH3", "dHf_298_g"), 1)                                     # -45.9
G1 = 2 * dfG_nh3                                       # -32.8 kJ mol-1
H1 = 2 * dfH_nh3                                       # -91.8 kJ mol-1
dCp = 2 * cp("NH3", T0) - cp("N2", T0) - 3 * cp("H2", T0)   # J K-1 mol-1, -44.3
dCp_p = float(sig(dCp, 4))                             # -44.34, as Section 3.3 prints it
val.add("s53-k-dfG", mag(dec(dfG_nh3, 1)))
val.add("s53-k-dfH", mag(dec(dfH_nh3, 1)))
val.add("s53-k-G1", mag(dec(G1, 1)))
val.add("s53-k-H1", mag(dec(H1, 1)))
val.add("s53-k-dCp", mag(sig(dCp_p, 4)))
janaf_nh3 = {row["T"]: row["dGf"] for row in species("NH3", "janaf_gibbs_table")}


def gh_const(G1, H1, T1, T2):
    """dG(T2) with dH constant (kJ mol-1)."""
    return G1 * T2 / T1 + H1 * (1 - T2 / T1)


def gh_corr(dCp, T1, T2):
    """Extra term with a constant reaction heat capacity (kJ mol-1): -dCp[T2 ln(T2/T1) - (T2 - T1)]."""
    return -dCp * (T2 * math.log(T2 / T1) - (T2 - T1)) / 1e3


TR = 700.0                                             # K, the converter of Section 3.3
a1 = G1 * TR / T0
a2 = H1 * (1 - TR / T0)
GR_c = a1 + a2
br = TR * math.log(TR / T0) - (TR - T0)                # K
br_p = float(sig(br, 3))                               # 196 K, as printed
# v2 (D24, formatting 7): guard digits, rounded once at display (v1 rounded the bracket and both
# terms before adding them; the printed values here are unchanged, 8.7 and 55.4)
corr = -dCp_p * br / 1e3                               # kJ mol-1
GR = GR_c + corr
val.add("s53-k-TR", f"{TR:.0f}")
val.add("s53-k-ratio", sig(TR / T0, 4))                # 2.348
val.add("s53-k-a1", mag(dec(a1, 1)))                   # -77.0
val.add("s53-k-a2", dec(a2, 1))                        # +123.7
val.add("s53-k-GRc", dec(GR_c, 1))                     # 46.7
val.add("s53-k-ln", sig(math.log(TR / T0), 4))         # 0.8535
val.add("s53-k-br", sig(br, 3))                        # 196 K
val.add("s53-k-corr", dec(corr, 1))                    # 8.7
val.add("s53-k-GR", dec(GR, 1))                        # 55.4
val.add("s53-k-janaf", dec(2 * janaf_nh3[TR], 1))      # 54.4
val.add("s53-k-errc", dec(abs(GR_c - 2 * janaf_nh3[TR]), 1))
val.add("s53-k-err", dec(abs(GR - 2 * janaf_nh3[TR]), 1))
assert GR_c < 2 * janaf_nh3[TR] < GR
# Your turn at 600 K
YT = 600.0
yt_c = gh_const(G1, H1, T0, YT)
yt = yt_c + gh_corr(dCp_p, T0, YT)                     # v2 (PC-031): 32.2, not 32.1 from rounded terms
val.add("s53-k-yt-T", f"{YT:.0f}")
val.add("s53-k-yt-c", dec(yt_c, 1))
val.add("s53-k-yt", dec(yt, 1))
val.add("s53-k-yt-janaf", dec(2 * janaf_nh3[YT], 1))
val.add("s53-k-dT", dec(TR - T0, 2))                  # 401.85 K
# Closing paragraph: the constant-dH estimate at 400 K against the tabulated value
T4 = 400.0
g4c = gh_const(G1, H1, T0, T4)
val.add("s53-k-T400", f"{T4:.0f}")
val.add("s53-k-400c", mag(dec(g4c, 1)))                # -12.7 (sign in TeX)
val.add("s53-k-400tab", mag(dec(2 * janaf_nh3[T4], 1)))   # -11.9
val.add("s53-k-400err", dec(abs(r(g4c, 1) - r(2 * janaf_nh3[T4], 1)), 1))
assert g4c < 0 and janaf_nh3[T4] < 0
val.add("s53-k-br400", sig(T4 * math.log(T4 / T0) - (T4 - T0), 3))   # 15.7 K, against 196 K at 700 K

# =========================================================================================
# 5. Exercises and problems
# =========================================================================================
# E1: medical oxygen cylinder at 20.0 degC, filled from 1.00 bar to 150 bar
e1_TC, e1_p = 20.0, 150.0
e1_T = r(e1_TC + TC0, 1)                               # 293.2 K (keeps the decimal of 20.0)
e1_RT = R * e1_T
e1_dG = e1_RT * math.log(e1_p / 1.0)
e1_n = 300.0                                           # mol in the cylinder (chosen)
val.add("s53-e1-TC", f"{e1_TC:.1f}")
val.add("s53-e1-T", f"{e1_T:.1f}")
val.add("s53-e1-p", f"{e1_p:.0f}")
val.add("s53-e1-RT", sig(e1_RT / 1e3, 4))
val.add("s53-e1-ln", sig(math.log(e1_p), 4))
val.add("s53-e1-dG", sig(e1_dG / 1e3, 3))              # kJ mol-1
val.add("s53-e1-dS", sig(R * math.log(e1_p), 3))       # J K-1 mol-1 (magnitude; it falls)
val.add("s53-e1-n", f"{e1_n:.0f}")
val.add("s53-e1-nG", thousands(sig(e1_n * e1_dG / 1e3, 3)))   # kJ for the whole cylinder

# E2: liquid water compressed to 1000 bar, with and without kappa_T
e2_p = 1000.0
e2_dp = e2_p - 1.0
kap_p = float(sig(kappa_w, 3))                         # 4.52e-5 bar-1, as printed
Vm_w_p = float(sig(Vm_w * 1e6, 4))                     # 18.07 cm3 mol-1, as printed
e2_G0 = Vm_w_p * 1e-6 * e2_dp * BAR                    # J mol-1
e2_f = kap_p * e2_dp / 2
val.add("s53-e2-p", thousands(f"{e2_p:.0f}"))
val.add("s53-e2-dp", f"{e2_dp:.0f}")
val.add("s53-e2-G0", sig(e2_G0 / 1e3, 4))              # 1.805 kJ mol-1
val.add("s53-e2-f", sig(100 * e2_f, 3))                # 2.26 percent (three figures, so the
e2_G1 = float(sig(e2_G0 / 1e3, 4)) * (1 - float(sig(100 * e2_f, 3)) / 100)   # printed chain adds up)
val.add("s53-e2-G1", sig(e2_G1, 4))                    # 1.764 kJ mol-1
val.add("s53-e2-shrink", sig(100 * kap_p * e2_dp, 2))  # 4.5 percent

# E3: oxygen warmed by 10 K at 1 bar from 298.15 K
e3_dT = 10.0
S_o2 = species("O2", "S_298_g")
cp_o2 = cp("O2", T0)
val.add("s53-e3-dT", f"{e3_dT:.0f}")
val.add("s53-e3-S", sig(S_o2, 4))                      # 205.2
val.add("s53-e3-dG", mag(sig(-S_o2 * e3_dT / 1e3, 3)))  # 2.05 kJ mol-1 (falls)
val.add("s53-e3-cp", sig(cp_o2, 4))                    # 29.38
val.add("s53-e3-dH", sig(cp_o2 * e3_dT / 1e3, 3))      # 0.294 kJ mol-1
# second-order estimate: G falls by S dT + Cp dT^2/(2T)
val.add("s53-e3-ratio", WORDS[int(sig(S_o2 / cp_o2, 1))])   # about seven times (spelled out)

# E4: H2 + 1/2 O2 -> H2O(g) at 500 K with constant dH
dfG_wg = r(dfG("H2O", "dHf_298_g", "S_298_g", (("H2", 1.0), ("O2", 0.5))), 1)   # -228.6
dfH_wg = r(species("H2O", "dHf_298_g"), 1)                                     # -241.8
e4_T = 500.0
e4_G = gh_const(dfG_wg, dfH_wg, T0, e4_T)
e4_dS = (dfH_wg - dfG_wg) / T0                          # kJ K-1 mol-1
e4_G_alt = dfH_wg - e4_T * e4_dS
janaf_wg = {row["T"]: row["dGf"] for row in species("H2O", "janaf_gibbs_table_gas")}
val.add("s53-e4-G0", mag(dec(dfG_wg, 1)))
val.add("s53-e4-H0", mag(dec(dfH_wg, 1)))
val.add("s53-e4-T", f"{e4_T:.0f}")
val.add("s53-e4-ratio", sig(e4_T / T0, 4))             # 1.677
val.add("s53-e4-a1", mag(dec(dfG_wg * e4_T / T0, 1)))
val.add("s53-e4-a2", dec(dfH_wg * (1 - e4_T / T0), 1))
val.add("s53-e4-G", mag(dec(e4_G, 1)))
val.add("s53-e4-dS", mag(sig(e4_dS * 1e3, 3)))         # J K-1 mol-1
val.add("s53-e4-TdS", dec(abs(e4_T * e4_dS), 1))
val.add("s53-e4-janaf", mag(dec(janaf_wg[e4_T], 1)))
val.add("s53-e4-err", dec(abs(r(e4_G, 1) - r(janaf_wg[e4_T], 1)), 1))
assert abs(e4_G - e4_G_alt) < 1e-9

# E5: dfH of NH3 from dfG at 400 K and 500 K (JANAF), slope of dG/T against 1/T
g4, g5 = janaf_nh3[400.0], janaf_nh3[500.0]
e5_x4, e5_x5 = g4 / 400.0, g5 / 500.0                  # kJ K-1 mol-1
e5_H = (e5_x5 - e5_x4) / (1 / 500.0 - 1 / 400.0)
janaf_h = {row["T"]: row["dHf"] for row in species("NH3", "janaf_table")}
val.add("s53-e5-T4", "400")
val.add("s53-e5-T5", "500")
val.add("s53-e5-G4", mag(f"{g4:.3f}"))                 # -5.941
val.add("s53-e5-G5", f"{g5:.3f}")                      # 4.800
val.add("s53-e5-x4", mag(sig(e5_x4 * 1e3, 4)))         # J K-1 mol-1: -14.85
val.add("s53-e5-x5", sig(e5_x5 * 1e3, 4))              # 9.600
val.add("s53-e5-dx", sig((e5_x5 - e5_x4) * 1e3, 4))    # 24.45
val.add("s53-e5-dinv", sig((1 / 400.0 - 1 / 500.0) * 1e4, 3) + "e-4")   # 5.00e-4 K-1
val.add("s53-e5-H", mag(sig(e5_H, 3)))                 # 48.9 kJ mol-1
val.add("s53-e5-H4", mag(f"{janaf_h[400.0]:.1f}"))
val.add("s53-e5-H5", mag(f"{janaf_h[500.0]:.1f}"))
assert janaf_h[500.0] < e5_H < janaf_h[400.0]

# E6: the pressure at which liquid water gains as much G_m as an ideal gas doubled in pressure
e6_G = RT0 * math.log(2)                               # J mol-1
e6_dp = e6_G / (Vm_w_p * 1e-6) / BAR                   # bar
val.add("s53-e6-G", sig(e6_G, 4))                      # J mol-1
val.add("s53-e6-dp", sig(e6_dp, 3))                    # 951 bar
val.add("s53-e6-Jcm3", sig(float(sig(e6_G, 4)) / Vm_w_p, 3))   # 95.1 J cm-3
val.add("s53-e6-p", sig(e6_dp + 1, 3))                 # 952 bar
val.add("s53-e6-pct", sig(100 * kap_p * e6_dp / 2, 1))   # about 2 percent

# P2: H2 + 1/2 O2 -> H2O(g) at 1000 K: constant dH, then constant dCp (Kirchhoff)
p2_T = 1000.0
dCp_w = Cp_wg - cp("H2", T0) - 0.5 * cp("O2", T0)
dCp_w_p = r(dCp_w, 2)
p2_c = gh_const(dfG_wg, dfH_wg, T0, p2_T)
# v2 (D24, PC-031 C5.7): the bracket is no longer rounded to 508 K before use, and the correction
# is added before rounding; the solution shows the bracket and the correction with a guard digit
p2_br = p2_T * math.log(p2_T / T0) - (p2_T - T0)       # 508.3 K
p2_corr = -dCp_w_p * p2_br / 1e3
p2 = p2_c + p2_corr
val.add("s53-p2-T", f"{p2_T:.0f}")
val.add("s53-p2-cpw", sig(Cp_wg, 4))
val.add("s53-p2-cph2", sig(cp("H2", T0), 4))
val.add("s53-p2-cpo2", sig(cp("O2", T0), 4))
val.add("s53-p2-dCp", mag(dec(dCp_w_p, 2)))            # 9.94
val.add("s53-p2-a1", mag(dec(dfG_wg * p2_T / T0, 1)))
val.add("s53-p2-a2", dec(dfH_wg * (1 - p2_T / T0), 1))
val.add("s53-p2-c", mag(dec(p2_c, 1)))
val.add("s53-p2-ln", sig(math.log(p2_T / T0), 6))
val.add("s53-p2-ratio", sig(p2_T / T0, 4))            # 3.354
val.add("s53-p2-dT", dec(p2_T - T0, 2))                # 701.85 K
val.add("s53-p2-br", sig(p2_br, 4))
val.add("s53-p2-corr", dec(p2_corr, 2))
val.add("s53-p2-G", mag(dec(p2, 1)))
val.add("s53-p2-janaf", mag(dec(janaf_wg[p2_T], 1)))
val.add("s53-p2-errc", dec(abs(p2_c - janaf_wg[p2_T]), 1))
val.add("s53-p2-err", dec(abs(p2 - janaf_wg[p2_T]), 1))
assert dCp_w < 0 and p2_c < janaf_wg[p2_T]

# =========================================================================================
# 6. Figure: G_m(p) - G_m(p deg) at 298.15 K for an ideal gas and for liquid water
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
pp = np.linspace(1.0, FP, 600)
g_gas = RT0 * np.log(pp) / 1e3                         # kJ mol-1
g_w = Vm_w * (pp - 1.0) * BAR / 1e3
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(pp, g_gas, color=GARNET, lw=1.5)
ax.plot(pp, g_w, color=BLUE, lw=1.5, ls=(0, (5, 2)))
ax.text(160, RT0 * math.log(160) / 1e3 - 1.6, "ideal gas", color=GARNET, ha="left", va="top",
        fontsize=8)
ax.text(160, Vm_w * 159 * BAR / 1e3 + 0.6, "liquid water", color=BLUE, ha="left", va="bottom",
        fontsize=8)
YLO, YHI = -1, 16
ax.set_xlim(0, FP)
ax.set_ylim(YLO, YHI)
ax.set_yticks([0, 5, 10, 15])
ax.set_xlabel("Pressure, $p$/bar")
# the standard mark is the Unicode degree sign in Arial (mathtext \circ comes from cmsy10 as U+00B1)
ax.set_ylabel("Rise in molar Gibbs energy,\n($G_\\mathrm{m}-G_\\mathrm{m}$°)/(kJ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch05_03_pressure." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch05_03_pressure.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure/bar", "Ideal gas, (Gm − Gm°)/(kJ mol−1)",
                "Liquid water, (Gm − Gm°)/(kJ mol−1)"])
    for x in [1, 2, 5, 10, 20, 50] + list(range(100, int(FP) + 1, 50)):
        w.writerow([f"{x:.0f}", f"{RT0 * math.log(x) / 1e3:.3f}",
                    f"{Vm_w * (x - 1) * BAR / 1e3:.3f}"])

g10 = RT0 * math.log(10) / 1e3
gmax = RT0 * math.log(FP) / 1e3
wmax = Vm_w * (FP - 1) * BAR / 1e3
val.add("s53-fig-alt", (
    f"Graph of molar Gibbs energy against pressure at {dec(T0, 2)} K: the ideal-gas curve climbs "
    "by kilojoules per mole, while liquid water stays near zero."))
val.add("s53-fig-long", (
    f"The horizontal axis shows pressure from 0 to {FP:.0f} bar, the vertical axis the rise of the "
    f"molar Gibbs energy above its value at 1 bar, from −{abs(YLO)} to {YHI} kJ per mole, both at "
    f"{dec(T0, 2)} K. The solid curve for an ideal gas rises steeply at low pressure and then ever "
    f"more slowly, following the logarithm of the pressure: it reaches {sig(g10, 3)} kJ per mole at "
    f"10 bar and {sig(gmax, 3)} kJ per mole at {FP:.0f} bar. The dashed line for liquid water is "
    f"straight and stays close to the axis, reaching only {sig(wmax, 2)} kJ per mole at "
    f"{FP:.0f} bar."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\~$"), (key, text)
val.write()
print("Vm_w %.4f cm3, kappa %.4e /bar, Vm_id %.3f L" % (Vm_w * 1e6, kappa_w, Vm_id * 1e3))
print("quick: gas %.3f kJ, water %.4f kJ, ratio %.1f" % (q_gas / 1e3, q_w / 1e3, q_gas / q_w))
print("diamond: dG %.4f kJ, dV %.3f cm3, p %.0f bar; uH %.0f uS %.0f" % (
    dfG_di, dV_di * 1e6, p_eq / BAR, u_H, u_S))
print("NH3: G1 %.1f H1 %.1f dCp %.2f -> 700 K: const %.2f, corr %.2f, total %.2f, janaf %.2f" % (
    G1, H1, dCp, GR_c, corr, GR, 2 * janaf_nh3[TR]))
print("  600 K: const %.2f total %.2f janaf %.2f" % (yt_c, yt, 2 * janaf_nh3[YT]))
print("E4 %.2f janaf %.3f; E5 %.2f; P2 const %.2f corr %.2f total %.2f janaf %.3f (dCp %.3f)" % (
    e4_G, janaf_wg[e4_T], e5_H, p2_c, p2_corr, p2, janaf_wg[p2_T], dCp_w))
