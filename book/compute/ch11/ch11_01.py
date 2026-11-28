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
# RT to four figures (2.478 kJ mol-1, the 2478 J mol-1 of the Worked example): the Eyring and
# Boltzmann exponents of this section are 5 to 63, and RT rounded to three figures shifted them by
# up to 0.06 and the rate constants by 5-6 percent (editor, 2026-11-13, numbers N1, science S6)
RT_kJ = add("s111-RT", R * T / 1000, 4)                 # 2.478 kJ mol-1
RT_exact = R * T / 1000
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
MC = add("s111-w-MCH4", MM["CH4"], 6)                   # 16.0425, as Chapter 3 prints it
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
x_oh = add("s111-Emin-oh-RT", EoR_oh / T, 4)             # 5.956 RT (1775 K has four figures)
f298 = add_sci("s111-f298", math.exp(-x_oh), 3)          # from the printed 5.956
assert sig(f298, 3) == sig(math.exp(-EoR_oh / T), 3)
# Section 10.4 prints the IUPAC evaluation for the same reaction (arrhenius_iupac, 200-300 K):
# E_a/R = 1690 K, 14.1 kJ mol-1. This section uses the JPL evaluation (all three rows of Table 11.1)
# and names both, comparing evaluation with evaluation (chapter editor, 2026-11-14, flag C3).
ARR_IUPAC = KIN["OH_CH4"]["arrhenius_iupac"]["value"]
EoR_iupac = ARR_IUPAC["E_over_R"]                        # 1690 K
val.add("s111-EoR-iupac", f"{EoR_iupac}")
add("s111-Ea-iupac", R * EoR_iupac / 1000, 3)            # 14.1 kJ mol-1
add("s111-eval-pct", (EoR_oh / EoR_iupac - 1) * 100, 1)  # the two E_a differ by 5 percent
T2 = 308.0
val.add("s111-T2", "308")
f308 = add_sci("s111-f308", math.exp(-EoR_oh / T2), 3)
add("s111-f-pct", (f308 / f298 - 1) * 100, 2)            # percent more
add("s111-vrel-pct", (math.sqrt(T2 / T) - 1) * 100, 2)   # v_rel rise, percent
val.add("s111-e", sig(math.e, 2))                        # about 2.7
add("s111-halfRT", R * T / 2 / 1000, 3)                  # RT/2 = 1.24 kJ mol-1
sqrte = add("s111-sqrte", math.exp(0.5), 3)              # e^(1/2) = 1.65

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
TAB_POW = -10                                            # common power of ten of the A columns
val.add("s111-tab-pow", str(TAB_POW))
TAB = {}
for key, a, b, r in ROWS:
    dab = rnd((d_nm(a) + d_nm(b)) / 2, 4)
    ac = a_coll(a, b, T)
    ac_r = rnd(ac / 10 ** TAB_POW, 3)                    # in 1e-10 cm3 molecule-1 s-1
    A_r = JPL[r]["A"] / 10 ** TAB_POW
    val.add(f"s111-tab-{key}-d", sig(dab, 4))
    val.add(f"s111-tab-{key}-Ac", sig(ac_r, 3))
    val.add(f"s111-tab-{key}-A", sig(A_r, 3 if r == "OH_CH4" else 2))
    P = A_r / ac_r
    val.add(f"s111-tab-{key}-P", sig(P, 2))
    TAB[key] = (dab, ac_r, A_r, rnd(P, 2))
assert sig(TAB["fch4"][1], 3) == sig(Acoll * 1e10, 3)    # table agrees with the Worked example
add("s111-P-oh-inv", 1 / TAB["ohch4"][3], 2)             # about 130
add("s111-c1-Pf", TAB["fch4"][3] / sqrte, 2)             # F + CH4 with the e^(1/2) correction: 0.32
add("s111-tab-ac-ratio", max(t[1] for t in TAB.values()) / min(t[1] for t in TAB.values()), 2)
A_oh_m = add_sci("s111-A-oh", A_oh, 3)                   # 2.45e-12
# the two sets of diameters for N2: Svehla's Lennard-Jones value and Chapter 1's hard-sphere value
# from the viscosity at 298.15 K (Chapman-Enskog, as compute/ch01/ch01_02.py derives it)
eta_n2 = species("N2", "viscosity_298K_1bar") * 1e-6
m_n2 = MM["N2"] * 1e-3 / NA
d_hs_n2 = math.sqrt(5 / 16 * math.sqrt(math.pi * m_n2 * KB * 298.15) / (math.pi * eta_n2))
val.add("s111-dN2-lj", sig(d_nm("N2"), 4))
val.add("s111-dN2-hs", sig(d_hs_n2 * 1e9, 3))            # 0.370 nm, as Section 1.2 prints it
val.add("s111-ln10", sig(math.log(10), 2))               # 2.3
val.add("s111-sqrt10", sig(math.sqrt(10), 2))            # 3.2, the rounding point of a mantissa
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
# Eyring chain: the exponent is printed to four figures (53.03) from the printed Delta G and RT, so
# that the printed k follows from printed inputs; it agrees with the unrounded chain (N1, S6).
x_s = add("s111-q-x", dG_s / RT_kJ, 4)                   # 53.03
k_s = add_sci("s111-q-k", kTh * math.exp(-x_s), 2)       # Eyring k, 5.8e-11
assert sig(k_s, 2) == sig(KB * T / H * math.exp(-dG_s / RT_exact), 2)   # printed dG, exact RT
k_s_meas = add_sci("s111-q-kmeas", suc["k_25C"], 1)      # 5e-11 measured (one figure)
# half-life from the measured k, one figure as its input (registry flag N7; numbers N6)
add("s111-q-thalf-yr", math.log(2) / k_s_meas / YEAR, 1)  # about 400 years
val.add("s111-q-c", "25")
# the measured k against the Eyring k: percent smaller, and the Gibbs-energy step that accounts for it
add("s111-q-gap-pct", (k_s - k_s_meas) / k_s * 100, 2)   # 14 percent
add("s111-q-gap-kJ", RT_kJ * math.log(k_s / k_s_meas), 2)   # 0.37 kJ mol-1
add("s111-q-kcalkJ", 0.1 * CAL, 2)                       # 0.1 kcal = 0.42 kJ, the source's step
Sfac = add_sci("s111-q-Sfac", math.exp(dS_s / R), 2)     # exp(dS/R), about 1e-3
# Arrhenius pre-exponential factor of a first-order reaction in solution: A = e (k_B T/h) e^(dS/R)
add_sci("s111-q-A", math.e * kTh * Sfac, 2)
add_sci("s111-q-ekTh", math.e * kTh, 2)                  # e k_B T/h, a pass with no entropy cost
val.add("s111-q-Sfac-pow", str(-round(math.log10(math.exp(dS_s / R)))))  # about 1e3-fold
val.add("s111-cal", sig(CAL, 4))                          # 4.184

kd = 8 * R * T_ETA / (3 * ETA_W) * 1000                  # L mol-1 s-1
add_sci("s111-kd", kd, 1)                                # about 7e9
val.add("s111-kd-T", "298")                               # room temperature, 298 K (D24)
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

# P: OH + CH4 energetic fraction in cold air, at the 230 K of Section 10.4's In practice (flag C7)
Tc = 230.0
val.add("s111-p2-T", "230")
x_c = add("s111-p2-x", EoR_oh / Tc, 4)                    # 7.717
fc = add_sci("s111-p2-f", math.exp(-x_c), 3)
assert sig(fc, 3) == sig(math.exp(-EoR_oh / Tc), 3)
add("s111-p2-ratio", f298 / fc, 2)                        # 5.8 (JPL E/R)
# Section 10.4's factor for k itself over the same cooling, from the IUPAC E/R (constant A): 5.3
add("s111-p2-ratio-iupac", math.exp(EoR_iupac * (1 / Tc - 1 / T)), 2)

# P: how many RT for one in a million
P3_POW = 6
val.add("s111-p3-pow", str(P3_POW))                      # one collision in 10^6
ln6 = add("s111-p3-ln", math.log(10 ** P3_POW), 3)       # 13.8
add("s111-p3-E", ln6 * RT_kJ, 3)                          # kJ mol-1

# P: trehalose
tre = SUGARS["trehalose"]
# the item gives the activation parameters in kJ mol-1 only (chapter rule; build B6)
dG_t = add("s111-p4-dG", kj(tre["dG_act_25C"]), 4)        # 155.2
x_t = add("s111-p4-x", dG_t / RT_kJ, 4)                   # 62.63, four figures (N1)
k_t = add_sci("s111-p4-k", kTh * math.exp(-x_t), 2)       # 3.9e-15
assert sig(k_t, 2) == sig(KB * T / H * math.exp(-dG_t / RT_exact), 2)
add_sci("s111-p4-ex", math.exp(-x_t), 3)
k_t_meas = add_sci("s111-p4-kmeas", tre["k_25C"], 2)      # 3.3e-15 measured
add("s111-p4-gap-pct", (k_t - k_t_meas) / k_t * 100, 2)   # measured smaller by 15 percent
YEAR_p = add_sci("s111-yr", YEAR, 4)                      # 1 year = 3.156e7 s (Julian year)
add_sci("s111-p4-th-yr", math.log(2) / k_t / YEAR_p, 2)   # 5.6e6 years, from the printed k
# version 2 (PC-031 named this item): unchanged. The key's chain from the stated Delta G and the
# section's RT = 2.478 kJ mol-1 gives k = 3.92e-15 s-1 unrounded and 5.6e6 years either way; the
# review's 5.65e6 years uses an unrounded RT (lead decision, 2026-11-22).
TdS_t = add("s111-p4-TdS", kj(tre["TdS_act_25C"]), 3)     # -21.3 kJ
add("s111-p4-dS", TdS_t * 1000 / T, 3)

# P: fructose against sucrose
fru = SUGARS["fructose"]
# given in kJ mol-1 only (build B6); the logarithms to four figures with RT = 2.478 (numbers N2)
dH_f = add("s111-p5-dH", kj(fru["dH_act"]), 3)            # 66.5
TdS_f = add("s111-p5-TdS", kj(fru["TdS_act_25C"]), 3)     # -45.6
val.add("s111-p5-TdS-mag", sig(-TdS_f, 3))
dHd = add("s111-p5-dHd", dH_s - dH_f, 3)                 # 47.7 kJ mol-1
TdSd = add("s111-p5-TdSd", TdS_p - TdS_f, 3)             # 28.4 kJ mol-1 (magnitude)
lnH = add("s111-p5-lnH", dHd / RT_kJ, 4)                 # 19.25, enthalpy term favors fructose
lnS = add("s111-p5-lnS", -TdSd / RT_kJ, 4)               # -11.46, entropy term
val.add("s111-p5-lnS-mag", sig(-lnS, 4))
add_sci("s111-p5-facH", math.exp(lnH), 2)
add_sci("s111-p5-facS", math.exp(lnS), 2)
lnr = add("s111-p5-ln", lnH + lnS, 3)                    # 7.79
r_f = add_sci("s111-p5-ratio", math.exp(lnr), 2)         # 2.4e3
assert sig(r_f, 2) == sig(math.exp((dHd - TdSd) / RT_exact), 2)
k_f = add_sci("s111-p5-kmeas", fru["k_25C"], 2)            # 1.1e-7
add_sci("s111-p5-mratio", k_f / k_s_meas, 1)               # 2e3 (the sucrose k has one figure)

# P: E_a of sucrose
add("s111-p6-Ea", dH_s + RT_kJ, 4)

# P: OH + CH4, A_coll and P from the diameters and molar masses (the third row of Table 11.1)
p7_dOH = add("s111-p7-dOH", d_nm("OH"), 4)               # 0.3147 nm (estimated in the source)
p7_dAB = add("s111-p7-dAB", (p7_dOH + dC) / 2, 5)        # 0.34525 nm (exact mean of the two)
p7_sig = add_sci("s111-p7-sigma", math.pi * (p7_dAB * 1e-9) ** 2, 4)    # m2
p7_MO = add("s111-p7-MO", species("O", "molar_mass"), 5)                # 15.999
p7_MH = add("s111-p7-MH", species("H", "molar_mass"), 4)                # 1.008
p7_MOH = add("s111-p7-MOH", p7_MO + p7_MH, 5)                           # 17.007
p7_mu = add("s111-p7-mu", p7_MOH * MC / (p7_MOH + MC), 4)               # g mol-1
p7_vrel = add("s111-p7-vrel", math.sqrt(8 * RT_J / (math.pi * p7_mu * 1e-3)), 4)
p7_Ac_m3 = add_sci("s111-p7-Acoll-m3", p7_sig * p7_vrel, 4)            # m3 s-1
p7_Ac = add_sci("s111-p7-Acoll", p7_Ac_m3 * 1e6, 3)                     # cm3 molecule-1 s-1
add_sci("s111-p7-Acoll-mol", p7_Ac * NA_m / 1000, 3)                    # L mol-1 s-1
p7_P = add("s111-p7-P", A_oh_m / p7_Ac, 2)
assert sig(p7_Ac / 10 ** TAB_POW, 3) == sig(TAB["ohch4"][1], 3)        # agrees with the table
assert sig(p7_P, 2) == sig(TAB["ohch4"][3], 2)

# C: E_a = E_min + RT/2 for OH + CH4
# version 2 (D24, PC-031): from the unrounded steric factor, e^(1/2), E_a/R and RT/2
Pcorr = add("s111-c1-P", A_oh / a_coll("OH", "CH4", T) / math.exp(0.5), 2)
Emin_c = add("s111-c1-Emin", (R * EoR_oh - R * T / 2) / 1000, 3)
add("s111-c1-Ea", R * EoR_oh / 1000, 4)                  # 14.76 kJ mol-1 for the C11.1 key (N2)

# C: sucrose at body temperature (Eyring at both temperatures, dH and dS constant)
Tb = 310.0
val.add("s111-c2-T", "310")
val.add("s111-c2-C", "37")
# version 2 (D24, PC-031): from the item's stated inputs (Delta H and the Eyring k as printed),
# every intermediate step unrounded, each printed value rounded once
HoR_x = dH_s * 1000 / R                                  # K
dinv_x = 1 / T - 1 / Tb                                  # K-1
add_sci("s111-c2-HoR", HoR_x, 4)
add_sci("s111-c2-dinv", dinv_x, 4)
xb_x = HoR_x * dinv_x
add("s111-c2-x", xb_x, 4)                                # 1.784 (numbers flag N3)
fac_x = Tb / T * math.exp(xb_x)
add("s111-c2-fac", fac_x, 3)
add("s111-c2-Tr", Tb / T, 4)
add("s111-c2-ex", math.exp(xb_x), 3)
th25_x = math.log(2) / k_s / YEAR                        # from the stated Eyring k at 298 K
add("s111-c2-th25", th25_x, 2)
add("s111-c2-th37", th25_x / fac_x, 2)

# C: full kinetic energy above E_min
c3_1x = add("s111-c3-1x", 1 + x_oh, 4)                   # 6.956
add_sci("s111-c3-f", c3_1x * f298, 3)                    # from the printed factors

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
ax.text(Emin_oh - 0.9, 0.45, "threshold of\nOH + CH$_4$", ha="right", va="top", color=SLATE)
ax.set_xlim(0, EMAX)
YMIN = 1e-6                     # low enough that both lines stay on the plot to EMAX (science S10)
ax.set_ylim(YMIN, 1.5)
assert math.exp(-EMAX / (R * T / 1000)) > YMIN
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
alt1 = (f"Fraction of collisions above a threshold energy: warming from {T:.0f} to {TH:.0f} "
        f"kelvin raises it {sig(fh / f298, 2)}-fold at the OH plus methane threshold.")
assert len(alt1) <= 150, len(alt1)
val.add("s111-fig1-alt", alt1)
val.add("s111-fig1-long", (
    f"The horizontal axis shows the threshold energy from 0 to {EMAX:.0f} kilojoules per mole, "
    f"and the vertical axis, on a logarithmic scale from 0.000001 to 1, the fraction of "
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


def descend(sign, ds=2e-3, nmax=6000, rmax=4.6):
    """Steepest descent from the saddle; continued past the map (to rmax) so that panel (b)
    reaches the valley floors at both ends (science S11, build B3)."""
    pts = [(rs, rs)]
    r1, r2 = rs + sign * 1e-3, rs - sign * 1e-3
    for _ in range(nmax):
        g1, g2 = grad(r1, r2)
        gn = math.hypot(g1, g2)
        if gn < 1e-7 or max(r1, r2) > rmax:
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
# energies in units of the B-C bond energy D_M, distances in units of its bond length RE_M
E_pass = add("s111-model-pass", barrier / D_M, 2)        # 0.22
val.add("s111-model-plateau", sig((0.0 - v_inf) / D_M, 1))    # plateau (all apart) at 1
assert abs(float(leps(np.array(60.0), np.array(60.0))) - 0.0) < 1e-9
r_ts = add("s111-model-rts", rs / RE_M, 2)                # both distances at the activated complex
# where B-C has stretched by 5 percent on the way in, A-B is still this far away (in bond lengths)
STRETCH = 0.05                                             # chosen: a 5 percent stretch of B-C
val.add("s111-model-strpct", sig(STRETCH * 100, 1))
i_str = int(np.argmax(side_p[::-1][:, 1] > (1 + STRETCH) * RE_M))
r_ab_str = add("s111-model-rab", side_p[::-1][i_str, 0] / RE_M, 2)
assert r_ab_str > r_ts > 1.0

# panel (b) range: symmetric about the saddle and wide enough that the curve meets the dotted
# line of the valley floors at both ends
smax = min(-s_arc[0], s_arc[-1])
# smallest half-width (to 0.1) at which the curve is within 1 percent of the pass height of the floor
S_SHOW = next(x for x in np.arange(1.0, smax, 0.1)
              if max(np.interp(-x, s_arc, v_path), np.interp(x, s_arc, v_path)) - v_inf
              < 0.01 * (v_sad - v_inf))
S_SHOW = float(np.round(S_SHOW, 1))
end_lo = float(np.interp(-S_SHOW, s_arc, v_path)) - v_inf
end_hi = float(np.interp(S_SHOW, s_arc, v_path)) - v_inf
assert max(end_lo, end_hi) < 0.01 * barrier, (end_lo, end_hi)

g1 = np.linspace(0.55, 3.6, 400)
X, Y = np.meshgrid(g1, g1)        # X = A-B distance, Y = B-C distance
V = leps(X, Y)
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.55, 5.3),
                               gridspec_kw={"height_ratios": [3.0, 1.6], "hspace": 0.30})
fig.subplots_adjust(left=0.13, right=0.80, top=0.95, bottom=0.06)   # room for the exit labels
# fewer contours than the draft, so that the labels fit between them (build B2)
levels = np.sort(np.concatenate([[-0.95, -0.85], np.arange(-0.6, -0.15, 0.2)]) * D_M)
levels = np.sort(np.append(levels, v_sad))
cs = axa.contour(X, Y, V, levels=levels, colors=SLATEB, linewidths=0.6,
                 negative_linestyles="solid")
axa.plot(path[:, 0], path[:, 1], color=GARNET, lw=1.5, ls=(0, (5, 2)))
axa.plot([rs], [rs], "o", ms=4.5, color=GARNET)
XL = 3.6
axa.set_xlim(0.55, XL)
axa.set_ylim(0.55, XL)
axa.set_aspect("equal")
# version 2 (PC-373): ticks in B-C bond lengths, so that P11.5 can read the distances
TICKS_A = [k * 0.5 * RE_M for k in range(2, 7)]          # 1.0, 1.5, ..., 3.0 bond lengths
axa.set_xticks(TICKS_A)
axa.set_yticks(TICKS_A)
axa.set_xticklabels([f"{t / RE_M:.1f}" for t in TICKS_A])
axa.set_yticklabels([f"{t / RE_M:.1f}" for t in TICKS_A])
axa.set_xlabel("Distance A–B (B–C bond lengths)")
axa.set_ylabel("Distance B–C (B–C bond lengths)")
for ax_, lab_ in ((axa, "(a)"), (axb, "(b)")):
    ax_.text(-0.03, 1.0, lab_, transform=ax_.transAxes, ha="right", va="top", fontweight="bold")
# where the two valleys leave the map: the separated reactants and products, outside the frame
y_exit = float(np.interp(XL, side_p[:, 0], side_p[:, 1]))
x_exit = float(np.interp(XL, side_m[:, 1], side_m[:, 0]))
axa.annotate("reactants\nA + BC", xy=(XL, y_exit), xytext=(4, 0), textcoords="offset points",
             ha="left", va="center", annotation_clip=False)
axa.annotate("products AB + C", xy=(x_exit, XL), xytext=(-6, 3), textcoords="offset points",
             ha="left", va="bottom", annotation_clip=False)

# Labels inside the map sit in open space: no contour line, no path and no other label inside a
# label's box (no white boxes; build B2). Each takes the free grid position nearest its preferred
# spot within a stated radius; the script stops if there is none.
fig.canvas.draw()
REN = fig.canvas.get_renderer()
OBST = [axa.transData.transform(p.vertices) for p in cs.get_paths() if len(p.vertices)]
OBST.append(axa.transData.transform(path))
PLACED = []


def is_free(txt, pad=2.5):
    bb = txt.get_window_extent(REN)
    x0, y0, x1, y1 = bb.x0 - pad, bb.y0 - pad, bb.x1 + pad, bb.y1 + pad
    ab = axa.get_window_extent(REN)
    if x0 < ab.x0 + 2 or x1 > ab.x1 - 2 or y0 < ab.y0 + 2 or y1 > ab.y1 - 2:
        return False
    for pts in OBST:
        if np.any((pts[:, 0] > x0) & (pts[:, 0] < x1) & (pts[:, 1] > y0) & (pts[:, 1] < y1)):
            return False
    for o in PLACED:
        if not (x1 < o.x0 or x0 > o.x1 or y1 < o.y0 or y0 > o.y1):
            return False
    return True


def place(text, pref, radius, **kw):
    t = axa.text(pref[0], pref[1], text, ha="center", va="center", **kw)
    cand = [(x, y) for x in np.linspace(0.6, 3.55, 119) for y in np.linspace(0.6, 3.55, 119)
            if (x - pref[0]) ** 2 + (y - pref[1]) ** 2 <= radius ** 2]
    cand.sort(key=lambda p: (p[0] - pref[0]) ** 2 + (p[1] - pref[1]) ** 2)
    for x, y in cand:
        t.set_position((x, y))
        if is_free(t):
            PLACED.append(t.get_window_extent(REN))
            return (x, y)
    raise AssertionError("no free spot for label " + text)


place("plateau:\nall three\napart", (3.1, 3.1), 0.5, color=SLATEB)
pos_ac = place("activated\ncomplex", (rs + 0.7, rs + 0.7), 0.6)
axa.annotate("", xy=(rs, rs), xytext=pos_ac,
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=10, shrinkB=3))

S_OK = np.abs(s_arc) <= S_SHOW
axb.plot(s_arc[S_OK], v_path[S_OK] - v_inf, color=GARNET, lw=1.5)
axb.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axb.plot([0], [barrier], "o", ms=4.5, color=GARNET)
axb.text(0.15, barrier * 1.02, "activated complex", ha="left", va="bottom")
axb.set_xlim(-S_SHOW, S_SHOW)
axb.set_ylim(-0.12 * barrier, 1.45 * barrier)
axb.set_xticks([])
axb.set_yticks([])
axb.text(-S_SHOW * 0.97, 0.3 * barrier, "reactants", ha="left", va="bottom")
axb.text(S_SHOW * 0.97, 0.3 * barrier, "products", ha="right", va="bottom")
axb.set_xlabel("Reaction coordinate")
axb.set_ylabel("Potential energy")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch11_01_surface." + ext))
plt.close(fig)
# CSV: the path, sampled symmetrically, with the two distances that place it on the map and the
# energy in named units (build B1)
with open(os.path.join(FIG, "ch11_01_surface.csv"), "w", newline="", encoding="utf-8") as fh_:
    w = csv.writer(fh_)
    w.writerow(["Reaction coordinate (model units)",
                "A–B distance (B–C bond lengths)", "B–C distance (B–C bond lengths)",
                "Potential energy above the reactant valley (B–C bond energies)"])
    for s_ in np.linspace(-S_SHOW, S_SHOW, 27):
        r1_ = float(np.interp(s_, s_arc, path[:, 0]))
        r2_ = float(np.interp(s_, s_arc, path[:, 1]))
        e_ = float(np.interp(s_, s_arc, v_path)) - v_inf
        w.writerow([f"{s_:.1f}", f"{r1_ / RE_M:.2f}", f"{r2_ / RE_M:.2f}",
                    f"{e_ / D_M:.3f}"])
alt2 = ("Contour map of a model atom transfer with a dashed path over a pass, and the energy "
        "along that path peaking at the activated complex.")
assert len(alt2) <= 150, len(alt2)
val.add("s111-fig2-alt", alt2)
long2 = (
    "Panel (a) is a contour map of equal-energy lines with the A–B distance across and the B–C "
    f"distance up, both {0.55 / RE_M:.2f} to {XL / RE_M:.1f} bond lengths. A long valley runs along the bottom edge, where B and C "
    "are bonded and A is far away (reactants, A + BC), and a second up the left edge, "
    "where A and B are bonded (products, AB + C). The upper right, all three atoms apart, is a "
    f"plateau {sig((0.0 - v_inf) / D_M, 1)} B–C bond energy above the reactant valley. A dashed "
    "path comes in along the reactant valley, bends, and leaves up the product "
    "valley. At the bend a dot marks the activated complex, the top of a pass "
    f"{sig(barrier / D_M, 2)} bond energies high, where both distances are {sig(rs / RE_M, 2)} "
    "bond lengths. Panel (b) plots the energy along the path, rising from the reactant level "
    "(dotted line) to a single maximum at the activated complex and falling back.")
assert len(long2.split()) <= 150, len(long2.split())
val.add("s111-fig2-long", long2)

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
      % (k_t, math.log(2) / k_t / YEAR, math.exp(lnr), k_f / k_s_meas))
print("C1 P %.4f Emin %.2f; C2 fac %.3f th25 %.0f th37 %.1f; C3 %.4g"
      % (Pcorr, Emin_c, fac_x, th25_x, th25_x / fac_x, c3_1x * f298))
print("LEPS saddle r %.4f barrier %.4f, path s %.3f..%.3f" % (rs, barrier, s_arc[0], s_arc[-1]))
