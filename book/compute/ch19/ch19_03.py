"""Section 19.3 Bond order and magnetism in diatomic molecules: every number, Table 19.x, the
photoelectron figure, practice items, challenges and solutions.

Writes compute/out/ch19_03.tex (\\opchemsetval lines) and figures/ch19_03_pes.{pdf,svg,csv}.
Figure 1 (the two orbital diagrams) is a TikZ schematic without numbers
(figures/src/ch19_03_mo.tex).

Registry values used (registry/data.json):
  species.{H2,B2,C2,N2,O2,F2}.diatomic_constants_X_huber_herzberg  r_e, omega_e, omega_e x_e
  species.C2...a_state                                        T_e of the low triplet of C2
  species.O2.electronic_states_huber_herzberg                 T_e of the two singlet states
  species.{N2+,O2+}.diatomic_constants_states_huber_herzberg  ion states (T_e, omega_e, r_e)
  species.{H,B,C,N,O,F,B2,C2}.dHf_0_g_cccbdb                  0 K formation enthalpies
  species.O.dHf_298_g                                          3.2's O=O comparison
  species.{N2,O2}.ionization_energy_cccbdb                    I(N2), I(O2)
  atomic_data.ionization_energies_asd                          I(N), I(O)
  constants h, c, e, N_A, k_B; standards.T_conventional

Decisions on the registry numbers check (work/ch19/flags_registry.json):
  N1  The O2+ X row stores no numeric T_e (only "197.3 [26]", the upper spin-orbit component).
      We take T_e = 0 for the X state, the lower component from which the a, A and b term values
      and I(O2) = 12.070 eV are measured, and print nothing about the splitting.
  N2  I + T_e is a minimum-to-minimum energy, not an ionization energy from v = 0 to v = 0.
      The energy needed to reach each ion state from the neutral's v = 0 is
          I(state) = I(ground ion state) + [T_e(state) + G_state(0) - G_X+(0)] hc/e,
      where X+ is the ion's ground state (I(M2) already runs from the neutral's v = 0 to the
      ion's v = 0) and G(0) = omega_e/2 - omega_e x_e/4 (the zero-point term of the
      anharmonic oscillator, higher terms neglected). Checked against the checker's values
      (asserts below). For N2+ A and B this reproduces the WebBook's nu_00 to 0.1 cm-1. For O2+ A
      it gives 17.050 eV, the consistent value. The registry check's 17.038 eV adds the WebBook's
      printed A-X nu_00 (40068.1 cm-1) to I(O2), but that nu_00 is referred to the center of the
      X doublet, 197.3/2 = 98.65 cm-1 above its lower component (T_e + G_A(0) - G_X(0) - nu_00 =
      98.61 cm-1), while I(O2) = 12.070 eV and the stored T_e values are referred to the lower
      component; mixing the two reference points lands 98.6 cm-1 (0.012 eV) low (editor,
      2026-11-15, science flag S11). The text quotes the O2 states from 1pi_u as "near 16 and
      17 eV" (both are spin-orbit multiplets; the message needs no more digits); the CSV of
      Figure 2 lists 0.01 eV values.
  N3-N10 do not touch this section (N6 concerns history entries this section does not use).

Precision rules (stated once, applied everywhere):
  * R_e in pm to 0.1 pm (registry in angstrom x 100).
  * D_0 = sum dHf_0(atoms) - dHf_0(molecule), printed in kJ/mol to 0.1 (spec/formatting.md 7) and
    in eV to 0.001, computed from the printed kJ/mol value. Exception (packet): where the
    combined uncertainty u of D_0 is 10 kJ/mol or more (B2, C2), D_0 is rounded to the decade of
    the leading digit of u, in kJ/mol (10 kJ/mol) and in eV (0.1 eV). u combines the molecule's
    uncertainty with twice the atom's (the two atoms are the same species, so their errors add)
    in quadrature.
  * Ionization energies to 0.001 eV as stored; the ion cycle is done with the printed values.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, STEEL, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

h, c, e, NA, kB = const("h"), const("c"), const("e"), const("N_A"), const("k_B")
EV_KJ = e * NA / 1000            # kJ/mol per eV per molecule
CM_EV = h * c * 100 / e          # eV per cm-1
T_STD = DATA["standards"]["T_conventional"]["value"]


def fx(x, nd):
    """x rounded half-up to nd decimals, as a string."""
    q = Decimal(1).scaleb(-nd)
    return f"{Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP):f}"


def fl(s):
    return float(s)


val = Values("ch19_03")

# ---------------------------------------------------------------------------------------
# Orbital filling: the two orderings, bond order and unpaired electrons
# ---------------------------------------------------------------------------------------
# (label, degeneracy, bonding?) from the bottom up; valence orbitals only (1sigma_g, 1sigma_u cancel)
MIXED = [("2sg", 1, True), ("2su", 1, False), ("1pu", 2, True), ("3sg", 1, True),
         ("1pg", 2, False), ("3su", 1, False)]
UNMIXED = [("2sg", 1, True), ("2su", 1, False), ("3sg", 1, True), ("1pu", 2, True),
           ("1pg", 2, False), ("3su", 1, False)]


def fill(n, order):
    """Fill n electrons by the building-up principle and Hund's first rule.
    Returns (occupations dict, bond order, unpaired electrons)."""
    occ, left = {}, n
    nb = na = unp = 0
    for lab, g, bond in order:
        k = min(left, 2 * g)
        occ[lab] = k
        left -= k
        if bond:
            nb += k
        else:
            na += k
        # Hund: k electrons in g degenerate orbitals, singly first with parallel spins
        unp += k if k <= g else 2 * g - k
    assert left == 0
    return occ, (nb - na) / 2, unp


def bo_str(x):
    return f"{x:.0f}" if x == int(x) else f"{x:.1f}"


VALENCE = {"B2": 6, "C2": 8, "N2": 10, "O2": 12, "F2": 14}
ORDER_OF = {"B2": MIXED, "C2": MIXED, "N2": MIXED, "O2": UNMIXED, "F2": UNMIXED}
H2_LADDER = [("1sg", 1, True), ("1su", 1, False)]     # H2: two 1s electrons
N_H2 = 2
_, bo_h2, unp_h2 = fill(N_H2, H2_LADDER)
BO, UNP = {"H2": bo_h2}, {"H2": unp_h2}
assert (bo_h2, unp_h2) == (1, 0)
WORD = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
for m, n in VALENCE.items():
    occ, b, u = fill(n, ORDER_OF[m])
    BO[m], UNP[m] = b, u
assert [BO[m] for m in ("B2", "C2", "N2", "O2", "F2")] == [1, 2, 3, 2, 1]
assert [UNP[m] for m in ("B2", "C2", "N2", "O2", "F2")] == [2, 0, 0, 2, 0]
# the other ordering for B2 and C2 (practice item): B2 diamagnetic, C2 triplet
_, b2u_bo, b2u_unp = fill(6, UNMIXED)
_, c2u_bo, c2u_unp = fill(8, UNMIXED)
assert (b2u_bo, b2u_unp, c2u_bo, c2u_unp) == (1, 0, 2, 2)
# Ne2: 16 valence electrons, every orbital full
_, ne2_bo, _ = fill(16, UNMIXED)
assert ne2_bo == 0
# ions
_, bo_n2p, unp_n2p = fill(9, MIXED)       # 3sigma_g electron removed
_, bo_o2p, unp_o2p = fill(11, UNMIXED)    # 1pi_g electron removed
assert (bo_n2p, bo_o2p) == (2.5, 2.5)
# oxygen anions and F2+ (practice items): superoxide, peroxide
_, bo_o2m, unp_o2m = fill(13, UNMIXED)
_, bo_o22m, unp_o22m = fill(14, UNMIXED)
_, bo_f2p, unp_f2p = fill(13, UNMIXED)
assert (bo_o2m, unp_o2m, bo_o22m, unp_o22m, bo_f2p, unp_f2p) == (1.5, 1, 1, 0, 1.5, 1)

for m in ("H2", "B2", "C2", "N2", "O2", "F2"):
    k = m.lower()
    val.add(f"s193-bo-{k}", bo_str(BO[m]))
    val.add(f"s193-unp-{k}", f"{UNP[m]}")
val.add("s193-ve-h2", f"{N_H2}")
for m, n in VALENCE.items():
    val.add(f"s193-ve-{m.lower()}", f"{n}")
val.add("s193-bo-n2p", bo_str(bo_n2p))
val.add("s193-bo-o2p", bo_str(bo_o2p))
val.add("s193-bo-o2m", bo_str(bo_o2m))
val.add("s193-bo-o22m", bo_str(bo_o22m))
val.add("s193-bo-f2p", bo_str(bo_f2p))
val.add("s193-unp-o2m", f"{unp_o2m}")
val.add("s193-unp-o22m", f"{unp_o22m}")
val.add("s193-unp-f2p", f"{unp_f2p}")
val.add("s193-bo-b2-unmixed", bo_str(b2u_bo))
val.add("s193-bo-c2-unmixed", bo_str(c2u_bo))
val.add("s193-bo-ne2", WORD[int(ne2_bo)])                # prose: "a bond order of zero"
val.add("s193-unp-o2p", f"{unp_o2p}")
val.add("s193-unp-n2p", f"{unp_n2p}")


def counts(n, order):
    """electrons in bonding and in antibonding valence orbitals"""
    occ, _, _ = fill(n, order)
    nb = sum(occ[lab] for lab, g, bond in order if bond)
    return nb, n - nb


for m, n in VALENCE.items():
    nb, na = counts(n, ORDER_OF[m])
    val.add(f"s193-nb-{m.lower()}", f"{nb}")
    val.add(f"s193-na-{m.lower()}", f"{na}")
for key, n in (("o2m", 13), ("o22m", 14), ("f2p", 13)):
    nb, na = counts(n, UNMIXED)
    val.add(f"s193-nb-{key}", f"{nb}")
    val.add(f"s193-na-{key}", f"{na}")
nb, na = counts(8, UNMIXED)
val.add("s193-nb-c2-unmixed", f"{nb}")
val.add("s193-na-c2-unmixed", f"{na}")
val.add("s193-unp-c2-unmixed", f"{c2u_unp}")
val.add("s193-unp-b2-unmixed", f"{b2u_unp}")
# counts in prose as words (style_guide.md 7: one to nine spelled out)
val.add("s193-unp-o2m-w", WORD[unp_o2m])
val.add("s193-unp-c2-w", WORD[UNP["C2"]])
val.add("s193-unp-c2-unmixed-w", WORD[c2u_unp])

# ---------------------------------------------------------------------------------------
# Bond lengths (pm) and D_0 from the 0 K formation enthalpies
# ---------------------------------------------------------------------------------------
DC = {m: species(m, "diatomic_constants_X_huber_herzberg") for m in ("H2", "B2", "C2", "N2", "O2", "F2")}
RE = {m: fx(100 * DC[m]["r_e"], 1) for m in DC}
for m in DC:
    if m != "H2":
        val.add(f"s193-re-{m.lower()}", RE[m])
assert RE["F2"] == "141.2"          # agrees with 18.3's F2 bond length (packet)
# H2 printed as 15.3 and 19.1 print it (74.14 pm; numbers flag N3, editor 2026-11-15)
val.add("s193-re-h2", fx(100 * DC["H2"]["r_e"], 2))


def unc(s):
    """numeric uncertainty of a CCCBDB entry (0 when printed as 0.00 or absent)"""
    u = DATA["species"][s]["dHf_0_g_cccbdb"].get("uncertainty", "")
    try:
        return float(str(u).replace("±", "").strip())
    except ValueError:
        return 0.0


ATOM = {"H2": "H", "B2": "B", "C2": "C", "N2": "N", "O2": "O", "F2": "F"}
REFSTATE = {"H2", "N2", "O2", "F2"}      # elements in their reference states: dHf_0 = 0
D0 = {}        # kJ/mol, unrounded
D0U = {}       # combined uncertainty, kJ/mol
D0K, D0E = {}, {}  # printed strings
for m, a in ATOM.items():
    hf_atom = species(a, "dHf_0_g_cccbdb")
    hf_mol = 0.0 if m in REFSTATE else species(m, "dHf_0_g_cccbdb")
    D0[m] = 2 * hf_atom - hf_mol
    u_mol = 0.0 if m in REFSTATE else unc(m)
    D0U[m] = math.hypot(2 * unc(a), u_mol)
    if D0U[m] >= 10:                       # round to the decade of u: 10 kJ/mol, 0.1 eV
        D0K[m] = f"{int(Decimal(repr(D0[m])).quantize(Decimal('1E1'), rounding=ROUND_HALF_UP))}"
        D0E[m] = fx(fl(D0K[m]) / EV_KJ, 1)
    else:
        D0K[m] = fx(D0[m], 1)
        D0E[m] = fx(fl(D0K[m]) / EV_KJ, 3)
    val.add(f"s193-d0-{m.lower()}", D0K[m])
    val.add(f"s193-d0ev-{m.lower()}", D0E[m])
assert D0K == {"H2": "432.1", "B2": "290", "C2": "600", "N2": "941.6", "O2": "493.7", "F2": "154.5"}, D0K
assert D0E["N2"] == "9.759" and D0E["O2"] == "5.117" and D0E["B2"] == "3.0" and D0E["C2"] == "6.2"
val.add("s193-eVkJ", fx(EV_KJ, 3))                       # 96.485 kJ/mol per eV
val.add("s193-d0-round", "10")                           # rounding step for B2 and C2 (rule above)
val.add("s193-zeroK", "0")                               # D_0 refers to T = 0 K
val.add("s193-d0u-b2", f"{D0U['B2']:.0f}")
val.add("s193-d0u-c2", f"{D0U['C2']:.0f}")
# B2 and F2: same bond order, D_0 ratio
val.add("s193-b2f2-ratio", sig(fl(D0K["B2"]) / fl(D0K["F2"]), 2))
# D_0 per unit bond order (challenge): the quotient keeps the precision of the table entry,
# 0.1 kJ/mol, or 10 kJ/mol for B2 and C2 (numbers flag N1, editor 2026-11-15)
for m in ("B2", "C2", "N2", "O2", "F2"):
    q = fl(D0K[m]) / BO[m]
    if D0U[m] >= 10:
        val.add(f"s193-d0pb-{m.lower()}",
                f"{int(Decimal(repr(q)).quantize(Decimal('1E1'), rounding=ROUND_HALF_UP))}")
    else:
        val.add(f"s193-d0pb-{m.lower()}", fx(q, 1))
# 3.2's O=O dissociation enthalpy at 298.15 K, 2 dHf_298(O): difference from D_0
dOO298 = 2 * species("O", "dHf_298_g")
val.add("s193-oo-298diff", fx(fl(fx(dOO298, 1)) - fl(D0K["O2"]), 1))

# ---------------------------------------------------------------------------------------
# The ions: cycle, bond lengths (lead, worked example, Your turn)
# ---------------------------------------------------------------------------------------
I_N2 = species("N2", "ionization_energy_cccbdb")
I_O2 = species("O2", "ionization_energy_cccbdb")
ASD = {r["spectrum"]: r["IE"] for r in DATA["atomic_data"]["ionization_energies_asd"]["value"]}
I_N, I_O = ASD["N I"], ASD["O I"]
pI = {"N2": fx(I_N2, 3), "O2": fx(I_O2, 3), "N": fx(I_N, 3), "O": fx(I_O, 3)}
for k, v in pI.items():
    val.add(f"s193-I-{k.lower()}", v)
# Eq. (cycle) with the printed values
d0_n2p = fl(D0E["N2"]) + fl(pI["N"]) - fl(pI["N2"])
d0_o2p = fl(D0E["O2"]) + fl(pI["O"]) - fl(pI["O2"])
val.add("s193-d0ev-n2p", fx(d0_n2p, 3))
val.add("s193-d0ev-o2p", fx(d0_o2p, 3))
assert abs(d0_n2p - 8.713) < 0.0015 and abs(d0_o2p - 6.665) < 0.0015   # registry derive
val.add("s193-n2-sumI", fx(fl(D0E["N2"]) + fl(pI["N"]), 3))
val.add("s193-o2-sumI", fx(fl(D0E["O2"]) + fl(pI["O"]), 3))
val.add("s193-dd0-n2", fx(abs(fl(fx(d0_n2p, 3)) - fl(D0E["N2"])), 3))
val.add("s193-dd0-o2", fx(abs(fl(fx(d0_o2p, 3)) - fl(D0E["O2"])), 3))
val.add("s193-d0-n2p-kj", fx(fl(fx(d0_n2p, 3)) * EV_KJ, 1))
val.add("s193-d0-o2p-kj", fx(fl(fx(d0_o2p, 3)) * EV_KJ, 1))
N2P = {r["state"].split()[0]: r for r in species("N2+", "diatomic_constants_states_huber_herzberg")}
O2P = {r["state"].split()[0]: r for r in species("O2+", "diatomic_constants_states_huber_herzberg")}
O2P["X"] = dict(O2P["X"], T_e=0.0)  # flag N1: the lower spin-orbit component is the zero
for k, r in (("n2p", N2P["X"]), ("o2p", O2P["X"]), ("n2p-A", N2P["A"]), ("n2p-B", N2P["B"])):
    val.add(f"s193-re-{k}", fx(100 * r["r_e"], 1))
val.add("s193-dre-n2", fx(fl(fx(100 * N2P["X"]["r_e"], 1)) - fl(RE["N2"]), 1))
val.add("s193-dre-o2", fx(fl(RE["O2"]) - fl(fx(100 * O2P["X"]["r_e"], 1)), 1))
val.add("s193-dre-n2-A", fx(fl(fx(100 * N2P["A"]["r_e"], 1)) - fl(RE["N2"]), 1))
val.add("s193-dre-n2-B", fx(fl(RE["N2"]) - fl(fx(100 * N2P["B"]["r_e"], 1)), 1))
# vibrational wavenumbers (practice item; 15.3's keys for the neutrals)
val.add("s193-we-n2", fx(DC["N2"]["omega_e"], 2))
val.add("s193-we-n2p", fx(N2P["X"]["omega_e"], 1))
val.add("s193-we-o2", fx(DC["O2"]["omega_e"], 3))
val.add("s193-we-o2p", fx(O2P["X"]["omega_e"], 2))
assert N2P["X"]["omega_e"] < DC["N2"]["omega_e"] and O2P["X"]["omega_e"] > DC["O2"]["omega_e"]

# ---------------------------------------------------------------------------------------
# Spin states: C2's low triplet, O2's singlets
# ---------------------------------------------------------------------------------------
c2a = DC["C2"] if "a_state" in DC["C2"] else None
C2_TA = DATA["species"]["C2"]["diatomic_constants_X_huber_herzberg"]["a_state"]["T_e"]
kT_eV = kB * T_STD / e
val.add("s193-c2-Ta", fx(C2_TA, 2))
val.add("s193-c2-Ta-ev", sig(C2_TA * CM_EV, 3))
val.add("s193-kT-ev", sig(kT_eV, 3))
val.add("s193-c2-ratio", sig(fl(sig(C2_TA * CM_EV, 3)) / fl(sig(kT_eV, 3)), 2))
val.add("s193-Tstd", f"{T_STD:.2f}")
val.add("s193-Troom", sig(T_STD, 3))                    # room temperature, 298 K (D24)
O2S = {r["state"].split()[0]: r["T_e"] for r in species("O2", "electronic_states_huber_herzberg")}
val.add("s193-o2-a-cm", fx(O2S["a"], 1))
val.add("s193-o2-b-cm", fx(O2S["b"], 1))
val.add("s193-o2-a-ev", sig(O2S["a"] * CM_EV, 3))
val.add("s193-o2-b-ev", sig(O2S["b"] * CM_EV, 3))
# practice: O2's lowest singlet in eV, kJ/mol and the photon wavelength (estimate from T_e),
# each step from the printed values: hc/e = 1.2398e-4 eV cm, hc/e = 1239.8 eV nm, 96.485 kJ/mol per eV
CMF = fl(sig(CM_EV, 5))                                  # hc/e = 1.2398e-4 eV cm, printed
val.add("s193-cmev-m", sig(CM_EV * 1e4, 5))
val.add("s193-cmev-e", "-4")
HCNM = sig(h * c / e * 1e9, 5)                           # 1239.8 eV nm
val.add("s193-hc-evnm", HCNM)
a_ev4 = sig(O2S["a"] * CMF, 4)
val.add("s193-p-a-ev", a_ev4)
val.add("s193-p-a-kj", sig(fl(a_ev4) * fl(fx(EV_KJ, 3)), 4))
lam_nm = fl(HCNM) / fl(a_ev4)
val.add("s193-p-a-nm", sig(lam_nm, 4))
assert abs(1e7 / O2S["a"] - lam_nm) < 0.5
# practice: D_0 of B2 from the 0 K formation enthalpies, and why the table rounds it
# (the uncertainty propagation and the F2 part were dropped: pedagogy flags P5, P6)
val.add("s193-hf-B", fx(species("B", "dHf_0_g_cccbdb"), 2))
val.add("s193-hf-B2", fx(species("B2", "dHf_0_g_cccbdb"), 2))
val.add("s193-hf-B2-u", fx(unc("B2"), 0))
val.add("s193-p-b2-2B", fx(2 * species("B", "dHf_0_g_cccbdb"), 2))
val.add("s193-p-b2-raw", fx(D0["B2"], 2))
assert fx(math.hypot(2 * unc("B"), unc("B2")), 0) == f"{D0U['B2']:.0f}"
assert unc("B2") >= 10          # the molecule's uncertainty alone makes the tens digit uncertain

# ---------------------------------------------------------------------------------------
# Ion states: energy needed to reach each state from the neutral's v = 0 (flag N2)
# ---------------------------------------------------------------------------------------


def G0(r):
    """zero-point vibrational term, omega_e/2 - omega_e x_e/4 (cm-1)"""
    return r["omega_e"] / 2 - r["omega_e_x_e"] / 4


def ion_ladder(ions, I0):
    X = ions["X"]
    out = {}
    for k, r in ions.items():
        t0 = r["T_e"] + G0(r) - G0(X)          # v = 0 of the state above v = 0 of the ion's X state
        out[k] = (t0, I0 + t0 * CM_EV)
    return out


LN = ion_ladder(N2P, I_N2)
LO = ion_ladder(O2P, I_O2)
assert abs(LN["A"][0] - 9015.57) < 0.2 and abs(LN["B"][0] - 25566.04) < 0.2     # WebBook nu_00
assert abs(LN["A"][1] - 16.699) < 0.0006 and abs(LN["B"][1] - 18.751) < 0.0006  # checker N2
assert abs(LO["a"][1] - 16.10) < 0.01 and abs(LO["b"][1] - 18.17) < 0.01         # checker N2
# the registry check's 17.038 eV is 0.012 eV low (nu_00 from the center of the X doublet; docstring)
assert abs(LO["A"][1] - 17.050) < 0.0006 and abs(LO["A"][1] - 17.038 - 98.65 * CM_EV) < 0.0006
# Chapter editor 2026-11-15 (flag C07, interim book rule): the measured ionization energies to the
# ground states of the ions, I(N2) and I(O2), print at 0.001 eV as the registry gives them, the same
# value in text, figure data and practice; the excited ion states, derived with approximate
# zero-point terms (and I(N2) is +-0.008 eV), print at 0.01 eV in text, long description and CSV alike.
PN = {k: fx(v[1], 2) for k, v in LN.items()}
PN["X"] = pI["N2"]                                     # 15.581, the measured value itself
PO = {k: fx(v[1], 2) for k, v in LO.items()}
PO["X"] = pI["O2"]                                     # 12.070
assert abs(LN["X"][1] - I_N2) < 1e-12 and abs(LO["X"][1] - I_O2) < 1e-12
val.add("s193-pes-n2-3sg", PN["X"])
val.add("s193-pes-n2-1pu", PN["A"])
val.add("s193-pes-n2-2su", PN["B"])
val.add("s193-pes-o2-1pg", PO["X"])
val.add("s193-pes-o2-1pu-lo", PO["a"])
val.add("s193-pes-o2-1pu-hi", PO["A"])
val.add("s193-pes-o2-3sg", PO["b"])
val.add("s193-pes-n2-gap", fx(fl(PN["A"]) - fl(PN["X"]), 2))
val.add("s193-n2o2-dI", fx(fl(pI["N2"]) - fl(pI["O2"]), 3))
# practice: photoelectron energy balance E_k = h nu - I with the helium 1s2p singlet -> 1s2 line
# (species.He.energy_levels_asd; photon energy = the level above the ground level), printed to
# 0.01 eV like the N2 ladder; kinetic energies from the printed values
HE = [r for r in species("He", "energy_levels_asd")
      if r["conf"] == "1s.2p" and r["term"] == "1P*" and r["J"] == "1"]
assert len(HE) == 1
he_ev = fx(HE[0]["level"] * CM_EV, 2)
assert he_ev == "21.22"
val.add("s193-he-ev", he_ev)
for k, s in (("n2-3sg", PN["X"]), ("n2-1pu", PN["A"]), ("n2-2su", PN["B"]),
             ("o2-1pg", PO["X"])):
    val.add(f"s193-ek-{k}", fx(fl(he_ev) - fl(s), 2))
# challenge: N2+ A and B states (term values and zero-point terms, printed inputs)
for k in ("X", "A", "B"):
    r = N2P[k]
    val.add(f"s193-c-{k}-Te", fx(r["T_e"], 2))
    val.add(f"s193-c-{k}-we", f"{r['omega_e']:.2f}".rstrip("0").rstrip(".") if k != "X" else fx(r["omega_e"], 1))
    val.add(f"s193-c-{k}-wexe", f"{r['omega_e_x_e']}")
    val.add(f"s193-c-{k}-G0", fx(G0(r), 1))
val.add("s193-c-A-T0", fx(fl(fx(N2P["A"]["T_e"], 2)) + fl(fx(G0(N2P["A"]), 1)) - fl(fx(G0(N2P["X"]), 1)), 1))
val.add("s193-c-B-T0", fx(fl(fx(N2P["B"]["T_e"], 2)) + fl(fx(G0(N2P["B"]), 1)) - fl(fx(G0(N2P["X"]), 1)), 1))
cA = fl(fx(fl(fx(N2P["A"]["T_e"], 2)) + fl(fx(G0(N2P["A"]), 1)) - fl(fx(G0(N2P["X"]), 1)), 1))
cB = fl(fx(fl(fx(N2P["B"]["T_e"], 2)) + fl(fx(G0(N2P["B"]), 1)) - fl(fx(G0(N2P["X"]), 1)), 1))
val.add("s193-c-A-T0ev", fx(cA * CMF, 3))
val.add("s193-c-B-T0ev", fx(cB * CMF, 3))
cAI = fl(pI["N2"]) + fl(fx(cA * CMF, 3))
cBI = fl(pI["N2"]) + fl(fx(cB * CMF, 3))
val.add("s193-c-A-I3", fx(cAI, 3))
val.add("s193-c-B-I3", fx(cBI, 3))
val.add("s193-c-A-I", fx(cAI, 2))
val.add("s193-c-B-I", fx(cBI, 2))
assert fx(cAI, 2) == PN["A"] and fx(cBI, 2) == PN["B"], (cAI, cBI, PN)
# challenge (b), chapter editor 2026-11-15 (flag C24: part (a) now checks the figure's values, and
# part (b) asks what the text does not print): the same energies from T_e alone, minimum to minimum,
# and the zero-point corrections G0(state) - G0(X) that separate the two, from the printed G0 values
dGA = fl(fx(G0(N2P["A"]), 1)) - fl(fx(G0(N2P["X"]), 1))
dGB = fl(fx(G0(N2P["B"]), 1)) - fl(fx(G0(N2P["X"]), 1))
assert dGA < 0 < dGB and N2P["A"]["omega_e"] < N2P["X"]["omega_e"] < N2P["B"]["omega_e"]
val.add("s193-c-A-dG", fx(abs(dGA), 1))                # A lies lower by this (cm-1)
val.add("s193-c-B-dG", fx(dGB, 1))                     # B lies higher by this (cm-1)
teA = fl(fx(N2P["A"]["T_e"] * CMF, 3))
teB = fl(fx(N2P["B"]["T_e"] * CMF, 3))
val.add("s193-c-A-Teev", fx(teA, 3))
val.add("s193-c-B-Teev", fx(teB, 3))
val.add("s193-c-A-TeI", fx(fl(pI["N2"]) + teA, 2))
val.add("s193-c-B-TeI", fx(fl(pI["N2"]) + teB, 2))
assert fl(fx(fl(pI["N2"]) + teA, 2)) > fl(PN["A"]) and fl(fx(fl(pI["N2"]) + teB, 2)) < fl(PN["B"])

# ---------------------------------------------------------------------------------------
# Figure 2: ion-state energies of N2 and O2 as levels (not a spectrum)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
LEVELS = [  # molecule, x0, x1, energy, label (mathtext), color, label offset (eV), csv orbital,
    #          printed value (the same string as in the text and the long description)
    ("N₂", 0.10, 0.90, LN["X"][1], r"3σ$_\mathrm{g}$", GARNET, 0.0, "3σg", PN["X"]),
    ("N₂", 0.10, 0.90, LN["A"][1], r"1π$_\mathrm{u}$", STEEL, 0.0, "1πu", PN["A"]),
    ("N₂", 0.10, 0.90, LN["B"][1], r"2σ$_\mathrm{u}$", NAVY, 0.0, "2σu", PN["B"]),
    ("O₂", 1.60, 2.40, LO["X"][1], r"1π$_\mathrm{g}$", DGOLD, 0.0, "1πg", PO["X"]),
    ("O₂", 1.60, 2.40, LO["a"][1], r"1π$_\mathrm{u}$", STEEL, -0.08, "1πu (lower of two states)",
     PO["a"]),
    ("O₂", 1.60, 2.40, LO["A"][1], r"1π$_\mathrm{u}$", STEEL, 0.0, "1πu (upper of two states)",
     PO["A"]),
    ("O₂", 1.60, 2.40, LO["b"][1], r"3σ$_\mathrm{g}$", GARNET, 0.08, "3σg (lower of two states)",
     PO["b"]),
]
DASH = {GARNET: "-", STEEL: (0, (5, 2)), DGOLD: (0, (6, 2, 1.5, 2)), NAVY: (0, (1.2, 1.6))}
YMIN, YMAX = 11.5, 19.8
fig, ax = plt.subplots(figsize=(3.25, 2.7))
for mol, x0, x1, E, lab, col, off, _, _ in LEVELS:
    ax.plot([x0, x1], [E, E], color=col, lw=1.6, ls=DASH[col], solid_capstyle="butt")
    ax.text(x1 + 0.06, E + off, lab, va="center", ha="left", color=col, fontsize=8)
ax.text(0.5, YMAX - 0.05, "N$_2$", ha="center", va="bottom", fontsize=9)
ax.text(2.0, YMAX - 0.05, "O$_2$", ha="center", va="bottom", fontsize=9)
ax.set_xlim(-0.05, 2.85)
ax.set_ylim(YMAX, YMIN)       # inverted: the most tightly held electron at the bottom
ax.set_xticks([])
ax.set_ylabel("Ionization energy, $I$/eV")
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_03_pes." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch19_03_pes.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molecule", "Orbital that lost the electron", "Energy to reach the ion state/eV"])
    for mol, x0, x1, E, lab, col, off, orb, printed in LEVELS:
        w.writerow([mol, orb, printed])
val.add("s193-fig-pes-alt", (
    "Level diagram of ionization energies: the easiest electron to remove from N₂ comes from a σ "
    "orbital, and O₂ loses an antibonding π electron far more easily."))
val.add("s193-fig-pes-long", (
    f"Horizontal levels on a vertical axis of ionization energy from {YMIN:g} eV at the top to "
    f"{YMAX:g} eV at the bottom, so that the most tightly held electrons appear lowest. Left, N₂: "
    f"three levels, at {PN['X']} eV (electron removed from 3σg), {PN['A']} eV (from 1πu), and "
    f"{PN['B']} eV (from 2σu). Right, O₂: four levels, at {PO['X']} eV (from 1πg), "
    f"two at {PO['a']} and {PO['A']} eV (both from 1πu), and "
    f"{PO['b']} eV (from 3σg). In N₂ a 3σg electron is easier to remove than a 1πu "
    f"electron; in O₂ it is harder. The first ionization energy of O₂ is "
    f"{fx(fl(pI['N2']) - fl(pI['O2']), 3)} eV lower than that of N₂."))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()
print("D0 kJ:", D0K, "eV:", D0E, "unc:", {k: round(v, 1) for k, v in D0U.items()})
print("RE:", RE)
print("ions: D0(N2+) %.4f D0(O2+) %.4f" % (d0_n2p, d0_o2p))
print("N2 ladder:", {k: (round(v[0], 2), round(v[1], 4)) for k, v in LN.items()})
print("O2 ladder:", {k: (round(v[0], 2), round(v[1], 4)) for k, v in LO.items()})
print("C2 triplet %.4f eV, kT %.5f eV" % (C2_TA * CM_EV, kT_eV))
print("O2 singlets", O2S, "lambda a %.1f nm" % lam_nm)
print("challenge A, B:", cA, cB, cAI, cBI)
print("O=O 298 diff:", 2 * species("O", "dHf_298_g") - D0["O2"])
