# Editor log: Section 5.2 The fundamental equations and Maxwell relations

Editor agent, 2026-11-12. Sandbox `sandboxes/s52/`. Files edited: `src/ch05_02.tex`,
`src/ch05_02_exercises.tex`, `src/ch05_02_solutions.tex`, `compute/ch05/ch05_02.py` (and its
outputs `compute/out/ch05_02.tex`, `figures/ch05_02_jt.{pdf,svg,csv}`). Nothing else touched.

## Points raised by two or more checkers, fixed at the root

| Point | Flags | Fix |
| --- | --- | --- |
| Why N2 cools between its Boyle and inversion temperatures | S1 | Cooling needs a positive numerator T dB/dT − B (Eq. mujtb), not a negative B; T dB/dT = a/RT exceeds B = b − a/RT until 2a/RT falls to b. "Not X but rather Y" form, because "B must be negative" is the expectation a student holds |
| CO2 isochore ratio in P3 from the wrong concentration | S5, N1 | Ratio computed inside the P3 loop from the printed 2.00 mol/L values: 1.8 (was 1.7, from the 4.00 mol/L text values) |
| Circular U(S,V) "derivation" of the ideal-gas law | S2, P2, ST6, ST23 | Paragraph now shows every step (S − S_i from Section 4.2 as a display, solving for T with the rules e^(ln x) = x, e^(x+y) = e^x e^y, e^(y ln x) = x^y, then U from U = 3/2 nRT, named as an input), and says that the round trip is a consistency check, not a derivation of the ideal gas law. The one-off constant c is gone (reference state T_i, V_i, S_i instead) |
| Math note must name and write the mixed second derivative before the exercises use it | P1, ST10 | Note now names the mixed second derivative, writes ∂²z/∂y ∂x = ∂²z/∂x ∂y, says "by the power rule", and identifies (∂M/∂y)_x and (∂N/∂x)_y as the two mixed second derivatives; still four sentences. P1's ∂²U/∂V∂T and (∂²p/∂T²)_V now use notation the student has seen |
| Constant entropy in a reversible adiabatic change cited to 2.4 | S4, P3, ST5 | Cited to Section 4.2; sentence restructured so "The first says … The second says" stay paired |
| G swaps both natural variables | S7, ST7 | "The enthalpy and the Helmholtz energy each swap one …, and the Gibbs energy swaps both" |
| "Compression too fast for heat to flow" is not isentropic | S8, P4 | "such as a reversible adiabatic compression" |
| "Measured" vs "reference equation of state" for the figure data | ST19, B5 | One wording everywhere: the points are called measured (as in Chapters 1–2 and the running text), and the caption now says "measured values as given by a reference equation of state fitted to the measurements" |

## Flag decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Real error: dB/dT > 0 at all T for vdW, so "B still rises" cannot be the reason | See above |
| S2 | accept | Circular as presented | See above |
| S3 | accept | 4.3 writes the Clausius inequality with T_sur; the claim needed restating | Sentence now quotes dS ≥ đq/T_sur with the surroundings' temperature, as 4.3 writes it, and says it lets đq fall short of T dS, as in the free expansion; the work then exceeds −p dV by the same amount |
| S4 | accept | 2.4 never mentions entropy | Cited Section 4.2 |
| S5 | accept | Ratio used the text's 4.00 mol/L values | Script computes it in the P3 loop (1.8) |
| S6 | accept | Checked: with He's a, 2a/RT = 0.0028 L/mol, the vdW estimate is still about −0.10 K/bar, so attractions explain only about a quarter of the gap | Solution says the excess comes mostly from b overstating the atoms' size; attractions offset only a small part |
| S7 | accept | Wrong for G | See above |
| S8 | accept | Fast but irreversible is not isentropic | See above |
| S9 | accept | 1 bar inversion temperature is an upper limit, not sufficient for large drops | "puts the limit at 45 K for small pressure drops" |
| N1 | accept | Same as S5 | See S5 |
| N2 | accept | Percentages must follow from printed temperatures | Script computes them from sig(Ti, 3) and the whole-kelvin measured value: 11% (H2), 22% (He) |
| N3 | accept | 300 × 1.377 = 413.1, not the printed 413.2 | Slope printed to five figures (1.3772); assert added |
| N4 | accept | Exercise says 298 K, solution multiplied by 298.15 K | Solution uses s52-T0r (298 K) and the script computes the heat with 298 K (−139 J/mol, unchanged); assert added. Text uses 298 K in the lead and misconception and 298.15 K in the calculations on the registry data, which is the data's exact temperature; left as is |
| N5 | accept | Four figures from three-figure inputs need a word of explanation | One sentence in the solution says the fourth figure is kept so the small difference shows |
| ST1 | accept | Short "is an example" sentence, "how fast" | Lead's second and third sentences merged as suggested |
| ST2 | accept | Lead said the coefficients name the natural variables | "The changes in them name the natural variables …, and … turns their coefficients into the Maxwell relations" |
| ST3 | accept | Point made five times | Dropped from the lead's water sentence and from the Derivation |
| ST4 | accept | "a heat", "a work"; natural place for "Notice that" | "Notice that neither term is heat or work …" |
| ST5 | accept | Wedged sentence broke the pair | Merged with S4/P3 fix |
| ST6 | accept | Mechanical, ungrammatical sentence | Rewritten with S2/P2 |
| ST7 | accept | Same as S7 | See S7 |
| ST8 | accept | Compared Eq. 5.1 with a set containing it | "All four equations, Eq. … included, hold …" |
| ST9 | accept | Vague opener | "The two coefficients of each fundamental equation are not independent of each other." |
| ST10 | accept | Coined "y-slope" | Rewritten with P1 ("differentiating … with respect to y by the power rule gives") |
| ST11 | accept | Split passive | "In Section 2.5 we argued from the attractions between molecules that …" |
| ST12 | accept | One-sentence paragraph; "two density measurements" understated | Joined to the previous paragraph; "densities measured against temperature and pressure" |
| ST13 | accept | Odd phrase | "The thermodynamic equation of state also completes the expression for the difference of heat capacities …" |
| ST14 | accept | Spelled-out numbers with units | Rephrased as "for each cubic centimeter of volume lost" and "per bar … a little less than its molar volume, X J bar⁻¹ mol⁻¹" |
| ST15 | accept | No gauge in the beaker | "the pressure on the glass is what is left over" |
| ST16 | accept | "but" contrast did not come through | "comes within 14% at room temperature, but …" |
| ST17 | accept | Hard closing clause | "… and two constants capture only roughly how B changes with temperature." |
| ST18 | accept | Caption did not say which marker is which | "The filled triangle marks the measured inversion temperature, and the filled square the van der Waals one." (marker changed under B4) |
| ST19 | accept | Two accounts of the same points | See table above |
| ST20 | accept | Heading identical to an Atkins topic title | **Renamed "Combining the first and second laws" → "The fundamental equation for the internal energy"** under the editor-in-chief's standing title rule (plain heading built from the standard name of the equation) |
| ST21 | accept (partly) | Median 22 words | Split four long sentences that other flags also touched (first-law sentence, state-function sentence, U(S,V) sentence, heat-capacity sentence); median stays 22 (prose_stats counts inline math as one word) |
| ST22 | accept | Fragment | "(b) The relation from dA does." |
| ST23 | accept | c is the speed of light | Removed with S2/P2 rewrite |
| P1 | accept | Math note never wrote ∂²; minus sign dropped silently | See above; "once the constant factor −1 is taken outside the derivative" added at the first Maxwell relation |
| P2 | accept | Skipped algebra; circular | See above |
| P3 | accept | Same as S4 | See S4 |
| P4 | accept | C_p = (∂H/∂T)_p not cited; K/bar slope not tied to (∂T/∂p)_S | "because C_p = (∂H/∂T)_p (Section 2.3)"; chain now starts (∂T/∂p)_S = (∂V/∂S)_p; S8 fix |
| P5 | accept | Unit conversions used before stated | "(because 1 bar = 0.1 J cm⁻³)" and "(because 1 L bar = 100 J)", both through existing \val keys |
| P6 | accept | Limits and bracket skipped | ΔU display now shows the integral and −1/V_f + 1/V_i; the Joule–Thomson bracket is written out inline |
| P7 | accept | Misconception box interrupted the enthalpy thread | Moved to follow the C_p − C_V paragraph (after the Quick example, with a paragraph between them) |
| P8 | accept | No exercise on the first quarter of the section | New first exercise exr-ch05-max-free (argon, 0.500 mol, 300 K, volume tripled into a vacuum: q, w, ΔU, ΔS and the two integrals); values s52-e0-* in the script with asserts; full solution |
| P9 | accept | Key idea left out the Maxwell relations | "… yield the Maxwell relations, which turn slopes of entropy and energy into slopes of measurable pressure, volume, and temperature." (30 words) |
| B1 | accept | Worked-example lines overflowed the box at 320 px | Unit dropped from the 2a/RT fraction line (the sentence before already gives the unit); T = 2a/(Rb) on its own line, numbers on the next |
| B2 | accept | Inline piece 4 px too wide | Split before the minus sign |
| B3 | accept | Inline chain 3 px too wide | Split at the equals sign |
| B4 | accept | Inversion marker merged with the 600 K open circle; labels on tick and spine | Measured inversion temperature now a larger filled triangle; labels moved to (500 K, −0.06) and (790 K, 0.10); rendered and inspected |
| B5 | accept | Same as ST19 | See above |
| B6 | accept | "mu_JT" read aloud; blank cells | CSV headers "Measured Joule–Thomson coefficient/(K bar−1)" and "Van der Waals Joule–Thomson coefficient/(K bar−1)"; empty measured cells read "no data" |
| B7 | accept (no edit) | Float placement is an artifact of the 5.3/5.4 placeholders | Nothing to change in the sandbox; recheck the figure's page after the chapter merge |

## Deferred to the editor-in-chief

- **π_T** (`\pi_T`, internal pressure, (∂U/∂V)_T): used by Sections 2.5 and 5.2 but missing from
  `spec/notation.md`; the writer proposes it for §9. Not a flag; recorded here so it reaches the
  batch decision for Chapter 5.
- **T_sur** (temperature of the surroundings): Section 4.3 uses it and this section now quotes
  the Clausius inequality with it; it is not in `spec/notation.md` either.

## Builds and checks after editing

- `compute/ch05/ch05_02.py` rerun (all asserts pass); figure `ch05_02_jt` re-rendered and inspected
  (triangle distinct from the 600 K circle, labels clear of ticks and spine).
- `build_figures.ps1`: completed.
- `build_print.ps1`: no overfull boxes, no undefined references; veraPDF
  `PASS ...\sandboxes\s52\book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch5\.S2|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab): 11 pages, 44 runs, 0 violations, no page wider than 320 px. An added check of math
  extending past its container at 320 px found nothing in Ch5.S2 or the Chapter 5 solutions
  (Chx1.Sx4); the hits it found are in Chapters 1–3 solutions, not this section. axe.min.js removed.
- prose_stats: 3,078 words (target 3,200; range 2,560–3,840), median sentence 22, 6 short
  sentences (1.9 per 1k), 1 short paragraph opener, 2 colons (0.6 per 1k), no short pairs.
