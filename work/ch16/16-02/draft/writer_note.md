# Writer note: Section 16.2 Angular momentum as a vector

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s162`. Prompt: `work/prompts/writer_common_v4.md`.

## Storyline (written before drafting)

- **Question:** Why can a measurement fix the length of an angular momentum and one of its components,
  but never two components at once, so that the vector can never point along the axis on which it is
  measured?
- **Answer:** Angular momentum is the cross product **L** = **r** × **p**. Once **p** becomes an operator,
  the three components no longer commute, [L̂x, L̂y] = iħL̂z, so only L² = l(l + 1)ħ² and Lz = m_l ħ are
  sharp together, and the vector lies somewhere on one of 2l + 1 cones about the chosen axis, never along
  it.
- **Entry:** the puzzle of the packet. For l = 1 the length is 2^(1/2) ħ ≈ 1.41ħ, yet the component along
  any axis we choose comes out as ħ, 0 or −ħ; classically, we could always turn the axis until it lies along
  the vector and read off its full length. The lead says that the explanation lies in how the components of
  a vector product behave as operators, so the section builds that product first. (16.1 opens with the
  result, 16.3 with orbital shapes.)
- **Steps** (one subsection each):
  1. *Arrows and their parts*: why rotation in space needs a vector (the axis is a direction); components
     and length (Math note); right-handed axes.
  2. *A product of two vectors that is a vector*: the cross product, its size (parallelogram area; a
     wrench as the physical picture), direction (right-hand rule), b × a = −a × b, the products of the
     axes, the components from them; Quick example; Figure 16.1.
  3. *The angular momentum of a moving point*: **L** = **r** × **p** and its components; units J s, the
     units of h; straight-line motion; for motion on a circle it points along the axis with length Iω
     (16.1), and the sign of m_l is its direction.
  4. *Three operators that do not commute*: the operators of the components; the Derivation of
     [L̂x, L̂y] = iħL̂z.
  5. *What can be known at once*: 14.4's rule, so one component at most; the example f = x + iy
     (eigenfunction of L̂z with ħ, not of L̂x); L̂² commutes with each; the eigenvalues stated (the one
     forward pointer, to 16.3); |m_l| ≤ l, unlike the ring; the puzzle settled.
  6. *Cones of allowed directions*: the vector model and space quantization; the Worked example (l = 2);
     Figure 16.2; correspondence for large l; the misconception (m_l = l is not along z).

## Files

- `sandboxes/s162/src/ch16_02.tex`; `ch16_02_practice.tex` (7 practice items, 3 challenges);
  `ch16_02_solutions.tex`
- `sandboxes/s162/compute/ch16/ch16_02.py` → `compute/out/ch16_02.tex`,
  `figures/ch16_02_cones.{pdf,svg,csv}`
- `sandboxes/s162/figures/src/ch16_02_cross.tex` (TikZ) → `figures/ch16_02_cross.{pdf,svg}`

## Length

3,450 words (tools/prose_stats.py) against the target of 4,000 (5 pages × 800); within the band
(3,200–4,800), 14 percent below the target. Printed, the section fills about 4.6 pages (pp. 6–10 of the
short book, starting below the chapter opener on p. 6). Why below: every item of the packet's scope is covered,
including the parts I added to reach toward the target where they teach something (the components of the
cross product derived from the products of the axes instead of stated; the wrench as the physical picture
of ab sin θ; straight-line motion and the dependence on the origin; the units of L as the units of h; the
eigenfunction example x + iy, z, x − iy for L̂z, not an eigenfunction of L̂x; what a measurement along a
second axis does; what the cone means for averages; equal energies of the orientations in empty space).
The packet's split gave 450 words to the Derivation box, which needs fewer in prose because its lines are
displays, and the displays (operators, the two products of the Derivation, the eigenvalues) take printed
space but few words. Beyond this, more words would be padding (spec/style_guide.md §13).

Prose stats: median sentence 21 words (above the 18 aimed for; the long ones are the derivational
sentences, none over 34 words), 3 short sentences (0.9 per 1,000), 40 paragraphs, 0 short paragraph
openers, 5 colons (1.5 per 1,000), no two colon sentences in a row. "Hence" twice (two in 3,400 words,
about the ceiling of one per 2,000), "accordingly" once, "notice", "very", "really" none. No paragraph
over six sentences (checked with a script that splits at sentence ends; the Derivation is split into four
paragraphs). The section does not end by summarizing itself (it ends on the misconception box). Numbers of
10,000 or more: none.

**Share of words before the main result:** the commutator, Eq. 16.4, appears after 1,932 of 3,450
words (56 percent); the eigenvalues, Eq. 16.5, after about 2,505 (73 percent). The share is high because the
cross product is taught in this section (outline decision 3) and occupies the first two subsections
(about 1,200 words). The lead states the puzzle and says that the cross product comes first because
the answer needs it.

## Paragraph first sentences, in order

(Box paragraphs marked; math replaced by its meaning.)

1. An electron in an atom can carry one unit of orbital angular momentum, in a state with quantum number l = 1.
2. The explanation lies in how the three components of angular momentum behave once they become operators.
3. *Arrows and their parts.* On the ring of Section 16.1 the particle could rotate about one fixed axis
   only, and its angular momentum was a single number with a sign.
4. An arrow in space is fixed by three numbers, its components along the x, y, and z axes, and we write
   it as the triple a = (a_x, a_y, a_z).
5. (Math note) The component a_x is the shadow that the arrow casts on the x axis, …
6. The three axes stand at right angles to each other, which Pythagoras's theorem needs, and they are
   arranged in one particular way, which matters for what follows.
7. *A product of two vectors that is a vector.* Angular momentum combines the position and the momentum
   of a particle into a third vector, and the rule that does this is the cross product, also called the
   vector product.
8. A wrench on a bolt shows why the sine belongs in this product.
9. The direction of a × b is perpendicular to both a and b, that is, perpendicular to the plane of their
   parallelogram.
10. The order of the factors therefore matters, unlike in ordinary multiplication.
11. The cross products of the axes themselves follow directly from the size and the right-hand rule.
12. These few products fix the components of every cross product, because the cross product shares two
    properties with ordinary multiplication: …
13. The pattern is easiest to remember through the same cyclic order.
14. (Quick example) For a = (1, 2, 0) and b = (0, 1, 2), Eq. 16.1 gives the components …
15. *The angular momentum of a moving point.* The angular momentum of a particle about a chosen origin is
    the cross product of its position and its momentum, L = r × p.
16. A particle need not move on a curve to have angular momentum.
17. We can check Eq. 16.2 against the rotation in a plane of Section 16.1.
18. A particle circling the other way passes the same point with p = (0, −mrω, 0), and its angular
    momentum points along −z.
19. As long as no torque, a twisting force about the origin, acts on the particle, L keeps both its size
    and its direction.
20. *Three operators that do not commute.* In quantum mechanics each component of momentum becomes an
    operator, p̂_x = −iħ ∂/∂x (Section 14.3), and in the same way for y and z, while a coordinate acts by
    multiplication.
21. Two different components of the angular momentum lack this freedom, because each operator contains a
    coordinate that the other differentiates.
22. (Derivation 16.1) We assume that the operators of Eq. 16.3 act on a function f(x, y, z) that is smooth, …
23. (Derivation) The derivative ∂/∂z acting on z ∂f/∂x needs the product rule …
24. (Derivation) On subtracting the second result from the first, the terms with xy cancel, …
25. (Derivation) The units of the two sides agree, …
26. *What can be known at once.* The commutators decide which components of the angular momentum can have
    sharp values together.
27. A simple function of the coordinates, f = x + iy, shows the rule at work.
28. The length of the angular momentum escapes this restriction, because the operator for its square
    commutes with each component.
29. The values that the square of the length and the z component can take are [Eq. 16.5], which we state
    here without proof.
30. Compared with the ring of Section 16.1, these values add a cap on the component.
31. The cap and the commutators together settle the puzzle of the opening.
32. *Cones of allowed directions.* The two sharp values lead to a picture, the vector model of angular
    momentum.
33. Repeated measurements on identically prepared states give the cone its meaning.
34. Relative to a chosen axis, the angular momentum can take only 2l + 1 orientations, one cone for each
    value of m_l.
35. (Example 16.1) An electron in a d orbital has l = 2, since the letters s, p, d, and f of general
    chemistry label l = 0, 1, 2, and 3; … (Method, Answer, Your turn)
36. Figure 16.2 draws the five cones of the Worked example in a side view.
37. (Misconception) Some students picture the angular momentum of a state with m_l = l as pointing
    straight along the z axis, since its component along z is as large as it can be.

## Numbers, registry, compute script

- Registry values used: `constants.h` (ħ = h/2π, printed 1.055 × 10⁻³⁴ J s) and `constants.m_e` (P16.4).
  **No registry value added.** The optional everyday rotating object (packet §5) was not used: none is
  stored, and the section needs none.
- Every other number is a chosen vector or quantum number, computed in `compute/ch16/ch16_02.py`
  (vector components, cone angles for l = 1, 2, 3, 100, the l = 33 threshold, the electron example).
- Printed results follow from printed inputs: asserts in the script check each case (for example
  5 × 0.9165 = 4.58 = 21^(1/2); each printed angle equals arccos of the printed cosine; 2.45 ×
  1.055 = 2.58; 1.29/1.055 = 1.22). Cosines of cone angles are printed to four figures so that this
  holds (0.5774 → 54.7°; three figures would give 54.8°). One value was dropped because it fails the
  rule: 3ħ in J s (3 × 1.055 = 3.165 rounds to 3.17, while 3ħ = 3.164 × 10⁻³⁴ J s).
- **Registry numbers check** (`work/ch15/flags_registry.json`, N1–N8): every finding concerns an entry
  this section does not read (CO line, lipoxygenase, corral, nuclides note, H2/D2 digits, STM locator,
  outline wording). Nothing to handle; the script reads only `h` and `m_e`, which no finding touches
  (said in the script's docstring).
- Angles print to 0.1° (90.0°, 45.0°), one convention throughout; the packet wrote 90° and 45°.
- The electron of P16.4 (100 pm from the origin, velocity components 1.00 × 10⁶ m s⁻¹) is chosen and
  said to be illustrative in the item.

## Notation (for `work/ch16/notation_proposals_ch16.md`)

- **a**, **b** general vectors, components a_x, a_y, a_z, length a = |**a**|; **r** = (x, y, z), **p** =
  (p_x, p_y, p_z), **L** = (L_x, L_y, L_z), L its length. Vectors as component triples; no unit-vector
  symbols (the axes are "the arrow of length one along x", written (1, 0, 0)).
- θ: the angle between two vectors (cross product, **r** and **p**), and in the vector model the angle
  between **L** and the z axis, said once to be 16.3's polar angle.
- L̂_x, L̂_y, L̂_z, L̂², p̂_x = −iħ ∂/∂x, [Â, B̂]. f(x, y, z) is the test function of the Derivation and
  of C16.2, P16.6 (14.4 not yet written; the fugacity f is Part I only).
- **Bold italic vectors: \boldsymbol fails in print.** With unicode-math (opchem-print.sty loads it, and
  amsmath's \boldsymbol needs a bold math version that TeX Gyre Termes Math lacks), `\boldsymbol{L}`
  prints as a plain italic L, with the font warning "Font shape TU/texgyretermes-math.otf(1)/b/n
  undefined". The HTML edition is right: LaTeXML writes the Unicode bold italic letters (𝑳, 𝒓, 𝒑). Per the
  packet I did not define a command; the source uses `\boldsymbol` throughout. **Request for the
  editor:** one line in `opchem-print.sty` after `\setmathfont{texgyretermes-math.otf}`:
  `\AtBeginDocument{\RenewDocumentCommand{\boldsymbol}{m}{\symbfit{#1}}}`. Tested in a scratch document
  with the book's math font and tagging (PDF/UA-2 MathML setup): the vectors then print bold italic,
  with no font warning. The print draft shows the vectors in plain italic until then; checkers should not
  read that as an error in the section. The figure files set their own bold italic labels (Figure 16.1
  uses `\symbfit` with TeX Gyre Heros bold italic, in its standalone file).

## Terms

`\term`: vector, cross product (with "vector product" named), right-hand rule, vector model, space
quantization. Not termed: component (7.4's sense), angular momentum, moment of inertia, angular velocity
(16.1), commutator, uncertainty principle (14.4), operator, eigenvalue (14.3). "Vector" is termed here
because Chapter 14 is not yet merged; if 14.x terms it, drop this `\term`. "Right-handed" (axes) is
printed in plain text with a definition, not termed.

## Cross-references to sections written in parallel

16.1 (`sec-ch16-ring`: L = Iω, I = mr², L_z = m_l ħ, −iħ d/dφ, angular velocity), 16.3
(`sec-ch16-rotor`: the one forward pointer, "finds the wavefunctions that carry these values and
confirms the factor l(l + 1) for l = 1 by substitution"; and twice as the owner of the polar angle and
the orbital shapes), 14.3 (`sec-ch14-operators`: p̂_x = −iħ ∂/∂x), 14.4 (`sec-ch14-uncertainty`: the
commutator, the rule that non-commuting observables are not sharp together, the postulates of
measurement, and the dot product, which the Math note cites there), 14.1 (`sec-ch14-schrodinger`: Euler's
formula), 13.2 (`sec-ch13-photons`: ħ = h/2π), 15.1 (`sec-ch15-box`: correspondence principle). The
chapter reader should check that 14.4 really gives the dot product a·b = a_x b_x + … = ab cos θ (the
packet says 14.4 offers it as a picture); if not, the Math note's citation should go and the sentence
stay. Also that 14.4 states the measurement postulate (a measurement leaves the state in an eigenstate
of the measured operator), which the paragraph settling the puzzle cites.

From Chapters 0–12: 0.2 (product rule, chain rule), 1.2 (velocity components), 2.5 (chain rule for
several variables, in C16.2), 5.2 (equality of mixed derivatives, Math note).

## Boxes and figures

Quick example (cross product of (1, 2, 0) and (0, 1, 2), length checked against ab sin θ), Derivation
16.1, Example 16.1 (l = 2, with Your turn l = 1), Common misconception ("Some students picture …"), one
Math note (components). No two boxes of a type adjacent. No In practice box, no history, no image.

- **Figure 16.1** (TikZ schematic, `figures/src/ch16_02_cross.tex`): two arrows, the shaded parallelogram
  (gold tint fill only), the product drawn upward, a curved arrow from a to b marking θ and the sense.
  Oblique view: x right, y into the page, z up (right-handed). No hand. Colors garnet, steel blue, navy;
  all labels as text (12 text elements in the SVG). Needs the human review that every schematic gets.
- **Figure 16.2** (matplotlib, computed): side view of the five l = 2 cones, solid garnet arrows, dashed
  steel-blue cone edges and rims, a dotted circle of radius 6^(1/2), the 35.3° angle marked; CSV of the
  five arrow tips. Alt text and long description through `\val`.

## Interactive candidates (none added)

1. Two vectors the reader drags in 3D, with **a** × **b** drawn and its components and length updated
   (static equivalent: Figure 16.1 and the Quick example).
2. The vector-model cones, rotatable in 3D, with a slider for l from 1 to about 10, showing the smallest
   angle shrinking (static equivalent: Figure 16.2 and the correspondence paragraph).

## Things I was unsure about

- **Measurement along a second axis.** The paragraph that settles the puzzle says that measuring L_x on
  a state with sharp L_z returns one of the values m_l ħ and leaves L_x sharp and L_z not. This is
  standard but rests on 14.4's postulates; a science checker may want it worded closer to 14.4 once that
  section exists.
- **"Space quantization becomes visible as separate levels in a field"** (one sentence, no story, no
  number): it stays clear of Stern–Gerlach and the Zeeman effect as the packet asks.
- **Averages on the cone.** ⟨L_x⟩ = ⟨L_y⟩ = 0 and ⟨L_x²⟩ = ⟨L_y²⟩ = ½[l(l + 1) − m_l²]ħ² in an
  eigenstate of L̂z; the text states this in words ("comes out positive as often as negative"; "carries on
  average half of the sharp sum") without proof.
- **Figure 16.1 proportions** are schematic (the drawn length of a × b is not the area); the caption says
  "Schematic, not to scale".
- The chapter opener is a stub and the chapter's other sections are placeholders, so the chapter summary
  shows only this section's Key idea.

## Builds and checks

All in `sandboxes/s162`, final builds of 2026-11-14 (late evening).

- `build_figures.ps1`: compute script and TikZ figure built (`ch16_02_cross`: PDF + SVG, 12 text
  elements). Both figures rendered and looked at; label overlaps in Figure 16.2 fixed (angle label
  moved off the m_l = 1 rim).
- `build_print.ps1`: no undefined references; veraPDF
  `PASS sandboxes\s162\book_print.pdf ua2`. The
  remaining overfull boxes and font warnings are in the Chapter 20 opener stub and from `\boldsymbol`
  (above), not from this section's layout.
- `tools/column_gaps.py` on PDF pages 12–17 (the section, printed pp. 6–11, and its practice items):
  0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems" (an earlier build warned about `\Bigl(`
  … `\Bigr)` split across align lines in the Derivation; the terms are now written one per line without
  split delimiters).
- **axe** (`tools/axe/audit_all.js`, FILTER `/^(Ch16\.S2|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**. Overflow at 320 px only on `Chx1.html` (the front-matter page that
  `work/short_sandbox_2026-11-14.md` already lists). The first audit found `Ch16.S2.html` (the two-column
  eigenvalue display, the commutator line of the Derivation) and the solutions page (three long inline
  formulas) wider than 320 px; fixed, and a script that lists elements beyond 320 px now finds none on
  `Ch16.S2.html`, `Ch16.Sx2.html` and `Chx4.Sx1.html` (scroll width 305 px).
  **How it was run:** the browser pane had no free tab for the whole session (nine tabs open, all other
  agents'; `tabs_create` refused with "tab cap reached" a dozen times over about an hour), and I did not
  touch other agents' tabs. I ran the unchanged `audit_all.js` (FILTER line substituted) in headless
  Chrome through the DevTools protocol instead, on the same server (`http://localhost:8770/sandboxes/s162/html/index.html`),
  with the same axe-core file, tags, widths and details states, since the script sizes its own
  iframes. Scripts: scratchpad `s162_axe_cdp.mjs` and `s162_overflow_cdp.mjs`. `axe.min.js` removed from
  `html/` afterward.
- `tools/prose_stats.py`: 3,450 words, median 21, short openers 0, colons 1.4 per 1,000.
- HTML check of the vectors: LaTeXML writes `\boldsymbol{a}` as the Unicode bold italic letter (𝒂) in
  MathML, so the HTML edition shows bold italic vectors; print does not (see Notation).
