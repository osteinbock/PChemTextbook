# Chapter 5 registry values (Sections 5.1–5.4)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r05/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>`. 32 entries were added (counting 4 `_name` lines;
4 new species keys: ATP, ADP, Pi, Hg; 1 new constant: e). A script compared every existing key with
a copy taken before the edit: none was changed or removed. The file was written with
`tools/registry_json.py` `dump()` (house layout confirmed by re-dumping: byte-identical, LF endings),
parses, and loads through `book/compute/registry.py` (executed unchanged with its root pointed at the
sandbox). JSON drops trailing zeros (14.822 stays, 5.740 would be 5.74); the numbers are the
source's exactly.

**Conventions (new; the orchestrator may want to add them to `_about`, which I did not change).**
- **Standard Gibbs energies of formation are not stored; compute scripts derive them**:
  ΔfG° = ΔfH° − (298.15 K)[S°(compound) − Σ ν S°(elements)], from the `dHf_298_<phase>` and
  `S_298_<phase>` entries of Chapters 3 and 4 (CODATA, else JANAF, else WebBook). This keeps the
  ΔfH°, S° and ΔfG° tables of Chapters 3–5 mutually consistent, so ΔG = ΔH − TΔS holds exactly in the
  book. Where ΔfH° is itself derived from a combustion enthalpy (ethanol, glucose), use the derived
  ΔfH°. Checked against JANAF below (agreement within 0.05 kJ mol-1).
- Transformed (biochemical) formation properties: `dGf_prime_298_<phase>`, `dHf_prime_298_<phase>`
  (298.15 K, pH 7, pMg 3, I = 0.25 M). They are a separate scale and never mix with ordinary ΔfG°.
- Molar volumes of condensed phases: `Vm_298_<phase>` in cm3 mol-1 (USGS Bulletin 2131); for liquids
  in the WebBook fluid system the density is stored instead (mol L-1), as in Chapter 2.
- Diamond is stored under `species.C` with the suffix `_diamond` (`dHf_298_s_diamond`,
  `S_298_s_diamond`, `Vm_298_s_diamond`); unsuffixed `C.S_298_s` and `C.Vm_298_s` are graphite.

## 5.1 Helmholtz and Gibbs energies

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| constants.e | elementary charge (for F = e N_A, cell potential of a fuel cell) | 1.602176634e-19 (exact) | C | SI defining constant, CODATA 2022 (NIST page) |
| species.ATP.dGf_prime_298_aq / dHf_prime_298_aq | ATP (sum of species) | −2102.88 / −2981.79 | kJ mol-1 | IUBMB-IUPAC 1994 (Alberty), Table III |
| species.ADP.dGf_prime_298_aq / dHf_prime_298_aq | ADP | −1231.48 / −2000.19 | kJ mol-1 | same |
| species.Pi.dGf_prime_298_aq / dHf_prime_298_aq | inorganic phosphate | −1059.55 / −1299.13 | kJ mol-1 | same |
| species.H2O.dGf_prime_298_l / dHf_prime_298_l | water, transformed at pH 7 | −155.66 / −286.65 | kJ mol-1 | same |

Table III conditions: 298.15 K, 1 bar, pH = 7, pMg = 3, I = 0.25 M; adenosine convention
(ΔfG° = ΔfH° = 0 for adenosine). Pure Appl. Chem. 66, 1641 (1994), DOI 10.1351/pac199466081641; read
from the open IUBMB web version (https://iubmb.qmul.ac.uk/thermod/th42.html), which says it is
identical to the printed document. **The web table heads both columns "ΔfH'°"**; the table's own
Example 1 (glucokinase, ΔrG'° = −20.89 kJ mol-1) uses the second column as ΔfG'°, which fixes the
column meaning (recorded in each entry's `column_note`).

Everything else in 5.1 uses existing data: ΔfH° and S° of Chapters 3–4, R = k_B N_A, F = e N_A.

**Derivations checked (scratch script, python -I, R = k_B N_A, F = e N_A = 96485.332 C mol-1):**
- ΔfG° derived from registry ΔfH° and S° against JANAF's tabulated ΔfG° (kJ mol-1):

  | Species | Derived | JANAF | Diff | ΔfH° source |
  | --- | --- | --- | --- | --- |
  | H2O(l) | −237.140 | −237.141 (H-065) | +0.001 | CODATA |
  | H2O(g) | −228.582 | −228.582 (H-064) | 0.000 | CODATA |
  | CO2(g) | −394.373 | −394.389 (C-095) | +0.016 | CODATA |
  | CO(g) | −137.168 | −137.163 (C-093) | −0.005 | CODATA |
  | NH3(g) | −16.407 | −16.367 (H-083) | −0.040 | CODATA |
  | CH4(g) | −50.768 | −50.768 (C-067) | 0.000 | JANAF |
  | C2H4, C2H2, NO, NO2, N2O4, O3, H2O2 | 68.421, 209.200, 86.601, 51.259, 97.790, 163.186, −105.444 | within 0.003 | | JANAF |
  | NaCl(s), KCl(s), Fe2O3(s) | −384.070, −408.757, −743.521 | −384.024, −408.761, −743.523 | −0.046, +0.004, +0.002 | JANAF |

  The NH3 gap is CODATA's ΔfH° (−45.94) against JANAF's (−45.898); the NaCl gap is CODATA's S°(Na)
  (51.30) against JANAF's element entropy. Derived only (no JANAF check): HCl −95.298, SO2 −300.095,
  CaO −603.296, Al2O3 −1582.257, calcite −1128.883, methanol(l) −167.203, ethanol(l) −173.680,
  benzene(l) 124.498, n-octane(l) 6.659, α-D-glucose(s) −905.870, cyclohexane(g) 32.036,
  cyclohexene(g) 108.199 kJ mol-1. Ions follow the hydrogen-ion convention: ΔfG°(OH−, aq) from the
  reaction ½O2 + H2 → OH− + H+ is −157.220 kJ mol-1 (a writer who tabulates ions must use this
  convention, not ½H2 alone).
- Fuel cell, H2 + ½O2 → H2O(l): ΔrG° = −237.140, ΔrH° = −285.830 kJ mol-1, ΔrS° = −163.306
  J K-1 mol-1, ΔrG°/ΔrH° = 0.8297 (the thermodynamic efficiency limit), −TΔrS° = 48.690 kJ mol-1 as
  heat, E° = −ΔrG°/(2F) = 1.2289 V. To H2O(g): ΔrG° = −228.582, ΔrH° = −241.826, E° = 1.1845 V.
- Glucose(s) + 6 O2 → 6 CO2 + 6 H2O(l): ΔcH° = −2805.00 kJ mol-1, ΔcS° = +262.308 J K-1 mol-1,
  ΔcG° = −2883.21 kJ mol-1 (more negative than ΔcH°: the entropy term adds 78.2 kJ mol-1 of
  available work). Methane: ΔcH° = −890.297, ΔcG° = −817.885 kJ mol-1.
- ATP + H2O → ADP + Pi (biochemical equation; H+ and Mg2+ not balanced): ΔrG'° = −32.49 kJ mol-1,
  ΔrH'° = −30.88 kJ mol-1, ΔrS'° = +5.40 J K-1 mol-1, K' = 4.92 × 10^5. One glucose oxidized
  (ΔcG° −2883.2) is worth 88.7 times one ATP hydrolysis at these standard conditions (an upper bound
  on ATP per glucose; the cell's ΔG' differs from ΔG'° because concentrations are not 1 M).

## 5.2 The fundamental equations and Maxwell relations

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.isochores_300K | p at T = 299, 300, 301 K on isochores rho = 1, 4, 10 mol L-1 | 9 rows | bar | WebBook fluids (Span et al. 2000) |
| species.CO2.isochores_300K | same, rho = 1, 2, 4 mol L-1 (gas, below the 67.13 bar vapor pressure) | 9 rows | bar | WebBook fluids (Span and Wagner 1996) |
| species.N2.jt_isobar_1bar_wide | rho, Cp, μ_JT at 1 bar, 150–700 K, 25 K steps (orchestrator request) | 23 rows | mol L-1, J K-1 mol-1, K bar-1 | WebBook fluids (Span et al. 2000) |
| species.N2.jt_isobar_100bar | same at 100 bar (supercritical) | 23 rows | same | same |

Existing data used: H2O and C6H6 `liquid_density_isobar_1bar` and `liquid_density_isotherm_298K`
(Chapter 2: α and κ_T), N2 and CO2 `Tc`, `pc` (van der Waals a), `jt_isobar_1bar` (560–680 K,
unchanged). Every new fluid entry carries `eos_R_note`; none of the 5.2 derivations needs R except
the van der Waals a, which uses CODATA R like any student calculation.

**Derivations checked:**
- Internal pressure π_T = T(∂p/∂T)_V − p at 300 K (central difference, 299–301 K), against the
  van der Waals a/V_m² with a = 27R²Tc²/(64pc), and against (∂U/∂V)_T from WebBook internal energies
  at rho ± 1% (an independent check of the thermodynamic equation of state; those extra points are
  not stored):

  | Gas | rho / mol L-1 | p / bar | π_T from p(T) / bar | (∂U/∂V)_T / bar | a/V_m² / bar |
  | --- | --- | --- | --- | --- | --- |
  | N2 | 1 | 24.865 | 1.4155 | 1.4154 | 1.3676 |
  | N2 | 4 | 100.303 | 21.980 | 21.978 | 21.882 |
  | N2 | 10 | 280.396 | 132.755 | 132.742 | 136.765 |
  | CO2 | 1 | 22.037 | 6.8157 | 6.8153 | 3.6565 |
  | CO2 | 2 | 38.738 | 26.602 | 26.598 | 14.626 |
  | CO2 | 4 | 59.095 | 100.771 | 100.754 | 58.504 |

  a(N2) = 0.13676, a(CO2) = 0.36565 Pa m6 mol-2. The van der Waals form works for N2 at 300 K
  (T/Tc = 2.4) within 3.5%; for CO2 near its critical temperature (T/Tc = 0.99) the a fitted to Tc and
  pc gives about half the real internal pressure. A good teaching contrast, not a data problem.
- Liquids (Chapter 2 data): water α = 2.5726 × 10^-4 K-1, κ_T = 4.5244 × 10^-10 Pa-1,
  π_T = Tα/κ_T − p = 1694 bar; benzene α = 1.2055 × 10^-3 K-1, κ_T = 9.6203 × 10^-10 Pa-1,
  π_T = 3735 bar.
- Joule–Thomson coefficient from μ_JT = [T(∂V_m/∂T)_p − V_m]/C_p,m with central differences on the
  25 K grid, against the WebBook μ_JT column (K bar-1): 1 bar, 300 K 0.21381 vs 0.21197; 400 K
  0.10156 vs 0.10089; 600 K 0.00232 vs 0.00215; largest difference above 200 K 0.008 K bar-1. 100 bar,
  300 K 0.13859 vs 0.13706; largest difference above 200 K 0.007 K bar-1. The 1% gaps come from the
  25 K step, not the data: with 1 K steps at 300 K and 1 bar the same formula gives 0.21185 vs 0.21197.
  A figure should fit V_m(T) (for example a cubic spline) or show the derived points with that caveat;
  at 100 bar the dense 150–175 K states are worst (175 K: 0.256 vs 0.274). μ_JT at 1 bar changes sign
  between 600 and 625 K (linear interpolation 607.6 K). The new 1 bar rows at 600 and 650 K equal
  `jt_isobar_1bar` exactly.

## 5.3 How Gibbs energy depends on temperature and pressure

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.NH3.janaf_gibbs_table | ΔfG°(T) of NH3(g), 298.15, 300, 400 … 1000 K | 9 rows (−16.367 at 298.15 K) | kJ mol-1 | JANAF H-083 |
| species.H2O.janaf_gibbs_table_gas | ΔfG°(T) of H2O(g), same temperatures | 9 rows (−228.582 at 298.15 K) | kJ mol-1 | JANAF H-064 |
| species.CH3OH.liquid_density_298K_1bar | liquid methanol (in place of ethanol, see Missing) | 24.540336 | mol L-1 | WebBook fluids (de Reuck and Craven) |
| species.Hg.Vm_298_l | liquid mercury | 14.822 ± 0.002 | cm3 mol-1 | USGS Bulletin 2131, p. 7 |
| species.Cu.Vm_298_s | copper | 7.113 ± 0.003 | cm3 mol-1 | USGS Bulletin 2131, p. 6 |
| species.C.Vm_298_s | graphite | 5.298 ± 0.001 | cm3 mol-1 | USGS Bulletin 2131, p. 5 (and p. 76) |
| species.C.Vm_298_s_diamond | diamond | 3.417 ± 0.001 | cm3 mol-1 | USGS Bulletin 2131, p. 5 (and p. 77) |
| species.C.dHf_298_s_diamond | ΔfH° of diamond | 1.9 (printed ± 0.0) | kJ mol-1 | USGS Bulletin 2131, p. 5 |
| species.C.S_298_s_diamond | S° of diamond | 2.38 ± 0.20 | J K-1 mol-1 | USGS Bulletin 2131, p. 5 |

The NH3 and H2O(g) Gibbs tables pair with the existing `janaf_table` / `janaf_table_gas` entries
(ΔfH°(T) on the same rows). Water and benzene molar volumes come from the existing Chapter 2
densities and molar masses. USGS page numbers are printed pages (PDF page = printed + 6); all USGS
numbers were read from the page images.

**Derivations checked:**
- Gibbs–Helmholtz with ΔrH° held at its 298.15 K value,
  ΔrG(T)/T = ΔrG(298.15)/298.15 + ΔrH(298.15)(1/T − 1/298.15), against JANAF (kJ mol-1):

  | T / K | N2 + 3 H2 → 2 NH3: JANAF | extrapolated | H2 + ½O2 → H2O(g): JANAF | extrapolated |
  | --- | --- | --- | --- | --- |
  | 298.15 | −32.734 | −32.734 | −228.582 | −228.582 |
  | 400 | −11.882 | −12.558 | −223.901 | −224.058 |
  | 500 | 9.600 | 7.251 | −219.051 | −219.616 |
  | 600 | 31.758 | 27.061 | −214.007 | −215.174 |
  | 800 | 77.324 | 66.680 | −203.496 | −206.290 |
  | 1000 | 123.820 | 106.299 | −192.590 | −197.405 |

  Ammonia synthesis changes sign between 400 and 500 K (constant ΔH and ΔS: 463.4 K). The constant-ΔH
  extrapolation is good to 0.7 kJ mol-1 at 400 K and misses by 17.5 kJ mol-1 at 1000 K; adding
  Kirchhoff's ΔH(T) (the ΔfH(T) column) closes the gap. These use JANAF's own 298.15 K values
  throughout, so they do not mix with the CODATA-based ΔfG°(NH3) = −16.407.
- Molar volumes at 298.15 K, 1 bar (cm3 mol-1): water 18.0686, benzene 89.4077, methanol 40.7492,
  mercury 14.822, copper 7.113, graphite 5.298, diamond 3.417. Mass densities (g cm-3; carbon and
  mercury with the USGS formula weights 12.011 and 200.59): water 0.99705, benzene 0.87366, methanol
  0.78632, copper 8.9338, graphite 2.2671, diamond 3.5151, mercury 13.5333.
- Graphite → diamond: ΔG° = 1.9 − 298.15 × (2.38 − 5.74)/1000 = 2.9018 kJ mol-1 (USGS tabulates
  2.9 ± 0.1); ΔV = −1.881 cm3 mol-1; with ΔV independent of p, equilibrium at
  p = p° + ΔG°/(−ΔV) = 1.5428 × 10^9 Pa = 15,428 bar (1.54 GPa). ΔfH° has two significant figures, so
  the text should give about 15,000 bar (1.5 GPa).
- G(1000 bar) − G(1 bar) at constant V: water 1.805, copper 0.711 kJ mol-1; ideal gas
  RT ln 1000 = 17.124 kJ mol-1 at 298.15 K.

## 5.4 Chemical potential and fugacity

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.N2.isotherm_300K_hs | p, rho, h, s at 300 K: 0.01, 1, 25–600 bar (25 bar steps) | 26 rows | bar, mol L-1, kJ mol-1, J K-1 mol-1 | WebBook fluids (Span et al. 2000) |
| species.CO2.isotherm_300K_hs | same, with coexisting vapor and liquid at 67.130781 bar | 28 rows | same | WebBook fluids (Span and Wagner 1996) |

Existing data used: species.N2.isotherm_300K and species.CO2.isotherm_300K (Z), the low-pressure
isotherms and Boyle data of Section 1.3, species.<X>.eos.R. The densities in the new entries repeat
the existing isotherms digit for digit. **The WebBook fluid pages give no fugacity or fugacity
coefficient** (column list checked), so the h and s columns are stored instead: G_m = h − Ts gives φ
without integration.

**Derivations checked** (both routes with the equation of state's R, 8.31451; using CODATA R instead
changes ln φ by 6 × 10^-5 at 600 bar):
- ln φ = [G_m(p) − G_m(0.01 bar)]/RT − ln(p/0.01 bar) against ln φ = ∫(Z − 1)/p dp (trapezoid on
  the stored 25 bar grid, starting at p = 0 with the 1 bar integrand):

  | p / bar | N2: φ from G | φ from integral | f / bar | CO2: φ from G | φ from integral | f / bar |
  | --- | --- | --- | --- | --- | --- | --- |
  | 1 | 0.99982 | 0.99982 | 1.000 | 0.99519 | 0.99513 | 0.995 |
  | 25 | 0.99615 | 0.99615 | 24.904 | 0.88049 | 0.88008 | 22.012 |
  | 50 | 0.99374 | 0.99374 | 49.687 | 0.76254 | 0.76110 | 38.127 |
  | 67.130781 (CO2 sat.) | | | | 0.67676 (both phases) | 0.67172 | 45.431 |
  | 100 | 0.99334 | 0.99335 | 99.334 | 0.49051 (liquid) | 0.48509 | 49.051 |
  | 200 | 1.01040 | 1.01039 | 202.080 | 0.30103 | 0.29661 | 60.206 |
  | 300 | 1.04999 | 1.04996 | 314.998 | 0.24240 | 0.23868 | 72.721 |
  | 400 | 1.10966 | 1.10960 | 443.864 | 0.21767 | 0.21428 | 87.070 |
  | 600 | 1.28231 | 1.28221 | 769.389 | 0.20456 | 0.20133 | 122.735 |

  For N2 the 25 bar grid is good to 1 × 10^-4 in φ. For CO2 it is too coarse below the vapor pressure
  (Z falls steeply from 50 to 67 bar): the integral is 0.7% low at saturation and 1.1–1.6% low in the
  liquid. A CO2 example should use the G route or a finer vapor isotherm. The two coexisting
  CO2 rows have the same G_m (φ equal), as phase equilibrium requires.
- Virial estimate ln φ ≈ Bp/RT with B from the 1 bar point (N2 −4.50, CO2 −121.68 cm3 mol-1):
  φ(25 bar) 0.99550 (N2), 0.88519 (CO2); φ(50 bar) 0.99102, 0.78356: good for CO2 at 25 bar, poor by
  50 bar, and for N2 the second virial term alone already misses the minimum of φ near 100 bar.

## Missing or uncertain

- **Ethanol density at 298.15 K:** the WebBook fluid system has no ethanol (methanol only; the request
  returned HTTP 400), and no open source with a documented pure-ethanol density at 298.15 K, 1 bar
  was confirmed (an Acta Chim. Slov. 2001 paper on ethanol–water came up, but its table could not be
  read). Methanol from the WebBook is stored instead. If ethanol is required, NIST's TRC ThermoML
  archive (trc.nist.gov/ThermoML) has open data files of journal measurements; not searched further.
- **Diamond:** JANAF has no diamond table (the carbon index lists only C(ref), C(g) and ions), CODATA
  Key Values do not include it, and the WebBook gives only S° (2.3782, DeSorbo 1953) and Cp. The USGS
  values (from the NBS tables, 1982) are stored; ΔfH° (1.9) has only one decimal and its printed
  uncertainty is "0.0". The NBS tables PDF (J. Phys. Chem. Ref. Data 11, Suppl. 2, on srd.nist.gov)
  is a scan without a text layer and was not searched for the more precise 1.895, 2.377 and 2.900
  (quoted here from memory only, not sourced).
- **ATP:** the IUPAC PDF (joomla.iupac.org) and the JBC full text of Guynn and Veech 1973 (measured
  K' at 38 °C, I = 0.25 M, free Mg2+ 1 mM, DOI 10.1016/S0021-9258(19)43347-4) refused automated
  access (HTTP 403); the IUBMB web copy of the 1994 recommendations served instead. Its Table III
  values are calculated (Alberty and Goldberg 1992), not a single measurement. The column-heading
  slip is described above.
- **Fugacity:** not provided by the WebBook; φ is derived from stored h and s (see 5.4).
- **Hg and C molar masses** are not stored as entries; the USGS formula weights (200.59, 12.011) are
  quoted in the notes only. Add WebBook molar masses if a writer needs mass densities.

## New keys (for the merge)

New constant: constants.e. New species keys (each with `_name`, added whole by the merge): ATP, ADP,
Pi, Hg.

Properties added to existing species:

- species.H2O.dGf_prime_298_l, H2O.dHf_prime_298_l, H2O.janaf_gibbs_table_gas
- species.NH3.janaf_gibbs_table
- species.N2.isochores_300K, N2.isotherm_300K_hs, N2.jt_isobar_1bar_wide, N2.jt_isobar_100bar
- species.CO2.isochores_300K, CO2.isotherm_300K_hs
- species.C.Vm_298_s, C.Vm_298_s_diamond, C.S_298_s_diamond, C.dHf_298_s_diamond
- species.CH3OH.liquid_density_298K_1bar
- species.Cu.Vm_298_s

Entries inside the new keys: ATP.dGf_prime_298_aq, ATP.dHf_prime_298_aq, ADP.dGf_prime_298_aq,
ADP.dHf_prime_298_aq, Pi.dGf_prime_298_aq, Pi.dHf_prime_298_aq, Hg.Vm_298_l.

`tools/registry_json.py merge` adds all of these, because none exists in the book registry at the
property level.
