# Chapters 17 and 18 registry values (Sections 17.1–17.3, 18.1–18.4)

Registry agent, 2026-11-14. All values are in the sandbox copy `sandboxes/r17/registry/data.json` with
full source, conditions, `added_by` and `retrieved: 2026-11-14`; this note lists them in short form.
28 items were added: 10 constants, 1 standards table, 11 new properties of existing species (H, He, Li,
C, Na, Hg), one new species key (`D`), two new `materials` keys, three `history` keys and one new
top-level group, `atomic_data` (with its own `_about`), holding three cross-element tables. A script
compared every existing key with a copy taken before the edit: none was changed or removed. The file was
written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses with
`python -I`, and loads through `book/compute/registry.py` (executed unchanged with its root pointed at
the sandbox). A trial `registry_json.py merge` into a copy of the current book registry adds 28 items
with no conflicts.

**Conventions.** Per-atom spectroscopic data go under `species.<symbol>` (the hydrogen atom is already
`species.H`), named `energy_levels_asd` and `<series>_lines_asd`; tables that span many elements go in
the new group `atomic_data`. Values were read by script from the downloaded NIST outputs (CODATA ASCII
table, ASD CSV output, CCCBDB HTML), not typed; values read from PDFs (history, ITS-90, BioNumbers,
papers) were typed as printed. Energy levels are in cm-1 above the ground level, wavelengths in angstrom,
as ASD prints them; each row keeps ASD's `flag` ('[' semi-empirical, '(' ab initio, '' evaluated
experiment) and reference code; `printed` keeps trailing zeros that JSON drops. ASD switches media at
2000 angstrom (vacuum below, standard air above); each line row carries its `medium`, and the two Hg
lines were fetched in two queries so that each file has one medium. One source per table throughout.

All checks: scratch script `r17_check.py` (python -I), reading the values through
`book/compute/registry.py`; hbar = h/2π, eV = e (exact).

## Constants (all sections)

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.R_inf | Rydberg constant (± 0.000012) | 10973731.568157 | m-1 | CODATA 2022 (NIST table) |
| constants.a_0 | Bohr radius (± 0.00000000082e-11) | 5.29177210544e-11 | m | CODATA 2022 |
| constants.alpha | fine-structure constant (± 0.0000000011e-3) | 7.2973525643e-3 | 1 | CODATA 2022 |
| constants.m_e | electron mass | 9.1093837139e-31 | kg | CODATA 2022 |
| constants.m_p | proton mass | 1.67262192595e-27 | kg | CODATA 2022 |
| constants.m_d | deuteron mass | 3.3435837768e-27 | kg | CODATA 2022 |
| constants.m_alpha | alpha particle (4He nucleus) mass | 6.6446573450e-27 | kg | CODATA 2022 |
| constants.E_h | Hartree energy | 4.3597447222060e-18 | J | CODATA 2022 |
| constants.mu_B | Bohr magneton | 9.2740100657e-24 | J T-1 | CODATA 2022 |
| constants.g_e | electron g factor (negative in CODATA) | −2.00231930436092 | 1 | CODATA 2022 |
| constants.h, c, e, epsilon_0 (existing) | exact SI constants (h, c, e exact; ε0 measured) | | | CODATA 2022 |

None of the new constants is exact; each carries its CODATA standard uncertainty. hbar, the Rydberg
energy in eV and E_h in eV are derived (not stored).

**Checked:** R_inf from m_e e⁴/(8ε0²h³c) = 10973731.5681 m-1 (stored .568157); a_0 = ε0h²/(πm_e e²)
= 5.29177210544e-11 m; α = e²/(2ε0hc), 1/α = 137.035999178; E_h = 2R_inf hc = 4.35974472221e-18 J =
27.211386246 eV; R_inf hc = 13.605693123 eV; μ_B = eħ/2m_e = 9.27401006574e-24 J T-1. R_H =
R_inf/(1 + m_e/m_p) = 109677.583 cm-1, R_D = 109707.427 cm-1; μ/m_e = 0.999456 (H).

## 17.1 The energy levels and spectrum of hydrogen

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H.energy_levels_asd | H I levels: 1s; 2s, 2p1/2, 2p3/2; 3s, 3p, 3d (fine structure); shell rows n = 2–12; limit | n = 2: 82259.158; limit 109678.77174307 | cm-1 | NIST ASD 5.12 (Kramida, ADNDT 96, 586 (2010)) |
| species.H.lyman_lines_asd | Lyman n = 2–5 → 1, vacuum, observed and Ritz, A values | Lyman α 1215.6701 | Å | NIST ASD 5.12 |
| species.H.balmer_lines_asd | Balmer n = 3–8 → 2, standard air | Hα Ritz 6562.819, obs. 6562.79 | Å | NIST ASD 5.12 |
| species.D.energy_levels_asd | D I: 1s, shells 2, 3 (bracketed), limit | limit 109708.61455299 | cm-1 | NIST ASD 5.12 (Kramida 2010) |
| species.D.balmer_alpha_asd | D Balmer α, air (Ritz only) | 6561.012 | Å | NIST ASD 5.12 |
| atomic_data.ionization_energies_asd | rows He II, Li III, Be IV (hydrogen-like ions) and H I | 54.4177655282; 122.45435913; 217.71858459; 13.598434599702 | eV | NIST ASD 5.12 (ab initio values, Yerokhin and Shabaev 2015) |
| atomic_data.ionization_energies_hydrogenlike_asd_cm | same for H, He+, Li2+ in cm-1 | 109678.77174307; 438908.87884; 987661.0139 | cm-1 | NIST ASD 5.12 |
| constants.R_inf, m_e, m_p, m_d, m_alpha, E_h | Rydberg formula, reduced mass | | | CODATA 2022 |

**Derivations checked.**
- Shell levels against the Rydberg formula T_n = IE(1 − 1/n²): agree within 0.08 cm-1 (n = 2) to
  0.007 cm-1 (n = 12); IE(H)/R_H = 1.0000108 (IE exceeds R_H by 1.188 cm-1: relativistic and QED terms).
- Lyman α λ_vac = 1/(82259.158 cm-1) = 121.56701 nm (ASD Ritz 1215.6701 Å); Rydberg formula with R_H:
  121.568 nm. Lyman limit 91.175 nm.
- Hα: 97492.304 − 82259.158 = 15233.146 cm-1, λ_vac = 656.463 nm; ASD air 656.2819 nm; vacuum/air
  1.000276–1.000283 across the series; Rydberg formula 656.470 nm (vacuum). Balmer limit 364.70 nm.
- Z² scaling: IE(He+)/IE(H) = 4.0018 (reduced-mass prediction 4(1 + m_e/m_p)/(1 + m_e/m_α) = 4.0016);
  IE(Li2+)/IE(H) = 9.0050; IE(Be3+)/IE(H) = 16.0106. IE/(Z²R_M): H 1.0000108, He+ 1.0000451.
- Reduced mass, H against D: IE(D)/IE(H) = 1.0002721 against (1 + m_e/m_p)/(1 + m_e/m_d) = 1.0002721;
  Hα − Dα = 1.807 Å (air, Ritz) against 1.785 Å predicted from the masses alone.

## 17.2 Shapes and sizes of orbitals

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.a_0 | size scale n²a_0 | | m | CODATA 2022 |
| materials.rydberg_atoms.interstellar_carbon_stepkin | carbon radio recombination lines toward Cas A, δ transitions (Δn = 4) of C994–C1009 near 26 MHz | n 994–1009 | 1 | Stepkin et al., MNRAS 374, 852 (2007), arXiv:astro-ph/0610407 |
| materials.rydberg_atoms.laboratory_strontium_ye | laboratory Sr Rydberg atoms by two-photon laser excitation | n 300–500 | 1 | Ye et al., Phys. Rev. A 88, 043430 (2013), arXiv:1309.7359 |
| materials.escherichia_coli.cell_length_bionumbers | E. coli cell length (for "the size of a bacterium") | 1.94–2.72 | µm | BioNumbers BNID 100001 (Grossman et al., J. Bacteriol. 152, 35 (1982)) |

**Derivations checked.**
- n²a_0: 0.529 µm at n = 100 (diameter 1.06 µm, about half an E. coli cell); 4.76 µm at n = 300,
  13.2 µm at n = 500, 53.9 µm at n = 1009; 1009² = 1.02e6 (the paper's "more than a million times
  larger"). Mean radius of an s state ⟨r⟩ = 1.5 n²a_0 (0.794 µm at n = 100). Binding energy at n = 1009:
  R_inf hc/n² = 1.34e-5 eV.
- Δn = 4 line frequency R_inf c(1/n² − 1/(n + 4)²): 26.6 MHz (n = 994) to 25.5 MHz (n = 1009),
  matching the observed 26 MHz band.

## 17.3 Electron spin and the fine structure of spectra

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| history.stern-gerlach-1922 | the experiment: night of Feb. 7–8, 1922, Frankfurt, Gerlach alone; two discrete beams, no undeflected atoms; 8 h exposure; deposit developed; paper received March 1, 1922; splitting about 0.2 mm; moment = μ_B within about 10% | | | Gerlach and Stern, Z. Phys. 9, 349 (1922) (Bauer's translation, arXiv:2301.11343); Schmidt-Böcking et al., EPJ H 41, 327 (2016), Sect. 2; Friedrich and Herschbach, Daedalus 127(1) (1998), pp. 180–181 |
| history.stern-gerlach-cigar | the cheap, sulfurous cigar that turned the silver trace into black silver sulfide | | | Friedrich and Herschbach 1998, pp. 178–179, notes 11 and 15 (p. 188) |
| history.stern-gerlach-postcard | postcard to Bohr with the photograph and its message | | | Friedrich and Herschbach 1998, note 19 (p. 188); Schmidt-Böcking et al., Sect. 2 |
| atomic_data.ionization_energies_asd (Ag row) | silver ground configuration [Kr]4d10 5s, level ²S1/2 | | | NIST ASD 5.12 |
| constants.mu_B, g_e | spin magnetic moment | | | CODATA 2022 |
| species.H.energy_levels_asd | fine structure of n = 2 and 3; Lamb shift | | cm-1 | NIST ASD 5.12 |
| species.Na.energy_levels_asd | Na I: 3s, 3p ²P1/2, ²P3/2, 4s, 3d, 4p, limit | 3p: 16956.17025, 16973.36619 | cm-1 | NIST ASD 5.12 (Sansonetti, JPCRD 37, 1659 (2008)) |
| species.Na.d_lines_asd | D2 and D1, standard air, A values | 5889.95095; 5895.92424 | Å | NIST ASD 5.12 |

**Derivations checked.**
- Hydrogen n = 2: 2p ²P3/2 − ²P1/2 = 0.36589 cm-1 (10.969 GHz) against the Dirac value α²R_inf/16 =
  0.36523 cm-1; Lamb shift 2s ²S1/2 − 2p ²P1/2 = 0.035286 cm-1 (1.0578 GHz).
- Sodium: 3p splitting 17.19594 cm-1 (2.1320 meV); vacuum D2 589.158 nm, D1 589.756 nm; D1 − D2 =
  5.973 Å in air; vacuum/air 1.000277; A(D2)/A(D1) = 1.003; n*(3s) = (R_inf/IE)^½ = 1.627.
- Spin moment: g_e/2 = −1.00115965218046 (μ_e in units of μ_B).

## 18.1 Variation and perturbation: two ways to approximate

No data needed: the outline's examples (particle in a box, harmonic oscillator, a sloped box floor, a
slightly anharmonic oscillator) are model systems. If the writer wants a real anharmonic molecule, use the
vibrational constants stored for Chapter 15 or Part IV (not added here).

## 18.2 Two electrons: estimating the energy of helium

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| atomic_data.ionization_energies_asd (He I, He II rows) | first and second ionization energies of He | 24.587389011; 54.4177655282 | eV | NIST ASD 5.12 (He I: Kandula et al., PRL 105, 063001 (2010); He II ab initio) |
| constants.E_h | atomic unit of energy | | J | CODATA 2022 |
| species.He.energy_levels_asd | He I: 1s², 1s2s ³S1, ¹S0, 1s2p ³P2,1,0, ¹P1, limit | 1s2s ³S1 159855.971776 | cm-1 | NIST ASD 5.12 (Drake 2023, bracketed) |
| species.Li.energy_levels_asd | Li I: 2s, 2p, 3s, 3p, 3d, limit (shielding and penetration) | 2p1/2 14903.66; limit 43487.11420 | cm-1 | NIST ASD 5.12 (Moore 1949; limit Bushaw et al. 2007) |

**Derivations checked.**
- Experiment: E = −(IE1 + IE2) = −79.0052 eV = −2.90339 E_h.
- No repulsion −4 E_h (−108.85 eV, 37.8% too low); first-order perturbation −2.75 E_h (−74.83 eV,
  5.28% above experiment); variation with Z_eff = 27/16 = 1.6875: −2.84766 E_h (−77.49 eV, 1.92% above).
  The finite nuclear mass (factor 0.999863) is ignored, as the text will.
- Penetration: Li 2p − 2s = 14903.66 cm-1 (1.848 eV), while hydrogen's 2s and 2p coincide; effective
  quantum numbers n* = (R_inf/T)^½: 2s 1.589, 2p 1.959, 3s 2.596, 3p 2.956, 3d 2.999 (quantum defects
  0.41, 0.04, 0.40, 0.04, 0.00).

## 18.3 The Pauli principle and the order of filling

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| atomic_data.ionization_energies_asd | first IEs of H–Kr (Z = 1–36), Rb, Ag, Cd, Cs, Au, Hg, with ground configurations and levels; Li II | e.g. Cr [Ar]3d5 4s ⁷S3; Cu [Ar]3d10 4s ²S1/2 | eV | NIST ASD 5.12 ionization energies |
| atomic_data.homonuclear_bond_lengths_cccbdb | r_e of H2, Li2, Na2, K2, F2, Cl2, Br2, I2 (atomic-size trend down groups 1 and 17) | Li2 2.673 … K2 3.905; F2 1.412 … I2 2.665 | Å | CCCBDB Release 22, diatomic bond-length table |
| standards.its90_fixed_points | Hg triple point; Zn, Ag, Au, Cu freezing points (relativistic effects: liquid mercury) | Hg 234.3156; Zn 692.677; Au 1337.33; Ag 1234.93 | K | ITS-90, Metrologia 27, 3 (1990), Table 1 (via NIST TN 1265) |
| constants.alpha | 1s electron speed v/c ≈ Zα for heavy atoms | | 1 | CODATA 2022 |

**Derivations checked.**
- IE trend: maxima at the noble gases; dips at B (after Be), O (after N), Al (after Mg), S (after P),
  Ga (after Zn), small dips among the 3d metals (V, Co, Ni). Ground configurations of Cr and Cu as stated.
- Half bond lengths: H 0.3705; Li 1.3365, Na 1.5395, K 1.9525; F 0.706, Cl 0.994, Br 1.1405,
  I 1.3325 Å. H2 equals the existing species.H2.bond_length_HH_cccbdb (0.741 Å).
- Relativistic: Zα = 0.584 for Hg (Z = 80), 0.576 for Au; Lorentz factor at that speed 1.23. Hg TP
  −38.8344 °C; Zn freezes at 419.527 °C (T90 − 273.15 reproduces every stored t90).

## 18.4 Labeling atomic states: term symbols and Hund's rules

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.C.energy_levels_asd | C I 2s²2p²: ³P0, ³P1, ³P2, ¹D2, ¹S0, limit | 0; 16.4167130; 43.4134567; 10192.657; 21648.030 | cm-1 | NIST ASD 5.12 (Haris and Kramida, ApJS 233, 16 (2017)) |
| species.He.energy_levels_asd (18.2) | singlet and triplet helium | | cm-1 | NIST ASD 5.12 |
| species.Hg.energy_levels_asd | Hg I: 6s² ¹S0, 6s6p ³P0,1,2, ¹P1, limit | ³P1 39412.237; ¹P1 54068.6829 | cm-1 | NIST ASD 5.12 (Saloman, JPCRD 35, 1519 (2006)) |
| species.Hg.resonance_lines_asd | 184.9 nm (¹P1, vacuum) and the intercombination line 253.7 nm (³P1, air), A values | 1849.4994 Å; 2536.521 Å | Å; s-1 | NIST ASD 5.12 |
| species.Na.d_lines_asd (17.3) | the sodium D lines, the classic analytical emission line | | Å | NIST ASD 5.12 |

**Derivations checked.**
- Carbon, Hund's rules: ³P lowest, ¹D at 1.2637 eV, ¹S at 2.6840 eV; ³P0 lowest (shell less than half
  full); intervals ³P2 − ³P1 = 26.997 and ³P1 − ³P0 = 16.417 cm-1, ratio 1.64 (Landé interval rule: 2).
- Helium: 1s2s ¹S0 − ³S1 = 6421.47 cm-1 (0.796 eV); 1s2p ¹P1 − ³P1 = 2048.05 cm-1; triplets lower.
- Mercury: ¹P1 − ³P1 = 14656.45 cm-1; ³P2 − ³P0 = 6397.93 cm-1; A(¹P1)/A(³P1) = 89; λ_vac(³P1) =
  253.728 nm; λ_vac(¹P1) = 184.950 nm (ASD 1849.4994 Å, vacuum).

## Missing or uncertain

- **Atomic radii across a period:** no open, tabulated set of measured atomic radii was found. Rahm,
  Hoffmann and Ashcroft (Chem. Eur. J. 22, 14625 (2016); free copy on Hoffmann's site) give calculated
  density-cutoff radii only in figures, and a 2017 corrigendum (Chem. Eur. J. 23, 4017) was not read;
  Cordero et al. (2008) and Pyykkö and Atsumi (2009) covalent radii are not open. Stored instead: half
  bond lengths of single-bonded X2 molecules for groups 1 and 17 (down-a-group trend). The period-2 X2
  molecules (B2–F2) have bond orders 1–3 and do not give a clean across-the-period trend. The editor
  should choose a radius definition; IEs carry the across-the-period trend.
- **Gold's color:** no sourced number (for example the 5d → 6s absorption onset near 2.4 eV) was found
  in an open source; the relativistic sentence can rest on Zα and the mercury and zinc melting points.
- **Effective nuclear charges** (Clementi and Raimondi 1963, J. Chem. Phys.) are not open; not stored.
  The variational Z_eff = 27/16 for helium is derived, not stored.
- **Stern–Gerlach details:** the size of the splitting is 0.2 mm in Friedrich and Herschbach (and the
  width of the split trace in the 1922 paper) but "about 0.1 mm" in Schmidt-Böcking et al.; the postcard
  is dated February 8, 1922 by Schmidt-Böcking et al. and "early 1922" by Friedrich and Herschbach. The
  cigar story's words are **not a verbatim quotation of Stern**: note 11 of the Daedalus article says the
  story is cast in an "as told to" form from Stern's reminiscences. Friedrich and Herschbach's Physics
  Today article (56(12), 53 (2003)), the usual source for the cigar story, could not be fetched (access
  refused by the tool); the Daedalus article by the same authors was used. The 1922 journal original
  (German) was not read; an English translation (arXiv) was. The oven temperature and field gradient are
  not given in the 1922 paper and were not stored.
- **ASD reference code HDEL** (the H I and D I ionization limits) could not be resolved in the ASD
  bibliography; the values are ASD's ab initio limits. All He I levels are bracketed (semi-empirical,
  Drake's calculations); He II, Li II, Li III and Be IV ionization energies are ab initio.
- **Li I levels** come from Moore's 1949 compilation (±0.10 cm-1), adequate for penetration and quantum
  defects; Li2+ reduced-mass check needs the 7Li nuclear mass, not stored.
- **Lab Rydberg atoms** "n of several hundred": stored Sr n ≈ 300–500 (Ye et al.); the introduction of the
  same paper mentions alkali atoms at n ≈ 300. No record laboratory n was sought.
- **E. coli length** is from BioNumbers (a secondary compilation); the primary paper (J. Bacteriol.
  1982) was not read. Use as an order of magnitude.
- **Overlap with other agents:** the r13 registry agent (Section 13.3, the Balmer formula as data) may
  add hydrogen lines under other keys, and the other Part III agents may add the same CODATA constants
  (m_e, a_0, R_inf, …). The merge keeps the first entry and reports differing fields; the values are
  CODATA 2022 in either case.

## New keys (for the merge)

New top-level group: `atomic_data` (with `_about`): `ionization_energies_asd`,
`ionization_energies_hydrogenlike_asd_cm`, `homonuclear_bond_lengths_cccbdb`.

New constants: `R_inf`, `a_0`, `alpha`, `m_e`, `m_p`, `m_d`, `m_alpha`, `E_h`, `mu_B`, `g_e`.

New standards key: `its90_fixed_points`.

New species key: `D` (with `_name`): `energy_levels_asd`, `balmer_alpha_asd`.

New properties of existing species:
- species.H: `energy_levels_asd`, `lyman_lines_asd`, `balmer_lines_asd`
- species.He: `energy_levels_asd`
- species.Li: `energy_levels_asd`
- species.C: `energy_levels_asd`
- species.Na: `energy_levels_asd`, `d_lines_asd`
- species.Hg: `energy_levels_asd`, `resonance_lines_asd`

New materials keys (each with `_name`): `rydberg_atoms` (`interstellar_carbon_stepkin`,
`laboratory_strontium_ye`), `escherichia_coli` (`cell_length_bionumbers`).

New history keys: `stern-gerlach-1922`, `stern-gerlach-cigar`, `stern-gerlach-postcard`.

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-14): 28 items added, no
conflicts.
