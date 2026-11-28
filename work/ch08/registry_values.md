# Chapter 8 registry values (Sections 8.1–8.4)

Registry agent, 2026-11-12. All values are in the sandbox copy `sandboxes/r08/registry/data.json`
with full source, conditions, `added_by` and `retrieved: 2026-11-12`; this note lists them in short
form. Paths are written `species.<key>.<property>` and `materials.<key>.<property>`. 41 entries were
added (51 counting the 10 `_name` lines): 16 properties of existing species keys, 10 new species keys
and 1 new materials key. A script compared every existing key with a copy taken before the edit: none
was changed or removed. The file was written with `tools/registry_json.py` `dump()` (re-dump
byte-identical, LF endings), parses, and loads through `book/compute/registry.py` (executed unchanged
with its root pointed at the sandbox). A trial `registry_json.py merge` into a copy of the current book
registry adds 27 top-level items with no conflicts. JSON drops trailing zeros (−0.469920 is stored as
−0.46992); the numbers are the source's exactly. JANAF, CODATA and IUBMB rows were parsed by script
from the downloaded source files, not retyped; Goldberg et al. and IAPWS values were read from page
images.

**Conventions (new).**
- Ions with charge 2 or more are keyed with a caret: `CO3^2-`, `HPO4^2-` (CODATA writes `CO3-2`; the
  `_name` line gives the CODATA row label). Singly charged ions keep the existing style (`HCO3-`,
  `Ag+`).
- `janaf_gibbs_table` rows for the new species carry `T`, `dHf`, `dGf` and `logKf` (the Chapter 5
  tables for NH3 and H2O carry only `T` and `dGf`; code that reads `T` and `dGf` works for both).
- Acid ionization constants from Goldberg et al. (2002) are stored as `ionization_goldberg` under the
  acid's species key, with value fields `reaction`, `pK`, `dG_r`, `dH_r`, `dCp_r`, `evaluation`
  (a list when the acid has several steps).
- Biochemical reactants get their own keys, as ATP, ADP and Pi did in Chapter 5: `Glc` (glucose as a
  sum of species at pH 7, distinct from `C6H12O6`, which is crystalline alpha-D-glucose) and `Glc6P`.

**One source per table.** Gas-phase reaction tables should use either the all-JANAF set (every
`janaf_gibbs_table` row, including the 298.15 K row) or the CODATA set (`dHf_298_*` and `S_298_*`
for CODATA species), not a mix. NO2 and N2O4 are JANAF in every registry entry. NH3, HI, H2O, CO and
CO2 have CODATA dHf and S and JANAF Gibbs tables; the two sets differ by up to 0.3 kJ/mol in dG_r (see
the derivations). Aqueous equilibria use CODATA throughout; acid pK values from Goldberg et al. are
measured equilibrium constants (independent of the formation tables, except carbonate, see 8.3).

## 8.1 Reaction Gibbs energy and the equilibrium constant

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.NO2.dGf_298_g | NO2(g), 298.15 K | 51.258 | kJ mol-1 | JANAF N-007 |
| species.N2O4.dGf_298_g | N2O4(g), 298.15 K | 97.787 | kJ mol-1 | JANAF N-032 |
| species.NO2.dHf_298_g, S_298_g (exist) | NO2(g) | 33.095; 240.034 | kJ mol-1; J K-1 mol-1 | JANAF N-007 |
| species.N2O4.dHf_298_g, S_298_g (exist) | N2O4(g) | 9.079; 304.376 | kJ mol-1; J K-1 mol-1 | JANAF N-032 |
| species.HI._name | hydrogen iodide (CAS 10034-85-2) | | | |
| species.HI.dHf_298_g | HI(g) | 26.50 ± 0.10 | kJ mol-1 | CODATA |
| species.HI.S_298_g | HI(g) | 206.590 ± 0.004 | J K-1 mol-1 | CODATA |
| species.HI.janaf_gibbs_table | HI(g), 298.15, 300, 400–1000 K | 9 rows | K, kJ mol-1, 1 | JANAF H-005 |
| species.I2.janaf_gibbs_table_gas | I2(g), same temperatures | 9 rows (0 from 500 K up: reference state) | K, kJ mol-1, 1 | JANAF I-027 |
| species.I2.dHf_298_g, S_298_g, S_298_s (exist) | I2(g), I2(cr) | 62.42; 260.687; 116.14 | | CODATA |
| species.NH3.dHf_298_g, S_298_g (exist) | NH3(g) | −45.94; 192.77 | | CODATA |
| species.NH3.janaf_gibbs_table (exists) | NH3(g), 298.15–1000 K | 9 rows (dGf −16.367 at 298.15 K) | K, kJ mol-1 | JANAF H-083 |
| species.H2.S_298_g, N2.S_298_g (exist) | | 130.680; 191.609 | J K-1 mol-1 | CODATA |

**Derivations checked (scratch script, python -I, R = k_B N_A = 8.314463 J K-1 mol-1):**
- N2O4 ⇌ 2 NO2 (JANAF): dG_r° = 4.729 kJ/mol, K = 0.1484; dH_r° = 57.111 kJ/mol, dS_r° = 175.692
  J K-1 mol-1, dH_r° − T dS_r° = 4.728 kJ/mol (consistent with dG_r° within rounding).
- H2 + I2(g) ⇌ 2 HI, CODATA: dH_r° = −9.420 kJ/mol, dS_r° = 21.813 J K-1 mol-1, dG_r° = −15.924
  kJ/mol, K = 616.1. With solid iodine, H2 + I2(s) → 2 HI: dH_r° = 53.000, dS_r° = 166.360,
  dG_r° = +3.400 kJ/mol, K = 0.2537 (a nice contrast: the phase of iodine flips the sign).
  All-JANAF at 298.15 K: dG_r° = −16.205 kJ/mol, K = 690.2 (JANAF dHf(HI) = 26.359, 0.14 kJ/mol below
  CODATA). JANAF K at higher T: 128.2 (500 K), 80.57 (600 K), 56.81 (700 K), 43.25 (800 K), 29.05
  (1000 K). The 700 K value is close to the classic Bodenstein-type K ≈ 55 at 698 K, which is not
  stored (no open source; see Missing).
- N2 + 3 H2 ⇌ 2 NH3 at 298.15 K: CODATA dH_r° = −91.880 kJ/mol, dS_r° = −198.109 J K-1 mol-1,
  dG_r° = −32.814 kJ/mol (dfG°(NH3) = −16.407), K = 5.607 × 10^5; JANAF dG_r° = −32.734, K = 5.429 ×
  10^5.

## 8.2 Shifting an equilibrium

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.NO2.janaf_gibbs_table | NO2(g): dHf, dGf, logKf at 250, 298.15, 300, 350, 400, 450, 500, 600 K | 8 rows | K, kJ mol-1, 1 | JANAF N-007 |
| species.N2O4.janaf_gibbs_table | N2O4(g), same rows | 8 rows | K, kJ mol-1, 1 | JANAF N-032 |
| species.NH3.janaf_gibbs_table, janaf_table (exist) | NH3(g), 298.15–1000 K | 9 rows each | | JANAF H-083 |
| materials.haber_bosch.operating_temperature | Haber–Bosch reactor temperature | 350–500 | °C | Royal Society 2020, Fig. 8, p. 12 |
| materials.haber_bosch.operating_pressure | Haber–Bosch synthesis pressure | 150–300 | bar | Royal Society 2020, Fig. 8, p. 12 |
| materials.haber_bosch.world_ammonia_production | global ammonia production ("about") | 176 | Mt per year | Royal Society 2020, p. 6 |
| materials.haber_bosch.population_fed_share | share of world population whose food relies on ammonia fertilizer ("around half") | 0.5 | 1 | Royal Society 2020, p. 6 (citing Smil 2000) |

**Derivations checked:**
- N2O4 ⇌ 2 NO2, K from dG_r(T) = 2 dGf(NO2) − dGf(N2O4): 250 K 1.749 × 10^-3; 298.15 K 0.1484;
  300 K 0.1711; 350 K 4.475; 400 K 51.12; 450 K 335.3; 500 K 1490; 600 K 1.352 × 10^4.
  log10 K from the logKf columns agrees within 0.0012 at every row (JANAF rounding). dH_r(T) = 57.19
  (250 K) to 54.38 kJ/mol (600 K), nearly constant, so the van 't Hoff plot is close to a straight line;
  the 300/400 K slope gives dH_r = 56.868 kJ/mol.
- Ammonia K from the existing JANAF dGf column: 400 K 35.61; 500 K 0.09934; 600 K 1.719 × 10^-3;
  700 K 8.754 × 10^-5; 800 K 8.940 × 10^-6; 1000 K 3.407 × 10^-7. The Haber–Bosch range is 623.15–773.15
  K (between JANAF rows; interpolate ln K linearly in 1/T). Constant-dH extrapolation from 298.15 K
  (CODATA) gives 2.257 × 10^-3 at 623.15 K and 7.235 × 10^-5 at 773.15 K, which overestimates K at
  high T (dH_r grows more negative with T; Chapter 3 Kirchhoff check).
- Every logKf in the new JANAF rows equals −dGf/(RT ln 10) within 0.003.

## 8.3 Equilibria in solution and in biochemistry

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.pKw_iapws_table | pKw of liquid water, 0, 25, 50, 75, 100, 150, 200, 250, 300 °C (0.1 MPa below 100 °C, saturation above) | 14.95, 13.99, 13.26, 12.70, 12.25, 11.64, 11.31, 11.19, 11.29 | 1 | IAPWS R11-24 (2024), Table 3, p. 6 |
| species.H2O.pKw_formula_iapws | Bandura–Lvov equation, revised parameters, with 6 check values | α0 −0.702132, α1 8681.05, α2 −24145.1, β0 0.813876, β1 −51.4471, β2 −0.469920, n 6 | see entry | IAPWS R11-24, Eqs. 2–4, Tables 1–2, pp. 3–4 |
| species.C2H4O2.ionization_goldberg | acetic acid | pK 4.756, dG_r 27.147, dH_r −0.41, dCp_r −142 | 1, kJ mol-1, J K-1 mol-1 | Goldberg et al. 2002, Table 7.2, p. 238 |
| species.NH3.ionization_goldberg | NH4+ = H+ + NH3 | pK 9.245, dG_r 52.771, dH_r 51.95, dCp_r 8 | same | same, Table 7.7, p. 245 |
| species.CO2.ionization_goldberg | carbonate, 2 steps | pK 6.351 and 10.329 | same | same, Table 7.20, p. 264 |
| species.H3PO4.ionization_goldberg | phosphate, 3 steps | pK 2.148, 7.198, 12.35 | same | same, Table 7.51, p. 321 |
| species.Ag+.dHf_298_aq, S_298_aq | Ag+(aq) | 105.79 ± 0.08; 73.45 ± 0.40 | kJ mol-1; J K-1 mol-1 | CODATA |
| species.AgCl.dHf_298_s, S_298_s | AgCl(cr) | −127.01 ± 0.05; 96.25 ± 0.20 | same | CODATA |
| species.CO2.dHf_298_aq, S_298_aq | CO2(aq), undissociated | −413.26 ± 0.20; 119.36 ± 0.60 | same | CODATA |
| species.HCO3-.dHf_298_aq, S_298_aq | HCO3-(aq) | −689.93 ± 2.0; 98.4 ± 0.5 | same | CODATA |
| species.CO3^2-.dHf_298_aq, S_298_aq | CO3^2-(aq) | −675.23 ± 0.25; −50.0 ± 1.0 | same | CODATA |
| species.H2PO4-.dHf_298_aq, S_298_aq | H2PO4-(aq) | −1302.6 ± 1.5; 92.5 ± 1.5 | same | CODATA |
| species.HPO4^2-.dHf_298_aq, S_298_aq | HPO4^2-(aq) | −1299.0 ± 1.5; −33.5 ± 1.5 | same | CODATA |
| species.H+, OH-, Cl-, H2O (exist) | dHf_298, S_298 | | | CODATA |
| species.Glc.dGf_prime_298_aq, dHf_prime_298_aq | glucose, pH 7, pMg 3, I = 0.25 M, 298.15 K | −426.70; −1267.11 | kJ mol-1 | IUBMB-IUPAC 1994 (Alberty), Table III |
| species.Glc6P.dGf_prime_298_aq, dHf_prime_298_aq | glucose 6-phosphate, same conditions | −1318.99; −2279.09 | kJ mol-1 | same |
| species.ATP, ADP, Pi, H2O dGf_prime/dHf_prime (exist) | same conditions | | kJ mol-1 | same (Chapter 5) |
| species.NaCl.activity_osmotic_hamer_wu, H2O.debye_huckel_A_phi_fernandez (exist) | activity coefficients for Ksp with γ± | | | Chapter 7 |

**Derivations checked:**
- Kw from CODATA (H2O(l) → H+ + OH-): dH_r° = 55.815 kJ/mol, dS_r° = −80.850 J K-1 mol-1, dG_r° =
  79.920 kJ/mol, Kw = 9.967 × 10^-15, pKw = 14.0015. IAPWS formula at 298.15 K and 1 bar (water density
  0.997047 g cm-3 from species.H2O.liquid_states_1bar): pKw = 13.9944, Kw = 1.013 × 10^-14; the table
  gives 13.99. All six IAPWS check values are reproduced to the printed digits (13.9066723 against
  13.906672, …, 35.0815574 against 35.081557). Neutral pH = pKw/2: 7.475 (0 °C), 6.995 (25 °C), 6.630
  (50 °C), 6.125 (100 °C). A constant-dH van 't Hoff from the CODATA value gives 14.896 at 0 °C and
  12.036 at 100 °C against IAPWS 14.95 and 12.25 (dH_r of ionization falls with T; dCp_r matters).
- Ksp of AgCl (CODATA only): dH_r° = 65.720 kJ/mol, dS_r° = 33.800 J K-1 mol-1, dG_r° = 55.643 kJ/mol,
  Ksp = 1.786 × 10^-10 (pKsp 9.748); solubility in pure water √Ksp = 1.336 × 10^-5 mol/kg. Writers who
  show the effect of activity coefficients can use the Chapter 7 Debye–Hückel A (0.5098) with a
  background electrolyte; at the saturation ionic strength itself γ± ≈ 0.996.
- Acid constants from CODATA formation data against Goldberg et al.: pKa1(CO2(aq)) 6.3533 (dG_r°
  36.265 kJ/mol) against 6.351; pKa2(HCO3-) 10.3268 (58.945) against 10.329; pKa2(H2PO4-) 7.2121
  (41.167) against 7.198. Goldberg's dG_r = RT ln 10 · pK reproduces every stored dG_r within 0.004
  kJ/mol (reaction 3 of phosphate: 70.494 against 70.49, rounding of pK 12.35).
- Ka values: acetic acid 1.754 × 10^-5; NH4+ 5.689 × 10^-10; carbonate 4.457 × 10^-7 and 4.688 ×
  10^-11; phosphate 7.112 × 10^-3, 6.339 × 10^-8, 4.467 × 10^-13. Acetic acid pK with dH_r and dCp_r:
  4.7787 (273.15 K), 4.7645 (310.15 K), 4.7850 (323.15 K), a shallow minimum near room temperature.
- Biochemical standard state (IUBMB Table III, all at pH 7, pMg 3, I = 0.25 M, 298.15 K):
  ATP + H2O → ADP + Pi: dG'° = −32.49 kJ/mol, dH'° = −30.88 kJ/mol, K' = 4.92 × 10^5.
  Glc + Pi → Glc6P + H2O: dG'° = +11.60 kJ/mol, K' = 9.285 × 10^-3.
  Coupled, ATP + Glc → ADP + Glc6P: dG'° = −20.89 kJ/mol (equal to the table's own Example 1),
  dH'° = −30.38 kJ/mol, dS'° = −31.83 J K-1 mol-1 (Example 1 gives the same), K' = 4.57 × 10^3.

## 8.4 Calculating equilibrium compositions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.NH3.janaf_gibbs_table (exists) | ammonia synthesis K at 600–800 K | see 8.2 | | JANAF H-083 |
| materials.haber_bosch.* (8.2) | conditions for the ammonia example | 350–500 °C, 150–300 bar | | Royal Society 2020 |
| species.CH4.janaf_gibbs_table | CH4(g), 298.15, 300, 400–1500 K | 14 rows | K, kJ mol-1, 1 | JANAF C-067 |
| species.CO.janaf_gibbs_table | CO(g), same | 14 rows | K, kJ mol-1, 1 | JANAF C-093 |
| species.CO2.janaf_gibbs_table | CO2(g), same | 14 rows | K, kJ mol-1, 1 | JANAF C-095 |
| species.H2O.janaf_gibbs_table_gas_high | H2O(g), 1000–1500 K (continues the Chapter 5 table) | 6 rows | K, kJ mol-1, 1 | JANAF H-064 |
| species.H2O.janaf_gibbs_table_gas (exists) | H2O(g), 298.15–1000 K | 9 rows | | JANAF H-064 |

**Derivations checked** (simultaneous equilibria: steam reforming CH4 + H2O ⇌ CO + 3 H2 and water–gas
shift CO + H2O ⇌ CO2 + H2):

| T/K | dG_r(SR)/kJ mol-1 | K(SR) | dG_r(WGS)/kJ mol-1 | K(WGS) |
| --- | --- | --- | --- | --- |
| 298.15 | 142.187 | 1.230 × 10^-25 | −28.644 | 1.043 × 10^5 |
| 600 | 72.408 | 4.971 × 10^-7 | −16.689 | 28.37 |
| 800 | 23.114 | 0.03096 | −9.593 | 4.230 |
| 900 | −1.949 | 1.298 | −6.249 | 2.305 |
| 1000 | −27.177 | 26.28 | −3.021 | 1.438 |
| 1100 | −52.514 | 311.6 | 0.107 | 0.9884 |
| 1200 | −77.918 | 2464 | 3.146 | 0.7296 |
| 1500 | −154.282 | 2.358 × 10^5 | 11.828 | 0.3874 |

K(SR) passes 1 near 890 K, K(WGS) near 1100 K: reforming wants high T, the shift low T, which is why
industry runs them in separate reactors. The 1000 K row of janaf_gibbs_table_gas_high equals the last
row of the Chapter 5 table (overlap check). K(SR) is in bar², referred to p° = 1 bar.

## Missing or uncertain

- **Measured HI equilibrium constant** (Bodenstein; Taylor and Crist, J. Am. Chem. Soc. 63, 1377
  (1941)): paywalled, not stored. JANAF gives K = 56.81 at 700 K.
- **Measured ammonia equilibrium yields at high pressure** (Larson and Dodge 1923, Larson 1924): not
  searched in open form; not stored. 8.4 can compute ideal-gas yields from K; a nonideal correction
  would need fugacity data.
- **NBS tables (Wagman et al. 1982):** the open PDF (srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf, 407 pages) has
  no text layer, so the dfG° of CH3COOH(aq) and CH3COO-(aq) was not read. The acetic acid pK comes from
  Goldberg et al. instead (measured, critically evaluated), and every Ka or Ksp computed from formation
  data uses CODATA (AgCl, carbonate, phosphate, Kw). If a writer wants a "dfG° table" for aqueous
  species, it must be derived from CODATA dHf and S (with the element entropies; for ions the
  convention S(H+) = 0 and dfG(H+) = 0) or read from the NBS page images.
- **Measured Ksp or solubility of AgCl:** not stored; the value is derived from CODATA. No sparingly
  soluble salt with a large activity correction (CaSO4, CaF2) is stored: CODATA lacks the solids.
- **Blood pH (7.35–7.45) and plasma bicarbonate:** the open NCBI source refused automated access; not
  stored. The opener's "pH of blood" needs a source if a number is printed.
- **Haber–Bosch conditions** come from a Royal Society policy briefing (CC BY, expert-reviewed), not a
  journal paper. The open review by Smith et al. (Energy Environ. Sci. 13, 331 (2020)) refused
  automated access (HTTP 403). "Around half of the world's population" is a rounded statement resting
  on Smil (2000); stored as 0.5 with that note.
- **IAPWS Table 3** gives two decimals only (13.99 at 25 °C); use the formula for more digits. The
  2024 release supersedes R11-07(2019) (not consulted).
- **Carbonate pK values** from Goldberg et al. and the CODATA ions both rest on Berg and Vanderzee
  (1978), so their agreement (6.351 against 6.353) is a consistency check, not an independent one.
- **HI JANAF versus CODATA:** dHf(HI) differs by 0.14 kJ/mol, enough to change K(298.15 K) from 616 to
  690; keep to one source in any one table.

## New keys (for the merge)

New species keys (each with `_name`): HI, Ag+, AgCl, HCO3-, CO3^2-, H2PO4-, HPO4^2-, H3PO4, Glc,
Glc6P. New materials key: haber_bosch (operating_temperature, operating_pressure,
world_ammonia_production, population_fed_share).

Properties added:
- species.HI.dHf_298_g, S_298_g, janaf_gibbs_table
- species.Ag+.dHf_298_aq, S_298_aq; species.AgCl.dHf_298_s, S_298_s
- species.HCO3-.dHf_298_aq, S_298_aq; species.CO3^2-.dHf_298_aq, S_298_aq
- species.H2PO4-.dHf_298_aq, S_298_aq; species.HPO4^2-.dHf_298_aq, S_298_aq
- species.H3PO4.ionization_goldberg
- species.Glc.dGf_prime_298_aq, dHf_prime_298_aq; species.Glc6P.dGf_prime_298_aq, dHf_prime_298_aq
- species.NO2.dGf_298_g, janaf_gibbs_table; species.N2O4.dGf_298_g, janaf_gibbs_table
- species.I2.janaf_gibbs_table_gas
- species.CH4.janaf_gibbs_table; species.CO.janaf_gibbs_table
- species.CO2.janaf_gibbs_table, dHf_298_aq, S_298_aq, ionization_goldberg
- species.H2O.janaf_gibbs_table_gas_high, pKw_iapws_table, pKw_formula_iapws
- species.NH3.ionization_goldberg
- species.C2H4O2.ionization_goldberg

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-12): 27 top-level
items added (the 10 species keys and the materials key whole, 16 properties of existing species), no
conflicts.
