# Editor log: Section 14.3 Operators and what a measurement returns

Editor, 2026-11-14. Prompt `work/prompts/editor_common_v4.md` plus the orchestrator's root-cause list.
Sandbox `sandboxes/s143`. Files edited: `src/ch14_03.tex`, `src/ch14_03_practice.tex`,
`src/ch14_03_solutions.tex`, `compute/ch14/ch14_03.py` (and the figures and `compute/out/ch14_03.tex`
it writes). No registry entry added or changed.

## Fixed at the root

- **Acceptability of free-particle eigenfunctions** (science S1, S2; pedagogy P4, P12). One statement,
  in "Functions that come back unchanged": e^{±ikx}, sin kx, and cos kx cannot be normalized over all
  x, and the book treats them, as 14.2 treats plane waves, as idealizations acceptable over any finite
  stretch. The same paragraph now cites 14.1 for "range for a free particle, list for a bound one"
  instead of restating it. The P14.1 solution follows: e^{3x} grows without limit and would give a
  negative kinetic energy, so it cannot describe a free particle; sin 2x is acceptable over any finite
  stretch. The Example's Method no longer repeats 14.2's wave-packet sentence.
- **Numbers rounded twice** (numbers N1–N3). ħ prints as 1.055e-34 J s, as in 13.2 and 14.1. The script
  now prints every result from full precision and asserts (`both`, `both_sci`) that the route from the
  printed inputs gives the same printed value. With ħ = 1.055, P14.2 at k = 4.00 nm⁻¹ and C14.3 at
  k = 10.0 nm⁻¹ failed that test, so the chosen values became 6.00 nm⁻¹ (P14.2: 6.33e-25 kg m s⁻¹,
  2.20e-19 J, 1.37 eV) and 9.50 nm⁻¹ (C14.3: ħk 1.002e-24, E1 5.51e-19 J = 3.44 eV, E2 13.8 eV,
  ⟨E⟩ 8.60 eV, ⟨p⟩²/2m_e 7.74 eV, E1/4 0.860 eV, so 8.60 − 7.74 = 0.86 matches). Example: ħk prints
  2.092e-24 (one guard figure), ⟨p⟩ = −5.86e-25 kg m s⁻¹.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | e^{ikx} called acceptable against 14.2 and the Derivation | Root fix above; "acceptable" dropped, idealization stated once |
| science S2 | accept | P14.1 solution rejected e^{3x} for a reason sin 2x shares | Solution: negative kinetic energy and growth for e^{3x}; sin 2x acceptable over a finite stretch |
| science S3 | accept | a lamp gives an incoherent mixture | P14.4: "in a vapor cell is prepared by a short laser pulse" |
| science S4 | accept | shared eigenvalues: probabilities add | Clause after Eq. 14.6; the Example's energy sentence now shows 0.36 + 0.64 = 1 |
| science S5 | accept | Copenhagen reading stated as fact | "quantum mechanics assigns it no single direction" |
| science S6 | accept | pointer promised a general result | "as C14.2 shows for the free particle" |
| science S7 | accept | true only for a low-pressure lamp | "low-pressure sodium lamp" |
| numbers N1 | accept | C14.3 rounded twice; 9.53 − 8.57 ≠ E1/4 | Root fix above (k = 9.50 nm⁻¹, asserts, E1/4 printed) |
| numbers N2 | accept | ⟨p⟩ from a rounded ħk | ħk with a guard figure; −5.86e-25 |
| numbers N3 | accept | ħ printed two ways in one chapter | 1.055e-34 J s, as 13.2 and 14.1 |
| numbers N4 | accept | 20 nm two figures, 400 nm² three | σ = 20.0 nm (chosen value) |
| numbers N5 | accept | units dropped in the eV to J step | 15.0 eV × 1.602e-19 J eV⁻¹ |
| numbers N6 | accept | axis ranges typed in the long description | XLIM, YLIM defined once and used in both |
| style S1 | accept | serial comma | "position, momentum, or energy" |
| style S2 | accept | serial comma | "position, momentum, or energy" |
| style S3 | accept | sentence opened with Eq.~\ref | "The rule of Eq. 14.6 turns …" |
| style S4 | accept | four sentences about the section | Rewritten as claims ("The theory produces the list and the odds in two separate steps", "All operators … act on a sum one term at a time", "… through a rule of quantum mechanics.", "One rule of quantum mechanics connects …") |
| style S5 | accept | "The operator of position is the position operator" | "Position has the position operator …, energy has …, and momentum has an operator p̂ that we construct below" |
| style S6 | accept | "… has a name" filler | "Real eigenvalues are guaranteed when the operator Â is Hermitian, that is, when" |
| style S7 | accept | operator defined three times | Math note 1 now starts from the notation (acts on the function to its right; hat as in 14.1); definition stays at \term |
| style S8 | accept | Math note 3 restated the definition | Note starts with the sin x, sin 2x example; adds that the conjugate changes nothing for real functions |
| style S9 | accept | "mixed wave" | Title: "What does a momentum measurement on a wave running both ways return?" |
| style S10 | accept | wave set against a particle | "A particle in the standing wave is thus not at rest but rather …" |
| style S11 | accept | two dangling participles | "When we insert …", "When we multiply … and integrate, …" |
| style S12 | accept | dangling modifier in P14.4 | "(a) Taking the 3s level as the zero of energy, what values can an energy measurement return …" |
| style S13 | accept | same as science S5 | Same change |
| style S14 | accept | "frequency" reads as ν | "in a fraction P_n of the measurements" |
| style S15 | accept | hard-to-parse contrast | "gives +ħk again; the probability 0.64 of finding −ħk no longer applies" |
| style S16 | accept | connectives | Two "therefore" became "hence" (sin kx; real eigenvalues); one new "hence" in the coefficient step |
| style S17 | accept | caption finding loose | "The positive and negative areas of the product of two orthogonal functions cancel." |
| style S18 | accept | two ideas in one paragraph | New paragraph at "The momentum eigenfunctions …" |
| style S19 | accept | elliptical "does not" | "The list belongs to the atom, but quantum mechanics predicts only the odds of which entry a given atom yields." (own wording; the suggested "not fixed in advance" is interpretive) |
| style S20 | accept | colon chain in P14.1 solution | Colons replaced by ", so it is …" |
| pedagogy P1 | accept | coefficient and normalization steps in words only | Both displayed as aligned lines; rules named (integral of a sum, constants out, orthonormality, c*c = \|c\|²) |
| pedagogy P2 | accept | origin of 25L | "The integral of \|ψ\|² over the stretch is then 9L + 16L = 25L, because the cross terms integrate to zero" (values through \val) |
| pedagogy P3 | accept | sin kx decomposition repeats 14.1 | Cites 14.1's decomposition in a clause; display and the 13.1 restatement dropped; probabilities and ⟨p⟩ = 0 kept |
| pedagogy P4 | accept | continuous range vs list repeats 14.1 | One sentence citing 14.1 (merged with the S1 root fix) |
| pedagogy P5 | accept | density cannot show motion: 14.2's finding | Opens by citing 14.2; "the difference lies in how the wavefunction changes" dropped |
| pedagogy P6 | accept | Hamiltonian recipe and hat repeat 14.1 | Math note: "The Hamiltonian is a recipe of the same kind"; hat "as in Section 14.1" |
| pedagogy P7 | accept | Hermitian → real ⟨A⟩ step missing | Right side is the conjugate of the left (conjugate of an integral is the integral of the conjugate) |
| pedagogy P8 | accept | ψ* not written | ψ* = N*(3e^{−ikx} + 4e^{ikx}) before the display |
| pedagogy P9 | accept | ħ not printed in the Example | "with ħ = 1.055 × 10⁻³⁴ J s the wavenumber is k = ħk/ħ = 19.8 nm⁻¹" |
| pedagogy P10 | accept | J undefined; ambiguous "from the 3s level" | "the higher of the two 3p levels"; zero of energy stated (with S12) |
| pedagogy P11 | accept | P14.7 closing question unclear | "Explain also why, for a real ψ, the requirement that ⟨p⟩ be real already forces ⟨p⟩ = 0." |
| pedagogy P12 | accept | same as science S2 | Same change |
| pedagogy P13 | accept | w hard to find in P14.6 | Hint names −σ² exp(−x²/2σ²) and its slope |
| pedagogy P14 | accept | no item finds c_n by the overlap integral | New P14.4 `prc-ch14-ope-overlap` (Math skill): cos kx over a stretch L, c± = 2^(−1/2) = 0.707 by the overlap, probabilities 0.5; full solution; sympy check in the script. Practice items now 8 |
| pedagogy P15 | accept | lead opened with an announcement | Same change as style S4 |
| pedagogy P16 | accept | same as science S6 | Same change |
| pedagogy P17 | accept | same as style S9 | Same change |
| build B1 | accept | lobe labels touched the curve | Labels centered low in each lobe (\|y\| = 0.17, midpoint of the stretch above that height), 7 pt; rendered and checked |
| build B2 | accept | ħ upright next to italic k | ħk set in Arial Italic (mathtext \mathit; Arial Italic has U+0127) in the label and axis title |
| build B3 | accept | CSV minus signs differ | Outcomes CSV in ASCII hyphen-minus; a Note column holds "possible outcome" and "expectation value, not an outcome" |
| build B4 | accept | "eigenfunc-tions" hyphenated in the title | Derivation retitled "Real eigenvalues, orthogonal states" (fits one line; "\mbox" kept the word whole but stretched the line) |

**Counts.** Science 7 accepted. Numbers 6 accepted. Style 20 accepted. Pedagogy 17 accepted.
Build 4 accepted. None rejected, none deferred.

## Other edits

- One new serial comma ("e^{±ikx}, sin kx, and cos kx") in the new acceptability sentence.
- Labels unchanged except the new `prc-ch14-ope-overlap`; P14.5 to P14.8 renumber, all references by \ref.

## Checks after editing

- `python -I compute/ch14/ch14_03.py`: all asserts pass. `si_comma_check.py`: 0 hits.
- `build_figures.ps1`, `build_print.ps1`: no undefined references; veraPDF PASS (ua2).
- `column_gaps.py --pages 10-16`: 0 columns over 10 percent.
- prose_stats: see the report.
- First HTML audit after editing found Ch14.S3.html 333 px wide at 320 px: the new coefficient
  display (left side and sum on one line). Re-set with the left side on its own line; rebuilt.
- Final: `build_html.ps1` "Conversion complete: No obvious problems"; axe (own tab, FILTER
  `/^(Ch14\.S3|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs, 0 violations;
  only Chx1.html (front matter, known) wider than 320 px. axe.min.js removed, tab closed.
- veraPDF PASS (ua2) on the final print build; column_gaps (pages 10-16) 0 over 10 percent.
- prose_stats: 3,612 words, median 21, 2.5 short sentences per 1k, 1 short opener ("The coefficients
  of the superposition follow from orthogonality."), 0.6 colons per 1k.
