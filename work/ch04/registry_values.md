# Chapter 4 registry values (Sections 4.1–4.4)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r04/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>`. 113 entries were added (counting `_name` lines; 8
new species keys, 3 new materials keys). A script compared every existing key with a copy taken
before the edit: none was changed or removed. The file was written with `tools/registry_json.py`
`dump()`, parses, and loads through `compute/registry.py` (the sandbox copy, identical to
`book/compute/registry.py`). JSON drops trailing zeros (5.740 is stored as 5.74); the numbers are
the source's exactly.

**Conventions (new; the orchestrator may want to add them to `_about`, which I did not change).**
- Standard molar entropy at 298.15 K: `S_298_g`, `_l`, `_s`, `_aq`, the phase in the property name
  as for `dHf_298_<phase>`. Each entry has a `table_source`. The source ranking is the one used for
  formation enthalpies: CODATA Key Values, then NIST-JANAF, then the WebBook (calorimetric third-law
  values for organic compounds, with the paper named), then USGS Bulletin 2131 for calcite.
- Elements in their reference states now carry entropies (they are not zero): `C.S_298_s` is
  graphite, `I2.S_298_s` crystalline iodine, `S.S_298_s` rhombic sulfur, `Fe.S_298_s` alpha iron.
  Their `dHf` entries stay absent (zero by definition).
- Enthalpies of vaporization at the normal boiling point: `dHvap` with a `T` field, as
  `C2H5OH.dHvap` in Chapter 3.

## 4.1 Spontaneous change and molecular arrangements

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.k_B, constants.N_A | Boltzmann and Avogadro constants (exist) | 1.380649e-23, 6.02214076e23 | J K-1, mol-1 | SI defining constants |
| species.H2O.cp_liquid_triple_point | Cp,m of liquid water at 273.16 K | 76.022837 | J K-1 mol-1 | WebBook fluids (IAPWS-95), saturation |
| species.H2O.ice_R10_check_values | ice Ih h, s, cp at 273.16 K (611.657 Pa) and 273.152519 K (101325 Pa) | 2 rows (cp 2096.78431622 and 2096.71391024) | J kg-1, J kg-1 K-1 | IAPWS R10-06(2009), Table 6 |
| species.Cu.cp_298_s | Cp,m of copper | 24.442 | J K-1 mol-1 | JANAF Cu-001 |
| species.Cu.janaf_table | Cp and S of copper, 100–500 K | 6 rows | J K-1 mol-1 | JANAF Cu-001 |
| species.Cu.molar_mass | copper | 63.546 | g mol-1 | WebBook |

The freezing of supercooled water also uses species.H2O.saturation_enthalpies (h_liquid at
273.16 K) and species.H2O.ice_enthalpy_triple_point (Chapter 3).

**Derivations checked (scratch script, python -I, R = k_B N_A):**
- Ice Cp,m(273.16 K) = 2096.78431622 x 18.0153/1000 = 37.7742 J K-1 mol-1. dfusH(273.16 K) =
  6007.11 J/mol (Chapter 3 method). dfusS from the R10 ice entropy (-s, because the liquid's s is
  zero at the triple point on this reference) = 21.9912 J K-1 mol-1 = dfusH/Tt exactly, which
  confirms the two IAPWS data sets share one reference state.
- Freezing of supercooled water (path: warm the liquid to 273.16 K, freeze, cool the ice back;
  Cp of both phases taken constant at their 273.16 K values, because the WebBook has no liquid data
  below 273.16 K): at 263.15 K, dS_sys = -20.563, heat released 6390.0 J/mol, dS_surr = +24.283,
  dS_tot = +3.719 J K-1 mol-1; at 253.15 K, -19.081, 6772.5, +26.753, +7.671.
- Copper: c = 24.442/63.546 = 0.3846 J K-1 g-1. Two 1.00 mol copper blocks at 350 K and 300 K
  (constant Cp) end at 325.0 K with dS_tot = +0.1451 J K-1.
- R ln 2 = 5.7631 J K-1 mol-1 (isothermal doubling of an ideal gas's volume); k_B ln 2 =
  9.569930e-24 J K-1 per molecule.

## 4.2 Entropy changes in physical processes

Trouton table. Sources: the WebBook fluid system at 1 atm for the small molecules (N2, NH3, H2O
from Chapter 3; Ar, CH4, H2, He new), and Majer and Svoboda 1985 (IUPAC compilation, via the
WebBook) for every organic liquid, so that all organic rows come from one compilation.

| Registry path | Substance | Tb / K | dvapH / kJ mol-1 | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.saturation_enthalpies (exists) | N2 | 77.354995 | 5.5796 (h_v - h_l) | WebBook fluids (Span et al.) |
| species.Ar.saturation_enthalpies | Ar | 87.302136 | 6.4372 | WebBook fluids (Tegeler et al.) |
| species.CH4.saturation_enthalpies | CH4 | 111.66721 | 8.1951 | WebBook fluids (Setzmann and Wagner) |
| species.H2.saturation_enthalpies | H2 (normal) | 20.368909 | 0.9045 | WebBook fluids (Leachman et al.) |
| species.He.saturation_enthalpies | He | 4.2238068 | 0.0823 | WebBook fluids (Ortiz-Vega et al.) |
| species.NH3.saturation_enthalpies (exists) | NH3 | 239.83432 | 23.3262 | WebBook fluids (Gao et al.) |
| species.H2O.saturation_enthalpies (exists) | H2O | 373.1243 | 40.6509 | WebBook fluids (IAPWS-95) |
| species.C6H6.dHvap | benzene | 353.3 | 30.72 | Majer and Svoboda |
| species.C6H12.dHvap | cyclohexane | 353.9 | 29.97 | Majer and Svoboda |
| species.C6H14.dHvap | n-hexane | 341.9 | 28.85 | Majer and Svoboda |
| species.C7H8.dHvap | toluene | 383.8 | 33.18 | Majer and Svoboda |
| species.CCl4.dHvap | CCl4 | 349.9 | 29.82 | Majer and Svoboda |
| species.C4H10O.dHvap | diethyl ether | 307.6 | 26.52 | Majer and Svoboda |
| species.CH3OH.dHvap | methanol | 337.7 | 35.21 | Majer and Svoboda |
| species.C2H5OH.dHvap (exists) | ethanol | 351.5 | 38.56 | Majer and Svoboda |
| species.C2H4O2.dHvap | acetic acid | 391.1 | 23.7 | Majer and Svoboda |
| species.CH2O2.dHvap | formic acid | 373.8 | 22.69 | Majer and Svoboda |

The four new fluid entries also store s_liquid and s_vapor. Other 4.2 entries:

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.liquid_isobar_1atm | h, s, Cp of liquid water at 1.01325 bar, 275–370 K, 5 K steps | 20 rows | kJ mol-1, J K-1 mol-1 | WebBook fluids (IAPWS-95) |
| species.N2.janaf_table | Cp, S, H - H298 of N2, 298.15–1000 K | 9 rows | J K-1 mol-1, kJ mol-1 | JANAF N-023 |
| species.C7H16.dHfus | n-heptane, fusion at 182.56 K | 14.022 ± 0.014 | kJ mol-1 | Douglas et al. 1954 (J. Res. NBS) |
| species.C7H16.T_triple | n-heptane triple point | 182.56 ± 0.01 | K | same |

Existing data used: C6H6.dHfus and C2H5OH.dHfus (Chapter 3), water's dfusH (Chapter 3
derivation), cp_shomate for N2, O2, CO2, Ar, He, H2 (Chapter 2), H2O.cp_liquid_298K_1bar.

**Derivations checked:**
- Entropies of vaporization at Tb (1000 dvapH/Tb, J K-1 mol-1): N2 72.13, Ar 73.73, CH4 73.39,
  H2 44.41, He 19.49, NH3 97.26, H2O 108.95; benzene 86.95, cyclohexane 84.68, n-hexane 84.38,
  toluene 86.45, CCl4 85.22, diethyl ether 86.22; methanol 104.26, ethanol 109.70; acetic acid
  60.60, formic acid 60.70. For the four new fluids, s_vapor - s_liquid gives the same numbers
  (73.734, 73.389, 44.408, 19.487). Trouton's 10.5R = 87.30 J K-1 mol-1. The normal liquids lie at
  84–87; the cryogenic liquids lower (72–74), the quantum fluids H2 and He far lower; hydrogen-bonded
  liquids (NH3, water, alcohols) higher; the carboxylic acids far lower, because their vapor is
  largely dimers (note in the entries).
- Majer and Svoboda against the fluid data for the two liquids in both sources: benzene 30.72 vs
  30.7524 kJ/mol, methanol 35.21 vs 35.2805 kJ/mol (both within 0.2%).
- Entropies of fusion: water 21.99, benzene 35.40, ethanol 31.01, n-heptane 76.81 J K-1 mol-1.
- Heating liquid water 275 to 370 K at 1 atm: trapezoid integral of Cp/T over the table 22.3976,
  table s(370) - s(275) = 22.3961, constant Cp(298.15 K) x ln(370/275) = 22.3521 J K-1 mol-1. The
  constant-Cp shortcut is good to 0.2%.
- Heating N2 at 1 bar, 298.15 to 1000 K: integral of Cp/T with the Shomate fit 36.560, JANAF S(1000)
  - S(298.15) = 36.561, constant Cp(298.15) 35.245 J K-1 mol-1. Isothermal compression 1 to 10 bar:
  -R ln 10 = -19.145 J K-1 mol-1.

## 4.3 Heat engines and the Carnot cycle

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| materials.steam_power_plant_sc_pc.main_steam_temperature | steam into the turbine (and reheat) | 593 | degC | NETL Baseline Rev. 4a (2022), Case B12A, Exhibit 4-62 |
| ...main_steam_pressure | | 24.1 | MPa | same |
| ...condenser_pressure | | 50.8 (2 in. Hg) | mmHg | same |
| ...condenser_saturation_T | water saturation T at 6772.8 Pa | 311.53655 | K | WebBook fluids (IAPWS-95) |
| ...cooling_water_inlet_temperature, ..._outlet_temperature | condenser cooling water | 16, 27 | degC | same NETL exhibit |
| ...net_efficiency_hhv | net plant efficiency, HHV basis | 40.2 | percent | NETL, Section 4.3.4, p. 466 |
| materials.us_power_fleet_2025.heat_rate_coal, _natural_gas, _nuclear, _petroleum | US fleet average heat rates, 2025 | 10647, 7781, 10443, 10969 | Btu kWh-1 | EIA Electric Power Annual 2025, Table 8.1 |
| materials.us_power_fleet_2025.btu_per_kwh | heat equivalent of 1 kWh | 3412 | Btu kWh-1 | EIA FAQ "efficiency of power plants" |
| materials.heat_pump_field_trial.spf_air_source | air-source heat pumps, seasonal performance factor (range 2.3–4.3) | 3.1 | 1 | Fraunhofer ISE "WP Monitor", 2012–2013 |
| materials.heat_pump_field_trial.spf_ground_source | ground-source (range 3.0–5.4) | 4.0 | 1 | same |

**Derivations checked:**
- Supercritical coal plant: Th = 593 + 273.15 = 866.15 K, Tc = 311.537 K (condensing steam), Carnot
  limit 1 - Tc/Th = 0.6403; actual net HHV efficiency 0.402, that is 63% of the Carnot limit. With
  the cooling-water inlet (16 °C) as Tc the limit would be 0.6662. The condenser pressure converts
  with 1 mmHg = 101325/760 Pa to 6772.78 Pa.
- US fleet, 2025 (3412/heat rate): coal 0.3205, natural gas 0.4385 (mostly combined cycle),
  nuclear 0.3267, petroleum 0.3111.
- Heat pumps: the field SPF (3.1 air, 4.0 ground) is a seasonal average of the coefficient of
  performance. The source gives no reservoir temperatures, so any Carnot COP, Th/(Th - Tc), needs
  temperatures that the writer chooses and states.

## 4.4 Entropy at absolute zero and above

Standard molar entropies at 298.15 K, p° = 1 bar (J K-1 mol-1):

| Registry path | Species | S° | Source |
| --- | --- | --- | --- |
| species.H2O.S_298_l / _g | H2O(l), H2O(g) | 69.95 ± 0.03 / 188.835 ± 0.010 | CODATA |
| species.CO2.S_298_g | CO2 | 213.785 ± 0.010 | CODATA |
| species.CO.S_298_g | CO | 197.660 ± 0.004 | CODATA |
| species.NH3.S_298_g | NH3 | 192.77 ± 0.05 | CODATA |
| species.HCl.S_298_g | HCl | 186.902 ± 0.005 | CODATA |
| species.SO2.S_298_g | SO2 | 248.223 ± 0.050 | CODATA |
| species.CaO.S_298_s | CaO | 38.1 ± 0.4 | CODATA |
| species.Al2O3.S_298_s | Al2O3, corundum | 50.92 ± 0.10 | CODATA |
| species.H.S_298_g, C.S_298_g, N.S_298_g, O.S_298_g, Cl.S_298_g | atoms | 114.717, 158.100, 153.301, 161.059, 165.190 | CODATA |
| species.I2.S_298_s / _g | I2(cr), I2(g) | 116.14 ± 0.30 / 260.687 ± 0.005 | CODATA |
| species.H+.S_298_aq, OH-, K+, Cl- | ions (aq) | 0 (convention), -10.90, 101.20, 56.60 | CODATA |
| species.H2, O2, N2, Cl2 .S_298_g | elements, gas | 130.680, 205.152, 191.609, 223.081 | CODATA |
| species.C.S_298_s | graphite | 5.74 ± 0.10 | CODATA |
| species.S, Ca, Al, Na, K, Cu .S_298_s | elements, crystal | 32.054, 41.59, 28.30, 51.30, 64.68, 33.15 | CODATA |
| species.Ar, He, Ne .S_298_g | noble gases | 154.846, 126.153, 146.328 | CODATA |
| species.CH4.S_298_g | CH4 | 186.251 | JANAF C-067 |
| species.C2H4.S_298_g | C2H4 | 219.330 | JANAF C-128 |
| species.C2H2.S_298_g | C2H2 | 200.958 | JANAF C-127 |
| species.NO.S_298_g | NO | 210.758 | JANAF N-005 |
| species.NO2.S_298_g | NO2 | 240.034 | JANAF N-007 |
| species.N2O4.S_298_g | N2O4 | 304.376 | JANAF N-032 |
| species.O3.S_298_g | O3 | 238.932 | JANAF O-056 |
| species.H2O2.S_298_g | H2O2(g) | 232.991 | JANAF H-070 |
| species.NaCl.S_298_s | NaCl | 72.115 | JANAF Cl-053 |
| species.KCl.S_298_s | KCl | 82.554 | JANAF Cl-036 |
| species.Fe2O3.S_298_s | hematite | 87.400 | JANAF Fe-030 |
| species.Fe.S_298_s | alpha iron | 27.321 | JANAF Fe-003 |
| species.C6H6.S_298_l | benzene(l) | 173.26 | WebBook, Oliver, Eaton et al. 1948 |
| species.CH3OH.S_298_l | methanol(l) | 127.19 | WebBook, Carlson and Westrum 1971 |
| species.C2H5OH.S_298_l | ethanol(l) | 159.86 | WebBook, Haida, Suga et al. 1977 |
| species.C8H18.S_298_l | n-octane(l) | 361.20 | WebBook, Finke, Gross et al. 1954 |
| species.C6H12O6.S_298_s | alpha-D-glucose | 209.19 | WebBook, Boerio-Goates 1991 |
| species.C12H22O11.S_298_s | sucrose | 392.40 | WebBook, Putnam and Boerio-Goates 1993 |
| species.C7H6O2.S_298_s | benzoic acid | 167.59 | WebBook, Furukawa, McCoskey et al. 1951 |
| species.C6H12.S_298_g | cyclohexane(g) | 298.19 | WebBook, Beckett 1947 (statistical) |
| species.C6H10.S_298_g | cyclohexene(g) | 310.45 | WebBook, Beckett 1948 (statistical) |
| species.CaCO3.S_298_s | calcite | 91.71 | USGS Bulletin 2131, p. 268 |
| species.C7H16.S_298_l | n-heptane(l) | 327.98 (at 298.16 K, 1948 scale) | Douglas et al. 1954; also on the WebBook |

Third-law data for n-heptane (J. Res. NBS 53, 139 (1954), DOI 10.6028/jres.053.017, open PDF):

| Registry path | What | Value | Unit |
| --- | --- | --- | --- |
| species.C7H16.heat_capacity_crystal | T, Cp, H - E0, S of the crystal, 0–182.562 K (5 K steps) | 38 rows | K, J K-1 mol-1, J mol-1 |
| species.C7H16.heat_capacity_liquid | same for the liquid, 182.562–300 K | 26 rows | same |
| species.C7H16.debye_low_T | Csat = 60 D(138.15/T) below 20 K (paper's Eq. 3) | C_coeff 60, theta_D 138.15 | J K-1 mol-1, K |
| species.C7H16.dHfus, T_triple, molar_mass | see 4.2; molar mass | 14.022, 182.56, 100.2019 | kJ mol-1, K, g mol-1 |

Residual entropy:

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.ice_zero_point_entropy | zero-point (residual) entropy of ice Ih | 189.13 | J kg-1 K-1 | IAPWS R10-06(2009), Table 2 and Eq. (3), citing Pauling 1935 and Nagle 1966 |
| species.CO.S_298_g | spectroscopic (statistical) entropy of CO(g), against which a calorimetric value would be compared | 197.660 | J K-1 mol-1 | CODATA |

**Derivations checked:**
- n-heptane, transcription: the table was read from the page image (p. 149). Row-to-row changes
  of H and S agree with the trapezoid integrals of Cp and Cp/T within 1% for every row above 20 K;
  the jump in H at the triple point (14,430 to 28,452 J/mol) equals the stated dfusH, 14,022 J/mol;
  the Debye fit reproduces the table's 5, 10, 15, 20 K values (0.2217, 1.7699, 5.7180, 11.8046
  against 0.222, 1.770, 5.718, 11.80), which also fixes the meaning of Eq. 3 (D normalized to 1 at
  high T, so the "60" is in J K-1 mol-1).
- n-heptane, third-law sum to 298.16 K: below 20 K 4.410 (table, Debye function) or 4.729 with the
  pure T^3 law (a = 1.77332e-3 J K-4 mol-1; the T^3 law overshoots because 20 K is not yet far below
  theta_D/10); crystal 20 K to Ttp 144.704 (trapezoid, 5 K grid) or 144.765 (Simpson to 180 K plus
  trapezoid); fusion 14022/182.562 = 76.807; liquid to 298.16 K 102.008. Totals: 328.25 (T^3 law +
  trapezoid), 327.99 (table S(20 K) + Simpson), against the tabulated 327.98 and the WebBook's other
  values (328.57, 328.86). Shares: below 20 K 1.3%, crystal 44.1%, fusion 23.4%, liquid 31.1%.
- Ice: 189.13 J kg-1 K-1 x 18.0153 g/mol = 3.4072 J K-1 mol-1; Pauling's R ln(3/2) = 3.3712.
  R ln 2 (CO, two orientations) = 5.7631 J K-1 mol-1.
- Standard reaction entropies at 298.15 K (J K-1 mol-1), for the Chapter 3 reactions:
  CH4 + 2 O2 -> CO2 + 2 H2O(l) -242.870; N2 + 3 H2 -> 2 NH3 -198.109; H2 + 1/2 O2 -> H2O(l)
  -163.306, -> H2O(g) -44.421; CaCO3 -> CaO + CO2 +160.175 (USGS calcite with CODATA); glucose(s) +
  6 O2 -> 6 CO2 + 6 H2O(l) +262.308; 2 Al + Fe2O3 -> Al2O3 + 2 Fe -38.438; 2 NO2 -> N2O4 -175.692;
  H2O(l) -> H2O(g) +118.885; cyclohexene(g) + H2 -> cyclohexane(g) -142.940; C(gr) + O2 -> CO2
  +2.893; ethanol(l) + 3 O2 -> 2 CO2 + 3 H2O(l) -137.896; KCl(s) -> K+(aq) + Cl-(aq) +75.246;
  H+(aq) + OH-(aq) -> H2O(l) +80.850; Na(s) + 1/2 Cl2 -> NaCl(s) -90.725. Reactions mixing CODATA,
  JANAF and WebBook values are internally consistent to well below 1 J K-1 mol-1 for these species,
  but say "mixed sources" in a table note if one is printed.

## Missing or uncertain

- **Calorimetric entropy of CO** (Clayton and Giauque, J. Am. Chem. Soc. 54, 2610 (1932), DOI
  10.1021/ja01346a004): behind the ACS paywall; no open source with the number was found (Rossini,
  J. Res. NBS 22, 407 (1939) gives only the spectroscopic value). The registry holds the
  spectroscopic side (CODATA S°) and the model value R ln 2 follows from R; the measured residual
  entropy of CO is **missing**. An editor with library access could add it.
- **Calorimetric residual entropy of ice** (Giauque and Stout, J. Am. Chem. Soc. 58, 1144 (1936),
  DOI 10.1021/ja01298a023): paywalled, **missing**. The IAPWS zero-point entropy (theory: Pauling,
  Nagle) is stored instead.
- **S° of ethane, propane, n-butane, benzene, methanol (gases) and tristearin:** the WebBook gives no
  S°gas for them. Open sources exist (Chao, Wilhoit and Hall, J. Phys. Chem. Ref. Data 2, 427 (1973),
  DOI 10.1063/1.3253123; Chen, Wilhoit and Zwolinski, J. Phys. Chem. Ref. Data 4, 859 (1975), DOI
  10.1063/1.555526; both as free reprints on srd.nist.gov/jpcrdreprint), but in cal and at 1 atm,
  from scanned tables; not transcribed. Tristearin's WebBook entropy is listed as a liquid with a
  crystal comment, so it was left out. Alkane combustion entropies therefore cannot be computed yet.
- **Refrigerator COP:** no documented open source found; **missing**. The heat-pump field data
  cover the reversed cycle. Reservoir temperatures for the heat pumps are not in the source. The
  Staffell et al. review (Energy Environ. Sci. 2012) refused automated access (HTTP 403).
- **EIA heat rates:** the table does not say whether they are on a higher- or lower-heating-value
  basis; the 3412 Btu/kWh factor is EIA's rounded value.
- **Supercooled water:** no Cp of liquid water below 273.16 K in the WebBook; the 4.1 example must
  use constant Cp from the triple-point values (said in the entry).
- **n-heptane:** values read from a scanned page (p. 149) and checked numerically; the numbers
  checker should re-read the page. Temperatures are on the 1948 scale (298.16 K = 25 °C).
- **Calcite S°:** read from the OCR text layer of a scanned USGS page; 91.71 (p. 268) agrees with
  the summary table's 91.7 ± 0.2.
- **Cyclohexane and cyclohexene gas S°:** statistical values (Beckett 1947, 1948), not calorimetric.
- **NETL plant:** a reference design (2022), not an operating plant; NETL says its conditions
  represent commercial ultra-supercritical plants. Page numbers are the report's printed numbers.

## New keys (for the merge)

New species keys: Cl2, S, Ca, Al, Na, K, Cu, Fe, C7H16, C6H14, C7H8, CCl4, C4H10O, C2H4O2, CH2O2
(each with a `_name`). New materials keys: steam_power_plant_sc_pc (with `_note`),
us_power_fleet_2025, heat_pump_field_trial.

Properties added:

- S_298_*: species.H2O.S_298_l, H2O.S_298_g, CO2.S_298_g, CO.S_298_g, NH3.S_298_g, HCl.S_298_g,
  SO2.S_298_g, CaO.S_298_s, Al2O3.S_298_s, H.S_298_g, C.S_298_g, C.S_298_s, N.S_298_g, O.S_298_g,
  Cl.S_298_g, I2.S_298_s, I2.S_298_g, OH-.S_298_aq, K+.S_298_aq, Cl-.S_298_aq, H+.S_298_aq,
  H2.S_298_g, O2.S_298_g, N2.S_298_g, Cl2.S_298_g, S.S_298_s, Ca.S_298_s, Al.S_298_s, Na.S_298_s,
  K.S_298_s, Cu.S_298_s, Ar.S_298_g, He.S_298_g, Ne.S_298_g, CH4.S_298_g, C2H4.S_298_g,
  C2H2.S_298_g, NO.S_298_g, NO2.S_298_g, N2O4.S_298_g, O3.S_298_g, H2O2.S_298_g, NaCl.S_298_s,
  KCl.S_298_s, Fe2O3.S_298_s, Fe.S_298_s, C6H6.S_298_l, CH3OH.S_298_l, C2H5OH.S_298_l,
  C8H18.S_298_l, C6H12O6.S_298_s, C12H22O11.S_298_s, C7H6O2.S_298_s, C6H12.S_298_g, C6H10.S_298_g,
  CaCO3.S_298_s, C7H16.S_298_l
- n-heptane: species.C7H16.heat_capacity_crystal, heat_capacity_liquid, debye_low_T, T_triple,
  dHfus, molar_mass
- water: species.H2O.ice_zero_point_entropy, ice_R10_check_values, cp_liquid_triple_point,
  liquid_isobar_1atm
- copper: species.Cu.cp_298_s, Cu.janaf_table, Cu.molar_mass
- vaporization: species.C6H6.dHvap, C6H12.dHvap, C6H14.dHvap, C7H8.dHvap, CH3OH.dHvap,
  CCl4.dHvap, C4H10O.dHvap, C2H4O2.dHvap, CH2O2.dHvap; species.Ar.saturation_enthalpies,
  CH4.saturation_enthalpies, H2.saturation_enthalpies, He.saturation_enthalpies
- species.N2.janaf_table
- materials.steam_power_plant_sc_pc.main_steam_temperature, main_steam_pressure,
  condenser_pressure, cooling_water_inlet_temperature, cooling_water_outlet_temperature,
  net_efficiency_hhv, condenser_saturation_T
- materials.us_power_fleet_2025.heat_rate_coal, heat_rate_natural_gas, heat_rate_nuclear,
  heat_rate_petroleum, btu_per_kwh
- materials.heat_pump_field_trial.spf_air_source, spf_ground_source

`tools/registry_json.py merge` adds all of these, because none exists in the book registry at the
property level (new species and materials keys are added whole).
