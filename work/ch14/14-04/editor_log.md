# Editor log: Section 14.4 Uncertainty, the postulates and Dirac notation

Editor agent (claude-opus-5-5), 2026-11-14/15, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Sandbox `sandboxes/s144`. Files changed: `src/ch14_04.tex`,
`src/ch14_04_practice.tex`, `src/ch14_04_solutions.tex`, `compute/ch14/ch14_04.py` (and its outputs
`compute/out/ch14_04.tex`, `figures/ch14_04_packets.{pdf,svg,csv}`). No registry entry added.

## Root fixes (several flags, one cause)

- **Confinement setup (S1, S2).** The text now says, where Δv ≥ ħ/(2mΔx) is introduced, that a
  particle confined to a length L has a position spread of at most L/2 (reached when it is found half
  the time at each end), so Δv ≥ ħ/(mL). The Worked example states that Δx = a₀ is the largest spread
  in a region 2a₀ across; P14.3 and P14.4 say that the spread is at most half the width; C14.3 takes
  5.0 fm as a radius, as the example takes the radius of an atom. New results: H₂ in a 1.0 nm pore
  32 m s⁻¹ (1.8% of the mean speed; conclusion unchanged); electron in 1.0 nm: Δp ≥ 1.1 × 10⁻²⁵
  kg m s⁻¹, energy ≥ 38 meV = 1.5 k_BT, and the solution now says that even this lower bound exceeds
  the thermal energy, so nanometer confinement matters for an electron at room temperature.
- **Vectors (B1, Y19–Y30).** Every Unicode bold italic letter replaced by `\vect{…}` (Math note 2,
  C14.2, its solution). Rebuilt: the PDF text and the print MathML now carry U+1D482/83/94 (bold
  italic; 34 occurrences), no U+1D41A/1B/2C.
- **Figures from chosen values (N1, N3, N6).** Every chosen value is defined once in the script and
  printed from that constant. Chosen inputs print with two figures (0.10 and 0.20 nm, as 14.2 prints
  σ; 1.0 µm; 1.0 nm; 5.0 fm), results from them with two figures, intermediates with one more. ħ
  prints as 1.055 × 10⁻³⁴ J s (N5, as 13.2 and 14.1), a₀ as 52.92 pm (N4, as 13.4). The script asserts
  that each printed result equals the exact one at its printed precision.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Δx = L understates the bound fourfold; conclusion wrong | L/2 rule stated in the text; P14.4 item, script and solution redone (1.5 k_BT, conclusion reversed) |
| S2 | accept | same setup flaw | P14.3 item and solution use Δx = L/2 (32 m s⁻¹, 1.8%) |
| S3 | accept | "decides" overclaims for non-commuting operators | "When two operators commute, the two observables can have sharp values at the same time" |
| S4 | accept | weights are amplitudes, not probabilities | "The squared magnitudes of their weights give the probability density …" |
| S5 | accept | v_rms squares speeds, not deviations | 1.2 cited only for squaring before averaging |
| S6 | accept | Δp/m is the velocity spread along x | "the spread of its velocity along x, which we call the spread of speed for short" |
| S7 | accept | "all failed" goes beyond the registry; 14.2's A look back says Bohr answered them one by one | "The thought experiments that Einstein devised to beat the limit were each answered by Bohr (Section 14.2)" |
| S8 | accept | P14.6 (a), (b) repeat 14.3's Worked example | P14.6 replaced (see P1) |
| N1 | accept | σ printed differently from 14.2 | 0.10/0.20 nm in text, caption, figure labels, CSV; peaks 4.0 and 2.0 per nm; spreads 0.53, 0.26 |
| N2 | accept | 10⁻⁹ m typed by hand | solutions use \val{s144-p3-dx} and \val{s144-p4-L} |
| N3 | accept | chosen values typed twice | constants DX_BB, SIG1/2, L_PORE, L_E, T_ROOM, DX_N, CA/CB; own keys for P14.4 and a shared s144-T |
| N4 | accept | a₀ precision differs from 13.4 | lead prints 52.92 pm |
| N5 | accept | orchestrator: ħ as 13.2 and 14.1 print it | 1.055 × 10⁻³⁴ J s throughout; results unchanged at printed precision except Δp in the example (9.968 × 10⁻²⁵) and its J energy (5.454 × 10⁻¹⁹) |
| N6 | accept | one-figure inputs gave 2 or 3 figures | two-figure inputs and results (see root fixes); baseball/Bohr factor kept at one figure ("about 5 × 10⁹") because the two-figure drift cannot carry two |
| N7 | accept | repeat of 14.3's example | as P1 |
| Y1 | accept | odd "held within the size" and long insertion | lead opens "If we take the size of an atom to be the Bohr radius, …, an electron confined to it …" |
| Y2 | accept | ambiguous "It … that … that" | "and the inequality in turn follows from something Section 14.3 observed but left unexplained, namely that …" |
| Y3 | accept | lead listed contents | replaced by claims: the difference is a constant that forbids sharp x and p together; the rules fit in one table; a shorthand exists |
| Y4 | accept | "since" offered one case as the reason for all | "Operators can behave in the same way; Section 14.3 found that …" |
| Y5 | accept | one-sentence paragraph | merged into the previous paragraph, shortened |
| Y6 | accept | dangling modifier | Math note sentence rebuilt around the written subtraction (with P6) |
| Y7 | accept | apposition read as the rule | "needs the product rule … and gives …" |
| Y8 | accept | overclaim | "and the uncertainty principle unfolds from this one line" |
| Y9 | accept | archaic inversion | "have no eigenfunction in common" |
| Y10 | accept | paragraph said one thing twice and held two ideas | repeat cut; squaring sentence moved next to the deviation it explains (with P2) |
| Y11 | accept | display ended with a comma before capital "Here"; "the same reasoning" | "The principle has a general form …; it ties the bound to the commutator, [Eq. 14.5] where …" |
| Y12 | accept | "whose" attached to the state | sentence rebuilt (with P8): expectation value iħ × ∫ψ*ψ dx = iħ; "Its absolute value is ħ" |
| Y13 | accept | vague opener | "The answer to the title's question is a spread of speeds, not a speed that the electron has." |
| Y14 | accept | idiom | sentence replaced by a citation of 13.4's mass (P10) |
| Y15 | accept | "times less than" | "smaller than the Bohr radius by a factor of about 5 × 10⁹" |
| Y16 | accept | tense | resolved by the S7 rewrite |
| Y17 | accept | two short sentences; vague | "so that it can be recognized in other books and papers; this book does not depend on it …" |
| Y18 | accept | dangling modifier | "In the vector picture, the operator turns …" |
| Y19–Y30 | accept (12) | Unicode bold vectors | \vect{a}, \vect{b}, \vect{s} in Math note 2, C14.2, its solution (root fix) |
| Y31 | accept | comma splice | "…are orthogonal, which means that the integral …" |
| Y32 | accept | near-match with a commercial heading | Rule 1: "The wavefunction, acceptable and normalized, contains all that can be predicted about the system" |
| Y33 | defer | serial comma in titles is a book-wide choice | none |
| P1 | accept | P14.6 repeated 14.3's state and numbers; no setting | P14.6 is now a helium atom in front of a crystal surface, ψ ∝ 3e^{ikx} + 1e^{−ikx} (chosen): P = 0.90/0.10, ⟨p⟩ = 0.80ħk, Δp = 0.60ħk |
| P2 | accept | step to ⟨A²⟩ − ⟨A⟩² missing; no standard deviation defined | (ΔA)² = ⟨(A − ⟨A⟩)²⟩ displayed, squaring explained, expansion in one line, then Eq. 14.3 |
| P3 | accept | re-derived 14.3's ⟨A⟩ = Σ|cₙ|²aₙ uncited; index m unexplained | paragraph now cites 14.3 for the result and explains the bra's own index m; the duplicate display dropped |
| P4 | accept | "rules work together" retold 14.3's example | two sentences citing 14.3's electron; only rule 5's point is new |
| P5 | accept | C14.1 needed an untaught scaled substitution; (c) repeated 14.3's item | u-integrals dropped; the student recognizes the normalization and ⟨x²⟩ = σ² (14.3); ⟨p⟩ = 0 given with a citation; solution shortened |
| P6 | accept | subtraction not written | the subtraction line is written in the Math note (split at relation signs) |
| P7 | accept | "the same reasoning" points to nothing | with Y11 |
| P8 | accept | two facts untraced | "(Section 14.3)" after "ψ is real"; ⟨iħ⟩ = iħ∫ψ*ψ dx spelled out |
| P9 | accept | molar value had no step | "multiplying the energy in joules by N_A = 6.0221 × 10²³ mol⁻¹ gives 328 kJ mol⁻¹" (computed from the printed J and N_A) |
| P10 | accept | 13.4 already gives the baseball's mass range | "With the mass that Section 13.4 took for the ball, m = 0.145 kg, …"; range keys removed |
| P11 | reject | optional coverage suggestion; the set (6 items, 3 challenges) is within the rule and P14.6 now has a setting | none |
| B1 | accept | bold upright in print | root fix; confirmed in PDF text and print MathML |
| B2 | accept | comma before capital "Here" | with Y11 |
| B3 | accept | stretched line in C14.1 | u-integrals gone; C14.1 reworded so the wavefunction sits in its own sentence; remaining badness 1122 (was 10000) |
| B4 | defer | book-level: zero-spaced bars in HTML would need a style-file macro | none |
| B5 | defer | book-level (post-processor marks section numbers as numeric); orchestrator: leave it | none |
| B6 | accept | σ upright in direct labels | labels written as mathtext $\sigma$ (Arial italic); figure rendered and inspected |

Counts: science 8 accepted, 0 rejected, 0 deferred; numbers 7/0/0; style 32/0/1; pedagogy 10/1/0;
build 4/0/2.

## Deferred questions for the editor-in-chief

1. Y33: serial comma in section titles book-wide ("Uncertainty, the postulates, and Dirac notation")?
2. B4: a `\braket`-style macro in the HTML binding so that ⟨ψ|Â|ψ⟩ and ⟨φ|ψ⟩ get the same bar
   spacing in the HTML edition (book-level).
3. B5: exempt section-reference cells from the numeric right-alignment in `postprocess_html.py`
   (book-level; Table 14.1's "Section" column).

The writer's notation proposals (commutator, ΔA as a spread, bra/ket/bracket, φ as `\phi`, vectors
via `\vect` in Math note 2 and C14.2, Δv) stand for the chapter reader's batch.

## Checks after editing
- Compute script rerun (all asserts pass); `si_comma_check.py`: 0 hits; figures rebuilt and Figure
  14.1 rendered and inspected (italic σ labels, 0.10/0.20 nm, clear of the curves).
- Print: veraPDF `PASS ...\sandboxes\s144\book_print.pdf ua2`; no undefined references; the two
  overfull boxes are in the Chapter 19 and 20 opener stubs; C14.1 badness now 1122 (was 10000);
  `column_gaps.py --pages 10-14`: 0 columns over 10 percent.
- HTML: "Conversion complete: No obvious problems"; vectors are U+1D482/83/94 in the HTML MathML,
  as in print.
- axe (`audit_all.js`, FILTER `/^(Ch14\.S4|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19
  pages, 76 runs, 0 violations; at 320 px only `Chx1.html` (front matter, known) is too wide.
- prose_stats: 2,907 words (was 2,830; target 3,200, range 2,560–3,840), median sentence 21,
  colons 0.7 per 1,000, short openers 4 (all tool artifacts: Worked example line, table caption,
  header, row), short pairs 0.
