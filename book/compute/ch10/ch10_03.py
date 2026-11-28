"""Section 10.3 Reactions that run both ways or in sequence: every number, the figures and data.

Writes compute/out/ch10_03.tex (values for the text, the boxes, the Euler table, the practice
items, challenges and solutions, alt text and long descriptions) and
figures/ch10_03_relax.{pdf,svg,csv} and figures/ch10_03_chain.{pdf,svg,csv}.

Registry values used (registry/data.json):
  kinetics.lactose_mutarotation: K_c_eq (1.596), k_sum (1.117 h-1), k_alpha (0.687 h-1), 25 degC.
  kinetics.N2O4_dissociation.kinf_iupac (4.4e6 s-1 at 298 K) and
    kinetics.NO2_dimerization.kinf_iupac (1.0e-12 cm3 molecule-1 s-1), both high-pressure limits,
    rate convention v = k[N2O4] and v = -1/2 d[NO2]/dt = k[NO2]^2, so Kc = kf/kr with no factor 2.
  species.NO2 and N2O4 dGf_298_g (JANAF) for the thermochemical K at 298.15 K.
  kinetics.H_OH_recombination.k_25C_eigen (1.4e11 L mol-1 s-1); species.H2O.pKw_iapws_table (25 degC);
    species.H2O.liquid_density_isobar_1bar (298.15 K, mol L-1) for C1.
  kinetics.fast_reaction_methods.relaxation_time_resolution_eigen (about 50 ns).
  kinetics.Mo99_decay.half_life, Tc99m_decay.half_life, Tc99_decay.half_life.
  constants k_B, N_A (R = k_B N_A).

Registry check (work/ch10/flags_registry.json), as it touches this section:
  N3: the NO2 dimerization constant is used here only together with the fast reverse
    dissociation, as the ratio kf/kr; no second-order half-life of NO2 is printed.
  N5: the Eigen source locators are a registry matter; values and pages are right, nothing added.
  N8: Mo99_decay.beta_branch_to_Tc99m_level (82.2 percent) is not used. The chain is computed per
    unit of feeding (as if every 99Mo decay gave 99mTc), and the text says in words that most but
    not all 99Mo decays feed 99mTc. t_max does not depend on the fraction.
  N1, N2, N4, N6, N7 concern other sections' values.

Stated choices (illustrative, printed as such): lactose total concentration 0.100 mol L-1 for the
misconception box; a strong-acid solution at pH 5.00 for P3; Euler steps of 4 h and 2 h for the
generator, 0.25 h for P5; a hypothetical daughter half-life of 2.00 h for P4; a hypothetical
chain with two equal half-lives (that of 99mTc) for C2. Editor, 2026-11-13: Euler steps of 17 h
(between 1/k2 and 2/k2) and 20 h (beyond 2/k2) for the step-size paragraph; 1.00 h and the
0.100 mol L-1 of the misconception box for the trial-exponential practice item.

Rounding: every printed result is computed from the values as printed (sig() of
compute/registry.py), so that a reader who repeats a step gets the printed digits.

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

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()                 # J K-1 mol-1
NA = const("N_A")                  # mol-1
P_STD = 1e5                        # Pa, standard pressure (1 bar)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
KIN = DATA["kinetics"]

val = Values("ch10_03")


def kv(group, prop):
    return KIN[group][prop]["value"]


def sci(x, n=2):
    """Mantissa and exponent strings of x in scientific notation, mantissa to n figures."""
    e = math.floor(math.log10(abs(x)))
    ms = sig(x / 10 ** e, n)
    if abs(float(ms)) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def scif(ms, es):
    return float(ms) * 10 ** int(es)


def add_sci(key, x, n=2):
    ms, es = sci(x, n)
    val.add(key + "-m", ms)
    val.add(key + "-e", es)
    return scif(ms, es)


# =======================================================================================
# 1. Lactose mutarotation, alpha (A) <=> beta (B), 25 degC
# =======================================================================================
K_LAC = kv("lactose_mutarotation", "K_c_eq")          # c_beta,eq / c_alpha,eq
KSUM = kv("lactose_mutarotation", "k_sum")             # h-1
KF = kv("lactose_mutarotation", "k_alpha")             # h-1, alpha -> beta
T_LAC_C = 25                                           # degC, the source's temperature
val.add("s103-lac-tC", f"{T_LAC_C}")
val.add("s103-lac-TK", f"{T_LAC_C + 273.15:.0f}")      # 298 K (decimals of the input)
val.add("s103-lac-K", f"{K_LAC}")
val.add("s103-lac-ksum", f"{KSUM}")
val.add("s103-lac-kf", f"{KF}")
KR = float(sig(KSUM - KF, 3))                          # 0.430 from the printed 1.117 - 0.687
val.add("s103-lac-kr", sig(KR, 3))
val.add("s103-lac-Kk", sig(KF / KR, 3))                # K from the two rate constants
assert abs(KF / KR - K_LAC) / K_LAC < 0.005
tau_h = 1 / KSUM
val.add("s103-lac-tau-h", sig(tau_h, 3))
val.add("s103-lac-tau-min", sig(60 * float(sig(tau_h, 3)), 3))
P90 = 90                                               # percent of the change (lead)
val.add("s103-lac-p90", f"{P90}")
t90 = -math.log(1 - P90 / 100) / KSUM
assert abs(t90 - math.log(10) / KSUM) < 1e-12
# editor 2026-11-13: printed as tau ln 10 with ln 10 to four figures and the printed tau
LN10 = float(sig(math.log(10), 4))                     # 2.303
t90_p = float(sig(tau_h, 3)) * LN10
assert sig(t90_p, 3) == sig(t90, 3)
val.add("s103-lac-t90", sig(t90_p, 3))
val.add("s103-lac-ln10", sig(LN10, 4))
feq = K_LAC / (1 + K_LAC)
val.add("s103-lac-feq", sig(feq, 3))
val.add("s103-lac-1pK", sig(1 + K_LAC, 4))             # 1 + K = 2.596
val.add("s103-lac-einv", sig(math.exp(-1), 3))         # 1/e = 0.368
val.add("s103-lac-gap", sig(100 * (1 - math.exp(-1)), 2))   # percent of the gap closed in tau

# Worked example: kf and kr from K and kf + kr; f_eq; t for 99 percent of the change
ex_kr = float(sig(KSUM / (1 + K_LAC), 3))
ex_kf = float(sig(KSUM - ex_kr, 3))                    # printed step: 1.117 - 0.430 = 0.687
val.add("s103-ex-kf", sig(ex_kf, 3))
val.add("s103-ex-kr", sig(ex_kr, 3))
assert sig(ex_kf, 3) == sig(KF, 3)                     # the source's k_alpha is recovered
assert sig(K_LAC * KSUM / (1 + K_LAC), 3) == sig(ex_kf, 3)
val.add("s103-ex-feq", sig(feq, 3))
P99 = 99                                               # percent of the change (example)
val.add("s103-ex-p99", f"{P99}")
val.add("s103-ex-frac", f"{1 - P99 / 100:.2f}")        # 0.01 of the gap left
val.add("s103-ex-inv", f"{1 / (1 - P99 / 100):.0f}")   # 100
# editor 2026-11-13: ln 100 printed to four figures, so the division does not move the result
val.add("s103-ex-ln100", sig(math.log(100), 4))
t99 = float(sig(math.log(100), 4)) / KSUM
assert sig(t99, 3) == sig(math.log(100) / KSUM, 3)
val.add("s103-ex-t99", sig(t99, 3))
# Your turn: fraction beta after 30 min from pure alpha
YT_T = 0.500                                           # h (30 min)
val.add("s103-yt-tmin", "30")
val.add("s103-yt-th", f"{YT_T:.3f}")
f30 = float(sig(feq, 3)) * (1 - math.exp(-KSUM * YT_T))
val.add("s103-yt-f", sig(f30, 3))

# Misconception: equal rates at equilibrium, illustrative total 0.100 mol L-1
C_LAC = 0.100                                          # mol L-1 (stated as illustrative)
val.add("s103-mis-c", f"{C_LAC:.3f}")
cA_eq = float(sig(C_LAC / (1 + K_LAC), 3))
cB_eq = float(sig(C_LAC - cA_eq, 3))
val.add("s103-mis-cA", sig(cA_eq, 3))
val.add("s103-mis-cB", sig(cB_eq, 3))
v_f = float(sig(KF * cA_eq, 3))
v_r = float(sig(KR * cB_eq, 3))
assert sig(v_f, 3) == sig(v_r, 3), (v_f, v_r)
val.add("s103-mis-v", sig(v_f, 3))
v0 = float(sig(KF * C_LAC, 3))
val.add("s103-mis-v0", sig(v0, 3))
val.add("s103-mis-pct", f"{100 * v_f / v0:.0f}")

# =======================================================================================
# 2. N2O4 <=> 2 NO2 at 298 K: K from the two rate constants against thermochemistry
# =======================================================================================
kinf_d = kv("N2O4_dissociation", "kinf_iupac")
kinf_r = kv("NO2_dimerization", "kinf_iupac")
kf_n = kinf_d["kinf_298"]                              # s-1
kr_n = kinf_r["C"]                                     # cm3 molecule-1 s-1, T-independent
assert kinf_r["n"] == 0 and kinf_r["E_over_R"] == 0
T_N = 298.0                                            # K (IUPAC "298 K")
val.add("s103-n-T", f"{T_N:.0f}")
kfn = add_sci("s103-n-kf", kf_n, 2)
krn = add_sci("s103-n-kr", kr_n, 2)
krn_L = add_sci("s103-n-krL", krn * NA / 1000.0, 2)    # L mol-1 s-1 (10.1's conversion)
add_sci("s103-n-Kcm", kfn / krn, 2)                    # molecule cm-3
Kc_L = add_sci("s103-n-Kc", kfn / krn_L, 2)            # mol L-1, from the printed values
# c° R T / p°, a pure number, from the printed R in L bar K-1 mol-1 (editor 2026-11-13)
R_Lbar = float(sig(R * 1000.0 / P_STD, 4))            # 0.08314 L bar K-1 mol-1
val.add("s103-n-RL", sig(R_Lbar, 4))
val.add("s103-cstd", "1")                              # c° = 1 mol L-1 (definition)
val.add("s103-pstd", f"{P_STD / 1e5:.0f}")            # p° = 1 bar (definition)
fac = float(sig(R_Lbar * T_N, 3))
assert sig(fac, 3) == sig(1000.0 * R * T_N / P_STD, 3)
val.add("s103-n-fac", sig(fac, 3))
K_kin = float(sig(Kc_L * fac, 2))
val.add("s103-n-Kkin", sig(K_kin, 2))
dGr = 2 * species("NO2", "dGf_298_g") - species("N2O4", "dGf_298_g")   # kJ mol-1, 298.15 K
# editor-in-chief 2026-11-13 (formatting.md §7): Gibbs energies print to 0.1 kJ mol-1; K is
# computed from the printed value and given to two figures, like the kinetic K it is compared with
dGr = float(f"{dGr:.1f}")
val.add("s103-n-dG", f"{dGr:.1f}")
val.add("s103-n-Tth", "298.15")                       # K, the JANAF row (exact standard T)
K_th = float(sig(math.exp(-dGr * 1000 / (R * 298.15)), 2))
val.add("s103-n-Kth", sig(K_th, 2))
val.add("s103-n-ratio", sig(K_kin / K_th, 2))
# reliabilities stated on the data sheets (registry conditions): +/-0.4 and +/-0.3 in log k
assert "log k = +/-0.4" in KIN["N2O4_dissociation"]["kinf_iupac"]["conditions"]
assert "log k = +/-0.3" in KIN["NO2_dimerization"]["kinf_iupac"]["conditions"]
val.add("s103-n-rel-d", "0.4")
val.add("s103-n-rel-r", "0.3")
val.add("s103-n-fd", sig(10 ** 0.4, 2))                # factor 2.5
val.add("s103-n-fr", sig(10 ** 0.3, 2))                # factor 2.0
assert 1 / 10 ** 0.4 < K_kin / K_th < 10 ** 0.4

# =======================================================================================
# 3. Temperature jump: water at 25 degC
# =======================================================================================
k_w = kv("H_OH_recombination", "k_25C_eigen")         # L mol-1 s-1
T_W = 25
pKw = [r["pKw"] for r in DATA["species"]["H2O"]["pKw_iapws_table"]["value"] if r["t"] == T_W][0]
val.add("s103-w-tC", f"{T_W}")
val.add("s103-w-TK", f"{T_W + 273.15:.0f}")
kw = add_sci("s103-w-k", k_w, 2)
val.add("s103-w-pKw", f"{pKw:.2f}")
val.add("s103-w-halfpKw", f"{pKw / 2:.3f}")
cH = add_sci("s103-w-cH", 10 ** (-pKw / 2), 3)         # mol L-1, [H+] = [OH-]
csum = add_sci("s103-w-csum", 2 * cH, 3)
inv_tau = add_sci("s103-w-invtau", kw * csum, 2)       # s-1 (used in C1 only)
tau_w = 1 / (kw * csum)                                # from the printed k and sum, not 1/2.8e4
val.add("s103-w-tau-us", sig(tau_w * 1e6, 2))         # microseconds
assert sig(tau_w * 1e6, 2) == "35"
res = kv("fast_reaction_methods", "relaxation_time_resolution_eigen")
val.add("s103-res-ns", f"{res * 1e9:.0f}")
# the dissociation term of 1/tau, k_f = k_r Kw/[H2O], is negligible (C1)
rho_w = [r["rho"] for r in DATA["species"]["H2O"]["liquid_density_isobar_1bar"]["value"]
         if abs(r["T"] - 298.15) < 1e-6][0]            # mol L-1
cw = float(sig(rho_w, 3))
val.add("s103-c1-cw", sig(cw, 3))
Kw_c = add_sci("s103-c1-Kw", 10 ** -pKw, 3)
kdiss = add_sci("s103-c1-kd", kw * Kw_c / cw, 2)        # s-1
add_sci("s103-c1-ratio", kdiss / inv_tau, 1)
assert kdiss / inv_tau < 1e-6

# =======================================================================================
# 4. 99Mo -> 99mTc -> 99Tc: consecutive first-order steps (A -> B -> C), per unit feeding
# =======================================================================================
th_mo = kv("Mo99_decay", "half_life")                 # h
th_tc = kv("Tc99m_decay", "half_life")                # h
th_99 = kv("Tc99_decay", "half_life")                 # a
val.add("s103-mo-th", f"{th_mo}")
val.add("s103-tc-th", f"{th_tc}")
val.add("s103-99-th-m", sci(th_99, 4)[0])
val.add("s103-99-th-e", sci(th_99, 4)[1])
val.add("s103-ln2", sig(math.log(2), 4))
k1 = float(sig(math.log(2) / th_mo, 5))               # h-1, printed 0.010514
k2 = float(sig(math.log(2) / th_tc, 5))               # h-1, printed 0.11539
val.add("s103-k1", sig(k1, 5))
val.add("s103-k2", sig(k2, 5))
r21 = float(sig(k2 / k1, 4))
val.add("s103-k2k1", sig(r21, 4))
dk = float(sig(k2 - k1, 5))
val.add("s103-dk", sig(dk, 5))
lnr = float(sig(math.log(r21), 4))
val.add("s103-lnr", sig(lnr, 4))
tmax = lnr / dk
val.add("s103-tmax", sig(tmax, 3))
tmax_exact = math.log((math.log(2) / th_tc) / (math.log(2) / th_mo)) / (
    math.log(2) / th_tc - math.log(2) / th_mo)
assert sig(tmax, 3) == sig(tmax_exact, 3) == "22.8", (tmax, tmax_exact)
# v2 (D24, pass 8): the worked t_max in the section prose with three figures, from unrounded rate
# constants; the five-figure keys above stay for the solutions and the challenge prompt
k1_full, k2_full = math.log(2) / th_mo, math.log(2) / th_tc
val.add("s103-k1p", sig(k1_full, 3))                            # 0.0105 h-1
val.add("s103-k2p", sig(k2_full, 3))                            # 0.115 h-1
val.add("s103-k2k1p", sig(k2_full / k1_full, 3))                # 11.0
val.add("s103-dkp", sig(k2_full - k1_full, 3))                  # 0.105 h-1


def B_exact(t, ka=k1, kb=k2):
    return ka / (kb - ka) * (math.exp(-ka * t) - math.exp(-kb * t))


Bmax = B_exact(tmax_exact)
val.add("s103-bmax", sig(Bmax, 3))
val.add("s103-bmax-pct", sig(100 * Bmax, 2))
assert abs(Bmax - k1 / k2 * math.exp(-k1 * tmax_exact)) < 1e-6   # k1[A] = k2[B] at the peak
# transient equilibrium: [B]/[A] -> k1/(k2 - k1)
ratio_inf = k1 / dk
val.add("s103-ratio-inf", sig(ratio_inf, 3))
val.add("s103-k1k2", sig(k1 / k2, 3))                 # ratio of the two rate constants
val.add("s103-k2k1-round", f"{k2 / k1:.0f}")          # "about 11 times"
# the generator: amount at t_max relative to 1 h and to 6 h after elution (In practice)
GEN_T = 6                                              # h after a wash (In practice)
val.add("s103-gen-t", f"{GEN_T}")
val.add("s103-gen-6h", sig(B_exact(float(GEN_T)) / Bmax * 100, 2))   # percent of the peak

# =======================================================================================
# 5. Euler method for the generator; the table uses dt = 4 h, computed from printed values
# =======================================================================================
DT1, DT2 = 4.0, 2.0                                   # h
val.add("s103-eu-dt1", f"{DT1:.0f}")
val.add("s103-eu-dt2", f"{DT2:.0f}")
k1dt = float(sig(k1 * DT1, 4))
k2dt = float(sig(k2 * DT1, 4))
val.add("s103-eu-k1dt", sig(k1dt, 4))
val.add("s103-eu-k2dt", sig(k2dt, 4))
NSTEP = 4
A_t, B_t = [1.0], [0.0]
for n in range(NSTEP):
    a_new = float(sig(A_t[-1] - k1dt * A_t[-1], 4))
    # editor 2026-11-13: the two products rounded as printed, so the written-out sum adds up
    up = float(sig(k1dt * A_t[-1], 4))
    down = float(sig(k2dt * B_t[-1], 4)) if B_t[-1] != 0 else 0.0
    b_new = B_t[-1] + up - down
    b_new = float(sig(b_new, 4)) if b_new != 0 else 0.0
    A_t.append(a_new)
    B_t.append(b_new)
for n in range(NSTEP + 1):
    t = n * DT1
    val.add(f"s103-eu-t{n}", f"{t:.0f}")
    val.add(f"s103-eu-a{n}", "1" if n == 0 else sig(A_t[n], 4))
    val.add(f"s103-eu-b{n}", "0" if n == 0 else sig(B_t[n], 4))
    val.add(f"s103-eu-x{n}", "0" if n == 0 else sig(B_exact(t), 4))
# the second step written out in the text
val.add("s103-eu-s2a", sig(k1dt * A_t[1], 4))
val.add("s103-eu-s2b", sig(k2dt * B_t[1], 4))


def euler(dt, tend):
    """Full-precision Euler integration of A -> B -> C (fractions of the initial A)."""
    a, b, c, out = 1.0, 0.0, 0.0, [(0.0, 1.0, 0.0, 0.0)]
    n = 0
    while n * dt < tend - 1e-9:
        a, b, c = a - dt * k1 * a, b + dt * (k1 * a - k2 * b), c + dt * k2 * b
        n += 1
        out.append((n * dt, a, b, c))
    return out


eu1 = euler(DT1, 48.0)
eu2 = euler(DT2, 48.0)
# the printed table agrees with full-precision Euler to its printed figures (+-1 in the last)
for n in range(1, NSTEP + 1):
    print("table vs full Euler", n, B_t[n], eu1[n][2], A_t[n], eu1[n][1])
    assert abs(eu1[n][2] - B_t[n]) / B_t[n] < 5e-4 and abs(eu1[n][1] - A_t[n]) < 2e-4
# conservation: a + b + c = 1 at every step
assert all(abs(a + b + c - 1) < 1e-12 for _, a, b, c in eu1 + eu2)
T_CMP = 24.0                                          # h, a step of both, close to t_max
b1 = [b for t, a, b, c in eu1 if abs(t - T_CMP) < 1e-9][0]
b2 = [b for t, a, b, c in eu2 if abs(t - T_CMP) < 1e-9][0]
bx = B_exact(T_CMP)
val.add("s103-eu-tc", f"{T_CMP:.0f}")
val.add("s103-eu-b24-1", sig(b1, 4))
val.add("s103-eu-b24-2", sig(b2, 4))
val.add("s103-eu-b24-x", sig(bx, 4))
e1 = 100 * (float(sig(b1, 4)) - float(sig(bx, 4))) / float(sig(bx, 4))
e2 = 100 * (float(sig(b2, 4)) - float(sig(bx, 4))) / float(sig(bx, 4))
val.add("s103-eu-err1", sig(e1, 2))
val.add("s103-eu-err2", sig(e2, 2))
assert 1.7 < e1 / e2 < 2.1
# too long a step: k2 dt > 2 makes the factor 1 - k2 dt < -1, and B swings with growing size
DT_BAD = 20.0                                         # h (stated)
val.add("s103-eu-dtbad", f"{DT_BAD:.0f}")
val.add("s103-eu-k2dtbad", sig(k2 * DT_BAD, 3))
val.add("s103-eu-fbad", sig(1 - float(sig(k2 * DT_BAD, 3)), 3))   # 1 - k2 dt, negative
val.add("s103-eu-lim", sig(2 / k2, 3))                 # h, the largest stable step
val.add("s103-eu-inv-k2", sig(1 / k2, 3))              # h
NBAD = 6                                              # editor 2026-11-13: enough steps to show growth
bad = euler(DT_BAD, NBAD * DT_BAD)
for n in range(1, NBAD + 1):
    val.add(f"s103-eu-bad{n}", sig(bad[n][2], 2))
assert bad[2][2] < 0 < bad[3][2] and bad[4][2] < 0 and abs(bad[4][2]) > abs(bad[2][2])
assert abs(bad[6][2]) > abs(bad[4][2]) > abs(bad[2][2]) and abs(bad[5][2]) > abs(bad[3][2])
assert DT1 < 1 / k2 and 2 / k2 < DT_BAD
# a step between 1/k2 and 2/k2: the factor is negative but above -1; values already dip below zero
DT_MID = 17.0                                         # h (stated)
assert 1 / k2 < DT_MID < 2 / k2
val.add("s103-eu-dtmid", f"{DT_MID:.0f}")
mid = euler(DT_MID, 2 * DT_MID)
assert mid[1][2] > 0 > mid[2][2]
val.add("s103-eu-mid2", sig(mid[2][2], 2))
eu_max1 = max(eu1, key=lambda r: r[2])
val.add("s103-eu-max1", sig(eu_max1[2], 3))
val.add("s103-eu-max1-t", f"{eu_max1[0]:.0f}")

# =======================================================================================
# Figures
# =======================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
DASH, DASHDOT = (0, (5, 2)), (0, (6, 2, 1.5, 2))
REF = dict(color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))

# ---- Figure 1: fraction of lactose in the beta form against time, from either side ----
fe = feq                                               # exact equilibrium fraction


def f_from_alpha(t):
    return fe * (1 - np.exp(-KSUM * t))


def f_from_beta(t):
    return fe + (1 - fe) * np.exp(-KSUM * t)


T_END = 5.0
val.add("s103-f1-tend", f"{T_END:.0f}")
tt = np.linspace(0, T_END, 201)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(fe, **REF)
ax.axvline(tau_h, **REF)
ax.plot(tt, f_from_alpha(tt), color=GARNET, lw=1.4)
ax.plot(tt, f_from_beta(tt), color=BLUE, lw=1.4, ls=DASH)
ax.text(1.7, f_from_alpha(1.7) - 0.07, "from pure α", color=GARNET, ha="left", va="top")
ax.text(1.7, f_from_beta(1.7) + 0.05, "from pure β", color=BLUE, ha="left", va="bottom")
ax.text(4.95, fe + 0.015, "equilibrium", color=SLATE, ha="right", va="bottom", fontsize=7)
ax.text(tau_h + 0.06, 0.04, "$t = \\tau$", color=SLATE, ha="left", va="bottom", fontsize=7)
ax.set_xlim(0, T_END)
ax.set_ylim(0, 1.0)
ax.set_xlabel("Time, $t$/h")
ax.set_ylabel("Fraction in the β form")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_03_relax." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_03_relax.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/h", "Fraction beta, from pure alpha", "Fraction beta, from pure beta"])
    for t in np.arange(0, T_END + 1e-9, 0.25):
        w.writerow([f"{t:.2f}", f"{f_from_alpha(t):.4f}", f"{f_from_beta(t):.4f}"])
fa_tau, fb_tau = f_from_alpha(tau_h), f_from_beta(tau_h)
fa_4, fb_4 = f_from_alpha(4.0), f_from_beta(4.0)
val.add("s103-f1-fa-tau", sig(fa_tau, 2))
val.add("s103-f1-fb-tau", sig(fb_tau, 2))
val.add("s103-fig1-alt", (
    "Graph of the fraction of lactose in the β form against time: curves started from pure α "
    "and from pure β both close in on the same equilibrium fraction."))
val.add("s103-fig1-long", (
    f"The horizontal axis shows time from 0 to {T_END:.0f} hours, the vertical axis the fraction "
    f"of the dissolved lactose in the β form from 0 to 1, at 25 °C. A thin dotted horizontal line "
    f"marks the equilibrium fraction, {sig(fe, 3)}, and a thin dotted vertical line the relaxation "
    f"time, {sig(tau_h, 3)} hours. The solid curve, started from pure α-lactose, rises from 0, "
    f"reaches {sig(fa_tau, 2)} at the relaxation time and {sig(fa_4, 3)} after 4 hours. The dashed "
    f"curve, started from pure β-lactose, falls from 1, reaches {sig(fb_tau, 2)} at the relaxation "
    f"time and {sig(fb_4, 3)} after 4 hours. Both curves close the remaining gap to equilibrium by "
    f"the same factor in equal times."))

# ---- Figure 2: (a) the chain over three days (log axis); (b) Euler against exact --------
T3 = 72.0
val.add("s103-f2-t3", f"{T3:.0f}")
tg = np.linspace(0, T3, 721)
A_ex = np.exp(-k1 * tg)
B_ex = k1 / (k2 - k1) * (np.exp(-k1 * tg) - np.exp(-k2 * tg))
C_ex = 1 - A_ex - B_ex
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 4.6), gridspec_kw={"hspace": 0.32})
ax1.plot(tg, A_ex, color=GARNET, lw=1.4)
ax1.plot(tg, B_ex, color=BLUE, lw=1.4, ls=DASH)
ax1.plot(tg[1:], C_ex[1:], color=DGOLD, lw=1.4, ls=DASHDOT)
ax1.axvline(tmax_exact, **REF)
ax1.set_yscale("log")
ax1.set_ylim(0.01, 1.5)
ax1.set_xlim(0, T3)
ax1.set_xticks(np.arange(0, T3 + 1, 12))
ax1.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
MO, TCM, TC = r"$^{99}$Mo", r"$^{99\mathrm{m}}$Tc", r"$^{99}$Tc"
ax1.text(40, 0.80, MO, color=GARNET, ha="left", va="bottom")
ax1.text(50, 0.040, TCM, color=BLUE, ha="left", va="top")
ax1.text(44, 0.21, TC, color=DGOLD, ha="left", va="top")
ax1.text(tmax_exact + 1.0, 0.0125, r"$t_\mathrm{max}$", color=SLATE, ha="left", va="bottom",
         fontsize=7)
ax1.set_xlabel("Time, $t$/h")
ax1.set_ylabel("Fraction of initial " + MO)
ax1.text(-0.2, 1.02, "(a)", transform=ax1.transAxes, ha="left", va="bottom", fontweight="bold")
# (b)
T2 = 48.0
val.add("s103-f2-t2", f"{T2:.0f}")
tb = np.linspace(0, T2, 481)
ax2.plot(tb, k1 / (k2 - k1) * (np.exp(-k1 * tb) - np.exp(-k2 * tb)), color=GARNET, lw=1.4)
ax2.plot([r[0] for r in eu1], [r[2] for r in eu1], ls="none", marker="o", ms=4.2, mfc="white",
         mec=BLUE, mew=1.1, clip_on=False, zorder=3)
ax2.plot([r[0] for r in eu2], [r[2] for r in eu2], ls="none", marker="s", ms=2.8, mfc=DGOLD,
         mec=DGOLD, clip_on=False, zorder=4)
ax2.axvline(tmax_exact, **REF)
ax2.set_xlim(0, T2)
ax2.set_ylim(0, 0.085)
ax2.set_xticks(np.arange(0, T2 + 1, 12))
ax2.text(25, 0.026, f"Euler, Δ$t$ = {DT1:.0f} h (circles)", color=BLUE, ha="left", va="center",
         fontsize=7)
ax2.text(25, 0.016, f"Euler, Δ$t$ = {DT2:.0f} h (squares)", color=DGOLD, ha="left", va="center",
         fontsize=7)
ax2.text(33, 0.052, "exact", color=GARNET, ha="left", va="top", fontsize=8)
ax2.text(tmax_exact + 1.0, 0.002, r"$t_\mathrm{max}$", color=SLATE, ha="left", va="bottom",
         fontsize=7)
ax2.set_xlabel("Time, $t$/h")
ax2.set_ylabel("Fraction of initial " + MO)
ax2.text(-0.2, 1.02, "(b)", transform=ax2.transAxes, ha="left", va="bottom", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_03_chain." + ext))
plt.close(fig)
e1d = {round(t, 6): b for t, a, b, c in eu1}
e2d = {round(t, 6): b for t, a, b, c in eu2}
with open(os.path.join(FIG, "ch10_03_chain.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/h", "99Mo (exact)", "99mTc (exact)", "99Tc (exact)",
                "99mTc, Euler step 4 h", "99mTc, Euler step 2 h"])
    for t in np.arange(0, T3 + 1e-9, 2.0):
        a = math.exp(-k1 * t)
        b = B_exact(t)
        e4 = f"{e1d[round(t, 6)]:.4f}" if round(t, 6) in e1d else ""
        e2 = f"{e2d[round(t, 6)]:.4f}" if round(t, 6) in e2d else ""
        w.writerow([f"{t:.0f}", f"{a:.4f}", f"{b:.4f}", f"{1 - a - b:.4f}", e4, e2])
A72, B72, C72 = math.exp(-k1 * T3), B_exact(T3), 1 - math.exp(-k1 * T3) - B_exact(T3)
FIG2_ALT = ("Two graphs: technetium-99m rises, peaks after about a day and follows its parent; "
            "Euler steps track the exact curve, closer for the smaller step.")
assert len(FIG2_ALT) <= 150, len(FIG2_ALT)
val.add("s103-fig2-alt", FIG2_ALT)
# where the 4 h Euler points cross below the exact curve (long description; editor 2026-11-13)
below4 = [t for t, a, b, c in eu1 if t > tmax_exact and b < B_exact(t)]
T_BELOW = below4[0]
assert all(b < B_exact(t) for t, a, b, c in eu1 if t >= T_BELOW)
assert all(b > B_exact(t) for t, a, b, c in eu1 if 0 < t < T_BELOW)
val.add("s103-fig2-long", (
    f"Panel (a) shows fractions of the initial molybdenum-99 against time from 0 to {T3:.0f} "
    f"hours on a logarithmic vertical axis from 0.01 to 1.5. The solid line for molybdenum-99 "
    f"falls from 1 to {sig(A72, 2)}. The dashed line for technetium-99m rises "
    f"from zero, peaks at {sig(Bmax, 2)} at {sig(tmax, 3)} hours (dotted vertical line) "
    f"and then falls parallel to the molybdenum line, to {sig(B72, 2)} at {T3:.0f} hours. The "
    f"dash-dot line for technetium-99 rises to {sig(C72, 2)}. Panel (b) shows "
    f"technetium-99m alone from 0 to {T2:.0f} hours on a linear axis from 0 to 0.085: "
    f"the exact curve as a solid line, Euler values with a {DT1:.0f}-hour step as open circles "
    f"and with a {DT2:.0f}-hour step as filled squares. The points lie above the "
    f"curve while technetium-99m builds up; at {T_CMP:.0f} hours the exact value is {sig(bx, 3)}, "
    f"the Euler values {sig(b1, 3)} and {sig(b2, 3)}. Past the peak they close in, and from "
    f"{T_BELOW:.0f} hours on the {DT1:.0f}-hour points lie just below the curve."))

# =======================================================================================
# Practice items and challenges
# =======================================================================================
# P1: dG_r° of the mutarotation from K, 25 degC (298 K)
T_P1 = 298.0
RT_kJ = float(sig(R * T_P1 / 1000, 4))                # 2.478 kJ mol-1
lnK = float(sig(math.log(K_LAC), 4))
val.add("s103-p1-RT", sig(RT_kJ, 4))
val.add("s103-p1-lnK", sig(lnK, 4))
val.add("s103-p1-dG", f"{RT_kJ * lnK:.1f}")            # magnitude, to 0.1 kJ mol-1 (§7)

# P2: from pure beta: fraction after 90 min; time to come within 5 percent of the change
P2_T = 1.50                                            # h
val.add("s103-p2-tmin", "90")
val.add("s103-p2-th", f"{P2_T:.2f}")
fe_p = float(sig(feq, 3))
val.add("s103-p2-gap0", sig(1 - fe_p, 3))
val.add("s103-p2-exp", sig(math.exp(-KSUM * P2_T), 3))
val.add("s103-p2-f", sig(fe_p + (1 - fe_p) * float(sig(math.exp(-KSUM * P2_T), 3)), 3))
P2_PCT = 5                                             # percent of the change left
val.add("s103-p2-pct", f"{P2_PCT}")
val.add("s103-p2-frac", f"{P2_PCT / 100:.2f}")
val.add("s103-p2-inv", f"{100 / P2_PCT:.0f}")
assert abs(100 / P2_PCT - 20) < 1e-12
val.add("s103-p2-ln20", sig(math.log(20), 4))          # four figures (editor 2026-11-13)
val.add("s103-p2-t5", sig(float(sig(math.log(20), 4)) / KSUM, 3))
assert sig(float(sig(math.log(20), 4)) / KSUM, 3) == sig(math.log(20) / KSUM, 3)

# P (trial): [B] = P + Q exp(-st) for the lactose relaxation from pure alpha, [A]0 = 0.100 mol L-1
TR_T = 1.00                                            # h
val.add("s103-tr-th", f"{TR_T:.2f}")
val.add("s103-tr-c", f"{C_LAC:.3f}")
tr_s = float(sig(KF + KR, 4))                         # 0.687 + 0.430 = 1.117
assert sig(tr_s, 4) == sig(KSUM, 4)
val.add("s103-tr-s", sig(tr_s, 4))
tr_P = float(sig(KF * C_LAC / tr_s, 3))                # [B]eq, mol L-1
assert sig(tr_P, 3) == sig(cB_eq, 3)
val.add("s103-tr-P", sig(tr_P, 3))
tr_e = float(sig(math.exp(-tr_s * TR_T), 4))
val.add("s103-tr-exp", sig(tr_e, 4))
val.add("s103-tr-1me", sig(1 - tr_e, 4))
tr_B = float(sig(tr_P * float(sig(1 - tr_e, 4)), 3))
val.add("s103-tr-B", sig(tr_B, 3))
assert abs(tr_B - KF * C_LAC / KSUM * (1 - math.exp(-KSUM * TR_T))) < 1e-4

# P3: strong-acid solution at pH 5.00, 25 degC; activities taken as concentrations
PH_P3 = 5.00
val.add("s103-p3-pH", f"{PH_P3:.2f}")
cH3 = add_sci("s103-p3-cH", 10 ** -PH_P3, 2)
cOH3 = add_sci("s103-p3-cOH", 10 ** (PH_P3 - pKw), 2)
csum3 = add_sci("s103-p3-csum", cH3 + cOH3, 2)
tau3_us = float(sig(1e6 / (kw * csum3), 2))
val.add("s103-p3-tau-us", sig(tau3_us, 2))
val.add("s103-p3-tau-ns", f"{tau3_us * 1000:.0f}")
val.add("s103-p3-fold", f"{float(sig(tau_w * 1e6, 2)) / tau3_us:.0f}")
assert tau3_us * 1e-6 > 10 * res
val.add("s103-p3-res", f"{tau3_us * 1e-6 / res:.0f}")   # times the time resolution (editor)

# P4: 99mTc per unit feeding at 6 h and 24 h; t_max with a hypothetical 2.00 h daughter
pre4 = float(sig(k1 / dk, 4))                         # k1/(k2 - k1), printed
val.add("s103-p4-pre", sig(pre4, 4))
for t in (6, 24):
    ea, eb = float(sig(math.exp(-k1 * t), 4)), float(sig(math.exp(-k2 * t), 4))
    val.add(f"s103-p4-ea{t}", sig(ea, 4))
    val.add(f"s103-p4-eb{t}", sig(eb, 4))
    val.add(f"s103-p4-b{t}", sig(pre4 * (ea - eb), 3))   # from the printed factors
    assert abs(pre4 * (ea - eb) - B_exact(float(t))) < 2e-4
val.add("s103-p4-t1", "6")
val.add("s103-p4-t2", "24")
TH_HYP = 2.00                                          # h, hypothetical daughter
val.add("s103-p4-thh", f"{TH_HYP:.2f}")
k2h = float(sig(math.log(2) / TH_HYP, 4))
val.add("s103-p4-k2h", sig(k2h, 4))
val.add("s103-p4-rh", sig(k2h / k1, 4))
lnrh = float(sig(math.log(float(sig(k2h / k1, 4))), 4))
val.add("s103-p4-lnrh", sig(lnrh, 4))
dkh = float(sig(k2h - k1, 4))
val.add("s103-p4-dkh", sig(dkh, 4))
val.add("s103-p4-tmaxh", sig(lnrh / dkh, 3))

# P5: two Euler steps by hand for the lactose relaxation, dt = 0.25 h, from pure alpha
DT5 = 0.25
val.add("s103-p5-dt", f"{DT5:.2f}")
val.add("s103-p5-dtmin", f"{60 * DT5:.0f}")
kfdt = float(sig(KF * DT5, 4))
krdt = float(sig(KR * DT5, 4))
val.add("s103-p5-kfdt", sig(kfdt, 4))
val.add("s103-p5-krdt", sig(krdt, 4))
fA1 = float(sig(1 - kfdt, 4))
fB1 = float(sig(kfdt, 4))
val.add("s103-p5-a1", sig(fA1, 4))
val.add("s103-p5-b1", sig(fB1, 4))
fB2 = float(sig(fB1 + kfdt * fA1 - krdt * fB1, 4))
val.add("s103-p5-b2", sig(fB2, 4))
val.add("s103-p5-up", sig(kfdt * fA1, 4))
val.add("s103-p5-down", sig(krdt * fB1, 4))
fex5 = (KF / (KF + KR)) * (1 - math.exp(-(KF + KR) * 2 * DT5))
val.add("s103-p5-x", sig(fex5, 4))
val.add("s103-p5-err", sig(100 * (fB2 - float(sig(fex5, 4))) / float(sig(fex5, 4)), 2))
assert fB2 > fex5

# P6: rate-determining step and the time after which [B]/[A] is within 1 percent of k1/(k2 - k1)
val.add("s103-p6-pct", "1")
val.add("s103-p6-frac", "0.01")
val.add("s103-p6-ln100", sig(math.log(100), 4))         # four figures (editor 2026-11-13)
val.add("s103-p6-t", sig(float(sig(math.log(100), 4)) / dk, 3))
assert sig(float(sig(math.log(100), 4)) / dk, 3) == sig(math.log(100) / dk, 3)

# C2: hypothetical chain with k1 = k2 = k, both half-lives that of 99mTc
val.add("s103-c2-tmax", sig(1 / k2, 3))
val.add("s103-c2-bmax", sig(math.exp(-1), 3))

# C3: Euler for first-order decay over one half-life of 99mTc, n = 1, 2, 4, 8 steps
for n in (1, 2, 4, 8):
    x = math.log(2) / n
    rem = (1 - x) ** n
    val.add(f"s103-c3-kdt{n}", sig(x, 4))
    val.add(f"s103-c3-r{n}", sig(rem, 4))
    val.add(f"s103-c3-e{n}", sig(0.5 - float(sig(rem, 4)), 3))
    val.add(f"s103-c3-a{n}", sig(math.log(2) ** 2 / (4 * n), 3))
val.add("s103-c3-dt8", sig(th_tc / 8, 3))
val.add("s103-c3-coef", sig(math.log(2) ** 2 / 4, 3))
# the error halves: ratios of successive errors approach 2
errs = [0.5 - (1 - math.log(2) / n) ** n for n in (1, 2, 4, 8, 16, 32)]
assert all(1.5 < errs[i] / errs[i + 1] < 2.7 for i in range(len(errs) - 1))
assert abs(errs[-2] / errs[-1] - 2) < 0.05

val.write()
print("values written:", len(val.items))
for k_, v_ in val.items:
    if not k_.endswith(("alt", "long")):
        print(f"{k_:20s} {v_}")
