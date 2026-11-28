# Writer note: Section 1.4 The van der Waals equation and the critical point

Writer, sprint wave 1, 2026-11-11. Sandbox `sandboxes/s14`.

## Files

- `src/ch01_04.tex` (section), `src/ch01_04_exercises.tex` (5 exercises, 3 problems),
  `src/ch01_04_solutions.tex`
- `compute/ch01/ch01_04.py` (every number; writes `compute/out/ch01_04.tex`, both figures, both CSVs)
- `figures/ch01_04_isotherms.{pdf,svg,csv}`, `figures/ch01_04_corresponding.{pdf,svg,csv}`
- `registry/data.json`: one new entry per species for N2, Ar, CH4, CO2 (below)

## Length and boxes

prose_stats: 2,655 words, median sentence 20 words, 0 short openers, 0.4 colons per 1,000
words, no short pairs. Within the 2,560–3,840 target, near its lower end; the outline scope is covered, so I
stopped there. Two figures, one table, four boxes (Quick example, Derivation, Common
misconception, Worked example), two Math notes (maxima and inflection points; solving a cubic
numerically). No Look back: the registry has no checked history source for Andrews or van der
Waals, and the packet allowed choosing four of the six items.

## Registry values added (`registry/data.json`)

`species.{N2,Ar,CH4,CO2}.isotherms_Tr_1.2_2.0`: p, ρ and phase at T = 1.2 Tc and 2.0 Tc (Tc from
the registry, T rounded to 4 decimals for the query), p = 0.5 pc to 6.0 pc in steps of 0.5 pc,
12 points per isotherm. Source: NIST Chemistry WebBook SRD 69, Thermophysical Properties of Fluid
Systems, isothermal properties, 8 digits; the exact query URLs and the equation of state (Span
et al. 2000; Tegeler et al. 1999; Setzmann and Wagner 1991; Span and Wagner 1996) are in each
entry's `source`. Retrieved 2026-11-11. Where the phase label changes (vapor to supercritical at
p = pc) the WebBook prints the same row two or three times; I kept the first. These feed the
corresponding-states figure (Figure 1.2 of the section) and problem P3; the packet asked for this
figure from measured data, and no registry data at equal reduced temperature existed.

No other value was added. The van der Waals constants are derived in the script from the
registry's Tc and pc (the registry's `derive` note), not stored.

## Things I was unsure about

1. **"Measured" for WebBook values.** Critical constants, vapor pressures and the
   corresponding-states data come from reference equations of state fitted to measurements.
   The text calls them measured; Figure 2's caption and long description say "reference
   equations of state fitted to measured data", because the packet asks the caption to say how
   the figure was made.
2. **Measured Boyle temperatures** (N2 328 K, Ar 408 K) are computed here with the registry's
   `derive` method (straight line of (Z − 1)/ρ against ρ, then linear interpolation of B(T)).
   Section 1.3 computes the same quantity; if its script uses another interpolation, the two
   sections could print slightly different numbers. The text refers to "the Boyle temperature
   obtained from measured data (Section 1.3)", so the orchestrator should check that the two
   agree after merging.
3. **Worked example agreement.** For CO2 at 320 K and 100 bar the van der Waals molar volume
   (0.0998 L/mol) is within 2% of the measured one (0.0982 L/mol), better than the equation
   usually does near the critical point (its Zc is off by 36% for CO2). I state the agreement
   without hedging and put the equation's weaknesses in the critical-volume paragraph and in
   P2 (liquid root 67% too large). An editor may want a clause saying the close agreement here
   is partly fortunate; I left it out because I could not support "fortunate" with a number.
4. **Equal-area sentence.** One sentence, no derivation, worded so that it does not claim the
   van der Waals flat line matches the measured vapor pressure (at 270 K it does not). It
   carries the section's one forward pointer (Section 6.1). "Supercritical fluid" is named once
   in the misconception box without a pointer.
5. **Colon count and short openers** are from `tools/prose_stats.py`; see the numbers above.
6. **Figure 1 uses a legend** for the three isotherms, because at large volume the curves run
   too close together for direct labels; the critical point, minimum and maximum are labeled
   directly.
7. **Display widths at 320 px.** The first audit found six displays and one inline unit
   expression wider than 320 px; I split them into aligned lines (the critical-constant
   equation and the cubic are now numbered `align` with `\nonumber` on the first lines). The
   table spans both columns in print (`table*`), because it was 25 pt too wide for one column.
8. **Table header Zc** is written `\textit{Z}\textsubscript{c}` instead of math: axe flagged a
   math-only `<th>` as an empty table header.
9. **Problem P2** uses the vapor pressure rounded as printed (17.9 bar), so the student's cubic
   and the printed roots agree.

## Builds

- `build_figures.ps1`: runs; both figures rendered and inspected (labels moved twice to avoid
  overlaps).
- `build_print.ps1`: no errors, no overfull boxes; veraPDF
  `PASS ...\sandboxes\s14\book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch1.S4 has 4 box titles.
- axe-core 4.14 with `tools/axe/audit_all.js`, FILTER `/^Ch1\./` (7 pages, 28 runs at 320 and
  1000 px, details closed and open): 0 violations, no overflow at 320 px (after the fixes above;
  the first run had 4 empty-table-header hits and 320 px overflow on Ch1.S4).

## Nothing in the packet or the rules I could not follow, except

- No Look back (see above).
- The packet suggests "a table of measured critical constants beside the van der Waals
  predictions". Because a and b are fitted to Tc and pc, the only independent prediction is Vc
  (equivalently Zc); the table lists measured Tc, pc, Vc, Zc and the derived a, b, and the text
  compares 3b with Vc and 3/8 with Zc.
