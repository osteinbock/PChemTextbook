"""Section 27.1 Rate constants from partition functions: every number of the text, Table 27.1,
the Worked example, the practice items, the challenges and their solutions.

Writes compute/out/ch27_01.tex (\\opchemsetval lines, keys s271-...). Figure 27.1 is a TikZ
schematic (figures/src/ch27_01_pass.tex) with no numbers.

Registry inputs (registry/data.json):
  constants k_B, h, c, N_A
  species F, H, O, CH4, H2 molar masses (as Section 11.1 reads them)
  species.H2.diatomic_constants_X_huber_herzberg (B_e), species.CH4.rotational_constants_cccbdb
      (ground-state B of the spherical top), species.OH.diatomic_constants_X_huber_herzberg (B_e;
      added by this writer, 2026-11-15, WebBook Huber-Herzberg page for 16O1H)
  species.F.energy_levels_asd (added by this writer, NIST ASD 5.12; C27.3 only)
  kinetics.collision_parameters.lennard_jones_svehla (Section 11.1's diameters, F and OH estimated)
  kinetics.{F_CH4, F_H2, OH_CH4}.arrhenius_jpl, kinetics.F_H2.k_298_jpl (one evaluation, JPL, as 11.1)
  kinetics.carbonic_anhydrase_II.kcat_angeli (P27.6)
  materials.human_body.temperature_normal, materials.flat_flame_ch4_air.cars_temperatures_dlr (P27.1)
  history.eyring-1935, history.evans-polanyi-1935 (A look back; registry check N2: only "in the
      same year as Eyring", never "independently")

Values that Section 11.1 printed (k_B T/h at 298 K, the steric factors of Table 11.1, the
F + H2 reduced mass and pair diameter) are recomputed here with 11.1's keys and rounding and asserted
against book/compute/out/ch11_01.tex.

Counting rule of the steric factor (stated in the text): each rotation of the reactants that the
complex turns into a stiff vibration contributes a factor (Theta_R/T)^(1/2) (q_V = 1 for the new
stiff vibration), Theta_R = h c B/k_B from the reactant's own rotational constant (Part V convention:
B_e for diatomics; CH4's ground-state B as CCCBDB tabulates it); the symmetry numbers are left out of
the rotational factors and enter as the number of equivalent passes, the reactants' symmetry numbers
over the complex's (2, 4 and 12; editor 27.1 after science flag S1). Linear F-H-H complex: H2 loses 2 rotations; F-H-CH3 (C3v): CH4 loses the 2 rotations
about axes across the F-H-C line; HO-H-CH3: OH loses 2, CH4 loses 2. Electronic degeneracies are left
out of Table 27.1 (stated) and taken up in C27.3.
Registry check (work/ch25/flags_registry.json): N2 handled in the A look back (wording "in the same
year"); the activated-complex geometry is missing (registry notes), so P27.2 and C27.2 use a stated,
illustrative F-H-H geometry chosen here and said so in the items; no other flag touches this section.
Rounding: every printed chain is computed from the rounded values it prints (rnd()). Version 2
(PC-031, D24, formatting.md section 7): at the PC-031 sites (P27.2 and P27.4 of version 1) the values
are carried at full precision and rounded once, and the printed steps carry guard figures.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

KB, H, C, NA = const("k_B"), const("h"), const("c"), const("N_A")
R = gas_constant()
KIN = DATA["kinetics"]
HC_KB = H * C * 100 / KB                     # K cm (second radiation constant)

val = Values("ch27_01")

# values that Section 11.1 printed (the real book's compute output)
BOOK_OUT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "book", "compute", "out",
                        "ch11_01.tex")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out", "ch11_01.tex")
with open(BOOK_OUT, encoding="utf-8") as f_:
    S111 = dict(re.findall(r"\\opchemsetval\{(s111-[^}]*)\}\{([^}]*)\}", f_.read()))
# other earlier values printed again here (editor 27.1: k_B T/hc of 22.1, CH4's B of 22.2,
# carbonic anhydrase II's k_cat of 11.2), read the same way and asserted below
EARLIER = {}
for name in ("ch22_01", "ch22_02", "ch11_02"):
    with open(os.path.join(os.path.dirname(BOOK_OUT), name + ".tex"), encoding="utf-8") as f_:
        EARLIER.update(re.findall(r"\\opchemsetval\{(s[0-9]{3}-[^}]*)\}\{([^}]*)\}", f_.read()))


def rnd(x, n):
    return float(sig(x, n))


def sci(x, n):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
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


T = 298.0
val.add("s271-T", "298")
kTh = add_sci("s271-kTh", KB * T / H, 3)                       # 6.21e12 s-1
assert (sci(KB * T / H, 3)) == (S111["s111-kTh-m"], S111["s111-kTh-e"])
add("s271-tcross-ps", H / (KB * T) * 1e12, 2)                  # 0.16 ps, as 11.1
assert sig(H / (KB * T) * 1e12, 2) == S111["s111-tcross-ps"]
kT_hc = add("s271-kThc", KB * T / (H * C * 100), 4)            # 207.1 cm-1 at 298 K
assert sig(KB * T / (H * C * 100), 4) == EARLIER["s221-kt-cm"]    # as Section 22.1 prints it

# ---------------------------------------------------------------------------------------
# Math note: the low-frequency limit of q_V, checked for a loose mode of 10 cm-1 (chosen)
# ---------------------------------------------------------------------------------------
NU_LOOSE = 10                                                   # cm-1, chosen for the check
val.add("s271-loose-nu", str(NU_LOOSE))
x_l = add("s271-loose-x", NU_LOOSE / kT_hc, 3)                  # 0.0483, from the printed 207.1
q_ex = add("s271-loose-qex", 1 / (1 - math.exp(-x_l)), 3)      # 21.2
q_ap = add("s271-loose-qap", 1 / x_l, 3)                        # 20.7
add("s271-loose-pct", (1 / (1 - math.exp(-x_l)) * x_l - 1) * 100, 2)   # 2.4 percent

# ---------------------------------------------------------------------------------------
# Two atoms: F and H atoms, r_dagger chosen equal to their pair diameter (11.1's diameters)
# ---------------------------------------------------------------------------------------
SV = {row["species"]: row["sigma"] for row in
      KIN["collision_parameters"]["lennard_jones_svehla"]["value"]}   # angstrom
MF = add("s271-a-MF", species("F", "molar_mass"), 5)            # 18.998, as 11.1
MH = add("s271-a-MH", species("H", "molar_mass"), 4)            # 1.008, as 11.1
assert sig(MF, 5) == S111["s111-w-MF"] and sig(MH, 4) == S111["s111-p7-MH"]
dF = add("s271-a-dF", SV["F"] / 10, 4)                          # 0.2968 nm
assert sig(SV["F"] / 10, 4) == S111["s111-w-dF"]                 # as Section 11.1 prints it
dH = add("s271-a-dH", SV["H"] / 10, 4)                          # 0.2708 nm (same table, not printed in 11.1)
r_a = add("s271-a-r", (dF + dH) / 2, 4)                         # 0.2838 nm
mu_a = add("s271-a-mu", MF * MH / (MF + MH), 4)                 # g mol-1
mu_a_kg = add_sci("s271-a-mukg", mu_a * 1e-3 / rnd(NA, 4), 4)   # kg
I_a = add_sci("s271-a-I", mu_a_kg * (r_a * 1e-9) ** 2, 4)       # kg m2
qR_a = add("s271-a-qR", 8 * math.pi ** 2 * I_a * KB * T / H ** 2, 3)   # about 95
# both routes to A: TST with partition functions per unit volume, and sigma v_rel
mA, mB = MF * 1e-3 / NA, MH * 1e-3 / NA


def lam(m, TT=T):
    return H / math.sqrt(2 * math.pi * m * KB * TT)


rr = r_a * 1e-9
qR_exact = 8 * math.pi ** 2 * (mA * mB / (mA + mB)) * rr ** 2 * KB * T / H ** 2
A_tst = KB * T / H * (lam(mA) ** 3 * lam(mB) ** 3 / lam(mA + mB) ** 3) * qR_exact * 1e6
A_ct = math.pi * rr ** 2 * math.sqrt(8 * KB * T / (math.pi * mA * mB / (mA + mB))) * 1e6
assert abs(A_tst / A_ct - 1) < 1e-12                            # term for term
add_sci("s271-a-A", A_ct, 3)                                    # cm3 molecule-1 s-1
lamF = add("s271-a-lamF", lam(mA) * 1e12, 3)                     # pm, thermal wavelengths
lamH = add("s271-a-lamH", lam(mB) * 1e12, 3)

# ---------------------------------------------------------------------------------------
# Steric factors by counting (Table 27.1, Worked example, Your turn, text)
# ---------------------------------------------------------------------------------------
B_H2 = species("H2", "diatomic_constants_X_huber_herzberg")["B_e"]
B_OH = species("OH", "diatomic_constants_X_huber_herzberg")["B_e"]
B_CH4 = species("CH4", "rotational_constants_cccbdb")["B"]
val.add("s271-B-H2", f"{B_H2}")
val.add("s271-B-OH", f"{B_OH}")
val.add("s271-B-CH4", sig(B_CH4, 4))                             # 5.241, as Section 22.2
assert sig(B_CH4, 4) == EARLIER["s222-ch4-b"]
th_H2 = add("s271-th-H2", HC_KB * B_H2, 4)                      # 87.55 K
th_OH = add("s271-th-OH", HC_KB * B_OH, 4)                      # 27.21 K
th_CH4 = add("s271-th-CH4", HC_KB * rnd(B_CH4, 4), 4)           # 7.541 K, from the printed B
tr_H2 = add("s271-tr-H2", T / th_H2, 4)                          # T/Theta_R, from printed Theta
tr_OH = add("s271-tr-OH", T / th_OH, 4)
tr_CH4 = add("s271-tr-CH4", T / th_CH4, 4)
add("s271-pd-H2", math.sqrt(tr_H2), 3)                          # per lost rotation
add("s271-pd-OH", math.sqrt(tr_OH), 3)
add("s271-pd-CH4", math.sqrt(tr_CH4), 3)
# carbon dioxide, a heavier linear molecule, for the size of one lost rotation (text only)
B_CO2 = species("CO2", "rotational_constants_cccbdb")["B"]
add("s271-pd-CO2", math.sqrt(T / (HC_KB * B_CO2)), 2)           # about 23

# the measured steric factors of Table 11.1, recomputed with 11.1's keys and rounding
MM = {"CH4": species("CH4", "molar_mass"), "H2": species("H2", "molar_mass"),
      "F": species("F", "molar_mass"),
      "OH": species("O", "molar_mass") + species("H", "molar_mass")}
JPL = {r: KIN[r]["arrhenius_jpl"]["value"] for r in ("F_CH4", "F_H2", "OH_CH4")}


def a_coll(a, b, TT):
    dab = (SV[a] / 10 + SV[b] / 10) / 2 * 1e-9
    mu = MM[a] * MM[b] / (MM[a] + MM[b]) * 1e-3 / NA
    return math.pi * dab ** 2 * math.sqrt(8 * KB * TT / (math.pi * mu)) * 1e6


PMEAS = {}
for key, a, b, r in (("fch4", "F", "CH4", "F_CH4"), ("fh2", "F", "H2", "F_H2"),
                     ("ohch4", "OH", "CH4", "OH_CH4")):
    ac_r = rnd(a_coll(a, b, T) / 1e-10, 3)
    P = sig(JPL[r]["A"] / 1e-10 / ac_r, 2)
    assert P == S111[f"s111-tab-{key}-P"], (key, P)
    val.add(f"s271-Pm-{key}", P)
    PMEAS[key] = float(P)

# counted: number of equivalent passes x product of the lost-rotation factors (editor 27.1,
# science S1): passes = product of the reactants' symmetry numbers / that of the complex
# (Section 25.3's symmetry numbers): F 1, H2 2, CH4 12, OH 1; linear F-H-H 1, C3v F-H-CH3 3,
# HO-H-CH3 with a stiff twist (Cs) 1, so 2, 4 and 12
SIGMA = {"F": 1, "H2": 2, "CH4": 12, "OH": 1}
SIGMA_C = {"fh2": 1, "fch4": 3, "ohch4": 1}
PAIR = {"fh2": ("F", "H2"), "fch4": ("F", "CH4"), "ohch4": ("OH", "CH4")}
NH = {k: SIGMA[a] * SIGMA[b] // SIGMA_C[k] for k, (a, b) in PAIR.items()}
assert NH == {"fh2": 2, "fch4": 4, "ohch4": 12}
val.add("s271-sig-CH4", str(SIGMA["CH4"]))
val.add("s271-sig-H2", str(SIGMA["H2"]))
val.add("s271-sig-fch4c", str(SIGMA_C["fch4"]))
assert NH["ohch4"] == 4 * 3        # four H atoms of methane x three positions of the OH hydrogen
NLOST = {"fh2": 2, "fch4": 2, "ohch4": 4}
qlost = {"fh2": tr_H2, "fch4": tr_CH4}
qlost["ohch4"] = add("s271-ql-ohch4", tr_OH * tr_CH4, 3)        # 433, printed in the Example
val.add("s271-ql-fh2", sig(tr_H2, 4))
val.add("s271-ql-fch4", sig(tr_CH4, 4))
PC = {}
for key in ("fh2", "fch4", "ohch4"):
    val.add(f"s271-nh-{key}", str(NH[key]))
    val.add(f"s271-nl-{key}", str(NLOST[key]))
    PC[key] = add(f"s271-Pc-{key}", NH[key] / qlost[key], 2)
    # counted over measured, from the printed values; below 1 reported as measured over counted
    ratio = PC[key] / PMEAS[key]
    add(f"s271-rat-{key}", ratio if ratio >= 1 else 1 / ratio, 2)
assert sig(PC["ohch4"], 2) == sig(12 / (T / HC_KB / B_OH * T / HC_KB / B_CH4), 2)
# rotation counts of the F + H2 paragraph: reactants 2 (H2), linear complex 2
val.add("s271-fh2-rr", "2")
val.add("s271-fh2-rc", "2")
# the largest miss, in either direction (F + CH4, counted too small)
maxfac = max(max(PC[k] / PMEAS[k], PMEAS[k] / PC[k]) for k in PC)
val.add("s271-maxfac", sig(maxfac, 1))                          # about 5
assert PMEAS["fch4"] / PC["fch4"] == maxfac
# how much more the hydroxyl radical loses than the fluorine atom (same target, CH4)
add("s271-ohf-c", PC["fch4"] / PC["ohch4"], 2)                  # counted, about 11
add("s271-ohf-m", PMEAS["fch4"] / PMEAS["ohch4"], 2)            # measured, about 71
# OH's own electronic factor (numbers S N6, editor 27.1): 2Pi_3/2 and 2Pi_1/2, each twofold,
# |A| apart (species.OH.spin_orbit_A_huber_herzberg); doublet complex, CH4 nondegenerate
A_OH = abs(species("OH", "spin_orbit_A_huber_herzberg"))
A_OH_p = add("s271-oh-A", A_OH, 4)                                # 139.2 cm-1
xOH = A_OH_p / kT_hc
fOH = add("s271-oh-f", 2 / (2 + 2 * math.exp(-xOH)), 2)           # 0.66
PCe = add("s271-oh-Pe", PC["ohch4"] * fOH, 2)                     # count with the factor
add("s271-oh-rate", PCe / PMEAS["ohch4"], 2)                      # times the measured value
# F + CH4: the low barrier and the uncertainty of its evaluated k (11.1's numbers, asserted)
val.add("s271-EoR-fch4", f"{JPL['F_CH4']['E_over_R']}")
assert f"{JPL['F_CH4']['E_over_R']}" == S111["s111-EoR-fch4"]
val.add("s271-fch4-unc", sig(JPL["F_CH4"]["f298"], 2))
assert sig(JPL["F_CH4"]["f298"], 2) == S111["s111-fch4-f298unc"]
# rotation count of the Worked example: reactants 2 + 3, complex 3
val.add("s271-ex-rr", "5")
val.add("s271-ex-rc", "3")
# both OH + CH4 values are of order 1e-2 (11.1's order-of-magnitude rule)
val.add("s271-ex-ord", str(round(math.log10(PC["ohch4"]))))
assert round(math.log10(PC["ohch4"])) == round(math.log10(PMEAS["ohch4"])) == -2

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1: k_B T/h at body temperature and in a flame
Tb_C = DATA["materials"]["human_body"]["temperature_normal"]["value"]       # 37 degC
Tb = Tb_C + 273.15
val.add("s271-p1-TbC", f"{Tb_C}")
Tb_r = add("s271-p1-Tb", Tb, 3)                                  # 310 K (no decimals in 37 degC)
flames = DATA["materials"]["flat_flame_ch4_air"]["cars_temperatures_dlr"]["value"]
Tf = [row["T_CARS"] for row in flames if row["flame"] == 22][0]  # 2100 K, measured
val.add("s271-p1-Tf", f"{Tf}")
kb_ = add_sci("s271-p1-kb", KB * Tb_r / H, 3)
kf_ = add_sci("s271-p1-kf", KB * Tf / H, 3)
add("s271-p1-tb", H / (KB * Tb_r) * 1e12, 3)                     # ps
add("s271-p1-tf", H / (KB * Tf) * 1e15, 3)                       # fs
add("s271-p1-ratio", Tf / Tb_r, 3)

# P2 and C2: a stated, illustrative linear F-H-H complex (no published geometry in the registry)
R_FH, R_HH = 0.155, 0.077                                        # nm, chosen for illustration
val.add("s271-p2-rFH", f"{R_FH:.3f}")
val.add("s271-p2-rHH", f"{R_HH:.3f}")
# Version 2 (PC-031, D24, formatting.md section 7): carried at full precision and rounded once,
# for printing; the printed steps of the solution carry a guard figure where the next step needs
# it (N_A 6.0221, Lambda 22.062 pm, I_mol 0.07123, I 1.183e-46), so that each step reproduces.
# v1 chained the rounded values (1/Lambda^3 9.26e31 and q_R 87.3; now 9.31e31 and 87.5).
M_c = MF + 2 * MH                                                # 21.014 g mol-1 (printed inputs)
val.add("s271-p2-M", sig(M_c, 5))
m_c = M_c * 1e-3 / NA                                            # kg, full precision
add_sci("s271-p2-mkg", m_c, 4)                                   # 3.489e-26
val.add("s271-NA-m", sig(NA / 1e23, 5))                          # 6.0221 (x 1e23), guard figure
assert sci(M_c * 1e-3 / float(sig(NA / 1e23, 5)) / 1e23, 4) == sci(m_c, 4)
lam_c = lam(m_c) * 1e12                                          # pm, full precision
val.add("s271-p2-lam", sig(lam_c, 3))                            # 22.1 pm (answer)
# the step value is Lambda from the printed m (numbers flag N3: 22.063 pm; unrounded 22.0616)
lam_step = lam(float(sci(m_c, 4)[0]) * 10 ** int(sci(m_c, 4)[1])) * 1e12
val.add("s271-p2-lamg", sig(lam_step, 5))                        # 22.063 pm (step, guard figures)
assert abs(lam_step - lam_c) < 2e-3
add_sci("s271-p2-qTV", 1 / (lam_c * 1e-12) ** 3, 3)              # 9.31e31 m-3
assert sci(1 / (float(sig(lam_step, 5)) * 1e-12) ** 3, 3) == sci(1 / (lam_c * 1e-12) ** 3, 3)
xs = [0.0, R_FH, R_FH + R_HH]
ms = [MF, MH, MH]
xcm = sum(m * x for m, x in zip(ms, xs)) / sum(ms)
add("s271-p2-xcm", xcm, 3)                                       # nm from F
I_amu = sum(m * (x - xcm) ** 2 for m, x in zip(ms, xs))          # g mol-1 nm2, full precision
val.add("s271-p2-Imol", sig(I_amu, 4))                           # 0.07123 (guard figure)
I_c = I_amu * 1e-3 / NA * 1e-18                                  # kg m2, full precision
add_sci("s271-p2-I", I_c, 3)                                     # 1.18e-46 (answer; C2 as in v1)
val.add("s271-p2-Ig", sig(I_c / 1e-46, 4))                       # 1.183 (x 1e-46), step to q_R
assert sci(I_c, 4)[1] == "-46"
qR_c = add("s271-p2-qR", 8 * math.pi ** 2 * I_c * KB * T / H ** 2, 3)   # 87.5
assert sig(8 * math.pi ** 2 * float(sig(I_c / 1e-46, 4)) * 1e-46 * KB * T / H ** 2, 3) == sig(qR_c, 3)

# P3: K-dagger from the measured k of F + H2 at 298 K
k_fh2 = add_sci("s271-p3-k", KIN["F_H2"]["k_298_jpl"]["value"], 2)          # 2.6e-11
Kd = add_sci("s271-p3-K", k_fh2 / kTh, 2)                         # cm3
add_sci("s271-p3-Knm", Kd * 1e21, 2)                              # nm3
KAPPA = 0.5                                                       # chosen
val.add("s271-p3-kappa", f"{KAPPA}")
add_sci("s271-p3-K2", k_fh2 / (KAPPA * kTh), 2)

# P4: wavenumber below which k_B T/(h nu) is within 5 percent of q_V at 298 K, the 5 percent
# measured against q_V as the item says (numbers N3): 1 - (1/x)/q_V = 1 - (1 - e^-x)/x = 0.05
PCT4 = 5
val.add("s271-p4-pct", str(PCT4))
val.add("s271-p4-frac", f"{1 - PCT4 / 100:.2f}")                  # 0.95
lo, hi = 1e-6, 1.0
for _ in range(200):                                              # bisection of (1-e^-x)/x = 0.95
    mid = (lo + hi) / 2
    if (1 - math.exp(-mid)) / mid > 1 - PCT4 / 100:
        lo = mid
    else:
        hi = mid
# version 2 (PC-031, D24): x carried at full precision (v1 multiplied the printed 0.103 and printed
# 21.3); the step prints x with a guard figure, 0.1035, so that 0.1035 x 207.1 gives the printed 21.4
x4 = lo
val.add("s271-p4-x", sig(x4, 4))                                  # 0.1035
add("s271-p4-x2", 2 * PCT4 / 100, 1)                              # estimate 1 - x/2 = 0.95: 0.1
nu4 = add("s271-p4-nu", x4 * KB * T / (H * C * 100), 3)           # cm-1, 21.4
assert sig(float(sig(x4, 4)) * kT_hc, 3) == sig(nu4, 3)
add("s271-p4-nu2", 2 * PCT4 / 100 * kT_hc, 3)                     # estimate, cm-1

# P5: two nonlinear reactants with methane-like rotations, nonlinear complex: 5 rotations lost
val.add("s271-p5-n", "5")
val.add("s271-p5-rr", "6")                                        # rotations of the two reactants
ql5 = add_sci("s271-p5-ql", tr_CH4 ** 2.5, 3)                     # (T/Theta)^(5/2)
add_sci("s271-p5-P", 1 / ql5, 2)

# P6: carbonic anhydrase II, Delta-dagger G from k_cat at 25 degC, then k at 37 degC
kcat = add_sci("s271-p6-kcat", KIN["carbonic_anhydrase_II"]["kcat_angeli"]["value"], 2)
assert sci(KIN["carbonic_anhydrase_II"]["kcat_angeli"]["value"], 2) == (
    EARLIER["s112-ca-kcat-m"], EARLIER["s112-ca-kcat-e"])       # as Section 11.2 prints it
rat6 = add_sci("s271-p6-ratio", kTh / kcat, 4)
ln6 = add("s271-p6-ln", math.log(rat6), 4)
RT298 = add("s271-p6-RT", R * T / 1000, 4)                        # 2.478 kJ mol-1
dG6 = add("s271-p6-dG", RT298 * ln6, 3)                           # kJ mol-1
RT310 = add("s271-p6-RT2", R * Tb_r / 1000, 4)
x6 = add("s271-p6-x", dG6 / RT310, 4)
ex6 = add_sci("s271-p6-ex", math.exp(-x6), 3)
k6 = add_sci("s271-p6-k2", kb_ * ex6, 2)
add("s271-p6-fac", k6 / kcat, 2)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2: the moment of inertia that the counting rule set equal to mu d_AB^2 (F + H2)
mu_fh2 = add("s271-c2-mu", MF * species("H2", "molar_mass") / (MF + species("H2", "molar_mass")), 4)
assert sig(mu_fh2, 4) == S111["s111-y-mu"]
d_fh2 = add("s271-c2-d", (SV["F"] + SV["H2"]) / 20, 4)           # 0.2898 nm, Table 11.1
assert sig(d_fh2, 4) == S111["s111-tab-fh2-d"]
I2 = add_sci("s271-c2-I2", mu_fh2 * 1e-3 / NA * (d_fh2 * 1e-9) ** 2, 3)   # kg m2
# C2 is not a PC-031 site: its printed chain stays that of v1, from the printed I of P2 (1.18e-46)
ratio_c2 = add("s271-c2-ratio", float(sig(I_c / 1e-46, 3)) * 1e-46 / I2, 2)
add("s271-c2-P", PC["fh2"] * ratio_c2, 2)

# C3: the electronic factor of the fluorine atom (complex taken as a doublet, g = 2)
lev = species("F", "energy_levels_asd")
dF_cm = [row["level"] for row in lev if row["J"] == "1/2" and row["term"] == "2P*"][0]
val.add("s271-c3-lev", f"{dF_cm}")
xF = add("s271-c3-x", HC_KB * dF_cm / T, 4)
eF = add("s271-c3-e", math.exp(-xF), 3)
qE = add("s271-c3-qE", 4 + 2 * eF, 4)
fE = add("s271-c3-f", 2 / qE, 3)
add("s271-c3-Pfh2", PC["fh2"] * fE, 2)
pf = add("s271-c3-Pfch4", PC["fch4"] * fE, 2)
add("s271-c3-miss", PMEAS["fch4"] / pf, 2)

# A look back
eyr = DATA["history"]["eyring-1935"]
ep = DATA["history"]["evans-polanyi-1935"]
assert eyr["year"] == ep["year"] == 1935
val.add("s271-hist-year", str(eyr["year"]))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()
print("Theta H2 %.4g OH %.4g CH4 %.4g; T/Theta %.4g %.4g %.4g" % (th_H2, th_OH, th_CH4,
                                                                 tr_H2, tr_OH, tr_CH4))
print("P counted", PC, "measured", PMEAS, "maxfac", maxfac)
print("two atoms: mu %.4g I %.4g qR %.4g A %.4g" % (mu_a, I_a, qR_a, A_ct))
print("P2: lam %.4g pm, I %.4g, qR %.4g; C2 ratio %.3g; C3 qE %.4g f %.3g" % (lam_c, I_c, qR_c,
                                                                            ratio_c2, qE, fE))
print("P4 x %.4g nu %.4g; P6 dG %.4g k310 %.3g" % (x4, x4 * kT_hc, dG6, k6))
