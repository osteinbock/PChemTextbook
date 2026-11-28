# Registry values for Sections 2.4 and 2.5

Registry agent, 2026-11-11. All values are in `book/registry/data.json`; every new entry carries
`value`, `unit`, `source` (with the exact query URL), `conditions` where they matter and
`"retrieved": "2026-11-11"`. Values are stored with the digits the source prints; compute scripts
round. "WebBook" = NIST Chemistry WebBook, SRD 69; "WebBook fluid" = its Thermophysical Properties of
Fluid Systems pages (reference equations of state, cited in each entry). Existing keys and values
were not changed, and `ch02_01.py`, `ch02_02.py` and `ch02_03.py` run and produce identical output files.

Read a value with `registry.species("N2", "jt_coefficient_298K_1bar")`; for standards and materials use
`registry.DATA["standards"]["g_n"]["value"]` and `registry.DATA["materials"]["dry_air"]["molar_mass"]["value"]`.

## Constants and standards

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.k_B | Boltzmann constant (existing) | 1.380649e-23 | J K-1 | CODATA 2022, exact |
| constants.N_A | Avogadro constant (existing) | 6.02214076e+23 | mol-1 | CODATA 2022, exact |
| constants.h | Planck constant (existing) | 6.62607015e-34 | J s | CODATA 2022, exact |
| (registry.gas_constant()) | R = k_B N_A | 8.31446261815324 | J K-1 mol-1 | derived, exact |
| standards.g_n | standard acceleration of gravity | 9.80665 | m s-2 | 3rd CGPM (1901), Declaration 2 (definition) |
| standards.p_standard | standard pressure | 100000 | Pa | IUPAC Green Book 3rd ed., Sec. 2.11.1 (v), p. 62 |
| standards.bar, standards.atm | 1 bar, 1 atm | 100000, 101325 | Pa | IUPAC Green Book; 10th CGPM (1954), Res. 4 |

## 2.4 Adiabatic changes

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.cp_shomate | Shomate Cp,m, 100–500 K and 500–2000 K (existing) | A–E | J K-1 mol-1 | WebBook (NIST-JANAF) |
| species.CO2.cp_shomate | Shomate Cp,m, 298–1200 K (existing) | A–E | J K-1 mol-1 | WebBook (NIST-JANAF) |
| species.Ar.cp_shomate | Shomate Cp,m, 298–6000 K (existing) | A–E | J K-1 mol-1 | WebBook (NIST-JANAF) |
| species.O2.cp_shomate | Shomate Cp,m, 100–700, 700–2000, 2000–6000 K (new; for air) | A–E | J K-1 mol-1 | WebBook (NIST-JANAF) |
| species.He.cp_shomate | Shomate Cp,m, 298–6000 K (new) | A–E | J K-1 mol-1 | WebBook (NIST-JANAF) |
| species.N2.cp_298K_1bar, cv_298K_1bar | real-gas Cp,m, CV,m at 298.15 K, 1 bar | 29.171205, 20.817842 | J K-1 mol-1 | WebBook fluid |
| species.Ar.cp_298K_1bar, cv_298K_1bar | same | 20.834492, 12.479213 | J K-1 mol-1 | WebBook fluid |
| species.He.cp_298K_1bar, cv_298K_1bar | same | 20.786304, 12.472675 | J K-1 mol-1 | WebBook fluid |
| species.CO2.cp_298K_1bar, cv_298K_1bar | same | 37.441788, 28.934539 | J K-1 mol-1 | WebBook fluid |
| species.{N2,O2,Ar,CO2,He}.molar_mass | molar masses | 28.0134, 31.9988, 39.948, 44.0095, 4.002602 | g mol-1 | WebBook |
| materials.dry_air.composition | mole fractions of dry air (N2 0.78084, O2 0.209476, Ar 0.00934, CO2 0.000314, and traces) | list | 1 | U.S. Standard Atmosphere 1976, Table 3 |
| materials.dry_air.molar_mass | mean molar mass of dry air, M0 | 28.9644 | g mol-1 | U.S. Standard Atmosphere 1976, p. 9 |
| materials.dry_air.gamma | adopted heat-capacity ratio of air | 1.400 | 1 | U.S. Standard Atmosphere 1976, p. 4 |

**Derive: heat-capacity ratio.** Real gas at 298.15 K and 1 bar, γ = Cp/CV from the fluid entries:
N2 1.4013, Ar 1.6695, He 1.6665, CO2 1.2940. Ideal gas at 300 K from Shomate, CV,m = Cp,m − R:
Cp,m = 29.125 (N2), 29.392 (O2), 20.786 (Ar), 20.786 (He), 37.218 (CO2) J K⁻¹ mol⁻¹, so
γ = 1.3995 (N2), 1.2877 (CO2), 1.6667 (Ar, He).

**Derive: Cp,m of dry air and the dry adiabatic lapse rate.** No open source gives Cp,m of air directly
(the WebBook fluid pages have no air), so Cp,m(air) = Σ x_i Cp,m,i / Σ x_i over N2, O2, Ar and CO2 with
the Shomate fits: 29.105 J K⁻¹ mol⁻¹ at 300 K (ideal-gas γ = 1.3999). Lapse rate
g M/Cp,m = 9.80665 × 0.0289644 / 29.105 = **9.759 K km⁻¹**. With the adopted γ = 1.400
(Cp,m = 3.5R = 29.101 J K⁻¹ mol⁻¹) it is 9.761 K km⁻¹. The mean molar mass from Table 3 and the WebBook
molar masses of the four main components is 28.9639 g mol⁻¹ (M0 = 28.9644 uses the 1976 atomic weights and all ten components).

## 2.5 How internal energy and enthalpy depend on conditions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.jt_coefficient_298K_1bar | Joule–Thomson coefficient, 298.15 K, 1 bar | 0.21486115 | K bar-1 | WebBook fluid |
| species.CO2.jt_coefficient_298K_1bar | same | 1.0932432 | K bar-1 | WebBook fluid |
| species.He.jt_coefficient_298K_1bar | same | −0.062925698 | K bar-1 | WebBook fluid |
| species.H2.jt_coefficient_298K_1bar | same, normal hydrogen | −0.029939505 | K bar-1 | WebBook fluid |
| species.N2.jt_isobar_1bar | μJT at 1 bar, T = 560–680 K in steps of 10 K | 13 rows | K; K bar-1 | WebBook fluid |
| species.H2.jt_isobar_1bar | μJT at 1 bar, T = 160–240 K in steps of 10 K | 9 rows | K; K bar-1 | WebBook fluid |
| species.He.jt_isobar_1bar | μJT at 1 bar, T = 20–60 K in steps of 5 K | 9 rows | K; K bar-1 | WebBook fluid |
| species.H2O.liquid_density_isobar_1bar | ρ of liquid water at 1 bar, T = 297.15, 298.15, 299.15 K | 3 rows | K; mol L-1 | WebBook fluid (IAPWS-95) |
| species.H2O.liquid_density_isotherm_298K | ρ of liquid water at 298.15 K, p = 0.5, 1.0, 1.5 bar | 3 rows | bar; mol L-1 | WebBook fluid (IAPWS-95) |
| species.C6H6.liquid_density_isobar_1bar | same for liquid benzene | 3 rows | K; mol L-1 | WebBook fluid |
| species.C6H6.liquid_density_isotherm_298K | same for liquid benzene | 3 rows | bar; mol L-1 | WebBook fluid |
| species.{N2,Ar}.low_pressure_isotherms | low-pressure densities for B(T) (see the Chapter 1 note) | 50 rows each | K; bar; mol L-1 | WebBook fluid |
| species.{N2,H2,He,CO2}.Tc, pc | critical constants (for the liquefaction discussion) | see Chapter 1 note | K; bar | WebBook fluid |

μJT = (∂T/∂p)_H; positive means the gas cools on expansion. Liquid densities at 298.15 K, 1 bar:
water 55.344558 mol L-1, benzene 11.184724 mol L-1.

**Derive: upper inversion temperature.** T where μJT changes sign along the 1 bar isobar, by linear
interpolation between the bracketing rows: **N2 607.33 K, H2 200.55 K, He 45.35 K.** A check at
0.01 bar for N2 (not stored) gives about 607.9 K, so 1 bar is effectively the low-pressure limit.
These come from the NIST reference equations of state; older values quoted elsewhere may differ, and the
text should use these (or state its own source).

**Derive: expansion coefficient, isothermal compressibility, internal pressure.** Central differences at
298.15 K and 1 bar: α = −(1/ρ)(Δρ/ΔT) over 297.15–299.15 K; κT = (1/ρ)(Δρ/Δp) over 0.5–1.5 bar;
πT = Tα/κT − p.

| Liquid | α/K⁻¹ | κT/bar⁻¹ | κT/Pa⁻¹ | πT/bar |
| --- | --- | --- | --- | --- |
| water | 2.57261e-4 | 4.52438e-5 | 4.52438e-10 | 1694.3 |
| benzene | 1.20553e-3 | 9.62026e-5 | 9.62026e-10 | 3735.2 |

**Cross-check of μJT against B(T)** (optional for the text): at low pressure
μJT ≈ (T dB/dT − B)/Cp,m. For N2 at 300 K, B = −4.482 cm³ mol⁻¹ and dB/dT ≈ (B(350 K) − B(250 K))/(100 K)
= 0.1989 cm³ mol⁻¹ K⁻¹ give 0.220 K bar⁻¹, against the NIST 0.212 K bar⁻¹ at 300 K and 1 bar. The
4% gap comes from the coarse 100 K difference.

## Missing or uncertain

- **Cp,m of dry air:** no open source found; derived from the Shomate fits as above (the U.S. Standard
  Atmosphere gives only the adopted γ = 1.400).
- **Upper inversion temperatures:** no open tabulation used; derived from NIST μJT data as above.
- **Second liquid:** benzene was chosen because the WebBook fluid pages include it (ethanol is not
  there; methanol, hexane and toluene are). Its equation of state is cited on the page as an
  unpublished update of Thol, Lemmon and Span (2012).
- **Helium equation of state** is cited on the WebBook page as "to be submitted" (Ortiz-Vega et al.
  2018); the WebBook page is the citable source.
- The Shomate entries for O2 and He list `check` values read from the WebBook Cp table on the same page.
