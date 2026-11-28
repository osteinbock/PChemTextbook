# Editor log: Section 20.2 π electrons: delocalization and aromaticity

Editor agent (claude-opus-5-5), 2026-11-15, prompt editor_common_v4 plus the orchestrator's points to
fix at the root. Sandbox `sandboxes/s202`. Files edited: `src/ch20_02.tex`, `src/ch20_02_practice.tex`,
`src/ch20_02_solutions.tex`, `compute/ch20/ch20_02.py` (now 109 values; figures and CSV regenerated).
The writer note is left as written (its "half a bond" claim is superseded by the text).

## Root fixes (several checkers, one cause)

- **Box length** (S1, N1, P1, style S2): the box of N + 1 bond lengths reaches one full bond length
  beyond each end carbon; the text now says so and names it as the box Section 15.1 used for
  β-carotene. "Section 15.1 may choose another length" deleted (S2, N2, P2, style S3).
- **HOMO and LUMO** are 15.1's terms: LUMO no longer `\term`ed, both cited to 15.1; only the
  HOMO–LUMO gap is termed here (S10, N7, P3, style S4).
- **Bond alternation** cited to 15.1 as the reason for β-carotene's open gap, without "most likely"
  (S9, N2 aside, P4, style S5).
- **Determinants**: eigenvalues are where the determinant vanishes; butadiene's zeros are sign
  changes, a degenerate level touches zero without changing sign (S3); long description "At each
  zero the determinant changes sign" (S4); caption now "det(H − E1) divided by β⁴, which is the
  reduced determinant of Eq. 20.3" (S5, P6); the text says why dividing every row by β is allowed
  (divides the determinant by β^N, zeros unchanged) and that (α − E)/β = −x (P6); the two 3 × 3
  determinants of the butadiene expansion are shown and evaluated, and the quadratic formula is named
  (P5).
- **Figure 20.1 labels**: all four root labels centered under their zeros, below the curve's dips,
  with thin dotted drop lines; −1.618 is clear of the axis and the inner labels are apart (S6, N6,
  B1, B2, style S9). Rendered and inspected.
- **Numbers**: β-carotene's gap from the printed 0.273 and 75.2 with no rounded intermediate, 0.213 eV
  (N3); the µm value no longer printed (caution paragraph cut). Spectroscopic |β| computed as 972
  (N4) but no longer printed. Ratios 3.1 and 13 from the printed eV values. Chain-of-22 row at three
  decimals, 27.307 and 5.307 (N8). Roots in the long description from the script (N9, B3). 150.4
  kJ/mol kept (matches Section 3.2).
- **Antiaromatic** (P10, S14): defined by 4, 8, 12, … electrons (in words, so the n of 4n never meets
  the defined n of 4n + 2), an open shell, and a π energy above the open chain; Table 20.1's
  comparison now in the text (cyclobutadiene 0.472|β| above butadiene; benzene 1.012|β| below
  hexatriene, new key `s202-bz-ht`). Aromatic defined by the closed shell and a π energy below the open
  chain. The eight-ring paragraph no longer calls the planar eight-ring antiaromatic; it is "not
  aromatic" (open shell), so the contradiction is gone.
- **Table 20.1** now `table*` (full width) so the headers can carry words and units:
  "Delocalization energy/|β|", "HOMO–LUMO gap/|β|"; row "β-Carotene chain"; caption: "Per carbon,
  delocalization lowers the π energy of benzene more than that of any chain …" (style S6, S7, B6).
- **Practice**: new P20.3 (Math skill) locates hexatriene's HOMO root by two bisection steps and asks
  which listing line changes (P9); P20.5(a) now finds hexatriene's levels from Eq. 20.5 and checks
  against Table 20.1 (P8); P20.6 moved to octatetraene and decapentaene (N = 8, 10) with the box
  comparison (P8). Solutions and script functions added; answers from the script.
- **Listing**: kept; "# E = alpha + x*beta" moved to its own comment line (its aligned form would be
  43 characters, too wide at 320 px); `\interlinepenalty=10000` keeps the nine lines on one page (the
  first rebuild split it across pages 11–12).

## Flag decisions

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | N + 1 bond lengths reach one bond beyond each end | "one bond length beyond each end carbon, the box that Section 15.1 used for β-carotene" |
| science S2 | accept | 15.1 is final with the same box | stale hedge deleted |
| science S3 | accept | degenerate roots touch zero | "vanishes"; sign-change and touching sentence |
| science S4 | accept | long description wrong | "At each zero the determinant changes sign." |
| science S5 | accept | double division by β⁴ | caption rewritten |
| science S6 | accept | label on the axis | labels centered under zeros with drop lines |
| science S7 | accept | half the story | middle link: lowest orbital bonding, second antibonding cancels part |
| science S8 | accept | N + 1 values for even N | "m takes N integer values … for even N the last is m = N/2, the same orbital as −N/2"; solution C20.1 too |
| science S9 | accept | 15.1 states it flat | cite 15.1, no "most likely" |
| science S10 | accept | 15.1 terms LUMO | LUMO plain, cited to 15.1 |
| science S11 | accept | β is fitted | "fixed by benzene's extra stability, the model explains …" |
| science S12 | accept | cheap completion | sentence on σ-bond changes the Worked example set aside |
| science S13 | accept | rate not reliable | "the direction of the trends with size" |
| science S14 | accept | two different n | antiaromatic count stated in words (4, 8, 12, …) |
| science S15 | accept | a bond puts 1 in two places | "puts a 1 in row j, column k and in row k, column j" |
| science S16 | accept (partly) | χ_j kept, since φ is the azimuth in C20.1 and 20.3 also writes χ_j; clause added | "that section wrote the atomic orbitals as φ"; chapter reader to settle one symbol |
| numbers N1 | accept | as S1 | as S1 |
| numbers N2 | accept | as S2 | as S2 |
| numbers N3 | accept | unprinted intermediate | 0.213 eV from unrounded product; µm value no longer printed |
| numbers N4 | accept | unprinted intermediate | script gives 972; value no longer printed after the cut |
| numbers N5 | accept | cyclobutadiene's 0 | "smallest gap of the chains" |
| numbers N6 | accept | as S6 | as S6 |
| numbers N7 | accept | as S10 | as S10 |
| numbers N8 | accept | consistent decimals | 27.307, 5.307 |
| numbers N9 | accept | typed roots | formatted from x4 |
| numbers N10 | accept | as S8, in the solution | solution C20.1(b) |
| style S1 | accept | 16.1 writes φ as \varphi | C20.1 uses \varphi |
| style S2 | accept | as science S1 | as science S1 |
| style S3 | accept | as science S2 | as science S2 |
| style S4 | accept | as science S10 | as science S10 |
| style S5 | accept | as science S9 | as science S9 |
| style S6 | accept | caption contradicted its table | "Per carbon, delocalization lowers the π energy of benzene more than that of any chain" |
| style S7 | accept | headers need words and units | full-width table, new headers, row "β-Carotene chain" |
| style S8 | accept | comma splice | ", but four do not" |
| style S9 | accept | as science S6 | as science S6 |
| style S10 | accept | serial comma | added in about 15 places (text, practice, solutions, long descriptions) |
| style S11 | accept | anthropomorphic | "would distort or react rather than stay square" |
| style S12 | accept | registry wording | "This is a prediction, with no measured value to compare." (text and solution) |
| style S13 | accept | 14 numbers in one paragraph | kept 1.56 eV, 795 nm, 254.8 nm, 4.87 eV, 3.1, 0.213 eV, 2.75 eV, 13; cut 75.2 (cited to the Example), 150.4, 5.84 µm, 235, 971, 4.1 |
| style S14 | accept | ambiguous "4.1 times more again" | sentence cut with S13 |
| style S15 | accept | list blurred the close | "The Hückel model reliably gives patterns rather than absolute energies: …" |
| style S16 | accept | bond/bonds tangle | "so it is bonding between every pair of neighbors"; middle-link sentences |
| style S17 | accept | insertion | "The model treats cyclobutadiene as a planar square ring …" |
| style S18 | accept | comma chain in the Math note | "The first entry is the sum of the products of each number in the first row with the matching entry of the column" |
| style S19 | accept | unclear contrast | "Lifting an electron … changes the repulsion … much more than a comparison of two ground states does" |
| style S20 | accept | as science S11 | as science S11 |
| style S21 | defer | book-level CSS and an embedded monospace font, not the section's files | none (coordinator) |
| style S22 | accept | small listing points | "NumPy"; "fits in a few lines, in which"; Python counts from 0 in the next sentence; comment on its own line |
| style S23 | defer | recording \mathbf{1} as the one exception to \vect needs a notation.md entry (editor-in-chief) | none; \mathbf{1} kept |
| style S24 | accept | insertion before the verb | "so we write Ec as E1c, …, and obtain …" |
| style S25 | accept | question then punch line | "This is not the resonance integral of H₂⁺ …, although a student might expect it to be." |
| style S26 | accept | two Math notes | "expanded along its first row, as for butadiene" |
| style S27 | accept | idioms | "it is convenient to"; "decides which rings are aromatic" |
| style S28 | accept | levels twice | "Chains have a formula of their own; for a chain of N carbons the Hückel levels are" |
| style S29 | accept | said twice | later node sentence deleted |
| style S30 | accept | subject–verb fit | "With another N, or with a bond added …, the same lines treat any chain or ring" |
| style S31 | accept | unclear | "in the two places off the diagonal" |
| pedagogy P1 | accept | as science S1 | as science S1 |
| pedagogy P2 | accept | as science S2 | as science S2 |
| pedagogy P3 | accept | as science S10 | as science S10 |
| pedagogy P4 | accept | as science S9 | as science S9 |
| pedagogy P5 | accept | minors not shown | display of the expansion with both 3 × 3 determinants, their values, quadratic formula named |
| pedagogy P6 | accept | row division and −x unexplained | sentence added; caption fixed |
| pedagogy P7 | accept | bisection taught in 1.4 | "the bisection of Section 1.4" |
| pedagogy P8 | accept | answers printed in the text | P20.5(a) via Eq. 20.5; P20.6 on N = 8 and 10 |
| pedagogy P9 | accept | numerical eigenvalues untrained | new P20.3 (bisection on hexatriene's determinant, listing line) |
| pedagogy P10 | accept | antiaromatic by open shell alone read as a contradiction | definitions via the open chain (Table 20.1), eight-ring "not aromatic" |
| pedagogy P11 | accept | cheap links | "which that section calls resonance" (19.1); "delocalized orbitals (Section 20.1)" |
| pedagogy P12 | accept | one-line check | m = 0 row check after Eq. 20.4 |
| pedagogy P13 | accept | as science S8 | as science S8 |
| pedagogy P14 | accept | coefficients not reproducible | recursion c₂ = xc₁, c₃ = xc₂ − c₁, c₄ = xc₃ − c₂ and normalization |
| pedagogy P15 | accept | reason for E1 | "Only a matrix can be subtracted from a matrix" |
| pedagogy P16 | accept | opposite axis conventions | Figure 20.2 caption: "so that the axis is −x of Figure 20.1" |
| pedagogy P17 | accept (partly) | dense numbers | numbers cut as style S13; no extra table; the 16.1 clause on splitting kept, no new 16.1 comparison |
| pedagogy P18 | reject | the 4n + 2 rule is also trained by C20.1(c) and the new antiaromatic text; a gap-to-wavelength item would repeat the text's caution; set already has seven items | none |
| pedagogy P19 | accept (partly) | as science S16 | as science S16 |
| pedagogy P20 | accept | Python counts from 0 | clause naming M[0, N − 1] and M[N − 1, 0] |
| build B1 | accept | label on the axis | as science S6 |
| build B2 | accept | inner labels 3 px apart | as science S6 |
| build B3 | accept | typed roots | as numbers N9 |
| build B4 | defer | print MathML of \mathbf{1}: style-file/luamml, book-level | none |
| build B5 | reject | data tables may scroll at 320 px (WCAG 1.4.10 exemption, axe clean); B6's word headers make the table wider, and they matter more | none in HTML; print now full width |
| build B6 | accept | headers need words and units | as style S7 |
| build B7 | accept | PDF older than figures | print rebuilt after all changes |
| build B8 | defer | chapter band overfull in ch20_opener.tex, book-level | none |
| build B9 | defer | typewriter font in HTML CSS, book-level | none |
| build B10 | accept | ASCII CSV headers | "x = (E − α)/β", "Determinant/β⁴ = x⁴ − 3x² + 1", "(E − α)/|β|" |
| build B11 | defer | HTML title's mathematical π, postprocess step, book-level | none |
| build B12 | defer | decimal split in print MathML, book-level | none |

Counts: science 16 accepted; numbers 10 accepted; style 29 accepted, 2 deferred; pedagogy 19
accepted, 1 rejected; build 6 accepted, 1 rejected, 5 deferred.

## Deferred questions

1. Notation (style S23): record in `spec/notation.md` §1 that the unit matrix is a bold upright
   **1** (`\mathbf{1}`), the one exception to `\vect` (Unicode has no bold italic digits)? Together
   with the writer's proposals for α, β, ***H***, ***c***, *x* = (*E* − *α*)/*β*, *E*<sub>π</sub>, *N*,
   *n*, *m*, χ<sub>*j*</sub>.
2. χ<sub>*j*</sub> (20.2, 20.3) against φ (19.1, 19.2) for an atomic orbital: one symbol for Chapter 20
   (chapter reader). 20.2 keeps χ<sub>*j*</sub>, because its Challenge C20.1 uses φ as 16.1's azimuth.
3. Book-level (style-file owner): monospace font for `pre` and `\texttt` in HTML (style S21, B9);
   `\mathbf{1}` and decimal numbers in the print MathML (B4, B12); chapter band overfull (B8); the
   mathematical π in the HTML title (B11).

## Builds and checks

- Compute script rerun (109 values; all assertions pass); `si_comma_check`: 0 hits.
- Figures rebuilt and inspected (Figure 20.1 labels clear of the axis and of each other).
- Print: `PASS …\sandboxes\s202\book_print.pdf ua2`; only the two known chapter-opener overfull
  boxes; `column_gaps.py` on pages 16–20: 0 columns with a gap over 10 percent. The listing stays on one
  page; Table 20.1 prints full width at the top of the section's last page.
- HTML: "Conversion complete: No obvious problems"; no `ltx_ERROR` in Ch20.S2.html.
- Axe (FILTER `/^(Ch20\.S2|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs at 320 and
  1000 px, details closed and open): 0 violations; 320 px overflow only on Chx1.html (known).
- prose_stats: 3,430 words (target 3,200 ± 20 percent), median sentence 22, 9 short sentences
  (2.6 per 1k), 1 short opener, 4 colons (1.2 per 1k), no short pairs.
