# Editor log: Section 27.2 Entropy of activation and isotope effects

Editor agent (claude-opus-5-5), 2026-11-15. Brief `work/prompts/part5_checks/27.2_editor.md` with
`editor_common_v4.md` and `writer_part5_2026-11-15.md`. Sandbox `sandboxes/s272`. Files changed:
`src/ch27_02.tex`, `src/ch27_02_practice.tex`, `src/ch27_02_solutions.tex`, `compute/ch27/ch27_02.py`
(and its outputs `compute/out/ch27_02.tex`, `figures/ch27_02_{zpe,temperature}.{pdf,svg,csv}`).

## Points to fix at the root (orchestrator)

| Point | Flags | What changed |
| --- | --- | --- |
| Worked example does one job | St12, S6 | The CD4 check and the mass-model comparison left the box for the paragraph after it ("Neither the mass model nor the choice of stretch changes this limit much"), with the corrected reading: in the symmetric stretch carbon is at rest, harmonic ratio 1.414, measured 1.383 lower because of anharmonicity |
| Ethane's pre-exponential ratio stated once | St11, P4 | Kept once, with its number, in "Heavy hydrogen reacts more slowly"; deleted the two sentences at the end of the temperature paragraph and "Ethane ... is the opposite case"; the tunneling signature (line bending upward) now sits only in "Through the barrier" |
| Five unclear references | St1, St2, St3/S9, St4, St18 | "the zero of energy" → "measured between lowest levels as in"; "its sign" → "the entropy of activation can have either sign"; "the same factor" (c°) → the ratio of the two standard concentrations named; "That is about … states" → "this motion has about that volume divided by Λ³ states … The ratio is about"; "by the same factor" (recrossing) → "by the factor 1/κ" |
| Why Δ‡U comes out of the 1/T rule | P1 | The paragraph now says that Derivation 10.1's result (van 't Hoff with ΔU, concentration held fixed) makes −Δ‡G°/RT change as −Δ‡U/RT, and the Math note's 1/T rule then gives Δ‡U |
| One item on "Where the theory fails" | P2 | P27.1(d): why k∞ and not a low-pressure rate constant, and which assumption fails; solution and answer added |
| P27.5 not asking what the text prints | P3, S1 | Stem gives the limit (6.31 at 303 K); (a) the transmission-coefficient ratio; new (b): the zero-point difference the double mutant would need (16.6 kJ/mol) and the C–H zero-point energy that would give it (62.4 kJ/mol, 3.6 times methane's); the wrong "small activation energy" clause is gone |
| Eq. 27.4 an upper limit only if the stretch alone loses its ZPE | S2 | Said in the lead ("If the stretch of that bond alone loses its zero-point energy, the ratio reaches at most about 7"), before the equation ("In the simplest assumption the stretch alone loses …"), at the definition of the primary effect, and in the closing sentence ("up to the zero-point limit of the stretch that is lost") |
| Rotations and vibrations do not balance | S3 | Script computes the full loss of the relative translation, R[ln(V0/Λ³) + 5/2] = 108 J/K/mol, and the 22 J/K/mol the other factors give back; the text says so; "small" dropped before "terms of order R" |
| κ_H/κ_D clashes with 15.2's decay constants | S4 | Written κ(H)/κ(D) (text, P27.5, solution), in the form of K‡(H)/K‡(D) and Δ‡E0(H) |
| P27.4's 350 K | S5, N1 | Temperatures 220 K (upper troposphere) and 300 K (air near the ground) |
| Figure 27.1 labels | B1 | Well widened, barrier labels placed between the arrows at two heights, level labels farther from the wall, "products" under its line; PDF rendered and inspected |
| Figure 27.2 data table | B2 | CSV has two more columns, the measured point 4.61 and its uncertainty 0.56 in the 293 K row |
| N2O5 E_a as in 10.4 | N2 | Prints 92.4 kJ/mol, asserted against s104-n5-Eaf; chain recomputed (A = 1.08e15 s⁻¹, Δ‡S = 34.6) |
| C27.2 rounding uncertainty | N3, S8 | Half the 0.1 kcal step: ±0.7 J/K/mol, "uncertain by up to half a step" |
| One precision per quantity | N5 | P27.2 uses E_a = 14.8 and 2RT = 4.96 kJ/mol, as the text (Δ‡H = 9.8, Δ‡G° = 35.4, k = 6.41e-15) |
| No mathtext in figures | N10, B3 | Plain Unicode labels (E₀, mol⁻¹ through a DejaVu Sans glyph fallback; v and T upright); y label of Figure 27.2 "Isotope effect, H/D ratio", the caption names k_H/k_D |

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The double mutant's E_a is 9.9 kcal/mol, not small | Clause deleted; P27.5 rewritten (above) |
| S2 | accept | The limit holds under the stated assumption only | Condition said in lead, before Eq. 27.4, at the term, in the last sentence |
| S3 | accept | 108 vs 86 J/K/mol: no balance | New keys s272-q-Str5, s272-q-back; last sentences rewritten; "small" dropped |
| S4 | accept | Same symbol, opposite ordering in 15.2 | κ(H)/κ(D) |
| S5 | accept | 350 K is not air near the ground | 220 K and 300 K |
| S6 | accept | In the A1 stretch carbon is at rest | Reading corrected in the moved paragraph |
| S7 | accept | The attacking water is folded into k | One sentence in the C27.2 solution |
| S8 | accept | Half the step | ±0.7 (with N3) |
| S9 | accept | No antecedent for "the same factor" | Ratio of the standard concentrations named (with St3) |
| N1 | accept | Same as S5 | Same |
| N2 | accept | 10.4 prints 92.4 | 92.4, asserted; chain from it |
| N3 | accept | Same as S8 | Same |
| N4 | accept | Shared values not asserted | Asserts for s153-hd-mh, s153-hd-md, s153-yt-mo, s83-Tbody, s83-RT310, s111-k-oh, s132-p6-exb |
| N5 | accept | Two precisions for E_a and 2RT | P27.2 uses 14.8 and 4.96 |
| N6 | accept | "about" with three figures | Lead says "at most about 7" (s272-lim-1, asserted equal for both stretches) |
| N7 | accept | "below about 7" under 7.17 | "reaches at most about 7" |
| N8 | reject | "about one in 1000" is an order-of-magnitude reading, and "about" says so; 1.0 × 10³ in a sentence about counting arrangements reads worse | none |
| N9 | defer | Adding a registry value is outside the editor's files | Question for the editor-in-chief / registry merge (below) |
| N10 | accept | Packet: no mathtext | Plain Unicode labels |
| St1 | accept | Appositive attached to the wrong noun | "measured between lowest levels as in Section 26.3" |
| St2 | accept | "its" had no antecedent | "the entropy of activation can have either sign" |
| St3 | accept | Same as S9 | Same |
| St4 | accept | "counts" odd, "That" ambiguous | Sentence restructured as suggested |
| St5 | accept | Ambiguous defining clause | "An isotope effect that arises when the bond to the isotope breaks …" |
| St6 | accept | K belongs with °C | Moved |
| St7 | accept | Comma splice | "so more pairs cross …" |
| St8 | accept | Serial comma; run-on | Serial comma and semicolon (with S2) |
| St9 | accept | Serial comma | Three places |
| St10 | accept | Serial comma | P27.3 stem; P27.4 solution |
| St11 | accept | Said four times | Sentence deleted |
| St12 | accept | Box with two jobs | Moved out (above) |
| St13 | accept | 15.2 hedges the reading | "is read, as in that section, as a sign of hydrogen tunneling" |
| St14 | accept | Hanging appositive | "In the simplest assumption the stretch alone loses …" |
| St15 | accept | Same as N6 | Same |
| St16 | accept | Third statement of the lost relative translation | Sentence deleted |
| St17 | accept | Mixed conditional | "if the hydrogen atom still vibrated between carbon and oxygen, bound partly to each" |
| St18 | accept | No factor named | "by the factor 1/κ" |
| St19 | accept | "The condition … is ideal gases" | "The derivation of Eq. 27.2 needs ideal gases" (no sentence opens with a reference) |
| St20 | accept | Repeated "Here X is" | First folded into the equation sentence with "where"; Λ sentence rewritten (St4) |
| P1 | accept | Step not explained | Root point above |
| P2 | accept | Last subsection untrained | P27.1(d) |
| P3 | accept | Asked for printed values | P27.5 rewritten |
| P4 | accept | Tunneling diagnosis said twice and too early | Temperature paragraph ends at the 82%; diagnosis only in "Through the barrier" |
| P5 | accept | Skipped line | Two sentences give Δ‡S°/R = ln(N_A c° K‡) + Δ‡H/RT and the rule ln a + b = ln(a e^b) |
| P6 | accept | Skipped step | N_A K‡ = (1/c°) exp(−Δ‡G°/RT) written inline |
| P7 | accept | Box over five lines, two jobs | Unit conversion moved to a sentence after Eq. 27.3; the box keeps the entropy |
| P8 | accept | "lost" reads as always negative | Key idea: "the states gained or lost" |
| P9 | accept in part | (c) applies the text's principle to two new reactions, which is fair practice, so kept; the 250 K value in the long description of Figure 27.2 is gone (curve end is now 240 K, CSV rows avoid 220 and 300 K) | Long description and CSV rows |
| P10 | accept | Stem gave the result | "(c) Compare the two." |
| P11 | accept | Same as N6 | Same |
| B1 | accept | Arrows through subscripts, labels on the wall | Figure 27.1 relaid out, rendered, inspected |
| B2 | accept | Measured point missing from the CSV | Two columns added |
| B3 | accept | mathtext; gap in "mol⁻¹ )" | Unicode labels |
| B4 | accept | "C–" / "H" split across lines | C\nobreakdash--H in the Worked example task |
| B5 | accept | Space before the slash | Reduced masses written with symbols then the number (Worked example, P27.3 solution); Quick example chain joined into one piece |

## Questions for the editor-in-chief

1. N9: store the approval year of deutetrabenazine as a registry value
   (`materials.deutetrabenazine.us_approval_year_fda_label`, AUSTEDO label source) instead of parsing it from
   the source string; the editor may not add registry entries.
2. Notation: the ratio of transmission coefficients is now written κ(H)/κ(D) (S4), to keep clear of
   Section 15.2's decay constants κ_H, κ_D; please confirm for spec/notation.md §9 together with the
   writer's other proposals (k_H/k_D, ν̃(C–H), Δ‡E0, Δ‡U, c°).

## Checks

- `compute/ch27/ch27_02.py`: all asserts pass (new: 10.4 E_a of N2O5, 15.3 masses, 8.3 body temperature
  and RT, 11.1 k(298 K), 13.2 e², the "about 7" key from both stretches, P27.4's two routes within
  rounding); `build_figures.ps1` ran clean. Both figure PDFs rendered at 400 dpi and inspected.
- `si_comma_check.py`: 0 hits in siunitx (the one plain-math hit is ch01_01_solutions.tex).
- `build_print.ps1` (final): `PASS ... book_print.pdf ua2`; no undefined references or overfull boxes;
  section pages 5–9 inspected; `column_gaps.py --pages 5-9`: 0 columns over 10%. Figure 27.1 embeds
  DejaVu Sans for the two fallback glyphs (₀, ⁻); PDF/UA-2 passes with it.
- `build_html.ps1`, then headless axe with `audit_s272.js`: 24 pages, 96 runs, 0 violations, no page
  wider than 320 px; axe.min.js removed.
- prose_stats: 3051 words (target 3200), median 20, 6 short sentences (2.0 per 1k), 0 short openers,
  0.3 colons per 1k.
