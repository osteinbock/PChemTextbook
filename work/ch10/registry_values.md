# Chapter 10 registry values (Sections 10.1–10.5)

Registry agent, 2026-11-13. All values are in the sandbox copy `sandboxes/r10/registry/data.json`
with full source, conditions, `table_source`, `added_by` and `retrieved: 2026-11-13`; this note lists
them in short form. 54 entries were added: 53 in a new top-level group `kinetics` (19 reaction or
process keys, each with a `_name`, plus a group `_about`) and one JANAF table under the new species key
`Br`. A script compared every existing key with a copy taken before the edit: none was changed or
removed. The file was written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF
endings), parses, and loads through `book/compute/registry.py` (executed unchanged with its root
pointed at the sandbox). A trial `registry_json.py merge` into a copy of the current book registry adds
2 top-level items (`species.Br`, `kinetics`) with no conflicts. JSON drops trailing zeros (1.0e-12 is
stored as 1e-12, 0.50 as 0.5); the numbers are the source's exactly. PDF tables were read from the text
layer and, for the Berg et al. supplement, checked against word positions on the page; NNDC and NIST
pages were read from the downloaded HTML.

**Conventions (new).**
- **New group `kinetics`**, keyed by reaction or process (`N2O5_dissociation`, `OH_CH4`, `C14_decay`,
  ...). The top-level `_about` does not mention it (existing values were not touched); `kinetics._about`
  explains the group. The editor may want to add one sentence to the top-level `_about`.
- **Molecule units, as printed.** Gas-phase k are in cm3 molecule-1 s-1 (cm6 molecule-2 s-1 for
  2 NO + O2); convert with N_A: k(L mol-1 s-1) = k N_A/1000.
- **Rate convention (IUPAC Sect. 3.2–3.3, pp. 1467–1468):** for 2A → products, −(1/2) d[A]/dt = k[A]²;
  combinations d[AB]/dt = k[A][B]; dissociations −d[AB]/dt = k[AB]. This is the book's v defined with
  stoichiometric numbers, so t1/2 = 1/(2k[A]0) for 2A → products.
- **Temperature dependences are stored as parameters**: Arrhenius `{"A", "E_over_R", "T_range"}` for
  k = A exp(−E_over_R/T) (a printed exp(+530/T) is stored as E_over_R = −530); falloff limits
  `{"C", "n", "E_over_R", "T_range"}` for C (T/300 K)^n exp(−E_over_R/T); NIST records
  `{"A", "n", "Ea", "T_range"}` for A (T/298 K)^n exp(−Ea/RT), Ea in J mol-1.
- **Falloff (Lindemann–Hinshelwood with Troe broadening)**, IUPAC Sect. 3.3, pp. 1468–1469:
  k = [k0 k∞/(k0 + k∞)] F, log10 F = log10 Fc/(1 + [log10(k0/k∞)/N]²), N = 0.75 − 1.27 log10 Fc,
  k0 = coefficient × [N2], [N2] = p/(k_B T). Written into each falloff entry's `derive`.
- **One source per table.** Atmospheric rate constants: the IUPAC evaluation (Atkinson et al. 2004,
  Vol. I; 2006, Vol. II for OH + CH4). The Arrhenius-plot data set is one paper (Berg et al. 2024). The
  H2 + Br2 elementary steps are one NIST record set (Seakins and Pilling 1991). Nuclear half-lives: NNDC
  NuDat 3 (ENSDF). Do not mix the IUPAC preferred OH + CH4 Arrhenius line with the Berg points in one
  table without saying so (they agree within 3% at 294 K).

All checks: scratch script `r10_check.py` (python -I), reading the values through
`book/compute/registry.py`; R = k_B N_A = 8.314462618 J K-1 mol-1, p° = 1 bar.

## 10.1 Measuring how fast a reaction runs

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.OH_CH4.berg_2024_methane_mixing_ratio | CH4 in the flow tube, in large excess over OH (pseudo-first-order) | 63 | ppmv | Berg et al., ACP 24, 13715 (2024), p. 13720 |
| kinetics.OH_CH4.berg_2024_zero_decay | OH decay rate without reactant, k0 | 2.5 | s-1 | same, p. 13718 |
| kinetics.fast_reaction_methods.flow_mixing_time_eigen | flow method mixing time, "about one-thousandth of a second" | 1e-3 | s | Eigen, Nobel Lecture 1967, pp. 171–172 |
| kinetics.fast_reaction_methods.relaxation_time_resolution_eigen | relaxation (field-jump) time resolution, "about 50 nsec" | 50e-9 | s | same, p. 188 |
| kinetics.fast_reaction_methods.flash_photolysis_time_resolution_porter | flash photolysis: first apparatus, later, 1967 | 1e-3, 1e-6, 1e-9 | s (order) | Porter, Nobel Lecture 1967, p. 261 |
| kinetics.NO_O2_termolecular.k_298_iupac (10.5) | rate law v = k[NO]²[O2], for an initial-rate exercise | 2.0e-38 | cm6 molecule-2 s-1 | IUPAC Vol. I, p. 1573 |

**Derivations checked.**
- Pseudo-first-order (Berg et al. Eqs. 1–2: [OH] = [OH]0 exp(−k′t), k = (k′ − k0)/[CH4]): at 1000 hPa
  and 294 K, [CH4] = 1.552 × 10^15 molecule cm-3; k′ − k0 = k[CH4] = 9.47 s-1 with k(294 K) = 6.1 × 10^-15;
  k′ = 11.97 s-1 with k0 = 2.5 s-1 added.
- 2 NO + O2 in molar units at 298 K: 7086 L² mol-2 s-1 (from the expression; 1.954 × 10^-38 cm6
  molecule-2 s-1). Initial rates at chosen concentrations can be computed from this rate law (see Missing).

## 10.2 Concentration as a function of time

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.N2O5_dissociation.kinf_iupac | first-order N2O5 → NO2 + NO3, high-pressure limit | 9.7e14 (T/300)^0.1 exp(−11080/T); 6.9e-2 at 298 K | s-1 | IUPAC Vol. I, data sheet I.A3.62, p. 1592 |
| kinetics.N2O5_dissociation.k0_iupac | low-pressure limit | 1.3e-3 (T/300)^−3.5 exp(−11000/T) [N2]; 1.2e-19 [N2] at 298 K | s-1 | same, p. 1591 |
| kinetics.N2O5_dissociation.Fc_iupac | broadening factor | 0.35 | 1 | same, p. 1591 |
| kinetics.NO2_dimerization.k0_iupac | 2 NO2 + M → N2O4 + M, low-pressure limit | 1.4e-33 (T/300)^−3.8 [N2] (300–500 K) | cm3 molecule-1 s-1 | IUPAC Vol. I, I.A3.59, p. 1584 |
| kinetics.NO2_dimerization.kinf_iupac | high-pressure limit | 1.0e-12 (250–300 K) | cm3 molecule-1 s-1 | same, p. 1585 |
| kinetics.NO2_dimerization.Fc_iupac | broadening factor | 0.4 | 1 | same, p. 1585 |
| kinetics.NO2_dimerization.dH_r_iupac | reaction enthalpy (data-sheet header) | −57.3 | kJ mol-1 | same, p. 1584 |
| kinetics.NO_O3.k_298_iupac | A + B second-order example | 1.8e-14 | cm3 molecule-1 s-1 | IUPAC Vol. I, I.A3.54, p. 1574 |
| kinetics.ethanol_elimination.zero_order_rate_adult | zero-order ethanol elimination, adults, "approximately" | 20 | mg dL-1 h-1 | Marek and Kraft, Curr. Ther. Res. 76, 90 (2014) |
| kinetics.ethanol_elimination.zero_order_rate_nontolerant | nontolerant individuals | 10–25 | mg dL-1 h-1 | same |
| kinetics.ethanol_elimination.zero_order_rate_habitual | habitual drinkers, lower bound | ≥30 | mg dL-1 h-1 | same |
| kinetics.ethanol_elimination.first_order_switch_concentration | switch from zero- to first-order | 1–3 mM (4.6–13.8 mg/dL) | mmol L-1; mg dL-1 | same |
| kinetics.amoxicillin_elimination.half_life | first-order drug elimination | 61.3 | min | FDA label AMOXIL, rev. 5/2024, PDF p. 12 |
| kinetics.C14_decay.half_life | radiocarbon (β− 100%), uncertainty 30 a | 5700 | a | NNDC NuDat 3 (ENSDF) |

**Derivations checked.**
- N2O5, high-pressure limit at 298 K: k∞ = 6.901 × 10^-2 s-1 from the expression (preferred 6.9 × 10^-2),
  t1/2 = 10.04 s. At 1 bar N2 and 298 K ([N2] = 2.431 × 10^19 molecule cm-3): k0 = 3.012 s-1 (2.917 s-1
  from k0_298), F = 0.660, k = 4.449 × 10^-2 s-1, t1/2 = 15.58 s (falloff lengthens the half-life).
- NO2 dimerization at 1 bar N2, 298 K: k0 = 3.490 × 10^-14, F = 0.677, k = 2.283 × 10^-14 cm3 molecule-1 s-1
  = 1.375 × 10^7 L mol-1 s-1; second-order with t1/2 = 1/(2k[NO2]0). k0 is preferred for 300–500 K, so
  298 K is a slight extrapolation.
- Amoxicillin: k = ln 2/t1/2 = 0.01131 min-1 = 0.6784 h-1; after 8 h (7.83 half-lives) 4.39 × 10^-3 of the
  dose remains in the body compartment.
- Ethanol: 20 mg dL-1 h-1 = 0.2 g L-1 h-1 = 4.341 × 10^-3 mol L-1 h-1 (species.C2H5OH.molar_mass,
  46.0684 g mol-1); 100 mg/dL falls to zero in 5 h at that rate; 1 mM = 4.607 mg/dL, 3 mM = 13.82 mg/dL
  (the paper's 4.6–13.8).
- Carbon-14: k = ln 2/t1/2 = 1.216 × 10^-4 a-1; ages for remaining fractions 0.5, 0.25 and 0.10:
  5700, 11400 and 18935 a.

## 10.3 Reactions that run both ways or in sequence

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.lactose_mutarotation.K_c_eq | α-lactose ⇌ β-lactose, c_β,eq/c_α,eq, 25 °C, water | 1.596 | 1 | Trespi and Mazzotti, Ind. Eng. Chem. Res. 63, 5028 (2024), Table 1 |
| kinetics.lactose_mutarotation.k_sum | k_α + k_β (relaxation rate constant) | 1.117 | h-1 | same |
| kinetics.lactose_mutarotation.k_alpha | forward k_α (α → β) | 0.687 | h-1 | same |
| kinetics.H_OH_recombination.k_25C_eigen | H+ + OH- → H2O, 25 °C | 1.4e11 | L mol-1 s-1 | Eigen, Nobel Lecture 1967, p. 193 |
| kinetics.N2O4_dissociation.kinf_iupac | N2O4 → 2 NO2, high-pressure limit (T-jump among the data) | 1.15e16 exp(−6460/T); 4.4e6 at 298 K | s-1 | IUPAC Vol. I, I.A3.60, p. 1587 |
| kinetics.N2O4_dissociation.k0_iupac | low-pressure limit | 1.3e-5 (T/300)^−3.8 exp(−6400/T) [N2]; 6.1e-15 [N2] at 298 K | s-1 | same, p. 1586 |
| kinetics.N2O4_dissociation.Fc_iupac | broadening factor | 0.4 | 1 | same, pp. 1464, 1587 |
| kinetics.N2O4_dissociation.dH_r_iupac | reaction enthalpy (header) | 57.3 | kJ mol-1 | same, p. 1586 |
| kinetics.Mo99_decay.half_life | 99Mo, β− 100%, uncertainty 0.006 h | 65.924 | h | NNDC NuDat 3 (Browne and Tuli, NDS 145, 25 (2017)) |
| kinetics.Mo99_decay.beta_branch_to_Tc99m_level | β− branch feeding the 142.68 keV level directly | 82.2 | percent | same |
| kinetics.Tc99m_decay.half_life | 99mTc, IT 99.9963%, uncertainty 0.0009 h | 6.0072 | h | same |
| kinetics.Tc99_decay.half_life | 99Tc ground state, uncertainty 0.012e5 a | 2.111e5 | a | same |
| species.NO2, N2O4 dGf_298_g (exist) | JANAF K for the link to Section 8.1 | | | JANAF |

**Derivations checked.**
- Lactose: k_β = k_sum − k_α = 0.430 h-1 (k_sum/(1 + K) = 0.4303); K = k_α/k_β = 1.598 against the
  table's 1.596; k_α = K k_sum/(1 + K) = 0.6867; relaxation time 1/k_sum = 0.8953 h = 53.72 min
  (k_sum = 3.103 × 10^-4 s-1).
- Water relaxation after a temperature jump: 1/τ = k([H+] + [OH-]) with pKw = 13.99 at 25 °C
  (species.H2O.pKw_iapws_table): [H+] = [OH-] = 1.012 × 10^-7 mol L-1, τ = 35.3 μs.
- N2O4 ⇌ 2 NO2 and Section 8.1: Kc = k∞(diss)/k∞(rec) = 4.4 × 10^6/1.0 × 10^-12 = 4.4 × 10^18 molecule
  cm-3 at 298 K, K = Kc k_B T/p° = 0.181, against the JANAF K = 0.1484 (298.15 K) of Chapter 8; within
  the IUPAC reliability (±0.4 in log k). E_a(forward) = R × 6460 K = 53.71 kJ mol-1 with a
  temperature-independent recombination (E_a,reverse = 0), against ΔrH = 57.3 kJ mol-1 on the data sheet
  (a 10.4 example of E_a,f − E_a,r ≈ ΔrH).
- 99Mo → 99mTc → 99Tc: k1 = 0.010514 h-1, k2 = 0.115386 h-1; the 99mTc population peaks at
  t_max = ln(k2/k1)/(k2 − k1) = 22.84 h (independent of the branching fraction).

## 10.4 Activation energy and the Arrhenius plot

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.OH_CH4.berg_2024_table | OH + CH4, k at 14 temperatures, 284.4–340.7 K, two canisters | 0.48–1.40 | 10^-14 cm3 molecule-1 s-1 | Berg et al. 2024, Supplement Table S1 |
| kinetics.OH_CH4.berg_2024_arrhenius | their fit: A, E_a/R, k(294 K) | (2.0 ± 0.2)e-12; 1706 ± 35; (6.1 ± 1.0)e-15 | cm3 molecule-1 s-1; K | Berg et al. 2024, Table 1, p. 13721 |
| kinetics.OH_CH4.k_298_iupac | OH + CH4 at 298 K | 6.4e-15 | cm3 molecule-1 s-1 | IUPAC Vol. II, II.A2.3, p. 3669 |
| kinetics.OH_CH4.arrhenius_iupac | 200–300 K | 1.85e-12 exp(−1690/T) | cm3 molecule-1 s-1 | same, pp. 3669–3670 |
| kinetics.OH_CH4.three_parameter_iupac | curved form, 195–420 K | 1.85e-20 T^2.82 exp(−987/T) | cm3 molecule-1 s-1 | same, p. 3670 |
| kinetics.OH_CH4.k_1234K_bott_cohen | high-temperature point | (4.3 ± 0.9)e-12 at 1234 ± 15 K | cm3 molecule-1 s-1 | same, p. 3669 |
| kinetics.OH_CH4.dH_r_iupac | reaction enthalpy (header) | −57.8 | kJ mol-1 | same, p. 3669 |
| kinetics.NO_O3.arrhenius_iupac | 195–308 K | 1.4e-12 exp(−1310/T) | cm3 molecule-1 s-1 | IUPAC Vol. I, I.A3.54, p. 1574 |
| kinetics.NO_O3.curvature_michael_1981 | E/R over 195–260 K and 260–369 K | 1258; 1656 | K | same, comment (c), p. 1574 |
| kinetics.NO_O3.dH_r_iupac | reaction enthalpy (header) | −199.8 | kJ mol-1 | same, p. 1574 |
| kinetics.NO_O2_termolecular.arrhenius_iupac | negative activation energy, 270–600 K | 3.3e-39 exp(530/T) | cm6 molecule-2 s-1 | IUPAC Vol. I, I.A3.53, p. 1573 |
| kinetics.NO_O2_termolecular.k_minimum_T_olbregts | k passes through a minimum (curved plot) | 600 | K | same, p. 1573 |
| kinetics.NO_O2_termolecular.dH_r_iupac | reaction enthalpy (header) | −114.1 | kJ mol-1 | same, p. 1573 |
| kinetics.N2O4_dissociation.*, N2O5_dissociation.* (10.2, 10.3) | E_a and ΔrH for E_a,f − E_a,r | | | IUPAC Vol. I |

**Derivations checked.**
- Berg data, unweighted least-squares fit of ln k on 1/T (14 points): E_a/R = 1721 K, E_a = 14.31 kJ mol-1,
  A = 2.08 × 10^-12 cm3 molecule-1 s-1 (paper: 1706 ± 35 K, (2.0 ± 0.2) × 10^-12). From two points only
  (canister A, 286.0 K and 340.3 K): E_a/R = 1846 K, a lesson in the scatter of a two-temperature
  estimate. Berg Arrhenius: k(294 K) = 6.04 × 10^-15 (printed 6.1 × 10^-15 measured);
  k(308 K)/k(298 K) = 1.204.
- IUPAC OH + CH4: E_a = R × 1690 K = 14.05 kJ mol-1; k(298 K) = 6.371 × 10^-15 from the expression.
  Three-parameter form: local E_a = R(D + nT) = 14.07 (250 K), 15.19 (298 K), 37.14 kJ mol-1 (1234 K);
  k(1234 K) = 4.338 × 10^-12 against the measured 4.3 × 10^-12, so a plot from 200 to 1234 K is clearly
  curved. Its Arrhenius equivalent at 250 K (A = C e^n T^n, B = D + nT): 1.795 × 10^-12 and 1692 K.
- NO + O3: E_a = 10.89 kJ mol-1; k(298 K) = 1.726 × 10^-14 (preferred 1.8 × 10^-14); k(308)/k(298) = 1.153.
- 2 NO + O2: E_a = −4.407 kJ mol-1; k(298 K) = 1.954 × 10^-38.
- "Rates double every 10 K": k(308)/k(298) = 1.15 (NO + O3), 1.20 (OH + CH4); N2O5 k∞ (E_a = 92.37 kJ
  mol-1 at 298 K) rises faster. Doubling near room temperature needs E_a ≈ 53 kJ mol-1 (compute in the
  section script).
- E_a,f − E_a,r against ΔrH: N2O4 (above, 53.71 against 57.3 kJ mol-1); N2O5 k∞ E_a = R(11080 + 0.1T)
  = 92.37 kJ mol-1 against ΔrH = 95.6 kJ mol-1 (the recombination k∞ varies only as T^0.2).

## 10.5 From elementary steps to rate laws

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.Br_H2.rate_constant_nist | Br + H2 → HBr + H (propagation) | A 8.0e-11, n 0.43, Ea 74581 (214–1700 K) | cm3 molecule-1 s-1; J mol-1 | NIST Kinetics DB, Seakins and Pilling 1991 (review) |
| kinetics.H_Br2.rate_constant_nist | H + Br2 → HBr + Br (propagation) | A 8.98e-12, n 2.05, Ea −7550 (300–1700 K) | same | same (fit to the H2 + Br2 mechanism) |
| kinetics.H_HBr.rate_constant_nist | H + HBr → H2 + Br (inhibition) | A 8.32e-12, n 1.05, Ea 682 (214–1700 K) | same | same (review) |
| species.Br.janaf_gibbs_table | Br(g): dHf, dGf, logKf at 298.15, 350–800 K (8 rows) | dGf 70.1 at 500 K | kJ mol-1 | JANAF Br-001 |
| kinetics.N2O5_dissociation.k0_iupac, kinf_iupac, Fc_iupac (10.2) | Lindemann–Hinshelwood falloff | | | IUPAC Vol. I, pp. 1591–1592 |
| kinetics.N2O5_dissociation.Kc_298_iupac | NO2 + NO3 ⇌ N2O5, room temperature | 2.3e-11 | cm3 molecule-1 | same, p. 1591 |
| kinetics.N2O5_dissociation.dH_r_iupac | reaction enthalpy (header) | 95.6 | kJ mol-1 | same, p. 1591 |
| kinetics.NO2_NO3_association.k0_iupac | NO2 + NO3 + M → N2O5, low-pressure limit | 3.6e-30 (T/300)^−4.1 [N2] | cm3 molecule-1 s-1 | IUPAC Vol. I, I.A3.61, p. 1588 |
| kinetics.NO2_NO3_association.kinf_iupac | high-pressure limit | 1.9e-12 (T/300)^0.2 | cm3 molecule-1 s-1 | same, p. 1589 |
| kinetics.NO2_NO3_association.Fc_iupac | broadening factor | 0.35 | 1 | same, p. 1588 |
| kinetics.NO_O2_termolecular.* (10.4) | pre-equilibrium example: third-order, negative E_a, mechanism via NO3 or (NO)2 | | | IUPAC Vol. I, p. 1573 |
| kinetics.NO2_dimerization.*, N2O4_dissociation.* (10.2, 10.3) | second falloff pair | | | IUPAC Vol. I |

**Derivations checked.**
- H2 + Br2 steady state: (1/2) d[HBr]/dt = k[H2][Br2]^(1/2)/(1 + k′[HBr]/[Br2]), k′ = k(H + HBr)/k(H + Br2),
  k = k(Br + H2) Kc^(1/2). k′ = 0.0334 (298 K, slight extrapolation of the H + Br2 record), 0.0762
  (500 K), 0.0830 (550 K), 0.0884 (600 K). Br2 ⇌ 2 Br from JANAF (2 dGf(Br), T ≥ 350 K): Kp = 2.258 × 10^-15
  (500 K), 5.388 × 10^-12 (600 K); Kc = 3.271 × 10^4 and 6.505 × 10^7 molecule cm-3; k = 2.92 × 10^-16
  (500 K) and 2.80 × 10^-13 (600 K) cm^(3/2) molecule^(-1/2) s-1. Every JANAF logKf reproduces
  −dGf/(RT ln 10) within 0.001.
- N2O5 equilibrium: k∞(rec)/k∞(diss) at 298 K = 1.897 × 10^-12/6.901 × 10^-2 = 2.75 × 10^-11 cm3
  molecule-1 (full falloff at 1 bar N2: 1.239 × 10^-12/4.449 × 10^-2 = 2.79 × 10^-11), against the data
  sheet's Kc = 2.3 × 10^-11 (the sheet's own k0/Fc treatment; within the stated reliability).
- Lindemann falloff for N2O5 at 298 K: see 10.2 (k drops from 6.90 × 10^-2 s-1 at high pressure to
  4.45 × 10^-2 s-1 at 1 bar; with [N2] → 0, k → k0 ∝ p).

## Missing or uncertain

- **Initial-rate data at several concentrations (10.1):** no open measured data set found for any
  reaction. Use the IUPAC rate law of 2 NO + O2 (v = k[NO]²[O2], k stored) to compute initial rates in
  the section script, or the Berg pseudo-first-order setup (only one CH4 mixing ratio is reported).
- **Concentration–time data points (10.2):** no open table for N2O5 (Daniels and Johnston 1921),
  azomethane or cyclopropane was found; the NIST database gives rate expressions, not time courses.
  Writers can compute curves from the stored k. The IUPAC N2O5 data are for N2 bath gas near room
  temperature, not the classic 45 °C decomposition.
- **2 NO2 → 2 NO + O2 and a surface zero-order reaction (NH3 on tungsten):** not stored; NO2 dimerization
  and ethanol elimination are the second- and zero-order examples instead.
- **Glucose mutarotation:** the open RSC article refused automated access (HTTP 403); lactose
  mutarotation (CC BY 4.0) is stored instead. The lactose paper gives no Arrhenius parameters as numbers
  (Fig. 10 only) and does not state the initial concentration ("dilute").
- **Total fraction of 99Mo decays that produce 99mTc:** not stored; only the 82.2% direct β− branch.
  Gamma cascades from higher levels add to it.
- **A drug with an active metabolite** (for example diazepam and desmethyldiazepam): not searched;
  99Mo → 99mTc is the consecutive example.
- **Bodenstein and Lind's measured k and k′ for H2 + Br2:** no open source; k′ and k are derived from the
  NIST elementary rate constants and JANAF. The H + Br2 record is "derived from fitting to a complex
  mechanism" (Seakins and Pilling's reanalysis of H2 + Br2 data), so k′ from it is not independent of
  the overall reaction data.
- **Pre-equilibrium constant for 2 NO ⇌ (NO)2 or NO + O2 ⇌ NO3:** not stored; only the overall third-order
  k and the data sheet's mention of the two mechanisms.
- **Eigen's and Porter's Nobel lectures** are primary but not peer-reviewed papers with DOIs; the time
  scales are order-of-magnitude statements of 1967. Eigen's 1.4 × 10^11 is printed in "mole-1 sec-1"
  (L mol-1 s-1 understood). No manufacturer stopped-flow dead time was stored.
- **Ethanol rates** are typical ranges from a review on infants (the adult paragraph); individual rates vary
  widely; the source is CC BY-NC-SA (only data taken), and the unit is mg/dL per hour.
- **Amoxicillin:** the label states the half-life without conditions (adults, after oral doses); the
  section heading is numbered 12.2 in the body text and 12.3 in the label's contents.
- **Atmospheric OH concentration and methane lifetime** (for an In practice box): not stored.
- **Radiocarbon convention:** the conventional (Libby) half-life of 5568 a used for reporting radiocarbon
  ages is not stored; only the NNDC value 5700 ± 30 a.
- **IUPAC 2004/2006 vs current web data sheets:** the ACP papers were used (open, citable, page
  numbers); the IUPAC web site's later updates were not consulted (its catalog is a JavaScript
  application).
- **Molecule units:** writers must convert to mol L-1 units with N_A in the compute script; no molar
  copies are stored.

## New keys (for the merge)

New top-level group: `kinetics` (with `_about`). New species key: `Br` (with `_name`).

Kinetics keys (each with `_name`) and properties:
- kinetics.N2O5_dissociation: k0_iupac, kinf_iupac, Fc_iupac, Kc_298_iupac, dH_r_iupac
- kinetics.NO2_NO3_association: k0_iupac, kinf_iupac, Fc_iupac
- kinetics.NO2_dimerization: k0_iupac, kinf_iupac, Fc_iupac, dH_r_iupac
- kinetics.N2O4_dissociation: k0_iupac, kinf_iupac, Fc_iupac, dH_r_iupac
- kinetics.NO_O2_termolecular: k_298_iupac, arrhenius_iupac, k_minimum_T_olbregts, dH_r_iupac
- kinetics.NO_O3: k_298_iupac, arrhenius_iupac, curvature_michael_1981, dH_r_iupac
- kinetics.OH_CH4: k_298_iupac, arrhenius_iupac, three_parameter_iupac, k_1234K_bott_cohen,
  berg_2024_table, berg_2024_arrhenius, berg_2024_methane_mixing_ratio, berg_2024_zero_decay, dH_r_iupac
- kinetics.Br_H2: rate_constant_nist
- kinetics.H_Br2: rate_constant_nist
- kinetics.H_HBr: rate_constant_nist
- kinetics.H_OH_recombination: k_25C_eigen
- kinetics.fast_reaction_methods: flow_mixing_time_eigen, relaxation_time_resolution_eigen,
  flash_photolysis_time_resolution_porter
- kinetics.lactose_mutarotation: K_c_eq, k_sum, k_alpha
- kinetics.C14_decay: half_life
- kinetics.Mo99_decay: half_life, beta_branch_to_Tc99m_level
- kinetics.Tc99m_decay: half_life
- kinetics.Tc99_decay: half_life
- kinetics.amoxicillin_elimination: half_life
- kinetics.ethanol_elimination: zero_order_rate_adult, zero_order_rate_nontolerant,
  zero_order_rate_habitual, first_order_switch_concentration
- species.Br: janaf_gibbs_table

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-13): 2 top-level items
added (`species.Br` and the `kinetics` group, both whole), no conflicts.
