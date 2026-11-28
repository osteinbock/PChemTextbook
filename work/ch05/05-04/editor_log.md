# Editor log: Section 5.4 Chemical potential and fugacity

Editor agent, 2026-11-12. Sandbox `sandboxes/s54/`. Files changed: `src/ch05_04.tex`,
`src/ch05_04_exercises.tex`, `src/ch05_04_solutions.tex`, `compute/ch05/ch05_04.py` (and its outputs
`compute/out/ch05_04.tex`, `figures/ch05_04_phi.{pdf,svg,csv}`). No registry entries changed.

Root fix asked for by the orchestrator (fugacity replaces the pressure in the chemical potential, not
everywhere): Key idea (S1, style S19, P6), the lead (P13), the sentence "a result derived for an
ideal gas with p holds once p is replaced by f" (now "a relation that an ideal gas obeys through its
chemical potential"), the misconception box (style S14) and the E5 solution (S3, P10).

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Key idea read alone implied f replaces p everywhere | Key idea: "in the chemical potential of a real gas the fugacity ... takes the place of the pressure"; root sentence in "Fugacity" rewritten (see above) |
| S2 | accept | With both pressures held fixed the two μ_B never become equal; "flow stops when equal" was false | "...only if μ_B(2) < μ_B(1), and none passes if the two are equal"; criterion now tied to each region's own constant pressure (with pedagogy P11) |
| S3 | accept | Fugacity always belongs in μ_B; no threshold | E5 solution: "Above about this pressure, p differs by more than 1.0% from the fugacity that belongs in the chemical potential of methane" |
| S4 | accept | b = B already nets the attractions; the argument was circular | P2 solution (c): one constant b = B suffices, so higher virial terms are small; positive B shows repulsions outweigh attractions |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | φ (3 decimals) × 50.0 bar always lands on a tie; true f are 45.9 and 46.0 | Script: s54-ex-fB, s54-ex-fT, s54-mc-f = e^(printed ln φ) × p; now 45.9, 46.0, 46.0 bar (follow from the printed ln φ) |
| N2 | accept | Printed Z = 0.99831 gives y = −1.690, not −1.691 | Script: integrand from Z as printed (five decimals); y1 = 1.690; areas unchanged |
| N3 | accept | 10.0/2.494 = 4.010 | Script: s54-e1-x from printed RT (4.010); p = e^4.010 = 55.1 bar unchanged |
| N4 | accept | 2,494 × 1.8e−4 = 0.45 | Script: s54-e3-rt from printed RT and ln φ (0.45 J mol⁻¹) |
| N5 | accept | The 0.01 bar term does shift the fourth decimal of ln φ | P3 solution: "half a unit in the last decimal kept below, and neglected here"; docstring notes P3 uses CODATA RT |
| N6 | accept | Printed E6 values give 1.06% at 100 bar | Text: "within about 1%"; TOL defined once in script |
| N7 | accept | The stated reason for not integrating CO2 was not supported at 50 bar (0.18%) | New value s54-co2-trapsat-pct (0.7% low at the vapor pressure, computed); sentence now says so; docstring corrected |
| N8 | accept | ln φ is quadratic between grid points under the trapezoid model | Script: crossing_lnphi solves the quadratic; 156 bar (text and long description) |
| N9 | accept (partly) | Intermediate guard digits are deliberate and avoid double rounding | Docstring states the guard-digit rule once; line-367 comment fixed; no printed value changed |
| N10 | accept | Trailing zero counts; 50 bar has two figures against a three-figure result | s54-lead-p = 50.0 |
| N11 | accept | Values typed instead of derived | fig-dp and fig-plow from the isotherm grid; TOL; long description uses p_agree |
| N12 | defer | Chapter 1 file (Table 1.x hydrogen B, the eos R choice), outside this section | None; 5.4 follows automatically through B_PR if Section 1.3 changes |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Median 23 words; named compounds split | Split at the mixture sentence, the standard-state sentence, the CO2 50 bar sentence and the hydrogen-in-steel sentence; 132–136 rewritten for the root fix. Median now 22 |
| S2 | accept | Opener repeated the previous paragraph's last sentence | "To show how matter follows the chemical potential, we take a pure gas B..." |
| S3 | accept | Read as a contradiction | "With the same μ_B° in both equations, Eq. 5.x fixes the fugacity at every pressure." |
| S4 | accept | φ, not f, parallels Z | "The fugacity coefficient compares..." |
| S5 | accept | Awkward antecedent | "the gas flows between two vessels just as their pressures predict" |
| S6 | accept | Odd word choice | "occupies less volume / occupies more" |
| S7 | accept | Imperative in body text | "If we plot..." |
| S8 | accept | "history of the path" misleads (state function) | "shows that ln φ depends on Z at every lower pressure, not only at p" |
| S9 | accept | Sign link stated three times | Clause dropped |
| S10 | accept | Paragraph on sources of f did not match its heading | Moved to the end of "Fugacity from the compression factor", after the Worked example |
| S11 | accept | Near-tautological opener | "The real-gas share of the chemical potential grows as the pressure rises and the gas departs further from ideal behavior." |
| S12 | accept | φ and f restate one fact | φ dropped from the natural-gas sentence |
| S13 | accept | Paragraph repeated the In practice box | Paragraph deleted; f = 870 bar moved into the box (with P9) |
| S14 | accept | Restated the box's second sentence; part of the root fix | "The fugacity is not a corrected pressure for the gas law but rather the pressure an ideal gas would need to match the chemical potential of the real one." |
| S15 | accept | "The same repulsions" had no antecedent | "The repulsions behind this Z also raise..." |
| S16 | accept | "where" read as a place | "against 16.0 kJ mol⁻¹ for an ideal gas at the same pressure" |
| S17 | accept | Preposition chain | "as in Section 1.2, where an integral first appeared as an area" |
| S18 | accept | "rate" suggests time | "its change per amount of substance added" |
| S19 | accept | Same as science S1 | See science S1 |
| S20 | accept | formatting.md §6 says never start a sentence with a cross-reference | "For three gases at 300 K, Figure 5.x shows the full integral." |
| S21 | reject | Joining would make a seven-sentence paragraph with two ideas; the short paragraph holds one idea (no absolute zero; tables relative to the elements) | None |
| S22 | accept | Hand-typed range | "12 J mol⁻¹ even for carbon dioxide" |
| S23 | accept | Hand-typed bound | "by only \val{s54-e3-rt} J mol⁻¹" |
| S24 | accept | Unidiomatic | "relative to the same arbitrary zero" |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Section 1.3 taught the geometric series, not e^x | Clause: e^x ≈ 1 + x for |x| ≪ 1, first two terms of e^x = 1 + x + x²/2 + ⋯ |
| P2 | accept | Missing link "slope times step" | Math note: small step changes ln p' by slope times step, as on the mountain of Section 2.5; still four sentences |
| P3 | accept | Cancellation left implicit | "at low pressure Z − 1 ≈ B'p', so (Z − 1)/p' tends to B' instead of growing without bound" |
| P4 | reject | The ln p' reading is the outline's Math note title and now follows in the same sentence from d ln p' = dp'/p' (P2); no extra explanation needed | None |
| P5 | accept | First primed dummy variable in the book | "given its own letter because p is the upper limit of the integral" |
| P6 | accept | Same as science S1 | See science S1 |
| P7 | accept | Same as style S8 | See style S8 |
| P8 | accept | First worked trapezoid sum hid the 10⁻³ and the cancelling bar | First trapezoid written out with units; "a pure number because the units cancel" |
| P9 | accept | Same as style S13 | See style S13 |
| P10 | accept | Same as science S3 | See science S3 |
| P11 | accept (partly) | Criterion now tied to each region's own constant pressure | Sentence rewritten (with science S2); the rigid-vessel example left as is, since its conclusion (equal μ_B at the end) follows from the same argument |
| P12 | accept | Elementary step should name its rule | "because a difference of logarithms is the logarithm of the ratio and f/p = φ" |
| P13 | accept | Lead contradicted the later statement on flow between vessels | Lead: "behaves like an ideal gas at only 38.1 bar whenever it meets a liquid, a solution, or other gases, both in where it goes and in how far its reactions go" |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Dashed estimates were paired with their gas by color alone | Each dashed line carries open symbols of its gas's shape (circle, square, triangle) at 130, 270, 420, 570 bar; key text "dashed, open symbols: from B alone"; caption "Thin dashed lines with open symbols of the same shape"; rendered in grayscale and checked |
| B2 | defer | Book-wide HTML pipeline issue (exercise anchors), the orchestrator's | None; the writer's wording "as the last problem of this chapter shows" kept |
| B3 | accept | Color means nothing to a screen-reader user | Long description: "A thin dashed line with open symbols of the same shape..." (149 words) |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 4 | 0 | 0 |
| Numbers | 11 | 0 | 1 |
| Style | 23 | 1 | 0 |
| Pedagogy | 12 | 1 | 0 |
| Build | 2 | 0 | 1 |

## Deferred questions

- **N12 (editor-in-chief or Chapter 1 editor):** should Section 1.3 reduce the hydrogen isotherm with
  `species.H2.eos.R` (8.314472, per the registry's eos_R_note), which moves Table 1.x's B(H2) from
  14.6 to 14.5 cm³ mol⁻¹? Its code comment ("within 0.4 ppm") is wrong for hydrogen (1.1 ppm).
- **Registry (from the writer note):** a sourced rated pressure for vehicle hydrogen tanks (70 MPa,
  UN GTR No. 13 or SAE J2579, from the document itself) and WebBook hydrogen at 288.15 K up to 700
  bar, so the In practice box can use the real tank condition instead of the 300 K, 600 bar isotherm
  point. Not guessed.
- **B2 (orchestrator):** `\exercise`/`\problem` in the HTML binding need a label on the item itself.

## Length

2,951 words by prose_stats (target 3,200, range 2,560–3,840); median sentence 22 words, one short
opener (the Your turn line), 0.7 colons per 1,000 words. The deleted hydrogen paragraph and the
shortened sentences offset the added scaffolding; nothing in the outline's scope is missing, so no
padding was added.

## Builds and checks (2026-11-12, after the edits)

- `compute/ch05/ch05_04.py` rerun: all assertions pass. Figure rendered in color and grayscale and
  checked (each dashed line paired with its gas by open symbols; no label overlaps).
- `build_figures.ps1`, `build_print.ps1`: no undefined references; veraPDF
  `PASS ...\sandboxes\s54\book_print.pdf ua2`. Pages of 5.4 rendered and read.
- `build_html.ps1`: "Conversion complete: No obvious problems"; no LABEL: leftovers in Ch5.S4.html.
- axe-core (`audit_all.js`, FILTER for Ch5.S4, Ch5, Ch5.Sx*, Chx*, idx): 11 pages, 44 runs at 320
  and 1000 px with details closed and open, 0 violations, no horizontal overflow at 320 px.
  axe.min.js removed afterward.
- prose_stats: 2,951 words, median 22, 1 short opener, 0.7 colons per 1,000 words.
