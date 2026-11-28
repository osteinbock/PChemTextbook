# Chapter 21 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch21_0*.tex`), the three writer notes
(`work/ch21/21-0N/draft/writer_note.md`) and the deferred notation questions of the three editor logs. Format of
`spec/notation.md` §9. Nothing here is decided. Each line lists where the form is used now, so that a decision tells
the editors what to change.

## Background

- The outline (`outline/part4_spectroscopy.md`, Decisions item 7) left open whether the operations are upright or italic.
  The packets proposed **italic operations, upright species**. All three sections follow that, except where noted below.
- 21.2 editor log, deferred item 4: "The writer's Chapter 21 notation proposals (operations italic, species upright,
  chi, Gamma, D(R) via \vect, n(Gamma_i)) remain pending in the writer note."
- 21.1 and 21.3 editor logs: no deferred notation question. 21.2 editor log B2/B9 (book-level, not notation as such):
  the character-table header cells are set as text (`\textit{C}\textsubscript{2}`, `\textit{σ}$'_\mathrm{v}$`) because axe
  rejects math-only header cells; in HTML the italic letters currently render upright bold. If the operations stay
  italic, that build fix is needed for the headers to match the text.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*, *C*<sub>*n*</sub>, *C*<sub>*n*</sub><sup>*k*</sup> (e.g. *C*<sub>3</sub><sup>2</sup>), *σ*, *σ*<sub>v</sub>, *σ*<sub>v</sub>′, *σ*<sub>v</sub>″, *σ*<sub>h</sub>, *σ*<sub>d</sub>, *i*, *S*<sub>*n*</sub>; the plane named in parentheses where it matters, *σ*<sub>v</sub>(*xz*), *σ*<sub>v</sub>′(*yz*) | symmetry operations (and their elements): italic letter, upright descriptive subscript; LaTeX `E`, `C_n`, `C_3^2`, `\sigma_\mathrm{v}'`, `i`, `S_4` | 21.1–21.3 (packets; all three writer notes) | proposed; alternative is upright operations |
| *C*<sub>∞</sub> | rotation by any angle about the axis of a linear molecule | 21.1 | proposed |
| *C*<sub>2v</sub>, *C*<sub>3v</sub>, *C*<sub>2h</sub>, *C*<sub>s</sub>, *C*<sub>i</sub>, *C*<sub>1</sub>, *C*<sub>∞v</sub>, *D*<sub>2d</sub>, *D*<sub>3h</sub>, *D*<sub>6h</sub>, *D*<sub>∞h</sub>, *D*<sub>*n*d</sub>, *T*<sub>d</sub>, *O*<sub>h</sub>, *I*<sub>h</sub>, *S*<sub>2*n*</sub> | point groups (Schoenflies symbols): italic letter, upright descriptive subscript; `C_{2\mathrm{v}}`, `T_\mathrm{d}`, `D_{\infty\mathrm{h}}` | 21.1–21.3 | proposed |
| *σ*<sub>v</sub>*C*<sub>2</sub>; *S*<sub>*n*</sub> = *σ*<sub>h</sub>*C*<sub>*n*</sub> (Eq. 21.1) | product of operations read right to left (right-hand factor acts first); the same order for products of matrices | 21.1 (stated), 21.2 (Math note) | proposed |
| *h* | order of a group | 21.1–21.3 | proposed; collides with Planck's *h*, which does not appear in Chapter 21 (rule: write the order in words if both would meet) |
| A<sub>1</sub>, A<sub>2</sub>, B<sub>1</sub>, B<sub>2</sub>, E, T, T<sub>1</sub>, T<sub>2</sub>, A<sub>1g</sub>, A′, A″ | symmetry species (irreducible representations), upright: `\mathrm{A}_1`, `\mathrm{A}_{1\mathrm{g}}` | 21.2, 21.3 | proposed. 22.5 writes `\mathrm{A_1}`, `\mathrm{B_2}` (flag C13): the LaTeX form should be fixed with the symbol |
| a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub>, a<sub>2</sub>, e; 1b<sub>1</sub>, 3a<sub>1</sub> | lowercase upright species for one orbital or one mode, with a leading numeral counting from the lowest (as 20.1) | 21.2, 21.3 (20.1 used them as names) | proposed |
| *χ*(*R*), *χ*<sub>*i*</sub>(*R*), *χ*<sub>Γ</sub>(*R*) | character of operation *R* in a representation; in species *i* | 21.2 (Eq. 21.2, `eq-ch21-chr-trace`), 21.3 | proposed; collides with electronegativity *χ* (19.4) and the basis function *χ*(*r*) (20.3): different chapters |
| Γ with a descriptive subscript: Γ<sub>2p</sub>, Γ<sub>NH</sub>, Γ<sub>3*N*</sub>, Γ<sub>vib</sub>; Γ<sub>*i*</sub>, Γ<sub>1</sub>, Γ<sub>2</sub> for a species | a representation (upright capital gamma as the math font sets it) | 21.2, 21.3 | proposed; no line width Γ in Chapter 22 |
| **D**(*R*) via `\vect{D}`; **D**′(*R*) in a second basis; *D*<sub>*kk*</sub>(*R*) its diagonal entries | matrix representative of operation *R* (bold italic, as 20.2's **H**) | 21.2 | proposed; the book has no separate matrix style yet (decide with 20.2's **H**, **c**, **1**) |
| **M**, **P**, **Q** via `\vect`; **1** (`\mathbf{1}`, 20.2) | change-of-basis matrix and two generic matrices (Math note on the trace); unit matrix | 21.2 | used locally; **S**, **A**, **B** avoided on purpose (operations, species) |
| *R* | a general operation inside a sum | 21.2, 21.3 | proposed; **collides with *R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub> in the same sections and tables** (standard in chemistry; record in §8) |
| *R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub> | rotations about the axes (character-table column) | 21.2, 21.3 | proposed |
| *n*(Γ<sub>*i*</sub>), *n*(A<sub>1</sub>) | number of times a species occurs in a representation (reduction formula, Eq. 21.3, `eq-ch21-chr-reduce`: *n*(Γ<sub>*i*</sub>) = (1/*h*) Σ<sub>*R*</sub> *χ*(*R*) *χ*<sub>*i*</sub>(*R*)) | 21.2 | proposed. **21.3 writes *n*<sub>*i*</sub> and "species *i*"** in a second, unnumbered display (ch21_03.tex line 90; flag C2): one form to be chosen, then 21.3 cites Eq. 21.3 |
| class names with their size, 2*C*<sub>3</sub>, 3*σ*<sub>v</sub>, 8*C*<sub>3</sub>, 6*S*<sub>4</sub> | a class and the number of operations in it (character-table headers) | 21.2 (size through `\val`), 21.3 (typed) | decision needed: notation (literal) or a count (`\val`) (flag C20) |
| Γ<sub>1</sub> × Γ<sub>2</sub> | direct product of representations (× rather than ⊗) | 21.3 (Math note) | proposed |
| Γ<sub>1</sub> × Γ<sub>2</sub> ⊃ A<sub>1</sub> | "the reduced product contains A<sub>1</sub>" (Eq. 21.4, `eq-ch21-sel-rule`; a new sign for the book, defined in words after the display) | 21.3 | proposed |
| *φ*<sub>a<sub>1</sub></sub>, *φ*<sub>b<sub>2</sub></sub> = (1s<sub>A</sub> ± 1s<sub>B</sub>)/√2 | water's hydrogen SALCs, overlap neglected (said in the text), `\varphi` as 20.1's Eq. 20.1 | 21.3 | proposed; `\varphi` is also the angle of a mirror plane from the *x* axis in 21.2's P and C items (different section) and the book's azimuth |
| *x*, *y*, *z*; *z* along *C*<sub>2</sub>, molecule in *yz*, *x* perpendicular (C<sub>2v</sub> axis convention) | the chapter's fixed axes for water-like molecules | 21.1 (stated), 21.2, 21.3, 22.5 | proposed as a book convention; note the two practice items that place CH<sub>2</sub>Cl<sub>2</sub> oppositely (flag C6) |

## Collisions to record in `spec/notation.md` §8

| Symbol | Meanings | Present rule in Chapter 21 |
| --- | --- | --- |
| *E* / E | identity operation (italic); doubly degenerate species (upright); energy | energy never written *E* in Chapter 21 (said in words); the 21.2 misconception box teaches the italic/upright difference |
| T<sub>1</sub>, T<sub>2</sub> | triply degenerate species (21.3, T<sub>d</sub>); first triplet state T<sub>1</sub> (23.2, also upright) | different chapters; 23.2 already says the letters are labels |
| *S*<sub>*n*</sub> / S<sub>1</sub> | improper rotation (italic); singlet state S<sub>1</sub> (23.2, upright); entropy *S*; overlap *S* (19.2) | entropy and overlap do not appear in Chapter 21; 21.3 normalizes its SALCs with √2 to avoid *S* |
| *i* / i | inversion (italic); imaginary unit (upright) | i does not appear in Chapter 21 (C<sub>3v</sub> characters are real) |
| *σ* | mirror plane (italic, with subscript); σ orbital label (19.3); shielding constant *σ* (24.2); cross-section; Lennard-Jones size | the packets call 19.3's orbital label upright, but 19.3 and 21.3 (line 77, "their $\sigma$ and $\pi$ orbitals") set it as plain `$\sigma$`, which is italic like the mirror plane; decide whether orbital labels become upright (`\upsigma` or equivalent) or the rule is "a mirror plane always carries a subscript" |
| *C*<sub>*n*</sub> | rotation; heat capacity *C*; third virial coefficient *C* | never meet in Chapter 21 |
| *h* | order of a group; Planck constant | Planck's *h* does not appear in Chapter 21 |
| *χ* | character; electronegativity (19.4); basis function (20.3) | different chapters |
| *R* | general operation; rotation *R*<sub>*x*</sub>; gas constant; internuclear distance (19) | gas constant and *R* of Chapter 19 absent; *R* and *R*<sub>*x*</sub> meet in 21.2 and 21.3 tables and sums |
| *n* | reduction coefficient *n*(Γ<sub>*i*</sub>); order *n* of an axis *C*<sub>*n*</sub>; principal quantum number | *n* of an axis and *n*(Γ<sub>*i*</sub>) both appear in Chapter 21 but in different sections (21.1 axes, 21.2–21.3 reductions); 21.3 uses both (C<sub>3</sub> axes and *n*(A<sub>1</sub>)) without confusion |
| *N* | number of atoms (3*N* − 6); amount, population | only the number of atoms in 21.3 |
