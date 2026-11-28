# Chapters 21 and 22 registry values (Sections 21.1–21.3, 22.1–22.5)

Registry agent, 2026-11-15. All values are in the sandbox copy `sandboxes/r21/registry/data.json`, each with its full
source, conditions, `added_by` and `retrieved: 2026-11-15`. This note lists them in short form. **80 items were added**:
69 new properties and 11 `_name` lines for new keys (species `CH2O`, `OCS`, `HCN`, `C3H6O`, `I`, `hemoglobin`;
materials `interstellar_medium`, `pulse_oximetry`; nuclides `Br-79`, `Br-81`). No `history` entry was needed: the one
episode the section structure names, the CO line from Orion (22.2 entry), is already `history.co-interstellar-1970`.

**Checks.** A script compared all 7679 existing leaf values with a copy taken before the edit: none changed or was
removed, and key order is unchanged. The file was written with `tools/registry_json.py` `dump()` (re-dump
byte-identical, LF endings) and parses with `python -I`. `book/compute/registry.py`, executed unchanged except for its
root pointed at the sandbox, loads it (119 species). A trial `registry_json.merge` into a scratch copy of the current
book registry adds 55 items with no conflicts. Scripts (scratch): `r21_add.py` parses the CCCBDB tables, the CDMS
catalog, NUBASE2020 and the hemoglobin table from the downloaded files and asserts every value typed from a WebBook row
or note against the printed text; `r21_check.py` runs the checks below.

**Reused from the book registry, not stored again:** constants (h, c, k_B, N_A, e, m_u, epsilon_0, b_wien);
`nuclides.{H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, Cl-37, I-127}.relative_atomic_mass` (and the Cl isotopic
composition, 0.7576 : 0.2424); `species.{H2, D2, N2, O2, CO, HCl, HF, I2}.diatomic_constants_X_huber_herzberg`;
`species.CO.rotational_lines_cdms` (J = 1–0 to 3–2, B0); `species.CO.dipole_moment_cccbdb`; `species.H2O.vibrational_
frequencies_cccbdb`, `vibrational_frequencies_calc_cccbdb`, `bond_length_OH_cccbdb`, `bond_angle_HOH_cccbdb`,
`dipole_moment_cccbdb`; the CCCBDB geometries of NH3, CH4, C2H4, C2H2, C2H6 and benzene; the 0 K formation enthalpies
of H, C, N, O, F, Cl, HF, HCl and CO (for D_0); `species.Na.d_lines_asd` (A_ki for a lifetime);
`species.C40H56.uv_vis_absorption_hexane_photochemcad` (ε = 139500 L mol⁻¹ cm⁻¹ at 451.0 nm, a Beer–Lambert case);
`standards.debye`; `materials.us_standard_atmosphere`, `materials.dry_air`.

## Conventions

- **One source per table.** Diatomic constants: Huber and Herzberg through the NIST WebBook, as in Parts III. Polyatomic
  fundamentals, rotational constants, geometries, dipoles and polarizabilities: the CCCBDB experimental pages
  (Release 22), with the CCCBDB's own reference for each row (mostly Shimanouchi, NSRDS-NBS 39, and Herzberg 1945/1966).
  The group-frequency table of 22.5 is built from these same CCCBDB fundamentals, so it needs no second source.
- **D_0 is not stored**; it is derived from the CCCBDB 0 K formation enthalpies, as in Chapter 19.
- **CCCBDB printed precision**: fundamentals to 1 cm⁻¹, rotational constants to 0.00001 cm⁻¹, bond lengths to
  0.001 Å, dipoles to 0.001 D, polarizabilities to 0.001 Å³; JSON drops trailing zeros, so `printed` keeps the string.
  Symmetry labels are written in ASCII (`A1`, `B2u`, `Sigma_g`, `Pi_u`, `A''`); the page prints Σ labels without
  the superscript + or −. Mode numbers are the CCCBDB's (for CO2 they are not the usual ν1, ν2, ν3; see below).
- **Huber–Herzberg rows**: same layout and key names as the existing entries; values copied with all printed digits;
  footnote numbers dropped; flags (Z, X) and bracketed values named in `note`. Bracketed B and D are stored as
  `B_bracketed`, `D_centrifugal_bracketed` (v = 0 values, as for O2).
- **Isotopologues** are named in `conditions` (H81Br, H127I, 35Cl2, 12C16O); reduced masses must come from
  `nuclides.*.relative_atomic_mass`, never from standard atomic weights (last check, finding N4).
- **T_e vs ν_00** (last check, finding N2): the CO A state stores both; photon energies of the band use ν_00.

## Chapter 21 Molecular symmetry

Most of Chapter 21 is mathematics (character tables are not registry data). Data only where the text gives numbers:

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.SO2.dipole_moment_cccbdb | 21.1 entry: SO2 is polar (MW μ_0; μ_e = 1.62673 in comment) | 1.633 | D | CCCBDB (Patel et al. 1979) |
| species.CO2.dipole_moment_cccbdb | CO2 is not | 0.000 | D | CCCBDB (NSRDS-NBS 10) |
| species.SO2.bond_length_SO_cccbdb, bond_angle_OSO_cccbdb | bent C2v shape | 1.432; 119.5 | Å; degree | CCCBDB (Herzberg 1966) |
| species.CO2.bond_length_CO_cccbdb | linear D∞h | 1.162 | Å | CCCBDB (Herzberg 1966) |
| species.H2O.vibrational_frequencies_cccbdb (book) | 21.3: 2A1 + B2 | 3657, 1595, 3756 | cm⁻¹ | CCCBDB |
| species.NH3.vibrational_frequencies_cccbdb | 21.3 worked example option: 2A1 + 2E | 3337 (A1), 950 (A1), 3444 (E), 1627 (E) | cm⁻¹ | CCCBDB (Shimanouchi) |
| species.CH2O.vibrational_frequencies_cccbdb | the other option: 3A1 + B1 + 2B2 | 2782, 1746, 1500 (A1); 1167 (B1); 2843, 1249 (B2) | cm⁻¹ | CCCBDB (Nakanaga et al. 1982) |
| species.CH2O.bond_length_CO/CH_cccbdb, bond_angle_HCH_cccbdb, dipole_moment_cccbdb | formaldehyde | 1.205; 1.111; 116.133; 2.332 | Å; degree; D | CCCBDB (Gurvich; Theulé et al. 2003) |
| species.CH4.vibrational_frequencies_cccbdb | Td example: A1 + E + 2T2 | 2917, 1534, 3019, 1306 | cm⁻¹ | CCCBDB |

IR intensities (km mol⁻¹) are stored where the CCCBDB prints them (NH3, CH2O, SO2, some CH4, C2H4, C2H6, C2H2 modes).

## 22.1 Absorbing and scattering light

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.CO.electronic_state_A_huber_herzberg | CO A 1Π: T_e, ω_e, B_e, r_e, ν_00, radiative lifetimes v = 0–6 | ν_00 64748.48; τ(v=0) 10.7 | cm⁻¹; ns | WebBook H–H, notes 50, 51, 53 |
| species.CO.rotational_lines_cdms (book), diatomic_constants_X_huber_herzberg (book) | microwave line and IR fundamental of the same molecule | 115271.2018 MHz; ω_e − 2ω_ex_e | | CDMS; H–H |
| species.Na.d_lines_asd (book) | lifetime of Na 3p from A_ki | 6.16e7 | s⁻¹ | NIST ASD |
| species.hemoglobin.molar_extinction_prahl | ε of HbO2 and Hb at 660, 800, 940 nm | 660: 319.6, 3226.56; 940: 1214, 693.44 | L mol⁻¹ cm⁻¹ | OMLC (Prahl, from Gratzer and Kollias) |
| materials.pulse_oximetry.wavelengths_jubran | the two pulse-oximeter wavelengths | 660; 940 | nm | Jubran, Crit. Care 19, 272 (2015), CC BY |
| species.C40H56.uv_vis_absorption_hexane_photochemcad (book) | Beer–Lambert worked example | 139500 at 451.0 nm | L mol⁻¹ cm⁻¹ | PhotochemCAD |

**Derivations checked.** CO photon ladders: J = 1–0 line 3.8450 cm⁻¹, fundamental 2143.24 cm⁻¹, A–X ν_00
64748.48 cm⁻¹ (8.028 eV, 154.44 nm). Ratios: IR/microwave 557, UV/IR 30.2, **UV/microwave 1.68 × 10⁴**. Lifetime
width of CO A (v = 0) 1/(2πτ) = 14.87 MHz = 4.96 × 10⁻⁴ cm⁻¹; Na 3p ²P₃/₂: τ = 16.23 ns, width 9.80 MHz. Doppler FWHM of
the CO J = 1–0 line at 300 K = 270.3 kHz (2.34 × 10⁻⁶ of the frequency; m from the 12C and 16O nuclide masses).
Hemoglobin ε(Hb)/ε(HbO2) = 10.10 at 660 nm and 0.571 at 940 nm (0.933 at 800 nm, near the crossing); whole blood at
150 g/L and 64,500 g/mol is 2.33 mmol/L.

## 22.2 Rotational spectra

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.CO.rotational_lines_cdms_catalog | 40 lines J ← J−1 (J = 1–40): frequency, uncertainty, log intensity at 300 K, E_lower, g_up, measured or calculated (31 measured) | J = 1–0 115271.2018; J = 40–39 4675679.3077 | MHz | CDMS c028503.cat |
| species.HBr.diatomic_constants_X_huber_herzberg | H81Br | B_e 8.464884; r_e 1.414435; D_e 3.4575e-4 | cm⁻¹; Å | WebBook H–H |
| species.HI.diatomic_constants_X_huber_herzberg | H127I | B_bracketed (B_0) 6.426365; r_e 1.60916 | cm⁻¹; Å | WebBook H–H |
| species.Cl2.diatomic_constants_X_huber_herzberg | 35Cl2 (nonpolar, Raman only) | B_e 0.24399; r_e 1.9879 | cm⁻¹; Å | WebBook H–H |
| species.{H2, N2, O2, CO, HF, HCl, I2}.diatomic_constants_X_huber_herzberg (book) | the rest of Table 1 | | | WebBook H–H |
| species.OCS.rotational_constants_cccbdb, HCN, CO2 | linear rotors: B | 0.20286; 1.47822; 0.39021 | cm⁻¹ | CCCBDB (Herzberg 1966) |
| species.NH3.rotational_constants_jpl | symmetric top (oblate) | B 298192.92; C 186695.86 (9.9466, 6.2275 cm⁻¹) | MHz | JPL catalog entry 17002 |
| species.NH3.rotational_constants_cccbdb | same, CCCBDB (A = B misprinted, see below) | 9.44430; C 6.19600 | cm⁻¹ | CCCBDB |
| species.CH4.rotational_constants_cccbdb | spherical top | 5.24120 | cm⁻¹ | CCCBDB (Herzberg 1966) |
| species.SO2.rotational_constants_cccbdb, CH2O | asymmetric tops: A, B, C | SO2 2.02736, 0.34417, 0.29354 | cm⁻¹ | CCCBDB |
| species.OCS, HCN: bond_length_*_cccbdb, dipole_moment_cccbdb | | OCS r_CO 1.160, r_CS 1.560, 0.715 D; HCN r_CH 1.064, r_CN 1.156, 2.980 D | Å; D | CCCBDB |
| materials.interstellar_medium.molecules_detected_cdms | molecules detected in the ISM or circumstellar shells, Oct. 2026 | 349 ("about 350") | 1 | CDMS "Molecules in Space" |

**Derivations checked.** Fit ν = 2BJ − 4DJ³ to the 31 measured CO lines: B = 57635.72 MHz (CDMS B0 57635.968),
D = 0.1831 MHz (H–H D_e = 0.18352 MHz), rms 3.2 MHz (higher terms omitted). r_0(CO) from B0 = 1.13089 Å (r_e
1.128323 Å). At J = 30 the line lies 19.8 GHz below the rigid-rotor 2B0J. B from r_e and the nuclide masses
reproduces every stored B_e (HCl 10.59341, HF 20.95572, HBr 8.46489, CO 1.93128, N2 1.99824, Cl2 0.24398, I2 0.03737,
H2 60.854); for HI and O2 the bracketed value equals B_e − α_e/2 (6.4266 vs 6.42636; 1.43766 vs 1.43768), so it is B_0.
CO2: r_0 = 1.1621 Å from B. CH4: B from r_e = 5.309 cm⁻¹ vs B_0 5.2412. NH3 from r_e and angle: B = 9.974, C = 6.346
cm⁻¹. Most populated CO level at 300 K: J ≈ 6.9.

## 22.3 Vibrations of diatomic molecules

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.{HCl, HF, HBr, HI, CO, N2, O2, Cl2, I2, H2}.diatomic_constants_X_huber_herzberg | ω_e, ω_ex_e (ω_ey_e) for Table 1 | HBr 2648.975, 45.2175; HI 2309.014, 39.6435; Cl2 559.72, 2.675 (new) | cm⁻¹ | WebBook H–H |
| species.HCl.rovib_higher_order_huber_herzberg | ω_ez_e, α_v and D_v terms, dipole μ(v = 0, 1, 2) | −0.01218; μ 1.1085, 1.1390, 1.1685 D | cm⁻¹; D | WebBook H–H notes 27, 29, 30, 35 |
| species.Cl2.dunham_levels_douglas_hoy | Dunham Y_kl representing all measured levels to v = 40 (Birge–Sponer data) | Y_10 559.7507, Y_20 −2.694271, … Y_60 | cm⁻¹ | WebBook H–H note 17 (Douglas and Hoy 1975) |
| species.I2.dHf_0_g_cccbdb, species.I.dHf_0_g_cccbdb | for D_0(I2) | 65.50 (±0.08, Gurvich); 107.16 (±0.04, CODATA) | kJ mol⁻¹ | CCCBDB |
| species.{H, C, N, O, F, Cl, HF, HCl, CO}.dHf_0_g_cccbdb (book) | other D_0 | | kJ mol⁻¹ | CCCBDB |

**Derivations checked.**
- Fundamentals G(1) − G(0) (with ω_ey_e; for HCl also ω_ez_e): HCl 2885.98 (2886.04 without z), HF 3958.56, HBr
  2558.53, HI 2229.66, CO 2143.24, N2 2329.91, O2 1556.39, Cl2 554.35, I2 213.27, H2 4158.54 cm⁻¹. Force constants
  k = μ(2πcω_e)²: HCl 516.3, HF 965.7, HBr 411.5, HI 314.1, CO 1901.9, N2 2294.8, O2 1176.6, Cl2 322.7, I2 172.0,
  H2 575.1 N/m. x_e = ω_ex_e/ω_e: HCl 0.01766, CO 0.00612. HCl overtones 5667.98, 8346.78 cm⁻¹; G(0) = 1482.30 cm⁻¹.
- D_0 from 0 K enthalpies: HCl 427.80 kJ/mol (4.434 eV, 35761 cm⁻¹), CO 1071.84 (11.109 eV), HF 566.56, H2 432.08,
  N2 941.64, O2 493.68, Cl2 239.26 (2.480 eV, 20001 cm⁻¹), I2 148.82 kJ/mol (1.542 eV, 12440 cm⁻¹).
- Morse estimate D_e = ω_e²/(4ω_ex_e): HCl 42342 cm⁻¹ (D_0 40860, 14% above the thermochemical 35761); CO 88576
  (D_0 87494, 2% below 89599). The Morse curve is not a reliable source of D_0.
- **Cl2 Birge–Sponer** (G(v) from Y_00 … Y_60, J = 0): G(0) = 279.17 cm⁻¹, ΔG(1/2) = 554.35, ΔG(39½) = 182.78;
  G(40) − G(0) = 16446 cm⁻¹ = 82.2% of D_0. Straight line through the first 5 intervals extrapolates to 28045 cm⁻¹
  (40% too high, the "six lowest levels" view); through all 40 intervals, zero at v + 1 = 66.5 and an area of
  19178 cm⁻¹ (4% below D_0 = 20001 cm⁻¹). The curvature near the limit is visible.

## 22.4 Vibration–rotation bands and Raman spectra

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.HCl.diatomic_constants_X_huber_herzberg (book) + rovib_higher_order_huber_herzberg | constants to compute the H35Cl band and, by isotope scaling, H37Cl | | cm⁻¹ | WebBook H–H |
| nuclides.Cl-35, Cl-37, H-1 (book) | masses for the isotope scaling | | | NIST AWIC 4.1 |
| nuclides.Br-79, Br-81 .relative_atomic_mass, .isotopic_composition | for HBr | 78.9183376, 80.9162897; 0.5069, 0.4931 | 1 | NIST AWIC 4.1 |
| nuclides.{H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, Cl-37}.spin_parity_nubase2020 | nuclear spins | 1/2+, 1+, 0+, 1+, 0+, 1/2+, 3/2+, 3/2+ | 1 | NUBASE2020 (CC BY 3.0) |
| species.{N2, O2, CO2}.polarizability_cccbdb | mean polarizability volume | 1.710; 1.562; 2.507 | Å³ | CCCBDB (Olney et al. 1997) |
| species.N2, O2 .diatomic_constants_X_huber_herzberg (book) | B for the rotational Raman spectrum | | cm⁻¹ | WebBook H–H |

**Derivations checked.** H35Cl: B_0 = 10.4403, B_1 = 10.1362 cm⁻¹ (with the α_v terms); computed lines R(0) = 2906.25,
R(1) = 2925.90, P(1) = 2865.10, P(2) = 2843.63 cm⁻¹; gap R(0) − P(1) = 41.15 cm⁻¹. Combination differences at J = 3
give 10.4265 and 10.1227 cm⁻¹, below B_0 and B_1 because they also contain the D terms (use the D-corrected formula or
quote three figures). H37Cl fundamental 2883.87 cm⁻¹, isotope shift −2.11 cm⁻¹ (√(μ35/μ37) = 0.999243). N2: B_0 =
1.98958 cm⁻¹, first rotational Raman line 6B_0 = 11.94 cm⁻¹, spacing 4B_0 = 7.96 cm⁻¹; spin weights even : odd = 2 : 1
(I = 1). N2 polarizability 1.710 Å³ = 1.903 × 10⁻⁴⁰ C m² V⁻¹.

## 22.5 Normal modes of polyatomic molecules

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.CO2.vibrational_frequencies_cccbdb | symmetric stretch (Raman), antisym. stretch, bend | 1333 (Σg, "unperturbed value"), 2349 (Σu), 667 (Πu) | cm⁻¹ | CCCBDB (Herzberg 1945) |
| species.H2O.vibrational_frequencies_cccbdb (book) | water's three bands | 3657, 1595, 3756 | cm⁻¹ | CCCBDB |
| species.SO2.vibrational_frequencies_cccbdb | bent triatomic for comparison | 1151, 518, 1362 | cm⁻¹ | CCCBDB |
| species.{CH2O, C3H6O, CH2O2, CH3OH, HCN, C2H2, C2H4, C2H6, CH4, OCS}.vibrational_frequencies_cccbdb | group frequencies and an IR assignment (acetone, formaldehyde, formic acid, methanol) | C=O 1746, 1731, 1770; O–H 3681, 3570; C≡N 2089; C–H sp 3289–3374 (C2H2, HCN 3312), sp² 2989–3105 (C2H4), sp³ 2896–3019 (C2H6, CH4) | cm⁻¹ | CCCBDB (Shimanouchi and others) |
| materials.earth_atmosphere.co2_mole_fraction_2025_noaa | global CO2, 2025 | 425.62 ± 0.05 | ppm | NOAA AGGI |
| materials.earth_atmosphere.co2_effective_radiative_forcing_2025_noaa | CO2 ERF since 1750; total long-lived gases | 2.372; 3.587 | W m⁻² | NOAA AGGI Table 2 |
| materials.earth_atmosphere.co2_forcing_expression_noaa | ERF formula (IPCC AR6 coefficients), C_o = 278.3 ppm | a1, b1, c1, d1 = 5.2488, e1 = 1.05 | | NOAA AGGI Table 1 |
| materials.earth.{blackbody_temperature, average_surface_temperature, bond_albedo, solar_irradiance}_nasa | energy balance for a computed outgoing-IR figure | 254.0 K; 288 K; 0.294; 1361.0 W m⁻² | | NASA Earth Fact Sheet |

**Derivations checked.** The NOAA expression with C = 425.62 ppm and N2O = 338.86 ppb gives 2.371 W m⁻² (Table 2:
2.372). Absorbed sunlight S(1 − A)/4 = 240.2 W m⁻²; 3.587/240.2 = 1.49%. Black body from those inputs 255.1 K, not the
printed 254.0 K. Wien peak at 288 K = 10.06 µm (994 cm⁻¹); the CO2 bend at 667 cm⁻¹ is 14.99 µm, on the long-wavelength
flank of the outgoing infrared. Mode counts: CO2 3N − 5 = 4 (bend doubly degenerate), H2O, SO2 3N − 6 = 3, NH3 6
(2A1 + 2E), CH4 9 (A1 + E + 2T2), CH2O 6, acetone 24 (all listed).

## What a writer will trip on

- **"A factor of about a hundred thousand"** (22.1 entry): for CO the UV/microwave photon-energy ratio is 1.7 × 10⁴
  (J = 1–0 line against the A–X 0–0 band). Let the script print it; the outline's figure is too high.
- **Strongest CO line ≠ most populated level.** The CDMS log intensity at 300 K peaks at J = 13 ← 12; populations
  (2J + 1)e^(−E/kT) peak near J = 7. The 22.2 misconception box and Figure 1 must say which one they plot.
- **NH3 rotational constant**: the CCCBDB prints A = B = 9.44430 cm⁻¹, apparently a misprint of 9.9443; use
  `rotational_constants_jpl` (9.9466 cm⁻¹). Noted in both entries.
- **CO2 mode numbers**: CCCBDB lists the antisymmetric stretch as mode 2 and the bend as mode 3; the book should use the
  usual ν1 (1333), ν2 (667, bend), ν3 (2349). The 1333 value is "unperturbed" (Fermi resonance; the Raman spectrum shows
  two bands near it, not stored).
- **Acetone descriptions**: CCCBDB rows 19 and 20 have their descriptions interchanged (noted); the C=O stretch is mode 3.
- **HCN mode 2**: printed harmonic 2041 is below the fundamental 2089; do not use that harmonic.
- **HBr constants are for H81Br**, HI and O2 rotational values in brackets are B_0, not B_e.
- **Combination differences** from the computed HCl lines differ from B_0 and B_1 in the third decimal (D terms).
- **Cl2 levels are a fit**: the Dunham polynomial reproduces the measured levels to v = 40; never extrapolate it.
- **ε units**: the OMLC page says "molar extinction coefficient" in cm⁻¹/M (decadic); the book's term is molar
  absorption coefficient ε in L mol⁻¹ cm⁻¹.
- **Molecules in space**: CDMS asks for "about 350" rather than an exact count (349 listed, a few tentative).
- **Spin statistics rules** in the nuclide entries' `derive` are the standard results, not from NUBASE; the source gives
  only the spins.

## Missing items and fallbacks

- **Measured HCl band lines (H35Cl, H37Cl).** No open line list found. HITRAN needs a registered account (not created;
  the editor-in-chief can decide), the NIST wavenumber calibration tables do not cover HCl, the IUPAC calibration tables
  (Pure Appl. Chem. 1961) could not be downloaded, and the open H36Cl paper (Larnimaa et al., JQSRT 277, 107984 (2022),
  CC BY) could not be read (403). **Fallback:** Figure 22.4-1 and the combination-difference example are computed from
  the H35Cl Huber–Herzberg constants plus the higher-order terms, with H37Cl by isotope scaling (checked: R(0) =
  2906.25, P(1) = 2865.10 cm⁻¹, shift −2.1 cm⁻¹).
- **Measured vibrational levels for a Birge–Sponer plot.** No open table of measured G(v) found (H2: only theory,
  Komasa et al. 2019 and Roueff et al. 2019, whose tables sit at CDS, unreachable; I2: LeRoy 1970 not open). **Used
  instead:** the Cl2 Dunham fit of Douglas and Hoy (1975) as printed in the WebBook note, which represents the measured
  levels to v = 40; Figure 22.3-2 is then "computed from a fit to measured levels".
- **Earth's outgoing infrared spectrum** (Figure 22.5-2): no open data set checked. **Fallback:** a computed figure,
  Planck curves at 288 K (`average_surface_temperature_nasa`) and at a colder emission temperature with the CO2 band
  at 667 cm⁻¹; the stratosphere and tropopause temperatures are in `materials.us_standard_atmosphere` (book).
- **Raman spectroscopy in a museum or pharmacy** (22.4 In practice): no open peer-reviewed source with a number found
  (only vendor pages). Needs another search or a different box.
- **Group-frequency ranges** as printed in a textbook table (OpenStax and others) were not used; the CCCBDB fundamentals
  above show the same transferability from one source. A range table would need its own open source.
- **N2/O2 polarizability anisotropy** (for Raman intensities): not stored; rotational constants and spins suffice for
  a computed spectrum with relative intensities from the spin weights and the Boltzmann factor.
- **A look back for Chapter 21** (crystal shapes and symmetry names): no history entry, because the box exists only if a
  PD or CC BY image is found; once one is, the history facts need primary sources with page locators.
- **NO** (a polar diatomic in space) was left out: its X ²Π state has two spin–orbit components and Λ-doubling, a trap
  for a first rotational table. **HBr, HI, Br and NO 0 K enthalpies** were not fetched (CCCBDB rate limit, error
  1015), so D_0 of HBr and HI is not derivable from the registry.

## New keys (for the merge)

- species (new keys): `CH2O`, `OCS`, `HCN`, `C3H6O`, `I`, `hemoglobin`
- species.*.vibrational_frequencies_cccbdb: SO2, CO2, NH3, CH4, CH2O, OCS, HCN, CH3OH, C3H6O, CH2O2, C2H6, C2H4, C2H2
- species.*.rotational_constants_cccbdb: SO2, CO2, NH3, CH4, CH2O, OCS, HCN; species.NH3.rotational_constants_jpl
- geometries: SO2 bond_length_SO, bond_angle_OSO; CO2 bond_length_CO; CH2O bond_length_CO, bond_length_CH,
  bond_angle_HCH; OCS bond_length_CO, bond_length_CS; HCN bond_length_CH, bond_length_CN (all `_cccbdb`)
- species.*.dipole_moment_cccbdb: SO2, CO2, CH2O, OCS, HCN; species.*.polarizability_cccbdb: N2, O2, CO2
- species.I2.dHf_0_g_cccbdb, species.I.dHf_0_g_cccbdb
- species.{HBr, HI, Cl2}.diatomic_constants_X_huber_herzberg; species.Cl2.dunham_levels_douglas_hoy;
  species.HCl.rovib_higher_order_huber_herzberg; species.CO.electronic_state_A_huber_herzberg;
  species.CO.rotational_lines_cdms_catalog; species.hemoglobin.molar_extinction_prahl
- nuclides.{H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, Cl-37}.spin_parity_nubase2020; nuclides.Br-79, Br-81
  (relative_atomic_mass, isotopic_composition)
- materials.interstellar_medium.molecules_detected_cdms; materials.pulse_oximetry.wavelengths_jubran;
  materials.earth_atmosphere.{co2_mole_fraction_2025_noaa, co2_effective_radiative_forcing_2025_noaa,
  co2_forcing_expression_noaa}; materials.earth.{blackbody_temperature_nasa, average_surface_temperature_nasa,
  bond_albedo_nasa, solar_irradiance_nasa}

Possible overlap with the Chapters 23–24 agent: nuclear spins (named `spin_parity_nubase2020` here, so a different key
name there merges side by side), CO's A state, and the Earth/ozone entries. The merge keeps the first value of an
identical key and reports differences.
