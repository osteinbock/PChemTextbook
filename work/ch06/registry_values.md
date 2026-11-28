# Chapter 6 registry values (Sections 6.1–6.4)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r06/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>`. 38 entries were added, all as new properties of
existing species or materials keys (no new species keys). A script compared every existing key with
a copy taken before the edit: none was changed or removed. The file was written with
`tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses, and loads through
`book/compute/registry.py` (executed unchanged with its root pointed at the sandbox). A trial
`registry_json.py merge` into a copy of the current book registry adds all 38 with no conflicts.
JSON drops trailing zeros (0.31080 is stored as 0.3108); the numbers are the source's exactly.

**Conventions (new; the orchestrator may want to add them to `_about`, which I did not change).**
- Equations from releases and papers are stored as their coefficients, one row per equation, with
  the equation's form in `unit` or in a `form` field (as `cp_shomate`). Check values printed in the
  same source are stored next to them (`melting_sublimation_check_values`), and compute scripts
  should reproduce them.
- WebBook fluid entropies and enthalpies are on the WebBook's default reference state (water: liquid
  u and s zero at the triple point, the IAPWS-95 convention shared with the IAPWS ice release;
  benzene: saturated liquid h and s zero at the normal boiling point). Absolute (third-law) molar
  entropies follow by anchoring at 298.15 K with the CODATA or WebBook `S_298_l` (derive notes).
- Surface tensions: water from IAPWS R1-76(2014); every other liquid from Jasper 1972 (one
  compilation), key `surface_tension_jasper`.
- Vapor pressures of organic liquids: WebBook Antoine parameters, key `antoine_webbook`
  (log10(p/bar) = A − B/(T + C)); water from the WebBook IAPWS-95 saturation table.

## 6.1 Phases and phase diagrams

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| standards.T_triple_water (exists) | triple point of water | 273.16 | K | ITS-90 |
| species.H2O.p_triple | triple-point pressure of water | 611.657 | Pa | IAPWS R14-08(2011), p. 4 |
| species.H2O.Tc, pc, rhoc (exist) | critical point of water | 647.096, 220.64, 17.873728 | K, bar, mol L-1 | WebBook (IAPWS-95) |
| species.H2O.melting_curve_iapws | melting pressure of ice Ih, III, V, VI, VII (Eqs. 1–5, 251.165–715 K) | 5 rows of coefficients | K, Pa or MPa | IAPWS R14-08(2011), p. 4 |
| species.H2O.ice_liquid_triple_points | Ih–III–L, III–V–L, V–VI–L, VI–VII–L | (251.165 K, 208.566 MPa), (256.164, 350.1), (273.31, 632.4), (355, 2216) | K, MPa | same, Table 1 |
| species.H2O.sublimation_curve_iapws | sublimation pressure of ice Ih (Eq. 6, 50–273.16 K) | 1 row of coefficients | K, Pa | same, p. 5 |
| species.H2O.melting_sublimation_check_values | Table 3 check values for Eqs. 1–6 | 6 rows | K, MPa | same, p. 7 |
| species.H2O.vapor_pressure_curve | p, h_l, h_v on the liquid–vapor curve, 275–645 K (5 K steps) | 75 rows | K, bar, kJ mol-1 | WebBook (IAPWS-95) |
| species.H2O.saturation_enthalpies (exists) | adds the triple-point row (273.16 K, 0.0061165439 bar) | | | WebBook |
| species.CO2.T_triple | triple point of CO2 | 216.592 ± 0.003 | K | Span and Wagner 1996, Eq. 3.1 |
| species.CO2.p_triple | | 0.51795 ± 0.00010 | MPa | same, Eq. 3.2 |
| species.CO2.Tc, pc, rhoc (exist) | critical point of CO2 | 304.1282, 73.773, 10.6249 | K, bar, mol L-1 | WebBook (Span–Wagner) |
| species.CO2.melting_curve_sw | p_m/p_t = 1 + a1(T/T_t − 1) + a2(T/T_t − 1)², a1 = 1955.5390, a2 = 2055.4593 | 1 row | K, MPa | same, Eq. 3.10, p. 1520 |
| species.CO2.sublimation_curve_sw | ln(p_sub/p_t) = (T_t/T)[a1 x + a2 x^1.9 + a3 x^2.9], x = 1 − T/T_t; a1 = −14.740846, a2 = 2.4327015, a3 = −5.3061778 | 1 row | K, MPa | same, Eq. 3.12, p. 1521 |
| species.CO2.T_sublimation_1atm | dry ice at 0.101325 MPa | 194.6857 ± 0.0030 | K | same, p. 1521 (Bedford et al.) |
| species.CO2.saturation_curve (exists) | vapor pressure, 220–304 K | 19 rows | K, bar | WebBook |
| species.CO2.saturation_at_triple_point | WebBook liquid–vapor row at 216.592 K | 5.1796434 bar | K, bar, mol L-1 | WebBook (Span–Wagner) |
| species.CO2.isotherms_near_critical | p, ρ at 305 K (60–100 bar, 2 bar steps) and 310 K (50–150 bar, 5 bar steps) | 21 + 21 rows | K, bar, mol L-1 | WebBook (Span–Wagner) |
| species.C.phase_diagram_key_points | carbon: G–D–L triple point 4100 ± 200 K, 12.5 ± 1 GPa (initial estimate); later 4400–4800 K; graphite melting maximum about 4600 K at 6–7 GPa; G–L–V triple point about 5000 K, 10 MPa; G–D line about 1.3 GPa at 0 K and 2 GPa at 500 K | 6 rows | K, GPa or MPa | Donadio et al. 2025 (arXiv) and Ghiringhelli et al. 2008 (arXiv preprint), both secondary |

**Derivations checked (scratch script, python -I, R = k_B N_A):**
- IAPWS melting curves: Eqs. 1–5 reproduce the Table 3 check values (138.268, 268.685, 479.640,
  1356.757, 6308.714 MPa against 138.268, 268.685, 479.640, 1356.76, 6308.71) and are continuous at
  the triple points (Ih/III 208.567 vs 208.566 MPa; III/V, V/VI, VI/VII equal). Eq. 1 at 101325 Pa
  gives 273.152519 K, the IAPWS ice release's normal melting point.
- IAPWS sublimation curve: 8.94735 × 10^-6 MPa at 230 K (check value 8.94735 × 10^-6); 611.6570 Pa
  at 273.16 K; 0.1626 Pa at 200 K, 76.013 Pa at 250 K. The slope at 250 K gives ΔsubH = 51.143
  kJ mol-1.
- CO2: sublimation equation solved for 0.101325 MPa gives 194.6855 K (the paper's own value);
  ΔsubH from its slope near 194.7 K is 25.871 kJ mol-1 (the Chapter 3 entry `CO2.dHsub`, Giauque and
  Egan, is 25.2 at 195 K). Melting slope at the triple point p_t a1/T_t = 4.6764 MPa K-1 (positive:
  the solid is denser than the liquid); melting pressure 16.719 MPa at 220 K, 182.08 MPa at 250 K,
  315.01 MPa at 270 K (the end of the fitted data; Michels' data reach 266 K). The WebBook's
  equation-of-state saturation pressure at 216.592 K (5.1796434 bar) and the paper's p_t (5.1795 bar)
  agree to 3 × 10^-5. p_t = 5.11 atm, so liquid CO2 does not exist at 1 atm.
- Supercritical CO2 (mass densities with M = 44.0095 g mol-1): at 305 K the density rises from 166 to
  752 kg m-3 between 60 and 100 bar, the steepest step between 74 and 76 bar (7.30 to 13.12 mol L-1);
  at 310 K from 116 to 803 kg m-3 between 50 and 150 bar, steepest between 80 and 85 bar.
- Carbon: the graphite–diamond line at 298.15 K from Chapter 5 (USGS data) is about 1.5 GPa,
  consistent with the Rossini–Jessup estimate (1.3 GPa at 0 K). The key points are approximate and
  are for a schematic diagram only.

## 6.2 When two phases coexist

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.ice_R10_density_gibbs | ice Ih: ρ and g at the triple point and at 101325 Pa | ρ = 916.7094922, 916.721463419 | kg m-3 | IAPWS R10-06(2009), Table 6, p. 12 |
| species.H2O.ice_R10_check_values (exists) | ice Ih: h, s, cp at the same two points | s = −1220.6943394, −1220.7693255 | J kg-1 K-1 | same |
| species.H2O.saturation_states_vs | liquid and vapor at the triple point and at 1.01325 bar: ρ_l, ρ_v, s_l, s_v | 2 rows | K, bar, mol L-1, J K-1 mol-1 | WebBook (IAPWS-95) |
| species.H2O.liquid_states_1bar | liquid at 273.16 K and 1.01325 bar; 293.15 K and 298.15 K at 1 bar: ρ, s | 3 rows | K, bar, mol L-1, J K-1 mol-1 | WebBook (IAPWS-95) |
| species.H2O.S_298_l (exists) | anchor for absolute entropies | 69.95 | J K-1 mol-1 | CODATA |
| species.C6H6.saturation_1atm_vs | benzene liquid and vapor at the normal boiling point | T = 353.21878 K | K, bar, mol L-1, J K-1 mol-1 | WebBook (Thol et al.) |
| species.C6H6.liquid_states_1bar | benzene liquid at 293.15 and 298.15 K, 1 bar: ρ, s | 2 rows | same | WebBook |
| species.C6H6.S_298_l, dHfus (exist) | anchor; fusion at 278.69 K | 173.26; 9.8663 | J K-1 mol-1; kJ mol-1 | WebBook |

**Derivations checked:**
- Water at the triple point: V_m(ice) = 19.6521, V_m(liquid) = 18.0190 cm3 mol-1, ΔfusV = −1.6331
  cm3 mol-1; ΔfusS = 21.9912 J K-1 mol-1; Clapeyron dp/dT = ΔfusS/ΔfusV = −13.4657 MPa K-1, against
  −13.4656 MPa K-1 from the derivative of the IAPWS melting equation (the two IAPWS data sets are
  consistent). At 1 atm: V_m(ice) = 19.6519, V_m(liquid, 273.16 K) = 18.0181 cm3 mol-1.
- Phase equilibrium check: the specific Gibbs energy of ice at the triple point (0.611784 J kg-1)
  equals that of the liquid from the WebBook h and s (0.611780 J kg-1).
- Absolute molar entropies (anchored at S°(l, 298.15 K) = 69.95; the WebBook liquid at 298.15 K,
  1 bar has s = 6.6152): liquid water 63.335 and ice 41.344 J K-1 mol-1 at the triple point (ice at
  1 atm 41.342); at the normal boiling point (373.1243 K) liquid 86.879 and vapor 195.827, so
  ΔvapS = 108.948. V_m at the boiling point: liquid 18.7979 cm3 mol-1, vapor 30.1432 L mol-1 (ideal
  gas RT/p = 30.6176). Clapeyron dp/dT at the boiling point 0.03617 bar K-1.
- Benzene at its normal boiling point (353.21878 K): V_m(liquid) = 95.973 cm3 mol-1, V_m(vapor) =
  28.001 L mol-1 (ideal 28.984), ΔvapS = 87.063, absolute S_m(liquid) = 197.276, S_m(vapor) = 284.340
  J K-1 mol-1. ΔfusS = 9866.3/278.69 = 35.402 J K-1 mol-1 (solid molar volume missing, see below).

## 6.3 Phase boundaries

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.vapor_pressure_curve | water, 275–645 K (with h_l, h_v) | 75 rows | K, bar | WebBook (IAPWS-95) |
| species.H2O.saturation_enthalpies (exists) | ΔvapH at 298.15 K and at the normal boiling point | 43.99, 40.65 (h_v − h_l) | kJ mol-1 | WebBook |
| species.C2H5OH.antoine_webbook | ethanol, 292.77–366.63 K: A, B, C | 5.24677, 1598.673, −46.424 | K, bar | WebBook (Ambrose and Sprake 1970) |
| species.C4H10O.antoine_webbook | diethyl ether, 250.04–328.57 K | 4.0220, 1062.64, −44.93 | K, bar | WebBook (Ambrose, Sprake et al. 1972) |
| species.C6H6.antoine_webbook | benzene, 287.70–354.07 K | 4.01814, 1203.835, −53.226 | K, bar | WebBook (Williamham, Taylor et al. 1945) |
| species.C2H5OH.dHvap_298 | ΔvapH° at 298.15 K | 42.46 | kJ mol-1 | WebBook (Majer and Svoboda 1985) |
| species.C4H10O.dHvap_298 | | 27.37 | kJ mol-1 | same |
| species.C6H6.dHvap_298 | | 33.92 | kJ mol-1 | same |
| species.C2H5OH, C4H10O, C6H6 .dHvap (exist) | ΔvapH at the normal boiling point | 38.56 (351.5 K), 26.52 (307.6 K), 30.72 (353.3 K) | kJ mol-1 | Majer and Svoboda |
| species.C4H10O.molar_mass | diethyl ether | 74.1216 | g mol-1 | WebBook |
| materials.us_standard_atmosphere.pressure_at_altitude | Z = 0, 1600, 3650, 8850 m: T, P, P/P0 | 1013.25, 835.27, 645.21, 314.92 mbar | m, K, mbar | USSA 1976, Table I (geometric), pp. 53, 55, 57 |
| species.H2O.melting_curve_iapws (6.1) | ice Ih melting pressure near 0 °C | Eq. 1 | | IAPWS R14-08(2011) |

**Derivations checked:**
- Water ΔvapH(T) = h_v − h_l: 44.976 kJ mol-1 at 275 K, 43.908 at 300 K, 41.722 at 350 K, 40.651 at
  the normal boiling point, 6.304 at 645 K. A straight-line fit of ln p against 1/T for 275–370 K (20
  rows) gives slope −5206.39 K, that is ΔvapH = 43.288 kJ mol-1, the average over the range.
- Antoine against other data: benzene Antoine vs WebBook fluid vapor pressures 280–350 K: −0.31% at
  280 K, −0.11 to −0.19% from 290 K up (fluid table not stored). Normal boiling points from the
  Antoine equations: ethanol 351.45 K, diethyl ether 309.51 K (the Ambrose set ends at 328.57 K),
  benzene 353.25 K. ΔvapH from the Antoine slope, RT² ln10 B/(T + C)²: ethanol 42.936 kJ mol-1 at
  298.15 K (5.7 K below the fit range; Majer–Svoboda 42.46) and 40.631 at Tb (Majer–Svoboda 38.56);
  ether 28.204 at 298.15 K (27.37) and 27.840 at 309.5 K (26.52 at 307.6 K); benzene 34.153 at
  298.15 K (33.92) and 31.950 at Tb (30.72). The Antoine slope includes the small nonideality of the
  vapor and is a few percent high; a text that compares the slope of a Clausius–Clapeyron plot with
  calorimetric ΔvapH should say so.
- Boiling point of water at altitude (interpolating ln p in 1/T in `vapor_pressure_curve`):
  sea level 373.13 K (99.98 °C), 1600 m (835.27 mbar) 367.80 K (94.65 °C), 3650 m (645.21 mbar)
  360.95 K (87.80 °C), 8850 m (314.92 mbar) 343.37 K (70.22 °C).
- USSA table against the layer formula in `_note` (with the registry's T0, p0, lapse rate, R*, g0′,
  dry-air molar mass): 835.24 mbar at H = 1600 m (table 835.27, because the table's H column is
  rounded; Z = 1600 m is H = 1599.6 m), 645.21 at H = 3648 m, 314.91 at H = 8838 m (table 314.92);
  temperatures agree within 0.003 K. This also confirms the constants of the existing entry.
- Ice-skating misconception (IAPWS Eq. 1): the melting point falls to 272.16 K at 13.10 MPa
  (131.0 bar), 271.16 K at 25.56 MPa, 270.16 K at 37.46 MPa (374.6 bar), 268.16 K at 59.88 MPa
  (598.8 bar), 263.16 K at 109.9 MPa (1099 bar); the slope at 0 °C is −13.47 MPa K-1, about
  −0.0074 K per bar. **Skate-blade contact area and the skater's mass are not registry data**: the
  writer chooses them as clearly stated, invented example values, and the compute script derives the
  pressure and the melting-point depression from them.

## 6.4 Drops, bubbles, and capillary rise

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.surface_tension_iapws | σ = B τ^μ (1 + b τ), τ = 1 − T/Tc; B, b, μ, Tc | 235.8, −0.625, 1.256, 647.096 | mN m-1, K | IAPWS R1-76(2014), p. 3 |
| species.H2O.surface_tension_table | experimental, uncertainty and calculated σ at 0.01, 10, 20, 25, 30, …, 100 °C | 12 rows (72.74 at 20 °C, 71.97 calc at 25 °C) | °C, mN m-1 | same, Table 1, p. 4 |
| species.C2H5OH.surface_tension_jasper | ethanol, 10–70 °C; a, b | 22.39 at 20 °C; a 24.05, b 0.0832 | °C, mN m-1 | Jasper 1972, Table 8, p. 852 |
| species.C6H6.surface_tension_jasper | benzene, 10–80 °C (no fit given) | 28.88 at 20 °C | °C, mN m-1 | same, Table 23, p. 873 |
| species.C6H14.surface_tension_jasper | n-hexane, 10–60 °C; a, b | 18.40 at 20 °C; a 20.44, b 0.1022 | °C, mN m-1 | same, Table 51.4, p. 914 |
| species.Hg.surface_tension_jasper | mercury, 5–200 °C; a, b; ± 2.0 | 486.5 at 20 °C, 485.5 at 25 °C; a 490.6, b 0.2049 | °C, mN m-1 | same, Table 60, p. 921 |
| species.H2O.contact_angle_clean_glass | water on clean glass | 0 | degree | NASA TN D-3705 (1966), p. 7 |
| species.Hg.contact_angle_glass | mercury on clean glass | 139 | degree | NASA TN D-3705 (1966), p. 1 |
| species.Hg.molar_mass | mercury | 200.59 | g mol-1 | WebBook |
| species.Hg.Vm_298_l (exists) | mercury | 14.822 | cm3 mol-1 | USGS Bulletin 2131 |
| species.H2O.liquid_states_1bar (6.2) | water density at 293.15 and 298.15 K | 55.40892, 55.344558 | mol L-1 | WebBook |
| species.C6H6.liquid_states_1bar (6.2) | benzene density at 293.15 K | 11.252018 | mol L-1 | WebBook |
| species.C6H14.liquid_density_293K_1bar | n-hexane density | 7.651642 | mol L-1 | WebBook (Thol et al. 2018) |
| species.C6H14.molar_mass | n-hexane | 86.1754 | g mol-1 | WebBook |
| standards.g_n (exists) | standard gravity | 9.80665 | m s-2 | CGPM |

Contact-angle convention (in both entries): the angle is measured through the liquid; 0° is
complete wetting (rise in a glass capillary), above 90° non-wetting (depression).

**Derivations checked:**
- IAPWS water: σ = 75.646 (273.16 K), 72.736 (293.15 K), 71.972 (298.15 K), 58.912 (373.15 K)
  mN m-1; dσ/dT at 298 K = −0.1542 mN m-1 K-1. The equation reproduces the stored calculated column
  within 0.005 mN m-1.
- Jasper fits: ethanol 22.386 at 20 °C, 21.970 at 25 °C (largest fit–table difference 0.004);
  n-hexane 18.396, 17.885 (0.012); mercury 486.502, 485.478 (0.049). Benzene has no fit; the mean of
  the 20 and 30 °C rows is 28.220 mN m-1 (for 25 °C).
- Densities: water 998.208 (293.15 K) and 997.049 kg m-3 (298.15 K); mercury 200.59/14.822 =
  13.5333 g cm-3 (298.15 K); n-hexane 659.38, benzene 878.92 kg m-3 (293.15 K).
- Capillary rise h = 2σ cos θ/(ρ g r), with an example radius r = 0.5 mm chosen here (not registry
  data): water at 20 °C (θ = 0) 29.72 mm; mercury at 25 °C (θ = 139°) −11.04 mm (depression).
- Laplace pressure 2σ/r and Kelvin ratio p/p* = exp(2σV_m/(rRT)) for water at 298.15 K
  (σ = 71.972 mN m-1, V_m = 18.0686 cm3 mol-1): r = 1 µm 1.439 × 10^5 Pa, 1.001050; 0.1 µm
  1.439 × 10^6 Pa, 1.010547; 10 nm 1.439 × 10^7 Pa, 1.110620; 1 nm 1.439 × 10^8 Pa, 2.855315.

## Missing or uncertain

- **Carbon phase diagram:** only secondary, open sources. The primary reviews (Bundy et al.,
  Carbon 34, 141 (1996); Bundy, Physica A 156, 169 (1989)) are paywalled, and Kennedy and Kennedy,
  J. Geophys. Res. 81, 2467 (1976), refused automated download (HTTP 403). The values in
  `C.phase_diagram_key_points` are quoted from Donadio et al. (arXiv 2025) and Ghiringhelli et al.
  (arXiv preprint of Mol. Phys. 2008), with the cited primary reference in each row. Use them for a
  schematic diagram marked as approximate. No graphite–diamond equilibrium line with numeric
  coefficients (Berman–Simon or Kennedy) was sourced.
- **Benzene solid molar volume** (for a solid–liquid μ comparison): no open documented source found
  in this run; **missing**. Water is fully covered for both transitions; benzene for liquid–vapor.
- **Ethanol density** (capillary rise of ethanol): still missing (not in the WebBook fluid system;
  see `work/ch05/registry_values.md`). Ethanol's surface tension is stored; a rise calculation needs a
  density. Diethyl ether surface tension was not added.
- **Site elevations** (Denver, La Paz, Everest summit) are not stored. The atmosphere rows are at round
  altitudes (1600, 3650, 8850 m), and the text should say "about".
- **Contact angles:** the water value is a cleanliness test ("zero solid-water-air contact angles"),
  not a precision measurement; the mercury value (139°) is a zero-gravity limit for one cleaned glass.
  Literature values for mercury on glass range from about 130° to 140°; write "about 140°".
- **Liquid water below 273.16 K:** the WebBook stops at 273.16 K, so the liquid at the normal melting
  point (273.152519 K) is represented by the 273.16 K, 1 atm row (difference 0.0075 K).
- **ΔvapH from Antoine slopes** comes out 1–5% above the calorimetric Majer–Svoboda values (see 6.3);
  this is expected, but a writer comparing them should not call the difference an error of the data.
- **USSA 1976 pages** were read from a scan without a text layer; the numbers checker should re-read
  printed pp. 53, 55 and 57 (PDF page = printed page + 14). The existing `_note` of
  `us_standard_atmosphere` says its table and equation numbers are unverified; the layer formula
  with its constants reproduces the new table rows (above).
- **Span–Wagner and Jasper** are scanned reprints with an OCR text layer; every number was read from
  the page image, not from the OCR text.

## New keys (for the merge)

No new species, materials or constants keys. Properties added to existing keys:

- species.H2O.vapor_pressure_curve, saturation_states_vs, liquid_states_1bar, ice_R10_density_gibbs,
  p_triple, melting_curve_iapws, ice_liquid_triple_points, sublimation_curve_iapws,
  melting_sublimation_check_values, surface_tension_iapws, surface_tension_table,
  contact_angle_clean_glass
- species.CO2.T_triple, p_triple, melting_curve_sw, sublimation_curve_sw, T_sublimation_1atm,
  saturation_at_triple_point, isotherms_near_critical
- species.C.phase_diagram_key_points
- species.C6H6.saturation_1atm_vs, liquid_states_1bar, antoine_webbook, dHvap_298,
  surface_tension_jasper
- species.C2H5OH.antoine_webbook, dHvap_298, surface_tension_jasper
- species.C4H10O.antoine_webbook, dHvap_298, molar_mass
- species.C6H14.molar_mass, liquid_density_293K_1bar, surface_tension_jasper
- species.Hg.molar_mass, surface_tension_jasper, contact_angle_glass
- materials.us_standard_atmosphere.pressure_at_altitude

`tools/registry_json.py merge` adds all 38 (trial merge into a copy of the book registry,
2026-11-12: 38 added, no conflicts).
