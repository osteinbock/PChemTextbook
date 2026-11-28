# Section packet: 21.1 Symmetry operations and point groups

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s211/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 21.1 *Symmetry operations and point groups*, Chapter 21 *Molecular symmetry*, the first
  of three sections. It delivers the first two thirds of the chapter's "Why it matters" (polarity and
  chirality decided by symmetry); 21.3 delivers the third (which vibrations a spectrometer sees).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split: 250
  words on the lead and the CO<sub>2</sub>/SO<sub>2</sub> puzzle; 800 on the five kinds of operation
  with Figure 1; 500 on combining operations, the C<sub>2v</sub> group table and the Math note; 700 on
  the flow chart and the five named molecules with Figure 2; 450 on polarity and chirality; 300 on the
  misconception; 400 on the Worked example. Keep boxes short and every figure doing one job (the
  editor-in-chief removed an overgrown In practice box and a figure from Part III).
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 21.1 | Symmetry operations and point groups | 4 | Symmetry elements and operations (identity, rotations, reflections, inversion, improper rotations); assigning a point group with a flow chart; examples from H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene and C<sub>60</sub>; polarity and chirality read from the point group | A group: a set closed under combination, with an identity and inverses |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "A molecule's
  symmetry is the set of operations that leave it indistinguishable from itself; that set forms a group,
  and the group alone tells whether the molecule can be polar or chiral." Entry: the CO<sub>2</sub>/SO<sub>2</sub>
  puzzle. Subsections in order: moves that leave a molecule unchanged; operations that combine; naming
  the group with a flow chart; what the group forbids. **Changed here** (say so in your note if you keep
  the change): the misconception box uses molecules other than the entry's (see §10), so that it does
  not restate the opening puzzle; the A look back is text-only and optional (§10).
- **Title** (rule 4, revised 2026-11-15): standard names, kept. Avoid borrowed subsection headings such as
  "Symmetry operations and symmetry elements", "The symmetry classification of molecules", "The groups C1,
  Ci, and Cs", "Some immediate consequences of symmetry", "Polarity", "Chirality" alone (Atkins 10A, from
  memory, not a checked contents page) and "Assigning Molecules to Point Groups" (Engel & Reid). Headings
  that state the physics are better ("Moves that leave a molecule unchanged", "Two moves in a row", "Naming
  the group", "What the group forbids").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit it):
  "whether a molecule has a dipole moment, whether it is chiral, and which of its vibrations a
  spectrometer can see are all decided by its symmetry before any energy is calculated." You deliver the
  first two: a dipole and chirality read from the group, with no energy calculated.

## 2. Neighbors

**After this section (Chapter 21):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 21.2 | Representations and character tables | 4 | Operations represented by matrices acting on a basis; characters; irreducible representations and their labels (A, B, E, T); reading a character table (C<sub>2v</sub>, C<sub>3v</sub>); reducing a representation with the reduction formula; where the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> of Section 20.1 come from | Matrix multiplication; the trace of a matrix |
| 21.3 | Symmetry and selection rules | 4 | Integrals that vanish by symmetry; symmetry-adapted linear combinations (water's orbitals of Section 20.1, now derived rather than quoted); counting normal modes and assigning their symmetry species; which modes are infrared or Raman active (used in Section 22.5); selection rules for electronic transitions (used in Chapter 23) | Direct products of representations |

21.2 (`sec-ch21-characters`) and 21.3 (`sec-ch21-selection`) are written at the same time and are
placeholders in SB. Their planned Key ideas (not final): 21.2, each symmetry operation acts on orbitals or
displacements as a matrix, and the traces of those matrices, the characters, sort everything a molecule has
into a few symmetry species listed in the character table; 21.3, an integral over all space vanishes unless
the product in it contains the totally symmetric species, so symmetry alone decides which orbitals mix and
which transitions a spectrum can show.

**Who owns what in Chapter 21.** All three sections are written at the same time, each in its own sandbox.
Cite the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners are the same in all three packets.

| Topic | Owner |
| --- | --- |
| **Symmetry element and symmetry operation (terms); identity *E*, rotation *C*<sub>*n*</sub> and principal axis, reflection *σ* (σ<sub>v</sub>, σ<sub>h</sub>, σ<sub>d</sub>), inversion *i*, improper rotation *S*<sub>*n*</sub>; doing two operations in a row; the C<sub>2v</sub> group table; group and order of a group (terms, Math note); point group (term); the flow chart and the Schoenflies names, including C<sub>∞v</sub> and D<sub>∞h</sub>; H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub>; CO<sub>2</sub> and SO<sub>2</sub>; the polarity rule; chiral and enantiomer (terms) and the chirality rule; the C<sub>2v</sub> axis convention** | **21.1** |
| Representation, basis, matrix representative, character, class, irreducible representation, symmetry species (terms); Math notes on matrix multiplication and the trace; Mulliken labels A, B, E, T with subscripts 1, 2, g, u and primes; totally symmetric species; the C<sub>2v</sub> and C<sub>3v</sub> character tables with their *x*, *y*, *z*, rotation and quadratic columns; the reduction formula; oxygen's 2p orbitals in water as a<sub>1</sub> + b<sub>1</sub> + b<sub>2</sub> (20.1's labels explained); NH<sub>3</sub>'s three N–H stretches as A<sub>1</sub> + E | 21.2 |
| Integrals that vanish by symmetry; direct products (Math note); symmetry-adapted linear combination (term); water's orbitals from the hydrogen 1s combinations; normal mode (term, brief) and 3*N* − 6 stated; counting vibrations by symmetry (water 2A<sub>1</sub> + B<sub>2</sub>; CH<sub>2</sub>O in the Worked example); infrared and Raman activity rules; the symmetry rule for electronic transitions; methane's vibrations that no infrared band shows; Psi4's labels of water's modes | 21.3 |

So in this section: name the operations and groups, and read polarity and chirality from them, but do not
write a matrix, a character or a species label (21.2's). The group table holds operations only. You may say
in one clause that the labels a and b of Section 20.1 and the g and u of Section 19.3 come from the
operations you introduce; 21.2 shows how. Do not use the word "representation".

**Chapter 21's shared examples, so that no calculation is done twice.** 21.1: CO<sub>2</sub>, SO<sub>2</sub>
(entry), H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub> (text), the three molecules of
your Worked example, the molecules of your misconception (§10). 21.2: water's oxygen 2p orbitals, a
*C*<sub>3</sub> rotation acting on (*x*, *y*, *z*), NH<sub>3</sub>'s N–H stretches. 21.3: water's hydrogen 1s
orbitals and vibrations, CH<sub>2</sub>O's vibrations, methane's vibrations. Choose the Worked example and the
practice molecules from outside this list.

**Chapter-wide rules for Chapter 21** (all three packets carry them):

- **Typography of symmetry (proposal, pending the part editor's decision; list it in your note in the form
  of `spec/notation.md` §9).** Symmetry operations and elements in italic, as quantity-like symbols, with
  upright descriptive subscripts: *E*, *C*<sub>2</sub>, *C*<sub>3</sub><sup>2</sup>, *σ*<sub>v</sub>,
  *σ*<sub>v</sub>′, *σ*<sub>h</sub>, *σ*<sub>d</sub>, *i*, *S*<sub>4</sub> (LaTeX `E`, `C_2`, `\sigma_\mathrm{v}`,
  `\sigma_\mathrm{v}'`, `i`, `S_4`); the plane named in parentheses where it matters, *σ*<sub>v</sub>(*xz*).
  Point groups with an italic letter and upright descriptive subscripts: `C_{2\mathrm{v}}`,
  `D_{6\mathrm{h}}`, `T_\mathrm{d}`, `I_\mathrm{h}`, `C_{\infty\mathrm{v}}`, `D_{\infty\mathrm{h}}`. Symmetry
  species (21.2) upright: `\mathrm{A}_1`, `\mathrm{B}_2`, `\mathrm{E}`, `\mathrm{T}_2`; lowercase upright for
  one orbital or one mode, as 20.1 writes 1b<sub>1</sub>. The alternative (operations upright too) is
  equally common; whichever the part editor chooses, the three sections apply it alike, so use exactly
  these forms and do not define macros of your own (ask in your note if you want one).
- **Collisions.** *E* is the identity here; energy does not appear as *E* in Chapter 21 (say "energy" in
  words). *i* italic is the inversion; the imaginary unit is upright i and does not appear. *σ* is a mirror
  plane here (italic, with a subscript); the σ orbital label of 19.3 is upright, the collision cross-section
  of 1.2 and 11.1 belongs to other chapters. *h* is the order of a group (Planck's *h* does not appear in
  Chapter 21; if it would, write the order in words). *C* for a rotation never meets a heat capacity or a
  virial coefficient in this chapter. *S*<sub>*n*</sub> is an improper rotation (entropy and the overlap
  integral *S* do not appear).
- **Axis convention for C<sub>2v</sub>** (fixed for the chapter; you state it, 21.2 and 21.3 rely on it): *z*
  along the *C*<sub>2</sub> axis, the molecule in the *yz* plane, *x* perpendicular to the plane. Then
  *σ*<sub>v</sub>(*xz*) is the plane perpendicular to the molecule and *σ*<sub>v</sub>′(*yz*) the molecular
  plane. With this choice the out-of-plane 2p orbital of water is b<sub>1</sub>, as 20.1 names its HOMO
  1b<sub>1</sub>, and the antisymmetric stretch is B<sub>2</sub>, as Psi4 printed it in 20.4's run
  (`book/compute/ch20/ch20_04_psi4.json`, `irreps_as_printed`). Draw Figure 1 with these axes and name the
  two planes so.
- **Numbers.** Chapter 21 is mostly counting. Counts that are results (the order of a group, the number of
  operations of C<sub>60</sub>'s group, how many planes or axes a molecule has, reduction coefficients) are
  computed by the section's script and reach the text through `\val`; numerals that belong to a symbol
  (*C*<sub>2</sub>, *S*<sub>4</sub>, D<sub>6h</sub>, 3*N* − 6 as a formula) are notation and stay literal.
  Measured values (dipole moments, bond angles) come from the registry. Constants, if any, at four figures.
- **Measured or by symmetry:** the text says which. A dipole that vanishes by symmetry is "zero by
  symmetry", not a measured zero.

**Overlap with other chapters (cite by label; never teach again).**

- **19.3** (`sec-ch19-diatomics`): g and u labels named from inversion through the center of a
  homonuclear diatomic (term "gerade"). Your inversion *i* is that operation; cite 19.3 in a clause.
- **17.3** (`sec-ch17-spin`): parity (term), the behavior of an orbital under inversion through the
  nucleus. One clause at most.
- **19.4** (`sec-ch19-polar`): dipole moment (term), the debye, measured dipoles of HF, HCl, HBr, HI and CO,
  and the dipole as the sum of bond contributions. Your polarity rule says when such contributions must
  cancel; cite 19.4 for what a dipole moment is and do not define it again.
- **20.1** (`sec-ch20-hybrids`): water's orbitals named 1b<sub>1</sub>, 3a<sub>1</sub>, 1b<sub>2</sub>,
  2a<sub>1</sub> "as names", with the rule that an a orbital is unchanged by a half turn about the bisector
  and a b orbital changes sign. That half turn is your *C*<sub>2</sub>: one clause, citing 20.1.
- **20.2** (`sec-ch20-huckel`): benzene's six-membered ring and its π orbitals; context only.
- **16.1** (`sec-ch16-ring`) and **16.2** (`sec-ch16-angmom`): rotation angles in radians, the right-hand
  rule. A rotation by 2π/*n* is the *C*<sub>*n*</sub>; say it in degrees or radians as 16.1 does.
- **Chapter 22** (Part IV, parallel): 22.2 (`sec-ch22-rotation`) uses the permanent dipole as the condition
  for a rotational spectrum; it cites you. Do not point to it.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its
target; the natural one is to 21.2 ("each operation can be written as a matrix, Section 21.2"), which 21.2
delivers.

## 3. Prerequisites the reader brings

General chemistry: VSEPR shapes of H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, CO<sub>2</sub>, SO<sub>2</sub>,
BF<sub>3</sub>, PCl<sub>5</sub>, SF<sub>6</sub>; polar and nonpolar molecules as words; stereocenters and
enantiomers from organic chemistry; the shape of benzene. Part III: the dipole moment (19.4), parity (17.3), g
and u (19.3), water's orbital names (20.1), rotation angles (16.1).

## 4. Notation (`spec/notation.md`)

**Listed:** **μ** bold for the electric dipole moment (§6; 19.4 wrote the bond dipole as *μ* in Eq. 19.22,
`eq-ch19-pol-dipole`: write the molecular dipole as a vector, `\vect{\mu}`, as §6 asks, and say "dipole moment"
in words where no vector is needed). Vectors always through `\vect{}`.

**Not in notation.md; use these forms and list them in your note** (Chapter 21 proposals, pending; the forms
are in §2 above): the operations *E*, *C*<sub>*n*</sub>, *C*<sub>*n*</sub><sup>*k*</sup>, *σ*, *σ*<sub>v</sub>,
*σ*<sub>h</sub>, *σ*<sub>d</sub>, *i*, *S*<sub>*n*</sub>; point-group symbols; the order *h* of a group; the
product of two operations written right to left, *σ*<sub>v</sub>*C*<sub>2</sub> = "first *C*<sub>2</sub>, then
*σ*<sub>v</sub>" (say once in words which acts first, the convention 21.2 needs for matrices). If you number
the relation *S*<sub>*n*</sub> = *σ*<sub>h</sub>*C*<sub>*n*</sub>, label it `eq-ch21-pgr-sn`.

**Collisions:** as in §2 (*E*, *i*, *σ*, *h*, *C*, *S*). The dipole **μ** bold never meets a reduced mass here.

**Terms** (`\term` once each): symmetry element, symmetry operation, identity, rotation axis (or *n*-fold
axis), principal axis, mirror plane (reflection), center of inversion (inversion), improper rotation, group,
order (of a group), point group, chiral, enantiomers. Optionally group table (or multiplication table). Do
not `\term` dipole moment (19.4), parity (17.3), gerade (19.3), representation or character (21.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full**
`work/ch21/registry_values.md` (it covers Chapters 21 and 22) and its numbers check
`work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any
finding that touches you and say so in your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`,
`work/ch19` (`registry_values.md` and `flags_registry.json` in each).

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **Dipole moments, measured** (CCCBDB, in D), for the entry and the polarity subsection: SO<sub>2</sub>
  (to be added), H<sub>2</sub>O and NH<sub>3</sub> (`species.H2O.dipole_moment_cccbdb`,
  `species.NH3.dipole_moment_cccbdb`, already used by 19.4's neighbors), and those of any molecule of your
  misconception or Worked example that is polar. CO<sub>2</sub>, CH<sub>4</sub>, benzene, CCl<sub>4</sub>,
  BF<sub>3</sub> are nonpolar by symmetry: no value needed, say "zero by symmetry".
- **Geometries** for drawing Figure 1 to scale and for stating the angle in the entry: water's angle
  (`species.H2O.bond_angle_HOH_cccbdb`), ammonia's (`species.NH3.bond_angle_HNH_cccbdb`), SO<sub>2</sub>'s
  angle and CO<sub>2</sub>'s linearity (note).
- **Orders of groups** (D<sub>6h</sub>, T<sub>d</sub>, I<sub>h</sub>, and so on) are mathematics: count them
  in the script from generated operations or from the group's definition, not from a table.
- **History, only if you write the optional A look back** (§10): a checked `history` entry for each name and
  date (the classification of crystal symmetry, Schoenflies's symbols); none exists yet. If the note has none,
  leave the box out.

**Missing.** Anything not in the note is proposed in your note with its source and added to SB's registry
with full source, never typed into the text. Every number reaches the text through `\val{s211-…}` from
`compute/ch21/ch21_01.py`. In matplotlib labels write symbols as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline: **a group: a set closed under combination, with an identity and inverses** (`mathnote`, one
to four sentences, at the place where the C<sub>2v</sub> table first shows closure). Name the four
properties in the order the table shows them: two operations in a row give an operation of the set
(closure), *E* changes nothing, every operation has one that undoes it (in C<sub>2v</sub> each undoes itself),
and the order of three operations in a row does not matter as long as their sequence is kept
(associativity, one clause). Say that the operations need not commute in general (C<sub>3v</sub> is the
example, without its table) and that C<sub>2v</sub>'s do. No other Math note is needed; the angle of a
rotation in radians is 16.1's.

## 7. References to imitate for form, not content

`book/src/ch19_03.tex` (a TikZ schematic with a long description, Figure 19.5, `book/figures/src/ch19_03_mo.tex`;
a table with a finding-first caption), `book/src/ch20_01.tex` (a small table of labels with a text column),
`book/src/ch16_02.tex` (a geometric figure in TikZ, `book/figures/src/ch16_02_cross.tex`), their practice and
solution files, and `book/compute/ch19/ch19_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples,
§6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch21_01.tex` | replace the placeholder; starts `\section{Symmetry operations and point groups}\label{sec-ch21-pointgroups}` (numbers as 21.1) |
| `SB/src/ch21_01_practice.tex` | `\practicegroup{sec-ch21-pointgroups}`, then `\practiceitem{prc-ch21-pgr-…}{…}` and `\challengeitem{chl-ch21-pgr-…}{…}` |
| `SB/src/ch21_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch21/ch21_01.py` | every number; writes `SB/compute/out/ch21_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch21_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch21/21-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P21.n and C21.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). Each solution
ends with a one-line `\answer{…}` (`spec/formatting.md` §10, 2026-11-15); the macro is not yet defined in the
style files, so write that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `pgr-`: `eq-ch21-pgr-…`, `fig-ch21-pgr-…`, `tab-ch21-pgr-…`,
`ex-ch21-pgr-…`, `der-ch21-pgr-…`, `prc-ch21-pgr-…`, `chl-ch21-pgr-…`. `\val` keys start with `s211-`. Label
the group table `tab-ch21-pgr-c2v`, the flow chart `fig-ch21-pgr-chart`, the elements figure
`fig-ch21-pgr-elements`, the Worked example `ex-ch21-pgr-assign`. Do not edit the chapter file
`SB/src/ch21.tex`, the opener stub, the placeholders, Chapters 0–20, the style files or the build scripts; if
you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive
elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit, headless: copy `tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to
`SB/axe_audit.js` and set its `FILTER` line there (never edit the shared file; other writers audit at the same
time) to `/^(Ch21\.S1|Ch21|Ch21\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s211/html/index.html sandboxes/s211/axe_audit.js sandboxes/s211/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s211/book_print.pdf --pages a-b` from ROOT with your
section's printed pages and fix any column that ends more than 10 percent of the text height short because of
your content. Run `python -I tools/si_comma_check.py sandboxes/s211` and
`python -X utf8 -I tools/prose_stats.py sandboxes/s211/src/ch21_01.tex` and meet `spec/voice_textbook.md` §6. Run
Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If the print build stops at
`\chaptersummary` with "perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the
HTML read *C*<sub>2</sub>, *σ*<sub>v</sub>′, *S*<sub>4</sub> and the point-group names sensibly (a screen reader
should hear "C sub 2 v", not a run of letters). The group table needs a marked header row, the operations as
column and row headings, and at most five columns; check it at 320 px. **Figures 1 and 2 are schematics** (TikZ,
built with the pipeline in `spec/figures_and_accessibility.md` §1): every schematic gets a human editor's
review; keep them clean, test them at column width, and give each a long description (Figure 1: every element
of each molecule and where it lies; Figure 2: the chart as an ordered list of questions with the branch each
answer takes). Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; a Worked example is required where a
quantitative relation is introduced, and this section's "relation" is the assignment procedure, so it has one.
Likely, in this order:

- **Lead, as text.** After the entry (§11): a molecule's symmetry is a short list of moves that leave it looking
  the same; the list is a group with a standard name, and the name alone says whether the molecule can carry a
  dipole or exist as two mirror-image forms.
- **Moves that leave a molecule unchanged, as text with Figure 1.** Element (the axis, plane or point) against
  operation (the move); *E*; *C*<sub>*n*</sub> by 360°/*n*, the principal axis; *σ*<sub>v</sub>, *σ*<sub>h</sub>,
  *σ*<sub>d</sub> (one sentence each, with where they lie relative to the principal axis); *i* (cite 19.3's g and u
  and 17.3's parity in one clause); *S*<sub>*n*</sub> as a rotation followed by a reflection in the perpendicular
  plane, with *S*<sub>1</sub> = *σ* and *S*<sub>2</sub> = *i*; methane's *S*<sub>4</sub> as the example where neither
  part alone is a symmetry operation. Water and ammonia drawn (Figure 1), with the C<sub>2v</sub> axis convention
  stated here (§2).
- **Operations that combine, as text with Table 1 and the Math note.** Doing *C*<sub>2</sub> and then
  *σ*<sub>v</sub>(*xz*) on water gives *σ*<sub>v</sub>′(*yz*): show it by following one labeled hydrogen (or a
  point off the axis). Table 1 (`tab-ch21-pgr-c2v`, the C<sub>2v</sub> group table, operations only, generated by
  the script from 3 × 3 coordinate transformations so that it cannot be mistyped; say in the caption which
  operation acts first): every product lies in the table, which makes the four a group (Math note). The order
  *h* = 4 (script). One or two sentences: the operations of ammonia do not all commute (a reflection followed by
  *C*<sub>3</sub> differs from *C*<sub>3</sub> followed by the reflection), shown in words or left to a Challenge.
- **Naming the group with a flow chart, as text with Figure 2.** The questions in order: linear (C<sub>∞v</sub>
  or D<sub>∞h</sub> by *i*)? several high-order axes (T<sub>d</sub>, O<sub>h</sub>, I<sub>h</sub>)? the principal
  *C*<sub>*n*</sub>; *n* perpendicular *C*<sub>2</sub> axes (D groups) or not (C and S groups); then
  *σ*<sub>h</sub>, *n* *σ*<sub>v</sub> or *σ*<sub>d</sub>, or none; the low groups C<sub>s</sub>, C<sub>i</sub>,
  C<sub>1</sub>. Walk H<sub>2</sub>O (C<sub>2v</sub>), NH<sub>3</sub> (C<sub>3v</sub>), CH<sub>4</sub>
  (T<sub>d</sub>), benzene (D<sub>6h</sub>) and C<sub>60</sub> (I<sub>h</sub>, its order from the script) through
  it, one or two sentences each; CO<sub>2</sub> (D<sub>∞h</sub>) and SO<sub>2</sub> (C<sub>2v</sub>) return here.
  The chart may simplify (S<sub>2n</sub> groups in a clause or a Practice item); say in the caption that it covers
  the groups of this book's molecules.
- **What the group forbids, as text.** Polarity: a dipole is a vector that every operation must leave unchanged,
  so it must lie in every element at once (along the principal axis of C<sub>*n*</sub> and C<sub>*n*v</sub>, in
  the plane of C<sub>s</sub>); any group with *i*, with more than one *C*<sub>*n*</sub> (*n* ≥ 2), or with a
  *σ*<sub>h</sub> perpendicular to the axis rules a dipole out. The measured dipoles of SO<sub>2</sub>,
  H<sub>2</sub>O and NH<sub>3</sub> (registry) against the zero-by-symmetry ones of CO<sub>2</sub>, CH<sub>4</sub>
  and benzene close the entry. Chirality: a molecule with no improper rotation (no *S*<sub>*n*</sub>, which
  includes no *σ* and no *i*) cannot be laid on its mirror image (`\term{chiral}`, `\term{enantiomers}`), so only
  the groups C<sub>*n*</sub>, D<sub>*n*</sub> (and C<sub>1</sub>) are chiral; a molecule can be chiral without a
  stereocenter (the Worked example or a Practice item shows one). Say in words that enantiomers rotate polarized
  light in opposite directions only if you can do so without a number; no optical rotation is stored.
- a **Common misconception** worded as the wrong idea, with molecules other than the entry's: "It is tempting to
  think that a molecule with polar bonds must be a polar molecule." Reply with BF<sub>3</sub> or CCl<sub>4</sub>
  (zero by symmetry) against CHCl<sub>3</sub> or NH<sub>3</sub> (measured dipole, registry): the bond dipoles add
  as vectors (19.4), and in a group with no direction common to all its elements they cancel exactly, whatever
  their size. "Not X but rather Y" if it reads naturally. The chapter varies its openers: 21.2 "Some students
  read …", 21.3 "A common reading of a forbidden band is …"; use "It is tempting to think".
- a **Worked example** (`ex-ch21-pgr-assign`): "Which point groups do three molecules belong to, and which of them
  can be polar or chiral?" Three molecules outside §2's list, one with a trap. Suggested: allene,
  H<sub>2</sub>C=C=CH<sub>2</sub> (D<sub>2d</sub>: its two CH<sub>2</sub> planes are perpendicular, so it has three
  *C*<sub>2</sub> axes and two *σ*<sub>d</sub> but no *σ*<sub>h</sub>, the trap being D<sub>2h</sub>);
  *trans*-1,2-dichloroethene (C<sub>2h</sub>: polar bonds, no dipole by *i*); and either
  bromochlorofluoromethane, CHBrClF (C<sub>1</sub>, chiral) or hydrogen peroxide in its twisted form
  (C<sub>2</sub>, chiral without a stereocenter). Method: the chart question by question. Answer: the group, then
  polar (yes or no) and chiral (yes or no) for each. What the student would ask: why allene is not D<sub>2h</sub>
  (follow the hydrogens under a reflection through the C=C=C axis). Your turn: *cis*-1,2-dichloroethene
  (C<sub>2v</sub>, polar; answer in brackets). Every count through `\val`.
- an optional **A look back** (for the chapter): the naming of symmetry in crystals before molecules could be
  drawn, text only, **only** if the registry note gives checked `history` entries; no image (no PD or CC BY image
  has been found or recorded). If you write it, keep it under 150 words; if not, say in your note what a source
  would need to confirm. Never two boxes of one type back to back.

Box count: Common misconception, Worked example, optional A look back (three at most).

Figures and table:

1. **The symmetry elements of water and ammonia** (`fig-ch21-pgr-elements`, TikZ schematic, two panels side by
   side or stacked at column width): water with its *C*<sub>2</sub> axis (*z*) and its two mirror planes, labeled
   *σ*<sub>v</sub>(*xz*) and *σ*<sub>v</sub>′(*yz*), the molecule drawn in the *yz* plane; ammonia viewed along its
   *C*<sub>3</sub> axis (or obliquely) with its three *σ*<sub>v</sub> planes. Angles from the registry geometries
   (through the script, written to a values file the TikZ source inputs, as `book/figures/src/ch20_01_values.tex`
   does). Message: water has one axis and two planes, ammonia one threefold axis and three planes. Planes drawn as
   outlines or light fills that pass the contrast rule (`spec/formatting.md` §11); labels as text.
2. **The flow chart** (`fig-ch21-pgr-chart`, TikZ): yes/no questions in boxes, arrows labeled "yes" and "no",
   groups at the leaves. It must read at column width; if it does not, set it across both columns
   (`figure*`) or split it into two linked charts. Long description: the questions in order with the outcome of
   each answer. Message: four or five questions name the group of any molecule in this book.
3. **Table 1** (`tab-ch21-pgr-c2v`): the C<sub>2v</sub> group table; caption first sentence states the point
   ("Every product of two symmetry operations of water is again one of its four operations").

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: point groups and
polarity of PCl<sub>5</sub>, SF<sub>6</sub>, XeF<sub>4</sub>, HCN and C<sub>2</sub>H<sub>2</sub> (one item); the
staggered and eclipsed forms of ethane (D<sub>3d</sub>, D<sub>3h</sub>) and which has *i*; why ozone is polar while
CO<sub>2</sub> is not (ozone's measured dipole, if the registry note stores it); whether alanine or a twisted
biphenyl is chiral, from the absence of an improper rotation (biology context); a (Math skill) item showing that
*S*<sub>2</sub> = *i* and *S*<sub>1</sub> = *σ* by following a point's coordinates; which isomers of
dichlorobenzene can have a dipole (materials context). Challenges 1–3, for example: build the group table of
C<sub>3v</sub> for ammonia by following labeled hydrogens and show that two of its products depend on the order;
the octahedral complex [Co(en)<sub>3</sub>]<sup>3+</sup> (D<sub>3</sub>) as a chiral ion with no stereocenter
carbon; the number of operations of T<sub>d</sub> counted from methane's elements (24, script). Each with a full
worked solution whose numbers come from the compute script. Vary contexts (atmosphere: ozone, CO<sub>2</sub>;
biology: amino acids; materials: C<sub>60</sub>, SF<sub>6</sub> as an insulating gas; the laboratory). Avoid
characters and species labels (21.2) and vibrations (21.3).

**Interactives.** None in the text. In your note, name where one would go: a rotatable 3D model of water,
ammonia, methane or allene in which the student switches each symmetry element on and watches the operation move
labeled atoms (Figure 1 and Table 1 are its static equivalent); and a clickable flow chart (Figure 2).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put
long qualifications after it rather than between subject and verb or verb and object; short fronted phrases and
varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Carbon dioxide and sulfur dioxide both have two polar bonds to a central atom, yet only sulfur
  dioxide has a dipole moment; how can that be decided without any calculation?
- **Answer:** A molecule's symmetry is the set of operations that leave it looking the same; the set is a group with
  a standard name, found in a few questions, and a dipole must lie in every symmetry element at once, which
  CO<sub>2</sub>'s center of inversion forbids and SO<sub>2</sub>'s group allows; the same group says whether the
  molecule is chiral.
- **Steps** (one per subsection):
  1. Moves that leave a molecule unchanged (elements and operations, Figure 1).
  2. Two moves in a row (the C<sub>2v</sub> group table, the Math note).
  3. Naming the group (the flow chart, Figure 2; the five molecules).
  4. What the group forbids (polarity, chirality; the misconception; the Worked example).
- **Entry: a puzzle.** Two triatomic molecules with polar bonds, one linear and one bent: the measured dipole of
  SO<sub>2</sub> (registry, in D) against none for CO<sub>2</sub>. By the end of the first page the reader knows
  that the answer is a matter of shape alone, and that the section will turn "shape" into a short list of moves
  with a name. The other Chapter 21 entries differ: 21.2 opens with the result itself (20.1's labels as rows of a
  table), 21.3 with a striking count (methane's nine vibrations and its two infrared bands).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **19.4** (`sec-ch19-polar`): dipole moment (term), debye, `eq-ch19-pol-dipole` (*μ* = *δeR*), Figure 19.8
  (`fig-ch19-pol-ionic`), measured dipoles of HF, HCl, HBr, HI, CO; Example 19.4 (`ex-ch19-pol-hf`, HF). Your
  polarity rule is new; the dipole as a quantity is 19.4's.
- **19.3** (`sec-ch19-diatomics`): gerade and ungerade (term "gerade"), from inversion through the center of a
  homonuclear diatomic; cite for *i*.
- **17.3** (`sec-ch17-spin`): parity (term), selection rule (term); one clause for *i*.
- **20.1** (`sec-ch20-hybrids`): Table 20.1 (`tab-ch20-hyb-pes`) and the names 1b<sub>1</sub>, 3a<sub>1</sub>,
  1b<sub>2</sub>, 2a<sub>1</sub> "as names", with the half-turn rule for a and b; Figure 20.2
  (`fig-ch20-hyb-walsh`, bending water). Your *C*<sub>2</sub> is that half turn.
- **20.2** (`sec-ch20-huckel`): benzene and its ring (Figure 20.4); **16.1** (`sec-ch16-ring`): benzene as a
  ring of electrons, angles in radians; context only.
- **16.2** (`sec-ch16-angmom`): vectors, `\vect`, the right-hand rule (Figure 16.3).

Molecules and data already used elsewhere: H<sub>2</sub>O (20.1, 20.3, 20.4: orbitals, energies, frequencies;
19.1: bond angle), NH<sub>3</sub> and CH<sub>4</sub> (19.1: bond angles and hybrids, Table 19.1
`tab-ch19-pai-angles`), benzene (16.1, 20.2), CO<sub>2</sub> (Part I thermodynamics), SO<sub>2</sub> (8.4, as a
reactant). Nothing on symmetry operations, point groups, polarity rules or chirality exists before Chapter 21; do
not repeat 19.1's bond-angle comparison.
