# Writer note: Section 3.3 Calorimetry and the temperature dependence of reaction enthalpies

Writer, sprint wave 2, 2026-11-12. Sandbox `sandboxes/s33`.

## Files

- `src/ch03_03.tex` (section), `src/ch03_03_exercises.tex` (5 exercises, 3 problems),
  `src/ch03_03_solutions.tex` (full solutions).
- `compute/ch03/ch03_03.py` writes `compute/out/ch03_03.tex` (all `\val{s33-...}` values),
  `figures/ch03_03_dsc.{pdf,svg,csv}`.
- `figures/src/ch03_03_bomb.tex` (TikZ, with `_svg.tex` twin), adapted unchanged in drawing from
  the book-level build test `design_samples/book_test/figures/src/bomb_calorimeter.tex`; the alt
  text and long description are also taken over from that test. It is a schematic, so it needs the
  human editor's review (`spec/figures_and_accessibility.md` §4). I rendered it and found no
  overlaps or crossing leader lines.

## Length

3,094 words by `tools/prose_stats.py` against the target 3,200 (4 pages × 800), 3% below, inside
the band. The scope is covered: bomb and constant-pressure calorimetry with calibration,
differential scanning calorimetry, Kirchhoff's law with its Math note, the phase-change limit. I
stopped rather than add a fourth worked case. Prose stats: median sentence 23 words, 10 short
sentences (3.2 per 1k), 1 short paragraph opener (inside the ammonia example's Answer, "At 298.15 K
the reaction enthalpy is ..."), colons 0.6 per 1k, no short pairs.

## Boxes and figures

Four boxes: Worked example (bomb calibration and ethanol), Common misconception (bomb heat taken
as Delta_c H), Quick example (neutralization in a foam cup), Worked example (ammonia at 700 K). No In
practice box: the four-box limit was reached, and the candidate application (the IUPAC
six-laboratory DSC comparison) fits naturally as two sentences in the DSC text. Two figures: the bomb
schematic and the computed DSC thermogram. One full-width table (`table*`, as in Section 1.4):
the Shomate coefficients of H2 and NH3 and the signed sums Delta c_k below and above 500 K.

## Constructed examples (packet §5, trap 2)

The bomb readings (benzoic acid 0.8500 g, Delta T 2.203 K; ethanol 0.7000 g, 2.034 K; glucose; the
tristearin problem), the electrical calibration and the neutralization in the foam cup are
constructed: the script computes each temperature rise from registry data and a chosen
calorimeter heat capacity of 10.20 kJ/K, rounds it as a thermometer would read it, and the text
works back from the rounded readings. The ethanol example says so in the problem statement
("The readings are constructed for this example from tabulated data"). The DSC curve is computed
from a two-state model, and the caption says so.

## Registry flags (work/ch03/flags_registry.json) and what I did

- **N1 (should-fix, KCl dissolution, CODATA ions with a JANAF solid).** My first draft used KCl
  dissolution for the constant-pressure Quick example. I replaced it with the neutralization
  H+(aq) + OH-(aq) -> H2O(l), which uses CODATA values only (-55.815 kJ/mol at infinite
  dilution). The text calls the result "close to the value at infinite dilution" and does not
  claim more. No KCl number appears in the section.
- **N3 (sign of the SRM 39j key).** The script treats 26,434 J/g as energy released (positive) and
  writes Delta_c U with an explicit minus sign; the text says "releases".
- **N2, N6 (methane from JANAF, glucose -2805.0).** Exercise E2 prints the methane combustion
  enthalpy derived from formation enthalpies (-890.3 kJ/mol) and the Your turn uses the registry
  glucose value (-2805); neither is compared with a second source, so no inconsistency is printed.
- **N7 (lysozyme 110 kcal/mol and 2.2 kcal/(mol K) are model inputs, not a fit).** These are the
  paper's "typical" parameters for the standard two-state model, which is exactly the model my
  figure uses; the paper's fitted 107 and 2.27 belong to its weighted model. I kept 110 and 2.2
  and changed the text and caption to call them representative values; only the midpoint (62 °C)
  is called measured.
- N4, N5 do not touch this section.

## Registry values

No value added. Used: SRM 39j energy, C2H5OH, C6H12O6 and C57H110O6 combustion enthalpies and
molar masses, H2O(l) Cp, H+(aq), OH-(aq), H2O(l) and H2O(g) formation enthalpies, CH4 and CO2
formation enthalpies, NH3 formation enthalpy, Shomate fits of N2, H2, O2, NH3, JANAF tables of
NH3 and H2O(g), water saturation enthalpies, lysozyme Tm, dH_unfold, dCp_unfold and the IUPAC
interlaboratory values (ranges parsed from the entries' uncertainty field, with asserts),
standards.cal_th and T_celsius_zero. The bomb oxygen pressure (30 bar) comes from the SRM 39j
entry's conditions ("3.0 MPa"), checked by an assert. The values 298.15 K, 1000 K (the Shomate
scale) and the chosen inputs (masses, amounts, 700 K, 10 K, scan rate 1 K per minute, 1 mW) are set
once in the script.

## Kirchhoff ranges (packet §5, trap 1)

The integral to 700 K is split at 500 K, where the nitrogen fit changes; H2 (298–1000 K) and NH3
(298–1400 K) each use one set. The fits for H2 and NH3 start at 298 K, 0.15 K below 298.15 K. The
script reproduces the registry agent's table (-105.32 kJ/mol at 700 K, -109.70 with a constant
reaction heat capacity, tabulated -105.24) and checks that the printed five terms of each piece add
up to the printed piece.

## Notation to propose (notation.md §9)

- Delta_c H°, Delta_c U (combustion), `\Delta_\mathrm{c}H^\circ`, `\Delta_\mathrm{c}U`.
- Delta nu_g = sum of nu_B over gaseous species, a pure number, `\Delta\nu_\mathrm{g}`.
- Delta_r C_p° = sum nu_B C_p,m°(B), the reaction heat capacity.
- Delta c_k = sum nu_B c_k(B), coefficients of Delta_r C_p° in the polynomial of Eq. 2.x.
- C_cal, calorimeter heat capacity (upright subscript; the bare C of 2.3 collides with the third
  virial coefficient). Term chosen: "calorimeter heat capacity" (not "calorimeter constant").
- Delta_unf H, Delta_unf C_p, enthalpy and heat-capacity change of protein unfolding. The midpoint
  temperature is written in words only (no T_m).
- "Excess heat capacity" in words (italic at first use, not a `\term`).

## Unsure about / for the editor

- The sentence "because the reaction is slow at room temperature" (why converters run hot) and the
  paragraph on the weak contacts in a folded protein are qualitative and carry no registry source.
- The bomb drift-correction paragraph is stated in general terms (no specific method named).
- Exercise E4 ("Math skill") is symbolic; the label seemed to help there.
- Cross-references to Sections 3.1 and 3.2 are by `\ref` only; the relation
  Delta_c H = Delta_c U + Delta nu_g RT and Delta_r H° = 2 Delta_f H°(NH3) are written so that an
  equation reference can be added at merge.
- Thousands separators: five-digit numbers (26,434; 35,750) are set in text mode with commas,
  outside `\SI`; four-digit ones stay in `\SI` without a separator, as siunitx sets them.

## Builds (2026-11-12, final sources)

- `build_figures.ps1`: all figures built; `ch03_03_bomb` PDF + SVG with 11 text elements; DSC
  plot rendered and inspected (labels moved twice to clear the curve and the baseline arrow).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch3.S3 has 4 box titles.
- axe (`tools/axe/audit_all.js`, FILTER for Ch3.S3, Ch3, Ch3.Sx*, Chx*, idx): 9 pages, 36 runs,
  0 violations, no overflow at 320 px. Two earlier runs found overflow (two numbered equations,
  an align line in the ammonia example, long inline expressions in the solutions, an inline
  chemical equation in the exercises) and one scrollable-region-focusable; fixed by setting the
  two equations as two-line `align`, splitting the example's align, and splitting inline math at
  relation, operator and reaction-arrow signs (`$A$ ${}\rightarrow B$`). `axe.min.js` removed.

## Changes made for the print layout

- Table 3.1 is a `table*`; its source sits at the start of the Kirchhoff subsection so it floats
  to the top of the page where it is cited (first placement floated it past the chapter end).
- Two sentences began with "Equation 3.x"; reworded (formatting.md §6).
