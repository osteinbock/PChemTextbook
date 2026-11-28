# Editor log: Section 5.3 How Gibbs energy depends on temperature and pressure

Editor agent, 2026-11-12. Sandbox `sandboxes/s53/`. Files changed: `src/ch05_03.tex`,
`src/ch05_03_exercises.tex`, `src/ch05_03_solutions.tex`, `compute/ch05/ch05_03.py` (and its
outputs `compute/out/ch05_03.tex`, `figures/ch05_03_pressure.{pdf,svg,csv}`). No other file edited.

## Points raised by two or more checkers, fixed at the root

- **"One more bar" for nitrogen** (science S1, numbers N1, style S1): the nitrogen, water and copper
  values are now stated as slopes at 1 bar ("rises at 2.48 kJ mol⁻¹ per bar, a rate that holds only
  for a rise small compared with 1 bar, because the slope of a gas falls as its pressure grows").
  The doubling paragraph (RT ln 2 = 1.72 kJ mol⁻¹) no longer contradicts it. The related offset
  pressure for nitrogen (N2) is now computed from the logarithm, not the slope.
- **Diamond uncertainty** (science S2, S4; numbers N6; style S2): the solution now says the pressure,
  1.54 GPa before rounding, is uncertain by about 0.042 GPa, a few units in its third digit, so the
  second digit is secure and 1.5 GPa states what the data support (new keys `s53-di-p-GPa3`,
  `s53-p1-dpq-GPa`, both from printed values). The text no longer says the formation enthalpy "is
  known to only two" figures but that "the table we draw on gives" it to two, matching the registry
  note (USGS prints 1.9; its NBS source has more digits).
- **Sign of the compressibility correction in E6** (science S3, numbers N5, pedagogy P5): the
  solution now says compressibility lowers the Gibbs energy gained by about 2%, so the water must be
  compressed about 2% further.
- **Product rule before its Math note** (pedagogy P2): the misconception box now names the product
  rule with its formula at its first use and writes out T(∂S_m/∂T)_p = C_p,m; the later Math note
  refers back to the box instead of stating the rule a second time (voice §6.5).
- **Quadrature combination** (pedagogy P4): taught in one sentence in the problem statement
  ("Independent uncertainties combine as the square root of the sum of their squares").
- **Degree sign in the figure** (build B1, style S21): the y label writes the standard mark as the
  Unicode ° in Arial (as compute/ch03/ch03_02.py does), on two lines, "Rise in molar Gibbs energy,"
  then "(G_m − G_m°)/(kJ mol⁻¹)". Checked: the SVG has only Arial text and one U+00B0, no U+00B1 and
  no cmsy10; the PDF text has U+00B0, fonts ArialMT and Arial-ItalicMT only. Rendered and inspected.
- No `\ref` to an exercise or problem anywhere in the section's files (the problem's (c) refers to
  "the Worked example" in words).

## One row per flag

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | 2.48 kJ/mol is the slope at 1 bar, not the rise for a full bar (which doubles p) | Slopes stated as rates per bar with the small-rise condition |
| science S2 | accept | ±0.042 GPa is a few units in the third digit, not the second | Solution (c) rewritten with 1.54 GPa and 0.042 GPa through new keys |
| science S3 | accept | Compressibility raises the required pressure | E6 solution: "must be compressed about 2% further" |
| science S4 | accept | Registry: USGS prints 1.9; the source has more digits, so "known to only two" is false | "the table we draw on gives the formation enthalpy of diamond to only two" |
| science S5 | accept | Temperature dependence is no argument for H over S | Sentence now: the exact result needs Δ_rS at every temperature; Δ_rH is often the more convenient handle |
| science S6 | accept | "Never" is false at p near p° | "need the term RT ln(p/p°) whenever the pressure differs appreciably from p°" |
| science S7 | accept | Water vapor at 298.15 K and 1 bar is a hypothetical state | "Water vapor in its standard state at 298.15 K, the hypothetical ideal gas at 1 bar (Section 3.1)" |
| science S8 | accept | 4.5% is the volume decrease, not the density increase | "occupies 4.5% less volume at the end" |
| numbers N1 | accept | Same as science S1 | See science S1 |
| numbers N2 | accept | Linear S/V_m gives 0.077 bar; the ideal-gas log gives 0.080 bar | `s53-offset-n2` = p°·expm1(S_m/RT), printed to one figure, "about 0.08 bar" |
| numbers N3 | accept | S_m printed in J/mol | "falls at exactly the rate S_m = 188.8 J K⁻¹ mol⁻¹" |
| numbers N4 | accept | Ratio must follow from the printed 13.1 and 0.360 | `s53-q-ratio` from printed values: 36 |
| numbers N5 | accept | Same as science S3 | See science S3 |
| numbers N6 | accept | Same as science S2 | See science S2 |
| numbers N7 | reject | The exercise asks for an estimate and the solution uses the stated linear slope; 205.2 × 10 K = 2.05 kJ/mol follows from the printed inputs | None |
| numbers N8 | accept | 1.805 × (1 − 0.023) = 1.763, not the printed 1.764 | Factor printed to three figures (2.26%); `s53-e2-G1` computed from the printed factor and G0 |
| style S1 | accept | Same as science S1 | See science S1 |
| style S2 | accept | Same as science S2 | See science S2 |
| style S3 | accept | "As for" means "regarding" | "As with the enthalpy" |
| style S4 | accept | Flow from high to low pressure follows from the rising slope, not the unbounded fall | Two sentences: "Because G_m rises with pressure at every pressure, …"; "Since the fall has no limit as p→0, …" |
| style S5 | accept | The paragraph said the same thing twice | Opens with the "not … but rather" sentence; the duplicate opener deleted |
| style S6 | accept | "Times less" is imprecise; the "because" gave a unit conversion as the reason | "…, since a cubic centimeter times a bar is 0.1 J. The gas gains about 36 times as much." |
| style S7 | accept | Short punch sentence after a display | "This is no new estimate." deleted; the point moved to the end: "With a constant enthalpy the equation hence adds nothing new, as it must, …" |
| style S8 | accept | It is the estimate that misses | "The constant-enthalpy estimate misses …, the constant-heat-capacity estimate by …" (Worked example) |
| style S9 | accept | Same wording in P2's solution | Same change in the solution |
| style S10 | accept | Garden-path sentence | Split: "Converters nonetheless run hot, because … They also run at high pressure, …" |
| style S11 | accept | Two ideas in the closing paragraph | New paragraph at "The size of the correction decides …" |
| style S12 | accept | Short sentence with an unclear "its" | Merged: "Pressure and temperature are the natural variables of G, and the total differential …" |
| style S13 | accept | "We" rate below the fingerprint target | Three gerund steps take "we" (term-by-term comparison, differentiating the ideal-gas result, applying Eq. cond to both solids) |
| style S14 | accept | 38-word sentence with three clauses | Split after (Section 1.3); second sentence opens "For real gases, Section 5.4 corrects …" (a sentence may not start with a cross-reference) |
| style S15 | accept | Same as science S6 | See science S6 |
| style S16 | accept | "From its values" called Δ_rH° a value of Δ_rG° | "from 298.15 K, where Δ_rG° = … and Δ_rH° = …, to 1000 K" |
| style S17 | accept | Tangled double comparative | Merged with science S8: "the compressibility lowers ΔG_m by only half that fraction" |
| style S18 | accept | "Noticeably" without a number; no registry value for O2 at 150 bar | Cut to "At this pressure a real gas is no longer ideal" |
| style S19 | accept | One-sided comparison | Solution (c) now gives both Δ_rC_p° values, both corrections and both brackets (all existing keys) |
| style S20 | accept | Interrupting phrase needs commas | "which, divided by T², leaves" |
| style S21 | accept | Axis name did not match the plotted quantity | "Rise in molar Gibbs energy," (with build B1) |
| pedagogy P1 | accept | Three unshown steps to Eq. ghcp | Integrated line displayed (align*, four short lines) and one sentence on the regrouping −Δ_rC_p°T_1(1 − T_2/T_1) = +Δ_rC_p°(T_2 − T_1) |
| pedagogy P2 | accept | Product rule used in the box before the Math note states it | Rule and formula named in the box; Math note refers back; T × C_p,m/T written out |
| pedagogy P3 | accept | Same as science S5 | Core fix as science S5; the optional extra check sentence after Eq. ghcp not added (not needed to fix the error) |
| pedagogy P4 | accept | Quadrature never taught | One sentence in the problem statement; solution refers to it |
| pedagogy P5 | accept | Same as science S3 | See science S3 |
| pedagogy P6 | accept | Change of variable to 1/T not shown | "Because d(1/T)/dT = −1/T², dividing both sides of Eq. ghr by it shows …" |
| pedagogy P7 | accept | "Roughly as the square" had no number | Adds the bracket at 400 K and 700 K (new key `s53-k-br400` = 15.7 K; 196 K existing) |
| pedagogy P8 | accept | Common-denominator step not named | "and the fourth puts both terms over the common denominator T²" |
| pedagogy P9 | accept | Term-by-term comparison needs its reason | "Because dp and dT can be chosen independently, the two expressions must agree term by term" |
| pedagogy P10 | accept | Same as science S6 | See science S6 |
| pedagogy P11 | accept | Same as style S4 | See style S4 |
| pedagogy P12 | accept | "Small" is ambiguous (the correction removes nearly all the error) | P2 (c) now asks why the correction is smaller than the ammonia synthesis's although the range is wider; solution answers with both Δ_rC_p° values and brackets |
| pedagogy P13 | defer | Adding a problem (calcium carbonate with Kirchhoff, a geological solid–solid pressure problem, or copper against nitrogen at 1000 bar) is new content, not a minimal fix, and the CaCO3 version may need heat-capacity data the registry may lack | None; question for the editor-in-chief |
| build B1 | accept | \circ from cmsy10 reaches the SVG and PDF text as U+00B1 | Unicode ° in Arial; SVG and PDF checked |
| build B2 | accept | CSV headers become HTML table headers; hyphen for minus, quantity not named | "Ideal gas, (Gm − Gm°)/(kJ mol−1)", "Liquid water, (Gm − Gm°)/(kJ mol−1)" with U+2212 |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 8 | 0 | 0 |
| numbers | 7 | 1 | 0 |
| style | 21 | 0 | 0 |
| pedagogy | 12 | 0 | 1 |
| build | 2 | 0 | 0 |

## Deferred question for the editor-in-chief

1. **Exercise coverage (pedagogy P13).** No exercise has the student apply (∂ΔG/∂p)_T = ΔV to a
   solid reaction, none carries Δ_rG° to a sign change with Kirchhoff's law, and none has a
   geological context, although the packet asked to keep calcium carbonate for a problem extending
   Section 5.1's constant-ΔH estimate. Add one problem (which: calcium carbonate at kiln
   temperatures, or a solid–solid reaction under pressure in a geological setting), or leave the
   set of six exercises and two problems as it is?

## After editing

Compute script rerun; prose_stats 2,792 words (target 3,200, range 2,560–3,840), median sentence
22, 1 short paragraph opener (the Worked example's Answer step), 0.4 colons per 1,000 words, no
short pairs.

Builds from the sandbox, each waited for: `build_figures.ps1` (all figures; MiKTeX update notices
only); `build_print.ps1`: veraPDF "PASS …\sandboxes\s53\book_print.pdf ua2", no undefined
references; the new display and the edited pages were rendered and inspected (section on printed
pp. 54–57). `build_html.ps1`: done; the HTML data table shows the new CSV headers and the page's
SVG has no ± glyph. axe-core 4.14 (`tools/axe/audit_all.js`, FILTER
`/^(Ch5\.S3|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab, closed afterward): 11 pages,
44 runs (320 px and 1000 px, details closed and open), 0 violations, no horizontal overflow at
320 px. `axe.min.js` removed from `html/` afterward.
