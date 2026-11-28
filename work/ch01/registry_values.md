# Registry values for Sections 1.1–1.4

Registry agent, 2026-11-11. All values are in `book/registry/data.json`; every new entry carries
`value`, `unit`, `source` (with the exact query URL), `conditions` where they matter and
`"retrieved": "2026-11-11"`. Values are stored with the digits the source prints; compute scripts
round. "WebBook" = NIST Chemistry WebBook, SRD 69; "WebBook fluid" = its Thermophysical Properties of
Fluid Systems pages (reference equations of state, cited in each entry). New top-level groups:
`standards` (defined values) and `materials` (dry air); `_about` says so.

Read a value with `registry.species("CO2", "Tc")`; for standards and materials use
`registry.DATA["standards"]["g_n"]["value"]` and `registry.DATA["materials"]["dry_air"]["molar_mass"]["value"]`.
The gas constant comes from `registry.gas_constant()` (k_B N_A, exact).

## 1.1 The ideal gas

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| standards.p_standard | standard pressure | 100000 | Pa | IUPAC Green Book 3rd ed., Sec. 2.11.1 (v), p. 62 (definition) |
| standards.bar | the bar | 100000 | Pa | IUPAC Green Book 3rd ed., Sec. 2.10 note (11), p. 48 (definition) |
| standards.atm | standard atmosphere | 101325 | Pa | 10th CGPM (1954), Resolution 4 (definition) |
| standards.T_celsius_zero | zero of the Celsius scale (ice point to within 0.01 K of the triple point) | 273.15 | K | SI Brochure 9th ed., Sec. 2.3.1, p. 129 (definition) |
| standards.T_triple_water | triple point of water | 273.16 | K | ITS-90, Table 1 (assigned value) |
| constants.k_B, constants.N_A | Boltzmann and Avogadro constants (existing) | exact | | CODATA 2022 |
| species.N2.molar_mass | molar mass (existing entry) | 28.0134 | g mol-1 | WebBook |
| species.O2.molar_mass | molar mass | 31.9988 | g mol-1 | WebBook |
| species.Ar.molar_mass | molar mass | 39.948 | g mol-1 | WebBook |
| species.CO2.molar_mass | molar mass | 44.0095 | g mol-1 | WebBook |
| species.He.molar_mass | molar mass | 4.002602 | g mol-1 | WebBook |
| species.H2.molar_mass | molar mass | 2.01588 | g mol-1 | WebBook |
| species.CH4.molar_mass | molar mass | 16.0425 | g mol-1 | WebBook |
| species.H2O.molar_mass | molar mass | 18.0153 | g mol-1 | WebBook |
| species.Ne.molar_mass | molar mass | 20.1797 | g mol-1 | WebBook |
| species.NH3.molar_mass | molar mass | 17.0305 | g mol-1 | WebBook |
| materials.dry_air.composition | mole fractions of sea-level dry air, 10 components: N2 0.78084, O2 0.209476, Ar 0.00934, CO2 0.000314, Ne 0.00001818, He 0.00000524, Kr 0.00000114, Xe 0.000000087, CH4 0.000002, H2 0.0000005 | list | 1 | U.S. Standard Atmosphere 1976, Table 3, p. 3 |
| materials.dry_air.molar_mass | mean molar mass of dry air, M0 | 28.9644 | g mol-1 | U.S. Standard Atmosphere 1976, Sec. 1.2.4, p. 9 |
| materials.dry_air.co2_mole_fraction_2025 | global annual mean CO2, 2025 (uncertainty 0.05) | 425.62 | umol mol-1 (ppm) | NOAA GML, co2_annmean_gl.txt (2025 value may still be revised) |

The 1976 composition has 314 ppm CO2; for a present-day statement use `co2_mole_fraction_2025`.

## 1.2 Molecular speeds and collisions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.*.molar_mass | molar masses (Section 1.1 table) | | g mol-1 | WebBook |
| species.N2.viscosity_298K_1bar | viscosity, 298.15 K, 1 bar | 17.804568 | uPa s | WebBook fluid; Lemmon and Jacobsen (2004) |
| species.O2.viscosity_298K_1bar | viscosity, 298.15 K, 1 bar | 20.549922 | uPa s | WebBook fluid; Lemmon and Jacobsen (2004) |
| species.Ar.viscosity_298K_1bar | viscosity, 298.15 K, 1 bar | 22.623771 | uPa s | WebBook fluid; Lemmon and Jacobsen (2004) |
| species.He.viscosity_298K_1bar | viscosity, 298.15 K, 1 bar | 19.845567 | uPa s | WebBook fluid; Arp et al., NIST TN 1334 (page states 10% uncertainty) |
| species.CO2.viscosity_298K_1bar | viscosity, 298.15 K, 1 bar | 14.914498 | uPa s | WebBook fluid; Laesecke and Muzny (2017) |
| materials.dry_air.collision_diameter | mean effective collision diameter of air molecules | 3.65e-10 | m | U.S. Standard Atmosphere 1976, p. 4 |

**Derive: hard-sphere collision diameter from viscosity.** Chapman–Enskog result for hard spheres,
η = (5/16) √(π m k_B T) / (π d²), so d = √[(5/16) √(π m k_B T) / (π η)], with m = M/N_A; collision
cross-section σ = π d². Check at 298.15 K:

| Gas | d/nm | σ/nm² |
| --- | --- | --- |
| N2 | 0.3702 | 0.4305 |
| O2 | 0.3562 | 0.3986 |
| Ar | 0.3589 | 0.4046 |
| He | 0.2156 | 0.146 |
| CO2 | 0.4528 | 0.6441 |

The diameter depends on the model: if the section instead uses the elementary mean-free-path result
for η (η = (1/3) n m v̄ λ or similar), the diameters differ by a constant factor. The writer should use
one formula consistently and say which. Check for air: λ = k_B T/(√2 π d² p) with d = 3.65e-10 m at
288.15 K and 101325 Pa gives λ = 6.633e-8 m.

## 1.3 Real gases and the compression factor

| Registry path | What | Points | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.isotherm_300K | p, ρ, phase at 300 K; p = 1 and 25–600 bar in steps of 25 | 25 | bar; mol L-1 | WebBook fluid (Span et al. 2000) |
| species.CH4.isotherm_300K | same | 25 | bar; mol L-1 | WebBook fluid (Setzmann and Wagner 1991) |
| species.CO2.isotherm_300K | same; **300 K is below Tc**: vapor up to 67.130781 bar, then liquid; both coexisting phases listed at that pressure | 27 | bar; mol L-1 | WebBook fluid (Span and Wagner 1996) |
| species.CO2.isotherm_320K | same at 320 K (supercritical, for a smooth CO2 curve) | 25 | bar; mol L-1 | WebBook fluid (Span and Wagner 1996) |
| species.H2.isotherm_300K | same, normal hydrogen | 25 | bar; mol L-1 | WebBook fluid (Leachman et al. 2009) |
| species.He.isotherm_300K | same | 25 | bar; mol L-1 | WebBook fluid (Ortiz-Vega et al. 2018) |
| species.N2.low_pressure_isotherms | T, p, ρ at T = 150, 200, 250, 300, 350, 400, 450, 500, 600, 700 K and p = 2, 4, 6, 8, 10 bar | 50 | K; bar; mol L-1 | WebBook fluid (Span et al. 2000) |
| species.Ar.low_pressure_isotherms | same temperatures and pressures | 50 | K; bar; mol L-1 | WebBook fluid (Tegeler et al. 1999; fitted to 700 K) |

**Derive: compression factor.** Z = p/(ρRT), with p in Pa and ρ in mol m-3 (ρ in mol L-1 times 1000).
Check:

| Gas, T | Z at 1 bar | Minimum Z (pressure) | Z at 600 bar |
| --- | --- | --- | --- |
| N2, 300 K | 0.999825 | 0.9966 (50 bar) | 1.4835 |
| CH4, 300 K | 0.998315 | 0.8213 (175 bar) | 1.3261 |
| CO2, 300 K | 0.995128 | 0.4410 saturated vapor, 0.1744 saturated liquid (67.13 bar) | 1.0039 (liquid) |
| CO2, 320 K | | 0.3158 (125 bar) | |
| H2, 300 K | 1.000584 | none: Z rises from 1 bar on | 1.3834 |
| He, 300 K | 1.000474 | none: Z rises from 1 bar on | 1.2681 |

**Derive: second virial coefficient and Boyle temperature.** At each T, fit a straight line to
(Z − 1)/ρ against ρ (ρ in mol m-3) over the five pressures; the intercept is B, the slope C.
Check (B in cm³ mol⁻¹):

| T/K | 150 | 200 | 250 | 300 | 350 | 400 | 450 | 500 | 600 | 700 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N2 | −71.735 | −35.687 | −16.381 | −4.482 | 3.510 | 9.199 | 13.421 | 16.657 | 21.232 | 24.252 |
| Ar | −86.266 | −47.916 | −27.589 | −15.109 | −6.730 | −0.753 | 3.700 | 7.128 | 12.018 | 15.297 |

Boyle temperature by linear interpolation where B = 0: **N2 328.0 K**, **Ar 408.5 K**. A finer
interpolation (for example a quadratic through three points, or extra NIST isotherms) would move
these by a few kelvin; the script should state its method.

## 1.4 The van der Waals equation and the critical point

Critical constants are those of the reference equation of state for each fluid, from the WebBook
fluid results page ("Auxiliary Data: Additional fluid properties").

| Species | Tc/K (species.X.Tc) | pc/bar (species.X.pc) | ρc/(mol L-1) (species.X.rhoc) | EOS |
| --- | --- | --- | --- | --- |
| CO2 | 304.1282 | 73.773 | 10.6249 | Span and Wagner (1996) |
| N2 | 126.192 | 33.958 | 11.1839 | Span et al. (2000) |
| O2 | 154.581 | 50.430 | 13.63 | Schmidt and Wagner (1985) |
| Ar | 150.687 | 48.630 | 13.4074 | Tegeler et al. (1999) |
| He | 5.1953 | 2.2832 | 17.3837 | Ortiz-Vega et al. (2018) |
| H2 (normal) | 33.145 | 12.964 | 15.508 | Leachman et al. (2009) |
| CH4 | 190.564 | 45.992 | 10.139 | Setzmann and Wagner (1991) |
| H2O | 647.096 | 220.640 | 17.873728 | Wagner and Pruss (2002), IAPWS-95 |
| NH3 | 405.56 | 113.634 | 13.696 | Gao et al. (2018) |

Each entry also stores the value as printed (`printed`), because JSON drops trailing zeros (50.430 is stored as 50.43).

| Registry path | What | Points | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.CO2.saturation_curve | T, vapor pressure p, ρ of saturated liquid and vapor; T = 220–300 K in steps of 5 K, plus 302 and 304 K | 19 | K; bar; mol L-1 | WebBook fluid, saturation properties (Span and Wagner 1996) |
| species.CO2.isotherm_300K, isotherm_320K | see Section 1.3 | | | |

**Derive: critical molar volume, Zc and van der Waals constants.** Vc = 1/ρc; Zc = pc/(ρc R Tc);
a = 27R²Tc²/(64pc); b = RTc/(8pc). Check:

| Species | Vc/(cm³ mol⁻¹) | Zc | a/(bar L² mol⁻²) | b/(L mol⁻¹) |
| --- | --- | --- | --- | --- |
| CO2 | 94.12 | 0.2746 | 3.6565 | 0.04285 |
| N2 | 89.41 | 0.2894 | 1.3676 | 0.03862 |
| O2 | 73.37 | 0.2879 | 1.3819 | 0.03186 |
| Ar | 74.59 | 0.2895 | 1.3618 | 0.03220 |
| He | 57.53 | 0.3041 | 0.0345 | 0.02365 |
| H2 | 64.48 | 0.3033 | 0.2471 | 0.02657 |
| CH4 | 98.63 | 0.2863 | 2.3028 | 0.04306 |
| H2O | 55.95 | 0.2294 | 5.5348 | 0.03048 |
| NH3 | 73.01 | 0.2461 | 4.2214 | 0.03709 |

(van der Waals predicts Zc = 3/8 = 0.375; the real values above are the point for the text.)
CO2 coexistence check: at 300 K, p = 67.130781 bar, ρ(liquid) = 15.433816 and ρ(vapor) = 6.1028148 mol L-1;
at 220 K, p = 5.9913045 bar, ρ(liquid) = 26.497275 and ρ(vapor) = 0.35940677 mol L-1.

## Missing or uncertain

- **Collision diameters of individual gases:** no open, documented tabulation was used; they are
  derived from NIST viscosities with the hard-sphere formula above (model-dependent). Only air has a
  documented adopted value (3.65e-10 m, U.S. Standard Atmosphere 1976).
- **Dry-air composition:** the U.S. Standard Atmosphere 1976 is the documented open source used. A newer
  composition (for example the CIPM-2007 air-density formula) was not retrieved or checked.
- **Helium viscosity:** the WebBook page states a 10% uncertainty for the correlation it uses.
- **Helium and ammonia equations of state** are cited on the WebBook pages as "to be submitted" (2018);
  the WebBook page is the citable source.
- The existing `species.N2.molar_mass` entry (not changed) has no `retrieved` date and no URL; its
  value matches the WebBook page (https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379).
