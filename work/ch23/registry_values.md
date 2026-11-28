# Chapters 23 and 24 registry values (Sections 23.1–23.3, 24.1–24.3)

Registry agent, 2026-11-15. All values are in the sandbox copy `sandboxes/r23/registry/data.json` with full source,
conditions, `added_by` and `retrieved: 2026-11-15`; this note lists them in short form. 71 items were added: 5 `constants`,
1 `standards`, 12 `nuclides` items (9 properties, 3 `_name` lines for new nuclide keys), 35 `species` items (13 `_name` lines,
22 properties), 11 `materials` items, 4 `kinetics` items and 3 `history` keys. A script compared every existing key with a copy taken before the edit: none was
changed or removed. The file was written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses with
`python -I`, and loads through `book/compute/registry.py` (executed unchanged, root pointed at the sandbox). A trial
`registry_json.merge` into a copy of the book registry reported no conflicts.

**Reused, not stored again:** `constants.{h, c, k_B, N_A, e, mu_B, g_e, m_e, m_p}`; `nuclides.*.relative_atomic_mass`;
`species.I2.diatomic_constants_X_huber_herzberg`; `species.O2.electronic_states_huber_herzberg` (triplet ground state, a and b
states); `species.{O, H}.dHf_0_g_cccbdb` (D_0 of O2 and H2); `species.C40H56.uv_vis_absorption_hexane_photochemcad`
(β-carotene); `materials.cyanine_dyes`; `species.C6H6.uv_*` (benzene bands); `species.He.energy_levels_asd`;
`species.Ne.line_6328_nist_handbook` (632.8 nm line); `species.GFP_S65T` (same paper, new property);
`materials.femtochemistry` (pulse durations).

**Conventions.** One source per table: dye spectra from PhotochemCAD 2.1a (omlc.org), as for β-carotene and the cyanines;
NMR nuclide table from the IAEA LiveChart API (ENSDF spins, NUBASE20 abundances, Stone's recommended moments); 1H shifts
from Fulmer et al. 2010 only; Chapman-cycle rate constants, the O(1D) yield and the 253.7 nm cross-section from the IUPAC
evaluation (Atkinson et al. 2004, as the Chapter 10 entries); diatomic constants from Huber and Herzberg (WebBook).
Emission maxima, vibronic peaks and the azobenzene n → π* coefficient are read from the PhotochemCAD data files (the entries
say so; ±1 nm). Magnetogyric ratios are not stored: they are derived, γ = μ μ_N/(I ħ). Units as printed (relaxivity
L mmol⁻¹ s⁻¹, K_SV L mol⁻¹, shifts ppm, R_0 Å). Uncertainties copied as printed.

Checks: scratch scripts `r23_add.py` and `r23_check.py` (python -I) in the session scratch folder.

## 23.1 Electronic transitions in molecules

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.I2.diatomic_constants_B_huber_herzberg | I2 B 3Π(0+u): T_e, ω_e, ω_e x_e, B_e, r_e, ν_00 | 15769.01; 125.697; 0.7642; 0.029039; 3.0247 Å; 15724.57 | cm⁻¹ | Huber–Herzberg (WebBook) |
| species.C14H10.uv_absorption_cyclohexane_photochemcad | anthracene π → π*, 356.2 nm, ε, and the vibronic progression 376.25 (0–0), 356.25, 339.25, 323.25 nm | ε 9700 | L mol⁻¹ cm⁻¹ | PhotochemCAD 022 (Berlman 1971) |
| species.C12H10N2.uv_vis_absorption_benzene_photochemcad | azobenzene: π → π* 319.0 nm, ε 22387; n → π* 447.5 nm, ε 567 (data file) | | L mol⁻¹ cm⁻¹ | PhotochemCAD 117 |
| species.Ru(bpy)3^2+.absorption_emission_water_photochemcad | charge transfer (MLCT) 452.0 nm, ε 14600; emission 623.5 nm, Φ 0.042 | | | PhotochemCAD 085 |
| species.Ni(H2O)6^2+.dd_absorption_euser | d–d band 720 nm (ε 2.1) and 660 nm (ε 1.5), aqueous NiCl2 | | L mol⁻¹ cm⁻¹ | Euser et al., arXiv:0712.2547 |
| species.C20H12O5, rhodamine_6G, quinine_sulfate, C11H12N2O2 (below) | further π → π* bands for the chromophore table | | | PhotochemCAD |

**Derivations checked.** ν_00 = T_e + G′(0) − G″(0) = 15769.01 + 62.657 − 107.097 = 15724.57 cm⁻¹ (printed 15724.57);
r_e(B) − r_e(X) = 0.358 Å (a large displacement: long Franck–Condon progression). Anthracene spacings 1492, 1407, 1459 cm⁻¹
(absorption) and 1446, 1411, 1388 cm⁻¹ (emission): mirror image. Azobenzene: allowed band 39.5 times the forbidden one;
3.887 and 2.771 eV. Ru(bpy)3²⁺ 2.743 eV.

## 23.2 Fluorescence and phosphorescence

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C14H10.fluorescence_cyclohexane_photochemcad | anthracene Φ_F, emission peaks 375.0, 396.5, 420.0, 446.0 nm | 0.36 | 1 | PhotochemCAD 022 (Berlman 1971) |
| species.C14H10.fluorescence_lifetime_boens | anthracene τ, 20 °C, deoxygenated: cyclohexane, methanol | 5.3 ± 0.1; 5.1 ± 0.3 | ns | Boens et al., Anal. Chem. 79, 2137 (2007), Table 1 |
| species.C20H12O5.absorption_fluorescence_basic_ethanol_photochemcad | fluorescein: 500.2 nm, ε 92300, Φ 0.97, emission 540.0 nm | | | PhotochemCAD 037 (Seybold 1969b) |
| species.rhodamine_6G.absorption_fluorescence_ethanol_photochemcad | 529.8 nm, ε 116000, Φ 0.95, emission 552.0 nm | | | PhotochemCAD 083 |
| species.quinine_sulfate.absorption_fluorescence_h2so4_photochemcad | 0.5 M H2SO4: 347.5 nm, ε 5700, Φ 0.546, emission 451.0 nm | | | PhotochemCAD 081 (Eaton 1988) |
| species.C11H12N2O2.absorption_fluorescence_water_photochemcad | tryptophan pH 7: ε 5579 at 278.0 nm, Φ 0.12, emission 354.0 nm | | | PhotochemCAD 091 |
| species.GFP_S65T.fluorescence_swaminathan | GFP-S65T: λ_ex 492, λ_em 509 nm, τ 2.9 ns | | | Swaminathan et al., Biophys. J. 72, 1900 (1997), abstract |
| species.NATA.stern_volmer_acrylamide_chattopadhyay | acrylamide quenching: NATA in water K_SV 17.52 ± 0.30, τ_0 3.00 ns, k_q 5.84e9; urea; native and denatured spectrin | | L mol⁻¹; ns | Chattopadhyay et al., Protein Sci. 12, 2389 (2003), Tables 1–3 |
| materials.fret_dna_benchmark.forster_radii_hellenkamp | R_0, Atto 550/Atto 647N and Atto 550/Alexa 647 on DNA; 7% uncertainty | 62.6; 68.0 | Å | Hellenkamp et al., Nat. Methods 15, 669 (2018), CC BY |

**Derivations checked.** Anthracene k_r = Φ/τ = 6.79 × 10⁷ s⁻¹, k_nr = 1.21 × 10⁸ s⁻¹, τ_0 = 14.7 ns (Φ and τ from
two sources; see below). Stokes shifts: fluorescein 1473 cm⁻¹, rhodamine 6G 759 cm⁻¹, quinine 6604 cm⁻¹, GFP-S65T 679 cm⁻¹.
k_q = K_SV/τ_0 reproduces the printed k_q for all four systems (5.84, 3.33, 1.29, 2.02 × 10⁹ L mol⁻¹ s⁻¹). FRET
E = 1/(1 + (r/R_0)⁶): 0.985 at 0.5 R_0, 0.50 at R_0, 0.015 at 2 R_0.

## 23.3 Lasers and photochemistry

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| history.first-laser-ruby-1960 | Maiman, Asawa, D'Haenens, May 16, 1960; Nature, Aug. 6, 1960 | | | Baer, APS News Back Page (2009); Maiman, Nature 187, 493 (Crossref) |
| history.laser-barcode-scanner-1974 | barcode scanners 1974, first practical laser application (opener) | | | Baer, APS News (2009) |
| materials.ruby_laser.wavelength_schawlow_nobel | ruby line at room temperature and at 77 K | 6943; 6934 | Å | Schawlow, Nobel Lecture 1981, pp. 37–38 |
| species.Ne.energy_levels_laser_asd | Ne I levels of the He–Ne laser (5s′ [1/2]1 166656.5114, 3p′ [3/2]2 150858.5079, 3s, 4s, limit) | | cm⁻¹ | NIST ASD (Saloman and Sansonetti 2004) |
| species.O3.uv_cross_section_253nm_iupac | σ(253.7 nm), 298 K and 220 K | (1143 ± 15)e-20; (1154 ± 15)e-20 | cm² molecule⁻¹ | IUPAC 2004, I.A1.12 |
| species.O3.uv_cross_section_253nm_hodges | consensus σ(253.65 nm) | 1.1329(35)e-17 | cm² molecule⁻¹ | Hodges et al., Metrologia 56, 034001 (2019), CC BY |
| species.O3.o1d_quantum_yield_iupac | Φ(O(1D)) 220–305 nm; 330–370 nm | 0.90; 0.08 | 1 | IUPAC 2004, I.A1.12 |
| kinetics.O_O2_termolecular.k0_iupac | O + O2 + M, k0 (M = N2, O2), n = −2.6 | 5.6e-34; 6.0e-34 | cm⁶ molecule⁻² s⁻¹ | IUPAC 2004, I.A1.1 |
| kinetics.O_O3.arrhenius_iupac | O + O3 → 2 O2: A, E/R, k298 | 8.0e-12; 2060 K; 8.0e-15 | cm³ molecule⁻¹ s⁻¹ | IUPAC 2004, I.A1.2 |
| standards.dobson_unit | 1 DU (0.01 mm of O3 at 0 °C, 1 atm) | about 2.69e16 | molecules cm⁻² | NASA Ozone Watch |
| materials.earth_atmosphere.ozone_column_nasa | average ozone column | 300 | DU | NASA Ozone Watch |
| species.rhodopsin.isomerization_quantum_yield_kim | Φ at 500 nm, bovine rhodopsin, 10 °C; 5% lower at 570 nm | 0.65 ± 0.01 | 1 | Kim, Tauber and Mathies, Biochemistry 40, 13774 (2001) |

**Derivations checked.** He–Ne line 15798.0035 cm⁻¹, λ_vac 632.991 nm; with the stored air wavelength 632.81646 nm,
n_air = 1.000276. He 2¹S lies 379.1 cm⁻¹ (1.82 k_BT at 300 K) below Ne 5s′; He 2³S lies 321.4 cm⁻¹ above Ne 4s′; the lower
laser level is 14970 cm⁻¹ above the 3s levels (empty: four-level). Ruby 1.786 eV; the 9 Å tuning is 18.7 cm⁻¹.
1 DU = p/(k_BT) × 0.01 mm = 2.6868 × 10¹⁶ cm⁻² (use the derived value); 300 DU = 8.06 × 10¹⁸ cm⁻²; σN = 92.1 at 253.7 nm,
transmission 1 × 10⁻⁴⁰; ε = σN_A/(1000 ln 10) = 2989 L mol⁻¹ cm⁻¹. Hodges is 1.23% below Hearn's 1.147 × 10⁻¹⁷.
O + O3: E_a = 17.13 kJ mol⁻¹, k(298) from the Arrhenius form 7.96 × 10⁻¹⁵ (printed k298 8.0 × 10⁻¹⁵). O2 photolysis
threshold from the stored D_0(O2) = 493.68 kJ mol⁻¹: λ = hcN_A/D_0 = 242.3 nm. Rhodopsin: a 500 nm photon is 239.3 kJ mol⁻¹;
the 35 kcal mol⁻¹ stored (146.4 kJ mol⁻¹) is 0.612 of it ("60%" in the paper).

## 24.1 Nuclear spins in a magnetic field

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.mu_N, g_p, mu_p, gamma_p, gamma_p_shielded | nuclear magneton, proton g-factor, moment, magnetogyric ratio (bare; shielded in H2O, 25 °C) | 5.0507837393e-27; 5.5856946893; 1.41060679545e-26; 2.6752218708e8; 2.675153194e8 | J T⁻¹; 1; J T⁻¹; s⁻¹ T⁻¹ | CODATA 2022 |
| nuclides.{H-1, H-2, C-12, C-13, N-14, N-15, O-16, F-19, P-31}.nmr_ground_state_iaea | spin I, abundance, μ/μ_N (Q for 2H, 14N) | e.g. 13C: 1/2, 1.06 ± 0.06%, 0.702369 | | IAEA LiveChart (ENSDF, NUBASE20, Stone) |
| history.first-nmr-signals-1946 | Purcell–Torrey–Pound (rec. Dec. 24, 1945; publ. Jan. 1, 1946) and Bloch–Hansen–Packard (Feb. 1946); Nobel 1952 | | | Phys. Rev. 69, 37 and 127 (Crossref, APS page); NobelPrize.org |

**Derivations checked.** γ_p = g_p μ_N/ħ reproduces CODATA's γ_p to 10 digits; 42.577478 MHz T⁻¹; μ_B/μ_N = m_p/m_e = 1836.1527.
Water shielding 1 − γ′_p/γ_p = 2.567 × 10⁻⁵. From IAEA moments, γ/(10⁷ rad s⁻¹ T⁻¹): 1H 26.752, 2H 4.107, 13C 6.728, 14N 1.933,
15N −2.711, 19F 25.18, 31P 10.83; frequencies at 9.4 T: 400.23, 61.44, 100.65, 28.92, 40.56 (negative γ), 376.65, 162.07 MHz.
1H at 9.4 T, 298.15 K: ΔE = 2.652 × 10⁻²⁵ J = 0.160 J mol⁻¹; ΔE/k_BT = 6.44 × 10⁻⁵; excess ΔE/2k_BT = 32 per million;
ΔE/D_0(H2) = 3.7 × 10⁻⁷ (less than a millionth). Shielded 1H at 3 T: 127.73 MHz.

## 24.2 Chemical shifts and spin–spin coupling

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C2H5OH.h1_nmr_fulmer | ethanol CH3 (t), CH2 (q), OH (s): CDCl3; DMSO-d6; D2O | 1.25, 3.72, 1.32; 1.06, 3.44, 4.63; 1.17, 3.65, — ; J 7 | ppm; Hz | Fulmer et al., Organometallics 29, 2176 (2010), Table 1 / SI Table S1 |
| species.C4H8O2.h1_nmr_fulmer | ethyl acetate CH3CO, OCH2 (q), CH3 (t): CDCl3; DMSO-d6 | 2.05, 4.12, 1.26; 1.99, 4.03, 1.17; J 7 | ppm; Hz | same |
| species.C3H7NO.h1_nmr_fulmer | DMF CHO and the two N-CH3 singlets: CDCl3; DMSO-d6 | 8.02, 2.96, 2.88; 7.95, 2.89, 2.73 | ppm | same |
| materials.nmr_typical_1H_shifts.cdcl3_fulmer | 15 compounds in CDCl3, methane 0.22 to DMF CHO 8.02 (benzene 7.36, ethylene 5.40, CHCl3 7.26 ...) | | ppm | same |
| species.C12H17NO.amide_rotation_eyring_krishnan | m-DEET ΔH‡, ΔS‡ (and o-DEET), CDCl3, 400 MHz, 1–55 °C | 59.8 ± 1.1; 10.9 ± 0.9 | kJ mol⁻¹; J K⁻¹ mol⁻¹ | Krishnan et al., Chem. Phys. Lett. 523, 124 (2012) |

**Derivations checked.** DMF methyl separation (2.96 − 2.88) × 400 MHz = 32.0 Hz; coalescence rate k_c = πΔν/√2 = 71.1 s⁻¹.
m-DEET Eyring rate at 298.15 K 7.69 × 10² s⁻¹, ΔG‡ = 56.55 kJ mol⁻¹ (the paper prints no coalescence temperature).

## 24.3 Pulsed NMR, MRI and EPR

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| materials.brain_tissue_relaxation.t1_t2_3T_kang | 3 T in vivo T1, T2: frontal WM 734 ± 33, 68 ± 5; frontal cortex 1206 ± 108, 82 ± 5; CSF 4088 ± 158, 1359 ± 401; also occipital WM, thalamus, putamen | | ms | Kang et al., Magn. Reson. Med. Sci. 18, 126 (2018), Table 2, CC BY-NC-ND |
| materials.mri_contrast_agents.r1_relaxivity_szomolanyi | r1 of gadobutrol, gadoteridol, gadoterate in plasma (1.5, 3, 7 T) and blood (3 T), 37 °C; gadoterate 3.32, 3.00, 2.84; 2.72 | | L mmol⁻¹ s⁻¹ | Szomolanyi et al., Invest. Radiol. 54, 559 (2019), abstract |
| constants.g_e (book) | electron g-factor for EPR | −2.00231930436092 | 1 | CODATA 2022 |

**Derivations checked.** Gray/white T1 ratio at 3 T 1.643; white-matter inversion-recovery null point T1 ln 2 = 509 ms.

## Missing or uncertain (figures that need a computed or schematic fallback)

- **Methyl radical hyperfine coupling and g-value** (24.3 Figure 3): no open source could be read (the open candidates found
  were on a server with an untrusted certificate). The classic primary source is Fessenden and Schuler, J. Chem. Phys. 39,
  2147 (1963), not read. Until a value is sourced, Figure 3 can only be a schematic 1:3:3:1 quartet without a labeled spacing.
- **Permanganate (LMCT) band**: no open source with ε at 525 nm was confirmed (one accepted manuscript gives 3340 L mol⁻¹ cm⁻¹,
  not checked and higher than the usual figure). Ru(bpy)3²⁺ (MLCT) is stored as the charge-transfer example.
- **Pure water T1/T2**: not stored; CSF (Kang, 3 T) is the stored stand-in.
- **A photochemical chain reaction with Φ > 1** (H2 + Cl2), the **HI photolysis** and **ferrioxalate actinometer** yields:
  not stored (the IUPAC actinometry report and the IUPAC NMR recommendations sit behind a bot check). The worked example on
  quantum yields can use O3 → O(1D) (Φ = 0.90) or rhodopsin (0.65).
- **DMF rotation barrier or exchange rate**: no open paper found; m-DEET (the insect repellent) supplies the coalescence case.
- **Ruby level facts** (2E lifetime, pump bands) and **Nd:YAG 1064 nm**: not stored; the He–Ne levels give the four-level case.
- **Stern–Volmer data points** and **measured FRET efficiencies per DNA sample** (Hellenkamp SI Table 4): not read; Figure 23.2-2
  is computed from K_SV (state so in the caption).
- **Wild-type GFP** (395 nm band): not stored; GFP-S65T only. **SDBS** was not used: its site requires accepting terms.
- **Euser et al.** (Ni²⁺ d–d band) is an arXiv preprint; a peer-reviewed version was not located.
- **O3 cross-section spectrum** (IUPAC interval table, 175–362 nm) not stored: the PDF layout did not extract cleanly.

## Things a writer will trip on

- Proton moment: IAEA (2.792847351 μ_N) and CODATA (2.79284734463) differ in the last digits; use `constants.g_p`/`gamma_p`
  for 1H, the IAEA table for the other nuclei. 15N has a negative γ. Abundances are NUBASE20 mole % (13C 1.06%).
- Anthracene Φ (PhotochemCAD, conditions not stated) and τ (Boens, 20 °C, deoxygenated) come from different sources: say so.
- Emission maxima and the azobenzene n → π* ε are read from data files (±1 nm): quote to the nearest nm.
- Two O3 cross-sections are stored (IUPAC 2004; Hodges 2019): use one per calculation.
- Fulmer prints J = 7 Hz as an integer; ethanol's OH shift depends on solvent; DMF's methyl lines are not assigned cis/trans.
- The ruby room-temperature entry has no numeric temperature. Kang's gray matter is the frontal cortex ROI; times in ms.
- Non-formula species keys: `rhodamine_6G`, `quinine_sulfate`, `NATA`, `rhodopsin`, `Ru(bpy)3^2+`, `Ni(H2O)6^2+`;
  `C12H17NO` holds both DEET isomers (rows say which).
- Symbols to propose (outline decision 7): γ (magnetogyric ratio), δ, J (coupling), T_1, T_2, Φ, r_1 (relaxivity), R_0, K_SV.

## New keys (for the merge)

Constants: `mu_N`, `g_p`, `mu_p`, `gamma_p`, `gamma_p_shielded`. Standards: `dobson_unit`. Nuclides (property
`nmr_ground_state_iaea`): `H-1`, `H-2`, `C-12`, `N-14`, `O-16`, `F-19`, new `C-13`, `N-15`, `P-31`. Species: new keys `C14H10`,
`C12H10N2`, `C20H12O5`, `rhodamine_6G`, `quinine_sulfate`, `Ru(bpy)3^2+`, `C11H12N2O2`, `Ni(H2O)6^2+`, `NATA`, `rhodopsin`,
`C4H8O2`, `C3H7NO`, `C12H17NO`; new properties on `I2` (`diatomic_constants_B_huber_herzberg`), `GFP_S65T`
(`fluorescence_swaminathan`), `Ne` (`energy_levels_laser_asd`), `O3` (`uv_cross_section_253nm_iupac`,
`uv_cross_section_253nm_hodges`, `o1d_quantum_yield_iupac`), `C2H5OH` (`h1_nmr_fulmer`). Materials: new keys
`fret_dna_benchmark`, `ruby_laser`, `nmr_typical_1H_shifts`, `brain_tissue_relaxation`, `mri_contrast_agents`; new property
`earth_atmosphere.ozone_column_nasa`. Kinetics: `O_O2_termolecular`, `O_O3`. History: `first-laser-ruby-1960`,
`laser-barcode-scanner-1974`, `first-nmr-signals-1946`.
