# Section packet: 21.2 Representations and character tables

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s212/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 21.2 *Representations and character tables*, Chapter 21 *Molecular symmetry*, the second of
  three sections. It explains the labels that Section 20.1 used as names.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself; a writer who ends below it says why in the writer note. A fair split: 250 words on the
  lead and the entry; 650 on operations as matrices with Figure 1 and the first Math note; 450 on the trace,
  its basis independence and the Quick example; 800 on reading the two character tables (labels, the *x*,
  *y*, *z*, rotation and quadratic columns); 600 on the reduction formula and the 2p orbitals of oxygen; 450
  on the Worked example; 250 on the misconception. The two tables are dense: keep the prose around them short
  and every box short.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 21.2 | Representations and character tables | 4 | Operations represented by matrices acting on a basis; characters; irreducible representations and their labels (A, B, E, T); reading a character table (C<sub>2v</sub>, C<sub>3v</sub>); reducing a representation with the reduction formula; where the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> of Section 20.1 come from | Matrix multiplication; the trace of a matrix |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "Each symmetry operation acts on
  orbitals or displacements as a matrix; the traces of those matrices, the characters, sort everything a
  molecule has into a few symmetry species listed in the character table." Entry: result first (20.1's labels
  are rows of a table with four columns). Subsections in order: operations as matrices (the three 2p orbitals of
  oxygen in water); keeping only the trace; reading a character table; taking a representation apart. **Changed
  here** (say so in your note if you keep the change): the Worked example reduces the three N–H stretches of
  ammonia in C<sub>3v</sub> (A<sub>1</sub> + E) instead of water's two O–H stretches, and the text's own
  reduction uses the oxygen 2p basis of subsection 1. Reason: water's two O–H stretches, its two hydrogen 1s
  orbitals (21.3's combinations) and its vibrations (21.3's count) carry the same characters, so the original
  plan would reduce one representation three times in the chapter; the change also exercises C<sub>3v</sub>,
  whose classes have more than one member, and it delivers the entry (O 2p gives a<sub>1</sub> + b<sub>1</sub> +
  b<sub>2</sub>, the labels of 20.1).
- **Title** (rule 4, revised 2026-11-15): standard names, kept. Avoid borrowed subsection headings such as "The
  representation of transformations", "The character of a representation", "Irreducible representations",
  "The structure of character tables", "Symmetry species", "Character tables and symmetry labels" (Atkins 10B,
  from memory, not a checked contents page) and Engel & Reid's "The Construction of Character Tables". Headings
  that state the physics are better ("Operations as matrices", "Keeping only the trace", "Reading a character
  table", "Taking a representation apart").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "whether a molecule has a dipole
  moment, whether it is chiral, and which of its vibrations a spectrometer can see are all decided by its
  symmetry before any energy is calculated." 21.1 delivers the first two, 21.3 the third; you supply the tool
  (the character table) that 21.3 needs. Say nothing in the lead that only 21.3 can deliver.

## 2. Neighbors

**Before and after this section (Chapter 21):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 21.1 | Symmetry operations and point groups | 4 | Symmetry elements and operations (identity, rotations, reflections, inversion, improper rotations); assigning a point group with a flow chart; examples from H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene and C<sub>60</sub>; polarity and chirality read from the point group | A group: a set closed under combination, with an identity and inverses |
| 21.3 | Symmetry and selection rules | 4 | Integrals that vanish by symmetry; symmetry-adapted linear combinations (water's orbitals of Section 20.1, now derived rather than quoted); counting normal modes and assigning their symmetry species; which modes are infrared or Raman active (used in Section 22.5); selection rules for electronic transitions (used in Chapter 23) | Direct products of representations |

21.1 (`sec-ch21-pointgroups`) and 21.3 (`sec-ch21-selection`) are written at the same time and are placeholders
in SB. Cite 21.1 for the operations, the group, the order *h*, the point groups and the C<sub>2v</sub> axis
convention; cite 21.3 only as the place where the tables are used. Their planned Key ideas (not final): 21.1, a
molecule's symmetry is the set of operations that leave it indistinguishable from itself, that set forms a group,
and the group alone tells whether the molecule can be polar or chiral; 21.3, an integral over all space vanishes
unless the product in it contains the totally symmetric species, so symmetry alone decides which orbitals mix and
which transitions a spectrum can show.

**Who owns what in Chapter 21.** All three sections are written at the same time, each in its own sandbox. Cite the
others only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners are the same
in all three packets.

| Topic | Owner |
| --- | --- |
| Symmetry element and symmetry operation (terms); identity *E*, rotation *C*<sub>*n*</sub> and principal axis, reflection *σ* (σ<sub>v</sub>, σ<sub>h</sub>, σ<sub>d</sub>), inversion *i*, improper rotation *S*<sub>*n*</sub>; doing two operations in a row; the C<sub>2v</sub> group table; group and order of a group (terms, Math note); point group (term); the flow chart and the Schoenflies names; H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub>; CO<sub>2</sub> and SO<sub>2</sub>; the polarity rule; chiral and enantiomer; the C<sub>2v</sub> axis convention | 21.1 |
| **Representation, basis, matrix representative, character, class, irreducible representation, symmetry species (terms); Math notes on matrix multiplication and the trace; Mulliken labels A, B, E, T with subscripts 1, 2, g, u and primes; totally symmetric species (term); the C<sub>2v</sub> and C<sub>3v</sub> character tables with their *x*, *y*, *z*, rotation and quadratic columns; the reduction formula; oxygen's 2p orbitals in water as a<sub>1</sub> + b<sub>1</sub> + b<sub>2</sub> (20.1's labels explained); NH<sub>3</sub>'s three N–H stretches as A<sub>1</sub> + E** | **21.2** |
| Integrals that vanish by symmetry; direct products (Math note); symmetry-adapted linear combination (term); water's orbitals from the hydrogen 1s combinations; normal mode (term, brief) and 3*N* − 6 stated; counting vibrations by symmetry (water 2A<sub>1</sub> + B<sub>2</sub>; CH<sub>2</sub>O in the Worked example); infrared and Raman activity rules; the symmetry rule for electronic transitions; methane's vibrations that no infrared band shows; Psi4's labels of water's modes | 21.3 |

So in this section: tables, labels and reduction, but no vanishing integral, no direct product, no combination
of orbitals built to a species, and no vibration counted (all 21.3's). The rotation column (*R*<sub>*x*</sub>,
*R*<sub>*y*</sub>, *R*<sub>*z*</sub>) and the quadratic column must be in your tables, because 21.3 uses them;
explain each in one or two sentences (*x*, *y*, *z* are the species of a displacement or of a p orbital; the
*R* are the species of a rotation about each axis; the quadratic functions are the species of the d orbitals
and of products such as *xy*), without saying what infrared or Raman activity is. The g and u subscripts and
the primes are named with a one-line example each (g and u as 19.3 used them; ′ and ″ for symmetric and
antisymmetric under *σ*<sub>h</sub>), without a third table. T is named for triply degenerate species, as in
methane's group T<sub>d</sub> (21.1), without its table.

**Chapter 21's shared examples, so that no calculation is done twice.** 21.1: CO<sub>2</sub>, SO<sub>2</sub>,
H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub> and its Worked example (allene,
dichloroethenes, a chiral molecule). **21.2: water's oxygen 2p orbitals (text), a *C*<sub>3</sub> rotation acting
on (*x*, *y*, *z*) (Quick example), NH<sub>3</sub>'s three N–H stretches (Worked example).** 21.3: water's hydrogen
1s orbitals and vibrations, CH<sub>2</sub>O's vibrations, methane's vibrations. Practice items use other bases
(NH<sub>3</sub>'s hydrogen 1s orbitals, the 2p orbitals of nitrogen in NH<sub>3</sub>, the two C–Cl stretches of
CH<sub>2</sub>Cl<sub>2</sub>, and so on).

**Chapter-wide rules for Chapter 21** (all three packets carry them):

- **Typography of symmetry (proposal, pending the part editor's decision; list it in your note in the form of
  `spec/notation.md` §9).** Symmetry operations and elements in italic, as quantity-like symbols, with upright
  descriptive subscripts: *E*, *C*<sub>2</sub>, *C*<sub>3</sub><sup>2</sup>, *σ*<sub>v</sub>, *σ*<sub>v</sub>′,
  *σ*<sub>h</sub>, *σ*<sub>d</sub>, *i*, *S*<sub>4</sub> (LaTeX `E`, `C_2`, `\sigma_\mathrm{v}`, `\sigma_\mathrm{v}'`,
  `i`, `S_4`); the plane named in parentheses where it matters, *σ*<sub>v</sub>(*xz*). Point groups with an italic
  letter and upright descriptive subscripts: `C_{2\mathrm{v}}`, `D_{6\mathrm{h}}`, `T_\mathrm{d}`, `I_\mathrm{h}`.
  Symmetry species upright: `\mathrm{A}_1`, `\mathrm{A}_2`, `\mathrm{B}_1`, `\mathrm{B}_2`, `\mathrm{E}`,
  `\mathrm{T}_2`, `\mathrm{A}_{1\mathrm{g}}`, `\mathrm{A}'`; lowercase upright for one orbital or one mode
  (`\mathrm{a}_1`, `1\mathrm{b}_1`), as 20.1 writes them. The alternative (operations upright too) is equally
  common; whichever the part editor chooses, the three sections apply it alike, so use exactly these forms and do
  not define macros of your own (ask in your note if you want one).
- **Collisions.** *E* is the identity (italic) and E a doubly degenerate species (upright); energy does not appear
  as *E* in Chapter 21. Your misconception box uses exactly this. *i* italic is the inversion; the imaginary unit
  upright i does not appear (C<sub>3v</sub>'s characters are real; do not introduce complex characters). *σ* is a
  mirror plane (italic, with a subscript); 19.3's σ orbital label is upright. *h* is the order of the group
  (Planck's *h* does not appear in Chapter 21). *χ* is the character here; it is the electronegativity in 19.4 and
  a basis function in 20.3 (different chapters).
- **Axis convention for C<sub>2v</sub>** (21.1 states it; you rely on it): *z* along the *C*<sub>2</sub> axis, the
  molecule in the *yz* plane, *x* perpendicular to the plane; *σ*<sub>v</sub>(*xz*) perpendicular to the molecule,
  *σ*<sub>v</sub>′(*yz*) the molecular plane. With this choice the out-of-plane 2p orbital of oxygen is
  b<sub>1</sub>, as 20.1 names water's HOMO 1b<sub>1</sub>, and the in-plane one perpendicular to the axis is
  b<sub>2</sub>. Say once, in a clause, that some books put the molecule in the *xz* plane and so exchange the
  labels b<sub>1</sub> and b<sub>2</sub>; this book follows the convention of 20.1's labels and of Psi4's output in
  20.4.
- **Numbers.** Chapter 21 is mostly counting. Characters, orders, class sizes and reduction coefficients are
  results: the script computes them and they reach the text and the tables through `\val`; numerals that belong to
  a symbol (*C*<sub>2</sub>, A<sub>1</sub>, 2*C*<sub>3</sub> as a class name in a heading is a borderline case:
  route the class size through `\val` as well, see §10) stay literal only when they are part of the name.
- **Character tables are mathematics**, not registry data: the script generates them and checks them (§5, §10).

**Overlap with other chapters (cite by label; never teach again).**

- **20.1** (`sec-ch20-hybrids`): water's orbitals 1b<sub>1</sub>, 3a<sub>1</sub>, 1b<sub>2</sub>, 2a<sub>1</sub> "as
  names", Table 20.1 (`tab-ch20-hyb-pes`), the half-turn rule for a and b, the numeral counting orbitals of one kind
  from the lowest. You deliver the labels; do not repeat its table or its ionization energies.
- **20.2** (`sec-ch20-huckel`): matrix (term), eigenvector (term), `eq-ch20-huc-eig` (**H c** = *E***c**), the Math
  note "a matrix multiplies a column one row at a time". Your Math note on matrix multiplication is the first in
  Chapter 21 and may be needed again (formatting.md §5a), but it covers what 20.2's did not: the product of two
  square matrices, row times column, and the order of the factors. Cite 20.2 for multiplying a column.
- **18.3** (`sec-ch18-pauli`): 2 × 2 determinants (Math note); not needed here.
- **16.2** (`sec-ch16-angmom`) and **14.4** (`sec-ch14-uncertainty`): vectors, components, the dot product (Math
  note in 14.4); the components of a displacement are the basis of Figure 1's matrices.
- **17.2** (`sec-ch17-orbitals`): the real p orbitals, `eq-ch17-orb-real` (*ψ*<sub>2p<sub>*x*</sub></sub> ∝ *x*
  e<sup>−*Zr*/2*a*<sub>0</sub></sup>); this is why a p orbital transforms like its coordinate. Cite it.
- **19.3** (`sec-ch19-diatomics`): g and u; your g and u subscripts are the same labels in any centrosymmetric
  group.
- **Chapter 22** (Part IV, parallel): the infrared and Raman meaning of the *x*, *y*, *z* and quadratic columns is
  21.3's and 22.5's; do not mention spectra in this section.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its
target; the natural one is to 21.3 ("the same table decides which integrals vanish, Section 21.3"), which 21.3
delivers.

## 3. Prerequisites the reader brings

From 21.1: the operations, the group, its order, the classes in words (none named there: you introduce "class"),
the C<sub>2v</sub> axis convention. Part III: matrices and multiplying a matrix into a column (20.2), the real p
orbitals as proportional to *x*, *y*, *z* (17.2), vectors and components (16.2, 14.4), water's orbital names
(20.1), g and u (19.3). Linear algebra beyond 20.2 is not assumed: you explain the product of two matrices and the
trace.

## 4. Notation (`spec/notation.md`)

**Listed:** none of this section's symbols is in notation.md yet. Matrices as bold upright or bold italic follow
20.2's `eq-ch20-huc-eig`, which writes **H** with `\vect{H}`: write a matrix representative as
`\vect{D}(C_2)` in the same way (or name it in words), and say in your note that the book has no separate matrix
style yet.

**Not in notation.md; use these forms and list them in your note** (Chapter 21 proposals, pending):

- the operations, point groups and species as in §2;
- ***χ*(*R*)**, the character of the operation *R*; ***χ*<sub>Γ</sub>(*R*)** where two representations meet;
- **Γ** (LaTeX `\Gamma`, upright as the math font sets it) for a representation, with a descriptive subscript
  (Γ<sub>2p</sub>, Γ<sub>NH</sub>);
- ***R*** for a general operation inside a sum (the gas constant and the internuclear distance of Chapter 19 do
  not appear in Chapter 21);
- ***h*** for the order of the group (21.1's);
- ***n*<sub>*i*</sub>** or *n*(A<sub>1</sub>) for the number of times a species occurs in a reduction;
- the **reduction formula**, numbered `eq-ch21-chr-reduce` (21.3 cites it):
  *n*(Γ<sub>*i*</sub>) = (1/*h*) Σ<sub>*R*</sub> *χ*(*R*) *χ*<sub>*i*</sub>(*R*), the sum running over every
  operation (a class of three operations counts three times; say so, and write the class-size factor in the
  C<sub>3v</sub> form if you prefer: then define it in words, not with a new symbol);
- the character as a trace, *χ*(*R*) = Σ<sub>*k*</sub> *D*<sub>*kk*</sub>(*R*), numbered `eq-ch21-chr-trace` if
  you refer to it later.

**Collisions:** as in §2 (*E*, *i*, *σ*, *h*, *χ*); *R* above; *n* as a reduction coefficient never meets a
principal quantum number here; Γ as a representation never meets a line width (Chapter 22 does not use Γ).

**Terms** (`\term` once each): representation, basis (of a representation), matrix representative (optional),
character, character table, class, irreducible representation, reducible representation, symmetry species,
totally symmetric species (or totally symmetric representation), reduction formula (optional), degenerate
species only if you need it (degenerate is 15.2's term; cite). Do not `\term` matrix, eigenvector (20.2),
symmetry operation, group, point group (21.1), symmetry-adapted linear combination (21.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md`
(it covers Chapters 21 and 22) and its numbers check `work/ch21/flags_registry.json` before you finalize any
number; decide in your script how to handle any finding that touches you and say so in your note. Earlier
registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19`.

**What this section needs:** almost nothing from the registry. Character tables are mathematics: **your script
generates them** from explicit matrices of the operations and checks them; they are not registry data and are not
typed. Concretely, in `compute/ch21/ch21_02.py`:

- build the 3 × 3 Cartesian matrices of every operation of C<sub>2v</sub> and C<sub>3v</sub> (rotations by 2π/*n*
  about *z*, reflections in the stated planes, with the C<sub>2v</sub> convention of §2 and, for C<sub>3v</sub>,
  one *σ*<sub>v</sub> containing the *x* axis or an N–H bond, stated in a comment);
- check closure (every product is in the set) and find the classes (conjugacy) and *h*;
- take the characters of *x*, *y*, *z* (from the matrices), of *R*<sub>*x*</sub>, *R*<sub>*y*</sub>,
  *R*<sub>*z*</sub> (axial vectors: the matrix times its determinant), and of the quadratic functions, and assemble
  the irreducible characters (for C<sub>2v</sub> all one-dimensional; for C<sub>3v</sub> A<sub>1</sub>,
  A<sub>2</sub> and the two-dimensional E from (*x*, *y*));
- **check** that the rows are orthogonal, that each row's squared characters summed over the operations give *h*,
  and that the squared dimensions add to *h*; stop with an error if any check fails;
- write every table cell, class size and order as `\opchemsetval` lines, with negative characters as `-1` for use
  inside math (`$\val{s212-c2v-b1-c2}$` prints a true minus);
- reduce the section's bases (O 2p in water; the three N–H stretch vectors in NH<sub>3</sub>; the C<sub>3</sub>
  matrix of the Quick example) with the reduction formula and assert the expected results (A<sub>1</sub> +
  B<sub>1</sub> + B<sub>2</sub>; A<sub>1</sub> + E).

The only registry data you might print: water's and ammonia's bond angles, if Figure 1 is drawn to scale
(`species.H2O.bond_angle_HOH_cccbdb`, `species.NH3.bond_angle_HNH_cccbdb`). Every number reaches the text through
`\val{s212-…}` from `compute/ch21/ch21_02.py`. In matplotlib labels write symbols as plain Unicode characters, never
mathtext.

## 6. Math to explain at first use

From the outline, two Math notes (`mathnote`, one to four sentences each, at the place of first use):

1. **Matrix multiplication** (where two operations in a row first become a product of two matrices): the entry in
   row *j* and column *k* of the product is row *j* of the left matrix times column *k* of the right one, entry by
   entry, summed; the right-hand matrix acts first, as in 21.1's convention for writing products of operations; the
   order matters in general. Cite 20.2 for a matrix times a column.
2. **The trace** (where the character is introduced): the sum of the diagonal entries; it is unchanged when the
   basis is replaced by another made from it (one sentence of reason: the trace of **A** **B** equals that of
   **B** **A**, so a change of basis, which multiplies by a matrix on one side and its inverse on the other, leaves
   the trace alone), which is why one number can stand for the whole matrix. State the property, show it on the
   Quick example if it fits, and do not prove it in general.

No Math note for the reduction formula: it is an equation, introduced in words, its symbols defined after it, with
a sentence on why it works (the rows of the table are orthogonal, like the orthogonal functions of 14.3,
`eq-ch14-ope-orth`, cite: projecting onto one row picks out its share).

## 7. References to imitate for form, not content

`book/src/ch20_02.tex` (matrices in display, `\vect`, the Math note on a matrix and a column, Table 20.2 with a
finding-first caption), `book/src/ch20_01.tex` (Table 20.1 with labels and a text column; Figure 20.2, a TikZ
schematic with `book/figures/src/ch20_01_values.tex` fed by the script), `book/src/ch18_03.tex` (a small array in a
display), their practice and solution files, and `book/compute/ch20/ch20_02.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch21_02.tex` | replace the placeholder; starts `\section{Representations and character tables}\label{sec-ch21-characters}` (numbers as 21.2) |
| `SB/src/ch21_02_practice.tex` | `\practicegroup{sec-ch21-characters}`, then `\practiceitem{prc-ch21-chr-…}{…}` and `\challengeitem{chl-ch21-chr-…}{…}` |
| `SB/src/ch21_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch21/ch21_02.py` | every number and every table cell; writes `SB/compute/out/ch21_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch21_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch21/21-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P21.n and C21.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). Each solution ends with a
one-line `\answer{…}` (`spec/formatting.md` §10, 2026-11-15); the macro is not yet defined in the style files, so write
that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `chr-`: `eq-ch21-chr-…`, `fig-ch21-chr-…`, `tab-ch21-chr-…`,
`ex-ch21-chr-…`, `der-ch21-chr-…`, `prc-ch21-chr-…`, `chl-ch21-chr-…`. `\val` keys start with `s212-`. Label the
tables `tab-ch21-chr-c2v` and `tab-ch21-chr-c3v`, the figure `fig-ch21-chr-porbitals`, the reduction formula
`eq-ch21-chr-reduce`, the Worked example `ex-ch21-chr-ammonia`. Do not edit the chapter file `SB/src/ch21.tex`, the
opener stub, the placeholders, Chapters 0–20, the style files or the build scripts; if you need a new command, ask in
your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code
listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit,
headless: copy `tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its
`FILTER` line there (never edit the shared file; other writers audit at the same time) to
`/^(Ch21\.S2|Ch21|Ch21\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s212/html/index.html sandboxes/s212/axe_audit.js sandboxes/s212/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not
start. Run `python -I tools/column_gaps.py sandboxes/s212/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -I tools/si_comma_check.py sandboxes/s212` and `python -X utf8 -I tools/prose_stats.py sandboxes/s212/src/ch21_02.tex`
and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its `\keyidea`.

**How a character table is typeset (decided here for the chapter; 21.3 and the back-matter data collections follow
it).** A tagged LaTeX `tabular` with `\toprule`, `\midrule`, `\bottomrule` and no vertical rules, set with
`\tablefont`, caption above with the finding first, like every book table (`spec/formatting.md` §8):

- **Header row** (marked as the header, as every book table): first cell the group, `$C_{2\mathrm{v}}$`; then one
  column per class, `$E$`, `$C_2$`, `$\sigma_\mathrm{v}(xz)$`, `$\sigma_\mathrm{v}'(yz)$` for C<sub>2v</sub> and
  `$E$`, `$\val{s212-c3v-n-c3}C_3$`, `$\val{s212-c3v-n-sv}\sigma_\mathrm{v}$` for C<sub>3v</sub> (class sizes from the
  script); then "Linear, rotations" and "Quadratic".
- **One row per species**, the label in the first cell (`$\mathrm{A}_1$`), characters right-aligned in math
  (`$\val{…}$`, so −1 prints with a true minus), then the functions of that species (`$z$`, `$R_z$`,
  `$x^2,\ y^2,\ z^2$`); an empty function cell stays empty, never a dash. A two-dimensional species lists its pair
  in parentheses, `$(x, y)$`, `$(R_x, R_y)$`.
- **At most seven columns** (C<sub>2v</sub> has exactly seven). Check the table at 320 px in the HTML edition; if it
  overflows, move the quadratic column into the table note as a short list per species (and say in your note that
  you did). The print table sits in one column if it fits, else `table*`.
- **No units, no quantity calculus** (characters are pure numbers); the caption says that the table is generated
  from the operations of Figure 1 (or of 21.1) and checked for orthogonality.
- Operations italic, species upright, exactly as in §2 (pending notation: if the part editor changes the style, only
  the header cells change).

Check that MathML and the HTML read the headers and the labels sensibly ("sigma sub v prime of y z", "A sub 1"); a
screen reader user must be able to move along a row and hear the operation for each character. **Figure 1 is a
schematic** (TikZ, built with the pipeline in `spec/figures_and_accessibility.md` §1): every schematic gets a human
editor's review; keep it clean, test it at column width, and give it a long description that says, for each
operation, where each lobe of each orbital goes. Wait for every build to finish before reporting. Render every figure
and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; a Worked example is required (the reduction
formula is a quantitative relation). Likely, in this order:

- **Lead, as text.** After the entry (§11): every orbital or motion of a molecule is either unchanged or changed in
  a fixed way by each symmetry operation; writing that change as a matrix and keeping only its trace sorts all of
  them into a few kinds, listed once and for all in the group's character table.
- **Operations as matrices, as text with Figure 1 and Math note 1.** The three 2p orbitals of oxygen in water as a
  basis (they transform like *x*, *y*, *z*, 17.2's `eq-ch17-orb-real`): under *C*<sub>2</sub>, p<sub>*x*</sub> and
  p<sub>*y*</sub> change sign and p<sub>*z*</sub> does not; under each mirror plane one of the first two changes sign.
  Each operation becomes a 3 × 3 matrix (diagonal for this basis); the product of two matrices is the matrix of the
  two operations in a row (Math note 1), and the set of matrices multiplies as the operations do (21.1's table):
  a `\term{representation}` on that `\term{basis}`.
- **Keeping only the trace, as text with Math note 2 and the Quick example.** The character (`\term`), one number per
  operation, unchanged by a change of basis (Math note 2); operations of one class (`\term`, defined in words:
  operations that turn into one another when the axes are relabeled by another operation of the group, such as
  ammonia's three planes) share a character. Quick example: the *C*<sub>3</sub> rotation about *z* acting on
  (*x*, *y*, *z*), its matrix with cos and sin of 120°, and its trace (script).
- **Reading a character table, as text with Tables 1 and 2.** C<sub>2v</sub> (Table 1) and C<sub>3v</sub> (Table 2),
  generated as in §9. Irreducible representation and symmetry species (terms); A and B (symmetric and antisymmetric
  under the principal rotation), E (two-dimensional: a pair of functions that an operation mixes, as *x* and *y*
  under *C*<sub>3</sub>), T (three-dimensional, in T<sub>d</sub> and O<sub>h</sub>); subscripts 1 and 2, g and u
  (19.3), primes; the dimension is the character of *E*; the totally symmetric species (`\term`) is the first row.
  Then the columns at the right: *x*, *y*, *z*; *R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub>; the quadratic
  functions. One sentence: the rows are orthogonal and each has squared characters adding to *h* (the script checks;
  no proof).
- **Taking a representation apart, as text.** The reduction formula (`eq-ch21-chr-reduce`), introduced in words,
  applied to the oxygen 2p basis of subsection 1: its characters reduce to A<sub>1</sub> + B<sub>1</sub> +
  B<sub>2</sub> (script), so p<sub>*z*</sub> is a<sub>1</sub>, the out-of-plane p<sub>*x*</sub> is b<sub>1</sub> and
  the in-plane p<sub>*y*</sub> is b<sub>2</sub>: **20.1's HOMO 1b<sub>1</sub> is the first orbital of species
  b<sub>1</sub>, and 3a<sub>1</sub> the third of species a<sub>1</sub>** (the numerals count from the lowest, 20.1).
  This delivers the entry. A basis that is already split, as here, reduces at sight; the formula is for bases that
  are not, which the Worked example shows.
- a **Quick example** (in the subsection above): the trace of the *C*<sub>3</sub> matrix acting on (*x*, *y*, *z*),
  three to five lines, every number through `\val` (the cosines from the script, rounded only where printed).
- a **Worked example** (`ex-ch21-chr-ammonia`): "Into which species do the three N–H stretches of ammonia fall?"
  Basis: one stretch vector along each N–H bond. Method: count, for each class, the vectors that stay in place (each
  contributes 1; a vector moved to another bond contributes 0), giving the characters; then the reduction formula
  with the class sizes of Table 2. Answer: A<sub>1</sub> + E (script), the symmetric stretch and a degenerate pair.
  What the student would ask: why a moved vector counts zero (it sits off the diagonal of the matrix). Your turn: the
  three hydrogen 1s orbitals of ammonia, which give the same characters, or the 2p orbitals of nitrogen (A<sub>1</sub>
  + E: *z* and the pair (*x*, *y*)), answer in brackets. Do not use water's hydrogen orbitals or bond stretches (21.3's).
- a **Common misconception** worded as the wrong idea: "Some students read the label E in a character table as the
  energy *E*, or as the identity operation *E* at the head of the first column." Reply: the label is upright E for
  a two-dimensional species (from the German *entartet*, degenerate, only if a source in the registry or a standard
  reference the part editor accepts confirms it; otherwise give no etymology), the italic *E* in the header is the
  identity, and no energy appears in the table at all; a species label names how functions behave, not how much
  energy they have. "Not X but rather Y" if it reads naturally. The chapter varies its openers: 21.1 "It is tempting
  to think …", 21.3 "A common reading of a forbidden band is …".

Box count: Quick example, Worked example, Common misconception (three; never two of a type adjacent). No In practice
(no application with a stored number fits) and no A look back (21.1 may have the chapter's).

Figures and tables:

1. **What *C*<sub>2</sub> and the two mirror planes do to oxygen's 2p orbitals** (`fig-ch21-chr-porbitals`, TikZ
   schematic): water in the *yz* plane with the three p orbitals drawn as two-lobed shapes with + and − marked (sign
   by shading and by a printed sign, never by color alone), and, for each of the three operations, which orbitals
   keep their sign and which reverse. A compact form: one small drawing of the molecule with the three orbitals, and a
   row of three panels, one per operation, or a 3 × 3 grid with "+1" or "−1" in each cell (numbers through the
   script's values file). Message: each operation leaves each of these orbitals unchanged or reverses its sign, so its
   matrix is diagonal with entries +1 and −1. Long description: for each operation and each orbital, kept or reversed.
2. **Table 1** (`tab-ch21-chr-c2v`), finding first: "Four symmetry species describe everything that water's symmetry
   allows, and each function of *x*, *y* and *z* falls into one of them."
3. **Table 2** (`tab-ch21-chr-c3v`), finding first: "Ammonia's symmetry has two one-dimensional species and one
   two-dimensional species, E, which holds pairs such as (*x*, *y*) that its rotations mix."

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: the characters of the four
C<sub>2v</sub> operations on the two C–Cl stretches of CH<sub>2</sub>Cl<sub>2</sub> (a solvent), and their reduction;
the species of each d orbital in C<sub>2v</sub> read from Table 1 (transition-metal context only as a clause); the
reduction of ammonia's hydrogen 1s orbitals or the nitrogen 2p orbitals if not used in Your turn; a (Math skill) item
multiplying two 2 × 2 matrices of C<sub>3v</sub>'s E representation and checking that the product is the matrix of the
product operation; a (Math skill) item showing that two rows of Table 2 are orthogonal; the species of a rotation
about *z* in C<sub>2v</sub> found by drawing a curved arrow and applying each operation. Challenges 1–3, for example:
the characters of the six 3 × 3 matrices of C<sub>3v</sub> on (*x*, *y*, *z*) and the reduction to A<sub>1</sub> + E;
a representation with characters (script) in C<sub>2v</sub> that reduces with a coefficient that is not obvious, and the
check that a wrong guess gives a fraction; why the number of species equals the number of classes, checked on both
tables. Each with a full worked solution whose numbers come from the compute script. Vary contexts (solvents, ammonia
in the atmosphere and in fertilizer, the laboratory). Avoid vanishing integrals, combinations of orbitals and
vibrational counting (21.3).

**Interactives.** None in the text. In your note, name where one would go: a viewer in which the student applies each
operation of C<sub>2v</sub> or C<sub>3v</sub> to a chosen orbital or arrow, sees the matrix fill in and its trace appear in
the right column of the table (Figure 1 and Tables 1 and 2 are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long
qualifications after it rather than between subject and verb or verb and object; short fronted phrases and varied
sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Where do the labels 1b<sub>1</sub> and 3a<sub>1</sub> that Section 20.1 gave water's orbitals come
  from, and what do they say about an orbital?
- **Answer:** Each symmetry operation turns the oxygen orbitals into one another or into themselves in a way a matrix
  records; the traces of those matrices, the characters, sort every function into a few symmetry species listed in
  the group's character table, and the reduction formula finds the species of any set of functions, which for
  oxygen's 2p orbitals gives a<sub>1</sub>, b<sub>1</sub> and b<sub>2</sub>.
- **Steps** (one per subsection):
  1. Operations as matrices (oxygen's 2p orbitals; Figure 1; Math note 1).
  2. Keeping only the trace (characters, classes; Math note 2; Quick example).
  3. Reading a character table (Tables 1 and 2; labels and columns; the misconception).
  4. Taking a representation apart (the reduction formula; the 2p orbitals; the Worked example).
- **Entry: the result itself.** The labels of Table 20.1 are names of rows in a table with four columns, one for each
  operation of water's group (21.1); a b<sub>1</sub> orbital is one that a half turn reverses and the molecular plane
  reverses too. By the end of the first page the reader knows that the section builds that table and reads the labels
  from it. The other Chapter 21 entries differ: 21.1 opens with a puzzle (CO<sub>2</sub> and SO<sub>2</sub>), 21.3 with
  a striking count (methane's vibrations).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **20.1** (`sec-ch20-hybrids`): Table 20.1 (`tab-ch20-hyb-pes`), water's four valence orbitals with the names
  1b<sub>1</sub>, 3a<sub>1</sub>, 1b<sub>2</sub>, 2a<sub>1</sub>, their shapes and measured ionization energies;
  Figure 20.1 (`fig-ch20-hyb-levels`); the half-turn rule. You explain the labels; do not reprint the energies.
- **20.2** (`sec-ch20-huckel`): matrix, eigenvector, characteristic equation (terms), `eq-ch20-huc-eig`,
  `eq-ch20-huc-det`; Math notes on a matrix times a column and on expanding a determinant.
- **20.3** (`sec-ch20-hartreefock`): Psi4's orbital labels in its output (the script stores them as
  `occupied_irreps_psi4` in `book/compute/ch20/ch20_03_psi4.json`: upper-case A1, B2, …); context only, if a clause on
  "programs print these labels" fits.
- **17.2** (`sec-ch17-orbitals`): real orbitals (term), `eq-ch17-orb-real`, Figure 17.5 (`fig-ch17-orb-shapes`): p and
  d shapes; the quadratic column's functions are the d orbitals' angular parts.
- **19.3** (`sec-ch19-diatomics`): g and u ("gerade" term).
- **14.3** (`sec-ch14-operators`): orthogonal (term), `eq-ch14-ope-orth`; **14.4** (`sec-ch14-uncertainty`): the dot
  product (Math note), Dirac notation; **16.2** (`sec-ch16-angmom`): vectors and components.
- **15.2** (`sec-ch15-tunneling`): degenerate, degeneracy (terms); your E and T species are degenerate in the same
  sense.

Molecules and data already used elsewhere: water's orbitals and energies (20.1, 20.3), ammonia's bond angle (19.1, Table
19.1). Nothing on representations, characters or character tables exists before Chapter 21.
