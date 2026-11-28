# Chapter 0 registry values (Sections 0.1–0.3)

Registry agent, 2026-11-13. All new values are in the sandbox copy `sandboxes/r00/registry/data.json`, each
with `value`, `unit`, `source` (exact document, section, page or table, URL), `conditions` where they matter,
`added_by` and `"retrieved": "2026-11-13"`; history entries also carry `exact_wording` and `checked`. This note
lists them in short form. 42 keys were added (40 top-level items for the merge; details at the end). The add
script compared every existing key with a copy taken before the edit: none was changed or removed. The file was
written with `tools/registry_json.py` `dump()` (re-dump byte-identical), parses, and loads through
`book/compute/registry.py` (executed unchanged with its root pointed at the sandbox). A trial
`registry_json.py merge` into a copy of the current book registry adds 40 items with no conflicts.

**Conventions (new).**
- The three SI defining constants not yet stored (`c`, `Delta_nu_Cs`, `K_cd`) join `constants`; `h`, `e`,
  `k_B`, `N_A` already exist and were not touched. The exact BIPM wording is in
  `history.si-2019-defining-constants`.
- New top-level group **`nuclides`**, keyed by element and mass number (`C-14`, `I-131`), with a `_note`
  (the `_about` string was left unchanged; the orchestrator may add one sentence there). Read with
  `registry.DATA["nuclides"]["C-14"]["half_life"]["value"]`. The Chapter 10 registry agent may add carbon-14
  too; keep one.
- Historical numbers are stored twice on purpose: numbers with units under `materials.<event>` (for compute
  scripts) and the exact wording, page and date under `history.<event>`. Old units are converted only where
  the conversion is exact, and the printed form is kept in `printed` (Rayleigh's "1·6 micro-millimetre" is
  stored as 1.6e-9 m).
- Quoted 18th-century text uses a modern s for the long s (ſ); everything else is copied as printed.
- Sources read: SI Brochure 9th ed. (BIPM 2019), the V4.01 file at the BIPM URL already used in the registry;
  NIST SP 811 (2008); 21 CFR 101.9 (2024 edition, govinfo PDF); NIST CCCBDB; USDA FoodData Central (API);
  LNHB/DDEP nuclide tables; an FDA label; NASA fact sheets; page scans of Franklin (1774), Rayleigh (1890) and
  Pockels (1891) on archive.org (each page read from the image); the scan of Fermi's memo; DOE/NV-209 Rev 16.

All checks: scratch script `check_r00.py` (python -I), R = k_B N_A = 8.314462618 J K⁻¹ mol⁻¹.

## 0.1 Units, constants and the size of things

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.Delta_nu_Cs | Cs-133 hyperfine transition frequency (defines the second) | 9192631770 (exact) | Hz | SI Brochure Sec. 2.2, p. 123; Table 1, p. 124 |
| constants.c | speed of light in vacuum (defines the meter) | 299792458 (exact) | m s⁻¹ | same |
| constants.h (exists) | Planck constant (defines the kilogram) | 6.62607015e-34 (exact) | J s | same; CODATA 2022 |
| constants.e (exists) | elementary charge | 1.602176634e-19 (exact) | C | same |
| constants.k_B (exists) | Boltzmann constant | 1.380649e-23 (exact) | J K⁻¹ | same |
| constants.N_A (exists) | Avogadro constant | 6.02214076e23 (exact) | mol⁻¹ | same |
| constants.K_cd | luminous efficacy of 540e12 Hz radiation | 683 (exact) | lm W⁻¹ | same |
| standards.si_prefixes | the 24 SI prefixes, deca … quetta, deci … quecto | table | 10^n | SI Brochure Table 7, p. 138 |
| history.si-2019-defining-constants | 26th CGPM (2018) fixed seven constants; in force 20 May 2019 | 2019 | | SI Brochure pp. 123–124; App. 1, p. 148 |
| history.kilogram-prototype-1889 | 1st CGPM sanctions the platinum-iridium prototype as the unit of mass; abrogated 2018; still kept at the BIPM | 1889 | | SI Brochure App. 1, p. 153; App. 4, p. 205 |
| history.kilogram-prototype-drift | national prototypes diverged from the international one, median about 25 µg (1989–1991 verification) | 25 | µg | SI Brochure App. 4, p. 205 |
| history.kilogram-h-continuity-2019 | new kilogram equaled m(K) to relative standard uncertainty 1e-8 at adoption | 1e-8 | 1 | SI Brochure p. 127 |
| history.mole-1971-definition | mole = entities in 0.012 kg of carbon 12 (1971–2019); M(¹²C) = 0.012 kg/mol within 4.5e-10 at adoption | 4.5e-10 | 1 | SI Brochure App. 1, p. 168; p. 130 |
| history.meter-1983-definition | meter = path of light in 1/299 792 458 s (1983); prototype bar 1889, krypton-86 1960 | 1983 | | SI Brochure App. 1, p. 172; App. 4, p. 205 |
| species.C2H6.bond_length_CC_cccbdb | C–C, ethane | 1.536 | Å | NIST CCCBDB (Herzberg 1966) |
| species.C2H6.bond_length_CH_cccbdb | C–H, ethane | 1.091 | Å | same |
| species.C6H6.bond_length_CC_cccbdb | C–C, benzene | 1.397 | Å | same |
| species.H2O.bond_length_OH_cccbdb | O–H, water, r_e | 0.958 | Å | CCCBDB (Hoy and Bunker 1979) |
| species.H2O.bond_angle_HOH_cccbdb | H–O–H angle, r_e structure | 104.4776 | degree | same |
| species.H2.bond_length_HH_cccbdb | H–H, r_e | 0.741 | Å | CCCBDB (Huber and Herzberg 1979) |
| materials.visible_light.wavelength_range_nasa | range the eye typically detects | 380–700 | nm | NASA Science, "Visible Light" |
| materials.femtochemistry.laser_flash_duration_nobel1999 | Zewail's laser flashes, "some tens of femtoseconds" (a statement, no single number) | "some tens" | fs | Nobel press release 1999 |
| materials.femtochemistry.molecular_vibration_period_nobel1999 | one molecular vibration, "typically 10-100 fs" | 10–100 | fs | same |
| materials.femtochemistry.icn_dissociation_time_nobel1999 | ICN → I + CN "takes place in 200 femtoseconds" | 200 | fs | same |
| materials.femtochemistry.light_path_100fs_nobel1999 | light travels "0.03 mm in 100 fs" | 0.03 | mm | same |
| materials.food_energy.banana_raw_energy | raw banana (also 89.0 kcal per 100 g) | 371 | kJ per 100 g | USDA FDC SR Legacy 173944 |
| materials.food_energy.banana_medium_mass | one medium banana | 118 | g | same, portion table |
| materials.food_energy.cheeseburger_energy | cheeseburger, white bun, medium patty | 296 | kcal per 100 g | USDA FDC FNDDS 2706901 |
| materials.food_energy.cheeseburger_mass | one cheeseburger | 165 | g | same |
| materials.food_energy.reference_daily_intake_fda | reference intake on U.S. labels | 2000 | kcal per day | 21 CFR 101.9(c)(8)(iv), fn. 8, p. 39 |
| standards.cal_th (exists) | 1 kcal = 4.184 kJ | 4.184 | J | IUPAC Green Book |
| materials.water_dimer.dissociation_energy_D0 | hydrogen bond of the water dimer, D0 (1105 ± 10 cm⁻¹) | 13.2 ± 0.12 | kJ mol⁻¹ | Rocher-Casterline et al., J. Chem. Phys. 134, 211101 (2011), abstract |
| species.H.dHf_298_g, O, C, H2O, C2H6 (exist) | atomization enthalpies give bond enthalpies (see derive) | 217.998; 249.18; 716.68; −241.826; −83.8 | kJ mol⁻¹ | CODATA; WebBook |
| species.CH4.dHc_298_g_measured (exists) | a reaction enthalpy: combustion of methane | −890.7 | kJ mol⁻¹ | WebBook |

**Derive (checked).**
- RT at 298.15 K = 2.479 kJ mol⁻¹.
- Reference radiation of K_cd: λ = c/(540e12 Hz) = 555.171 nm (green).
- Photon energy E = hc/λ: 380 nm, 3.263 eV = 314.8 kJ mol⁻¹; 700 nm, 1.771 eV = 170.9 kJ mol⁻¹ (127 and
  69 times RT).
- c × 100 fs = 0.02998 mm (the press release rounds to 0.03 mm).
- Bond lengths in pm: C–C 153.6, O–H 95.8.
- D(H–H) = 2 ΔfH(H, g) = 435.996 kJ mol⁻¹; mean O–H in H₂O(g) = [2ΔfH(H) + ΔfH(O) − ΔfH(H₂O, g)]/2 =
  463.501 kJ mol⁻¹; atomization of ethane 2825.148 kJ mol⁻¹. Water dimer D0/RT = 5.32; 1105 cm⁻¹ = 13.22
  kJ mol⁻¹ with h, c, N_A.
- Food: one medium banana 3.71 kJ/g × 118 g = 438 kJ (105 kcal); one cheeseburger 2.96 kcal/g × 165 g =
  488 kcal = 2.04 MJ; 2000 kcal/day = 8.368 MJ/day, a mean power of 96.85 W. (89 kcal × 4.184 = 372 kJ against
  the database's 371 kJ: the database converts unrounded values.)
- SI Brochure check: (299 792 458)²/(6.626 070 15e-34 × 9 192 631 770) = 1.4755214e40, as printed on p. 127.

## 0.2 Functions, derivatives and integrals in physical chemistry

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| nuclides.C-14.half_life | carbon-14 | 5700 ± 30 | a | LNHB/DDEP table C-14 (Chechev and Bé, 2012) |
| nuclides.I-131.half_life | iodine-131 (medical) | 8.0233 ± 0.0019 | d | LNHB/DDEP table I-131 (2014) |
| materials.ibuprofen.serum_half_life_fda | ibuprofen serum half-life ("1.8 to 2.0 hours"); peak 1–2 h after dosing, excretion virtually complete in 24 h | 1.8–2.0 | h | MOTRIN tablets label, NDA 17-463/S-105 (2007), p. 4 |
| materials.blood_acid_base.reference_ranges_arterial (exists) | arterial blood pH, women 7.38–7.44, men 7.37–7.43 | | 1 | Siggaard-Andersen (2005) |
| materials.ph_standard_buffers (exists) | phthalate pH 4.005, phosphate 6.864 at 25 °C | | 1 | NIST SRM 185i, 186g |
| species.H2O.pKw_iapws_table (exists) | pKw 13.99 at 25 °C | | 1 | IAPWS R11-24 |
| species.N2.isochores_300K (exists) | p against T at fixed density (partial derivative, first look) | table | bar | WebBook fluid |
| constants.k_B, N_A; species.N2 (exist) | ideal gas for the p–V work integral | | | |

**Derive (checked).** k = ln 2/t½: C-14, 1.216e-4 a⁻¹; I-131, 0.08639 d⁻¹. Ibuprofen after 24 h at
t½ = 2.0 h: 2⁻¹² = 2.4e-4 of the dose remains. The factor 2.303 is ln 10 (mathematics, no registry entry).

## 0.3 Estimates and approximations

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| history.franklin-oil-pond-1774 | exact wording: "the oil, though not more than a tea spoonful, produced an instant calm … making all that quarter of the pond, perhaps half an acre, as smooth as a looking-glass." | p. 449 | | Phil. Trans. 64, 445–460 (1774); letter dated London, Nov. 7, 1773 |
| materials.franklin_pond_1774.oil_volume_statement | "not more than a tea spoonful" | statement | teaspoon | same, p. 449 |
| materials.franklin_pond_1774.calmed_area | "perhaps half an acre" | 0.5 | acre | same, p. 449 |
| standards.acre | acre (U.S. survey foot) | 4046.873 | m² | NIST SP 811, App. B.8, p. 45 |
| standards.teaspoon_us | U.S. teaspoon | 4.928922 | mL | NIST SP 811, p. 55 |
| standards.teaspoon_nutrition_label | teaspoon on U.S. food labels | 5 (exact) | mL | 21 CFR 101.9(b)(5)(viii), p. 29 |
| history.rayleigh-oil-film-1890 | exact wording: thickness "between one and two millionths of a millimetre, and may be estimated with some precision at 1·6 micro-millimetre." | p. 366 | | Proc. R. Soc. Lond. 47, 364–367 (1890) |
| materials.rayleigh_oil_film_1890.film_thickness_estimate | olive-oil film that stops camphor motions | 1.6e-9 | m | same, p. 366 |
| materials.rayleigh_oil_film_1890.worked_case | 0.81 mg oil, sp. gr. 0.9, water surface 84 cm across, 1.63e-7 cm | dict | mg; 1; cm; cm | same, p. 365 |
| materials.rayleigh_oil_film_1890.table | 13 rows: oil mass, film thickness, effect on camphor | table | mg; nm | same, p. 366 |
| materials.rayleigh_oil_film_1890.black_soap_film_thickness_reinold_rucker | black soap film, quoted by Rayleigh | 12e-9 | m | same, p. 366 |
| history.pockels-trough-1891 | Pockels's letter of January 10, 1891 describing the sliding-barrier trough | p. 437 | | Nature 43, 437–439 (1891) |
| materials.pockels_trough_1891.trough_dimensions | tin trough 70 × 5 × 2 cm, partition strip about 1½ cm wide | dict | cm | same, p. 437 |
| materials.pockels_trough_1891.disk_diameter | disk for the surface-tension balance | 6 | mm | same, p. 438 |
| materials.pockels_trough_1891.tension_min_to_max_ratio | min : max separating weight, contaminated surface | 52 : 100 | ratio | same, p. 438 |
| history.fermi-trinity-1945 | exact wording of the paper-scrap paragraph | | | Fermi memo, July 16, 1945 (scan in Katz, arXiv:2103.05784, Fig. 1) |
| materials.trinity_test.fermi_paper_displacement | "The shift was about 2½ meters" | 2.5 | m | same |
| materials.trinity_test.fermi_yield_estimate | "ten thousand tons of T.N.T." | 10000 | tons of TNT | same |
| materials.trinity_test.fermi_distance, fermi_drop_height, fermi_blast_arrival_time | about ten miles; about six feet; about 40 s | 10; 6; 40 | mile; foot; s | same |
| materials.trinity_test.yield_doe_nv209 | official DOE yield | 21 | kt | DOE/NV-209 Rev 16 (2015), test 1 |
| materials.trinity_test.yield_selby_2021 | radiochemical reassessment | 24.8 ± 2 | kt | Selby et al., Nucl. Technol. 207, S321 (2021) |
| standards.ton_TNT | ton of TNT (energy equivalent), defined | 4.184e9 | J | NIST SP 811, p. 55, fn. 25 |
| standards.foot, standards.mile | international foot, mile | 0.3048; 1609.344 (exact) | m | NIST SP 811, pp. 42, 49, 52 |
| standards.cup_nutrition_label | cup on U.S. food labels (glass of water) | 240 (exact) | mL | 21 CFR 101.9(b)(5)(viii), p. 29 |
| species.H2O.liquid_density_isotherm_298K (exists) | water at 298.15 K, 1 bar | 55.344558 | mol L⁻¹ | WebBook fluid |
| species.H2O.molar_mass (exists) | water | 18.0153 | g mol⁻¹ | WebBook |
| materials.human_breathing.tidal_volume_openstax | air per quiet breath, "about 500 milliliters" | 500 | mL | OpenStax A&P 2e, Sec. 22.3 |
| materials.human_breathing.respiratory_rate_openstax | adult breathing rate | 12–18 | min⁻¹ | same |
| materials.earth_atmosphere.total_mass_trenberth | mass of the atmosphere | 5.1480e18 | kg | Trenberth and Smith, J. Climate 18, 864 (2005), abstract |
| materials.earth_atmosphere.dry_mass_trenberth | dry air only | 5.1352e18 ± 0.0003e18 | kg | same |
| materials.earth_atmosphere.mean_surface_pressure_trenberth | global mean surface pressure | 985.50 | hPa | same |
| materials.earth_atmosphere.total_mass_nasa, scale_height_nasa | 5.1e18 kg; scale height | 5.1e18; 8.5 | kg; km | NASA Earth Fact Sheet |
| materials.earth.mean_radius_nasa | volumetric mean radius | 6371.000 | km | NASA Earth Fact Sheet |
| materials.dry_air.molar_mass, collision_diameter (exist) | 28.9644 g mol⁻¹; 3.65e-10 m | | | U.S. Standard Atmosphere 1976 |
| materials.us_standard_atmosphere.* (exist) | T0 288.15 K, p0 101325 Pa, R*, lapse rate, pressure_at_altitude table (1600, 3650, 8850 m) | | | U.S. Standard Atmosphere 1976 |
| standards.g_n (exists) | standard gravity | 9.80665 | m s⁻² | CGPM 1901 |

**Derive (checked).**
- Franklin's film: half an acre = 2023 m²; d = V/A = 2.44 nm for a U.S. teaspoon (4.93 mL), 2.47 nm for
  5 mL, 0.99 nm for 2 mL. (The outline's "about 1 nm" holds only for a teaspoon of about 2 mL; for 5 mL the film
  is about 2.5 nm. The writer should state the volume assumed.) An acre based on the international foot is
  4046.856 m², the same to four digits.
- Rayleigh's worked case: (0.00081 g/0.9 g cm⁻³)/(π × 84²/4 cm²) = 1.624e-7 cm; he printed 1.63.
- Trinity: 10 kt = 4.184e13 J; 21 kt = 8.786e13 J; 24.8 kt = 1.038e14 J. Ten miles = 16.09 km; six feet =
  1.83 m; mean speed of the blast front 16 093 m/40 s = 402 m s⁻¹.
- Glass of water: 0.240 L × 55.344558 mol/L = 13.28 mol = 8.00e24 molecules (239.3 g).
- Air in the atmosphere: 5.1480e21 g/28.9644 g mol⁻¹ = 1.777e20 mol (1.07e44 molecules). Cross-check
  p0 × 4πR²/g_n = 5.27e18 kg (sea-level pressure over the whole sphere; Trenberth's 985.50 hPa gives 5.13e18 kg).
- Caesar's last breath: 500 mL at 101325 Pa and 310.15 K is 0.01965 mol (1.18e22 molecules), 1.1e-22 of the
  atmosphere; if it is fully mixed, each breath today holds about 1.3 of its molecules (1.4 at 298.15 K).
- Scale height H = R*T0/(M0 g_n) = 8.434 km (USSA constants; 8.435 km with CODATA R); NASA rounds to 8.5 km.
- Mean free path of air, λ = k_B T/(√2 π d² p) with d = 3.65e-10 m: 66.3 nm at 288.15 K and 101325 Pa;
  69.5 nm at 298.15 K and 1 bar.

## Missing or uncertain

- **Franklin's teaspoon:** no source gives the volume of a 1773 English teaspoon; the registry holds the
  modern U.S. teaspoon (NIST, 4.93 mL) and the food-label teaspoon (5 mL). With these the film is about 2.5 nm,
  not 1 nm. Franklin's area is his own guess ("perhaps").
- **Rayleigh's thickness** assumes the film has the density of bulk oil (his specific gravity 0.9); he says so.
- **Pockels's 1891 letter gives no molecular size or area per molecule.** The later "Pockels point" (area per
  molecule) comes from Rayleigh's 1899 paper, which was not read and is not stored.
- **Fermi's memo** was read from the scan reproduced in Katz (arXiv 2021), which credits the Los Alamos Reports
  Archive (A-83-0002, 6-4); the National Archives copy was not opened. Katz notes that Hoddeson et al. (1993)
  give the displacement as 2½ feet; the memo says 2½ meters.
- **Trinity yield:** the DOE table lists 21 kt as a "Yield Range" entry. The 24.8 ± 2 kt reassessment was read in
  the arXiv preprint (whose title differs slightly from the published one); the published article was not opened.
- **Water dimer D0:** taken from the abstract (PubMed); the full text may not be open.
- **Femtosecond pulse duration:** no open source with a single typical number was found; the Nobel 1999 release
  says "some tens of femtoseconds", stored as a statement. The Nobel 2018 popular information says pulses "as
  short as a femtosecond" and "a few femtoseconds" (not stored).
- **Ibuprofen:** the label read is the 2007 MOTRIN prescription label; a newer version was not checked. The
  half-life is a range (1.8–2.0 h), with no single value.
- **Visible range:** NASA says "typically" 380–700 nm; other sources give 400–700 or 380–750 nm.
- **Food energy:** FNDDS lists kcal only; kJ come from 1 kcal = 4.184 kJ (`standards.cal_th`).
- **Bond lengths:** CCCBDB gives no structure type for the Herzberg (1966) entries (ethane, benzene); water and
  H2 are r_e values.
- **OpenStax Anatomy and Physiology 2e:** the fetched page states CC BY-NC-SA 4.0; only numbers are taken.
- **Not sourced here:** a measured concentration–time curve for "a reaction rate from a concentration curve" and
  a T(t) example for the chain rule (Section 0.2). Use the Chapter 10 kinetics keys (registry agent r10, running
  in parallel) or ask for a targeted search. No data are needed for the small-angle pendulum.

## New keys (for the merge)

Constants: `constants.c`, `constants.Delta_nu_Cs`, `constants.K_cd`.

Standards: `standards.si_prefixes`, `foot`, `mile`, `acre`, `teaspoon_us`, `teaspoon_nutrition_label`,
`cup_nutrition_label`, `ton_TNT`.

Species properties (existing species): `species.H2.bond_length_HH_cccbdb`; `species.H2O.bond_length_OH_cccbdb`,
`bond_angle_HOH_cccbdb`; `species.C6H6.bond_length_CC_cccbdb`; `species.C2H6.bond_length_CC_cccbdb`,
`bond_length_CH_cccbdb`.

New materials keys (each with `_name`):
- `visible_light`: wavelength_range_nasa
- `femtochemistry`: laser_flash_duration_nobel1999, molecular_vibration_period_nobel1999,
  icn_dissociation_time_nobel1999, light_path_100fs_nobel1999
- `food_energy`: banana_raw_energy, banana_medium_mass, cheeseburger_energy, cheeseburger_mass,
  reference_daily_intake_fda
- `water_dimer`: dissociation_energy_D0
- `ibuprofen`: serum_half_life_fda
- `franklin_pond_1774`: oil_volume_statement, calmed_area
- `rayleigh_oil_film_1890`: film_thickness_estimate, worked_case, table, black_soap_film_thickness_reinold_rucker
- `pockels_trough_1891`: trough_dimensions, disk_diameter, tension_min_to_max_ratio
- `trinity_test`: fermi_paper_displacement, fermi_yield_estimate, fermi_distance, fermi_drop_height,
  fermi_blast_arrival_time, yield_doe_nv209, yield_selby_2021
- `human_breathing`: tidal_volume_openstax, respiratory_rate_openstax
- `earth_atmosphere`: total_mass_trenberth, dry_mass_trenberth, mean_surface_pressure_trenberth,
  scale_height_nasa, total_mass_nasa
- `earth`: mean_radius_nasa

New top-level group `nuclides`: `_note`, `C-14.half_life`, `I-131.half_life`.

History: `si-2019-defining-constants`, `kilogram-prototype-1889`, `kilogram-prototype-drift`,
`kilogram-h-continuity-2019`, `mole-1971-definition`, `meter-1983-definition`, `franklin-oil-pond-1774`,
`rayleigh-oil-film-1890`, `pockels-trough-1891`, `fermi-trinity-1945`.

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-13): 40 top-level items
added (3 constants, 8 standards, 6 species properties, 12 materials keys, 10 history entries, the `nuclides`
group), no conflicts.
