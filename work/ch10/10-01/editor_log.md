# Editor log: Section 10.1 Measuring how fast a reaction runs

Editor, 2026-11-13. Prompt `work/prompts/editor_common_v4.md` plus the orchestrator's points to fix
at the root. Sandbox `sandboxes/s101`; `book/opchem-print.sty` (captions at 9 pt) copied over the
sandbox's before building.

## Root fix: nitrogen dioxide pairs into N2O4

At the figure mixture's concentrations the fast equilibrium 2 NO2 <=> N2O4 binds 43% of the NO2
at the end (K from the JANAF Gibbs energies of formation, as Example 8.1; 0.15 printed there).
Fixed at the root in two ways:

- **Figure 10.1 now plots [O2]**, which the pairing does not touch, so the curve, both tangents,
  the caption and the text are exact for the reaction as written. It also removes the caption's
  "the slope is the rate" problem: with nu(O2) = -1 the rate of reaction is minus the slope, and
  the text divides the NO and NO2 rates (0.464 mmol/L/s each) by their stoichiometric numbers.
- **The pressure paragraph includes the pairing**, computed in the script: the pressure falls from
  14.9 kPa toward 7.8 kPa (not 9.91 kPa), and the halfway reading comes at about 54% conversion,
  16 s after mixing, not at half conversion (13 s). It is now the example of why a property tracks
  the extent only when no other process changes it; the absorbance sentence says the same.
  p0 and the initial dp/dt (575 Pa/s) were right and stay.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | End pressure and halfway reading ignored the N2O4 equilibrium | Pressure paragraph rewritten with the pairing (7.8 kPa, 54%, 16 s, 43% paired), new keys s101-f-pend, -dimpct, -midpct, -midt; split into two paragraphs |
| S2 | accept | Plotted "[NO2]" was NO2 formed, not free NO2 | Figure 10.1, caption, long description, CSV, Math note and text now use [O2]; "appears" became "forms" |
| S3 | accept | Recovering k from rates computed with it is circular | Example says the table was computed from this k and that only measured rates would test the rate law |
| S4 | accept | C10.3(c) used initial rates, making the excess pointless | Answer now uses one isolated run: tangent slopes, ln v against ln[NO], slope 2; item wording "a single such run" |
| S5 | accept | Diluted exhaust NO is not browned by O2 | Hook is now NO from copper and dilute nitric acid browning at the mouth of the test tube |
| S6 | accept | Exhaust and city air carry the same O2 | "square of the nitric oxide concentration"; "concentrated exhaust" became "where nitric oxide is concentrated, as at the mouth of the test tube" |
| S7 | accept | Run 2 circle hidden under its square | Squares open (mfc none, larger), circles drawn on top; long description says run 2 shows a circle in a square |
| S8 | accept | Contact dot at t = 0 clipped | clip_on=False, zorder 5 |
| S9 | accept | Flash photolysis also followed by fluorescence (In practice box) | "its absorbance or fluorescence" |
| N1 | defer (orchestrator) | Registry wording and locator of berg_2024_pressure; the value is right; editors do not edit the registry | none; reported |
| N2 | defer (orchestrator) | Section number of the methane entry's locator (Sect. 3.1, not 2) | none; reported |
| N3 | accept | Shared value prints as Chapters 1, 7, 9 print it | s101-c1-xo2 = 0.2095; [O2] from the printed value (8.45 mmol/L, k[O2] = 62) |
| N4 | accept | 133 ppmv more precise than its two-figure inputs | P10.6(b) chain at two figures: 3.3e15, 3.3e21, 1.3e2 ppmv |
| N5 | accept | Two results on rounding boundaries | C10.3 uses [NO]0 = 0.400 mmol/L ([O2]0 = 10.0, k_obs = 73 either way); P10.4 k from run 3 (1.08e7, 1.79e-14) |
| N6 | reject | Table rates follow from the printed 2.0e-38 and N_A; the Example now says the table was computed from k | none |
| N7 | accept | Literals in the script | c1-pPa from standards.p_standard; iso-pct from ISO_FAC; long descriptions from YMAX, YL2, NO0 |
| N8 | accept | Units did not cancel without molecule | C10.2(c) factor in molecule^1/2 L^1/2 mol^-1/2 cm^-3/2, with the unit check |
| N9 | accept | Docstring contradicted the note on N5 | Docstring corrected |
| Y1 | accept | n for the overall order collides with the amount n | Words: "raised to the overall order minus one" |
| Y2 | accept | Same in the P10.3 (units) solution | alpha + beta, as in the Math note |
| Y3 | accept | Same as S6 | as S6 |
| Y4 | accept | Caption called the [NO2] slope the rate | Caption: "The rate of reaction is minus the slope of the tangent to the oxygen curve" |
| Y5 | accept | nu_J for a named species | Sentence rewritten with nu(O2) = -1 |
| Y6 | accept | "as written. Written for" | "For one mole of product" |
| Y7 | accept | A tangent does not "rise by" a rate | "has a slope of"; "the slope has fallen to" |
| Y8 | accept | "13 times less" | "smaller by a factor of about 13" |
| Y9 | accept | "the values we mixed" | "moved from their starting values" |
| Y10 | accept | Three clauses on two "and"s | Split; the pointer to 10.5 kept as the section's one forward pointer |
| Y11 | accept | Doubled "the product of" chain | Rewritten, math split at the relation sign |
| Y12 | accept | Lab narrative, "open set" | "No freely available set of measured initial rates exists" |
| Y13 | accept | "converted evaluated value"; "evaluated" not glossed | Gloss at first use ("published evaluations that recommend one rate constant for each atmospheric reaction"); the phrase left with the S3 rewrite |
| Y14 | accept | "both cases" had no antecedent | "works even then, because it needs to know only the concentrations of the reactants in excess" |
| Y15 | accept | Said twice in the In practice box | Merged into one statement; last sentence cut |
| Y16 | accept | "mix two effects" vague | "Rates measured late in a run are hard to interpret, because ..." |
| Y17 | accept | Median 21 | Y10, Y11, Y15 applied; median now 22 after the added scaffolding (G2, G3, G6, G8) |
| Y19 | reject | Title approved in outline 0.2; "Measuring" and "rate" are standard words (title principle) | none |
| G1 | accept | Same as Y1 | as Y1 |
| G2 | accept | ln x - ln y = ln(x/y) skipped | Divide the two rate laws first, then the power rule (two-line display) |
| G3 | accept | Exponent n - 1 asserted | Bookkeeping in words: factor once on the left, overall order on the right |
| G4 | accept | Units did not cancel | N_A in molecule mol^-1 in the display, P10.3(b) and C10.2(c); "molecule^2 and cm^6 cancel" |
| G5 | accept | No item on the tangent | New P10.2 (chords at 10/30 s and 18/22 s against the 20 s tangent; v and the NO rate) |
| G6 | accept | How the isolated order is found; why the unknown [A] does not matter | New paragraph after Eq. 10.4 |
| G7 | accept | Same as S4 | as S4 |
| G8 | accept | Powers of ten not shown | Line with 2.00e-3 mol/L and (10^-3)^2 x 10^-3 = 10^-9 before the fraction |
| G9 | accept | k "equals the rate" | "is numerically equal to the rate" |
| G10 | accept | Second forward pointer | ", as C10.1 shows" cut |
| G11 | accept | P10.7(b) had two right answers | (b) is now 2 N2O -> 2 N2 + O2 in a heated vessel, all gases colorless |
| G12 | accept | Tangents met in a V; hidden dot | Second tangent from 9 to 40 s; dot unclipped |
| G13 | accept (in part) | Unnamed steps | "with the constant factor RT/V"; "a pascal is a joule per cubic meter" (text and P10.5 solution); m3-to-cm3 clause not added |
| G14 | accept | x^a/x^b rule unnamed | Named in the units Math note |
| G15 | accept | Math note far from Eq. 10.1 | "Equation as written" paragraph moved after the initial-rate paragraph |
| G16 | accept | Same as Y7 | as Y7 |
| G17 | reject | The item asks which property to follow, not how to mix; conductivity is right at any speed | none |
| G18 | accept | Same as S7 | as S7 |
| B1 | accept | Same as S7 | as S7 |
| B2 | accept | Same as G12 | as G12 |
| B3 | accept | "umol" in CSV | µmol and true minus signs in both CSV headers |
| B4 | accept | Example display split across pages | `\\*` before the result line; the result stays with its line |
| B5 | defer (orchestrator) | Space before units in HTML math is a postprocess_html.py fix, outside the section's files | none |
| B6 | accept | Loose lines | Checked after the final build (see Builds) |

Counts: science 9 accepted; numbers 6 accepted, 1 rejected, 2 deferred; style 18 accepted,
1 rejected; pedagogy 17 accepted, 1 rejected; build 5 accepted, 1 deferred.

## Other changes from the orchestrator's list

- Practice items renumbered by the new P10.2: P10.3 units, P10.4 ozone, P10.5 pressure, P10.6
  flow tube, P10.7 methods.

## Builds

- `python -I compute/ch10/ch10_01.py` runs clean; `build_figures.ps1` done; both figures rendered
  and looked at (tangents apart, both contact dots visible, run 2 shows a circle in a square).
- Print, second build (13:44): `PASS ...\sandboxes\s101\book_print.pdf ua2`, no undefined
  references, no "Label(s) may have changed"; the only Overfull is the old 1.3 pt from Table 10.1.
  Section on pp. 172–176 (PDF 174–178), Practice and Challenges pp. 176–177, solutions
  pp. 206–207. The Example's k display no longer splits across pages. `column_gaps.py` on the
  section and solution pages: 0 columns with a gap over 10%.
- Loose lines fixed by rewording: the nu(O2) sentence, Your turn, P10.2, the P10.5 (pressure)
  solution, the In practice box ([CH4] in molecule cm^-3 moved into the display). Some loose
  lines remain in math-dense solutions (P10.3(b), P10.6(a)), from unbreakable unit chains.
- HTML (`build_html.ps1` copy with `--timeout=2400`): Status:conversion:1, no warnings for the
  section's files. axe (FILTER `/^(Ch10\.S1|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own
  tab): 17 pages, 68 runs, 0 violations, but Ch10.S1 overflowed 320 px from the k conversion
  display (widened by "molecule mol^-1"); the fraction was split into a times line and a divide
  line without the \quad indent (checked in the browser first: 315 px), and both editions were
  rebuilt.
- Final builds (15:19): print `PASS ...\sandboxes\s101\book_print.pdf ua2`, no undefined
  references, no "Label(s) may have changed", only the old 1.3 pt Overfull from Table 10.1;
  `column_gaps.py --pages 174-179`: 0 columns with a gap over 10%. HTML Status:conversion:1,
  "Conversion complete: No obvious problems", h1: 1 on every page. axe (same FILTER, own tab
  tab-135, closed afterward): 17 pages, 68 runs, 0 violations, no page wider than 320 px.
  `html/axe.min.js` removed.
- `prose_stats.py`: 3,219 words (target 3,200), median sentence 22, 0 short paragraph openers,
  0.3 colons per 1,000 words.
- Note for the orchestrator: a pipeline ending in `Select-Object -First N` after
  `build_html.ps1` stops the script after LaTeXML, so postprocess never runs; one HTML build was
  finished by hand for that reason (copy steps and `postprocess_html.py`).
