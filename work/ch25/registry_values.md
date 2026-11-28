# Part V registry values (Chapters 25–27, Sections 25.1–27.2)

Registry agent, 2026-11-15. All values are in the sandbox copy `sandboxes/r25/registry/data.json` with full source,
conditions, `added_by` and `retrieved: 2026-11-15`; this note lists them in short form. 34 entries were added (33 for the
merge, because the three HD properties sit under one new key): 1 `standards`, 1 `nuclides` key, 22 `species` entries
(new keys Kr, Xe, CD4, HD; new properties on N2, H2, D2, H2O, CO, Cl, I, Cl2, I2), 2 `materials` keys, 3 `kinetics`
entries and 7 `history` keys. A script compared every existing key with a copy taken before the edit: none was changed
or removed. The file was written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses with
`python -I`, and loads through `book/compute/registry.py` (executed unchanged, root pointed at the sandbox). A trial
`registry_json.merge` into a copy of the book registry reported no conflicts.

**Reused, not stored again:** `constants.{k_B, h, c, N_A, m_u}`; `standards.p_standard`; `nuclides.{H-1, H-2, N-14,
O-16, Cl-35, I-127}.relative_atomic_mass` and `spin_parity_nubase2020`; `species.*.diatomic_constants_X_huber_herzberg`
(H2, D2, N2, O2, CO, HCl, HF, F2, Cl2, I2); `species.O2.electronic_states_huber_herzberg`; `species.{CO2, CH4,
H2O}.vibrational_frequencies_cccbdb`; `species.{CO2, CH4, NH3}.rotational_constants_cccbdb`; `species.*.S_298_g` (He,
Ne, Ar, N2, CO, CO2, HCl, H2O, Cl2, I2); `species.*.molar_mass` (He, Ne, Ar, N2, H2); `species.{He, H2}.
saturation_enthalpies`; `species.{I, I2, Cl, H, O}.dHf_0_g_cccbdb`; `species.I2.janaf_gibbs_table_gas`;
`species.N2.janaf_table`; `species.CO.janaf_gibbs_table`; `species.H2O.ice_residual_entropy_measured`;
`species.Ar.cv_298K_1bar`; `kinetics.collision_parameters.lennard_jones_svehla`; `kinetics.{OH_CH4, F_H2, F_CH4}`;
`kinetics.{sucrose_hydrolysis, soybean_lipoxygenase}`; `history.{giauque-co-residual, pauling-ice-1935,
giauque-stout-ice-1936, einstein-heat-capacity-1907}`.

**Conventions.** One source per table: diatomic constants and zero-point energies from Huber and Herzberg (WebBook);
gas-phase thermochemical tables from NIST-JANAF (whole tables 0–6000 K, with the Gibbs-energy function gef =
−[G − H(298.15 K)]/T, nulls where JANAF prints INFINITE); noble-gas entropies from CODATA Key Values (as Ar, He, Ne);
atomic levels from NIST ASD 5.12 (as He, Ne); polyatomic constants from CCCBDB experimental pages; the OH + CH4/CD4 pair
and the ethane isotope effect from one review (Atkinson 2003), so their ratio is consistent. Values are copied with
the digits printed; WebBook digits printed small (less certain) are kept. Wavenumbers in cm⁻¹, bond lengths in Å as
printed (convert to nm in the scripts). The halogen and noble-gas keys follow the plain-formula rule; `deutetrabenazine`
and `flat_flame_ch4_air` are `materials` keys.

Checks: scratch scripts `r25reg_add.py`, `r25reg_check.py`, `r25reg_check2.py` and `r25reg_verify.py` (python -I) in
the session scratch folder.

## 25.1 The Boltzmann distribution

| Registry path | What | Source (short) |
| --- | --- | --- |
| history.boltzmann-1877-counting | Boltzmann 1877: entropy identified with the probability of a state, found by counting arrangements | Wiener Berichte 76, 373–435 (1877); Sharp and Matschinsky translation, Entropy 17, 1971 (2015) (metadata only); Uffink, SEP §4 |
| history.boltzmann-tombstone | S = k log W engraved on his tombstone; Boltzmann never wrote it in this form | Uffink, Stanford Encyclopedia of Philosophy (rev. 2024), opening paragraph |

## 25.2 The molecular partition function

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.Cl.energy_levels_asd | Cl 3p⁵ ²P°3/2 (ground), ²P°1/2; lowest 4s level | 0; 882.3515; 71958.363 | cm⁻¹ | NIST ASD 5.12 (Radziemski and Kaufman 1969) |
| species.I.energy_levels_asd | I 5p⁵ ²P°3/2, ²P°1/2; lowest 6s level | 0; 7602.9762; 54633.2819 | cm⁻¹ | NIST ASD 5.12 (Kramida 2024 data set) |
| materials.flat_flame_ch4_air.cars_temperatures_dlr | stoichiometric CH4/air flat flames, T_ad and CARS T (flames 3, 8, 17, 22) | T_ad 2226; T_CARS 1790, 1886, 2009, 2100 (±2.5%) | K | DLR validation data page |

**Derivations checked.** hc/k_B = 1.438777 K cm (from stored constants). Cl splitting 1269.5 K: q_E = 4.0283 at
298.15 K (upper level 0.70%), 5.0927 at 2100 K (21.5%). I splitting 10939 K: q_E = 4.0000 at 298.15 K, 4.0109 at 2100 K
(upper level 0.27%). So the worked example works best with Cl (or with I at a flame temperature for a small fraction).

## 25.3 Translation and rotation

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.rotational_constants_cccbdb | A, B, C | 27.877, 14.512, 9.285 | cm⁻¹ | CCCBDB (Herzberg 1966) |
| species.H2.ortho_para_equilibrium_wsb1948 | equilibrium % para-H2, 10–500 K (21 rows) | e.g. 99.789 at 20.39 K; 25.075 at 298.16 K | % | Woolley, Scott and Brickwedde, J. Res. NBS 41, 379 (1948), Table 12 |
| species.H2.ortho_para_conversion_liquid_wsb1948 | uncatalyzed self-conversion: k1 (liquid, solid); vapor-pressure rise of liquid n-H2 | 0.0114; 0.019; 0.23 | h⁻¹; h⁻¹; mm Hg h⁻¹ | same, pp. 455–456 |

**Derivations checked.** The equilibrium para fraction computed from the Huber–Herzberg H2 constants (B0 = B_e − α_e/2,
D̃ included, J ≤ 19) reproduces every row of Table 12 to 0.005 percentage points (for example 97.022 against 97.021 at
30 K, 25.0752 against 25.075 at 298.16 K); this also confirmed the row alignment of the OCR text. In practice box
(conversion heat): E(J=1) − E(J=0) = 1417.0 J mol⁻¹; normal hydrogen relaxing to equilibrium at 20.37 K releases
(0.75 − 0.0021) × 1417.0 = 1059.8 J mol⁻¹, against Δ_vap H = 904.5 J mol⁻¹ (stored WebBook saturation data), ratio
1.17: the conversion heat alone can boil off all the liquid. Uncatalyzed liquid: initial conversion 0.64% of molecules
per hour; 1/(k1 x0) = 117 h for the second-order law. q_R(H2O, 298.15 K) = 43.13 (σ = 2).

## 25.4 Mean energy and heat capacity

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.janaf_table_to_6000K | Cp, S, gef, H − H(298.15 K), 0–6000 K | Cp 29.124 at 298.15 K, 37.030 at 3000 K | J K⁻¹ mol⁻¹ | NIST-JANAF N-023 |
| species.H2.cp_low_pressure_normal_webbook | Cp of normal H2 at 0.01 bar, 30–300 K | e.g. 25.384 at 150 K | J K⁻¹ mol⁻¹ | WebBook fluid (Leachman et al. 2009 EOS) |
| species.H2.cp_low_pressure_para_webbook | Cp of parahydrogen at 0.01 bar, 30–300 K | e.g. 32.665 at 150 K | J K⁻¹ mol⁻¹ | same |
| history.dennison-hydrogen-1927 | Dennison 1927: correct treatment of ortho and para forms; agreement with experiment since | | | Proc. R. Soc. A 115, 483 (Crossref abstract); Woolley et al. 1948, p. 391 |
| history.thermochemical-tables-from-spectra | JANAF ideal-gas functions computed from spectroscopic constants (CO page); computed hydrogen tables judged more reliable than high-T measurements | | | JANAF C-093, p. 641 (page image read); Woolley et al. 1948, p. 391 |

**Derivations checked.** N2: C_V,m = 5/2 R + Einstein term (ν̃ = ω_e − 2ω_e x_e, Θ_V = 3352.2 K) against JANAF Cp − R:
20.800/20.810 at 298.15 K, 24.298/24.383 at 1000 K, 27.400/27.657 at 2000 K, 28.631/29.236 at 4000 K (the gap at high T
is anharmonicity and rotation–vibration coupling, which JANAF includes). Θ_R(N2) = 2.8626 K. Hydrogen rotational heat
capacity at 150 K from the two WebBook isobars: normal 4.60, para 11.88 J K⁻¹ mol⁻¹ (Cp − 5/2 R).

## 26.1 The canonical ensemble

Nothing new; uses `kinetics.collision_parameters.lennard_jones_svehla` (Ar: σ = 3.542 Å, ε/k = 93.3 K), the Ar isotherm
data behind Table 1.3, and `species.Ar.cv_298K_1bar`.

**Check (orchestrator note 3).** Section 1.3 does not teach the Lennard-Jones potential; the only stored parameters are
Svehla's (NASA TR R-132, 1962), fitted to viscosity, stored for collision theory in Section 11.1. B(T) of argon computed
from them by numerical integration: −58.2 (150 K), −29.0 (200 K), −2.8 (300 K), +9.0 (400 K) cm³ mol⁻¹, Boyle point
near 325 K. The book's Ar curve (Section 1.3 script, from WebBook isotherms) runs from −86.3 at 150 K and crosses zero at
409 K. So viscosity parameters underestimate the well depth for B(T): Figure 26.1-2 and C1 must either show the
disagreement honestly or use Lennard-Jones parameters fitted to virial data, which the registry does not hold (missing).

## 26.2 Statistical entropy

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.Kr.molar_mass; S_298_g | krypton | 83.798; 164.085 ± 0.003 | g mol⁻¹; J K⁻¹ mol⁻¹ | WebBook; CODATA Key Values |
| species.Xe.molar_mass; S_298_g | xenon | 131.293; 169.685 ± 0.003 | g mol⁻¹; J K⁻¹ mol⁻¹ | WebBook; CODATA Key Values |
| species.CO.residual_entropy_clayton_giauque | residual entropy of solid CO | 4.602 | J K⁻¹ mol⁻¹ | Clayton and Giauque 1932 as quoted by Popovic, arXiv:1711.07326 (unrefereed preprint) |
| history.sackur-tetrode-1912 | Sackur and Tetrode 1911–1912; test with mercury vapor gave h in agreement with radiation | | | Grimus, arXiv:1112.3748 (Ann. Phys. 525, A32, 2013); Tetrode, Ann. Phys. 38, 434 (Crossref) |

**Derivations checked.** Sackur–Tetrode at 298.15 K and 1 bar from the stored constants and molar masses: He 126.153
(CODATA 126.153), Ne 146.329 (146.328), Ar 154.846 (154.846), Kr 164.085 (164.085), Xe 169.685 (169.685) J K⁻¹ mol⁻¹.
N2 at 298.15 K: translation 150.420, rotation 41.179 (exact sum with σ = 2 equals the high-temperature form to the
digits shown), vibration 0.00133; total 191.600 against CODATA 191.609 (difference 0.009, within the rigid-rotor model).
CO residual 4.602 = 0.799 × R ln 2 (R ln 2 = 5.763).

**Orchestrator note 1 (calorimetric entropies).** Not found in an open source. The calorimetric (third-law) entropies of
CO (Clayton and Giauque, JACS 54, 2610, 1932), H2O vapor (Giauque and Stout, JACS 58, 1144, 1936, with the vaporization
path) and a gas where both routes agree (N2: Giauque and Clayton, JACS 55, 4875, 1933; HCl: Giauque and Wiebe, JACS 50,
101, 1928) are all in paywalled JACS papers; the open candidates tried (NAS memoir of Giauque, National Academies
reader, IUPAC Pure Appl. Chem. 1988 review, MDPI) either refused automated access or print no numbers; Giauque's Nobel
lecture gives none for these gases; the JANAF CO page (read) gives none. What is stored: the residual entropies (CO
4.602 J K⁻¹ mol⁻¹, secondary, preprint; ice 0.82 ± 0.05 cal K⁻¹ mol⁻¹, existing entry, secondary from Berg et al.).
**Figure 26.2-1 therefore needs a fallback:** plot statistical (CODATA) against "statistical minus measured residual
entropy" for CO and H2O and say so in the caption, or show only the residual entropies against R ln 2 and Pauling's
R ln (3/2). The journal numbers (N2, HCl, CO at their boiling points and at 298 K) need an editor with library access.

## 26.3 Equilibrium constants from partition functions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.I.janaf_table_gas | I(g), 0–6000 K, all columns | logKf −1.256 at 1000 K | | NIST-JANAF I-001 |
| species.I2.janaf_table_gas_to_6000K | I2(g), 0–6000 K, all columns (457.666 K transition row omitted) | | | NIST-JANAF I-027 |
| species.Cl.janaf_table_gas; species.Cl2.janaf_table_gas | Cl(g); Cl2 (reference state) | | | NIST-JANAF Cl-001, Cl-073 |
| species.HD.diatomic_constants_X_huber_herzberg | ω_e, ω_e x_e, B_e, α_e, D̃_e, β_e, r_e | 3813.15, 91.65, 45.655, 1.986, 0.02605, −0.00054, 0.74142 Å | cm⁻¹ | Huber–Herzberg (WebBook) |
| species.{H2, HD, D2}.zero_point_energy_huber_herzberg | zero-point energies incl. Y00 | 2179.27; 1890.26; 1546.49 | cm⁻¹ | Huber–Herzberg notes 118, 55, 66 |
| species.HD.isotope_exchange_wsb1948 | ΔE0 for 2 mol HD; their ZPEs | 159.5 cal; 2179.6, 1891.0, 1546.6 cm⁻¹ | | Woolley et al. 1948, pp. 393–396 |
| nuclides.O-18.relative_atomic_mass; isotopic_composition | for C2 (¹⁶O¹⁸O) | 17.99915961286(76); 0.00205(14) | 1 | NIST Atomic Weights and Isotopic Compositions |

**Derivations checked.** D0(I2) = 2(107.16) − 65.50 = 148.82 kJ mol⁻¹ (12440 cm⁻¹). K(I2 ⇌ 2I) from rigid rotor,
harmonic oscillator (ν̃ = ω_e − 2ω_e x_e), the I-atom doublet and D0, against JANAF (log K = 2 logKf(I) − logKf(I2)):
800 K 3.118 × 10⁻⁵ vs 3.048 × 10⁻⁵; 1000 K 3.172 × 10⁻³ vs 3.076 × 10⁻³; 1200 K 7.03 × 10⁻² vs 6.79 × 10⁻²; 1500 K 1.593
vs 1.514 (ratio 1.02–1.05). Fraction dissociated at 1000 K and 1 bar from the JANAF K: √(K/(K + 4)) = 0.028.
H2 + D2 ⇌ 2HD from the Huber–Herzberg constants (exact rotational sums with spin weights, D̃ included) and ZPEs
(ΔE0 = 54.76 cm⁻¹): K = 2.874 (195 K), 3.261 (298.15 K), 3.485 (400 K), 3.773 (670 K), 3.922 (1000 K); translational
factor 1.1928, rotational-constant factor 0.8888, classical vibrational factor ω_e(H2) ω_e(D2)/ω_e(HD)² = 0.943; the
three multiply to 1.000 (isotope product rule), so the high-temperature limit is 4, set by the symmetry numbers, and the
computed values approach it from below. Woolley's ΔE0 = 159.5 cal → 55.79 cm⁻¹ (their ZPEs give
55.8). A calculated K = 3.26 at 300 K (Jones, as quoted in UCRL-52391, 1978) agrees with 3.261. JANAF N2 gef at 298.15 K
= 191.609; −(G − H0)/T = 220.688 J K⁻¹ mol⁻¹ with H(298.15) − H(0) = 8.670 kJ mol⁻¹.

## 27.1 Rate constants from partition functions

| Registry path | What | Source (short) |
| --- | --- | --- |
| history.eyring-1935 | Eyring, J. Chem. Phys. 3, 107–115 (Feb. 1935): rate = probability of activated state × rate of decomposition | Crossref abstract |
| history.evans-polanyi-1935 | Evans and Polanyi, Trans. Faraday Soc. 31, 875 (1935) | Crossref metadata |

## 27.2 Entropy of activation and isotope effects

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| standards.c_standard | standard concentration | 1 | mol L⁻¹ | IUPAC Green Book 3rd ed., §2.11.1 (v), p. 62 |
| species.CD4.vibrational_frequencies_cccbdb | CD4 fundamentals ν1 (A1), ν2, ν3 (T2), ν4 | 2109, 1092, 2259, 996 | cm⁻¹ | CCCBDB (WebBook) |
| kinetics.OH_CH4.three_parameter_atkinson2003 | k = C Tⁿ e^(−D/T), 190–1240 K | 1.85e-20, 2.82, 987 K; k298 6.40e-15 | cm³ molecule⁻¹ s⁻¹ | Atkinson, ACP 3, 2233 (2003), p. 2237 |
| kinetics.OH_CD4.three_parameter_atkinson2003 | same form, 240–800 K | 5.70e-18, 2, 1882 ± 32 K; k298 9.16e-16 | cm³ molecule⁻¹ s⁻¹ | same, p. 2247 |
| kinetics.OH_C2H6.isotope_effect_atkinson2003 | k(C2H6)/k(C2D6) = (1.01 ± 0.06) e^((456 ± 27)/T), 293–705 K; 4.61 ± 0.56 at 293 K | | 1 | same, p. 2252 (Tully et al. 1986a) |
| materials.deutetrabenazine.metabolite_half_life_fda_label | half-life of total (α+β)-HTBZ from deutetrabenazine | 9–10 | h | AUSTEDO label (08/2017), §12.3 |
| materials.deutetrabenazine.tetrabenazine_metabolite_half_life_fda_label | α-HTBZ, β-HTBZ from tetrabenazine | 7; 5 | h | XENAZINE label (9/2017), §12.3, p. 17 |

**Derivations checked.** ZPE estimate of the primary effect at 298.15 K from CH4/CD4: symmetric stretch 2917/2109
(ratio 1.383; ΔZPE 404 cm⁻¹; e^(hcΔZPE/k_BT) = 7.03); antisymmetric 3019/2259 (380 cm⁻¹; 6.26); harmonic expectation
√(μ_CD/μ_CH) = 1.362. Atkinson's expressions: k(CH4)/k(CD4) = 6.99 at 298 K, 10.8 at 250 K, 4.14 at 400 K (this
combines a primary effect with four D atoms and possible tunneling; Section 27.2 C1). Ethane: kH/kD = 4.79 (293 K from
the expression; measured 4.61 ± 0.56), 4.66 (298 K), 2.51 (500 K), 1.93 (705 K); B = 456 K is 317 cm⁻¹ or 3.79 kJ mol⁻¹.
Standard concentration for the gas phase, if a section uses p°/RT instead: 40.34 mol m⁻³ at 298.15 K.

**Orchestrator note 2.** E_a = Δ‡H + 2RT holds for a bimolecular gas reaction with K‡ in concentration units (standard
state c°, so that Δ‡U and Δ‡H differ by −RT); with a pressure standard state it changes. The section must say which
standard state it uses (`standards.c_standard` note says the same).

## Missing or uncertain (figures that need a computed or schematic fallback)

- **Calorimetric entropies** of CO, H2O vapor, N2, HCl (Figure 26.2-1): missing; see the 26.2 note above for the fallback.
  The CO residual entropy is a secondary quotation from an unrefereed preprint.
- **Measured K of H2 + D2 ⇌ 2HD** (Rittenberg, Bleakney and Urey 1934; Gould, Bleakney and Taylor, J. Chem. Phys. 2, 362,
  1934): the measurements exist (Woolley et al. plot them in Figure 5 and judge the computed curve more reliable) but no
  open source tabulates them. The section can compare with the computed K and say in words that the measured points agree.
- **Measured low-temperature heat capacities of normal and para hydrogen gas** (Figure 25.4-2): no open table; the WebBook
  isobars (equation of state with a spectroscopic ideal-gas part) are stored instead and must be labeled tabulated, not
  measured.
- **Activated-complex geometry and frequencies for H + H2 or F + H2** (27.1 P2, C2): no open source with numbers was found
  (Mielke, Schwenke and Peterson, J. Chem. Phys. 122, 2005, and the LSTH papers are paywalled). Fallback: a stated
  geometry in the problem text marked as illustrative, or a psi4 calculation (work/psi4_setup_2026-11-14.md) stored as
  computed.
- **Lennard-Jones parameters fitted to virial coefficients** for argon (26.1 C1, Figure 26.1-2): missing; the stored
  viscosity parameters give a Boyle temperature near 325 K against 409 K from the Section 1.3 isotherm data.
- **A primary C–H/C–D isotope effect in solution without tunneling** (27.2 worked example): no open classic source read;
  the ethane gas-phase effect (A ratio 1.01 ± 0.06) is the stored stand-in.
- **Halogen-lamp temperature** (26.3, optional): not stored. **O2 isotopologue measured data** (26.3 C2, optional): only
  the ¹⁸O mass and abundance; the C2 can be computed from the O2 constants by reduced-mass scaling.
- **Liquid-hydrogen storage boil-off figures**: no open peer-reviewed source read (MDPI and RSC refused automated access);
  the In practice numbers are computed from the H2 constants and the stored Δ_vap H, with the Woolley rate.
- **Boltzmann's tombstone location** (Vienna Central Cemetery) and **"Evans and Polanyi independently"**: not in the
  sources read; the history entries say so. Dennison's 3 : 1 non-interconverting mixture is the standard account, not
  read in his text.
- **D2 column of Woolley Table 12** not stored (OCR rows not alignable); **JANAF N2 page notes** not read.

## Things a writer will trip on

- Several stored H2 properties differ in source: Woolley's ZPEs (2179.6, 1891.0, 1546.6) vs Huber–Herzberg (2179.27,
  1890.26, 1546.49); use one set per calculation (HH recommended).
- JANAF formation columns of I(g) jump at 386.75 K and 457.666 K (reference-state changes of iodine); K for I2 ⇌ 2I is
  2 logKf(I) − logKf(I2(g)) at every T, not 2 logKf(I) alone below 500 K. JANAF gef is relative to H(298.15 K), not H(0).
- The WebBook He and H2 saturation entropies have an arbitrary zero (s_liquid = 0 at the boiling point): 26.2 P3 cannot
  take "the liquid's tabulated entropy" from them; use Δ_vap S = s_vapor − s_liquid and compare it with Trouton.
- The I atom's upper level is barely populated even in a flame (0.27% at 2100 K); Cl gives a clearer two-level example.
- Atkinson 2003 is an evaluated review, not an IUPAC or JPL data sheet (neither has OH + CD4); use its OH + CH4 line, not
  the IUPAC or JPL ones, when forming the H/D ratio. The OH + CD4 ratio includes four D atoms and possibly tunneling.
- The drug half-lives come from two labels and two different metabolite measures: "about 9–10 h against 5–7 h", no ratio.
- The flame temperature is a measured value on a cooled burner (2100 K), below the adiabatic 2226 K.
- Non-formula keys: `materials.deutetrabenazine`, `materials.flat_flame_ch4_air`; new species keys `HD`, `CD4`, `Kr`, `Xe`.
- Symbols: nothing new beyond decision 8; c° (standard concentration) is in the Green Book and should be added to
  `spec/notation.md` §7 if 27.2 prints it.

## New keys (for the merge)

Standards: `c_standard`. Nuclides: `O-18`. Species: new keys `Kr`, `Xe`, `CD4`, `HD`; new properties `N2.janaf_table_to_6000K`,
`H2.{zero_point_energy_huber_herzberg, ortho_para_equilibrium_wsb1948, ortho_para_conversion_liquid_wsb1948,
cp_low_pressure_normal_webbook, cp_low_pressure_para_webbook}`, `D2.zero_point_energy_huber_herzberg`,
`H2O.rotational_constants_cccbdb`, `CO.residual_entropy_clayton_giauque`, `Cl.{energy_levels_asd, janaf_table_gas}`,
`I.{energy_levels_asd, janaf_table_gas}`, `Cl2.janaf_table_gas`, `I2.janaf_table_gas_to_6000K`. Materials:
`flat_flame_ch4_air`, `deutetrabenazine`. Kinetics: `OH_CH4.three_parameter_atkinson2003`, new keys `OH_CD4`, `OH_C2H6`.
History: `boltzmann-1877-counting`, `boltzmann-tombstone`, `dennison-hydrogen-1927`, `sackur-tetrode-1912`, `eyring-1935`,
`evans-polanyi-1935`, `thermochemical-tables-from-spectra`.
