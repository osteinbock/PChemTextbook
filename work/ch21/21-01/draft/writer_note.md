# Writer note: Section 21.1 Symmetry operations and point groups

Writer agent, 2026-11-15. Sandbox `sandboxes/s211`. Prompts: `work/prompts/writer_common_v4.md` and
`work/prompts/writer_part4_2026-11-15.md`; packet `work/ch21/21-01/packet.md`.

## Storyline (written before drafting)

- **Question.** Carbon dioxide and sulfur dioxide both join a central atom to two oxygen atoms by polar
  bonds, yet only sulfur dioxide has a dipole moment. How can that be decided without any calculation?
- **Answer.** A molecule's symmetry is the set of moves that leave it looking the same. The set is a
  group with a standard name, which a few yes-or-no questions find, and a dipole must lie in every
  symmetry element at once: the center of inversion of CO2 forbids one, while the group of SO2 allows
  one along its twofold axis. The same group says whether a molecule is chiral, by whether it has any
  improper rotation.
- **Steps (one subsection each).**
  1. Moves that leave a molecule unchanged: element and operation; E, C_n, the three kinds of mirror
     plane, i, S_n; the C2v axis convention; Figure 1 (water and ammonia).
  2. Two moves in a row: following a point through C2 and then sigma_v(xz); the C2v group table
     (Table 1); the Math note on a group; the order; point group as a term; ammonia's operations do
     not all commute.
  3. Naming the group: the Schoenflies names; the flow chart (Figure 2); water, sulfur dioxide,
     ammonia, methane, benzene, C60, the linear molecules, the low groups.
  4. What the group forbids: the polarity rule and the measured dipoles that close the entry; the
     misconception (BF3 against NH3); the chirality rule; the Worked example (allene, trans-1,2-
     dichloroethene, hydrogen peroxide).
- **Entry.** The CO2/SO2 puzzle with the measured dipole of SO2 and its bond angle. By the end of the
  first printed page (page 3 of the short book) the reader knows that the answer is a matter of shape
  alone and that the section turns "shape" into a list of moves with a name that decides polarity and
  chirality.

## Files

- `sandboxes/s211/src/ch21_01.tex` (section), `src/ch21_01_practice.tex` (6 practice items,
  3 challenges), `src/ch21_01_solutions.tex` (9 solutions, each ending in one `Answer: ...` line).
- `sandboxes/s211/compute/ch21/ch21_01.py` writes `compute/out/ch21_01.tex` and
  `figures/src/ch21_01_values.tex`.
- `sandboxes/s211/figures/src/ch21_01_elements.tex` (Figure 21.1) and `ch21_01_chart.tex`
  (Figure 21.2), both TikZ; built PDF and SVG in `figures/`.

## Length

Running text 3,230 words (prose_stats on a copy with Figure 2 and Table 1 treated as floats; the tool
does not strip `figure*` and `table`, so on the file itself it reports 3,687, which counts Figure 2's
long description and caption and the table). Target 3,200: on target. Practice, challenges and
solutions not counted. Split roughly as the packet proposed (lead 230, operations 900, combining 520,
naming 720, forbids including the box and the Worked example 820).

## Typography of symmetry (pending notation batch; in the form of `spec/notation.md` §9)

I followed the packet's proposal exactly and defined no macros:

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*, *C*<sub>*n*</sub>, *C*<sub>*n*</sub><sup>*k*</sup>, *σ*, *σ*<sub>v</sub>, *σ*<sub>v</sub>′, *σ*<sub>v</sub>″, *σ*<sub>h</sub>, *σ*<sub>d</sub>, *i*, *S*<sub>*n*</sub> | symmetry operations (italic letter, upright descriptive subscript; `E`, `C_n`, `C_3^2`, `\sigma_\mathrm{v}'`, `i`, `S_4`); the plane named in parentheses where it matters, *σ*<sub>v</sub>(*xz*) | 21.1 | proposed (packet) |
| *C*<sub>2v</sub>, *C*<sub>3v</sub>, *D*<sub>6h</sub>, *T*<sub>d</sub>, *O*<sub>h</sub>, *I*<sub>h</sub>, *C*<sub>∞v</sub>, *D*<sub>∞h</sub>, *C*<sub>s</sub>, *C*<sub>i</sub>, *C*<sub>1</sub>, *D*<sub>*n*d</sub> … | point groups (`C_{2\mathrm{v}}`, `D_{n\mathrm{h}}`, `T_\mathrm{d}`, `C_{\infty\mathrm{v}}`) | 21.1 | proposed (packet) |
| *h* | order of a group | 21.1 | proposed; Planck's *h* does not appear in 21.1 |
| *σ*<sub>v</sub>*C*<sub>2</sub> | product of operations, read right to left (first *C*<sub>2</sub>, then *σ*<sub>v</sub>); stated at Eq. 21.1 and again for Table 1 | 21.1 | proposed |
| *S*<sub>*n*</sub> = *σ*<sub>h</sub>*C*<sub>*n*</sub> | Eq. 21.1, `eq-ch21-pgr-sn` | 21.1 | numbered as the packet allowed |

Collisions checked in the section: *E* appears only as the identity (energy is said in words); *i*
only as the inversion; *σ* only as a mirror plane; *h* only as the order; *C* and *S* only as
operations. The C2v axis convention is stated in the text and drawn in Figure 1a (z along C2, the
molecule in yz, σv(xz) perpendicular to the molecule, σv′(yz) the molecular plane).

## Numbers and the compute script

- **Every count is computed**, never typed: the script builds a model of each molecule, finds all 3 × 3
  orthogonal matrices that carry the atoms onto themselves, classifies them (E, C_n^k, σ, i, S_n^k),
  and runs the flow chart of Figure 2 on the result. Orders (4, 6, 24, 24, 120, 8, …), numbers of axes
  and planes, and the C3v products reach the text through `\val{s211-...}`, small counts as words
  (`-w` keys). Group names are notation and are printed literally, but the script asserts the
  name it finds for each of the 28 molecules named in the text, the Worked example, the practice
  items and the challenges (dictionary `EXPECT`), and polarity and chirality likewise (`POLAR`,
  `CHIRAL`), so a mismatch stops `build_figures.ps1`.
- **Table 1** is generated: each cell is a `\val` holding the operation's symbol, from the product of
  the matrices (row after column). The script asserts the text's worked product
  σv(xz)C2 = σv′(yz), that every operation is its own inverse, and that C2v is abelian.
- **Model geometries.** Water, ammonia and SO2 use registry bond lengths and angles; everything else is
  an idealized shape (no coordinate is printed). Glycine, alanine and [Co(en)3]3+ are point models
  (each substituent or chelate ring a single pseudo-atom), which is also how P21.4 and C21.2 ask the
  student to treat them. A reviewer may want this said; the items already say "treat each group/ring
  as a single unit".
- **Registry values used** (no value added): SO2 dipole 1.633 D and angle 119.5° (new in the Chapter
  21–22 registry), H2O dipole 1.857 D, NH3 dipole 1.476 D, HCN dipole 2.980 D (P21.1 solution), bond
  lengths and angles of H2O, NH3 and SO2 for the models and Figure 1, CO2 bond length (model only).
  Dipoles printed to 0.001 D as the CCCBDB prints them; the water and ammonia angles are not printed in
  the text (only drawn), the SO2 angle is printed as stored. CO2's stored 0.000 D is deliberately not
  printed: the text says "zero by symmetry" (chapter rule). Note: H2O's value is μe and NH3's and
  SO2's are μ0 (registry comments); the text does not distinguish, which seems right at this level.
- **Registry check** (`work/ch21/flags_registry.json`, N1–N7): all findings concern Chapter 22 values;
  none touches 21.1. Said in the script's docstring.
- `si_comma_check`: 0 hits. Constants: none used.

## Things I was unsure about or could not follow

1. **Full-width flow chart.** Figure 2 needs both columns (it reads at about 8.5 pt there; at column
   width it would print at about 4.5 pt). `\figimage` sets the image at `\columnwidth`, and the style
   files have no wide variant, so inside `figure*` I wrote `\setlength{\columnwidth}{0.8\textwidth}`
   before `\figimage` (group-local; plain LaTeX, harmless in LaTeXML). **Request:** a
   `\figimagewide` command in both style files; then the line goes.
2. **Symbols as `\val` contents.** Table 1's cells and the C3v products in C21.1 are `\val` keys whose
   values are operation symbols (`$\sigma_\mathrm{v}'(yz)$` in the table, math-mode names without `$`
   for use inside math in the solution). This keeps the table generated, as the packet asked; tell me
   if `\val` should carry numbers only.
3. **Table 1 headers.** axe flagged `empty-table-header` (8 nodes) when the row and column headers held
   only math: native MathML in a `th` does not count as visible text for axe. The headers now read
   "first *C*<sub>2</sub>" (columns) and "then *C*<sub>2</sub>" (rows), with "Product" in the corner,
   which also spells out the order convention in every cell's headers. LaTeXML marks both the header
   row and the first column as headers. If the editor prefers bare symbols, the style needs a way to
   give math-only header cells text (a postprocess fix), which I did not touch.
4. **Schoenflies.** The text names "the Schoenflies symbols" as the standard name of the notation
   (revised rule 4), with no history, date or claim about the person; no registry entry needed. The
   optional A look back was **not** written: the registry has no checked `history` entry and no PD or
   CC BY image is recorded. A source would need to confirm, with page locators, when and by whom the 32
   crystallographic point groups were enumerated (Hessel 1830; Gadolin 1867) and Schoenflies's symbols
   (1891), and a PD image of a crystal-symmetry plate (for example from Haüy or Schoenflies) would have
   to be checked on its file page.
5. **No typed numbers, but some words for fixed counts remain** that I judged descriptive rather than
   results: "three hydrogen atoms" of NH3, "four different atoms on its carbon", "five-membered rings"
   in C21.2, "Five kinds of operation", the identity's "1" in C21.3's sum. Degrees appear only through
   `\SI{\val{...}}{\degree}`; angles of operations are given as 2π/n or "a third of a turn".
6. **Hydrogen peroxide's enantiomers** interconvert fast by rotation about the O–O bond. I did not say
   so (no registry source for the barrier); a science checker may want one sentence with a number.
7. **Chirality list.** The text says a chiral molecule's group is C1, Cn or Dn; T, O and I without
   planes are also chiral but rare. The flow chart likewise leaves out T, Th, O, I, and its caption
   says so in words.
8. **Misconception** uses BF3 (zero by symmetry) against ammonia (dipole printed earlier in the same
   subsection, not repeated in the box), as the packet allowed; no CHCl3 value is in the registry.
   "boron and fluorine lying far apart in Table 19.4" refers to the Mulliken table, which lists B and F
   but not N.
9. **Forward pointers.** One, to 21.2 ("each operation can also be written as a 3 × 3 matrix …
   where Section 21.2 takes up the story"), which 21.2 delivers. "Matrix" is cited to 20.2, where it is
   a term. 21.1 does not use the word "representation", characters or species labels.
10. **Practice reference in text.** The text cites C21.1 (`\ref{chl-ch21-pgr-c3v}`) for the
    non-commuting C3v products.

## Figures (both TikZ schematics: human review requested)

- **Figure 21.1** `fig-ch21-pgr-elements` (`figures/src/ch21_01_elements.tex`, values file from the
  script): (a) water in the yz plane with the C2 axis and both planes, oblique x axis; (b) ammonia
  viewed down C3 with three edge-on planes labeled σv, σv′, σv″ (σv through the top H, as C21.1
  needs). Bond angles to scale from the registry. Rendered and checked at column width; two rounds of
  label moves (the C2 label and the molecular-plane label had collided with the axis and a plane
  edge).
- **Figure 21.2** `fig-ch21-pgr-chart` (`figures/src/ch21_01_chart.tex`): five spine questions, side
  rows with yes-down/no-right; 15 leaves. Rendered; hyphenation in boxes switched off. Long
  description gives the questions in order with every branch.
- Table 21.1 `tab-ch21-pgr-c2v`, five columns, finding-first caption that states which operation acts
  first.

## Interactives (none in the text)

Where one would go: a rotatable 3D model of water, ammonia, methane or allene in which the student
switches each symmetry element on and watches the operation move labeled atoms (Figure 21.1 and
Table 21.1 are its static equivalent); and a clickable version of the flow chart (Figure 21.2) that
walks a chosen molecule through the questions.

## Style checks (prose_stats on the running text, floats removed)

3,230 words, 150 sentences, median 20 words, 6 sentences under 10 words (1.9 per 1k), 0 short paragraph
openers, 4 colons (1.2 per 1k), no short pairs. "hence" once, "accordingly" twice, no "notice",
"very" or "really"; no paragraph over six sentences in the running text; no sentence over 40 words
except the Your turn with its bracketed answer. The section ends on the Worked example, not on a
summary. No number of 10,000 or more.

**Share of words before the main result.** The point group (a named set of operations) first appears
at 42% of the running words; the main result, the rule that the group alone decides polarity, at
63%, and the measured dipoles that close the entry follow immediately. The entry states on page 1
that the name will decide polarity and chirality.

**MathML.** LaTeXML writes C_{2v} as C sub (2 ⁢ v) with an invisible times, and σv′(yz) as σ
sub v sup ′ followed by (y ⁢ z); a screen reader should say "C sub 2 v" and "sigma sub v prime of y
z". Not tested with a real screen reader.

## Paragraph first sentences, in order

- Carbon dioxide and sulfur dioxide look alike on paper, each a central atom bonded to two oxygen atoms.
- That argument works for three atoms that we can draw on a page, but it relies on drawing the bond dipoles and adding them, which soon becomes guesswork for larger molecules.
- A symmetry operation is a move of a molecule after which every atom occupies a position that an atom of the same element occupied before, so that the molecule is indistinguishable from the way it was.
- The simplest operation leaves the molecule exactly as it is, and every molecule has it.
- A rotation that turns a molecule by 2π/n about an axis and leaves it indistinguishable is written C_n, and its element is an n-fold rotation axis.
- A mirror plane carries each atom to the point at the same distance on the other side of the plane, and the operation, a reflection, is written σ.
- Two planes that both contain the z axis need names that tell them apart, and for molecules with the symmetry of water this book fixes the axes once.
- The inversion, i, carries every point (x, y, z) through a center of inversion at the origin to (−x, −y, −z), the point at the same distance on the opposite side.
- The fifth kind of operation combines a rotation and a reflection into a single move.
- Doing one symmetry operation after another is again a move of the molecule, and since each step leaves the molecule indistinguishable, so does the sequence.
- Table 21.1 collects all 16 products of the four operations of water, each found in the same way.
- (Math note) A group is a set with a rule for combining any two of its members, and the rule obeys four conditions, all visible in Table 21.1.
- The symmetry operations of a molecule therefore form a group, its point group, so called because every operation leaves at least one point of the molecule, its center of mass, in place.
- Point groups carry short names, the Schoenflies symbols, that record their main elements.
- The first question separates the linear molecules, whose rotations about the molecular axis by any angle at all are symmetry operations.
- Water passes through the chart in a handful of answers.
- Methane leaves the chart at the second question, because each of its four C–H bonds lies on a threefold axis.
- Buckminsterfullerene, C60, a hollow cage of carbon atoms, has its atoms at the corners of 12 pentagons and 20 hexagons, the pattern of a soccer ball.
- Linear molecules fall into two groups of infinite order, because a rotation about the molecular axis by any angle is a symmetry operation, written C∞.
- A dipole moment is a vector fixed in the molecule (Section 19.4), and a symmetry operation leaves the molecule, and with it the arrangement of its charges, indistinguishable.
- This rule settles the opening puzzle without a single arrow.
- (Common misconception) It is tempting to think that a molecule with polar bonds must be a polar molecule.
- The same group also decides whether a molecule differs from its mirror image.
- (Example 21.1) Which point groups do three molecules belong to, and which of them can be polar or chiral?

## Builds (final)

- `build_figures.ps1`: compute script passes all assertions; both TikZ figures PDF + SVG (chart 134,
  elements 42 text elements).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`. Section on printed pages 3–6 (PDF pages
  9–12); `column_gaps.py --pages 9-13`: 0 columns with a gap over 10%. An earlier layout left the
  Example 21.1 title alone at the foot of page 5; the added chirality sentences moved it to page 6.
- `build_html.ps1`, then the headless axe audit with the packet's FILTER (19 pages, 76 runs):
  0 violations, no overflow at 320 px (`sandboxes/s211/axe_result.json`). The first audit had found
  `empty-table-header` on Table 1 (fixed, item 3 above). `axe.min.js` removed afterward.
- `si_comma_check`: 0 hits.
