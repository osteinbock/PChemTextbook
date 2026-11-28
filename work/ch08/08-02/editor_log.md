# Editor log: Section 8.2 Shifting an equilibrium

Editor agent, 2026-11-12. Sandbox `sandboxes/s82/`. Brief: `work/prompts/editor_common_v3.md` plus the
orchestrator's points to fix at the root. Files edited: `src/ch08_02.tex`, `src/ch08_02_exercises.tex`,
`src/ch08_02_solutions.tex`, `compute/ch08/ch08_02.py` (and the regenerated `compute/out/ch08_02.tex`,
`figures/ch08_02_ammonia.*`). `opchem-print.sty` copied from `book/` (it was already byte-identical).

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | "Adding a reactant lowers Q" holds only at constant volume; the box refutes it at constant p | "At constant volume, adding a reactant works the other way, ..." |
| S2 | accept | A standard state is a definition, not an approximation | "The equation is exact for the thermodynamic $K$." (clause on ideal-gas standard states cut) |
| S3 | accept | K = k_f/k_r only for an elementary step and a concentration-based constant | "For a single elementary step, whose forward and reverse rates are equal at equilibrium, the equilibrium constant written with concentrations is ... the ratio of the forward and reverse rate constants." The "(Chapter 10)" pointer is cut (one forward pointer per section; see St2) |
| S4 | accept | "The quotient of a condensed-phase reaction" is undefined for pure phases | Paragraph rewritten: pure solids and liquids change only through small molar volumes (why their activity can be taken as 1); for dissolved species compression adds Delta_r V(p - p°) to Delta_r G, so the concentration quotient changes by exp[-Delta_r V(p - p°)/RT]; number unchanged (1.08) |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Two ammonia Delta_r H° (−91.88, −91.8) in one paragraph; 3.3 and 5.3 print −91.8 | Delta_r H° dropped from the K(298.15 K) sentence (K follows from the printed Delta_r G° = −32.81); the only ammonia Delta_r H° at 298.15 K is now −91.8 (`s82-a-HJ`); `s82-t-a298` computed from it (still 12) |
| N2 | accept | Zero crossing 455 K in text, "near 460" in the long description | Computed once (`s82-a-Tzero`, 455) and the same string used in the long description |
| N3 | accept | "800-fold" against exp(2.716 + 4.031) = 851 from the printed ln K | `s82-w-ratio` from the printed ln K values: "about 850-fold", with the route in a parenthesis |
| N4 | accept | Slope 11,040 K had four figures from a three-figure −91.8 | Printed as 1.10 × 10^4 K (`s82-a-slope`, `s82-a-slope-exp`) |
| N5 | accept | 700 K label, tick list and "Nine" typed in the script | Label from `fx(TR, 0)`, tick list from `TT`, count from `len(TA)`; also the axis scale 1000 is now one constant `XS` (axis label, CSV header, long description, caption through `s82-fig-xs`) |
| N6 | reject | No change needed in 8.2 (118.89 is needed for p* = 0.0318); 4.4 and 5.1 print 118.8 | none; for the chapter reader |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| St1 | accept | Only one "we"; no "not X but rather Y" | "we obtain" at the K_y display and at the slope display; "The principle is not a cause but rather a summary ..." |
| St2 | accept | Three pointers to 8.4 (plus Chapter 10); the rule allows one per section | Kept "How much more ammonia that factor buys ... Section 8.4 answers"; cut the 8.4 citations after the ammonia recycle and the nonideal-gas sentence, and the Chapter 10 pointer |
| St3 | accept | Converter-pressure point made twice | Cut "Its direction already explains why ... 150–300 bar" after the Quick example and "Pressure then wins back part of what the temperature costs"; the closing compromise sentence keeps the range |
| St4 | accept | Clumsy opening sentence | "... and the change reverses as often as the tube is moved between the two." |
| St5 | accept | A catalyst is not a "change"; principle does not "tempt" | Merged with P5: "Many students also expect a better catalyst to give more ammonia at equilibrium. A catalyst, however, ..." |
| St6 | accept | Parallel split by the doubling clause | Two sentences; doubling sentence separate (with P3's reason) |
| St7 | accept | Overloaded sentence before the verb | Split into two sentences |
| St8 | accept | "Many factors of ten" replaces a number | Caption: "falls by a factor of about 6 × 10^9 between room temperature and the converter temperature of 700 K"; dotted line "marks the converter temperature" |
| St9 | accept | Repeats "exact"; "exactly" twice | "The approximations of Section 6.3---an ideal vapor and a liquid of negligible volume---enter only where K is replaced by p*/p°." |
| St10 | accept | "differentiated by a temperature" | "the derivative of a pure number with respect to temperature, has the unit K^-1" |
| St11 | accept | Topic sentence promised a repeat | "The same equation shows what happens at the moment of compression, before the mixture has had time to react." |
| St12 | accept | "In turn" misused | "Likewise, an ammonia converter ..." |
| St13 | accept | "A round 10 cm3/mol" is an idiom | "whose volume falls by 10 cm3 mol^-1, a typical size" |
| St14 | accept | One-sentence lead-in paragraph; Math note and text repeated the step | Sentence joined to the preceding paragraph; Math note no longer describes the division (see P13) |
| St15 | accept | Comparison cut short | "just as the summation sign Σ adds one term for each" |
| St16 | accept | "3 times", "2 times" without a unit | "triple its partial pressure", "twice its total pressure"; keys kept for the solutions, with a script comment |
| St17 | reject | "van 't Hoff equation" is a standard name; the joined-heading match is from memory, low confidence | none (heading kept: "Temperature and the van 't Hoff equation") |
| St18 | accept | Same as N2 | see N2 |
| St19 | accept | Repeats "takes no part" | "because argon enters with the nitrogen from air and builds up in the recycled gas" |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Substituted line missing | Display −R d ln K/dT = −Delta_r H°/T^2 (constant −R in front of the derivative), then divide by −R |
| P2 | accept | Ratio rule unnamed; no units check | Integrated form now by rise = slope × run on the straight line, with ln a − ln b = ln(a/b) named (Section 2.2); "It is Eq. 5.x divided by −R"; units check (pure numbers both sides) |
| P3 | accept | "Fractional change" and the doubling step not shown | "because the derivative of ln K with respect to T is (1/K) dK/dT"; "(ln 2 divided by 7.7% per kelvin, as in Section 6.3)" |
| P4 | accept | Factor asserted; contradicts "activity of 1" | See S4: reason given in one clause, and the pure-phase case stated so that it explains rather than contradicts the activity of 1 |
| P5 | accept | Catalyst misconception never stated | Belief stated plainly before the refutation (with St5) |
| P6 | accept | Delta_r H° from measured K never stated | "Read the other way, equilibrium constants measured at several temperatures give the reaction enthalpy from the slope, without a calorimeter (E8.4)." |
| P7 | accept | E5(b) did not use the van 't Hoff equation; (c) ambiguous | (b) asks for the van 't Hoff route from K of (a); solution computes 1/T2 = 1/T1 + (R/Delta_r H°) ln K(T1) = 370.1 K from new keys (`s82-e5-lnK1`, `-RH`, `-prod`, `-inv1`, `-inv2`, `-Tvh`) and notes it equals Delta_r H°/Delta_r S°; (c) "started from the vapor pressure implied by K in (a)" |
| P8 | accept | Origin of n^2 and of 1.0201 not shown | "the powers of n from the three mole fractions add up to −2 + 1 + 3 = 2"; "n grows by the factor 1.010, n^2 by 1.010^2 = 1.0201" (new key `s82-m-nfac`) |
| P9 | accept | Negative-power rule unnamed | One sentence added to the powers Math note: 1/x^a = x^-a |
| P10 | accept | Figure's 1000 K/T scale against the slope in kelvins | Caption: "against 1000 K/T (bottom scale, so that a slope read off the graph is the slope in kelvins divided by 1000)" (also fixes "1/T" for the axis actually drawn) |
| P11 | accept | Rearrangement skipped in the P8.2 solution | Line added: ln K(T1) = ln 1 = 0, the equation reduced, then divided and rearranged |
| P12 | reject | Contexts are adequate; new contexts need new registry pairs; suggestion, low confidence | none |
| P13 | accept | Math note and text described the same division; slope meaning only implied | Math note now ends with d ln K/du as the slope of the ln K against 1/T graph and the rise = slope × run rule; the division is left to the display |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Same as N2 | see N2 |
| B2 | accept | Dashed line drawn across the axis | "passes through the 298.15 kelvin point" |
| B3 | accept | In-plot labels at 7.5 pt | fontsize=8; re-rendered and inspected, no overlaps |
| B4 | accept | Loose first line of P8.2 in print | "The decomposition of limestone, CaCO3(s) ⇌ CaO(s) + CO2(g), has ..." |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 4 | 0 | 0 |
| Numbers | 5 | 1 | 0 |
| Style | 18 | 1 | 0 |
| Pedagogy | 12 | 1 | 0 |
| Build | 4 | 0 | 0 |

No heading renamed. No deferred questions.

## Notes for the merge and the chapter reader

- The ammonia K(298.15 K) is still computed by the chapter rule from CODATA (Delta_r H° −91.88 and
  Delta_r S° −198.11 stay in the script, `s82-a-H`, `s82-a-S`, but are no longer printed); the text and
  figure print one reaction enthalpy, −91.8 kJ/mol, which is both the JANAF value (−91.796) and Section
  3.3's 2 × (−45.9).
- The only forward pointer left is to Section 8.4 after the Quick example. The packet's allowed
  Chapter 10 pointer was cut under the newer one-per-section rule (common block v3); the
  rate-constant statement now carries its own reason in words.
- N6: Sections 4.4 and 5.1 print the entropy of vaporization of water as 118.8; 8.2's E8.5 prints
  118.89 because its vapor-pressure comparison needs the digit.

## Builds and checks (after editing)

- `compute/ch08/ch08_02.py` rerun; figure re-rendered and inspected (labels 8 pt, no overlaps).
- `opchem-print.sty`: the first copy was identical to `book/`; `book/` was updated during this run
  (misconception, In practice, A look back and Math notes breakable), so it was copied again and the
  print build rerun. With the old file a 31% gap opened in the right column of printed page 116 (the
  misconception box jumped); with the new file `tools/column_gaps.py` finds 0 gaps over 10% on pages
  113-122.
- Print: no undefined references, no Overfull boxes; veraPDF 1.30.4: PASS book_print.pdf ua2.
- HTML: LaTeXML "Conversion complete: No obvious problems".
- axe-core 4.14 (audit_all.js, FILTER for Ch8.S2, Ch8, exercises, solutions, index): 14 pages,
  56 runs, 0 violations, 0 pages overflowing at 320 px.
- prose_stats: 3,049 words (target 3,200; band 2,560-3,840), median sentence 21 words, 0 short
  openers, 0.7 colons per 1,000 words, 0 short pairs.
