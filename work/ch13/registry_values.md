# Chapters 13 and 14 registry values (Sections 13.1–13.4, 14.1–14.4)

Registry agent r13, 2026-11-14. All values are in the sandbox copy `sandboxes/r13/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-14`; this note lists them in short form.
37 entries were added: 5 constants, 1 standard, 8 species properties (one new species key, `Ca+`),
7 materials properties under 6 new materials keys, and 16 history entries. A script compared every
existing key with a copy taken before the edit: none was changed or removed. The file was written with
`tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses, and loads through
`book/compute/registry.py` (executed unchanged with its root pointed at the sandbox). A trial
`registry_json.py merge` into a fresh copy of the book registry adds 36 items (whole new keys plus new
properties of existing species) with no conflicts.

**Conventions.** CODATA 2022 constants go in `constants` (exact ones marked exact; ħ is not stored, compute
scripts use h/2π). Atomic lines are species properties, one table per element from one source (NIST
Handbook of Basic Atomic Spectroscopic Data, SRD 108), air wavelengths in ångström as printed, with the
printed intensity and reference code; names such as "H-alpha" or "D2" and the upper level n are the
agent's labels and are marked as such. Stars, the cosmic microwave background, the baseball and the
double-slit experiment are `materials` keys. Classic experiments and dates are `history` entries with
page locators; Nobel Prize motivations are quoted from NobelPrize.org. Papers that could not be read
are cited from Crossref bibliographic data only, and each such entry says so.

All checks: scratch script `r13_check.py` (python -I), reading the values through `book/compute/registry.py`;
R = k_B N_A, ħ = h/2π.

## 13.1 Waves: wavelength, frequency and speed

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.c (existing) | speed of light, exact | 299792458 | m s-1 | SI Brochure |
| materials.visible_light.wavelength_range_nasa (existing) | visible range | 380–700 | nm | NASA |
| constants.Delta_nu_Cs (existing) | microwave example (cesium clock), λ = 3.26 cm | 9192631770 | Hz | SI Brochure |
| species.Na.D_lines_nist_handbook | yellow sodium doublet D2, D1 (visible example) | 5889.950; 5895.924 | Å (air) | NIST SRD 108 |
| species.Ne.line_6328_nist_handbook | red He–Ne laser line | 6328.1646 | Å (air) | NIST SRD 108 |
| species.Cu.K_alpha1_xray_nist | Cu Kα1 X-ray line (X-ray end of the spectrum) | 1.54059290(50) | Å | NIST SRD 128 (Deslattes et al. 2003) |

## 13.2 Light comes in packets

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.h, k_B, e (existing) | exact SI constants | | | CODATA 2022 |
| constants.b_wien | Wien constant per unit wavelength, exact (truncated) | 2.897771955e-3 | m K | CODATA 2022 |
| constants.b_wien_freq | Wien constant per unit frequency, exact (truncated) | 5.878925757e10 | Hz K-1 | CODATA 2022 |
| materials.sun.T_eff_prsa2016 | Sun's effective temperature (± 0.8) | 5772.0 | K | Prša et al., AJ 152, 41 (2016), IAU 2015 B3 |
| materials.betelgeuse.T_eff_levesque2020 | red supergiant (± 25) | 3600 | K | Levesque and Massey, ApJL 891, L37 (2020) |
| materials.rigel.T_eff_przybilla2006 | blue supergiant (± 200) | 12000 | K | Przybilla et al., A&A 445, 1099 (2006), Table 2 |
| materials.cosmic_microwave_background.T0_fixsen2009 | CMB temperature (± 0.00057) | 2.72548 | K | Fixsen, ApJ 707, 916 (2009) |
| materials.cosmic_microwave_background.firas_monopole_spectrum | COBE FIRAS spectrum, 43 points, 2.27–21.33 cm-1 | peak 383.478 at 5.45 cm-1 | cm-1; MJy sr-1; kJy sr-1 | NASA LAMBDA (Fixsen et al. 1996, Table 4) |
| history.planck-radiation-law-1901 | Planck's paper; Nobel 1918 | | | Ann. Phys. 309, 553 (1901); NobelPrize.org |
| history.einstein-light-quanta-1905 | Einstein's light quanta; Nobel 1921 | | | Ann. Phys. 322, 132 (1905); NobelPrize.org |
| history.millikan-h-1916 | Millikan on sodium: slope 4.124e-15 V s, Table II (9 slopes, mean 4.131e-15), h = 6.569e-27 erg s, summary 6.57e-27, ν0 label 43.9e13 s-1 | | | Phys. Rev. 7, 355 (1916), pp. 373–375, 388 |
| species.Hg.strong_lines_nist_handbook | Hg lamp lines, including Millikan's six | 2536.517 … 5460.735 | Å (air) | NIST SRD 108 |
| history.cmb-discovery-1965 | Penzias and Wilson 1965; Nobel 1978 and 2006 | | | ApJ 142, 414 and 419; NobelPrize.org |

## 13.3 Discrete energies in atoms and solids

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H.balmer_lines_nist_handbook | H I lines n = 3–9 → 2 (Hα and Hβ as three fine-structure components each) | Hα 6562.8518 … H9 3835.384 | Å (air) | NIST SRD 108 |
| species.Na.D_lines_nist_handbook (13.1) | Fraunhofer D | 5889.950; 5895.924 | Å (air) | NIST SRD 108 |
| species.Ca+.H_K_lines_nist_handbook | Fraunhofer H and K (Ca II) | 3968.4673; 3933.6614 | Å (air) | NIST SRD 108 |
| constants.R_inf | Rydberg constant (± 0.000012) | 10973731.568157 | m-1 | CODATA 2022 |
| species.C.janaf_table_graphite | Cp, S of graphite, 100–2000 K (12 rows) | Cp(298.15 K) 8.517 | K; J K-1 mol-1 | NIST-JANAF C-002 |
| species.Pb.janaf_table | Cp, S of lead, 100–500 K (6 rows) | Cp(298.15 K) 26.836 | K; J K-1 mol-1 | NIST-JANAF Pb-001 |
| species.Cu.janaf_table (existing, Ch. 4) | Cp, S of copper, 100–500 K | Cp(298.15 K) 24.442 | | NIST-JANAF Cu-001 |
| species.C7H16.debye_low_T (existing, Ch. 4) | the Debye T³ law of Section 4.4 | | | Douglas et al. 1954 |
| history.fraunhofer-solar-lines-1817 | lines A–I, D double, about 574 lines B–H, lamp line at D; 1814–15, published 1817 | | | Fraunhofer, transl. Ames (1898), pp. 5–6, 61 |
| history.kirchhoff-bunsen-solar-sodium-1860 | dark lines = reversal of the Sun's atmospheric emission; sodium and D | | | Kirchhoff and Bunsen 1860, transl. Brace (1901), pp. 123–124 |
| history.balmer-hydrogen-lines-1885 | Balmer's paper (bibliographic only) | | | Ann. Phys. 261, 80 (1885) |
| history.einstein-heat-capacity-1907 | Einstein's heat-capacity paper (bibliographic only) | | | Ann. Phys. 327, 180 (1907) |

## 13.4 Electrons as waves

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.m_e | electron mass (± 0.0000000028e-31) | 9.1093837139e-31 | kg | CODATA 2022 |
| history.de-broglie-matter-waves-1924 | thesis 1924, printed 1925; Nobel 1929 | | | Ann. Phys. (Paris) 10, 22 (1925); Davisson lecture p. 390 |
| history.davisson-germer-1927 | 54 V beam at 50°, d = 2.15 Å, λ = 1.65 Å vs 1.67 Å; 65 V: 1.50 vs 1.52 Å; Nobel 1937 | | V; degrees; Å | Davisson, BSTJ 7, 90 (1928), p. 99; Nobel lecture 1937 |
| history.thomson-reid-electron-diffraction-1927 | Thomson and Reid, thin film, Aberdeen | | | Nature 119, 890 (1927); Davisson lecture pp. 393–394 |
| materials.double_slit_electrons.parameters_bach2013 | single-electron double slit: 600 eV, slits 50 nm wide, 280 nm apart, about 1 Hz, about 2 h | | as named | Bach et al., New J. Phys. 15, 033018 (2013) |
| species.Cu.K_alpha1_xray_nist (13.1) | X-ray with the electron wavelength scale | 1.54059290 | Å | NIST SRD 128 |
| materials.baseball.mass_circumference_obr2025 | 5–5¼ oz, 9–9¼ in | | oz; in | Official Baseball Rules 2025, Rule 3.01 |
| standards.ounce_avoirdupois | ounce (exact by definition; printed to 7 figures) | 2.834952e-2 | kg | NIST SP 811 (2008), App. B.8, p. 52 |

## 14.1 The Schrödinger equation

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.h, m_e (above) | free-particle examples | | | CODATA 2022 |
| history.schroedinger-equation-1926 | "Quantisierung als Eigenwertproblem"; Nobel 1933 | | | Ann. Phys. 384, 361 (1926); NobelPrize.org |

## 14.2 What the wavefunction tells us

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| history.born-probability-1926 | Born's probability interpretation; Nobel 1954 | | | Z. Phys. 37, 863 (1926); Born Nobel lecture p. 262 |
| history.solvay-conference-1927 | Brussels, October 24–29, 1927, chaired by Lorentz; Copenhagen view vs Einstein | | | Britannica, "Solvay Conferences" |
| history.bohr-einstein-debate | Bohr's answers to Einstein's attacks on the uncertainty relations | | | Born Nobel lecture p. 265; Britannica |

## 14.3 Operators and what a measurement returns

No data needed (no numbers in the scope); worked examples use constants.h and constants.m_e.

## 14.4 Uncertainty, the postulates and Dirac notation

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.a_0 | Bohr radius, the size of an atom for Δx (± 0.00000000082e-11) | 5.29177210544e-11 | m | CODATA 2022 |
| constants.m_e (13.4) | electron mass | | | CODATA 2022 |
| materials.baseball.mass_circumference_obr2025 (13.4) | baseball mass | | | Official Baseball Rules 2025 |
| history.heisenberg-uncertainty-1927 | Heisenberg's paper; Nobel 1932 | | | Z. Phys. 43, 172 (1927); NobelPrize.org |

## Derivations checked (r13_check.py)

- ħ = h/2π = 1.0545718176e-34 J s (CODATA prints 1.054 571 817...e-34, exact).
- Wien constants solved numerically: x = 4.965114231744 for (x − 5)eˣ + 5 = 0, b = hc/(x k_B) = 2.8977719552e-3 m K
  (stored value to 6e-11); x = 2.821439372122 for (x − 3)eˣ + 3 = 0, b′ = x k_B/h = 5.8789257576e10 Hz K-1 (1e-10).
- a_0 = ε0h²/(π m_e e²) and R_inf = m_e e⁴/(8ε0²h³c) reproduce the stored CODATA values to 1e-12 and 2e-12.
- Peaks λ_max = b/T: CMB 1.0632 mm, Sun 502.0 nm, Betelgeuse 805 nm, Rigel 241 nm. CMB per unit frequency:
  160.2 GHz, 5.345 cm-1, 1.871 mm. **The two peaks differ by a factor of 1.76**; the outline's "peak near 1 mm"
  is the peak per unit wavelength, while a plot of the FIRAS data (per unit frequency) peaks at 5.45 cm-1
  (1.83 mm). A figure caption must say which distribution it shows.
- FIRAS: Planck's law at 2.725 K reproduces I − residual/1000 at all 43 points to 1.3e-4 (rounding of I);
  range 68.1–639.5 GHz; the 1σ uncertainties are below 1e-4 of the peak, so error bars are invisible.
- Balmer formula λ = B n²/(n² − 4), least squares on the strongest component of n = 3–9: B = 3646.00 Å (air),
  residuals ≤ 0.04 Å; 4/B = 1.097091e7 m-1, against R_inf = 1.097373e7 m-1 (air refraction and reduced mass).
- Photon energies: Na D2 2.1050 eV, D1 2.1029 eV (splitting 5.974 Å); Ne 6328 Å 1.9592 eV (3.19e15 photons s-1
  in 1.0 mW); Cu Kα1 8047.8 eV, and an electron of the same wavelength has 63.4 eV.
- Cp/3R: graphite 0.067 (100 K), 0.341 (298.15 K), 0.866 (1000 K), 1.006 (2000 K); copper 0.642 (100 K),
  0.980 (298.15 K); lead 0.979 (100 K), 1.076 (298.15 K).
- Millikan: h = e(esu) × slope/300 = 4.774e-10 × 4.128e-15/300 = 6.569e-27 erg s (reproduces p. 375); Table II
  mean 4.1311e-15 (printed 4.131e-15). With today's exact e, his slope gives h = 6.614e-34 J s (−0.19%);
  his h is 0.86% low and his e 0.61% low. Today h/e = 4.13567e-15 V s. hν0 = 1.816 eV, λ0 = 683 nm (see Missing).
- Davisson–Germer: 2.15 sin 50° = 1.647 Å; h/(2m_e eV)^½ = 1.669 Å at 54 V and 1.521 Å at 65 V (printed 1.67, 1.52).
- Bach et al.: λ(600 eV) = 5.007e-11 m (relativistic correction −0.03%); λ/d = 1.79e-4 rad (0.0102°);
  v = 1.453e7 m s-1, so at 1 Hz consecutive electrons are 1.45e7 m apart. **The paper prints 2.3e6 m**, which is
  1.45e7/(2π); the entry says to use the computed value.
- Baseball: 141.7–148.8 g, diameter 7.28–7.48 cm; λ = h/(mv) = 1.14e-34 m at an illustrative 40 m s-1 and 0.145 kg.
- Electron confined to Δx = a_0: Δv ≥ ħ/(2 m_e a_0) = 1.09e6 m s-1.

## Missing or uncertain

- **Work functions of metals** (Na, K, Cs, and so on): no open primary source found; the CRC Handbook table
  (Michaelson 1977) was not available to read, and Eastman (Phys. Rev. B 2, 1 (1970)) is not open. The
  photoelectric worked examples can use Millikan's sodium data. **Millikan's threshold 43.9e13 s-1** is a label
  on his Fig. 6; whether it includes the contact potential to the copper collector was not read (the scan has
  no text layer and was read as page images for pp. 372–375 and 387–388 only), so hν0 = 1.82 eV should not be
  presented as sodium's work function. His line label "4,339" matches the weak Hg I line 4339.223 Å rather than
  the strong 4358.328 Å; not resolved.
- **Diamond heat capacity**: JANAF has no diamond table and DeSorbo (1953) is not open, so the classic Einstein
  example (Einstein's own comparison with diamond, 1907) is not stored; graphite, copper and lead from JANAF
  are the one-source substitute. Einstein's 1907 paper and Balmer's 1885 paper were not read (bibliographic
  data only); Balmer's own constant and the lines he fitted are not stored.
- **Electromagnetic-spectrum boundaries** (radio, microwave, infrared, ultraviolet, X-ray) were not stored: the
  standard (ISO 21348) is not open. Visible light (NASA), the cesium microwave frequency, the sodium and He–Ne
  lines and Cu Kα1 give one example per region except radio. **Everyday wave examples** (speed of sound in air,
  A440 tuning, water-wave speeds) were not sourced; if the section needs them, they must be added.
- **Fraunhofer letters C, F, H, K**: the identification with Hα, Hβ and the Ca II lines is standard but not
  printed in the NIST tables; only D (sodium) is sourced (Kirchhoff and Bunsen). Fraunhofer's page range in the
  Denkschriften is printed "193-326" by Ames (probably 193–226); cite the translation.
- **Davisson–Germer**: the Phys. Rev. paper (1927) and the Nature letter were not open; the numbers are from
  Davisson's own BSTJ article. **Thomson–Reid** (Nature 1927) not read; film and energies not stored.
- **Solvay 1927**: Britannica is a secondary source without page numbers; the open translation of the
  proceedings (Bacciagaluppi and Valentini, arXiv:quant-ph/0609184) could not be text-extracted.
- **Planck 1900**: the December 1900 presentation in Berlin is not sourced; the entry cites the 1901 paper.
- **Betelgeuse**: the earlier 3650 K value (2004) comes from a search summary, not read; use 3600 K.
- **Bach et al.** values were read in arXiv v1, not the published version; Crossref lists the published
  license as CC BY 3.0 (image use is for `registry/images.json`).
- **Nobel lectures** were cited by printed page from the nobelprize.org PDFs; NobelPrize.org summary pages
  (motivations) were fetched directly.
- ħ is not stored as a separate constant (compute scripts use h/2π); the electronvolt follows from the exact e.

## New keys (for the merge)

New constants: `m_e`, `a_0`, `R_inf`, `b_wien`, `b_wien_freq`. New standard: `ounce_avoirdupois`.
New species key: `Ca+` (with `_name`). New materials keys (each with `_name`): `sun`, `betelgeuse`, `rigel`,
`cosmic_microwave_background`, `baseball`, `double_slit_electrons`. New history keys:
`fraunhofer-solar-lines-1817`, `kirchhoff-bunsen-solar-sodium-1860`, `balmer-hydrogen-lines-1885`,
`planck-radiation-law-1901`, `einstein-light-quanta-1905`, `einstein-heat-capacity-1907`, `millikan-h-1916`,
`de-broglie-matter-waves-1924`, `davisson-germer-1927`, `thomson-reid-electron-diffraction-1927`,
`schroedinger-equation-1926`, `born-probability-1926`, `heisenberg-uncertainty-1927`,
`solvay-conference-1927`, `bohr-einstein-debate`, `cmb-discovery-1965`.

Properties:
- species.H: balmer_lines_nist_handbook
- species.Na: D_lines_nist_handbook
- species.Ca+: H_K_lines_nist_handbook
- species.Hg: strong_lines_nist_handbook
- species.Ne: line_6328_nist_handbook
- species.Cu: K_alpha1_xray_nist
- species.C: janaf_table_graphite
- species.Pb: janaf_table
- materials.sun: T_eff_prsa2016
- materials.betelgeuse: T_eff_levesque2020
- materials.rigel: T_eff_przybilla2006
- materials.cosmic_microwave_background: T0_fixsen2009, firas_monopole_spectrum
- materials.baseball: mass_circumference_obr2025
- materials.double_slit_electrons: parameters_bach2013

Other Part III registry agents may add the same constants (m_e, a_0, R_inf) in their copies; the merge keeps
the first and reports any differing fields.
