# Editor log, Section 2.3 Heat capacity and enthalpy (dress rehearsal, 2026-11-11)

Sandbox `design_samples/book_test_s23/` (SB). Files edited: `SB/src/ch02_03.tex`,
`SB/src/ch02_03_solutions.tex`, `SB/compute/ch02/ch02_03.py` (regenerated
`SB/compute/out/ch02_03.tex`, both `ch02_03_*` figures and CSVs). `ch02_03_exercises.tex` and
`SB/registry/data.json` are unchanged. A problem that several checkers flagged was fixed once; the
duplicates point to the first row.

## Decisions

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Heat equals ΔU at constant volume; "constant pressure" contradicts Eq. cap-qv and cap-qp | "at constant pressure" → "at constant volume" (line 34) |
| S2 | accept | The constant-heat-capacity estimate of ΔH needs C_p,m; the Answer already uses it | Method: `nC_{V,m}ΔT` → `nC_{p,m}ΔT` |
| S3 | accept | Alt text swapped argon and nitrogen | Script string: "argon stays flat, nitrogen rises slightly, and …" (with serial comma, St4) |
| S4 | accept in part | "Equals the change in" is the exact relation; the expansion-work condition is not added, because the Key idea is capped at about 30 words and the body states the condition at Eq. cap-qv and in the misconception box | Key idea reworded (shared with St12, P7) |
| S5 | accept | Chord slope equals midpoint slope because C_p,m is nearly linear; "H_m nearly straight" does not explain agreement at the midpoint | E5 solution: reason replaced |
| S6 | accept | British spelling | "characterises" → "characterizes" |
| N1 | accept | Same as S3 | see S3 |
| N2 | accept | Same as S2 | see S2 |
| N3 | accept | Same as S1 | see S1 |
| N4 | accept | Same as S6 | see S6 |
| N5 | accept | Printed q_p and w (66.7, −11.6 kJ) must add up to the printed ΔU | Script computes s23-ex-dU from the printed values: 55.0 → 55.1 kJ (assert that it stays within 0.1 kJ of the unrounded sum) |
| N6 | accept | The right-hand side is ΔH_m/(1000 K); only its number equals ΔH_m in kJ mol⁻¹ | Sentence after Eq. cap-dh-poly reworded |
| N7 | accept | Axis ranges in long descriptions were literals duplicating the plot limits | CP_YLIM, UH_XLIM, UH_YLIM defined once, used by plot and description |
| N8 | accept | Direction word was hand-written though computed | s23-p1-mid-dir now "above"/"below" and used in the P1 solution (with St18) |
| St1 | accept | Same as S1 | see S1 |
| St2 | accept | Same as S6 | see S6 |
| St3 | accept | Same as S2 | see S2 |
| St4 | accept | Same as S3, plus the serial comma (style_guide.md §7) | see S3 |
| St5 | accept | Condition attached to "Section 2.2 showed" | "that work is the integral of −p_ex dV (Section 2.2)" |
| St6 | accept | Asserted ΔU + pΔV = Δ(U+pV) and then derived it (voice §6.5) | "The right-hand side suggests combining U and pV into a single function, the enthalpy" |
| St7 | accept | "because" was not causal | Replaced by a semicolon (voice §5 joins linked clauses so) |
| St8 | accept | Two "by"s with different meanings | Equation reference in parentheses |
| St9 | defer | Needs two new registry values (vibrational wavenumbers) that no numbers checker has verified; adding data at the editor stage bypasses that check | none (question 1) |
| St10 | accept | A quantity with a unit takes a singular verb | "leave" → "leaves", "raise" → "raises" |
| St11 | reject | The sentence is the only general (not ideal-gas) statement that C_p > C_V; the lead previews it and the later paragraph quantifies it for the ideal gas | none |
| St12 | accept | Same as S4 | see S4 |
| St13 | accept | Two identical column headers | Headers "N₂, low T" and "N₂, high T" |
| St14 | reject | "The monatomic gas" refers to the monatomic ideal gas and argon of the paragraph just before; the sentence ties to it as voice §5 asks | none |
| St15 | accept | Redundant | "plus a constant" |
| St16 | reject | Printing s23-tri-cv (12.47) next to 2.49 kJ mol⁻¹ over 200 K invites a rounding mismatch (2.49/200 = 12.45); "the same slope" is exact | none |
| St17 | accept | Triangles do not read | "triangles give" |
| St18 | accept | The polynomial result is a fit, not exact | "the value from (a)" |
| P1 | accept | Same as S1 | see S1 |
| P2 | accept | Same as S2 | see S2 |
| P3 | accept | Same as S3 | see S3 |
| P4 | accept | The change of variable, the new limits and the division by 1000 K were one sentence; τ_i, τ_f undefined | τ_i, τ_f defined; one display, ΔH_m = (1000 K)∫ C_p,m dτ from τ_i to τ_f, then "dividing both sides by 1000 K and applying the power rule" before Eq. cap-dh-poly. (A two-line display with the integrand written out split its parentheses across rows, which LaTeXML could not parse; the integrand is Eq. cap-poly, cited.) |
| P5 | accept | Work was given as +143 J and then added as w; sign convention left implicit | "so w = −143 J and only ΔU = q + w = 357 J remains" |
| P6 | accept | The factors 0.700 … 0.9919 were not identified | Answer names the four power differences |
| P7 | accept | Same as S4 | see S4 |
| P8 | accept | Caption pointed to the table for argon, which is not in it | Caption: "the fit for argon, not in the table, is constant" |
| P9 | accept | Same as S6 | see S6 |
| P10 | accept | Same as St13; the references now name the set by its header | "low-temperature set" in Your turn and E5 solution |
| B1 | accept | Same as S3 | see S3 |
| B2 | accept | Slope-triangle labels ran past the right axis | Triangles moved to 500–700 K; rendered and checked, labels inside the axes, no overlap |
| B3 | reject | The direct labels identify every curve (§3 allows a direct label), and argon lying on the 5/2 R line is the figure's message | none |
| B4 | defer | Book-wide convention for all figure CSVs, not a section matter | none (question 2) |
| B5 | accept | Same as S1 | see S1 |
| B6 | accept | Same as S2 | see S2 |
| B7 | accept | Same as S6 | see S6 |

## Counts

| Checker | Flags | Accepted | Rejected | Deferred |
| --- | --- | --- | --- | --- |
| Science | 6 | 6 | 0 | 0 |
| Numbers | 8 | 8 | 0 | 0 |
| Style | 18 | 14 | 3 | 1 |
| Pedagogy | 10 | 10 | 0 | 0 |
| Build | 7 | 5 | 1 | 1 |
| Total | 49 | 43 | 4 | 2 |

Distinct problems: 4 were flagged by all five checkers (constant pressure/volume, C_V,m in the
Method, swapped alt text, "characterises"), and the Key idea by three (S4, St12, P7).

## Deferred questions for the editor-in-chief

1. St9: May the editor add the CO₂ bending and N₂ stretching wavenumbers (NIST) to the registry so that "needs much less energy" carries a number, or does "much less" stand until a writer adds them for the numbers checker?
2. B4: Should figure CSV headers book-wide use Unicode units and symbols ("J K⁻¹ mol⁻¹", "C_p,m") instead of the ASCII "J K-1 mol-1" that screen readers read with a hyphen?
