# Chapter 7 registry values (Sections 7.1–7.5)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r07/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>` and `materials.<key>.<property>`. 37 items were
added: 1 constant, 15 properties of existing species keys (no new species keys), and 5 new
`materials` keys holding 11 data sets (each key with a `_name` line).
A script compared every existing key with a copy taken before the edit: none was changed or removed.
The file was written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings),
parses, and loads through `book/compute/registry.py` (executed unchanged with its root pointed at the
sandbox). A trial `registry_json.py merge` into a copy of the current book registry adds 21 top-level
items (the 5 materials keys arrive whole) with no conflicts. JSON drops trailing zeros (0.920 is
stored as 0.92); the numbers are the source's exactly.

**Conventions (new).**
- Binary-mixture data live under `materials.<a>_<b>` (one key per pair, with a `_name` line), one
  property per data set: `ethanol_water`, `benzene_toluene`, `benzene_cyclohexane`,
  `phenol_heptane`, and `seawater`. Mixture rows name the component of every mole fraction
  (`x_ethanol`, `x_benzene`, `x_phenol`).
- Journal data from 2003 onward that are behind a paywall were taken from the open NIST/TRC
  ThermoML file of the article (`https://trc.nist.gov/ThermoML/<doi>.xml`); the source string gives
  the article, the file and the data-set numbers. ThermoML uncertainties are the TRC compiler's
  combined expanded uncertainties (95%).
- Henry's law constants are stored as Sander's solubility constant Hscp = c/p in mol m-3 Pa-1, with
  B = d ln Hscp/d(1/T); the book's *K*<sub>H</sub> (p = *K*<sub>H</sub> x) is derived (see 7.2).

## Shared data sets (which section uses what)

| Data set | Registry path | Used by |
| --- | --- | --- |
| Ethanol–water densities, 25 °C (OIML R 22) | materials.ethanol_water.density_25C_oiml, density_formula_oiml; species.C2H5OH.liquid_density_298K_oiml | 7.1 (partial molar volumes); 7.5 if a writer needs solution volumes |
| Ethanol–water VLE at 101.3 kPa (Kamihama et al. 2012) | materials.ethanol_water.vle_101kPa_kamihama | 7.2 (deviation from Raoult), 7.4 (T–x–y diagram, azeotrope), 7.5 (activity coefficients of a nonelectrolyte mixture) |
| Benzene and toluene vapor pressures (WebBook) | species.C6H6.vapor_pressure_webbook, species.C7H8.vapor_pressure_webbook | 7.2 (Raoult's law), 7.4 (p–x and T–x–y diagrams) |
| Benzene–toluene p–x at 333.15 and 353.15 K (Lee et al. 2009) | materials.benzene_toluene.vle_isothermal_lee | 7.2 and 7.4 (experiment against Raoult) |
| NaCl(aq) γ± and φ (Hamer and Wu 1972) | species.NaCl.activity_osmotic_hamer_wu | 7.5; 7.3 if a writer corrects a colligative estimate with φ |
| Water permittivity, A_φ (Fernández et al. 1997), ε0 (CODATA 2022) | species.H2O.relative_permittivity_fernandez, debye_huckel_A_phi_fernandez; constants.epsilon_0 | 7.5 |
| Seawater (Millero φ, UNESCO freezing point, SWRO pressure) | materials.seawater.* | 7.3 |
| NaCl–water eutectic (Archer 1992) | species.NaCl.invariant_points_archer | 7.3 (road salt) and 7.4 (salt–water diagram) |

## 7.1 Partial molar quantities

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| materials.ethanol_water.density_25C_oiml | density of ethanol–water mixtures at 25 °C, mass percent 0, 5, …, 100 | 21 rows (997.04 at 0%, 909.77 at 50%, 784.95 at 100%) | kg m-3 | OIML R 22, Table I, t = 25 column, pp. 24–25 |
| materials.ethanol_water.density_formula_oiml | the OIML formula ρ(p, t), coefficients A1–A12, B1–B6, C(i,k) | 72 coefficients | kg m-3 | OIML R 22, pp. 12–13 |
| species.C2H5OH.liquid_density_298K_oiml | pure ethanol, 25 °C | 784.95 | kg m-3 | OIML R 22, Table I |
| species.H2O.liquid_states_1bar (exists) | water at 298.15 K, 1 bar | 55.344558 | mol L-1 | WebBook (IAPWS-95) |
| species.C2H5OH.molar_mass, H2O.molar_mass (exist) | | 46.0684, 18.0153 | g mol-1 | WebBook |

**Derivations checked (scratch script, python -I).**
- The transcribed formula reproduces all 101 rows (1% steps) of the 25 °C column within the 0.005
  kg m-3 rounding, and gives 998.2012 (water) and 789.2391 kg m-3 (ethanol) at 20 °C (the
  Recommendation states 789.24). The table and the coefficients were both read from page images,
  so this cross-check covers both transcriptions.
- Molar volumes at 25 °C: water 18.0687, ethanol 58.6893 cm3 mol-1 (WebBook water at 298.15 K,
  1 bar: 18.0686).
- Partial molar volumes from the formula (central difference in x, cm3 mol-1), V_W and V_E:
  x_E = 0: 18.069, 55.126 (ethanol at infinite dilution); 0.05: 18.108, 53.155; 0.1: 18.068,
  53.531; 0.2: 17.650, 55.948; 0.3: 17.313, 56.996; 0.5: 16.751, 57.868; 0.7: 16.044, 58.334;
  0.9: 14.779, 58.640; 1: 13.794 (water at infinite dilution), 58.689. V_E has a minimum near
  x_E = 0.05–0.1. At x_E = 0.5, V_m = 37.310 against 38.379 for ideal mixing: Δ_mix V = −1.069
  cm3 mol-1.

## 7.2 Ideal mixtures and ideal solutions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C6H6.vapor_pressure_webbook | benzene p*, 298.15 K, 350–385 K (2.5 K), Tb | 17 rows; 0.12695066 bar at 298.15 K; Tb 353.21878 K | K, bar | WebBook fluids (Thol et al.) |
| species.C7H8.vapor_pressure_webbook | toluene p*, same grid, Tb | 17 rows; 0.037992912 bar at 298.15 K; Tb 383.74575 K | K, bar | WebBook fluids (Lemmon and Span 2006) |
| species.C7H8.molar_mass | toluene | 92.1384 | g mol-1 | WebBook |
| materials.benzene_toluene.vle_isothermal_lee | p–x at 333.15 and 353.15 K | 11 + 11 rows | K, kPa | Lee et al., Fluid Phase Equilib. 280, 42 (2009), via ThermoML |
| species.O2.henry_solubility_sander | Hscp at 298.15 K; B | 1.3 × 10^-5; 1500 | mol m-3 Pa-1; K | Sander 2023, Table A1.1, Burkholder et al. (2019) row |
| species.N2.henry_solubility_sander | | 6.4 × 10^-6; 1300 | | Sander 2023, Table A1.3, same reference |
| species.CO2.henry_solubility_sander | | 3.4 × 10^-4; 2300 | | Sander 2023, Table A3.1, same reference |
| materials.dry_air.composition (exists) | x(N2), x(O2) | 0.78084, 0.209476 | 1 | USSA 1976 |
| materials.ethanol_water.vle_101kPa_kamihama (7.4) | a strongly nonideal pair for contrast | | | |

**Derivations checked.**
- Henry volatility on the mole-fraction scale, K_H = c_w/Hscp with c_w = 55.344558 mol L-1:
  O2 4.257 × 10^4 bar, N2 8.648 × 10^4 bar, CO2 1628 bar. Δ_sol H = −RB: O2 −12.47, N2 −10.81,
  CO2 −19.12 kJ mol-1; at 310.15 K (body temperature) Hscp falls to 0.823, 0.845 and 0.742 of its
  298.15 K value.
- Air-saturated water at 1 atm and 298.15 K (partial pressure x_i(101325 Pa − 3169.9 Pa)): O2 0.2673
  mol m-3 (8.55 mg L-1), N2 0.4905 mol m-3 (13.74 mg L-1).
- Benzene–toluene at 353.15 K (ln p interpolated linearly in 1/T): WebBook p* = 101.111 kPa
  (benzene) and 38.867 kPa (toluene), against Lee's pure-component 100.5 and 38.5 kPa. Lee's
  mixture pressures deviate from the Raoult line through his own end points by −0.83 to +0.77 kPa
  (within about 1%, the scatter of the data), and from the line through the WebBook end points by
  −1.25 to +0.19 kPa. At 298.15 K: p*(benzene) 12.6951 kPa, p*(toluene) 3.7993 kPa.

## 7.3 Colligative properties

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C6H12.dHfus | cyclohexane ΔfusH at 279.8 K | 2.68 | kJ mol-1 | WebBook (Domalski and Hearing 1996) |
| species.C6H12.molar_mass | cyclohexane | 84.1595 | g mol-1 | WebBook |
| species.H2O.ice_enthalpy_triple_point, saturation_enthalpies (exist) | ΔfusH and ΔvapH of water | | | IAPWS, WebBook |
| species.C6H6.dHfus, dHvap, saturation_1atm_vs (exist) | benzene, 278.69 K, Tb 353.21878 K | 9.8663, 30.72 | kJ mol-1 | WebBook |
| species.C6H12.dHvap (exists) | cyclohexane at 353.9 K | 29.97 | kJ mol-1 | WebBook (Majer and Svoboda) |
| materials.seawater.osmotic_coefficient_millero | Σm_B = 31.998 S/(1000 − 1.005 S); φ polynomial in ½Σm_B | coefficients | | Dickson et al. 2007 (PICES Spec. Publ. 3), Ch. 5, Eqs. 2–4, p. 6 (Millero 1974) |
| materials.seawater.freezing_point_unesco | t_f(S, p) formula; table at p = 0 | −1.922 °C at S = 35 | °C | Fofonoff and Millard 1983 (Unesco Tech. Pap. 44), pp. 29–30 |
| materials.seawater.swro_feed_pressure | typical SWRO high-pressure-pump feed pressure | 55–70 | bar | Schunke et al., Front. Sustain. Cities 2:9 (2020), p. 2 |
| species.NaCl.invariant_points_archer (7.4) | ice + hydrohalite eutectic (road salt limit) | 252.15 K, 5.138 mol kg-1 | | Archer 1992, Table 5 |

**Derivations checked** (K = R T² M/ΔH, R = k_B N_A, M in kg mol-1):
- Water: ΔfusH at the triple point = h_l − h_ice = 6007.11 J mol-1; K_f = 1.8606 K kg mol-1 (at
  273.16 K); K_b = 0.5130 K kg mol-1 (ΔvapH 40.6509 kJ mol-1 at 373.1243 K).
- Benzene: K_f = 5.1126 (278.69 K, 9.8663 kJ mol-1); K_b = 2.6377 K kg mol-1 (Tb 353.21878 K,
  Majer–Svoboda 30.72 kJ mol-1).
- Cyclohexane: K_f = 20.4408 K kg mol-1 (279.8 K, 2.68 kJ mol-1), four times benzene's;
  K_b = 2.9242 K kg mol-1 (353.9 K, 29.97 kJ mol-1).
- Seawater, S = 35, 25 °C: Σm_B = 1.16076 mol kg-1, φ = 0.90327, ln a_w = −0.018873; p(s/w) =
  3.1105 kPa against the printed check value 3.1106 kPa. Osmotic pressure Π = −(RT/V_m,w) ln a_w
  = 25.893 bar at 298.15 K (van 't Hoff with φ = 1: 28.665 bar). The SWRO feed pressure (55–70 bar)
  is about 2–3 times this.
- Seawater freezing point (UNESCO): −1.922301 °C at S = 35, p = 0; the check value −2.588567 °C
  (S = 40, 500 dbar) is reproduced. The ideal-dilute estimate K_f Σm_B = 2.159 K; with φ, 1.950 K
  (against 1.922 K).

## 7.4 Phase diagrams of binary mixtures

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C6H6 / C7H8 .vapor_pressure_webbook (7.2) | for the benzene–toluene T–x–y diagram at 1 atm (Raoult) | | K, bar | WebBook |
| materials.ethanol_water.vle_101kPa_kamihama | T, x, y at 101.3 kPa | 21 rows, x = 0.018–0.972 | K, 1 | Kamihama et al., J. Chem. Eng. Data 57, 339 (2012), via ThermoML |
| materials.benzene_cyclohexane.sle_tsuji | freezing curves (simple eutectic) | 9 + 4 rows | K | Tsuji et al., Fluid Phase Equilib. 257, 183 (2007), via ThermoML |
| materials.benzene_cyclohexane.eutectic_tsuji | eutectic point | 232.11 ± 0.6 K, x_benzene 0.2709 ± 0.005 | K, 1 | same |
| materials.phenol_heptane.lle_matsuda | coexistence curve | 27 rows, 305.63–327.3 K | K, 1 | Matsuda et al., J. Chem. Eng. Data 48, 1076 (2003), via ThermoML |
| materials.phenol_heptane.ucst_matsuda | upper critical solution temperature | 327.3 ± 0.54 K, x_phenol 0.5188 ± 0.02 | K, 1 | same |
| species.NaCl.invariant_points_archer | ice + NaCl·2H2O eutectic; NaCl·2H2O peritectic | 252.15 K, 0.093 kPa, 5.138 mol kg-1; 273.28 K, 0.468 kPa, 6.096 mol kg-1 | K, kPa, mol kg-1 | Archer, J. Phys. Chem. Ref. Data 21, 793 (1992), Table 5, p. 816 |
| species.NaCl.molar_mass | | 58.443 | g mol-1 | WebBook |

**Derivations checked.**
- Benzene–toluene T–x–y at 1.01325 bar (Raoult, WebBook p*): 355 K x_B 0.9134, y_B 0.9646;
  360 K 0.6952, 0.8526; 365 K 0.5081, 0.7203; 370 K 0.3464, 0.5652; 375 K 0.2059, 0.3847; 380 K
  0.0827, 0.1762; end points 353.219 K and 383.746 K.
- (Corrected 2026-11-12: the crossing lies between x = 0.869 and 0.901, about 0.895, as the 7.4 checkers found; the original line follows.)
- Ethanol–water azeotrope (Kamihama): x = y between x = 0.901 (y = 0.900) and 0.914 (y = 0.912) at
  the minimum boiling temperature 351.26 K (78.11 °C). Activity coefficients γ_i = y_i p/(x_i p_i*)
  (p = 1.013 bar, ethanol p* from the WebBook Antoine fit, water p* from the IAPWS-95 table):
  x = 0.018: γ_E 5.339, γ_W 0.999; x = 0.147: 2.767, 1.041; x = 0.488: 1.259, 1.464; x = 0.901:
  1.006, 2.331; x = 0.972: 1.001, 2.546 (the fit's range ends at 366.63 K, so the x = 0.018 point
  at 368.18 K is a short extrapolation).
- NaCl–water: the eutectic molality 5.138 mol kg-1 is 23.093 mass% NaCl, at 252.15 K = −21.00 °C;
  the peritectic, 6.096 mol kg-1, is 26.268 mass%.
- Benzene–cyclohexane, ideal solubility curves ln x_i = −(ΔfusH_i/R)(1/T − 1/T_fus,i) with the
  registry ΔfusH: ideal eutectic 215.82 K at x_B = 0.2893, against the measured 232.11 K and 0.2709.
  The ideal curve is good near pure benzene (x_B = 0.9042: 272.25 against 272.50 K) and 15 K low at
  x_B = 0.349 (223.45 against 238.42 K): the mixture deviates positively from Raoult's law. A writer
  who plots the ideal curves beside the data should say so; it is not a data problem.
- Phenol–heptane: lever rule and tie lines need interpolation between the two branches; the
  branches at 305.6–306.0 K are x_phenol 0.137 and 0.830.

## 7.5 Real solutions and activities

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.NaCl.activity_osmotic_hamer_wu | m, φ, γ± of NaCl(aq) at 25 °C, 0.001–6.144 mol kg-1 | 30 rows (γ± 0.965 at 0.001, 0.779 at 0.1, 0.657 at 1.0) | mol kg-1, 1, 1 | Hamer and Wu, J. Phys. Chem. Ref. Data 1, 1047 (1972), Table 16, p. 1067 |
| species.H2O.debye_huckel_A_hamer_wu | documented A_m (log10, molality), 25 °C | 0.5108 | (kg mol-1)^(1/2) | same paper, p. 1050 |
| species.H2O.relative_permittivity_fernandez | ε_r and ρ at 0.101325 MPa: 273.15, 298.144, 300, 373.124 K | 78.4106 at 298.144 K (ρ 55.3447 mol L-1) | 1 | Fernández et al., J. Phys. Chem. Ref. Data 26, 1125 (1997), Table 12, p. 1149 (IAPWS R8-97) |
| species.H2O.debye_huckel_A_phi_fernandez | A_φ at 273.15, 298.144, 373.124 K | 0.37641, 0.39126, 0.45969 | (kg mol-1)^(1/2) | same, Table 17, p. 1157 |
| constants.epsilon_0 | vacuum permittivity | 8.8541878188 × 10^-12 | F m-1 | CODATA 2022 |
| constants.e, k_B, N_A (exist) | | | | CODATA 2022 |
| species.H2O.liquid_states_1bar (exists) | water density at 298.15 K, 1 bar | 55.344558 | mol L-1 | WebBook |

**Derivations checked.**
- A = (1/ln 10)(2π N_A ρ_w)^(1/2) [e²/(4π ε0 ε_r k_B T)]^(3/2), ρ_w in kg m-3: at 298.144 K
  (ε_r 78.4106, ρ_w 997.051 kg m-3) A = 0.50977 (kg mol-1)^(1/2), A_γ(ln) = 1.17379, A_φ =
  0.39126, identical to Fernández's Table 17; also at 273.15 K (0.37642 against 0.37641) and
  373.124 K (0.45969). So the stored ε_r, densities and constants are consistent. At exactly 298.15 K
  and 1 bar (registry density, ε_r 78.4084 from the IAPWS R8-97 equation coded in the scratch
  script, which reproduces Table 12's 78.4106 as 78.4107 and the release's check value 69.96 at
  323 K) A = 0.50978. Hamer and Wu's 1972 value 0.5108 rests on older constants and permittivity
  (0.2% higher); the text should use 0.5098 (or 0.510).
- Limiting law with A = 0.50977 against Hamer–Wu γ± of NaCl: m = 0.001: 0.9636 (table 0.965);
  0.005: 0.9204 (0.928); 0.01: 0.8892 (0.903); 0.05: 0.7692 (0.822); 0.1: 0.6899 (0.779); 0.5:
  0.4361 (0.681); 1.0: 0.3092 (0.657). The law holds within 0.002 at 0.001 mol kg-1 and fails badly
  above about 0.01 mol kg-1.

## Missing or uncertain

- **Benzene–toluene experimental T–x–y at 1 atm:** no open data set found; the Lee et al. set is
  isothermal p–x only (its y values are model results and were not stored). The 1 atm diagram is
  computed from Raoult's law with the WebBook vapor pressures; Lee's data show the pair is ideal
  within about 1%.
- **Phenol–water** (the requested classic pair): the critical evaluation (IUPAC-NIST Solubility Data
  Series 91, J. Phys. Chem. Ref. Data 40, 033102 (2011)) was not openly reachable (no NIST reprint),
  and no ThermoML binary phenol + water set was found. Phenol + heptane (UCST 327.3 K) is stored
  instead; hexane–nitrobenzene was not searched.
- **Seawater osmotic pressure as a printed number:** not found in an open source (Robinson 1954 and
  the MIT seawater correlations refused automated download; the USBR Desalting Handbook gives no
  number). It is derived (25.9 bar) from the documented osmotic-coefficient equation and its printed
  check value. The Dickson et al. guide is an expert-reviewed best-practice report (PICES), not a
  journal paper; its equation is Millero's (1974, book chapter).
- **SWRO operating pressure** rests on one sentence of an open mini-review that cites Khan et al.
  2018; it is a typical range, not a measurement.
- **Ethanol–water azeotrope:** no separately evaluated azeotrope point (Gmehling's azeotrope tables
  are not open); it is read off the Kamihama data (x ≈ 0.90–0.91, 351.26 K). ThermoML's combined
  uncertainties for this set are large (up to 1.8 K in T and 0.056 in y at the dilute end), so the
  data suit a diagram but not precise activity coefficients at x < 0.1.
- **Henry's law constants** carry only two significant figures (Sander's rounding); answers derived
  from them should have two.
- **Cyclohexane ΔfusH** has three significant figures and is a compilation value (Domalski and
  Hearing); the WebBook gives no more precise row.
- **Road-salt freezing-point curve** (freezing point against NaCl concentration below the eutectic)
  was not stored; only the eutectic and peritectic points are. Hamer–Wu φ with K_f gives the dilute
  part if needed.
- **MgSO4 or any 2:2 electrolyte:** not added (Hamer and Wu cover 1:1 salts only; the NIST 2:2
  evaluation was not searched). If 7.5 wants a 2:2 ionic-strength example, it needs a request.
- **Blood-plasma osmolality / dialysis** numbers: not sourced.
- **OIML temperature scale:** the 25 °C column is on IPTS-68 (298.144 K ITS-90); the 0.006 K
  difference changes densities by less than 0.002 kg m-3.

## New keys (for the merge)

New constant: constants.epsilon_0.

New materials keys (each added whole, with `_name`):
- materials.ethanol_water: density_25C_oiml, density_formula_oiml, vle_101kPa_kamihama
- materials.benzene_toluene: vle_isothermal_lee
- materials.benzene_cyclohexane: sle_tsuji, eutectic_tsuji
- materials.phenol_heptane: lle_matsuda, ucst_matsuda
- materials.seawater: osmotic_coefficient_millero, freezing_point_unesco, swro_feed_pressure

Properties added to existing species:
- species.H2O.relative_permittivity_fernandez, debye_huckel_A_phi_fernandez, debye_huckel_A_hamer_wu
- species.NaCl.activity_osmotic_hamer_wu, invariant_points_archer, molar_mass
- species.O2.henry_solubility_sander; species.N2.henry_solubility_sander;
  species.CO2.henry_solubility_sander
- species.C6H6.vapor_pressure_webbook
- species.C7H8.vapor_pressure_webbook, molar_mass
- species.C6H12.dHfus, molar_mass
- species.C2H5OH.liquid_density_298K_oiml

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-12): 21 top-level
items added (the 5 materials keys whole, 15 species properties and the constant), no conflicts.
