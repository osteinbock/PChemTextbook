# Editor log: Section 1.3 Real gases and the compression factor

Editor agent (claude-opus-5-5), sandbox `sandboxes/s13`, 2026-11-11. Files edited:
`src/ch01_03.tex`, `src/ch01_03_exercises.tex`, `src/ch01_03_solutions.tex`,
`compute/ch01/ch01_03.py`, and `registry/data.json` (the writer's two `boyle_isotherms` entries,
plus one new entry `constants.R_reference_eos`, see N1).

**Cross-section fact (orchestrator):** Boyle temperatures are extracted by reducing NIST densities
to *Z* with each equation of state's own R = 8.31451 J K⁻¹ mol⁻¹, in whole kelvins: N2 326 K,
Ar 409 K. Section 1.4 is told to do the same; 1.3 now prints these values.

**Registry addition for the orchestrator to merge:** `constants.R_reference_eos` (8.31451, the
gas constant of the Span 2000 N2, Tegeler 1999 Ar, Setzmann–Wagner 1991 CH4 and Span–Wagner 1996
CO2 equations, as confirmed by the numbers checker). It is a new entry, not an edit of a shared
one; Section 1.4 needs the same value, so the merge should keep one copy. The He and H2 equations
use a value within 0.4 ppm of CODATA, so the script keeps the CODATA R for them (no printed digit
changes; with 8.31451 the He value of B would wrongly drop from 11.8 to 11.7).

## Science

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | CO2 at 320 K reaches only Z = 0.990 at 600 bar; text contradicted the figure | "dip below 1 and then climb again; methane and nitrogen rise above 1, while carbon dioxide at 320 K is back only to \val{s13-co2-z600} at 600 bar" (new key, with an assert that it is below 1) |
| S2 | accept | "at every temperature" is false (CO2 at 320 K) | Dropped "at every temperature" |
| S3 | accept | Same as N1 | See N1 |
| S4 | accept | Rigorous picture: attraction lowers the density at the wall, not the speed of impacts | "fewer molecules reach the wall"; "softer" removed from both sentences |
| S5 | accept | B comes from the low-pressure departure | Resolved by cutting the summary sentence (S18) |

## Numbers

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | CODATA R applied to densities made with R = 8.31451 biases every B by about +0.1 cm³ mol⁻¹; orchestrator confirms the method | New registry constant `R_reference_eos`; script reduces N2, Ar, CH4, CO2 densities with it (`R_DATA`), keeps CODATA R for He, H2 and everything students compute. Changed values: Table N2 −4.6, Ar −15.2, CH4 −42.2; B150 −71.8, B700 24.1; E3 B 16.5; E4 B 15.2; E5 B 6.81/3.59; long description of Fig. 1.3 |
| N2 | accept | With the right R, T_B(Ar) = 408.6 K | s13-tb-ar 409 (text, figure label, long description); E5 difference 6 K, computed from printed values |
| N3 | accept | Straight line through 1/25/50 bar bends C | B_from_isotherm now fits the parabola through the three points (B, C, D); C of methane 2500; no printed B changes; terms 4.0×10⁻⁶, 0.054 |
| N4 | accept | Printed "minima" are grid values | Reworded: "Near the bottom of the dip, Z is 0.316 for CO2 at 125 bar and 0.821 for methane at 175 bar, but 0.997 for nitrogen at 50 bar" |
| N5 | accept | 0.52% is not "within 0.5%" | New sig_up() rounds bounds up: "within 0.6%"; also used for the 1 bar bound (0.39% → 0.4%, unchanged) |
| N6 | accept | Mass and error must follow from printed amounts | Computed from printed n, n_measured and M: 1.41 kg, 0.5%; Z printed as 1 − B′p = 0.9154 so 80.2/Z gives the printed 87.6 mol |
| N7 | accept | P1 not reproducible from printed values | Problem now gives Z (from the data, with the equation's R) beside each density; solution needs no R; y, slope (1.92), B (−35.7) and C (1900) computed from printed values |
| N8 | accept | Part (d) uses the fourth figure of Z | s13-p2-Zm to four figures (1.057); rest from printed values (+0.092, B term −0.035) |
| N9 | accept | ρ is not in notation.md | "The amount is the amount density times the volume" |
| N10 | accept | EOS gas constant should be recorded | Recorded in the new constant entry and in the derive fields of the writer's two boyle_isotherms entries; other NIST entries are not the writer's, left for the orchestrator |
| N11 | accept | Stale comment | 50.0 L → 40.0 L |

## Style

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Empty analogy | "The natural yardstick for a real gas is an ideal gas under the same conditions." |
| S2 | accept | 51 words, two effects in one sentence | Split; second effect opens with "In addition" |
| S3 | reject | After S4 and P10 the sentence names the expectation it corrects (that the pull slows the molecules) and gives the reason, which is what voice rule 3 asks for | Sentence kept but reworded (no longer the voice-file example) |
| S4 | accept | 45 words | Split at "The molecules hence strike…" |
| S5 | accept | Size words instead of numbers; "excluded space" | "This excluded volume grows with the density and with the size of the molecules…" with the 600 bar values (merged with P9) |
| S6 | accept | Reads as CO2 attracting methane; no evidence | "Molecules of carbon dioxide and of methane attract one another strongly, as the deep dips in Figure 1.1 show" |
| S7 | accept | Condition blurred | "At low density, Z differs from 1…" |
| S8 | accept | Repetition | "Its coefficients B and C, the second and third virial coefficients…" |
| S9 | reject | One claim per pressure (third term negligible at 1 bar, needed at 100 bar); a table would add a float for six values and is a restructuring beyond the flags | None |
| S10 | accept | No fourth dipping curve in the figure | Gases named |
| S11 | accept | An equation is not a line | "Z plotted against p is a straight line of slope B′ (Eq. 1.3)" |
| S12 | accept | Idiom | "The dimensions agree" |
| S13 | accept | Molar mass read as a condition | "or, with the molar mass 16.04 g mol⁻¹, 1.41 kg of methane" |
| S14 | accept | Unsourced "hundreds of bar"; vague "both directions" | "store their fuel at high pressure, where the ideal gas law errs in opposite directions for the two gases" |
| S15 | accept | Repetition | "At these pressures the amount must come from measured densities" |
| S16 | accept | A density cannot lie between pressures | "from densities at pressures from 2 bar to 10 bar" |
| S17 | accept | "Balance in the volume" unclear | "the effects of attractions and repulsions on the volume happen to cancel at that pressure" |
| S18 | accept | Closing summary forbidden (formatting.md §4.5); 47 words; "moderate pressures" wrong | Replaced by "The Boyle temperature hence measures how deep the attractive well is compared with the energy of molecular motion." plus the existing pointer to Section 1.4 |
| S19 | accept | Grayscale needs markers named | Caption names marker shapes; "The thin dotted line at Z = 1 marks the ideal gas." |
| S20 | accept | Alt text 184 characters | Shortened to 144 characters |
| S21 | accept | Long description did not match the drawn labels | Labels quoted as drawn, "bottom of the well" added, "rises … far above zero" |
| S22 | accept | Hydrogen not in the figure | "So does that of hydrogen (not shown)…" |
| S23 | accept | Nested qualifications | Resolved by the N7 rewrite of the P1 solution (no RT step) |

## Pedagogy

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Same as N7 | See N7 |
| P2 | accept | Same as science S1 | See S1 |
| P3 | accept | Same as science S2 | See S2 |
| P4 | accept | Volume and pressure truncations give different answers | Example question, Your turn, E4(a) and P2(b) now say Z ≈ 1 + B′p; no extra hedge sentence added |
| P5 | accept | Same as style S10 | See S10 |
| P6 | accept | Same as style S18 | See S18 |
| P7 | accept | Unit conversion skipped in the first product | 1 bar density also given as 4.02 × 10⁻⁵ mol cm⁻³ "to match the units of B" (new keys) |
| P8 | accept | cm³ bar conversion not shown | E3 solution: "Because 1 J = 1 Pa m³ = 10 cm³ bar, the gas constant R = 8.314 J K⁻¹ mol⁻¹ gives RT = …" (new key s13-R4) |
| P9 | accept | Student will ask why N2 rises above He | Size of the molecules added to the excluded-volume sentence, with He at 600 bar (merged with S5) |
| P10 | accept | "Softer" read as "slower"; misconception not named | "…does not come from slower molecules, because the temperature sets their speeds near the wall as everywhere else, but rather from fewer wall collisions" |
| P11 | accept | Why first order suffices in 1/Z was unstated | One sentence added in the derivation |
| P12 | accept | Coefficient-matching rule unnamed | "Because the two series must agree at every low pressure, the coefficients of each power of p must be equal." |
| P13 | accept | "Second" coefficient without a first | "(the leading 1 counts as the first)" at the definition |
| P14 | accept | x may be negative | "when \|x\| ≪ 1" (still serves Section 1.4) |
| P15 | accept | "Amount density" unglossed | "1/V_m = n/V, the amount of gas per unit volume" |
| P16 | accept | Answerable by lookup | E4(c): "Without looking up its value, decide from the sign of B…" |
| P17 | accept | Figure cannot be read to −35.7 | "in good agreement with −35.7 cm³ mol⁻¹, the value from a fit to five pressures that underlies Figure 1.3" |

## Build

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Column not aligned, mixed precision (formatting.md §8) | Table values printed to one decimal each (11.8, 14.6, −4.6, −15.2, −42.2, −121.3); right alignment now lines up the decimal points (checked in the PDF) |
| B2 | accept | Argon tick touched the 400 K square | Argon tick drawn from −3.5 to −10, label below it; rendered and checked |
| B3 | accept | Same as N9 | See N9 |

## Totals

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 5 | 0 | 0 |
| Numbers | 11 | 0 | 0 |
| Style | 21 | 2 (S3, S9) | 0 |
| Pedagogy | 17 | 0 | 0 |
| Build | 3 | 0 | 0 |

## Questions for the editor-in-chief (from the writer's note; no flag)

1. **In practice box:** the `practice` environment is not defined in `opchem-print.sty` or
   `book_html.tex`, so the cylinder-storage comparison stays a plain paragraph. Add the
   environment (both wrappers) if the box is wanted.
2. **Derivation cross-references in HTML** render with the subsection number (writer's note);
   a binding fix in `opchemhtml.sty.ltxml`/`book_html.tex` is needed before any section cites a
   derivation by number.
3. **Registry:** confirm the new `constants.R_reference_eos` entry, and whether the other NIST
   fluid entries (not the writer's) should record their equation's gas constant too (N10).

## Checks after editing

- Compute script reran cleanly; every `\val{s13-…}` key used in the three files is defined.
- axe (audit_all.js, FILTER for Ch1.S3, Ch1, Chapter 1 exercise and solution pages, idx): 8 pages, 32 runs, 0 violations, no overflow at 320 px.
- `build_figures.ps1`: exit 0. `build_print.ps1`: `PASS book_print.pdf ua2`, no overfull boxes or
  undefined references. `build_html.ps1`: "Conversion complete: No obvious problems".
- Pages 3–6 of the PDF and both plots rendered and inspected.
- prose_stats: 2,082 words, median sentence 21, 6 short sentences (2.9 per 1k), 0 short
  openers, 3 colons (1.4 per 1k), 0 short pairs. The section stays below the 2,560-word band;
  the outline scope is covered (style_guide.md §13).
