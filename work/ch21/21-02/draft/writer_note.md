# Writer note: Section 21.2 Representations and character tables

Writer agent, 2026-11-15. Prompt: `work/prompts/writer_common_v4.md` + `work/prompts/writer_part4_2026-11-15.md`;
packet `work/ch21/21-02/packet.md`; sandbox `sandboxes/s212`.

## Storyline (written before drafting)

- **Question.** Where do the labels 1b1 and 3a1 that Section 20.1 gave water's orbitals come from, and what does a
  label say about an orbital?
- **Answer.** Each symmetry operation acts on a set of functions as a matrix; the traces of those matrices, the
  characters, sort every function into a few symmetry species, the rows of the group's character table, and the
  reduction formula finds the species in any set of functions. For oxygen's 2p orbitals it gives a1 + b1 + b2, the
  letters of 20.1's names.
- **Entry: the result itself.** 20.1's labels are the names of rows in a table with four columns, one per operation
  of water; a b1 orbital is reversed by the half turn and by the molecular plane and kept by the other plane. By the
  end of the first page the reader knows that the section builds that table from the operations and reads the labels
  from it. (21.1 opens with a puzzle, 21.3 with a count.)
- **Steps, one subsection each.**
  1. *Operations as matrices*: oxygen's 2p orbitals under E, C2 and the two planes (Figure 1); a diagonal 3 x 3
     matrix per operation; the product of two matrices is the matrix of two operations in a row (Math note 1);
     representation and basis.
  2. *Keeping only the trace*: the character (Math note 2: the trace survives a change of basis, shown on a second
     basis of water whose C2 matrix is not diagonal); classes, with ammonia's three planes; Quick example, the C3
     rotation acting on (x, y, z).
  3. *Reading a character table*: Tables 1 and 2 (C2v, C3v), irreducible representations and species, A, B, E, T,
     the subscripts and primes, the dimension, why E pairs exist and are degenerate, the totally symmetric species,
     the x, y, z, rotation and quadratic columns; orthogonality checked by the script; the misconception about E.
  4. *Taking a representation apart*: the reduction formula on the 2p basis gives A1 + B1 + B2, so 1b1, 3a1 and 1b2
     are explained; Worked example, ammonia's three N–H stretches give A1 + E.

The packet's change (Worked example on NH3's stretches, the text's own reduction on the O 2p basis) is kept, for the
packet's reason.

## Files

- `sandboxes/s212/src/ch21_02.tex`, `ch21_02_practice.tex` (6 practice items, 3 challenges), `ch21_02_solutions.tex`
  (every solution ends with one line "Answer: …").
- `sandboxes/s212/compute/ch21/ch21_02.py` writes `compute/out/ch21_02.tex` (142 `\val` keys, all `s212-`)
  and `figures/src/ch21_02_values.tex`.
- `sandboxes/s212/figures/src/ch21_02_porbitals.tex` (TikZ) -> `figures/ch21_02_porbitals.{pdf,svg}`. Schematic: no CSV.

## How the tables are generated and checked

The script builds the 3 x 3 Cartesian matrices of every operation (C2v with z along C2, molecule in yz; C3v with the
first σv containing x and N–H bond 1), checks closure and inverses, finds the classes by conjugation and the order h,
and builds the irreducible characters from z, xy, x, y (C2v) and z, R_z, (x, y) (C3v). It asserts: each row's
weighted squared characters sum to h, the rows are orthogonal, the squared dimensions sum to h, there are as many
species as classes, the labels follow the Mulliken rules stated in the text, and every function in the right-hand
columns (x, y, z, R_x, R_y, R_z as axial vectors det(M) M, and the six quadratic functions via M Q M^T) reduces to
exactly one species, matching the expected table (x is B1, y is B2, as 20.1 and Psi4 need). Every table cell,
including the function cells, is a `\val` key. The reductions in the text (O 2p: A1 + B1 + B2; NH3 stretches,
built as permutation matrices from H positions placed with the CCCBDB H–N–H angle: A1 + E) and every practice
answer are asserted. A failed check stops `build_figures.ps1`.

**Typed numerals I kept on purpose.** The entries 0, 1 and −1 of the operation matrices in the displays (D(C2),
the product in Math note 1, D′(C2), the 2 x 2 σv matrix) are typed. They restate the effect of the operation
(x -> −x), as 20.2 types its Hückel pattern matrices; the script asserts the same matrices. Characters, h, class
sizes, reduction sums and coefficients, cosines and the angles are all `\val`. The numerals in names (C2, A1,
D6h, 1b1, "2p") are literal.

## Notation (proposals for spec/notation.md §9, from Chapter 21)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*, *C*_n, *C*_3^2, *σ*_v, *σ*_v′, *σ*_h, *i*, *S*_n (italic, upright subscripts; plane in parentheses, *σ*_v(*xz*)) | symmetry operations | 21.1–21.3 | proposed (packet) |
| *C*_2v, *C*_3v, *D*_6h, *T*_d (italic letter, upright subscript) | point groups | 21.1–21.3 | proposed |
| A_1, A_2, B_1, B_2, E, T, A_1g, A′, A″ (upright); a_1, b_1 for one orbital | symmetry species | 21.2 | proposed |
| *χ*(*R*), *χ*_i(*R*) | character of operation *R*; in species *i* | 21.2 | proposed |
| Γ, Γ_2p, Γ_NH (upright capital gamma, descriptive subscript) | a representation | 21.2 | proposed |
| **D**(*R*) via `\vect{D}` (bold italic, as 20.2's **H**) | matrix representative | 21.2 | proposed; the book has no separate matrix style yet |
| *R* | a general operation inside a sum | 21.2 | proposed |
| *h* | order of the group | 21.1 | proposed |
| *n*(Γ_i) | number of times species Γ_i occurs | 21.2 | proposed |
| **M**, **P**, **Q** via `\vect` | change-of-basis matrix and two generic matrices, Math note 2 only | 21.2 | used locally; **S** avoided (S_n operations), **A**, **B** avoided (species letters) |

Collisions handled as the packet says: italic *E* (identity) vs upright E (species), used in the misconception
box; no energy symbol *E*, no Planck *h*, no imaginary i in Chapter 21. No new macros were needed.

## Registry

No values added. Read: `species.H2O.bond_angle_HOH_cccbdb` (Figure 1 drawn at water's angle; the second basis of
Math note 2) and `species.NH3.bond_angle_HNH_cccbdb` (H positions for the stretch permutations; the characters do not
depend on it). The Chapters 21–22 registry check (`work/ch21/flags_registry.json`, N1–N7) concerns Chapter 22 values
only; none touches this script (said in the script's docstring).

## Decisions and things I was unsure about

- **Axis convention clause**: "Some books put the molecule in the xz plane instead, which exchanges the labels b1 and
  b2. This book keeps the choice behind the labels of Section 20.1 and of the program Psi4 (Section 20.4)." I cite
  20.4 for Psi4 as the packet does; 20.3 is cited for "the orbitals of the Psi4 run carry the same labels".
- **Degeneracy of E pairs**: I state in one short paragraph that functions of an E (or T) species share one energy,
  because an operation that leaves the molecule unchanged cannot change the energy of what it mixes, citing 15.2's
  "degenerate". The Worked example says the two E stretches "share one energy". No frequencies are printed (22.5's).
- **Last paragraph**: ammonia's hydrogen 1s orbitals give the same characters as the stretches (A1 + E). This is a
  reduction, not a combination of orbitals (21.3's SALCs are not built). I therefore did not use the H 1s orbitals in
  a practice item.
- **No etymology for E** (entartet): no registry source; left out, as the packet allows.
- **Mulliken** is not named (no history source); "rules that chemists use for every group".
- **Primes**: no group with σh is named (none is in 21.1's list); the sentence uses in-plane and out-of-plane orbitals
  of a planar molecule. g and u use benzene's D6h (21.1's molecule) and cite 19.3.
- **Forward pointer**: none. The packet's natural pointer to 21.3 would promise integrals the student cannot use yet,
  and the section closes on its own consequence instead.
- **Your turn** uses nitrogen's 2p orbitals (same characters as the stretches, but reached through the Quick example's
  matrix and the plane's diagonal matrix rather than by counting vectors). A challenge (C21.2) writes out the three
  reflection matrices and shows σv C3 σv = C3², the class idea in matrices.
- **Practice set**: P21.1 CH2Cl2 stretches (A1 + B2); P21.2 why px and py pair up in C3v but not C2v; P21.3 (Math
  skill) products of the E matrices in both orders; P21.4 (Math skill) orthogonality of rows A2 and E; P21.5 R_z by a
  curved arrow (A2); P21.6 chloroform's four bond stretches (2A1 + E). C21.1 d orbitals in C2v (2A1 + A2 + B1 + B2)
  and a wrong character that gives fractions; C21.2 classes from the three reflection matrices; C21.3 species =
  classes, squared dimensions = h, and why orthogonality limits the number of species. No vanishing integral, no
  orbital combination, no vibrational count.
- **Table layout**: both tables fit one print column (C3v with `\tabcolsep` 5 pt, set inside its table, to remove a
  1 pt overfull box); the quadratic column stays in the table, and in HTML both tables sit in the scrolling table
  container with no overflow at 320 px.
- **Table header cells set as text, not math (departs from packet §9).** The packet asked for `$E$`, `$C_2$`,
  `$\sigma_\mathrm{v}(xz)$` … in the header row. In HTML a header cell that holds only MathML fails axe's
  `empty-table-header` rule (9 violations on the first audit: every math-only `th`). The headers are therefore text:
  `\textit{E}`, `\textit{C}\textsubscript{2}`, `\textit{σ}\textsubscript{v}(\textit{xz})`,
  `\textit{σ}$'_\mathrm{v}$(\textit{yz})`, `\textit{C}\textsubscript{2v}`, and for C3v `\val{…}\textit{C}\textsubscript{3}`,
  `\val{…}\textit{σ}\textsubscript{v}` (TeX Gyre Termes italic has σ; the prime alone is math, because Termes has no
  U+2032). They look the same in print. **21.3 and the back-matter data collections will hit the same rule**; a
  book-level fix (for example, postprocess_html.py adding an `aria-label` or hidden text to math-only `th`) would let
  the headers return to math. I did not touch the build files.
- **Displays for 320 px**: the column-vector equation and the matrix product of Math note 1 are `align*` split after
  the left side; the practice item's two 2 x 2 matrices sit on two lines; long reductions in solutions are `align*`.
  LaTeXML prints MathParser "not_parsed" warnings for the bracketed `align*` lines (the conversion completes; the
  MathML is presentation-only there).
- **Interactive (not added)**: a viewer in which the student applies each operation of C2v or C3v to a chosen orbital
  or arrow, sees the matrix fill in and its trace appear in the table's row. Figure 1 and Tables 1–2 are its static
  equivalent.

## Builds and checks (2026-11-15, final run)

- `build_figures.ps1`: compute script passes every assertion; `ch21_02_porbitals` PDF + SVG (53 text elements).
  Figure rendered and inspected (two rounds: the back lobe's minus sign sat on a bond line, moved; rows made
  shorter). Needs the human schematic review the rules require.
- `build_print.ps1`: veraPDF **PASS** (PDF/UA-2). No overfull boxes from this section; no missing characters.
  `tools/column_gaps.py` pages 9–12: 0 columns with a gap over 10 percent. `tools/si_comma_check.py`: 0 hits.
- `build_html.ps1`: conversion complete. Headless axe (`sandboxes/s212/axe_audit.js`, FILTER as in the packet):
  19 pages, 76 runs, **0 violations, no page wider than 320 px** (after the two fixes above: 9 empty-table-header,
  then overflow of three displays on Ch21.S2, Ch21.Sx2 and Chx4.Sx1). axe.min.js removed afterward.

## Length

prose_stats: 3246 words (this count includes about 120 words of table cells, so the prose with captions and boxes
is about 3,120), against the target 3,200 (2,560–3,840). Median sentence 18, short sentences 1.8 per 1,000, short
paragraph openers 0, colons 0.3 per 1,000, no short pairs. "hence" twice, "notice", "very", "really" none; no
paragraph over six sentences except inside the Worked example's Answer, which a display splits.

## First sentences of the paragraphs, in order

1. Section 20.1 named water's valence orbitals 1b1, 3a1, 1b2 and 2a1.
2. The HOMO 1b1, for instance, belongs to the row B1 because of its shape.
3. Behind the table lies the fact that each symmetry operation turns a set of orbitals or displacements into
   combinations of the same set.
4. We begin with the three 2p orbitals of oxygen, each of which is a radial function times x, y or z.
5. Figure 21.1 shows what each operation does to the three orbitals.
6. A matrix records these effects in a form that still works when an operation mixes orbitals.
7. The square matrix in this equation is the matrix representative D(C2) of the operation.
8. Two operations in a row correspond to the product of their matrices.
9. (Math) To multiply two square matrices, we take each column of the right-hand one in turn …
10. A set of matrices, one for each operation of a group, that multiply exactly as the operations do is a
    representation of the group.
11. A matrix of nine entries says more than we need to sort orbitals.
12. (Math) The trace of a square matrix is the sum of the entries on its diagonal …
13. A second basis for oxygen's orbitals shows the rule at work.
14. Operations that belong together in a group share their characters as well.
15. The rotation C3 is also the first operation we meet that mixes functions.
16. (Quick example) The rotation C3 of ammonia turns every point by 120° about the z axis.
17. The diagonal matrices of Γ2p fall apart into three 1 x 1 pieces, one per orbital, and each piece is a
    representation of its own.
18. A row of the table is read from left to right, one operation at a time.
19. The labels follow rules that chemists use for every group.
20. Larger groups need two further marks, which our two tables do not use.
21. The species E of C3v shows why some functions must come in pairs.
22. Functions of one E species also share their energy, whatever the molecule and whatever the functions.
23. The first row of every table, with every character equal to 1, is the totally symmetric species.
24. The coordinates x, y and z give the species of a p orbital or of a displacement along that axis.
25. The rows of a character table obey rules that make it easy to check.
26. (Misconception) Some students read the label E in a character table as the energy E, or as the identity …
27. A reducible representation is a sum of species, and the orthogonality of the rows tells how often each species
    occurs in it.
28. This reduction formula works for the same reason that orthogonal functions can be told apart.
29. For water's 2p orbitals we take the characters of Γ2p and the rows of Table 21.1 …
30. These species are the letters of the names in Table 20.1.
31. A basis that the operations never mix, like this one, can be reduced at sight …
32. (Worked example 21.1, with its Method, Answer and Your turn)
33. Ammonia's result reaches beyond its bonds to every set of three functions that sits one on each hydrogen atom.

**Share of words before the main result.** The entry states the result in its first paragraph (1b1 is a row B1 of a
four-column table). The full derivation, Γ2p = A1 + B1 + B2 and the explained names, comes after about 80 percent of
the section's words; the steps before it are the tools it needs.
