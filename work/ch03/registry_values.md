# Chapter 3 registry values (Sections 3.1–3.3)

Registry agent, 2026-11-12. All values are in `book/registry/data.json` with full source, conditions
and `retrieved: 2026-11-12`; this note lists them in short form. Paths are written
`species.<key>.<property>`. 77 entries were added; no existing key or value changed (checked by a
script against a copy taken before the edit). JSON drops trailing zeros (-285.830 is stored as
-285.83); the numbers are the source's exactly.

**Conventions (also in `_about`).** Species keys stay the plain formula, one key per substance, as
in Chapters 1 and 2 (ions: `H+`, `OH-`, `K+`, `Cl-`); a `_name` line gives the compound and CAS
number (C8H18 is n-octane, C4H10 n-butane, C6H12O6 alpha-D-glucose, C57H110O6 tristearin, C7H6O2
benzoic acid, C6H10 cyclohexene, C6H12 cyclohexane). The phase is in the property name:
`dHf_298_g`, `_l`, `_s`, `_aq`; `dHc_298_<phase>` is the standard combustion enthalpy to CO2(g)
and H2O(l). Elements in their reference states have no entry (zero by definition).

**Source ranking for formation enthalpies** (field `table_source` on each entry):
1. CODATA Key Values (Cox, Wagman, Medvedev 1989), where the species is a key value;
2. otherwise NIST-JANAF (Chase 1998), which agrees with CODATA within 0.2 kJ/mol where both exist
   (largest gap: CaO, -635.09 vs -634.92);
3. otherwise the WebBook's calorimetric value (organic compounds), with the paper named;
4. calcite: USGS Bulletin 2131 (Robie and Hemingway 1995), the only open source found.

Where the source measured a combustion enthalpy and gives no clean formation enthalpy (ethanol,
glucose, sucrose, tristearin, benzoic acid), the combustion enthalpy is stored and the formation
enthalpy is derived.

## 3.1 Enthalpies of physical and chemical change

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| standards.p_standard | standard pressure (exists) | 100000 | Pa | IUPAC Green Book |
| species.H2O.saturation_enthalpies | h_l, h_v of saturated water at 273.16 K (triple point), 298.15 K, 373.1243 K (1 atm), 373.15 K | table (4 rows) | kJ mol-1 | WebBook fluids, IAPWS-95 |
| species.H2O.ice_enthalpy_triple_point | specific enthalpy of ice Ih at 273.16 K, same reference as IAPWS-95 | -333444.253966 | J kg-1 | IAPWS R10-06(2009), Table 6 |
| species.N2.saturation_enthalpies | h_l, h_v at 1 atm (Tb 77.354995 K) | 1 row | kJ mol-1 | WebBook fluids (Span et al. 2000) |
| species.NH3.saturation_enthalpies | h_l, h_v at 1 atm (Tb 239.83432 K) | 1 row | kJ mol-1 | WebBook fluids (Gao et al.) |
| species.C6H6.saturation_enthalpies | h_l, h_v at 298.15 K and at 1 atm (Tb 353.21878 K) | 2 rows | kJ mol-1 | WebBook fluids (Thol et al.) |
| species.CH3OH.saturation_enthalpies | h_l, h_v at 298.15 K and at 1 atm (Tb 337.63238 K) | 2 rows | kJ mol-1 | WebBook fluids (de Reuck and Craven 1993) |
| species.C6H6.dHfus | enthalpy of fusion at T = 278.69 K | 9.8663 | kJ mol-1 | WebBook phase change, Oliver, Eaton et al. 1948 |
| species.C2H5OH.dHfus | enthalpy of fusion (crystal I to liquid) at T = 159.00 K | 4.931 | kJ mol-1 | WebBook phase change, Haida, Suga et al. 1977 |
| species.C2H5OH.dHvap | enthalpy of vaporization at T = 351.5 K (normal boiling point) | 38.56 | kJ mol-1 | WebBook phase change, Majer and Svoboda 1985 |
| species.CO2.dHsub | enthalpy of sublimation of dry ice at T = 195 K | 25.2 | kJ mol-1 | WebBook phase change, Giauque and Egan 1937 |
| species.I2.dHf_298_g | dHf of I2(g) = enthalpy of sublimation of iodine at 298.15 K | 62.42 | kJ mol-1 | CODATA |
| species.CO.dHf_298_g | for the Hess cycle C + 1/2 O2 -> CO | -110.53 | kJ mol-1 | CODATA |
| species.CH4.dHc_298_g_measured | measured combustion enthalpy of methane (for comparison) | -890.7 | kJ mol-1 | WebBook, Pittam and Pilcher 1972 |

The Hess cycle and the dH versus dU comparison also use species.CO2.dHf_298_g,
species.H2O.dHf_298_l and species.CH4.dHf_298_g (Section 3.2 table) and R = k_B N_A.

**Derivations checked (scratch script, python -I):**
- Hess cycle: dcH(C, graphite) = dHf(CO2) = -393.51; dcH(CO) = -282.98; dfH(CO) = -393.51 - (-282.98) = -110.53 kJ/mol.
- Water, dvapH = h_v - h_l: 45.0546 (273.16 K), 43.9875 (298.15 K), 40.6509 (373.1243 K, 1 atm), 40.6497 kJ/mol (373.15 K). Standard dvapH°(298.15) from CODATA, dHf(g) - dHf(l) = 44.004 kJ/mol (ideal-gas standard state versus saturated vapor; worth a sentence if both appear).
- Water, dfusH at the triple point = h_l(273.16 K) - h_ice x M = 6.0071 kJ/mol (333.44 J/g); dsubH at the triple point = dfusH + dvapH = 51.0618 kJ/mol. The WebBook lists no fusion enthalpy for water and its fluid equation stops at 273.16 K, so the fusion value is at 273.16 K, not 273.15 K (the difference is below the fourth digit).
- dvapH at 1 atm: N2 5.5796, NH3 23.3262, benzene 30.7524, methanol 35.2805 kJ/mol; at 298.15 K: benzene 33.8648 (CODATA-style check: dHf(g) - dHf(l) from Roux et al. = 33.90), methanol 37.4573 kJ/mol.
- dH versus dU: CH4 + 2 O2 -> CO2 + 2 H2O(l), dcH = -890.297 kJ/mol from formation enthalpies (measured: -890.7 ± 0.4), dn_gas = -2, dcU = dcH + 2RT = -885.339 kJ/mol (RT = 2.4790 kJ/mol at 298.15 K). Glucose: dn_gas = 0, so dcU = dcH.

## 3.2 Standard enthalpies of formation

All at T = 298.15 K, p° = 1 bar. Unit kJ mol-1.

| Registry path | Species | Value | Source (short) |
| --- | --- | --- | --- |
| species.H2O.dHf_298_l | H2O(l) | -285.830 ± 0.040 | CODATA |
| species.H2O.dHf_298_g | H2O(g) | -241.826 ± 0.040 | CODATA |
| species.CO2.dHf_298_g | CO2(g) | -393.51 ± 0.13 | CODATA |
| species.CO.dHf_298_g | CO(g) | -110.53 ± 0.17 | CODATA |
| species.NH3.dHf_298_g | NH3(g) | -45.94 ± 0.35 | CODATA |
| species.HCl.dHf_298_g | HCl(g) | -92.31 ± 0.10 | CODATA |
| species.SO2.dHf_298_g | SO2(g) | -296.81 ± 0.20 | CODATA |
| species.CaO.dHf_298_s | CaO(s) | -634.92 ± 0.90 | CODATA |
| species.Al2O3.dHf_298_s | Al2O3(s), corundum | -1675.7 ± 1.3 | CODATA |
| species.H.dHf_298_g | H(g) | 217.998 ± 0.006 | CODATA |
| species.C.dHf_298_g | C(g) | 716.68 ± 0.45 | CODATA |
| species.N.dHf_298_g | N(g) | 472.68 ± 0.40 | CODATA |
| species.O.dHf_298_g | O(g) | 249.18 ± 0.10 | CODATA |
| species.Cl.dHf_298_g | Cl(g) | 121.301 ± 0.008 | CODATA |
| species.CH4.dHf_298_g | CH4(g) | -74.873 | JANAF C-067 |
| species.C2H4.dHf_298_g | C2H4(g) | 52.467 | JANAF C-128 |
| species.C2H2.dHf_298_g | C2H2(g) | 226.731 | JANAF C-127 |
| species.NO.dHf_298_g | NO(g) | 90.291 | JANAF N-005 |
| species.NO2.dHf_298_g | NO2(g) | 33.095 | JANAF N-007 |
| species.N2O4.dHf_298_g | N2O4(g) | 9.079 | JANAF N-032 |
| species.O3.dHf_298_g | O3(g) | 142.674 | JANAF O-056 |
| species.H2O2.dHf_298_g | H2O2(g) | -136.106 | JANAF H-070 |
| species.NaCl.dHf_298_s | NaCl(s) | -411.120 | JANAF Cl-053 |
| species.Fe2O3.dHf_298_s | Fe2O3(s), hematite | -825.503 | JANAF Fe-030 |
| species.C2H6.dHf_298_g | C2H6(g) | -83.8 ± 0.3 | WebBook, Pittam and Pilcher 1972 |
| species.C3H8.dHf_298_g | C3H8(g) | -104.7 ± 0.50 | WebBook, Pittam and Pilcher 1972 |
| species.C4H10.dHf_298_g | n-C4H10(g) | -125.6 ± 0.67 | WebBook, Pittam and Pilcher 1972 |
| species.C8H18.dHf_298_l | n-octane(l) | -250.0 ± 0.84 | WebBook, Prosen and Rossini 1945 |
| species.C6H6.dHf_298_l | benzene(l) | 49.0 ± 0.9 | WebBook review, Roux et al. 2008 |
| species.C6H6.dHf_298_g | benzene(g) | 82.9 ± 0.9 | WebBook review, Roux et al. 2008 |
| species.CH3OH.dHf_298_l | methanol(l) | -239.5 ± 0.2 | WebBook, Chao and Rossini 1965 |
| species.C6H10.dHf_298_g | cyclohexene(g) | -4.32 ± 0.98 | WebBook, Steele, Chirico et al. 1996 |
| species.C6H12.dHf_298_g | cyclohexane(g) | -123.1 ± 0.79 | WebBook, Prosen, Johnson et al. 1946 |
| species.CaCO3.dHf_298_s | calcite | -1207.4 | USGS Bulletin 2131, p. 268 |
| species.C2H5OH.dHc_298_l | ethanol(l), combustion | -1367.6 ± 0.3 | WebBook, Chao and Rossini 1965 |
| species.C6H12O6.dHc_298_s | alpha-D-glucose(s), combustion | -2805.0 ± 1.3 | WebBook, Ponomarev and Migarskaya 1960 |
| species.C12H22O11.dHc_298_s | sucrose(s), combustion | -5643.4 ± 1.8 | WebBook, Ponomarev and Migarskaya 1960 |
| species.C57H110O6.dHc_298_s | tristearin(s), combustion | -35806.7 ± 1.8 | WebBook, Freedman, Bagby et al. 1989 |

Molar masses: existing registry entries (H2O, CO2, N2, O2, H2, CH4, NH3) plus new WebBook
"Molecular weight" entries (see Section 3.3 table). All registry molar masses are the WebBook's.

**Derived formation enthalpies** (x dHf(CO2) + (y/2) dHf(H2O, l) - dcH): ethanol(l) -276.91,
alpha-D-glucose(s) -1271.04, sucrose(s) -2222.85, tristearin(s) -2344.02, benzoic acid(s)
-385.19 kJ/mol. Methanol(g) = dHf(l) + dvapH(298.15 K) = -239.5 + 37.4573 = -202.04 kJ/mol.

**Derived combustion enthalpies** (kJ/mol, products CO2(g) and H2O(l)): ethane -1560.71 (WebBook
measured, same paper: -1560.7), propane -2219.15 (-2219.2), n-butane -2877.59 (-2877.5), n-octane(l)
-5470.55 (Prosen and Rossini measured -5470.71), ethylene -1411.15 (Rossini and Knowlton measured
-1411.20), acetylene -1299.58, benzene(l) -3267.55, methanol(l) -725.67 (Chao and Rossini measured
-725.7), methane -890.297 (measured -890.7 ± 0.4).

**Mean bond enthalpies** are not stored; they are derived from atomization enthalpies
(sum of atom dHf - dHf of the gas molecule). Atomization enthalpies (kJ/mol): CH4 1663.545,
C2H6 2825.148, C3H8 3998.724, C4H10 5172.300, C2H4 2252.885, C2H2 1642.625, H2O 927.002,
CO2 1608.550, NH3 1172.614, HCl 431.609, CH3OH(g) 2039.895, C6H6(g) 5525.168.

| Bond | Scheme A: C–H from methane | Scheme B: C–H and C–C from ethane plus the CH2 increment |
| --- | --- | --- |
| C–H | 415.9 (CH4/4) | 412.9 |
| C–C | 329.8 (ethane) | 347.8 |
| C=C | 589.3 (ethylene) | 601.3 |
| C≡C | 810.9 (acetylene) | 816.8 |
| C–O | 328.7 (methanol, with O–H) | 337.7 |
| O–H | 463.5 (H2O/2) | same |
| N–H | 390.9 (NH3/3) | same |
| C=O in CO2 | 804.3 (CO2/2) | same |
| H–H, O=O, N≡N, Cl–Cl, H–Cl | 436.0, 498.4, 945.4, 242.6, 431.6 | same |

C–H from methane (415.9) and O–H from water (463.5) reproduce the usual values. Scheme A then puts
all of ethane's extra stability into C–C (329.8, low against the familiar 348). Scheme B solves for
C–H and C–C together: ethane (6 C–H + C–C) and the CH2 increment from ethane to propane
(2 C–H + C–C = 1173.58 kJ/mol; the same increment, 1173.58, from propane to butane). It gives
412.9 and 347.8, close to the commonly quoted table values (about 413 and 348; quoted from
memory for comparison, not sourced here). The commonly quoted C=C (about 612), C≡C (about 837) and
C–O (about 358) are averages over many compounds and are not reproduced by one molecule; that is a
teachable limit, not an error. If the book prints a table of "usual" mean bond enthalpies, those
numbers need a source; the registry supports only the derived values above.

**Where bond enthalpies fail (benzene):** measured atomization enthalpy of benzene(g) 5525.2 kJ/mol;
Kekulé bond sum with scheme B (3 C–C + 3 C=C + 6 C–H) 5324.7, so benzene is 200.5 kJ/mol more stable
than the estimate. Hydrogenation (gas): cyclohexene -> cyclohexane -118.78 kJ/mol, three times that
-356.34, benzene -> cyclohexane -206.00, so the difference is 150.34 kJ/mol (the classic resonance
estimate). The bond estimate for hydrogenating one C=C (scheme B) is -136.3 kJ/mol against the
measured -118.78.

## 3.3 Calorimetry and the temperature dependence of reaction enthalpies

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C7H6O2.massic_energy_combustion_srm39j | energy evolved by benzoic acid under standard bomb conditions | 26434 ± 3 | J g-1 | NIST SRM 39j certificate |
| species.C7H6O2.dHc_298_s | standard combustion enthalpy of benzoic acid | -3226.87 ± 0.18 | kJ mol-1 | WebBook, Mosselman and Dekker 1969 |
| species.C7H6O2.molar_mass | benzoic acid | 122.1213 | g mol-1 | WebBook |
| species.H2O.cp_liquid_298K_1bar | Cp,m of liquid water, 298.15 K, 1 bar | 75.327579 | J K-1 mol-1 | WebBook fluids, IAPWS-95 |
| species.OH-.dHf_298_aq | OH-(aq) | -230.015 ± 0.040 | kJ mol-1 | CODATA |
| species.H+.dHf_298_aq | H+(aq), zero by convention | 0 | kJ mol-1 | CODATA |
| species.K+.dHf_298_aq | K+(aq) | -252.14 ± 0.08 | kJ mol-1 | CODATA |
| species.Cl-.dHf_298_aq | Cl-(aq) | -167.080 ± 0.10 | kJ mol-1 | CODATA |
| species.KCl.dHf_298_s | KCl(s) | -436.684 | kJ mol-1 | JANAF Cl-036 |
| species.KCl.molar_mass | KCl | 74.551 | g mol-1 | WebBook |
| species.H2.cp_shomate | Shomate A–E, 298–1000 K and 1000–2500 K | 2 sets | J K-1 mol-1 | WebBook (JANAF) |
| species.NH3.cp_shomate | Shomate A–E, 298–1400 K | 1 set | J K-1 mol-1 | WebBook (JANAF) |
| species.NH3.janaf_table | T, Cp, H(T) - H(298.15), dHf(T), 298.15–1000 K | 9 rows | mixed (see unit) | JANAF H-083 |
| species.H2O.janaf_table_gas | same for H2O(g) | 9 rows | mixed | JANAF H-064 |
| species.lysozyme.Tm | DSC midpoint, pH 2.5, 20% glycine buffer | 62 | °C | Seelig and Seelig 2023, DOI 10.3390/ijms24065457 |
| species.lysozyme.dH_unfold | two-state unfolding enthalpy ("typical for lysozyme") | 110 | kcal mol-1 | same, Figure 2 caption |
| species.lysozyme.dCp_unfold | heat capacity change of unfolding | 2.2 | kcal K-1 mol-1 | same, Figure 2 caption |
| species.lysozyme.Tm_interlab | IUPAC six-laboratory mean, pH 2.4 | 331.2 | K | Hinz and Schwarz 2001, DOI 10.1351/pac200173040745 |
| species.lysozyme.dH_unfold_interlab | IUPAC six-laboratory mean | 405 | kJ mol-1 | same |
| standards.cal_th | thermochemical calorie | 4.184 (exact) | J | IUPAC Green Book p. 137 |
| species.C3H8.molar_mass, C8H18, CH3OH, C2H5OH, C6H12O6, C12H22O11, C57H110O6 | molar masses for energy densities | 44.0956, 114.2285, 32.0419, 46.0684, 180.1559, 342.2965, 891.4797 | g mol-1 | WebBook |

Shomate data for N2, O2 and CO2 already exist (Chapter 2). The H2O(g) Shomate fit in the WebBook
starts at 500 K, so Cp of water vapor below 500 K comes from the JANAF table.

**Derivations checked:**
- Benzoic acid: -26434 J/g x 122.1213 g/mol = -3228.15 kJ/mol under bomb conditions; adding
  dn_gas RT (dn = 7 - 15/2 = -1/2) gives -3229.39 kJ/mol, against the standard-state -3226.87.
  The 2.5 kJ/mol (0.08%) gap is of the size expected for the Washburn correction from bomb to
  standard conditions, which the certificate cites but does not quantify; writers should quote the
  tabulated standard-state value rather than compute that correction.
- Specific heat capacity of liquid water: 75.327579 / 18.0153 = 4.1813 J K-1 g-1.
- Neutralization H+(aq) + OH-(aq) -> H2O(l): -285.830 + 230.015 = -55.815 kJ/mol (CODATA only).
- KCl(s) -> K+(aq) + Cl-(aq), infinite dilution: +17.464 kJ/mol (endothermic; CODATA ions with the JANAF solid).
- CaCO3 -> CaO + CO2: +178.97 kJ/mol (mixed sources: CODATA CaO and CO2, USGS calcite).
- Kirchhoff, N2 + 3 H2 -> 2 NH3, start 2 x CODATA dHf(NH3) = -91.88 kJ/mol, dCp(298.15 K) = -44.341 J K-1 mol-1:

  | T/K | Shomate integral | constant dCp(298) | 2 x JANAF dHf(T) |
  | --- | --- | --- | --- |
  | 400 | -96.16 | -96.40 | -96.082 |
  | 500 | -99.79 | -100.83 | -99.714 |
  | 700 | -105.32 | -109.70 | -105.236 |
  | 1000 | -110.10 | -123.00 | -110.026 |

  The constant 0.08 kJ/mol offset from JANAF is the CODATA (-45.94) versus JANAF (-45.898) start
  value; starting from JANAF's 298.15 K value removes it. Constant dCp works to 400 K and fails by
  13 kJ/mol at 1000 K, a good teaching contrast.
- Kirchhoff, H2 + 1/2 O2 -> H2O(g), constant dCp(298.15 K) = -9.939 J K-1 mol-1 (JANAF H2O Cp,
  Shomate H2 and O2): -242.838 at 400 K (JANAF -242.846), -243.832 at 500 K (-243.826), -248.801 at
  1000 K (-247.857).
- Energy densities, -dcH/M: methane 55.50, propane 50.33, n-octane 47.89, hydrogen 141.79 kJ/g
  (H2O(l) product, so higher heating values); ethanol 29.69 kJ/g (7.10 kcal/g), glucose 15.57 (3.72),
  sucrose 16.49 (3.94), tristearin 40.17 kJ/g (9.60 kcal/g). Food-label factors (4, 4, 9 kcal/g)
  are not in the registry; if a writer needs them, they need a source.
- Lysozyme two-state model (ln K = -(dH/R)(1/T - 1/Tm) + (dCp/R)[ln(T/Tm) + Tm/T - 1]): dH = 110 kcal/mol
  = 460.24 kJ/mol, dCp = 2.2 kcal/(mol K) = 9.2048 kJ/(mol K), Tm = 335.15 K. The paper's own fit with
  its weighted two-state model gives 107 kcal/mol and 2.27 kcal/(mol K) (in the `note`). The IUPAC
  interlaboratory mean (pH 2.4) is 331.2 K and 405 kJ/mol, consistent in size.

## Missing or uncertain

- **H2O2(l):** no formation enthalpy in CODATA, JANAF (gas only) or the WebBook; the only WebBook
  enthalpy of vaporization (48.5 kJ/mol at 320 K, Maass and Hiebert 1924) is too old to derive it
  from. H2O2(g) is stored instead.
- **Palmitic acid:** not added; tristearin covers "a fat". (The WebBook has palmitic-acid
  combustion data if a writer wants a fatty acid.)
- **Lysozyme heat-capacity change from the IUPAC report:** the full text sits behind a publisher
  browser check, so only the abstract values (Tm, dH) are stored; dCp comes from Seelig and Seelig 2023.
- **Ammonia and N2 enthalpies of fusion, NH4NO3 dissolution:** not stored (NH4NO3(s) is in neither
  CODATA, JANAF nor the WebBook); KCl dissolution and neutralization cover solution calorimetry.
- **ATcT** (atct.anl.gov) refused automated access (HTTP 403), so it could not serve as a cross-check.
- **Benzoic acid standard-state value:** the WebBook offers several modern calorimetric values
  within 1.2 kJ/mol; the stored one has the smallest stated uncertainty (choice explained in the entry).
- **Ethanol enthalpy of fusion:** WebBook entries range from 4.626 to 5.021 kJ/mol; the stored
  value (4.931, Haida et al. 1977) is the crystal I -> liquid transition.
- **CO2 enthalpy of sublimation:** the WebBook row (25.2 kJ/mol at 195 K) comes from vapor-pressure
  data, not direct calorimetry.

## Follow-up 2026-11-12: equation-of-state gas constants and page references

Editor-in-chief's decisions, applied by the registry agent; only fields were added, no values changed.

**`species.<X>.eos`** (reference as the WebBook fluid page names it; R read from NIST's teqp fluid
file, `mycp/dev/fluids/<Fluid>.json`, field `gas_constant`, matched by BibTeX key):

| Species | Equation | R / (J K-1 mol-1) | Caveat |
| --- | --- | --- | --- |
| N2 | Span et al. 2000 | 8.31451 | — |
| CO2 | Span and Wagner 1996 | 8.31451 | — |
| Ar | Tegeler et al. 1999 | 8.31451 | — |
| O2 | Schmidt and Wagner 1985 | 8.31434 | — |
| He | Ortiz-Vega et al. (WebBook: 2018 manuscript) | 8.3144598 | read for the published 2019 version; match to the WebBook version inferred |
| H2 | Leachman et al. 2009 | 8.314472 | 1.1 ppm from CODATA 2022, which contradicts the "within 0.4 ppm" remark in constants.R_reference_eos.check (flag) |
| CH4 | Setzmann and Wagner 1991 | 8.31451 | — |
| H2O | Wagner and Pruss 2002 (IAPWS-95) | 8.314371357587 | molar form of IAPWS-95's specific constant (8.314371357587/0.018015268 = 461.51805 J K-1 kg-1) |
| NH3 | Gao et al. (WebBook: 2018 manuscript) | 8.3144598 | read for the published 2020 version; match inferred |
| C6H6 | Thol et al., unpublished, similar to HTHP 2012 | 8.314472 | read for the 2012 equation |
| CH3OH | de Reuck and Craven 1993 | null | not found; teqp holds a different methanol equation |

Every entry sourced from the WebBook's Thermophysical Properties of Fluid Systems (72 entries across
these 11 species) now carries `eos_R_note`. constants.R_reference_eos is unchanged.

**`page_refs`:** standards.p_standard, bar, torr_per_atm and cal_th are "verified 2026-11-12" (Green
Book PDF opened; cited text found on printed pp. 48, 58, 62, 137, 138, 233). All materials.dry_air
and materials.us_standard_atmosphere entries that cite the U.S. Standard Atmosphere 1976 are
"unverified" (the local PDF has no usable text layer). dry_air.co2_mole_fraction_2025 (NOAA file)
and dry_air.pressure_everest_summit (journal abstract) cite no page, so they say so instead.
The string us_standard_atmosphere._note is not an entry and got no field.
