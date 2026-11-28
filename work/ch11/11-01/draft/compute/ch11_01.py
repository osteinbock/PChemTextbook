"""Section 11.1 Energetic collisions and the activated complex: every number, both figures, data.

Writes compute/out/ch11_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch11_01_energy.{pdf,svg,csv} and
figures/ch11_01_surface.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  kinetics.collision_parameters.lennard_jones_svehla  Lennard-Jones sigma (angstrom), used here as
      collision diameters d (F and OH are estimates in the source: flag N9, said in the text)
  kinetics.F_CH4 / F_H2 / OH_CH4 .arrhenius_jpl and .k_298_jpl  (one evaluation, JPL 20)
  kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden  (Eyring data, kcal mol-1, 25 degC)
  kinetics.H_OH_recombination.k_25C_eigen
  species.H2O.viscosity_298K_1bar, molar masses (CH4, H2, N2 from NIST; H, O, F from CIAAW 2024)
  constants k_B, N_A, h; standards.cal_th

Decisions on the registry check (work/ch11/flags_registry.json):
  N7  every half-life names the k it comes from: the sucrose half-life of the Quick example comes
      from the measured k (5e-11 s-1); half-lives in the practice items come from Eyring k values
      and say so.
  N8  the anhydrocellobiitol row is not used; glucose (N8's companion note) is not used either.
  N9  the text calls the F and OH diameters "estimated"; nothing is said about H.
Temperature: the Wolfenden data are at 25 degC, written "25 degC (298 K)"; all conversions here
use T = 298 K, so that every printed result follows from printed inputs (Delta S = T Delta S/T
with T = 298 K gives -57.6 J K-1 mol-1 for sucrose; the registry derive used 298.15 K, -57.5).
Rounding: every chain of printed steps is computed from the rounded values it prints (rnd()).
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

R = gas_constant()                       # J K-1 mol-1
KB, NA, H = const("k_B"), const("N_A"), const("h")
CAL = DATA["standards"]["cal_th"]["value"]           # J per cal (exact)
CM3_PER_L = 1000.0                       # definition (Section 10.1's conversion)
YEAR = 365.25 * 24 * 3600.0              # s, Julian year (definition)
KIN = DATA["kinetics"]

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, GOLDD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch11_01")


def rnd(x, n):
    """x rounded to n significant figures, as a float (for chains of printed steps)."""
    return float(sig(x, n))


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:              # rounding carried to the next decade
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def add(key, x, n):
    s = sig(x, n)
    val.add(key, s)
    return float(s)


# ---------------------------------------------------------------------------------------
# Registry data
# ---------------------------------------------------------------------------------------
SV = {row["species"]: row["sigma"] for row in
      KIN["collision_parameters"]["lennard_jones_svehla"]["value"]}       # angstrom
MM = {"CH4": species("CH4", "molar_mass"), "H2": species("H2", "molar_mass"),
      "N2": species("N2", "molar_mass"), "F": species("F", "molar_mass"),
      "OH": species("O", "molar_mass") + species("H", "molar_mass")}       # g mol-1
JPL = {r: KIN[r]["arrhenius_jpl"]["value"] for r in ("F_CH4", "F_H2", "OH_CH4")}
K298 = {r: KIN[r]["k_298_jpl"]["value"] for r in ("F_CH4", "F_H2", "OH_CH4")}
SUGARS = {row["compound"]: row for row in
          KIN["sucrose_hydrolysis"]["uncatalyzed_wolfenden"]["value"]}
K_HOH = KIN["H_OH_recombination"]["k_25C_eigen"]["value"]
ETA_W = species("H2O", "viscosity_298K_1bar") * 1e-6                     # Pa s at 298.15 K
T_ETA = 298.15


def d_nm(sp):
    return SV[sp] / 10.0


def a_coll(a, b, T):
    """Collision-theory pre-exponential factor sigma v_rel, cm3 molecule-1 s-1."""
    dab = (d_nm(a) + d_nm(b)) / 2 * 1e-9
    mu = MM[a] * MM[b] / (MM[a] + MM[b]) * 1e-3 / NA
    vrel = math.sqrt(8 * KB * T / (math.pi * mu))
    return math.pi * dab ** 2 * vrel * 1e6


T = 298.0
val.add("s111-T", "298")
RT_kJ = add("s111-RT", R * T / 1000, 3)                 # 2.48 kJ mol-1
val.add("s111-R", sig(R, 4))                            # 8.314
val.add("s111-cm3L", "1000")
NA_m = add_sci("s111-NA", NA, 4)                        # 6.022e23

# ---------------------------------------------------------------------------------------
# Lead paragraph and Worked example: F + CH4 at 298 K
# ---------------------------------------------------------------------------------------
add_sci("s111-k-fch4", K298["F_CH4"], 2)                # 6.7e-11 measured
A_fch4 = add_sci("s111-A-fch4", JPL["F_CH4"]["A"], 2)   # 1.6e-10
val.add("s111-EoR-fch4", f"{JPL['F_CH4']['E_over_R']}")

dF = add("s111-w-dF", d_nm("F"), 4)                     # 0.2968 nm
dC = add("s111-w-dCH4", d_nm("CH4"), 4)                 # 0.3758 nm
dAB = add("s111-w-dAB", (dF + dC) / 2, 4)               # 0.3363 nm
sig_nm2 = add("s111-w-sigma-nm2", math.pi * dAB ** 2, 4)
sig_m2 = add_sci("s111-w-sigma-m2", sig_nm2 * 1e-18, 4)
MF = add("s111-w-MF", MM["F"], 5)                       # 18.998
MC = add("s111-w-MCH4", MM["CH4"], 5)                   # 16.043
mu_m = add("s111-w-mu", MF * MC / (MF + MC), 4)         # 8.698 g mol-1
mu_kg = add_sci("s111-w-mu-kg", mu_m * 1e-3 / NA_m, 4)  # 1.444e-26 kg
RT_J = add("s111-w-RT", R * T, 4)                       # 2478 J mol-1
RTmu = add_sci("s111-w-RTmu", RT_J / (mu_m * 1e-3), 4)  # m2 s-2
vrel = add("s111-w-vrel", math.sqrt(8 / math.pi * RTmu), 4)
Acoll_m3 = add_sci("s111-w-Acoll-m3", sig_m2 * vrel, 4)  # m3 s-1
Acoll = add_sci("s111-w-Acoll", Acoll_m3 * 1e6, 3)       # cm3 molecule-1 s-1
Acoll_mol = add_sci("s111-w-Acoll-mol", Acoll * NA_m / 1000, 3)   # L mol-1 s-1
P_fch4 = add("s111-w-P", A_fch4 / Acoll, 2)
add("s111-w-frac", math.exp(-JPL["F_CH4"]["E_over_R"] / T), 2)    # exp(-260/298)
# lead: collision-theory k with P = 1, and measured / that
kcoll_fch4 = Acoll * math.exp(-JPL["F_CH4"]["E_over_R"] / T)
add_sci("s111-lead-kcoll", kcoll_fch4, 2)

# Your turn: F + H2
A_fh2 = add_sci("s111-A-fh2", JPL["F_H2"]["A"], 2)      # 1.4e-10
yt_dAB = (d_nm("F") + d_nm("H2")) / 2
val.add("s111-y-dH2", sig(d_nm("H2"), 4))
val.add("s111-y-MH2", sig(MM["H2"], 6))                 # 2.01588
yt_mu = MM["F"] * MM["H2"] / (MM["F"] + MM["H2"])
add("s111-y-mu", yt_mu, 4)
yt_vrel = math.sqrt(8 * R * T / (math.pi * yt_mu * 1e-3))
add("s111-y-vrel", yt_vrel, 4)
yt_Acoll = add_sci("s111-y-Acoll", math.pi * (yt_dAB * 1e-9) ** 2 * yt_vrel * 1e6, 3)
add("s111-y-P", A_fh2 / yt_Acoll, 2)

# ---------------------------------------------------------------------------------------
# Fraction of energetic collisions: OH + CH4
# ---------------------------------------------------------------------------------------
EoR_oh = JPL["OH_CH4"]["E_over_R"]                      # 1775 K
val.add("s111-EoR-oh", f"{EoR_oh}")
Emin_oh = add("s111-Emin-oh", R * EoR_oh / 1000, 3)     # 14.8 kJ mol-1
add("s111-Emin-oh-RT", EoR_oh / T, 3)                    # 5.96 RT
f298 = add_sci("s111-f298", math.exp(-EoR_oh / T), 3)
T2 = 308.0
val.add("s111-T2", "308")
f308 = add_sci("s111-f308", math.exp(-EoR_oh / T2), 3)
add("s111-f-pct", (f308 / f298 - 1) * 100, 2)            # percent more
add("s111-vrel-pct", (math.sqrt(T2 / T) - 1) * 100, 2)   # v_rel rise, percent
val.add("s111-e", sig(math.e, 2))                        # about 2.7
add("s111-halfRT", R * T / 2 / 1000, 3)                  # RT/2 = 1.24 kJ mol-1
add("s111-sqrte", math.exp(0.5), 3)                      # e^(1/2) = 1.65

# Math note 2: order-of-magnitude estimate of k(OH + CH4) with P = 1
A_oh = JPL["OH_CH4"]["A"]
Acoll_oh = a_coll("OH", "CH4", T)
est_A = float(sci(Acoll_oh, 1)[0])                       # 3 (x 1e-10)
est_f = float(sci(f298, 1)[0])                           # 3 (x 1e-3)
val.add("s111-est-A", f"{est_A:.0f}")
val.add("s111-est-Ae", sci(Acoll_oh, 1)[1])
val.add("s111-est-f", f"{est_f:.0f}")
val.add("s111-est-fe", sci(f298, 1)[1])
est_prod = est_A * est_f
val.add("s111-est-prod", f"{est_prod:.0f}")              # 9
est_exp = int(sci(Acoll_oh, 1)[1]) + int(sci(f298, 1)[1])  # -13
val.add("s111-est-prod-e", str(est_exp))
val.add("s111-est-round-e", str(est_exp + 1))             # 9e-13 is about 1e-12
k_oh = add_sci("s111-k-oh", K298["OH_CH4"], 2)            # 6.3e-15 measured
k_oh_e = int(sci(k_oh, 2)[1])                             # -15: 6.3e-15 is about 1e-14
val.add("s111-est-meas-e", str(k_oh_e + 1))
val.add("s111-est-pow", str((est_exp + 1) - (k_oh_e + 1)))  # powers of ten between them (2)

# ---------------------------------------------------------------------------------------
# Steric-factor table (JPL A for all three rows; diameters Svehla)
# ---------------------------------------------------------------------------------------
ROWS = [("fch4", "F", "CH4", "F_CH4"), ("fh2", "F", "H2", "F_H2"),
        ("ohch4", "OH", "CH4", "OH_CH4")]
TAB = {}
for key, a, b, r in ROWS:
    dab = rnd((d_nm(a) + d_nm(b)) / 2, 4)
    ac = a_coll(a, b, T)
    ac_r = rnd(ac / 1e-10, 3)                            # in 1e-10 cm3 molecule-1 s-1
    A_r = JPL[r]["A"] / 1e-10
    val.add(f"s111-tab-{key}-d", sig(dab, 4))
    val.add(f"s111-tab-{key}-Ac", sig(ac_r, 3))
    val.add(f"s111-tab-{key}-A", sig(A_r, 3 if r == "OH_CH4" else 2))
    P = A_r / ac_r
    val.add(f"s111-tab-{key}-P", sig(P, 2))
    TAB[key] = (dab, ac_r, A_r, rnd(P, 2))
assert sig(TAB["fch4"][1], 3) == sig(Acoll * 1e10, 3)    # table agrees with the Worked example
add("s111-P-oh-inv", 1 / TAB["ohch4"][3], 2)             # about 130
add("s111-tab-ac-ratio", max(t[1] for t in TAB.values()) / min(t[1] for t in TAB.values()), 2)
A_oh_m = add_sci("s111-A-oh", A_oh, 3)                   # 2.45e-12
# the two sets of diameters for N2: Svehla's Lennard-Jones value and Chapter 1's hard-sphere value
# from the viscosity at 298.15 K (Chapman-Enskog, as compute/ch01/ch01_02.py derives it)
eta_n2 = species("N2", "viscosity_298K_1bar") * 1e-6
m_n2 = MM["N2"] * 1e-3 / NA
d_hs_n2 = math.sqrt(5 / 16 * math.sqrt(math.pi * m_n2 * KB * 298.15) / (math.pi * eta_n2))
val.add("s111-dN2-lj", sig(d_nm("N2"), 4))
val.add("s111-dN2-hs", sig(d_hs_n2 * 1e9, 4))
val.add("s111-ln10", sig(math.log(10), 2))               # 2.3
add("s111-f298-inv", 1 / f298, 2)                        # one collision in about 390
# F + CH4, low threshold: the fraction barely responds to warming (Figure 1's comparison)
f_lo_298 = math.exp(-JPL["F_CH4"]["E_over_R"] / T)
f_lo_400 = add("s111-fch4-f400", math.exp(-JPL["F_CH4"]["E_over_R"] / 400.0), 2)
add("s111-fch4-fratio", f_lo_400 / rnd(f_lo_298, 2), 2)
add("s111-fch4-Emin", R * JPL["F_CH4"]["E_over_R"] / 1000, 2)       # 2.2 kJ mol-1
# uncertainty of the evaluated k(298 K) of F + CH4 and the range it allows for P
f_unc = JPL["F_CH4"]["f298"]
val.add("s111-fch4-f298unc", sig(f_unc, 2))
add("s111-w-Plo", P_fch4 / f_unc, 2)
add("s111-w-Phi", P_fch4 * f_unc, 2)
# F + H2: threshold against the H-H bond enthalpy (2 dHf(H, g); H2 is the reference state)
val.add("s111-EoR-fh2", f"{JPL['F_H2']['E_over_R']}")
Emin_fh2 = add("s111-fh2-Emin", R * JPL["F_H2"]["E_over_R"] / 1000, 3)   # 4.16 kJ mol-1
D_HH = add("s111-HH", 2 * species("H", "dHf_298_g"), 4)                 # 436.0 kJ mol-1
add("s111-fh2-pct", Emin_fh2 / D_HH * 100, 1)                           # about 1 percent
add("s111-lead-ratio", float(sci(kcoll_fch4, 2)[0]) * 10 ** int(sci(kcoll_fch4, 2)[1])
    / float(sci(K298["F_CH4"], 2)[0]) / 10 ** int(sci(K298["F_CH4"], 2)[1]), 2)
add("s111-tab-A-ratio", TAB["fch4"][2] / TAB["ohch4"][2], 2)   # spread of the measured A
val.add("s111-P-oh-ord", str(round(math.log10(TAB["ohch4"][3]))))  # 0.0075 is of order 1e-2
val.add("s111-m3cm3-e", "6")                               # 1 m3 = 1e6 cm3 (definition)
val.add("s111-q-kcalstep", "0.1")                          # rounding step of the source, kcal

# ---------------------------------------------------------------------------------------
# Eyring: prefactor, crossing time, sucrose Quick example, encounter ceiling
# ---------------------------------------------------------------------------------------
kTh = add_sci("s111-kTh", KB * T / H, 3)                 # 6.21e12 s-1
add("s111-tcross-ps", H / (KB * T) * 1e12, 2)            # 0.16 ps


def kj(kcal):
    return kcal * CAL


suc = SUGARS["sucrose"]
dH_s = add("s111-q-dH", kj(suc["dH_act"]), 4)            # 114.2 kJ mol-1
TdS_s = kj(suc["TdS_act_25C"])                           # kJ mol-1
dS_s = add("s111-q-dS", TdS_s * 1000 / T, 3)             # -57.6 J K-1 mol-1
val.add("s111-q-dS-mag", sig(-dS_s, 3))
val.add("s111-q-dHkcal", f"{suc['dH_act']}")
val.add("s111-q-TdSkcal", f"{suc['TdS_act_25C']}")
TdS_p = add("s111-q-TdS", T * dS_s / 1000, 3)            # -17.2 kJ mol-1
val.add("s111-q-TdS-mag", sig(-TdS_p, 3))
dG_s = add("s111-q-dG", dH_s - TdS_p, 4)                 # 131.4 kJ mol-1
x_s = add("s111-q-x", dG_s / RT_kJ, 3)                   # dG/RT
k_s = add_sci("s111-q-k", kTh * math.exp(-x_s), 2)       # Eyring k
k_s_meas = add_sci("s111-q-kmeas", suc["k_25C"], 1)      # 5e-11 measured
add("s111-q-thalf-yr", math.log(2) / k_s_meas / YEAR, 2)  # 440 years from the measured k
val.add("s111-q-c", "25")
add("s111-q-round-pct", (math.exp(0.1 * CAL / RT_kJ) - 1) * 100, 2)   # 0.1 kcal -> percent
add("s111-q-kcalkJ", 0.1 * CAL, 3)                       # 0.418 kJ
Sfac = add_sci("s111-q-Sfac", math.exp(dS_s / R), 2)     # exp(dS/R), about 1e-3
# Arrhenius pre-exponential factor of a first-order reaction in solution: A = e (k_B T/h) e^(dS/R)
add_sci("s111-q-A", math.e * kTh * Sfac, 2)
val.add("s111-q-Sfac-pow", str(-round(math.log10(math.exp(dS_s / R)))))  # about 1e3-fold
val.add("s111-cal", sig(CAL, 4))                          # 4.184

kd = 8 * R * T_ETA / (3 * ETA_W) * 1000                  # L mol-1 s-1
add_sci("s111-kd", kd, 1)                                # about 7e9
val.add("s111-kd-T", "298.15")
add_sci("s111-hoh", K_HOH, 2)                            # 1.4e11

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P: relative speeds (limiting case)
MN2 = add("s111-p1-MN2", MM["N2"], 6)                    # 28.0134
vmean_n2 = add("s111-p1-vmean", math.sqrt(8 * RT_J / (math.pi * MN2 * 1e-3)), 4)
add("s111-p1-sqrt2v", math.sqrt(2) * vmean_n2, 4)
vrel_n2 = math.sqrt(8 * RT_J / (math.pi * MN2 / 2 * 1e-3))
add("s111-p1-vrel", vrel_n2, 4)
add("s111-p1-muN2", MN2 / 2, 6)
vrel_fh2 = add("s111-p1-vrel-fh2", math.sqrt(8 * RT_J / (math.pi * rnd(yt_mu, 4) * 1e-3)), 4)
vmean_h2 = add("s111-p1-vmean-h2", math.sqrt(8 * RT_J / (math.pi * MM["H2"] * 1e-3)), 4)
add("s111-p1-ratio", vrel_fh2 / vmean_h2, 3)

# P: OH + CH4 energetic fraction in cold air
Tc = 220.0
val.add("s111-p2-T", "220")
fc = add_sci("s111-p2-f", math.exp(-EoR_oh / Tc), 3)
add("s111-p2-x", EoR_oh / Tc, 3)
add("s111-p2-ratio", f298 / fc, 2)

# P: how many RT for one in a million
P3_POW = 6
val.add("s111-p3-pow", str(P3_POW))                      # one collision in 10^6
ln6 = add("s111-p3-ln", math.log(10 ** P3_POW), 3)       # 13.8
add("s111-p3-E", ln6 * RT_kJ, 3)                          # kJ mol-1

# P: trehalose
tre = SUGARS["trehalose"]
val.add("s111-p4-dGkcal", f"{tre['dG_act_25C']}")
val.add("s111-p4-TdSkcal", f"{tre['TdS_act_25C']}")
dG_t = add("s111-p4-dG", kj(tre["dG_act_25C"]), 4)        # 155.2
x_t = add("s111-p4-x", dG_t / RT_kJ, 3)
k_t = add_sci("s111-p4-k", kTh * math.exp(-x_t), 2)
add_sci("s111-p4-ex", math.exp(-x_t), 3)
add_sci("s111-p4-kmeas", tre["k_25C"], 2)                 # 3.3e-15 measured
th_t_s = add_sci("s111-p4-th-s", math.log(2) / k_t, 2)
add_sci("s111-p4-th-yr", th_t_s / YEAR, 2)
TdS_t = add("s111-p4-TdS", kj(tre["TdS_act_25C"]), 3)     # -21.3 kJ
add("s111-p4-dS", TdS_t * 1000 / T, 3)

# P: fructose against sucrose
fru = SUGARS["fructose"]
val.add("s111-p5-dHkcal", f"{fru['dH_act']}")
val.add("s111-p5-TdSkcal", f"{fru['TdS_act_25C']}")
dH_f = add("s111-p5-dH", kj(fru["dH_act"]), 3)            # 66.5
TdS_f = add("s111-p5-TdS", kj(fru["TdS_act_25C"]), 3)     # -45.6
val.add("s111-p5-TdS-mag", sig(-TdS_f, 3))
dHd = add("s111-p5-dHd", dH_s - dH_f, 3)                 # 47.7 kJ mol-1
TdSd = add("s111-p5-TdSd", TdS_p - TdS_f, 3)             # 28.4 kJ mol-1 (magnitude)
lnH = add("s111-p5-lnH", dHd / RT_kJ, 3)                 # enthalpy term favors fructose
lnS = add("s111-p5-lnS", -TdSd / RT_kJ, 3)               # entropy term (negative)
val.add("s111-p5-lnS-mag", sig(-lnS, 3))
add_sci("s111-p5-facH", math.exp(lnH), 2)
add_sci("s111-p5-facS", math.exp(lnS), 2)
lnr = add("s111-p5-ln", lnH + lnS, 3)
add_sci("s111-p5-ratio", math.exp(lnr), 2)
k_f = add_sci("s111-p5-kmeas", fru["k_25C"], 2)            # 1.1e-7
add_sci("s111-p5-mratio", k_f / k_s_meas, 2)

# P: E_a of sucrose
add("s111-p6-Ea", dH_s + RT_kJ, 4)

# C: E_a = E_min + RT/2 for OH + CH4
Pcorr = add("s111-c1-P", TAB["ohch4"][3] / rnd(math.exp(0.5), 3), 2)
Emin_c = add("s111-c1-Emin", Emin_oh - rnd(R * T / 2 / 1000, 3), 3)

# C: sucrose at body temperature (Eyring at both temperatures, dH and dS constant)
Tb = 310.0
val.add("s111-c2-T", "310")
val.add("s111-c2-C", "37")
HoR = add_sci("s111-c2-HoR", dH_s * 1000 / R, 4)          # K
dinv = add_sci("s111-c2-dinv", 1 / T - 1 / Tb, 4)         # K-1
xb = add("s111-c2-x", HoR * dinv, 3)
fac = add("s111-c2-fac", Tb / T * math.exp(xb), 3)
add("s111-c2-Tr", Tb / T, 4)
add("s111-c2-ex", math.exp(xb), 3)
th25 = add("s111-c2-th25", math.log(2) / k_s / YEAR, 2)    # years, from the Eyring k at 298 K
add("s111-c2-th37", th25 / fac, 2)

# C: full kinetic energy above E_min
xo = rnd(EoR_oh / T, 3)
add("s111-c3-1x", 1 + xo, 3)
add_sci("s111-c3-f", (1 + xo) * math.exp(-xo), 3)

# ---------------------------------------------------------------------------------------
# Figure 1: fraction of collisions above an energy along the line of centers, two temperatures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
TH = 400.0
val.add("s111-fig-Thot", "400")
EMAX = 30.0
E = np.linspace(0, EMAX, 301)
RTc, RTh = R * T / 1000, R * TH / 1000
fh = add_sci("s111-fig-fhot", math.exp(-EoR_oh / TH), 3)
add("s111-fig-ratio", fh / f298, 2)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.semilogy(E, np.exp(-E / RTc), color=GARNET, lw=1.5)
ax.semilogy(E, np.exp(-E / RTh), color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.axvline(Emin_oh, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([Emin_oh], [f298], "o", ms=3.5, color=GARNET)
ax.plot([Emin_oh], [fh], "s", ms=3.5, color=BLUE)
ax.text(Emin_oh - 0.6, f298 * 0.7, f"{sig(f298, 2)}", color=GARNET, ha="right", va="top")
ax.text(Emin_oh + 0.6, fh * 1.3, f"{sig(fh, 2)}", color=BLUE, ha="left", va="bottom")
ax.text(18.0, 6e-5, f"{T:.0f} K", color=GARNET, ha="left", va="center")
ax.text(22.5, 1e-2, f"{TH:.0f} K", color=BLUE, ha="left", va="center")
ax.text(Emin_oh - 0.5, 0.45, "threshold of\nOH + CH$_4$", ha="right", va="top", color=SLATE)
ax.set_xlim(0, EMAX)
ax.set_ylim(1e-5, 1.5)
ax.set_xlabel("Threshold energy, $E_{\\mathrm{min}}$/(kJ mol$^{-1}$)")
ax.set_ylabel("Fraction of collisions above $E_{\\mathrm{min}}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch11_01_energy." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch11_01_energy.csv"), "w", newline="", encoding="utf-8") as fh_:
    w = csv.writer(fh_)
    w.writerow(["E/(kJ mol−1)", f"Fraction at {T:.0f} K", f"Fraction at {TH:.0f} K"])
    for e_ in np.arange(0, EMAX + 0.1, 2.0):
        w.writerow([f"{e_:.0f}", sig(math.exp(-e_ / RTc), 3), sig(math.exp(-e_ / RTh), 3)])
f30c, f30h = math.exp(-EMAX / RTc), math.exp(-EMAX / RTh)
val.add("s111-fig1-alt", (
    f"Graph of the fraction of collisions above a threshold energy on a logarithmic scale: "
    f"warming from {T:.0f} to {TH:.0f} K raises the fraction above the OH plus methane "
    f"threshold {sig(fh / f298, 2)}-fold."))
val.add("s111-fig1-long", (
    f"The horizontal axis shows the threshold energy from 0 to {EMAX:.0f} kilojoules per mole, "
    f"and the vertical axis, on a logarithmic scale from 0.00001 to 1, the fraction of "
    f"collisions whose energy along the line of centers exceeds it. Both curves start at 1 at "
    f"zero energy and fall as straight lines on this scale. The solid line for {T:.0f} K falls "
    f"steeply, to {sig(f30c, 2)} at {EMAX:.0f} kilojoules per mole; the dashed line for "
    f"{TH:.0f} K falls less steeply, to {sig(f30h, 2)}. A dotted vertical line marks "
    f"{sig(Emin_oh, 3)} kilojoules per mole, the threshold of the reaction of OH with methane. "
    f"There the solid line has fallen to {sig(f298, 2)} (a circle) and the dashed line to "
    f"{sig(fh, 2)} (a square), {sig(fh / f298, 2)} times as much."))

# ---------------------------------------------------------------------------------------
# Figure 2: model potential-energy surface of a collinear atom transfer (LEPS form, invented
# parameters in model units; not any real molecule)
# ---------------------------------------------------------------------------------------
D_M, A_M, RE_M, SATO = 1.0, 1.4, 1.0, 0.0    # model parameters (chosen, dimensionless)


def leps(r1, r2):
    r3 = r1 + r2

    def qj(r):
        x1, x2 = np.exp(-A_M * (r - RE_M)), np.exp(-2 * A_M * (r - RE_M))
        q = D_M / 4 * ((3 + SATO) * x2 - (2 + 6 * SATO) * x1)
        j = D_M / 4 * ((1 + 3 * SATO) * x2 - (6 + 2 * SATO) * x1)
        return q, j
    q1, j1 = qj(r1)
    q2, j2 = qj(r2)
    q3, j3 = qj(r3)
    s = np.sqrt(0.5 * ((j1 - j2) ** 2 + (j2 - j3) ** 2 + (j3 - j1) ** 2))
    return (q1 + q2 + q3 - s) / (1 + SATO)


def grad(r1, r2, h=1e-6):
    return ((leps(r1 + h, r2) - leps(r1 - h, r2)) / (2 * h),
            (leps(r1, r2 + h) - leps(r1, r2 - h)) / (2 * h))


# saddle: minimum of V along the symmetric line r1 = r2
rr = np.linspace(0.8, 2.0, 120001)
rs = rr[np.argmin(leps(rr, rr))]
v_sad = float(leps(rs, rs))
v_inf = float(leps(np.array(50.0), np.array(RE_M)))      # reactant valley floor (A far away)


def descend(sign, ds=2e-3, nmax=4000):
    pts = [(rs, rs)]
    r1, r2 = rs + sign * 1e-3, rs - sign * 1e-3
    for _ in range(nmax):
        g1, g2 = grad(r1, r2)
        gn = math.hypot(g1, g2)
        if gn < 1e-7 or max(r1, r2) > 3.45:
            break
        r1, r2 = r1 - ds * g1 / gn, r2 - ds * g2 / gn
        pts.append((r1, r2))
    return np.array(pts)


side_p = descend(+1)       # toward large r1 = A-B distance: reactants A + BC
side_m = descend(-1)       # toward large r2: products AB + C
path = np.vstack([side_p[::-1], side_m[1:]])
seg = np.hypot(np.diff(path[:, 0]), np.diff(path[:, 1]))
s_arc = np.concatenate([[0], np.cumsum(seg)])
s_arc -= s_arc[len(side_p) - 1]
v_path = leps(path[:, 0], path[:, 1])
barrier = v_sad - v_inf
assert barrier > 0
assert np.all(np.diff(v_path[:len(side_p)]) > -1e-9)    # energy rises monotonically to the saddle
add("s111-model-pct", barrier / D_M * 100, 2)            # pass height, percent of the bond energy

g1 = np.linspace(0.55, 3.6, 400)
X, Y = np.meshgrid(g1, g1)        # X = A-B distance, Y = B-C distance
V = leps(X, Y)
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 5.0),
                               gridspec_kw={"height_ratios": [3.0, 1.6], "hspace": 0.32})
levels = np.append(np.arange(-0.95, -0.04, 0.1) * D_M, v_sad)
axa.contour(X, Y, V, levels=np.sort(levels), colors=SLATEB, linewidths=0.6,
            negative_linestyles="solid")
axa.plot(path[:, 0], path[:, 1], color=GARNET, lw=1.5, ls=(0, (5, 2)))
axa.plot([rs], [rs], "o", ms=4.5, color=GARNET)
WHITE = dict(facecolor="white", edgecolor="none", pad=1.2)
axa.annotate("activated complex", xy=(rs, rs), xytext=(rs + 0.75, rs + 0.42), ha="left",
             va="center", bbox=WHITE,
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=0, shrinkB=3))
axa.text(3.5, RE_M + 0.12, "reactant valley\nA + BC", ha="right", va="bottom", bbox=WHITE)
axa.text(RE_M + 0.12, 3.5, "product valley\nAB + C", ha="left", va="top", bbox=WHITE)
axa.text(3.5, 3.5, "high energy:\nall three apart", ha="right", va="top", color=SLATEB,
         bbox=WHITE)
axa.set_xlim(0.55, 3.6)
axa.set_ylim(0.55, 3.6)
axa.set_aspect("equal")
axa.set_xticks([])
axa.set_yticks([])
axa.set_xlabel("Distance A–B")
axa.set_ylabel("Distance B–C")
axa.text(0.02, 0.98, "(a)", transform=axa.transAxes, ha="left", va="top", fontweight="bold",
         bbox=dict(facecolor="white", edgecolor="none", pad=1))
axb.plot(s_arc, v_path - v_inf, color=GARNET, lw=1.5)
axb.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axb.plot([0], [barrier], "o", ms=4.5, color=GARNET)
axb.text(0.15, barrier * 1.02, "activated complex", ha="left", va="bottom")
smax = min(-s_arc[0], s_arc[-1])
axb.set_xlim(-smax, smax)
axb.set_ylim(-0.12 * barrier, 1.45 * barrier)
axb.set_xticks([])
axb.set_yticks([])
axb.text(-smax * 0.97, 0.3 * barrier, "reactants", ha="left", va="bottom")
axb.text(smax * 0.97, 0.3 * barrier, "products", ha="right", va="bottom")
axb.set_xlabel("Reaction coordinate")
axb.set_ylabel("Potential energy")
axb.text(0.02, 0.96, "(b)", transform=axb.transAxes, ha="left", va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch11_01_surface." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch11_01_surface.csv"), "w", newline="", encoding="utf-8") as fh_:
    w = csv.writer(fh_)
    w.writerow(["Reaction coordinate (model units)", "Potential energy above reactants (model units)"])
    idx = np.linspace(0, len(s_arc) - 1, 41).astype(int)
    for i in idx:
        if abs(s_arc[i]) <= smax:
            w.writerow([f"{s_arc[i]:.2f}", f"{v_path[i] - v_inf:.3f}"])
val.add("s111-fig2-alt", (
    "Two-panel figure: (a) contour map of the potential energy of a model atom transfer, with "
    "the lowest path over a pass; (b) the energy along that path, highest at the activated "
    "complex."))
val.add("s111-fig2-long", (
    "Panel (a) is a map whose horizontal axis is the distance between atoms A and B and whose "
    "vertical axis is the distance between atoms B and C; contour lines join points of equal "
    "potential energy. Along the bottom edge runs a narrow valley in which B and C are bonded "
    "and A is far away: the reactants, A plus BC. Along the left edge runs a second valley in "
    "which A and B are bonded and C is far away: the products, AB plus C. The upper right of "
    "the map, where all three atoms are far apart, lies high in energy. A dashed curve follows "
    "the floor of the reactant valley from the right, turns near the corner where the two "
    "valleys meet, and continues up the floor of the product valley. Where it turns, on the "
    "diagonal at equal distances, a dot marks the activated complex at the top of the pass: "
    "the energy there is a maximum along the dashed path and a minimum across it. Panel (b) "
    "plots the potential energy along the dashed path, the reaction coordinate. It starts flat "
    "at the reactants, rises smoothly to a single maximum at the activated complex in the "
    "middle, and falls back to the same level at the products. The surface is computed from a "
    "model function with invented parameters, so neither axis carries numbers."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("A_coll (1e-10):", {k: v[1] for k, v in TAB.items()}, "P:", {k: v[3] for k, v in TAB.items()})
print("F+CH4 chain: dAB %.4f sigma %.4f mu %.4f vrel %.1f Acoll %.4g Acoll_mol %.4g P %.3f"
      % (dAB, sig_nm2, mu_m, vrel, Acoll, Acoll_mol, P_fch4))
print("OH+CH4 f298 %.4g f308 %.4g Emin %.3f; est ratio %.3g" % (f298, f308, Emin_oh,
                                                               10 ** (est_exp + 1) / k_oh))
print("sucrose dH %.1f dS %.2f TdS %.2f dG %.1f x %.3f kEyring %.3g t1/2(meas) %.1f yr"
      % (dH_s, dS_s, TdS_p, dG_s, x_s, k_s, math.log(2) / k_s_meas / YEAR))
print("kTh %.4g, tcross %.4g ps, kd %.4g" % (kTh, H / (KB * T) * 1e12, kd))
print("trehalose k %.3g t1/2 %.3g yr; fructose ratio %.3g (meas %.3g)"
      % (k_t, th_t_s / YEAR, math.exp(lnr), k_f / k_s_meas))
print("C1 P %.4f Emin %.2f; C2 fac %.3f th25 %.0f th37 %.1f; C3 %.4g"
      % (Pcorr, Emin_c, fac, th25, th25 / fac, (1 + xo) * math.exp(-xo)))
print("LEPS saddle r %.4f barrier %.4f, path s %.3f..%.3f" % (rs, barrier, s_arc[0], s_arc[-1]))
