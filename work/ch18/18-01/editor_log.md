# Editor log: Section 18.1 Variation and perturbation: two ways to approximate

Editor agent (claude-opus-5-5), 2026-11-15. Prompt `work/prompts/editor_common_v4.md` plus the orchestrator's
points to fix at the root. Sandbox `sandboxes/s181`. Files changed: `src/ch18_01.tex`, `src/ch18_01_practice.tex`,
`src/ch18_01_solutions.tex`, `compute/ch18/ch18_01.py` (and its outputs: `compute/out/ch18_01.tex`,
`figures/ch18_01_energy.{pdf,svg,csv}`).

## Root causes fixed once

- **"No bound" contradiction** (science S2, style S6, pedagogy P5): the text keeps its correct statement that
  E0(0) + E0(1) is a trial energy; "Which method when" now says "apart from the first-order energy of the ground
  state it gives no bound".
- **Repeats of earlier sections** (science S1, S6; pedagogy P1, P2, P6): 17.1's compromise is named as an earlier
  variational calculation in "The best member of a family"; the Your turn is now the Gaussian for Li2+ (Z = 3,
  15.1% high, the same as for hydrogen); Derivation 18.1 cites 14.3 for the numerator and denominator sums and keeps
  only the weighted average and the inequality; C18.1 replaced (linear term in a field, see P6).
- **Practice settings** (P7): P18.1 is now a diatomic molecule's vibration (reduced mass μ, as 15.3 writes it),
  P18.4 the hydrogen atom (best Gaussian against e^(−r/2a0)), P18.5 a π electron in a chain with a step over the
  last quarter, C18.1 a polar diatomic bond in a field.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | Your turn repeated 17.1's compromise | cite 17.1 in "The best member of a family"; new Your turn (Li2+ Gaussian, values s181-yt-*); figure paragraph points to 17.1's exponentials |
| science S2 | accept | contradicted the section's own first-order bound | "apart from the first-order energy of the ground state it gives no bound" |
| science S3 | accept | criterion switched from \|H12\| to ΔV | one measure, \|H12\| against E2 − E1; ΔV = 10 E1 has 0.60 of it (s181-c3b-gap); C18.3 solution (b) the same, with 0.060 for ΔV = E1 |
| science S4 | accept | Eq. 18.5 needs a nondegenerate level | clause "For a nondegenerate level, one that no other unperturbed level shares, as every level of the box and of the oscillator is" |
| science S5 | accept | E+ is the maximum over the coefficients | sentence: both roots satisfy the secular equations, at the lowest (E−) and highest (E+) energy of the combination |
| science S6 | accept | Derivation re-derived 14.3 | see P2 |
| science S7 | accept | c2/c1 from a one-figure difference | see N4 |
| numbers N1 | accept | 0.73% did not follow from printed 1.500 and 1.489 | fopct computed from printed values: 0.74% (and 18% for 10 E1) |
| numbers N2 | accept | shifts typed as strings | P18.3 ΔV from e·U and shift ΔV/2 computed; P18.5 rewritten with computed probabilities and shifts; p2-L, p3-L from the inputs |
| numbers N3 | accept | excess figures in P18.2 | E1 = 6.02e−20 J, e = 1.602e−19 C, 0.376 eV, 0.381 eV, gap (10/π² − 1)E1 = 0.01321 × 0.376 eV = 4.97 meV, all from printed values |
| numbers N4 | accept | P18.6 ratio and C18.2 percent carried excess figures | P18.6(b) keeps E− = −0.80 − 0.472 = −1.272 eV, c2/c1 = 0.29 (asserted equal to the unrounded value); C18.2 prints E and π²/2 to seven figures (4.934875, 4.934802), 0.0015% |
| numbers N5 | accept | figure label at two precisions | annotation −0.4244 at 0.2829; label moved left to clear the curve |
| numbers N6 | accept | 1.9574E1 reads as an exponent | \val{…}\,E_1 throughout text, practice and solutions |
| numbers N7 | accept | −0.6 and 0.00 tick labels touched | y ticks −0.4 to 0.2, x ticks 0, 0.5, 1.0, 1.5 |
| style S1 | accept | serial commas | added in the eight lists named (text, P18.6, C18.2) and in new lists |
| style S2 | accept | "improves it by lowering it" | "so any change of the function that lowers it is an improvement" |
| style S3 | accept | "for a reason of shape" | "because the Gaussian has the wrong shape in two places" |
| style S4 | accept | "the exponentials of the Your turn" | "the exponentials e^(−r/a) of Section 17.1, which contain the exact function" |
| style S5 | accept | packet wording printed | "The transition energy changes only through the second-order correction, which comes from the mixing …" |
| style S6 | accept | same as science S2 | see above |
| style S7 | accept | two-sentence paragraph, misleading clause | sloped-box paragraphs rebuilt with P4: diagonal elements, then off-diagonal and ψ3 |
| style S8 | accept | insertion between verb and object | "Besides the ½k_f x² of Section 15.3, its potential energy contains …" |
| style S9 | accept | word order | "whereas an even term, proportional to x⁴, already shifts them in first order" |
| style S10 | accept | "shrinks" twice | sentences joined, "falls with the square" |
| style S11 | accept | announcing sentence | "In words, any trial function …" |
| style S12 | accept | repeat of the measurement reading | last sentence of Derivation 18.1 cut |
| style S13 | accept | "accordingly" for arithmetic | "which gives H11 = …" |
| style S14 | accept | same as N6 | thin spaces |
| style S15 | accept | relative clause inside a list | T_ij and S_ij defined together, integration by parts after the semicolon |
| style S16 | defer | notation question for the editor-in-chief | S_ij (overlap of two nonorthogonal polynomials) in C18.2: notation.md §5 lists S as the overlap integral in Part III, the packet reserves overlap for 19.2 |
| pedagogy P1 | accept | reused 17.1 case | see science S1 |
| pedagogy P2 | accept | Derivation re-derived 14.3's sums | cites Section 14.3 for both integrals (with Ĥ for Â, E_n for a_n; its steps need no normalized function), keeps the weighted average, subtraction and equality; final sentence cut; cited by section label only, because 14.3's equation labels are placeholders in the short sandbox |
| pedagogy P3 | accept | elimination and standard form missing | displayed H12 + (H22 − E)(E − H11)/H12 = 0, the sign step, the standard form E² − (H11 + H22)E + H11H22 − H12² = 0, and the identity under the square root |
| pedagogy P4 | accept | x/L − ½ vs x/L | x/L split into ½ (normalization or orthogonality) and the odd part; cites 15.1 for the symmetric \|ψn\|² and 15.3's even/odd rule |
| pedagogy P5 | accept | same as science S2 | see above |
| pedagogy P6 | accept | C18.1 answered in the text | new C18.1 (chl-ch18-app-linear): oscillator in a field with −k_f x0 x; zero first order by parity (15.3's zero mean displacement), exact shift −½k_f x0² by completing the square, entirely second order, transitions unchanged |
| pedagogy P7 | accept | no chemical or atomic setting | P18.1 diatomic vibration; P18.4 hydrogen atom (−0.4244 E_h Gaussian against −0.375 E_h for e^(−r/2a0), 15.1% and 25% high); P18.5 conjugated chain with a step over the last quarter (P1 = 0.0908, P2 = 0.25, shifts 4.54 and 12.5 meV, transition +7.96 meV); C18.1 polar bond in a field |
| pedagogy P8 | accept | "or size" contradicted by the mean distance | "a good density or dipole moment"; the mean-distance sentence stays |
| pedagogy P9 | accept | two algebra steps skipped | first and second terms written with α a0², and "multiplying by α^(1/2), and dividing by 3a0²/2" |
| pedagogy P10 | accept | expansion of the square skipped | inline x²(L − x)² = L²x² − 2Lx³ + x⁴ before the display |
| pedagogy P11 | accept in part | E and c2/c1 unclear | "for the trial energy E of the combination"; the equations fix only c2/c1, normalization sets the size; E+ as the maximum (science S5); no fourth Math note (0.2's partial derivatives cited, box budget) |
| pedagogy P12 | accept | the factor 4 left implicit | "close to the factor 2² = 4 that a square predicts" (from the script) |
| pedagogy P13 | accept | Math note came a paragraph late | Math note moved to right after "corrections of increasing order" |
| pedagogy P14 | accept | parity argument retold without citation | cites 15.3 and names it as the argument for the zero mean displacement |
| pedagogy P15 | accept | two-level formula from nowhere | one clause: it is the lower root of Eq. 18.4 for small H12, by the linear approximation of the square root |
| pedagogy P16 | reject | optional second figure; the packet prefers a sentence, and the cusp and tail sentences carry the point | none |
| pedagogy P17 | defer | same notation question as style S16 | none |
| build B1 | accept | caret notation in CSV header and long description | "Exponent, α a₀²", "E/Eₕ" in the CSV header and the long description |
| build B2 | accept | same as N5 | see N5 |
| build B3 | accept | same as N7 | see N7 |
| build B4 | accept | capitalized index entry | "In \term{perturbation theory}, each level is then written as …" |
| build B5 | accept | stretched line in the Derivation | the sentence went with P2; no underfull box in the section after the rebuild |
| build B6 | accept | print PDF older than the style file | print rebuilt after the edits |

Counts: science 7 accepted; numbers 7 accepted; style 15 accepted, 1 deferred; pedagogy 15 accepted, 1 rejected,
1 deferred; build 6 accepted.

## Deferred to the editor-in-chief

1. **S_ij in C18.2** (style S16, pedagogy P17): keep S_ij for the integrals of two nonorthogonal polynomials
   (notation.md §5: S is the overlap integral in Part III), or leave S to Section 19.2 and list the three integrals
   without a symbol, as the packet's collision note asks.

## Symbols for the Chapter 18 batch (notation.md §9), added by the editor

- *x*₀ in C18.1, a constant length proportional to the field (the shift of the oscillator's minimum); challenge only.
- *P*_n in the P18.5 solution, the probability of finding the electron in the last quarter (14.3's *P*_n for a probability).
- *Z* = 3 for Li²⁺ in the Your turn (atomic number, notation.md §5).

## Checks after editing (2026-11-15)

- Compute script runs; every \val key used is defined and none is unused; `tools/si_comma_check.py`: 0 hits.
- Figure rendered and inspected: label clear of the curve, no tick labels at the corner.
- `build_print.ps1`: veraPDF PASS (ua2); no undefined references; no overfull or underfull box in the section
  (the only overfull boxes are in the Chapter 19 and 20 opener stubs). Section on PDF pages 14–17, practice and
  challenges pages 18–19, solutions page 22. `tools/column_gaps.py --pages 14-19`: 0 columns over 10%.
- prose_stats: 3,357 words, median sentence 20, 6 short sentences (1.8 per 1,000), 0 short paragraph openers,
  2 colons (0.6 per 1,000).
- `build_html.ps1`: "Conversion complete: No obvious problems". First axe run: 0 violations, but Ch18.S1 was
  wider than 320 px because of the new standard-form display of the quadratic; it is now two aligned lines.
  After rebuilding print (veraPDF PASS ua2, no undefined references, column gaps 0) and HTML, axe
  (`tools/axe/audit_all.js`, FILTER `/^(Ch18\.S1|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs,
  0 violations; at 320 px only Chx1.html (known front-matter page) is too wide. axe.min.js removed afterward.
