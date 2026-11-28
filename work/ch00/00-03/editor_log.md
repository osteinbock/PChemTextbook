# Editor log: Section 0.3 Estimates and approximations

Editor, 2026-11-13, sandbox `sandboxes/s03`. Prompt: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Files edited: `src/ch00_03.tex`, `src/ch00_03_practice.tex`,
`src/ch00_03_solutions.tex`, `compute/ch00/ch00_03.py` (and the figure and CSV it writes). Chapter opener
not edited (its "measured" for Franklin's guesses goes to the chapter editor). No registry entries added
(the body temperature already existed as `materials.human_body.temperature_normal`). No heading renamed.

## Fixed at the root

- **Fermi's product** (S1, P7, Y5): the paragraph now opens with the Trinity story, names the Fermi problem
  once, and says what is true: errors partly cancel, so the result is usually far closer to the truth than
  if every guess erred in the same direction.
- **C0.1(b)** (S2, N1): the shortfall is computed from the unrounded ratio, 1 − 0.030/0.03046 = 1.5%,
  "in agreement with" |x|/2; the clause blaming the terms beyond x²/2 is gone.
- **One line, two ranges** (S3, P1): the closing paragraph says that the same straight line serves to 1%
  up to 1.1 km for the pressure but only to a 2% drop, about 170 m (printed, `s03-c1-hlim`), for the
  altitude, because the error then sits on a quantity that starts from zero. The "factor of about 7"
  is gone (the two printed values show it).
- **The characteristic height from the printed molar mass** (N2): RT/(Mg) is computed from M = 28.96 g/mol
  and prints 8.44 km; every chain that a student follows (84 m per percent, 1.2% per 100 m, P0.5's x,
  C0.1's altitudes, 1.1 km, 170 m, the Quick example) now uses the printed 8.44 km, and so does the figure.
- **Printed results from printed inputs**: misconception height from the printed 0.02% (one figure,
  "about 2 m"; N3, P8), with the in-section clause "near the ground the pressure falls by about 1.2% for
  every 100 m (derived later in this section)" (P9); P0.3 energies to two figures, 4.2e13 and 8.8e13 J,
  ratio and factor from them (N4).
- **Sign of x** (P4): x = −Mgh/(RT) throughout, also in the Quick example (x = −0.190, 1 + x, e^x) and
  P0.5's solution.
- **MathML slashes** (B2): Mgh/(RT), [RT/(Mg)], p₀Mg/(RT) everywhere in the section, practice and
  solutions.
- **Taylor paragraph** (Y7, P3): split into three paragraphs (series and its factors; the three cases; how
  the first dropped term sets the error), "and the error grows quickly" cut; the series now shows the
  ⅙ f‴ Δx³ term, with one sentence on where ½ and ⅙ come from, and the sine's third derivative gives −θ³/6.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The product is not closer than a single factor | Fermi sentence rewritten (errors partly cancel; better than if all erred one way) |
| S2 | accept | 1.6% came from altitudes rounded to meters | `s03-c1-pct` from 0.030/0.03046 = 1.5%; "in agreement with |x|/2"; one clause on the rounded altitudes |
| S3 | accept | One line judged by two errors, not two lines | Closing paragraph rewritten; 170 m printed; factor dropped |
| S4 | accept | "Upper bound" contradicted by "area either way" | "As far as the oil goes, the estimate is an upper bound on the length of a molecule …; only the area, itself a guess, could err either way" |
| S5 | accept | Rates are equal; rate constants differ | Steady-state sentence states the rate constants |
| S6 | accept | Steady state still needs rate constants | Gas and solution "need none of these"; the reaction's treatment turns coupled rate equations into one algebraic rate law; "how readily the intermediate reacts away" replaces "the speed of one step" |
| S7 | reject | The packet asks for the plain general-chemistry picture of dilute solutions; an ion clause would be a qualification outside this section's scope | none |
| N1 | accept | Same as S2 | as S2 |
| N2 | accept | 8.43 km did not follow from the printed 28.96 g/mol | H from the printed M: 8.44 km; downstream keys follow (P0.5 x = 0.0592; C0.1 257/253 m) |
| N3 | accept | 1.5 m from unrounded inputs, two figures from one | `s03-ig-h` from printed 0.02% and 8.44 km, one figure: about 2 m |
| N4 | accept | Energies carried three figures from two-figure yields | 4.2e13 J, 8.8e13 J; ratio 0.48, factor 2.1 from them |
| N5 | accept | Estimate carried up to six figures | C0.2 chain to two figures: 51 J, 2.6e3 J/mol, 0.020 mol, 1.2e22, 1.1e-22, 1.3, about one |
| N6 | accept | Body temperature typed | Read from `materials.human_body.temperature_normal` (existing key) |
| N7 | accept | Thresholds and figure strings typed | `THRESH` defined once; `s03-onepct`, `s03-onehund`, `s03-twopct`, bisections, figure label, alt text and long description derive from it; the axis range from `YMIN`, `YMAX`; the typed "half a kilometer" sentence dropped |
| N8 | accept | Registry note asks for the EOS R | `species.N2.eos.R` used; prints 0.02% as before |
| N9 | reject | 2023 m² is the exact conversion of half an acre, now shown with it (P5), and P0.1 needs it to four figures; the film thickness is rounded to two figures | none |
| N10 | accept | Two units in one comparison | 985.50 hPa against 1013.25 hPa (new key `s03-p4-p0hPa`) |
| P1 | accept | Same as S3 | as S3 |
| P2 | accept | Log steps skipped | Divide by p₀, ln e^y = y, −ln a = ln(1/a), p₀/p = 1/(1 + x), rules cited to Section 0.2 |
| P3 | accept | −θ³/6 had no basis | Taylor series with the cubic term, the factors explained, the sine's third derivative; the sine's relative error θ²/6 explained as error on a value near θ |
| P4 | accept | x flipped sign | x = −Mgh/(RT) in the Quick example and P0.5's solution |
| P5 | accept | Conversions not shown | 1 mL = 1e-6 m³ and one acre = 4046.9 m² written in the Answer |
| P6 | accept | Same as S4 | as S4 |
| P7 | accept | Same as S1 | as S1 |
| P8 | accept | Same as N3 | as N3 |
| P9 | accept | Pressure gradient used before it is derived | In-section clause "falls by about 1.2% for every 100 m (derived later in this section)" |
| P10 | accept | The estimating skill was never practiced | C0.2 asks the student to choose and defend the breath volume, temperature and pressure; the solution gives the registry values as one defensible choice and says why other choices leave the answer of order one |
| P11 | accept | Your turn was a calculation with an unfamiliar quantity | Round inputs: 240 mL, about 1.0 g/mL, 18 g/mol (from the registry); answer 8.0e24 |
| P12 | accept | Rayleigh's year and number in both the example and the look back | Year dropped from the example; the look back keeps the full account |
| P13 | accept | Period step left implicit; "wide or narrow" contradictory | "as for a mass on a spring, and the period does not depend on how far the bob swings, as long as the swing stays small" |
| P14 | accept | Three figures asked without a reason | "Keep three significant figures only to check his arithmetic …; his result is good to about two"; the solution adds that both are 1.6 nm to two figures |
| Y1 | accept | Same as S5 | as S5 |
| Y2 | accept | "Shows which quantity matters" three times | Cut from the lead and from the end of the misconception; kept once, where the three cases are named |
| Y3 | accept | Passive procedure list | "We replace … state … carry … keep …; we judge …" |
| Y4 | accept | Two unrelated clauses | Split; "a spoonful of oil spread on a pond" |
| Y5 | accept | Fermi named twice | Paragraph opens with the story, defines the term once; "split into parts" |
| Y6 | accept | Half-contradiction | Fixed with P13; no number added there (the 1% angle follows in the limits paragraph) |
| Y7 | accept | Nine-sentence paragraph | Split into three; "and the error grows quickly" cut |
| Y8 | accept | Single digits as numerals | "four times", "about one" through the script's WORDS map; "factor of about 7" removed with S3 |
| Y9 | accept | Lead announced the section | Lead ends on the claim about the three habits |
| Y10 | accept | "an explosion equal to" | "a yield of …; a 2021 reassessment" |
| Y11 | reject | Fermi problems are a case of the order-of-magnitude estimates the subsection defines; moving the paragraph would separate the definition from its Worked example (low confidence flag) | none |
| Y12 | accept | Radians are a real misreading | "Notice that the angle must be in radians; in degrees the slope at zero is not 1." The "thus/hence" part is moot (sentence rewritten; the closing uses "hence" once more) |
| Y13 | accept | Caption's "which" unclear | "…; the straight line falls 1% below the exponential at 1.1 km." |
| Y14 | accept | Same as N10 | as N10 |
| B1 | accept | Label touched the curve | "exponential" moved to 2.6 km, 0.05 bar above the curve; rendered and checked |
| B2 | accept | MathML misparsed the slash | Parenthesized everywhere (see above) |
| B3 | accept | Markers missing from the CSV | Two columns added (standard atmosphere, marker); the 1.6 km row carries the square, a 1.14 km row the open circle |

Counts: science 6 accepted, 1 rejected; numbers 9 accepted, 1 rejected; pedagogy 14 accepted; style 13
accepted, 1 rejected; build 3 accepted. Deferred: none.

## Side effects to note

- `s03-ussa16-pct` now prints 0.4% (was 0.3%): with the printed 8.44 km the exponential at 1600 m is
  0.8273 against the standard atmosphere's 0.8244, 0.36%; the long description's printed 0.838 and 0.835
  bar give the same. The value sits near 0.35, so the rounding of M decides the last digit.
- `s03-sq-e600` now prints 0.26% (was 0.27%); "about four times" still holds.
- C0.1(c)'s answer (2.0%, 170 m) is now stated in the text, as the orchestrator asked; the challenge still
  asks the student to find it.

## Builds and checks

- `compute/ch00/ch00_03.py` rerun (python -I): all asserts pass; then `build_figures.ps1` (3 min).
  Figure 0.1 rendered and inspected: the "exponential" label clears its curve; other labels unchanged.
- `build_print.ps1` (48 min, run beside the HTML build): no undefined references;
  `PASS …\sandboxes\s03\book_print.pdf ua2`. Chapter 0 still numbers as 0 (Eq. 0.5 for the Taylor series,
  Figure 0.1, P0.1). `tools/column_gaps.py --pages 4-7`: 0 columns with a gap over 10 percent.
- HTML (scratch copy of `build_html.ps1`, LaTeXML `--timeout=2400`, 33 min): "Conversion complete: No
  obvious problems". MathML of x = −Mgh/(RT) is now (M g h)/(R T), parenthesized denominator.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch0\.S3|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab):
  17 pages, 68 runs, 0 violations, no overflow at 320 px. axe.min.js removed afterward.
- prose_stats: 2,315 words (target 2,400, band 1,920–2,880), median sentence 19, 1 short paragraph opener
  (the section's first sentence), 1 colon (0.4 per 1,000), no short pairs.
