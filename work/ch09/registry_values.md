# Chapter 9 registry values (Sections 9.1–9.3)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r09/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>` and `materials.<key>.<property>`. 46 entries were
added (65 counting the 19 `_name` lines): 27 species properties (12 new species keys, 4 properties on
existing keys) and 7 new materials keys with 19 properties. The add script compared every existing key
with a copy taken before the edit: none was changed or removed. The file was written with
`tools/registry_json.py` `dump()` (re-dump byte-identical), parses, and loads through
`book/compute/registry.py` (executed unchanged with its root pointed at the sandbox). A trial
`registry_json.py merge` into a copy of the current book registry adds 23 top-level items with no
conflicts. JSON drops trailing zeros (64.80 is stored as 64.8; 2.890 as 2.89); the numbers are the
source's exactly. CODATA rows were parsed by script from the downloaded table; Hamer–Wu tables were
parsed from the text layer and checked against the page images; Bratsch and USGS values were read from
page images at 3x zoom.

**Conventions (new).**
- Ions of charge 2 or more use the caret key (`Zn^2+`, `Cu^2+`, `SO4^2-`); `_name` gives the CODATA row
  label (`Zn+2`).
- **One compilation for standard potentials:** `materials.standard_electrode_potentials.bratsch_table`
  (Bratsch 1989, the NBS-based table), 25 half-reactions with E° and dE°/dT. Each row carries the
  label as printed (`couple`), the balanced `half_reaction`, `z`, `E0` (V), `dE0dT` (mV K-1),
  `column` (acid pH 0 or basic pH 13.996) and the printed `page`.
- **Bratsch's standard state for gases is 1 atm, not 1 bar.** Converting lowers E° by 0.17 mV for
  couples without a gas of their own (all M^z+/M, Fe3+/Fe2+), 0.25 mV for O2/H2O and 0.34 mV for
  Cl2/Cl-. Print his potentials to three decimals and the difference disappears.
- Bratsch lists only half-reactions with H, O and at most one other element, so AgCl/Ag, calomel and
  the PbSO4 electrodes are not in his table. They are derived from CODATA formation data. A table
  that mixes these with Bratsch rows mixes two sources; the differences are below 1 mV where both
  exist, except Cu2+/Cu (CODATA 0.3370 V, Bratsch 0.339 V, within CODATA's ±1.0 kJ/mol).
- dfG of an ion is not stored; it comes from dHf and S with the hydrogen-ion convention: for M^z+,
  M(cr) + z H+ → M^z+ + (z/2) H2, so dfS = S(M^z+) + (z/2)S(H2) − S(M); for anions the electrons come
  from H2 (S + 2 O2 + H2 → SO4^2- + 2 H+). E = dfG/(zF) for M^z+/M against the SHE. F = e N_A
  (exact; already documented in `constants.e.derive`, so no `F` key was added).
- Device and physiology data live under `materials` (as `haber_bosch` and `human_body` do).

All checks: scratch script `check_r09.py` (python -I), R = k_B N_A = 8.314462618 J K-1 mol-1,
F = 96485.33212 C mol-1, T = 298.15 K unless stated.

## 9.1 Electrochemical cells

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.e, constants.N_A (exist) | F = e N_A | 96485.33212 | C mol-1 | CODATA 2022 (exact) |
| species.Zn.S_298_s | Zn(cr) | 41.63 ± 0.15 | J K-1 mol-1 | CODATA |
| species.Zn^2+.dHf_298_aq, S_298_aq | Zn2+(aq) | −153.39 ± 0.20; −109.8 ± 0.5 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.Cu^2+.dHf_298_aq, S_298_aq | Cu2+(aq) | 64.9 ± 1.0; −98 ± 4 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.Cu.S_298_s (exists) | Cu(cr) | 33.15 | J K-1 mol-1 | CODATA |
| species.Ag.S_298_s | Ag(cr) | 42.55 ± 0.20 | J K-1 mol-1 | CODATA |
| species.Ag+, AgCl, Cl- (exist) | dHf, S | | | CODATA |
| species.Li.S_298_s | Li(cr) | 29.12 ± 0.20 | J K-1 mol-1 | CODATA |
| species.Li+.dHf_298_aq, S_298_aq | Li+(aq) | −278.47 ± 0.08; 12.24 ± 0.15 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.Hg.S_298_l | Hg(l) | 75.90 ± 0.12 | J K-1 mol-1 | CODATA |
| species.Hg2Cl2.dHf_298_s, S_298_s | calomel | −265.37 ± 0.40; 191.6 ± 0.8 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.H2.S_298_g, O2, Cl2, H2O (exist) | | | | CODATA |

**Derivations checked.**
- dfG (kJ/mol): Zn2+ −147.203, Cu2+ 65.040, Ag+ 77.096, Li+ −292.918, Cl- −131.218, AgCl −109.765,
  Hg2Cl2 −210.725.
- E (CODATA, V): Zn2+/Zn −0.7628 (Bratsch −0.762); Cu2+/Cu 0.3370 (0.339); Ag+/Ag 0.7990 (0.7993;
  0.79913 on the 1 bar basis); Li+/Li −3.0359 (−3.040); AgCl/Ag 0.22235; Hg2Cl2/Hg 0.26798.
- Daniell cell Zn | Zn2+ || Cu2+ | Cu: CODATA drG = −212.24 kJ/mol, E = 1.0999 V, drH = −218.29 kJ/mol,
  drS = −20.28 J K-1 mol-1. Bratsch: E = 1.101 V, dE/dT = −0.108 mV/K, drS = zF dE/dT = −20.84 J K-1
  mol-1, drG = −212.46, drH = −218.67 kJ/mol, K = 1.665 × 10^37. The two drS agree within CODATA's
  ±4 J K-1 mol-1 for S(Cu2+).
- Second common cell: the Harned cell Pt | H2 | HCl(aq) | AgCl | Ag (see 9.2), or any pair from the
  Bratsch table.

## 9.2 Standard potentials and the Nernst equation

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| materials.standard_electrode_potentials.bratsch_table | 25 half-reactions, E° and dE°/dT, 298.15 K | see below | V; mV K-1 | Bratsch, J. Phys. Chem. Ref. Data 18, 1 (1989), Table 1, pp. 3–15 |
| species.HCl.activity_osmotic_hamer_wu | m, φ, γ± of HCl(aq), 25 °C, 0.001–16 mol kg-1 | 39 rows (γ± 0.905 at 0.01, 0.797 at 0.1, 0.811 at 1.0) | mol kg-1, 1, 1 | Hamer and Wu 1972, Table 4, p. 1060 |
| species.KCl.activity_osmotic_hamer_wu | m, φ, γ± of KCl(aq), 25 °C, 0.001–4.803 (saturated) | 27 rows (γ± 0.768 at 0.1, 0.604 at 1.0, 0.589 at 4.803) | mol kg-1, 1, 1 | Hamer and Wu 1972, Table 28, p. 1073 |
| materials.reference_electrodes.ag_agcl_saturated_kcl | Ag/AgCl, saturated KCl, vs SHE, 25 °C | 0.197 | V | Metrohm AN-EC-002 (2019), p. 1 |
| materials.reference_electrodes.sce_saturated_kcl | saturated calomel electrode vs SHE, 25 °C | 0.241 | V | same |
| materials.glass_ph_electrode.slope_acceptance_metrohm | acceptable glass-electrode slope after calibration | 95–103 | % of Nernst slope | Metrohm blog, Meier (2024) |

The Bratsch rows (E°/V, dE°/dT in mV/K): F2/F- 2.890, −1.870; PbO2,H+/Pb2+ 1.458, −0.253;
Cl2(g)/Cl- 1.3604, −1.248; O2,H+/H2O 1.2291, −0.8456; Br2(l)/Br- 1.078, −0.611; Ag+/Ag 0.7993,
−0.989; Fe3+/Fe2+ 0.771, 1.175; I2(c)/I- 0.535, −0.125; Cu+/Cu 0.518, −0.754; O2/OH- (basic) 0.4011,
−1.6816; Cu2+/Cu 0.339, 0.011; Cu2+/Cu+ 0.161, 0.776; H+/H2 0.0000, 0.0000; Pb2+/Pb −0.126, −0.395;
Sn2+/Sn −0.141, 0.32; Ni2+/Ni −0.236, 0.146; Cd2+/Cd −0.402, −0.029; Fe2+/Fe −0.44, 0.07; Zn2+/Zn
−0.762, 0.119; H2O/H2,OH- (basic) −0.8280, −0.8360; Al3+/Al −1.677, 0.533; Mg2+/Mg −2.360, 0.199;
Na+/Na −2.7143, −0.757; K+/K −2.936, −1.074; Li+/Li −3.040, −0.514. None is an estimated
(parenthesized) value; the paper states every value is uncertain by less than ten units in the last
digit.

**Derivations checked.**
- Internal consistency of the table: the two O2 rows and the two H2 rows each imply pKw = 13.996,
  the paper's basic-column pH; (E(Cu+/Cu) + E(Cu2+/Cu+))/2 = 0.3395 against 0.339.
- 1 atm → 1 bar: O2/H2O becomes 1.22885 V against 1.22889 V from CODATA dfG(H2O, l) = −237.140 kJ/mol.
- Nernst slope RT ln 10/F = 59.159 mV at 298.15 K, 61.540 mV at 310.15 K; 95% and 103% of it are
  56.20 and 60.93 mV (the stored acceptance range). The page quotes 59.16 mV at 25 °C.
- Ag/AgCl in KCl(aq, m), E = 0.22235 V − (RT/F) ln(γ± m), γ± standing in for γ(Cl-): m = 0.1:
  0.28829 V; 1.0: 0.23530 V; 3.0: 0.20866 V; 3.5: 0.20456 V; saturated 4.803: 0.19563 V (Metrohm
  0.197 V; the 1.4 mV gap is liquid-junction and single-ion-activity effects). Calomel in saturated
  KCl by the same route: 0.24126 V (Metrohm 0.241 V).
- Harned cell, E = 0.22235 V − (2RT/F) ln(γ± m): m = 0.01: 0.46412 V (ideal, γ± = 1: 0.45899);
  0.1: 0.35233 V (0.34067); 1.0: 0.23311 V (0.22235). Activity corrections are 5–12 mV here.
- K from E°: Daniell K = 1.665 × 10^37 (above). drS from dE/dT: Daniell −20.84 J K-1 mol-1 (above).
- Corrosion couples (9.3) from the same table: Fe + ½O2 + 2H+ → Fe2+ + H2O, E = 1.6691 V (acid);
  with O2/OH- (pH 14), 0.8411 V. Fe3+/Fe from the two iron rows: −0.0363 V.

## 9.3 Electrochemistry at work

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.Pb.S_298_s | Pb(cr) | 64.80 ± 0.30 | J K-1 mol-1 | CODATA |
| species.PbSO4.dHf_298_s, S_298_s | anglesite | −919.97 ± 0.40; 148.50 ± 0.60 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.PbSO4.dGf_298_s_usgs | anglesite | −813.1 ± 0.5 | kJ mol-1 | USGS Bull. 2131, p. 29 |
| species.SO4^2-.dHf_298_aq, S_298_aq | SO4^2-(aq) | −909.34 ± 0.40; 18.50 ± 0.40 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.SO4^2-.dGf_298_aq_usgs | SO4^2-(aq) | −744.0 ± 0.4 | kJ mol-1 | USGS Bull. 2131, p. 18 |
| species.HSO4-.dHf_298_aq, S_298_aq | HSO4-(aq) | −886.9 ± 1.0; 131.7 ± 3.0 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.PbO2.dGf_298_s, dHf_298_s, S_298_s | plattnerite | −218.3 ± 2.9; −277.4 ± 2.9; 71.8 ± 0.4 | kJ mol-1; kJ mol-1; J K-1 mol-1 | USGS Bull. 2131, p. 18 |
| species.H2O.dGf_298_l_usgs | water, for the all-USGS lead-acid check | −237.1 ± 0.1 | kJ mol-1 | USGS Bull. 2131, p. 16 |
| materials.lead_acid_battery.cell_voltage_nobel | lead-acid cell, "about 2 V"; 12 V = six cells | 2 | V | Nobel Committee background 2019, p. 3 |
| materials.lithium_ion_cell.nominal_voltage_nmc_graphite | Panasonic CGR18650CG, NMC111 / graphite | 3.6 | V | Li et al., Materials 14, 4740 (2021), Sec. 2.1 |
| materials.lithium_ion_cell.nominal_capacity_nmc_graphite | same cell | 2250 | mA h | same |
| materials.lithium_ion_cell.cycling_window_nmc_graphite | pre-cycling window | 2.5–4.2 | V | same |
| materials.lithium_ion_cell.licoo2_operating_voltage | LiCoO2 cathode, "~4 V" | 4 | V | Manthiram, Nat. Commun. 11, 1550 (2020) |
| materials.lithium_ion_cell.licoo2_practical_capacity | LiCoO2, "~140" | 140 | mA h g-1 | same |
| materials.lithium_ion_cell.first_commercial_charging_voltage | 1991 coke/LiCoO2 cell, "up to 4.1 V" | 4.1 | V | Nobel background 2019, p. 9 |
| materials.lithium_ion_cell.graphite_cell_charging_voltage | early graphite cells | 4.2 | V | same, p. 9 |
| materials.lithium_ion_cell.coke_anode_potential_vs_li | coke anode vs Li+/Li, "~0.5 V" | 0.5 | V | same, p. 8 |
| materials.pem_fuel_cell.current_density_at_0_8V_doe | MEA at 0.8 V: 2015 status, 2020 target | 240; 300 | mA cm-2 | DOE technical targets (2019) |
| materials.pem_fuel_cell.rated_power_voltage_doe | rated-power voltage V = 77.6/(22.1 + t/°C) | 77.6; 22.1 | V | same, footnote h |
| materials.neuron.ion_concentrations_openstax | Na+ 145/12, K+ 4/155, Cl- 120/4 (outside/inside) | | mmol L-1 | OpenStax Biology 2e, Table 35.1 |
| materials.neuron.resting_potential_openstax | resting potential, "approximately" | −70 | mV | same, Sec. 35.2 |
| materials.neuron.threshold_potential_openstax | threshold | −55 | mV | same |
| materials.neuron.action_potential_peak_openstax | action-potential peak, "about" | 40 | mV | same |
| materials.human_body.temperature_normal (exists) | 37 °C, so T = 310.15 K with standards.T_celsius_zero | 37 | °C | MedlinePlus |
| materials.standard_electrode_potentials.bratsch_table | corrosion: Fe2+/Fe, O2/H2O, O2/OH-, Zn2+/Zn | | V | Bratsch |

**Derivations checked.**
- Lead-acid cell Pb + PbO2 + 4H+ + 2SO4^2- → 2PbSO4 + 2H2O (z = 2): CODATA (PbSO4, SO4^2-, H2O) with the
  USGS PbO2, drG = −394.04 kJ/mol, E = 2.0420 V; all-USGS, drG = −394.10 kJ/mol, E = 2.0423 V. The
  electrodes: PbSO4/Pb −0.3577 V, PbO2/PbSO4 1.6843 V. CODATA dfG: PbSO4 −813.036 (USGS −813.1),
  SO4^2- −744.004 (USGS −744.0); USGS PbO2 dHf and S give dfG −218.321 against its tabulated −218.3.
  Six cells: 12.25 V. Sulfuric acid pKa2 = 1.98 (drG = 11.31 kJ/mol, CODATA HSO4- and SO4^2-).
- Fuel cell H2 + ½O2 → H2O(l): drG = −237.140 kJ/mol, E = 1.22889 V; thermoneutral voltage
  −drH/2F = 1.48121 V. At 0.8 V the cell delivers 65.10% of the maximum electrical work and 54.01% of
  the enthalpy (higher heating value). DOE rated-power voltage: 0.760 V at 80 °C, 0.692 V at 90 °C.
- Li-ion: 3.6 V × 2.25 A h = 8.10 W h per cell.
- Nernst potentials of the OpenStax concentrations, E = (RT/zF) ln(c_out/c_in): at 310.15 K, K+
  −97.74 mV, Na+ +66.60 mV, Cl- −90.90 mV; at 298.15 K, −93.96, +64.02, −87.39 mV. The resting
  potential (−70 mV) lies between E_K and E_Na, close to E_K.

## Missing or uncertain

- **1 atm basis of Bratsch's table** (see Conventions): 0.17–0.34 mV, below three-decimal printing.
- **AgCl/Ag, calomel and PbSO4 electrodes** are not in Bratsch; they are CODATA-derived. The IUPAC 2002
  pH recommendations (Buck et al., Pure Appl. Chem. 74, 2169), which would give a measured
  Bates–Bower E°(AgCl/Ag), were blocked by a bot-check page and were not read. The CODATA value is
  0.22235 V.
- **Ag/AgCl in 3 M or 1 M KCl:** no open measured value found (de Bethune and Licht 1959 not opened).
  Only saturated KCl (0.197 V, manufacturer note) is stored; other concentrations are derived above.
- **Reference electrode and glass-electrode slope values come from manufacturer documentation**
  (Metrohm), not from peer-reviewed tables.
- **Graphite anode potential vs Li+/Li (about 0.1 V)** and the **LiFePO4 voltage**: no open source read
  states them; only the 1991 coke anode (~0.5 V) is stored. The manufacturer's own datasheet for the
  CGR18650CG was not found on an official domain, so the nominal values come from the open paper that
  tested the cell.
- **Typical PEM fuel-cell operating voltage (0.6–0.7 V):** no primary open source found. The DOE MEA
  targets (performance at 0.8 V; rated-power voltage formula) are stored instead.
- **Nerve-cell data** are an introductory-textbook table for "neurons" (no species or temperature
  stated, values rounded); OpenStax Biology 2e is CC BY-NC-SA (only data are taken). The resting
  potential is "approximately" −70 mV.
- **Corrosion:** no measured corrosion potential or rate of steel is stored; the text can use the
  standard potentials only.
- **Lead-acid:** only "about 2 V" per cell is stored; the open-circuit voltage against acid
  concentration was not sourced.
- **CODATA uncertainties:** S(Cu2+) ±4 and dHf(Cu2+) ±1.0 limit CODATA E(Cu2+/Cu) to about ±0.005 V;
  PbO2 dfG ±2.9 kJ/mol limits the lead-acid E to about ±0.015 V.
- **Process note:** one correction to the scratch add script was applied with a Bash heredoc rather
  than the Write/Edit tools; the script was then rerun from the backup and all values rechecked.

## New keys (for the merge)

New species keys (each with `_name`): Zn, Zn^2+, Cu^2+, Ag, Li, Li+, Hg2Cl2, Pb, PbSO4, SO4^2-, HSO4-,
PbO2.

New materials keys (each with `_name`): standard_electrode_potentials, reference_electrodes,
glass_ph_electrode, lead_acid_battery, lithium_ion_cell, pem_fuel_cell, neuron.

Properties:
- species.Zn.S_298_s; species.Zn^2+.dHf_298_aq, S_298_aq; species.Cu^2+.dHf_298_aq, S_298_aq
- species.Ag.S_298_s; species.Li.S_298_s; species.Li+.dHf_298_aq, S_298_aq
- species.Hg.S_298_l (existing key); species.Hg2Cl2.dHf_298_s, S_298_s
- species.Pb.S_298_s; species.PbSO4.dHf_298_s, S_298_s, dGf_298_s_usgs
- species.SO4^2-.dHf_298_aq, S_298_aq, dGf_298_aq_usgs; species.HSO4-.dHf_298_aq, S_298_aq
- species.PbO2.dGf_298_s, dHf_298_s, S_298_s
- species.H2O.dGf_298_l_usgs (existing key)
- species.HCl.activity_osmotic_hamer_wu, species.KCl.activity_osmotic_hamer_wu (existing keys)
- materials.standard_electrode_potentials.bratsch_table
- materials.reference_electrodes.ag_agcl_saturated_kcl, sce_saturated_kcl
- materials.glass_ph_electrode.slope_acceptance_metrohm
- materials.lead_acid_battery.cell_voltage_nobel
- materials.lithium_ion_cell.nominal_voltage_nmc_graphite, nominal_capacity_nmc_graphite,
  cycling_window_nmc_graphite, licoo2_operating_voltage, licoo2_practical_capacity,
  first_commercial_charging_voltage, graphite_cell_charging_voltage, coke_anode_potential_vs_li
- materials.pem_fuel_cell.current_density_at_0_8V_doe, rated_power_voltage_doe
- materials.neuron.ion_concentrations_openstax, resting_potential_openstax,
  threshold_potential_openstax, action_potential_peak_openstax

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-12): 23 top-level
items added (19 new keys whole and 4 properties of existing species), no conflicts.
