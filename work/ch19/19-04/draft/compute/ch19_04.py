"""Section 19.4 Unequal sharing: bonds between different atoms: every number, the table, the figure,
the Worked example, the Practice items, the Challenges and their solutions.

Writes compute/out/ch19_04.tex (\\opchemsetval lines, keys s194-...) and
figures/ch19_04_ionic.{pdf,svg,csv}.

Registry values used (registry/data.json, all read here, none typed):
  species.{HF,HCl,HBr,HI,CO,LiF,NaCl,KCl}.dipole_moment_cccbdb and bond_length_<XY>_cccbdb
  species.{H,Li,B,C,O,F,Na,Cl}.electron_affinity_cccbdb
  atomic_data.ionization_energies_asd (H, Li, B, C, O, F, Na, Cl, K)
  species.{H,F,Cl,C,O,N,Li,Na,HF,HCl,CO,NaCl,LiF}.dHf_0_g_cccbdb  (D_0 is never stored)
  species.{HF,CO}.ionization_energy_cccbdb (photoelectron data)
  standards.debye; constants e, epsilon_0, N_A

**Printed inputs give printed results.** Every chain that the text prints is computed here from
the rounded values the text shows (the "printed" values P[...]), and an assert checks that the
full-precision result rounds to the same value or differs by at most one unit in the last place.

**Flags of the registry numbers check (work/ch19/flags_registry.json) and how this script handles
them.**
  N5 (the dipole list mixes mu_0 and mu_e): the values are used as stored; the figure caption says
     that they are mu_0 or mu_e as the database lists them. The differences (a few 0.01 D) do not
     change any printed percentage.
  N7 (an open Pauling table exists): not used. The section teaches Pauling's route through
     differences computed from stored D_0 values, so no tabulated Pauling value is needed.
  N1, N2, N3, N4, N6, N8, N9, N10 concern other sections' values (O2+, N2+ and O2+ adiabatic IEs,
     H2O frequencies, the H2 Morse constant, history entries of 19.1 and 20.3, the H2O
     photoelectron label, H2+, polyenes); none of them is read here.
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB, GOLDB = "#782F40", "#2E6DA4", "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch19_04")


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


def close(printed, full, d):
    """The printed value (string, d decimals) agrees with the full-precision value to one unit."""
    assert abs(num(printed) - full) <= 1.0001 * 10 ** (-d), (printed, full)


# ---------------------------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------------------------
E = const("e")                       # C, exact
EPS0 = const("epsilon_0")            # F m-1 = C2 J-1 m-1
NA = const("N_A")
DEBYE = DATA["standards"]["debye"]["value"]   # C m
EV_KJ = E * NA / 1000                # kJ/mol per eV per molecule
val.add("s194-eNA", fx(EV_KJ, 3))                       # 96.485
EVK = num(fx(EV_KJ, 3))
val.add("s194-debye-man", f"{DEBYE / 1e-30:.6f}")       # 3.335641 (as stored, 7 digits)
val.add("s194-debye-exp", "-30")
# 1 D in e pm: the dipole of charges +e and -e this far apart
D_EPM_full = DEBYE / (E * 1e-12)
val.add("s194-debye-epm", fx(D_EPM_full, 4))            # 20.8194
D_EPM = num(fx(D_EPM_full, 4))
# e^2/(4 pi eps0) in eV nm, for Coulomb energies between ions
COUL_full = E / (4 * math.pi * EPS0) / 1e-9             # (e^2/(4 pi eps0))/e in V m -> eV nm
val.add("s194-coul", fx(COUL_full, 3))                  # 1.440
COUL = num(fx(COUL_full, 3))
val.add("s194-e-man", "1.602")
val.add("s194-e-exp", "-19")
assert abs(E - 1.602e-19) < 0.0005e-19

# ---------------------------------------------------------------------------------------------
# Atoms: ionization energies (NIST ASD), electron affinities (CCCBDB), Mulliken values (Table 1)
# ---------------------------------------------------------------------------------------------
ZS = {"H": 1, "Li": 3, "B": 5, "C": 6, "O": 8, "F": 9, "Na": 11, "Cl": 17, "K": 19}
ASD = DATA["atomic_data"]["ionization_energies_asd"]["value"]
I_full = {s: [r for r in ASD if r["Z"] == z and r["ion_charge"] == 0][0]["IE"] for s, z in ZS.items()}
ATOMS = ["H", "Li", "B", "C", "O", "F", "Na", "Cl"]
EA = {s: species(s, "electron_affinity_cccbdb") for s in ATOMS}
I = {s: num(fx(v, 3)) for s, v in I_full.items()}           # printed to 0.001 eV
CHI = {}
for s in ATOMS:
    val.add(f"s194-I-{s}", fx(I[s], 3))
    val.add(f"s194-ea-{s}", fx(EA[s], 3))
    # chi_M = (I + E_ea)/2 from the printed values, rounded half-up to 0.001 eV
    CHI[s] = num(fx((I[s] + EA[s]) / 2, 3))
    close(fx(CHI[s], 3), (I_full[s] + EA[s]) / 2, 3)
    val.add(f"s194-chi-{s}", fx(CHI[s], 3))
val.add("s194-I-K", fx(I["K"], 3))
# ranking: F > Cl > O > H > C > B > Li > Na
order = sorted(ATOMS, key=lambda s: -CHI[s])
assert order == ["F", "Cl", "O", "H", "C", "B", "Li", "Na"], order
val.add("s194-chi-max-min", fx(CHI["F"] / CHI["Na"], 1))   # F about 3.7 times Na

# Mulliken differences used in the text (from the printed chi values)
DCHI = {
    "hf": CHI["F"] - CHI["H"], "hcl": CHI["Cl"] - CHI["H"], "co": CHI["O"] - CHI["C"],
    "nacl": CHI["Cl"] - CHI["Na"], "lif": CHI["F"] - CHI["Li"],
    "lih": CHI["H"] - CHI["Li"], "nah": CHI["H"] - CHI["Na"],
}
for k, v in DCHI.items():
    assert v > 0
    val.add(f"s194-dchi-{k}", fx(v, 3))
# ionization energies alone would put chlorine's level above hydrogen's
I_gap = I["H"] - I["Cl"]
assert I_gap > 0
val.add("s194-Igap-hcl", fx(I_gap, 3))

# HF photoelectron band of the fluorine lone pairs (1 pi) against the fluorine atom
IE_HF = species("HF", "ionization_energy_cccbdb")
val.add("s194-ie-hf", fx(IE_HF, 2))                       # 16.03 (+-0.04)
val.add("s194-ie-hf-gap", fx(I["F"] - num(fx(IE_HF, 2)), 2))
IE_CO = species("CO", "ionization_energy_cccbdb")
val.add("s194-ie-co", fx(IE_CO, 2))                       # 14.01

# ---------------------------------------------------------------------------------------------
# D_0 at 0 K from formation enthalpies (never stored); Pauling's route
# ---------------------------------------------------------------------------------------------
def hf0(s):
    return species(s, "dHf_0_g_cccbdb")


D0 = {
    "H2": 2 * hf0("H"), "F2": 2 * hf0("F"), "Cl2": 2 * hf0("Cl"), "N2": 2 * hf0("N"),
    "HF": hf0("H") + hf0("F") - hf0("HF"), "HCl": hf0("H") + hf0("Cl") - hf0("HCl"),
    "CO": hf0("C") + hf0("O") - hf0("CO"), "NaCl": hf0("Na") + hf0("Cl") - hf0("NaCl"),
    "LiF": hf0("Li") + hf0("F") - hf0("LiF"),
}
assert abs(D0["HF"] - 566.56) < 0.005 and abs(D0["HCl"] - 427.80) < 0.005
P = {k: num(fx(v, 1)) for k, v in D0.items()}              # printed to 0.1 kJ/mol
for k in ("H2", "F2", "Cl2", "N2", "HF", "HCl", "CO"):
    val.add(f"s194-D0-{k}", fx(P[k], 1))
val.add("s194-D0ev-HF", fx(D0["HF"] / EV_KJ, 3))          # 5.872 eV
val.add("s194-T0", "0")                                     # K, the temperature of the D_0 values
val.add("s194-D0-CO-N2", fx(P["CO"] - P["N2"], 1))
val.add("s194-D0ev-CO", fx(D0["CO"] / EV_KJ, 3))          # 11.109 eV

# Pauling, HF (in the text): Delta = D0(HF) - [D0(H2) + D0(F2)]/2
mean_hf = (P["H2"] + P["F2"]) / 2
val.add("s194-pa-hf-mean", fx(mean_hf, 1))                 # 293.3
mean_hf = num(fx(mean_hf, 1))
exc_hf = P["HF"] - mean_hf
val.add("s194-pa-hf-exc", fx(exc_hf, 1))                   # 273.3
exc_hf = num(fx(exc_hf, 1))
close(fx(exc_hf, 1), D0["HF"] - (D0["H2"] + D0["F2"]) / 2, 1)
# the excess is minus the formation enthalpy of HF at 0 K (same bookkeeping as Section 3.2)
assert abs((D0["HF"] - (D0["H2"] + D0["F2"]) / 2) + hf0("HF")) < 1e-9
val.add("s194-dHf0-HF", fx(-hf0("HF"), 1))                  # 273.3 (magnitude)
exc_hf_ev = num(fx(exc_hf / EVK, 3))
val.add("s194-pa-hf-ev", fx(exc_hf_ev, 3))                  # 2.833
pa_hf = num(fx(math.sqrt(exc_hf_ev), 3))
val.add("s194-pa-hf", fx(pa_hf, 3))                         # 1.683
close(fx(pa_hf, 3), math.sqrt((D0["HF"] - (D0["H2"] + D0["F2"]) / 2) / EV_KJ), 3)
# the factor for Delta in kJ/mol, derived (never typed): 1/sqrt(96.485)
val.add("s194-pa-factor", fx(1 / math.sqrt(EV_KJ), 4))     # 0.1018

# Pauling, HCl (Practice item)
mean_hcl = num(fx((P["H2"] + P["Cl2"]) / 2, 1))
exc_hcl = num(fx(P["HCl"] - mean_hcl, 1))
exc_hcl_ev = num(fx(exc_hcl / EVK, 3))
pa_hcl = num(fx(math.sqrt(exc_hcl_ev), 3))
close(fx(pa_hcl, 3), math.sqrt((D0["HCl"] - (D0["H2"] + D0["Cl2"]) / 2) / EV_KJ), 3)
val.add("s194-pa-hcl-mean", fx(mean_hcl, 1))
val.add("s194-pa-hcl-exc", fx(exc_hcl, 1))
val.add("s194-pa-hcl-ev", fx(exc_hcl_ev, 3))
val.add("s194-pa-hcl", fx(pa_hcl, 3))
val.add("s194-pa-ratio", fx(pa_hf / pa_hcl, 2))            # 1.72
val.add("s194-mu-ratio", fx(DCHI["hf"] / DCHI["hcl"], 2))  # 2.90 (Mulliken)
val.add("s194-exc-ratio", fx(exc_hf_ev / exc_hcl_ev, 2))   # 2.97 (the excesses themselves)

# ---------------------------------------------------------------------------------------------
# Dipole moments, bond lengths, ionic limits (Figure 1)
# ---------------------------------------------------------------------------------------------
MOL = {  # key: (formula, bond-length key)
    "hf": ("HF", "bond_length_HF_cccbdb"), "hcl": ("HCl", "bond_length_HCl_cccbdb"),
    "hbr": ("HBr", "bond_length_HBr_cccbdb"), "hi": ("HI", "bond_length_HI_cccbdb"),
    "co": ("CO", "bond_length_CO_cccbdb"), "lif": ("LiF", "bond_length_LiF_cccbdb"),
    "nacl": ("NaCl", "bond_length_NaCl_cccbdb"), "kcl": ("KCl", "bond_length_KCl_cccbdb"),
}
MU, R, ER, PCT = {}, {}, {}, {}
for k, (f, bl) in MOL.items():
    MU[k] = species(f, "dipole_moment_cccbdb")              # D
    R[k] = num(fx(species(f, bl) * 100, 1))                 # pm, printed to 0.1 pm
    ER[k] = num(sig(R[k] / D_EPM, 4))                       # D, from the printed factor
    full_eR = species(f, bl) * 1e-10 * E / DEBYE
    assert abs(ER[k] - full_eR) / full_eR < 2e-4
    PCT[k] = num(sig(100 * MU[k] / ER[k], 3))
    assert sig(100 * MU[k] / ER[k], 3) == sig(100 * MU[k] / full_eR, 3)
    val.add(f"s194-mu-{k}", f"{MU[k]:.3f}")
    val.add(f"s194-R-{k}", fx(R[k], 1))
    val.add(f"s194-eR-{k}", sig(ER[k], 4))
    val.add(f"s194-pct-{k}", sig(PCT[k], 3))
    val.add(f"s194-pcti-{k}", fx(100 * MU[k] / ER[k], 0))     # whole percent, for prose (from the unrounded ratio)
assert "negative end on carbon" in DATA["species"]["CO"]["dipole_moment_cccbdb"]["sign"]
alk = [PCT[k] for k in ("lif", "nacl", "kcl")]
val.add("s194-pct-alk-min", sig(min(alk), 3))
val.add("s194-pct-alk-max", sig(max(alk), 3))
val.add("s194-pcti-alk-min", min(fx(100 * MU[k] / ER[k], 0) for k in ("lif", "nacl", "kcl")))
val.add("s194-pcti-alk-max", max(fx(100 * MU[k] / ER[k], 0) for k in ("lif", "nacl", "kcl")))
assert sorted(PCT, key=PCT.get) == ["co", "hi", "hbr", "hcl", "hf", "nacl", "kcl", "lif"]

# ---------------------------------------------------------------------------------------------
# Worked example: the partial charge of HF and its orbital coefficients
# ---------------------------------------------------------------------------------------------
mu_cm = num(sig(MU["hf"] * DEBYE / 1e-30, 4))               # 6.094 (x 1e-30 C m)
val.add("s194-ex-mu-cm", sig(mu_cm, 4))
R_m = R["hf"] / 10                                            # 9.17 (x 1e-11 m)
val.add("s194-ex-R-m", fx(R_m, 2))
val.add("s194-ex-R-exp", "-11")
val.add("s194-ex-eR-exp", "-29")
val.add("s194-R-longer", f"{round(100 * (R['hcl'] / R['hf'] - 1)):d}")   # HCl bond 39% longer
eR_cm = num(sig(1.602 * R_m / 10, 4))                        # 1.469 (x 1e-29 C m)
val.add("s194-ex-eR-cm", sig(eR_cm, 4))
delta_hf = num(sig(mu_cm / (eR_cm * 10), 3))                 # 0.415
assert sig(delta_hf, 3) == sig(MU["hf"] / ER["hf"], 3)
val.add("s194-ex-delta", sig(delta_hf, 3))
cF2 = (1 + delta_hf) / 2
cH2 = (1 - delta_hf) / 2
val.add("s194-ex-cF2", fx(cF2, 4))                          # 0.7075 (exact from delta)
val.add("s194-ex-cH2", fx(cH2, 4))                          # 0.2925
val.add("s194-ex-nF", fx(1 + delta_hf, 3))                   # 1.415 electrons on F
val.add("s194-ex-nH", fx(1 - delta_hf, 3))                   # 0.585 on H
val.add("s194-ex-cF", fx(math.sqrt(cF2), 3))                 # 0.841
val.add("s194-ex-cH", fx(math.sqrt(cH2), 3))                 # 0.541
# Your turn, HCl
delta_hcl = num(sig(MU["hcl"] / ER["hcl"], 3))               # 0.178
val.add("s194-yt-delta", sig(delta_hcl, 3))
val.add("s194-yt-cCl2", fx((1 + delta_hcl) / 2, 3))          # 0.589

# ---------------------------------------------------------------------------------------------
# The two-orbital model tested: beta fitted to HF, HCl predicted
# ---------------------------------------------------------------------------------------------
da_hf, da_hcl = num(fx(DCHI["hf"], 3)), num(fx(DCHI["hcl"], 3))
beta = num(sig(da_hf / 2 * math.sqrt(1 / delta_hf ** 2 - 1), 3))      # |beta| = 3.55 eV
val.add("s194-beta", sig(beta, 3))
root_hcl = num(sig(math.sqrt(da_hcl ** 2 + 4 * beta ** 2), 3))
val.add("s194-mod-root", sig(root_hcl, 3))                  # (da^2 + 4 beta^2)^(1/2) for HCl
d_mod = num(sig(da_hcl / root_hcl, 3))                      # 0.155
assert sig(d_mod, 3) == sig(da_hcl / math.sqrt(da_hcl ** 2 + 4 * beta ** 2), 3)
val.add("s194-mod-delta", sig(d_mod, 3))
mu_mod = num(sig(d_mod * ER["hcl"], 3))                      # 0.949 D
val.add("s194-mod-mu", sig(mu_mod, 3))
low = 100 * (1 - mu_mod / MU["hcl"])
assert 10 < low < 15
val.add("s194-mod-low", f"{round(low):d}")                  # 13 percent low
# the bonding level of HF in this model lies below fluorine's level by beta^2-ish:
# E_b = alpha_B - (sqrt(da^2+4b^2) - da)/2
root_hf = math.sqrt(da_hf ** 2 + 4 * beta ** 2)
val.add("s194-mod-hf-below", sig((root_hf - da_hf) / 2, 3))

# ---------------------------------------------------------------------------------------------
# From shared to transferred: the NaCl ion pair
# ---------------------------------------------------------------------------------------------
cost_na = num(fx(I["Na"] - EA["Cl"], 3))                    # 1.526 eV
val.add("s194-na-cost", fx(cost_na, 3))
Re_nm = R["nacl"] / 1000
coul_na = num(fx(COUL / Re_nm, 3))                          # 6.099 eV
close(fx(coul_na, 3), COUL_full / Re_nm, 3)
val.add("s194-na-coul", fx(coul_na, 3))
val.add("s194-na-Re-nm", fx(Re_nm, 4))                      # 0.2361
net_na = num(fx(coul_na - cost_na, 3))                      # 4.573 eV below the atoms
val.add("s194-na-net", fx(net_na, 3))
D0_nacl_kj = num(fx(D0["NaCl"], 0))                         # +-2.1 kJ/mol: print 407
D0_nacl_ev = num(fx(D0_nacl_kj / EVK, 2))                   # 4.22 eV
val.add("s194-D0-NaCl", fx(D0_nacl_kj, 0))
val.add("s194-D0ev-NaCl", fx(D0_nacl_ev, 2))
val.add("s194-na-over", f"{round(100 * (net_na / D0_nacl_ev - 1)):d}")   # 8 percent
Rc_na = num(sig(COUL / cost_na * 1000, 3))                   # 944 pm
val.add("s194-na-Rc", sig(Rc_na, 3))
val.add("s194-na-Rc-ratio", fx(Rc_na / R["nacl"], 1))         # 4.0

# ---------------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------------
# P: LiH and NaH predicted from Table 1 (no stored dipole)
# (s194-dchi-lih, s194-dchi-nah above)

val.add("s194-p-hyd-diff", fx(DCHI["nah"] - DCHI["lih"], 3))   # 0.161 eV

# P: HBr partial charge and coefficient
d_hbr = num(sig(MU["hbr"] / ER["hbr"], 3))
val.add("s194-p-hbr-delta", sig(d_hbr, 3))                  # 0.122
val.add("s194-p-hbr-cBr2", fx((1 + d_hbr) / 2, 3))          # 0.561
val.add("s194-p-hbr-cH2", fx((1 - d_hbr) / 2, 3))           # 0.439

# P: KCl in SI units
mu_kcl_cm = num(sig(MU["kcl"] * DEBYE / 1e-30, 4))          # 34.15 (x 1e-30 C m)
val.add("s194-p-kcl-mu-cm", sig(mu_kcl_cm / 10, 4))         # 3.415 (x 1e-29)
R_kcl_m = R["kcl"] / 100                                     # 2.667 (x 1e-10 m)
val.add("s194-p-kcl-R-m", fx(R_kcl_m, 3))
val.add("s194-p-kcl-R-exp", "-10")
val.add("s194-p-kcl-mu-exp", "-29")
eR_kcl_cm = num(sig(1.602 * R_kcl_m, 4))                     # 4.273 (x 1e-29 C m)
val.add("s194-p-kcl-eR-cm", sig(eR_kcl_cm, 4))
d_kcl = num(sig(mu_kcl_cm / 10 / eR_kcl_cm, 3))
assert sig(d_kcl, 3) == sig(MU["kcl"] / ER["kcl"], 3)
val.add("s194-p-kcl-delta", sig(d_kcl, 3))                  # 0.799
val.add("s194-p-kcl-Rratio", fx(R["kcl"] / R["nacl"], 2))   # 1.13
val.add("s194-p-kcl-muratio", fx(MU["kcl"] / MU["nacl"], 2))  # 1.14

# P: normalization with overlap (model parameters set here, not data)
r_norm, S_norm = 2, 0.25
N_norm = 1 + r_norm ** 2 + 2 * r_norm * S_norm               # 6
val.add("s194-p-norm-r", f"{r_norm}")
val.add("s194-p-norm-S", f"{S_norm:.2f}")
val.add("s194-p-norm-r2", f"{r_norm ** 2}")
val.add("s194-p-norm-2rS", f"{2 * r_norm * S_norm:.0f}")
val.add("s194-p-norm-N", f"{N_norm:.0f}")
val.add("s194-p-norm-cA", fx(1 / math.sqrt(N_norm), 3))     # 0.408
val.add("s194-p-norm-cB", fx(r_norm / math.sqrt(N_norm), 3))  # 0.816
val.add("s194-p-norm-cA2", fx(1 / N_norm, 3))               # 0.167
val.add("s194-p-norm-cB2", fx(r_norm ** 2 / N_norm, 3))     # 0.667
val.add("s194-p-norm-x", fx(2 * r_norm * S_norm / N_norm, 3))  # 0.167, the cross term
val.add("s194-p-norm-rS", fx(r_norm * S_norm, 1))           # 0.5
val.add("s194-p-norm-1rS", fx(1 + r_norm * S_norm, 1))      # 1.5
val.add("s194-p-norm-r2rS", fx(r_norm ** 2 + r_norm * S_norm, 1))  # 4.5
val.add("s194-p-norm-qA", fx((1 + r_norm * S_norm) / N_norm, 3))  # 0.250
val.add("s194-p-norm-qB", fx((r_norm ** 2 + r_norm * S_norm) / N_norm, 3))  # 0.750
val.add("s194-p-norm-fB", fx(r_norm ** 2 / (1 + r_norm ** 2), 3))  # 0.800 without overlap
val.add("s194-p-norm-1r2", f"{1 + r_norm ** 2}")             # 5
val.add("s194-p-norm-shift", fx(r_norm ** 2 / (1 + r_norm ** 2)
                                - (r_norm ** 2 + r_norm * S_norm) / N_norm, 3))  # 0.050

# P: Li+ + F- against Li + F at the bond length
cost_li = num(fx(I["Li"] - EA["F"], 3))                     # 1.991 eV
coul_li = num(fx(COUL / (R["lif"] / 1000), 3))              # 9.207 eV
net_li = num(fx(coul_li - cost_li, 3))                      # 7.216 eV
D0_lif_kj = num(fx(D0["LiF"], 0))                           # 576 (+-8.4)
D0_lif_ev = num(fx(D0_lif_kj / EVK, 2))                     # 5.97
val.add("s194-p-lif-cost", fx(cost_li, 3))
val.add("s194-p-lif-Re-nm", fx(R["lif"] / 1000, 4))
val.add("s194-p-lif-coul", fx(coul_li, 3))
val.add("s194-p-lif-net", fx(net_li, 3))
val.add("s194-D0-LiF", fx(D0_lif_kj, 0))
val.add("s194-D0ev-LiF", fx(D0_lif_ev, 2))
lif_unc = float(DATA["species"]["LiF"]["dHf_0_g_cccbdb"]["uncertainty"].replace("±", "").strip())
val.add("s194-D0-LiF-unc", fx(lif_unc, 1))                  # 8.4 kJ/mol (formation enthalpy)
val.add("s194-p-lif-over", f"{round(100 * (net_li / D0_lif_ev - 1)):d}")   # 21 percent

# ---------------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------------
# C: the coefficient formula checked on HF with the fitted beta
root_hf_p = num(sig(math.sqrt(da_hf ** 2 + 4 * beta ** 2), 3))   # 7.80 eV
val.add("s194-c-root-hf", fx(root_hf_p, 2))
check_cF2 = 0.5 * (1 + da_hf / root_hf_p)
val.add("s194-c-check-cF2", fx(check_cF2, 3))               # 0.707 (vs 0.7075)
# C: beta fitted to HCl instead, HF predicted
beta2 = num(sig(da_hcl / 2 * math.sqrt(1 / delta_hcl ** 2 - 1), 3))      # 3.08 eV
val.add("s194-c-beta2", sig(beta2, 3))
root2 = num(sig(math.sqrt(da_hf ** 2 + 4 * beta2 ** 2), 3))
val.add("s194-c-root2", sig(root2, 3))
d2 = num(sig(da_hf / root2, 3))
val.add("s194-c-delta2", sig(d2, 3))                        # 0.465
mu2 = num(sig(d2 * ER["hf"], 3))
val.add("s194-c-mu2", sig(mu2, 3))                          # 2.05 D
val.add("s194-c-high2", f"{round(100 * (mu2 / MU['hf'] - 1)):d}")   # 12 percent high
val.add("s194-c-inv-hf", fx(1 / delta_hf ** 2, 2))          # 1/delta^2 for HF
val.add("s194-c-inv-hcl", fx(1 / delta_hcl ** 2, 1))
val.add("s194-c-betaratio", f"{round(100 * (1 - beta2 / beta)):d}")  # beta 13 percent smaller
# C: crossing distances of LiF and KCl
Rc_li = num(sig(COUL / cost_li * 1000, 3))                   # 723 pm
cost_k = num(fx(I["K"] - EA["Cl"], 3))                      # 0.728 eV
Rc_k = num(sig(COUL / cost_k * 1000, 3))                     # 1980 pm
val.add("s194-c-Rc-lif", sig(Rc_li, 3))
val.add("s194-c-Rc-lif-ratio", fx(Rc_li / R["lif"], 1))
val.add("s194-c-k-cost", fx(cost_k, 3))
val.add("s194-c-Rc-kcl", sig(Rc_k / 1000, 3))               # in nm: 1.98
val.add("s194-c-Rc-kcl-ratio", fx(Rc_k / R["kcl"], 1))

# ---------------------------------------------------------------------------------------------
# Figure 1: measured dipoles against the ionic limit eR
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
ORDER = ["lif", "kcl", "nacl", "hf", "hcl", "hbr", "hi", "co"]   # by percent, largest on top
fig, ax = plt.subplots(figsize=(3.25, 2.75))
for i, k in enumerate(ORDER):
    y = len(ORDER) - 1 - i
    ax.barh(y, ER[k], height=0.72, color=GOLDB, edgecolor=BLUE, linewidth=0.9, ls=(0, (3, 1.5)),
            zorder=2)
    ax.barh(y, MU[k], height=0.42, color=GARNET, edgecolor=GARNET, linewidth=0.6, zorder=3)
    lab = f"{sig(PCT[k], 3)}%"
    if k == "co":
        lab += ", negative end on C"
    ax.text(ER[k] + 0.25, y, lab, va="center", ha="left", fontsize=7.5, color=SLATE)
ax.set_yticks(range(len(ORDER)))
ax.set_yticklabels([MOL[k][0] for k in reversed(ORDER)])
ax.tick_params(axis="y", length=0)
ax.set_xlim(0, 16.5)
ax.set_xticks([0, 4, 8, 12, 16])
ax.set_ylim(-0.7, len(ORDER) - 0.3)
ax.set_xlabel("Dipole moment, $\\mu$/D")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
# key in the empty space right of the HF and HCl rows
kx, ky = 10.6, 4.0
ax.barh(ky, 1.1, left=kx, height=0.42, color=GARNET, edgecolor=GARNET, linewidth=0.6)
ax.text(kx + 1.4, ky, "measured $\\mu$", va="center", ha="left", fontsize=7.5)
ax.barh(ky - 1.0, 1.1, left=kx, height=0.62, color=GOLDB, edgecolor=BLUE, linewidth=0.9,
        ls=(0, (3, 1.5)))
ax.text(kx + 1.4, ky - 1.0, "ionic limit $eR$", va="center", ha="left", fontsize=7.5)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_04_ionic." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch19_04_ionic.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molecule", "Bond length R/pm", "Measured dipole moment/D", "Ionic limit eR/D",
                "Percent ionic character"])
    for k in ORDER:
        w.writerow([MOL[k][0], fx(R[k], 1), f"{MU[k]:.3f}", sig(ER[k], 4), sig(PCT[k], 3)])

val.add("s194-fig-alt",
        "Bar chart of measured dipole moments against the ionic limit eR for eight diatomic "
        f"molecules, from {fx(100 * MU['co'] / ER['co'], 0)} percent of the limit for CO to "
        f"{fx(100 * MU['lif'] / ER['lif'], 0)} percent for LiF.")
val.add("s194-fig-long", (
    "Horizontal bars for eight diatomic molecules, sorted from top to bottom by the measured dipole "
    "moment as a percentage of the ionic limit. The horizontal axis is the dipole moment in debye, "
    "from 0 to 16. For each molecule a wide dashed-outline bar shows the ionic limit eR, the dipole of "
    "charges plus e and minus e at the measured bond length, and a narrow solid bar inside it shows the "
    "measured dipole moment, with the percentage written at the right. "
    f"LiF: {MU['lif']:.3f} D of {sig(ER['lif'], 4)} D, {sig(PCT['lif'], 3)} percent. "
    f"KCl: {MU['kcl']:.3f} D of {sig(ER['kcl'], 4)} D, {sig(PCT['kcl'], 3)} percent. "
    f"NaCl: {MU['nacl']:.3f} D of {sig(ER['nacl'], 4)} D, {sig(PCT['nacl'], 3)} percent. "
    f"HF: {MU['hf']:.3f} D of {sig(ER['hf'], 4)} D, {sig(PCT['hf'], 3)} percent. "
    f"HCl: {MU['hcl']:.3f} D of {sig(ER['hcl'], 4)} D, {sig(PCT['hcl'], 3)} percent. "
    f"HBr: {MU['hbr']:.3f} D of {sig(ER['hbr'], 4)} D, {sig(PCT['hbr'], 3)} percent. "
    f"HI: {MU['hi']:.3f} D of {sig(ER['hi'], 4)} D, {sig(PCT['hi'], 3)} percent. "
    f"CO: {MU['co']:.3f} D of {sig(ER['co'], 4)} D, {sig(PCT['co'], 3)} percent, with its negative end on "
    "carbon. The three alkali halides lie near four fifths of the ionic limit, the hydrogen halides "
    "fall from HF to HI, and CO lies lowest."))

val.write()
if __name__ == "__main__":
    for k, t in val.items:
        if "fig-long" not in k:
            print(k, t)
