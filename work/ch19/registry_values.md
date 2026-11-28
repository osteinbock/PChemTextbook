# Chapters 19 and 20 registry values (Sections 19.1–19.4, 20.1–20.4)

Registry agent, 2026-11-14. All values are in the sandbox copy `sandboxes/r19/registry/data.json` with full source,
conditions, `added_by` and `retrieved: 2026-11-14`; this note lists them in short form. 100 items were added: one
`standards` key (`debye`), 90 `species` items (11 `_name` lines for new species keys, 79 new properties) and 9 `history`
keys. A script compared every existing key with a copy taken before the edit: none was changed or removed. The file was
written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses with `python -I`, and loads
through `book/compute/registry.py` (executed unchanged with its root pointed at the sandbox). A trial
`registry_json.merge` into a copy of the current book registry adds 81 items with no conflicts.

**Reused from the book registry, not duplicated.** The book registry gained Part III entries while this sandbox was being
filled (Chapters 13–18 agents, 2026-11-14). These are used and not stored again: `constants.m_e`, `constants.a_0`,
`constants.E_h`; `atomic_data.ionization_energies_asd` (NIST ASD first ionization energies, used for every atom below);
`species.{H2,N2,O2,CO,HCl,HF}.diatomic_constants_X_huber_herzberg`; `atomic_data.homonuclear_bond_lengths_cccbdb`;
`species.C6H6.uv_bands_gas_james` and `uv_absorption_cyclohexane_photochemcad`; `species.C40H56.uv_vis_absorption_hexane_photochemcad`
(beta-carotene); `materials.cyanine_dyes`. New diatomic constants use the book's key name
(`diatomic_constants_X_huber_herzberg`) and layout.

**Conventions.** One source per table: diatomic constants from Huber and Herzberg (NIST WebBook); 0 K formation
enthalpies, molecular ionization energies, electron affinities, bond lengths and dipole moments from the CCCBDB
experimental pages (Release 22); calculated results from the CCCBDB calculated pages, with method and basis named.
D_0 is never stored: it is derived from the 0 K formation enthalpies (elements in their reference states have
dHf_0 = 0). CCCBDB prints bond lengths to 0.001 Å, dipoles to 0.001 D, ionization energies to 0.001 eV and enthalpies
to 0.01 kJ/mol; JSON drops trailing zeros (1.590 is stored as 1.59), so entries say the printed precision (`note`,
`printed`). The CCCBDB calculated pages are session based: enter the formula on the `...1x.asp` page, then follow the
link; a direct GET of `energy2x.asp` without a session showed the heading "H2O- (water anion)" over the neutral-water
numbers (checked with curl: with a session the heading reads "Energies for H2O (Water)", same numbers).

All checks: scratch script `r19_check.py` (python -I), reading the sandbox through `book/compute/registry.py`, and a
trial merge of the sandbox into a copy of the book registry for the reused constants and ASD energies. 1 eV =
e N_A = 96.4853 kJ/mol; 1 cm⁻¹ = h c N_A = 11.9627 J/mol; E_h/e = 27.211386245981 eV.

## 19.1 Potential-energy curves and the electron-pair bond

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2.diatomic_constants_X_huber_herzberg (book) | ω_e, ω_e x_e, r_e of H2 | 4401.213; 121.336; 0.74144 | cm⁻¹; Å | Huber–Herzberg (WebBook) |
| species.H2.zpe_irikura_cccbdb | H2 zero-point energy from all vibrational constants | 2179.307 | cm⁻¹ | CCCBDB (Irikura, JPCRD 36, 389 (2007)) |
| species.H.dHf_0_g_cccbdb | ΔfH(0 K), H atom (±0.01) | 216.04 | kJ mol⁻¹ | CCCBDB (CODATA) |
| species.N2.zpe_irikura_cccbdb, species.HF.zpe_irikura_cccbdb | ZPE for D_e of N2, HF | 1175.778; 2050.77 | cm⁻¹ | CCCBDB (Irikura 2007) |
| species.CH4.bond_length_CH_cccbdb, bond_angle_HCH_cccbdb | sp3: CH4 r_e, angle | 1.087; 109.471 | Å; degree | CCCBDB (1979Hir, 1974sve/kov) |
| species.NH3.bond_length_NH_cccbdb, bond_angle_HNH_cccbdb | NH3 | 1.012; 106.67 | Å; degree | CCCBDB (Herzberg 1966) |
| species.H2O.bond_length_OH_cccbdb, bond_angle_HOH_cccbdb (Ch. 0) | H2O | 0.958; 104.4776 | Å; degree | CCCBDB |
| species.C2H6.bond_length_CC_cccbdb (Ch. 0) | single C–C | 1.536 | Å | CCCBDB |
| species.C2H4.bond_length_CC_cccbdb, bond_length_CH_cccbdb | sp2: C=C, C–H | 1.339; 1.086 | Å | CCCBDB (Herzberg 1966) |
| species.C2H4.bond_angle_HCH_cccbdb, bond_angle_HCC_cccbdb | ethene angles | 117.6; 121.2 | degree | CCCBDB (Herzberg 1966) |
| species.C2H2.bond_length_CC_cccbdb, bond_length_CH_cccbdb | sp: C≡C, C–H (r_m) | 1.203; 1.063 | Å | CCCBDB (1998Kuc) |

**Derivations checked.**
- D_0(H2) = 2 × 216.04 = 432.08 kJ/mol = 4.478 eV = 36119 cm⁻¹; D_e = D_0 + ZPE = 38298.4 cm⁻¹ = 4.7484 eV. (ω_e/2 −
  ω_e x_e/4 = 2170.3 cm⁻¹ is 9 cm⁻¹ below Irikura's ZPE; use the stored ZPE.)
- Morse curve for H2 from D_e, ω_e and μ (CIAAW H = 1.008): a = 1.944 Å⁻¹; harmonic k_f = μ(2πcω_e)² = 575.2 N/m.
- Tetrahedral angle arccos(−1/3) = 109.4712°, matching CH4; ethene's angles sum to 117.6 + 2 × 121.2 = 360.0° (planar).

## 19.2 One electron, two nuclei: the LCAO method

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2+.hf_calc_cccbdb | H2+ HF (exact for one electron within the basis): E and R for STO-3G, 6-31G**, cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ | aug-cc-pVQZ: −0.602536; 1.057 | E_h; Å | CCCBDB calculated energies and geometries |
| species.H2+.diatomic_constants_X_huber_herzberg | H2+ experimental ω_e, r_e | 2321.7; 1.052 | cm⁻¹; Å | Huber–Herzberg (WebBook) |
| species.H2.ionization_energy_cccbdb | IE(H2) | 15.426 | eV | CCCBDB (WebBook; evaluated 15.42593 ± 0.00005) |
| atomic_data.ionization_energies_asd (book) | IE(H) | 13.598434599702 | eV | NIST ASD |
| constants.E_h, constants.a_0 (book) | unit conversions | | | CODATA 2022 |

**Derivations checked.**
- "Exact" D_e of H2+ from the one-electron calculation with E(H) = −0.5 E_h: aug-cc-pVQZ D_e = 0.102536 E_h = 2.790 eV
  at R = 1.057 Å = 1.997 a_0; cc-pVTZ already gives 2.782 eV. STO-3G (a minimal-basis LCAO) gives 2.250 eV at 2.005 a_0.
  The section's own LCAO (1s exponent 1) is for its script.
- D_0(H2+) = D_0(H2) + IE(H) − IE(H2) = 2.651 eV with the CCCBDB IE(H2); 2.6507 eV with the WebBook's 15.42593 eV
  (the WebBook page's note 9 gives 2.65073 eV as a theoretical value).
- Huber–Herzberg's r_e (1.052 Å) is 0.005 Å below the calculated Born–Oppenheimer minimum (1.057 Å); quote it to 0.01 Å.

## 19.3 Bond order and magnetism in diatomic molecules

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.B2.diatomic_constants_X_huber_herzberg | B2, X 3Σg⁻ (paramagnetic) | r_e 1.590; ω_e 1051.3 | Å; cm⁻¹ | Huber–Herzberg (WebBook) |
| species.C2.diatomic_constants_X_huber_herzberg | C2, X 1Σg⁺ (a 3Πu 716.24 cm⁻¹ above) | r_e 1.24253; ω_e 1854.71 | Å; cm⁻¹ | same |
| species.N2.diatomic_constants_X_huber_herzberg (book) | N2 | r_e 1.097685; ω_e 2358.57 | Å; cm⁻¹ | same |
| species.O2.diatomic_constants_X_huber_herzberg (book) | O2 | r_e 1.20752; ω_e 1580.193 | Å; cm⁻¹ | same |
| species.O2.electronic_states_huber_herzberg | O2 X 3Σg⁻, a 1Δg, b 1Σg⁺ | T_e 0; 7918.1; 13195.1 | cm⁻¹ | same |
| species.F2.diatomic_constants_X_huber_herzberg | F2 | r_e 1.41193; ω_e 916.64 | Å; cm⁻¹ | same |
| species.N2+.diatomic_constants_states_huber_herzberg | N2+ X, A, B states (T_e, ω_e, r_e) | X r_e 1.11642; A T_e 9166.95; B T_e 25461.46 | cm⁻¹; Å | same |
| species.O2+.diatomic_constants_states_huber_herzberg | O2+ X, a, A, b states | X r_e 1.1164 | cm⁻¹; Å | same |
| species.{B,C,N,O,F}.dHf_0_g_cccbdb | ΔfH(0 K) of the atoms | 559.91 (±5); 711.19 (±0.45); 470.82 (±0.40); 246.84; 77.27 (±0.30) | kJ mol⁻¹ | CCCBDB (CODATA; O from ATcT 2006) |
| species.{B2,C2}.dHf_0_g_cccbdb | ΔfH(0 K) of B2, C2 | 829.81 (±15); 822.39 (±10) | kJ mol⁻¹ | CCCBDB (Gurvich) |
| species.{N2,O2}.ionization_energy_cccbdb | IE(N2) (±0.008), IE(O2) | 15.581; 12.070 | eV | CCCBDB (WebBook) |
| atomic_data.ionization_energies_asd (book) | IE(N), IE(O) | 14.53413; 13.618055 | eV | NIST ASD |

**Derivations checked** (D_0 = ΣΔfH_0(atoms) − ΔfH_0(molecule)):
- D_0: B2 290.01 kJ/mol (3.006 eV, ±16 kJ/mol), C2 599.99 (6.218 eV, ±10), N2 941.64 (9.759 eV), O2 493.68 (5.117 eV),
  F2 154.54 (1.602 eV), H2 432.08 (4.478 eV). Bond orders 1, 2, 3, 2, 1 follow r_e 1.590, 1.243, 1.098, 1.208, 1.412 Å.
- Ions: D_0(N2+) = D_0(N2) + IE(N) − IE(N2) = 8.713 eV and r_e rises 1.0977 → 1.1164 Å (bonding electron removed);
  D_0(O2+) = 6.665 eV and r_e falls 1.2075 → 1.1164 Å (antibonding electron removed).
- Photoelectron evidence for N2's orbital order (adiabatic): IE(N2) + T_e(N2+) = 15.581 (3σg), 16.718 (1πu), 18.738 eV
  (2σu); O2: 12.070 (X 2Πg), 16.157 (a 4Πu), 17.112 (A 2Πu), 18.214 eV (b 4Σg⁻).
- Paramagnetism: the triplet ground states of O2 and B2 are in the stored state labels (no susceptibility stored).

## 19.4 Unequal sharing: bonds between different atoms

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.{HF,HCl,HBr,HI}.dipole_moment_cccbdb | dipole moments | 1.827; 1.093; 0.827; 0.448 | D | CCCBDB list (NIST Diatomic Spectral Database) |
| species.CO.dipole_moment_cccbdb | CO, with sign C⁻O⁺ in `sign` | 0.112 | D | CCCBDB (NSRDS-NBS 10); sign: Kim et al., Sci. Rep. 5, 16307 (2015), CC BY |
| species.{LiF,NaCl,KCl}.dipole_moment_cccbdb | ionic-limit examples | 6.284; 8.971; 10.239 | D | CCCBDB (NIST diatomic) |
| species.{HF,HCl,HBr,HI,CO,LiF,NaCl,KCl}.bond_length_*_cccbdb | bond lengths (same source as the dipoles) | 0.917; 1.275; 1.414; 1.609; 1.128; 1.564; 2.361; 2.667 | Å | CCCBDB (NIST diatomic) |
| species.{H2O,NH3}.dipole_moment_cccbdb | polyatomic dipoles | 1.857; 1.476 | D | CCCBDB |
| standards.debye | 1 D | 3.335641e-30 (exact by definition, 1e-21/c) | C m | CCCBDB units page |
| species.{H,Li,B,C,O,F,Na,Cl}.electron_affinity_cccbdb | electron affinities | 0.754; 0.618; 0.280; 1.262; 1.462; 3.401; 0.548; 3.613 | eV | CCCBDB (Rienstra-Kiracofe 2002; WebBook) |
| atomic_data.ionization_energies_asd (book) | IE of the same atoms | | eV | NIST ASD |
| species.{HF,HCl,CO,NaCl,LiF,Cl,Li,Na}.dHf_0_g_cccbdb | ΔfH(0 K) | −273.25; −92.13; −113.81; −179.99; −340.57; 119.63; 157.74; 107.76 | kJ mol⁻¹ | CCCBDB (CODATA; JANAF for NaCl, LiF) |
| species.{CO,HF,HCl}.ionization_energy_cccbdb | IE: CO 5σ (C lone pair), HF 1π (F lone pair), HCl | 14.014; 16.030 (±0.04); 12.744 (±0.009) | eV | CCCBDB (WebBook) |
| species.{HF,HCl,CO}.diatomic_constants_X_huber_herzberg (book) | r_e to more digits | 0.916808; 1.274552; 1.128323 | Å | Huber–Herzberg |

**Derivations checked.**
- Ionic limit μ_ion = e r and percent ionic character (CCCBDB r): HF 4.40 D, 41.5%; HCl 17.8%; HBr 12.2%; HI 5.8%;
  CO 2.1%; LiF 83.7%; NaCl 11.34 D, 79.1%; KCl 79.9%.
- 1 D = 1e−21/c C m = 3.3356410e−30 C m = 0.2081943 e Å.
- Mulliken χ_M = (IE + EA)/2 (IE from ASD): H 7.176, Li 3.005, B 4.289, C 6.261, O 7.540, F 10.412, Na 2.844, Cl 8.290 eV.
- Pauling's route from bond energies (arithmetic mean, Δ in eV): Δ(HF) = 566.56 − (432.08 + 154.54)/2 = 273.25 kJ/mol,
  |χ_F − χ_H| = (Δ/eV)^½ = 1.683; Δ(HCl) = 92.13 kJ/mol, |χ_Cl − χ_H| = 0.977. The familiar factor 0.102 is
  1/√96.485 = 0.1018 for Δ in kJ/mol.
- D_0 at 0 K: HF 566.56 (5.872 eV), HCl 427.80, CO 1071.84 (11.109 eV, larger than N2), NaCl 407.38, LiF 575.58 (±8.4) kJ/mol.

## 20.1 Two views of the same bonds: hybrids and delocalized orbitals

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.photoelectron_vertical_be_pohl | H2O vertical valence IEs: 1b1, 3a1, 1b2, 2a1 | 12.6; 14.8; 18.6; 32.6 | eV | Pohl et al., Chem. Sci. 10, 848 (2019), CC BY, Introduction |
| species.H2O.hf_orbital_energies_cccbdb | HF/cc-pVTZ and HF/STO-3G orbital energies (5 occupied, LUMO) | cc-pVTZ: −20.5510, −1.3533, −0.7220, −0.5779, −0.5054; LUMO 0.1442 | E_h | CCCBDB calculated orbital energies |
| species.H2S.bond_length_SH_cccbdb, bond_angle_HSH_cccbdb | Walsh comparison with H2O | 1.336; 92.11 | Å; degree | CCCBDB (1975Coo/DeL) |
| species.H2O.bond_angle_HOH_cccbdb (Ch. 0) | H2O angle | 104.4776 | degree | CCCBDB |

**Derivations checked.** Koopmans IEs from HF/cc-pVTZ: 13.75 (1b1), 15.73 (3a1), 19.65 (1b2), 36.83 (2a1), 559.22 eV
(O 1s) against 12.6, 14.8, 18.6, 32.6 eV measured; same order, each 0.9–4.2 eV too high. HOMO–LUMO gap 0.6496 E_h (as printed).

## 20.2 π electrons: delocalization and aromaticity

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C6H6.dHf_298_g, C6H10.dHf_298_g, C6H12.dHf_298_g (Ch. 3) | benzene, cyclohexene, cyclohexane | 82.9; −4.32; −123.1 | kJ mol⁻¹ | WebBook |
| species.C6H6.bond_length_CC_cccbdb (Ch. 0) | benzene C–C (between 1.339 and 1.536) | 1.397 | Å | CCCBDB |
| species.C6H6.uv_bands_gas_james, uv_absorption_cyclohexane_photochemcad (book) | benzene bands 178.0, 204.2, 254.8 nm | | nm | James et al. 2019; PhotochemCAD |
| species.C40H56.uv_vis_absorption_hexane_photochemcad (book) | β-carotene λ_max | 451.0 | nm | PhotochemCAD |
| materials.cyanine_dyes (book) | cyanine series for the box-model comparison | 485.0; 582.0; 687.5 | nm | PhotochemCAD |
| history.huckel-benzene-1931 | Hückel 1931, Z. Phys. 70, 204 | | | Crossref metadata |

**Derivations checked.** Hydrogenation enthalpies (298 K, gas): cyclohexene −118.78, benzene −206.00 kJ/mol;
3 × (−118.78) − (−206.00) = −150.3 kJ/mol: benzene is 150 kJ/mol more stable than three isolated double bonds.

## 20.3 Mean-field orbitals and the choice of basis

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.energies_cccbdb | total energies, HF, B3LYP, MP2, CCSD, CCSD(T) × STO-3G, 3-21G, 6-31G*, cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ | HF: −74.965901 … −76.066676 | E_h | CCCBDB calculated energies |
| species.H2O.koopmans_ie_hf_cccbdb | −ε_HOMO (HF) for 11 basis sets; experimental vertical IE | STO-3G 10.684 … aug-cc-pVQZ 13.918; exp 12.600 | eV | CCCBDB Koopmans comparison |
| species.H2O.geometry_calc_cccbdb | r_OH and angle at HF/STO-3G, 6-31G*, cc-pVTZ, cc-pVQZ (and correlated levels, 20.4) | HF/STO-3G 0.9894, 100.027; HF/cc-pVQZ 0.9396, 106.219 | Å; degree | CCCBDB calculated geometries |
| species.H2O.hf_orbital_energies_cccbdb (20.1) | orbital energies | | E_h | CCCBDB |
| history.hartree-scf-1928, fock-1930, koopmans-theorem-1934 | | | | Crossref metadata |

**Derivations checked.** HF energy from STO-3G to aug-cc-pVQZ falls by 1.1008 E_h, monotonically through the seven
stored bases (variational: a better basis gives a lower energy). Koopmans IE converges to
13.92 eV, 1.3 eV above experiment; the HOMO energy from HF/cc-pVTZ (−0.5054 E_h = 13.753 eV) matches the Koopmans table
(13.752).

## 20.4 Beyond the mean field: correlation, density functionals and predictions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.energies_cccbdb (20.3) | correlation energy within a basis | | E_h | CCCBDB |
| species.H2O.geometry_calc_cccbdb | r_OH, angle: B3LYP/6-31G*, B3LYP/cc-pVTZ, MP2/6-31G*, MP2/cc-pVTZ, CCSD(T)/cc-pVTZ, CCSD(T)/cc-pVQZ | CCSD(T)/cc-pVQZ 0.9579, 104.116 | Å; degree | CCCBDB |
| species.H2O.vibrational_frequencies_calc_cccbdb | harmonic ν1, ν2, ν3 and CCCBDB scale factor: HF/STO-3G, HF/6-31G*, HF/cc-pVTZ, B3LYP/6-31G*, B3LYP/cc-pVTZ, MP2/cc-pVTZ, CCSD(T)/cc-pVTZ | B3LYP/cc-pVTZ 3800, 1640, 3901; 0.9666 | cm⁻¹ | CCCBDB calculated frequencies |
| species.H2O.vibrational_frequencies_cccbdb | experimental fundamentals and harmonics | 3657, 1595, 3756; 3832, 1649, 3943 | cm⁻¹ | CCCBDB (Shimanouchi; Huber–Herzberg) |
| species.H2O.bond_length_OH_cccbdb, bond_angle_HOH_cccbdb (Ch. 0) | experimental structure | 0.958; 104.4776 | Å; degree | CCCBDB |
| species.CH3OH.timings_cccbdb | wall-clock single-point times, methanol, HF, B3LYP, MP2FC, CCSD, CCSD(T) × 6 bases, and basis-function counts (38–184) | HF/cc-pVTZ 277 s; CCSD(T)/aug-cc-pVTZ 16073 s | s | CCCBDB timings comparison (Gaussian 98, IBM RS6000) |
| history.kohn-sham-1965 | Kohn and Sham 1965 | | | Crossref metadata |

**Derivations checked.**
- Correlation energy E(CCSD(T)) − E(HF): cc-pVTZ −0.2744, cc-pVQZ −0.2943, aug-cc-pVQZ −0.2969 E_h (frozen core,
  basis-limited; not the full correlation energy).
- Geometry against experiment (0.958 Å, 104.48°): HF/cc-pVQZ too short (0.9396) and too wide (106.2°); CCSD(T)/cc-pVQZ
  0.9579 Å, 104.1°.
- Scaled frequencies (scale factor × harmonic): B3LYP/cc-pVTZ 3673, 1585, 3771; MP2/cc-pVTZ 3661, 1569, 3776;
  HF/cc-pVTZ 3756, 1595, 3847 (printed on the page; the same); CCSD(T)/cc-pVTZ 3743, 1626, 3846 (printed 3744: rounding of
  the printed harmonic) against 3657, 1595, 3756 measured.
- Cost exponents from the methanol timings, log–log slope from cc-pVTZ (116 functions) to aug-cc-pVTZ (184): HF 3.41,
  B3LYP 3.17, MP2FC 3.51, CCSD 5.02, CCSD(T) 4.61. A fit over all six bases gives lower slopes (overhead dominates the
  small bases); these are measured times on one old machine, not the formal scalings.

## Missing or uncertain

- **Pauling electronegativity table** (Allred 1961 revision: H 2.20, F 3.98 …): no open source found; Allred, J. Inorg.
  Nucl. Chem. 17, 215 (1961) is not open, and the open Tantardini–Oganov paper (Nat. Commun. 2021) prints only alkali
  values. The CRC Handbook table was not available to read. Section 19.4 can instead derive Pauling differences from
  the stored D_0 values (above) and present the Mulliken scale from IE and EA.
- **Absorption maxima of the linear polyenes** (butadiene, hexatriene, octatetraene) for the Hückel HOMO–LUMO
  comparison in 20.2: no open primary source found. Candidates: OpenStax Organic Chemistry §14.8 (CC BY; 217, 258,
  290 nm, solvent not stated; a textbook, not a paper) or the WebBook UV/Vis files (the butadiene file cites an
  unrelated 1961 paper on allylic cations; not used). The book already holds β-carotene (451.0 nm) and the cyanine series.
- **Formal cost scaling exponents** (HF N⁴, MP2 N⁵, CCSD N⁶, CCSD(T) N⁷): not stored; no open source checked. The
  methanol timings give measured slopes instead.
- **CO polarity**: the sign (C⁻O⁺) is taken from an open 2015 paper that cites the measurements; the first measurement
  (Rosenblum, Nethercot and Townes, Phys. Rev. 109, 400 (1958)) was identified only by its title in Lovas and Krupenie
  (JPCRD 3, 245 (1974), whose Table 1 gives μ_0 = 0.112(5) D).
- **Pohl et al. state label**: the paper prints "X̃2A1" for the (1b1)⁻¹ ion state; a b1 hole gives 2B1, so this is likely
  a misprint. The values are secondary (0.1 eV, citing refs. 25–29); the CCCBDB lists 12.600 eV as the experimental
  vertical first IE.
- **O2+ X row**: the page text read shows "197.3 [26]" in the T_e column of the X 2Πg row (probably spin–orbit
  structure); stored as `T_e_printed`, footnote 26 not read. The checker should confirm.
- **N electron affinity**: not listed by the CCCBDB (N⁻ is not bound); nitrogen is left out of the Mulliken set.
- **H2+ r_e**: Huber–Herzberg's 1.052 Å vs the Born–Oppenheimer 1.057 Å (calculation); flagged in the entry.
- **Magnetic susceptibility of liquid O2** (Chapter 19 opener): not stored; the triplet ground state is the stored
  evidence. **H2O photoelectron spectrum with more digits**, **Walsh-diagram species** (CH2, NH2, BeH2): not stored
  (CCCBDB lookups by CAS fell back to another molecule); H2O and H2S suffice for a qualitative Walsh diagram.
- **Uncertainties**: B2 and C2 formation enthalpies (Gurvich) carry ±15 and ±10 kJ/mol, so D_0(B2) and D_0(C2) are good
  to about 0.1–0.15 eV; the O atom's ATcT value is printed with uncertainty 0.00.
- **History entries** are bibliographic attributions (Crossref metadata checked); the papers were not read. The
  descriptions of Fock's and Pauling's papers are the standard account, as the entries say.

## New keys (for the merge)

New `standards` key: `debye`. New species keys (with `_name`): `F2`, `C2`, `B2`, `B`, `HBr`, `LiF`, `H2S`, `H2+`,
`N2+`, `O2+`, and `HF` (the book has added `HF` since; its `_name` is kept). New history keys: `born-oppenheimer-1927`,
`heitler-london-1927`, `pauling-electronegativity-1932`, `mulliken-electronegativity-1934`, `huckel-benzene-1931`,
`hartree-scf-1928`, `fock-1930`, `koopmans-theorem-1934`, `kohn-sham-1965`.

Properties:
- species.B2, C2, F2, H2+: diatomic_constants_X_huber_herzberg
- species.N2+, O2+: diatomic_constants_states_huber_herzberg
- species.O2: electronic_states_huber_herzberg, ionization_energy_cccbdb
- species.H, B, C, N, O, F, Cl, Li, Na, B2, C2, HF, HCl, CO, NaCl, LiF: dHf_0_g_cccbdb
- species.H2, N2, CO, HF, HCl: ionization_energy_cccbdb
- species.H, B, C, O, F, Cl, Li, Na: electron_affinity_cccbdb
- species.H2, N2, HF: zpe_irikura_cccbdb
- species.HF, HCl, HBr, HI, CO, LiF, NaCl, KCl: bond_length_<XY>_cccbdb, dipole_moment_cccbdb
- species.H2O, NH3: dipole_moment_cccbdb
- species.CH4: bond_length_CH_cccbdb, bond_angle_HCH_cccbdb; species.NH3: bond_length_NH_cccbdb, bond_angle_HNH_cccbdb
- species.C2H4: bond_length_CC_cccbdb, bond_length_CH_cccbdb, bond_angle_HCH_cccbdb, bond_angle_HCC_cccbdb
- species.C2H2: bond_length_CC_cccbdb, bond_length_CH_cccbdb; species.H2S: bond_length_SH_cccbdb, bond_angle_HSH_cccbdb
- species.H2+: hf_calc_cccbdb
- species.H2O: photoelectron_vertical_be_pohl, hf_orbital_energies_cccbdb, koopmans_ie_hf_cccbdb, energies_cccbdb,
  geometry_calc_cccbdb, vibrational_frequencies_calc_cccbdb, vibrational_frequencies_cccbdb
- species.CH3OH: timings_cccbdb

`registry_json.merge` trial into a copy of the book registry (2026-11-14): 81 items added, no conflicts.
