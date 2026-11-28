# Chapters 15 and 16 registry values (Sections 15.1–15.3, 16.1–16.3)

Registry agent, 2026-11-14. All values are in the sandbox copy `sandboxes/r15/registry/data.json` with
full source, conditions, `added_by` and `retrieved: 2026-11-14`; this note lists them in short form.
61 items were added: 3 constants, 9 stable nuclides (each with `_name` and `relative_atomic_mass`, plus two
isotopic compositions), 13 new species properties (3 new species keys), 7 new `materials` keys, 1 new
`kinetics` key and 6 `history` entries. A script compared every existing key with a copy taken before the
edit: none was changed or removed. The file was written with `tools/registry_json.py` `dump()` (re-dump
byte-identical, LF endings), parses, and loads through `book/compute/registry.py` (executed unchanged with
its root pointed at the sandbox). A trial `registry_json.py merge` into a copy of the book registry as it
stood at the end of this run adds 35 items (whole new keys plus new properties of existing species). In the
meantime the Chapter 13–14 and 17–18 registry agents' `constants.m_e` and `constants.m_p` had reached the book
with the same CODATA 2022 values; `merge` keeps the book's entries and reports only their differing
metadata (source wording, derive, added_by) for those two keys, so mine are simply not merged. Every other
item is new to the book.

**Conventions.** Physical constants in `constants` (CODATA 2022 from the NIST pages). Stable nuclides go in
the existing `nuclides` group, keyed like `C-14` (`H-1`, `Cl-35`), with the relative atomic mass A_r
(mass = A_r m_u). Diatomic spectroscopic constants are stored per molecule, one entry per isotopologue,
as `species.<formula>.diatomic_constants_X_huber_herzberg` (value = a dict of the ground-state row,
`unit` a dict); the centrifugal distortion constant is stored as `D_e_centrifugal`, so it cannot be
mistaken for a dissociation energy. Values printed in square brackets by the WebBook are stored under
`*_bracketed` names (see O2). Tables from one source are one entry (a list of rows). Dyes, quantum dots,
surface states and corrals are in `materials` (one key per system); the enzyme is in `kinetics`.

All checks: scratch script `r15_check.py` (python -I), reading the values through
`book/compute/registry.py`; ħ = h/2π (exact), 1 eV = e × 1 J/C, R = k_B N_A.

## 15.1 The particle in a box

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.m_e | electron mass (±0.0000000028e-31) | 9.1093837139e-31 | kg | CODATA 2022, NIST CUU |
| constants.h, constants.e, constants.c, constants.k_B (existing) | exact SI constants | | | SI 2019 |
| materials.cyanine_dyes.oxacarbocyanine_series_photochemcad | λmax and ε of three oxacarbocyanines in ethanol (C3, C5, C7 = trimethine, pentamethine, heptamethine) | 485.0; 582.0; 687.5 nm (ε 149000; 238000; 220000) | nm; L mol-1 cm-1 | PhotochemCAD 2.1a database (Du 1998; Dixon 2005) via OMLC, entries 015, 094, 053 |
| species.C40H56.uv_vis_absorption_hexane_photochemcad | β-carotene in hexane (a polyene, 11 C=C) | 451.0 (ε 139500) | nm; L mol-1 cm-1 | same database, entry 041 |
| species.C6H6.bond_length_CC_cccbdb (existing) | a conjugated C–C bond length for the box length | 1.397 | Å | CCCBDB |

**Derivations checked.**
- ħ = 1.054571818e-34 J s; ħ²/(2m_e) = 3.80998 eV Å².
- Cyanines: hc/λ = 2.556, 2.130, 1.803 eV; the maximum moves 97.0 and 105.5 nm per added CH=CH (the
  free-electron model predicts a nearly constant step). The maximum of each downloaded spectrum lies at the
  stated wavelength (484.99, 581.99, 687.49 nm; β-carotene 450.99 nm).
- The box length and the π-electron count are model choices for the writer; nothing about them is stored.

## 15.2 Boxes in more dimensions, and tunneling

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| materials.quantum_dots_cdse.band_gap_range_nobel2023 | CdSe band gap, bulk to smallest dots | 1.8 to 3 | eV | Nobel Committee, Scientific Background 2023, p. 1 |
| materials.quantum_dots_cdse.size_range_murray_1993 | CdSe nanocrystallites of Murray, Norris and Bawendi (hexane, room temperature) | 12 to 115 | Å | same, p. 8, Fig. 4 caption |
| materials.scanning_tunneling_microscope.barrier_height_binnig_rohrer | STM vacuum barrier: expected about 5 eV; first measurement more than 4 eV | 5; 4 | eV | Binnig and Rohrer, Nobel lecture 1986, p. 397 |
| materials.scanning_tunneling_microscope.tip_sample_distance_nobel1986 | tip–sample distance, "about two atom diameters" | 1e-7 | cm | Nobel press release, 15 Oct 1986 |
| materials.quantum_corral_cu111.ring_crommie_1993 | IBM corral: radius, number of Fe atoms (4 K, Cu(111)) | 71.3; 48 | Å; 1 | Crommie, Lutz and Eigler, Science 262, 218 (1993), abstract |
| materials.cu111_surface_state.fiete_heller | Cu(111) surface state: E0, m*/m_e, λF, density | −450; 0.38; 29.5; 7e13 | meV; 1; Å; cm-2 | Fiete and Heller, RMP 75, 933 (2003), arXiv v2, Sec. II, p. 2 |
| materials.quantum_corral_ag111.circular_corral_li_2020 | Ag(111) corral of the CC BY 4.0 image: radius, Fe atoms, T | 4.5; 12; 4.7 | nm; 1; K | Li et al., Nat. Commun. 11, 1400 (2020), Fig. 1a, Methods |
| materials.quantum_corral_ag111.ag111_surface_state_li_2020 | Ag(111) surface state: E0, m*/m_e | −65; 0.42 | meV; 1 | same, Results |
| constants.m_p | proton mass (±0.00000000052e-27) | 1.67262192595e-27 | kg | CODATA 2022, NIST CUU |
| kinetics.soybean_lipoxygenase.hu_2014_table1 | hydrogen tunneling in soybean lipoxygenase: kcat, Ea, A, KIE for wild type (30 °C) and a double mutant | WT: 297 s-1, 2.1 kcal mol-1, 9e3 s-1, KIE 81(5); DM: KIE 537(55) at 35 °C, 729(26) at 30 °C | as printed | Hu et al., JACS 136, 8157 (2014), Table 1 |

**Derivations checked.**
- CdSe gap → wavelength: 689 nm (1.8 eV), 413 nm (3 eV).
- Tunneling decay constant κ = (2m_eφ)^½/ħ = 1.025 Å⁻¹ (φ = 4 eV), 1.146 Å⁻¹ (5 eV); the current falls by
  exp(−2κ × 1 Å) = 0.129 and 0.101 per added 0.1 nm, about a factor of 10.
- Cu(111): k_F = (2m*|E0|)^½/ħ = 0.2119 Å⁻¹, λF = 29.66 Å (printed 29.5; E0 is printed as "≈ −450 meV"),
  n = k_F²/2π = 7.14e13 cm⁻² (printed ≈ 7e13).
- IBM corral as a circular box: ħ²/(2m*R²) = 1.972 meV; lowest level (j01 = 2.4048) 11.4 meV above E0; at
  the Fermi energy j ≈ 15.1, so many states lie below E_F. Ag corral (R = 4.5 nm, m* = 0.42): 4.48 meV,
  lowest level 25.9 meV above E0 (the Bessel zeros are for the compute script).
- Ag(111) wavelength at −6 meV from m* = 0.42 and E0 = −65 meV: 7.79 nm (the paper quotes ~7.8 nm).
- m_p/m_e = 1836.15 (for an electron-against-proton tunneling comparison, κ ∝ m^½).
- Lipoxygenase wild type, Arrhenius at 303.15 K: A exp(−Ea/RT) = 276 s⁻¹ against the tabulated 297 s⁻¹
  (within the stated uncertainty of A).

## 15.3 Quantized vibration

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.m_u | atomic mass constant (±0.00000000052e-27) | 1.66053906892e-27 | kg | CODATA 2022, NIST CUU |
| nuclides.H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, Cl-37, I-127 .relative_atomic_mass | relative atomic masses (12C exact) | 1.00782503223; 2.01410177812; 12; 14.00307400443; 15.99491461957; 18.99840316273; 34.968852682; 36.965902602; 126.9044719 | 1 | NIST Atomic Weights and Isotopic Compositions, v4.1 |
| nuclides.Cl-35, Cl-37 .isotopic_composition | abundance of the chlorine isotopes | 0.7576; 0.2424 | 1 | same |
| species.{H2, D2, HF, HCl, CO, N2, O2, I2}.diatomic_constants_X_huber_herzberg | ground-state ωe, ωexe, (ωeye), Be, αe, centrifugal De, re | HCl: 2990.9463, 52.8186, 0.22437, 10.593416, 0.307181, 5.3194e-4, 1.274552; CO: 2169.81358, 13.28831, –, 1.93128087, 0.01750441, 6.12147e-6, 1.128323 | cm-1; Å | NIST WebBook, Huber and Herzberg compilation |

The eight molecules: 1H2, 2H2 (D2), H19F, H35Cl, 12C16O, 14N2, 16O2, 127I2.

**Derivations checked** (reduced masses from the nuclide masses; G(v) = ωe(v+½) − ωexe(v+½)² + ωeye(v+½)³):

| Molecule | μ/u | G(0)/cm-1 | G(0)/(kJ mol-1) | fundamental/cm-1 | k_f/(N m-1) | θ_vib/K |
| --- | --- | --- | --- | --- | --- | --- |
| H2 | 0.503913 | 2170.27 | 25.96 | 4158.54 | 575.1 | 6332 |
| D2 | 1.007051 | 1542.37 | 18.45 | 2993.69 | 575.9 | 4483 |
| HF | 0.957055 | 2046.69 | 24.48 | 3958.56 | 965.7 | 5954 |
| HCl | 0.979593 | 1482.30 | 17.73 | 2886.04 | 516.3 | 4303 |
| CO | 6.856209 | 1081.58 | 12.94 | 2143.24 | 1901.9 | 3122 |
| N2 | 7.001537 | 1175.70 | 14.06 | 2329.91 | 2294.8 | 3393 |
| O2 | 7.997457 | 787.11 | 9.42 | 1556.39 | 1176.6 | 2274 |
| I2 | 63.452236 | 107.10 | 1.28 | 213.27 | 172.0 | 309 |

- H2 and D2 have the same force constant within 0.15% (575.1 and 575.9 N m⁻¹): one potential curve, two
  zero-point energies; G(0) differs by 627.9 cm⁻¹. k_BT at 298.15 K is 207.2 cm⁻¹, far below every
  fundamental except that of I2.
- The derived numbers above are checks, not stored; the compute scripts recompute them from the stored data.

## 16.1 Motion on a ring

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C6H6.bond_length_CC_cccbdb (existing) | ring radius (a regular hexagon's radius equals its side) | 1.397 | Å | CCCBDB |
| species.C6H6.uv_bands_gas_james | gas-phase benzene: 1E1u ← 1A1g maximum; 1B1u ← 1A1g lowest vibronic peak (6¹₀) | 178.0 (6.97 eV); 204.2 (6.07 eV) | nm; eV | James et al., RSC Adv. 9, 5453 (2019), Table 1, gas column (from Dawes et al. 2017) |
| species.C6H6.uv_absorption_cyclohexane_photochemcad | the weak 1B2u ← 1A1g band in cyclohexane | 254.8 (ε 210) | nm; L mol-1 cm-1 | PhotochemCAD 2.1a via OMLC, entry 042 (ε from Berlman 1965) |
| constants.m_e (15.1) | | | | |

**Derivations checked.**
- Particle on a ring, six π electrons fill m = 0, ±1; HOMO → LUMO (m = ±1 → ±2): ΔE = 3ħ²/(2m_eR²) =
  5.857 eV, λ = 211.7 nm with R = 1.397 Å: between the measured 1B1u (204.2 nm) and the weak 1B2u band
  (254.8 nm), with the strong 1E1u band at 178.0 nm. The model gives one transition; electron repulsion
  splits it into three bands (stated in the entry's note, for the writer).
- hc/λ reproduces the table's eV values: 6.965 (6.97) and 6.072 (6.07) eV.
- The two benzene entries come from different sources and phases (gas; cyclohexane solution): keep them in
  separate sentences or say so in a table.

## 16.2 Angular momentum as a vector

No data values are needed: the cross product, the commutators and the vector model are worked with
symbols and with ħ (from constants.h). Nothing was stored.

## 16.3 Motion on a sphere and the rigid rotor

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.{HCl, CO, H2, ...}.diatomic_constants_X_huber_herzberg (15.3) | Be, αe, re for moments of inertia | HCl Be 10.593416, re 1.274552; CO Be 1.93128087, re 1.128323 | cm-1; Å | WebBook (Huber and Herzberg) |
| species.CO.rotational_lines_cdms | rest frequencies of 12C16O, J = 1–0, 2–1, 3–2 (±0.0005 MHz); B0 | 115271.2018; 230538.0000; 345795.9899; B0 57635.968 | MHz | CDMS entry 028503 (Müller et al. 2005; Endres et al. 2016) |
| nuclides.* (15.3) | masses for μ and I = μr² | | | NIST |

**Derivations checked.**
- B from r_e and the nuclide masses reproduces B_e: HCl 10.59341 (10.59342), CO 1.93128 (1.93128), HF, N2,
  I2 to the printed digits; H2 60.85403 against 60.85300 (0.002%; cause not checked). r from B_e reproduces
  r_e to five figures.
- CO: CDMS B0 = 57635.968 MHz = 1.922529 cm⁻¹, equal to B_e − α_e/2 from the WebBook row (1.922529 cm⁻¹):
  the two sources agree. 2B0 = 115271.936 MHz against the measured 115271.2018 MHz; the difference 0.73 MHz
  is 4D0 (centrifugal distortion, D = 0.18 MHz = 6.1e-6 cm⁻¹, matching the WebBook value). Line ratios to
  J = 1–0: 1.99996 and 2.99985 (rigid rotor: 2 and 3). Wavelength of the J = 1–0 line: 2.6008 mm.
- O2: B from r_e is 1.44563 cm⁻¹, and B − α_e/2 = 1.43766 cm⁻¹ equals the WebBook's bracketed 1.4376766,
  so the bracketed value is B0, not Be; it is stored as `B_bracketed` with that note.

## History (Chapters 15 and 16)

| Registry path | Fact | Locator | Source |
| --- | --- | --- | --- |
| history.stm-first-tunneling-1981 | first exponential I(s) on the night of March 16, 1981; barrier above 4 eV established vacuum tunneling | pp. 395, 397, 399 | Binnig and Rohrer, Nobel lecture, 1986 |
| history.stm-nobel-1986 | half of the 1986 physics prize to Binnig and Rohrer "for their design of the scanning tunneling microscope" | press release | Royal Swedish Academy of Sciences, 15 Oct 1986 |
| history.quantum-corral-ibm-1993 | 48 Fe atoms, radius 71.3 Å, Cu(111), 4 K STM; Science, 8 Oct 1993; the first quantum corrals | abstract; Fiete and Heller p. 1 | Crommie, Lutz and Eigler 1993 |
| history.quantum-dots-nobel-2023 | Bawendi, Brus and Yekimov, "for the discovery and synthesis of quantum dots" | p. 1 | Nobel Committee, Scientific Background 2023 |
| history.quantum-dots-discovery | Yekimov 1981 (CuCl in glass, 4.2 K, shift ∝ 1/radius²); Brus 1983 (CdS colloids, 4.5 nm fresh, 12.5 nm aged); Murray, Norris and Bawendi 1993 (hot injection) | pp. 4, 6, 8 | same |
| history.co-interstellar-1970 | Wilson, Jefferts and Penzias, "Carbon Monoxide in the Orion Nebula", ApJ 161, L43, July 1970 (for the Chapter 16 opener) | title and record only | Crossref record, doi:10.1086/180567 |

## Missing or uncertain

- **CdSe sizing data and effective masses.** No open primary source was found for a diameter-against-first-
  exciton calibration of CdSe (the standard one, Yu, Qu, Guo and Peng, Chem. Mater. 15, 2854 (2003), is not
  open) or for the electron and hole effective masses and the bulk gap (0.13, 0.45 m_e and 1.74 eV appear
  only in secondary sources: Wikipedia, and a CC BY paper, Kim et al., Nanomaterials 10, 1589 (2020), that
  gives Eg = 1.74 eV without a citation and reports sample sizes inconsistently). Only the Nobel Committee's
  rounded 1.8–3 eV range and the 12–115 Å size range are stored. A quantum-dot worked example can use a
  three-dimensional box with an assumed effective mass, labeled as a model, or the writer can ask for a
  source.
- **Metal work functions** (W tip, Au, Cu(111)) were not stored: the recommended-values review (Derry, Kern
  and Worth, J. Vac. Sci. Technol. A 33, 060801 (2015)) could not be confirmed as open, and the CRC Handbook
  table was not read. The STM example can use Binnig and Rohrer's barrier height (about 5 eV, measured above
  4 eV). In the lecture's text layer the relation sign before "5 eV" is not legible (presumably ≈).
- **Murray 1993 sizes:** the Nobel caption gives "~12 to 115 Å" without saying diameter; the original paper
  was not read.
- **Dissociation energies D0** of H2, HCl and CO were not stored: the WebBook gives D0 of H2 only in footnotes
  as limits and theory values (36118.3 ± 0.5 cm⁻¹ upper limit, 36117.9 cm⁻¹ calculated), D2 as 36748.9 cm⁻¹
  (Herzberg 1970), and nothing for HCl. Zero-point energies follow from ωe and ωexe instead. Chapter 19 needs
  D0 and De; its registry agent should choose one source for them.
- **WebBook flags.** The ground-state rows of N2, O2, I2 and HF carry a "Z" flag after ωe, and N2 and O2 have
  square-bracketed values; the page does not explain them. The O2 bracket was shown by calculation to mark B0.
  The four molecules with flags are best kept for comparison tables; HCl, CO, H2 and D2 carry no flags.
- **NIST isotopic masses:** NIST's version history attributes the masses to AME2012 (version 4.1, 2015); the
  values were copied as served on 2026-11-14. Newer evaluations (AME2020) differ only in the last digits.
- **The `nuclides` group's `_note`** says "Radioactive nuclides"; the new stable nuclides fit the key format
  but the note (an existing value, not changed here) should be widened by the editor when merging.
- **Proton tunneling.** The stored enzyme example (soybean lipoxygenase) transfers a hydrogen atom, which the
  paper calls hydrogen tunneling; the outline's "proton tunneling" should be worded accordingly. The wild-type
  values in Table 1 are from the paper's ref. 13 (Knapp, Rickert and Klinman 2002, not open). The ammonia
  inversion splitting, another classic tunneling example, was not stored because the outline does not name it.
- **Benzene:** the gas-phase table (James et al. 2019) is taken from Dawes et al. 2017 (PCCP, not read) and
  lists no gas value for the 1B2u band; the 254.8 nm band is from a solution spectrum (cyclohexane).
- **Cyanine dye identities:** the OMLC pages name the dyes only as "Oxacarbocyanine (C3)" and so on; the
  N-alkyl groups and counterions are not given (the C5 dye is DODCI according to its cited source). The
  absorption maxima do not depend on the alkyl groups to the stated precision, but the writer should not give
  a full chemical name without checking. Solution temperatures are not stated (room temperature assumed).
- **CO in space, 1970:** only the title, authors and date of Wilson, Jefferts and Penzias were read; do not
  call it the first interstellar CO detection without reading the paper.
- **Quantum corral affiliation:** "IBM" (outline, decision 2) is not stated in the abstract or the review
  passage read; an IBM Research page found by a search returned 404.
- **Zero-point misconception example:** liquid helium's refusal to freeze at 0 K under its vapor pressure (the
  melting pressure of helium-4 near 0 K) was not sourced; add it if the writer wants it.
- **Images:** the Li et al. (2020) Fig. 1 caption carries no third-party credit line (checked in the full-text
  XML); the writer records the image in `registry/images.json`.

## New keys (for the merge)

New constants: `m_e`, `m_u`, `m_p`.
New nuclides (each with `_name`, `relative_atomic_mass`): `H-1`, `H-2`, `C-12`, `N-14`, `O-16`, `F-19`,
`Cl-35`, `Cl-37`, `I-127`; `Cl-35` and `Cl-37` also `isotopic_composition`.
New species keys (with `_name`): `D2`, `HF`, `C40H56`.
New materials keys (with `_name`): `cyanine_dyes`, `quantum_dots_cdse`, `scanning_tunneling_microscope`,
`quantum_corral_cu111`, `cu111_surface_state`, `quantum_corral_ag111`.
New kinetics key (with `_name`): `soybean_lipoxygenase`.
New history entries: `stm-first-tunneling-1981`, `stm-nobel-1986`, `quantum-corral-ibm-1993`,
`quantum-dots-nobel-2023`, `quantum-dots-discovery`, `co-interstellar-1970`.

Properties:
- species.H2, D2, HF, HCl, CO, N2, O2, I2: diatomic_constants_X_huber_herzberg
- species.CO: rotational_lines_cdms
- species.C6H6: uv_bands_gas_james, uv_absorption_cyclohexane_photochemcad
- species.C40H56: uv_vis_absorption_hexane_photochemcad
- materials.cyanine_dyes: oxacarbocyanine_series_photochemcad
- materials.quantum_dots_cdse: band_gap_range_nobel2023, size_range_murray_1993
- materials.scanning_tunneling_microscope: barrier_height_binnig_rohrer, tip_sample_distance_nobel1986
- materials.quantum_corral_cu111: ring_crommie_1993
- materials.cu111_surface_state: fiete_heller
- materials.quantum_corral_ag111: circular_corral_li_2020, ag111_surface_state_li_2020
- kinetics.soybean_lipoxygenase: hu_2014_table1

Overlap with the other Part III registry agents: `constants.m_e` and `m_p` are already in the book (same
values; keep the book's), and the nuclide masses and diatomic entries may overlap with Chapter 19's. The names chosen here are specific to their source, so a different choice elsewhere
becomes a second key, not a conflict; the orchestrator may want to keep one.
