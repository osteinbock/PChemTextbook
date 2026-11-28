# Editor log: Section 13.2 Light comes in packets

Editor s132, 2026-11-14 (prompt `work/prompts/editor_common_v4.md` plus the orchestrator's root
points). Sandbox `sandboxes/s132`. Edited: `src/ch13_02.tex`, `src/ch13_02_practice.tex`,
`src/ch13_02_solutions.tex`, `compute/ch13/ch13_02.py` (and the figures and values it writes). No
registry entry was changed (the writer added none). Storyline kept; the lead still names the answer
(packets of *hν*) and its two tests on the first page. No heading renamed. No forward pointer
added; the one forward-looking sentence of the Planck subsection (Einstein's proposal "which the
photoelectric effect below puts to the test") was cut (T3).

## Root points (several checkers, one fix each)

| Point | Flags | What changed |
| --- | --- | --- |
| "less than 10^−30" false | N1, S1 | The script prints the ratio itself, `add_sci("s132-lead-room", …, 2)`: "only 1.0 × 10^−30 of the classical energy". |
| FIRAS bound false | N2, S2, B1 | Largest departure printed to two figures with its place, from the computed maximum: "at most about 1 × 10^−4 of its maximum near the peak, and the largest departure, at the last point (21.33 cm⁻¹), is 1.1 × 10^−3"; same in the long description of Figure 13.3. |
| Atom-sized square | S3 | Side 0.30 nm, "about the width of one atom" (chosen, said so); the wait is now about 54 minutes. Sentence reordered so the wait leads (T14). |
| Steps a weak student needs | P1, P2, P3, P7 | Derivation: (e^x − 1)/e^x = e^x/e^x − 1/e^x = 1 − e^−x shown. C13.2 solution: e^x ≈ 1 + x + x²/2 from Eq. 0.11, hence 1 + x/2. eV_s = E_k,max now follows from one sentence citing Section 0.1's electronvolt. The background: Dicke, Peebles, Roll, and Wilkinson named (registry), and one sentence that it is light left over from the hot early universe, cooled as the universe expanded. |
| Repeats | P4, T3, T4, P11, P5 | Slope argument kept once, before the Example, with the "sideways without tilting" image; cut from the Example. Einstein 1905 said once (in the photon paragraph). Paragraph before Math note 2 merged into one sentence at the end of the λT paragraph; Math note 2 moved into Derivation 13.1 right after 5(1 − e^−x) = x, first sentence dropped (a Math note inside a Derivation box: PDF/UA-2 still passes). P13.1 replaced (below). |
| Typed literals | N5, T19 | Alt texts, long descriptions and CSV headers formatted from T_SUN, T_BET, T_RIG, T_FIRAS, len(FIRAS), the computed peaks and the axis-limit variables; `s132-Tsun` from T_SUN with an assert. |
| Force of the beam | N4 | Power 1.00 mW (chosen), photon rate printed to three figures (3.19 × 10^15 s⁻¹); the force is computed from the printed rate and momentum, 3.3 × 10^−12 N, asserted equal to power/c at two figures. Text says it in words. |
| Other numbers | N3, N7, N8, N6 | 0.3% (one figure; both routes agree, asserted). Nitrogen at 298 K, 475 m/s, as Section 1.2 prints (asserted). Table 13.1 prints 502 (new key `s132-lm-sun-tab`); 502.0 stays in the text. Exit wavelength 1060 nm; Figure 13.3 curve starts at "about 0.15"; Figure 13.1 starts "almost zero at 150 nanometers" (asserted below 1% of the peak). |
| Wording | T1, T5, T6, T7, T18 | Two short lead sentences joined. "Therefore" 4 → 0 (hence, accordingly, or dropped). Orion sentence rewritten (Table 13.1 applies Wien's law to the Sun and two stars of Orion, one cooler and one hotter). "Thermal cameras". P and F removed: power and force in words in the text and the P13.5 solution. |
| Build | B2, B5 | Figure 13.3 labels attached by thin leader lines, "Planck's law, 2.725 K (line)" at the bare rising part of the line and "FIRAS data (circles)" at a point. Eq. 13.3 on two lines, one per equals sign (320 px check: see Builds). |

## Every flag

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | floor exponent gives a false bound | ratio printed as a value (root point) |
| S2 | accept | 1.13 × 10^−3 rounded down to a bound | as N2 |
| S3 | accept | 0.10 nm square is a tenth of an atom's area | 0.30 nm, about 54 min |
| S4 | accept | 0.05 eV margin is about 2 k_BT; "no electrons at any intensity" not secure | misconception uses near-infrared light at a chosen 1000 nm (1.24 eV) |
| S5 | accept | second law forbids the arising temperature difference, not heat flow at equal T | sentence as suggested |
| S6 | accept | electrons are not bound "to the surface" | "smallest energy needed to remove an electron from the metal" |
| S7 | accept | threshold read from the line depends on the contact potential, not the surface threshold on the apparatus | merged with T16 into one sentence |
| S8 | accept | lab blackbodies are colder | "The coldest blackbody in the sky" |
| S9 | accept | matches the registry and line 143 wording | "behaves as if it consisted of such packets" |
| S10 | accept | order of events unsourced | "Planck derived the law" |
| S11 | accept | Z is the atomic number in Part III | C13.1 solution writes the sum in words and in full |
| S12 | accept | 48 µm is on the mid/far border | "in the infrared" |
| S13 | accept | same as N6 | 0.15 |
| N1 | accept | root point | as S1 |
| N2 | accept | root point | as S2 |
| N3 | accept | one reliable figure | 0.3% |
| N4 | accept | printed results follow from printed inputs | rate to three figures, force from rate × momentum |
| N5 | accept | typed literals | formatted from variables |
| N6 | accept | descriptions misdescribe the plot | 1060 nm, 0.15, 150 nm |
| N7 | accept | same molecule, same temperature as 1.2 | 298 K, 475 m/s |
| N8 | accept | one precision per column | 502 in the table |
| N9 | accept | typed "three quarters" | prints the computed 0.771; unused keys dropped |
| N10 | defer | registry entry `history.millikan-h-1916` was added by the registry agent, not the writer; its note still says the contact-potential point was not read, while flags_registry N5 settles it (p. 380, 2.51 V) | none; for the editor-in-chief or the registry merge: apply flags_registry N5 to the entry. The text's sentence relies on it |
| N11 | accept | stale comments | P2 2700 K and 1.07 µm, lead 1.6, C2 13.3 µm (the N2 comment already read 2.21) |
| T1 | accept | two short sentences in a row | joined |
| T2 | accept | lead ends on stubs | two balanced sentences |
| T3 | accept | Einstein 1905 twice | first instance cut |
| T4 | accept | Math note repeated the paragraph and preceded its equation | root point |
| T5 | accept | "therefore" outnumbered his connectives | none left |
| T6 | accept | reads as a sky position | rewritten |
| T7 | accept | circumlocution | thermal cameras |
| T8 | accept | "not X but rather Y" against no real expectation; "faint" twice | as S8, second "faint" dropped |
| T9 | accept | agentless passive; registry names the authors | Dicke, Peebles, Roll, and Wilkinson |
| T10 | accept | short evaluative sentence | "Remarkably, the same law…" |
| T11 | accept | number above nine spelled out | $2^4=16$ times |
| T12 | accept | redundant | "near one millimeter" cut |
| T13 | accept | mechanical phrase | "where summing the geometric series is left to C13.1" |
| T14 | accept | main clause | reordered with S3 |
| T15 | accept | two names for one object | "(for us, a standing wave in the cavity)" |
| T16 | accept | three sentences of qualification | one sentence (with S7) |
| T17 | accept | table and figure open alike | table caption as suggested |
| T18 | accept | P, F not in notation; F is the Faraday constant | words; see notation below |
| T19 | accept | typed literals | as N5 |
| T20 | accept | "heat" for radiation | "infrared radiation than visible light" |
| P1 | accept | skipped step | shown |
| P2 | accept | 1 + x/2 needs the second-order term | Eq. 0.11 step |
| P3 | accept | eV_s = E_k,max unexplained | sentence citing 0.1 |
| P4 | accept | said twice | kept before the Example only |
| P5 | accept | repeats a Section 0.1 item | P13.1 is now the background at Penzias and Wilson's 4080 MHz: x = hν/k_BT = 0.072, mean energy 0.96 k_BT (Rayleigh–Jeans holds there), wavelength 7.35 cm; label `prc-ch13-pho-antenna` |
| P6 | accept in part | the background had no item | filled by the new P13.1; an item reading Einstein's line from two stopping potentials not added (it would need invented measurements; the Example and P13.4 practice the line) |
| P7 | accept | origin of the background unsaid | one sentence |
| P8 | accept in part | Figure 13.1 seemed to contradict "agrees at long wavelengths" | "far in the infrared beyond the range of Figure 13.1"; the 13 µm number not printed in the text, because it is C13.2's answer |
| P9 | accept | why the integral diverges | clause added |
| P10 | accept | x undefined in that paragraph | "so x = hc/λk_BT = 4.99" |
| P11 | accept | repeat | as T4 |
| P12 | accept | rules not tied to Section 0.2 | chain rule (Eq. 0.4), power rule, quotient rule of Section 0.2 |
| P13 | accept | could read as zero energy | "above its lowest level" |
| P14 | accept | direction of the shift unsaid | "toward long wavelengths" |
| P15 | accept | as T6 | as T6 |
| P16 | accept | "never twice" hard to decode | "no formula carries a loose 2π, as E = hω/2π would" |
| P17 | accept | Key idea 35 words, awkward | the checker's wording, 32 words |
| P18 | accept in part | the Example referred to a graph the reader cannot see | reworded ("The straight line through Millikan's stopping potentials…"); no fourth figure added |
| B1 | accept | as N2 | as N2 |
| B2 | accept | labels floated, told series apart by color only | leader lines and "(line)", "(circles)" |
| B3 | defer | book-wide habit of splitting inline chains at slashes and operators | none; the editor-in-chief decides for the book |
| B4 | defer | MathML reading of hc/λk_BT is a book-wide convention | none; the editor-in-chief decides for the book |
| B5 | accept | four lines for two equalities | two lines, ρ = (8π/λ⁴)⟨E⟩ = 8πhc/[λ⁵(e^{hc/λk_BT} − 1)]: the first two-line form (two products of fractions) was 335 px wide at a 320 px viewport, this one fits |

## Counts

| Checker | Accepted (in part) | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 13 | 0 | 0 |
| numbers | 10 | 0 | 1 (N10) |
| style | 20 | 0 | 0 |
| pedagogy | 18 (3 in part) | 0 | 0 |
| build | 3 | 0 | 2 (B3, B4) |

## Notation (for the chapter batch, `spec/notation.md` §9)

The writer's proposals stand (*ρ*(*λ*, *T*), *b*, *λ*<sub>max</sub>, *ν*<sub>max</sub>,
*T*<sub>eff</sub>, *Φ*, *ν*<sub>0</sub>, *λ*<sub>0</sub>, *E*<sub>k,max</sub>, *V*<sub>s</sub>, ⟨*E*⟩,
*ω*, generic *x*). Power and force are now written in words. If the chapter needs a symbol for the
power of a beam, I propose *P* (not used in Part III; it is the number of phases only in Section 7.4);
force needs no symbol here, and *F* stays the Faraday constant.

## Deferred questions for the editor-in-chief

1. N10: update `history.millikan-h-1916` with flags_registry N5 (p. 380, contact E.M.F. 2.51 V)
   before merge, since the text now says Millikan corrected his line for the contact potential.
2. B3, B4: book-wide conventions (inline splits at slashes and operators; MathML grouping of
   hc/λk_BT), not this section's to change.

## Builds

Final, 2026-11-14, from the sandbox:

- `compute/ch13/ch13_02.py` runs clean, all asserts pass; three figures rendered and looked at
  (Figure 13.3 labels with leader lines, no overlap).
- Print: `PASS ...\sandboxes\s132\book_print.pdf ua2` (the Math note nested in Derivation 13.1
  tags cleanly); no undefined references; `column_gaps.py --pages 9-14`: 0 columns over 10 percent.
- HTML: "Conversion complete: No obvious problems".
- axe, FILTER `/^(Ch13\.S2|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`: 19 pages, 76 runs,
  **0 violations**; only Chx1.html (front matter, known) is wider than 320 px. Own tab, closed;
  `axe.min.js` removed.
- `prose_stats.py`: 3,678 words, median sentence 21, 0 short openers, 1 colon (0.3 per 1,000), 0 short
  pairs.
