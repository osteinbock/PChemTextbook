# Section packet: 20.2 π electrons: delocalization and aromaticity

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s202/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2.

## 1. Assignment

- **Section:** 20.2 *π electrons: delocalization and aromaticity*, Chapter 20 *Larger molecules and
  electronic-structure calculations*, the second of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 250 words on the lead (3.2's number and Hückel); 400 on the Hückel
  approximations; 600 on matrices, eigenvalues and eigenvectors with ethene (taught here, decision 3); 450
  on butadiene, the numerical eigenvalues (Figure 1) and its delocalization energy; 400 on benzene and the
  Worked example; 350 on aromaticity and cyclobutadiene (Figure 2); 250 on the misconception; 500 on the
  HOMO–LUMO gap, the box and ring models and the colors of polyenes.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 20.2 | π electrons: delocalization and aromaticity | 4 | The Hückel approximations; secular determinants for ethene, butadiene and benzene; delocalization energy; aromaticity and the 4*n* + 2 rule; the HOMO–LUMO gap and the colors of polyenes, compared with the box model of Section 15.1 | Matrices and their eigenvalues; finding eigenvalues numerically (static code and a figure, a candidate for the interactives pass) |

  Outline decision 3: matrices and their eigenvalues are **taught inside this section, beyond a Math
  note** (they need more than four sentences and are not in Chapter 0). Write them as part of the text,
  with one or two Math notes for the small steps (for example, multiplying a matrix by a column).

  The title was renamed by the title check (draft 0.1 was "π electrons and the Hückel method", close to
  Atkins 9E.1 "The Hückel approximation" and Engel & Reid "Qualitative Molecular Orbital Theory for
  Conjugated and Aromatic Molecules: The Hückel Model"). Avoid these subsection headings (from memory, not
  from a checked contents page; the style checker checks): "The Hückel approximation", "Applications"
  (Atkins 9E); "Conjugated Hydrocarbons and Aromatic Hydrocarbons Can Be Treated by a π-Electron
  Approximation", "Butadiene Is Stabilized by a Delocalization Energy" (McQuarrie & Simon 10). Standard
  names ("The Hückel approximations", "The 4*n* + 2 rule") are acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("One p orbital per
  carbon", "Energies as the eigenvalues of a matrix", "Four carbons in a row", "Six carbons in a ring",
  "Rings that close a shell", "Longer chains, smaller gaps").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's): "a laptop now
  predicts the structure and vibrational frequencies of a medium-sized molecule in minutes; knowing what
  the calculation assumes decides whether to trust its numbers." No modern timing is stored, so no section
  prints a laptop time. Your section is the smallest electronic-structure calculation a student can do by
  hand and then by computer, and its assumptions decide what it can and cannot be trusted for: that is your
  share of the chapter idea.

## 2. Neighbors

**Before and after this section (Chapter 20):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 20.1 | Two views of the same bonds: hybrids and delocalized orbitals | 4 | Hybrid (localized) and delocalized molecular orbitals as two views of one wavefunction; the molecular orbitals of H<sub>2</sub>O and its photoelectron spectrum; bond angles from orbital energies (a Walsh diagram for AH<sub>2</sub>, qualitatively) | A linear combination as a change of basis, in words |
| 20.3 | Mean-field orbitals and the choice of basis | 4 | The Hartree–Fock idea: each electron in the average field of the others; iterating to self-consistency; Slater and Gaussian basis functions; minimal, split-valence and polarized basis sets; Koopmans' theorem and ionization energies; what Hartree–Fock misses | Iterating to a fixed point; convergence |

20.1 is written at the same time and is a placeholder in SB; cite it as `Section~\ref{sec-ch20-hybrids}`
for delocalized orbitals (term) and the change of basis. Its planned Key idea (not final): localized
bonds and delocalized orbitals are two descriptions of the same electrons, related by a change of basis
that leaves the total density unchanged; energies belong to the delocalized orbitals.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its own
sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or `\val`
keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation; the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>; the electron-pair picture of H<sub>2</sub>; **σ and π bonds (ethene's π bond from side-on p orbitals)**; sp, sp², sp³ hybrids; C–C, C=C, C≡C lengths (153.6, 133.9, 120.3 pm) | 19.1 |
| LCAO (term); *S*, *α*, *β* (terms: overlap, Coulomb and resonance integrals); **the 2 × 2 secular equations and the secular determinant (term)**; *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*); the asymmetry from *S*; H<sub>2</sub><sup>+</sup> | 19.2 |
| σ and π molecular orbitals; g and u; bond order; paramagnetism; photoelectron spectroscopy; HOMO (term) | 19.3 |
| Heteronuclear diatomics; unequal *α*; electronegativity; dipole moments | 19.4 |
| Localized and delocalized orbitals (terms) as one wavefunction; water's orbitals; hybrid s character from an angle; a qualitative Walsh diagram | 20.1 |
| **Hückel approximations (Hückel method, term); matrices, eigenvalues and eigenvectors (taught); the secular determinants of ethene, butadiene and benzene; cyclobutadiene; delocalization energy (term); *β* from 3.2's benzene number; aromaticity (term) and the 4*n* + 2 rule; LUMO (term) and the HOMO–LUMO gap (term), compared with 15.1's box and 16.1's ring; the colors of polyenes and the model's limits** | **20.2** |
| Hartree–Fock method, self-consistent field; orbital energies *ε*<sub>*i*</sub>; iteration; basis sets; Koopmans' theorem; what Hartree–Fock misses | 20.3 |
| Correlation energy; post-Hartree–Fock methods; density functional theory; geometries and frequencies; cost against accuracy; the worked calculation | 20.4 |

So in this section: cite 19.2 for *α*, *β*, *S*, the 2 × 2 determinant and its two roots (ethene is
19.2's H<sub>2</sub><sup>+</sup> problem with *S* set to zero: say so); cite 19.1 for ethene's π bond and the bond lengths;
cite 19.3 for the HOMO; cite 20.1 for delocalized orbitals. The matrix language is yours; 20.3 uses it
(cite-able by 20.3 as "the matrices of Section 20.2"). Do not touch the Hartree–Fock method or basis sets.

**Chapter 20's shared examples, so that no calculation is done twice.** 20.1: water, H<sub>2</sub>S, NH<sub>3</sub>.
**20.2: ethene, butadiene, benzene, cyclobutadiene, linear polyenes up to β-carotene (as Hückel chains),
and optionally the allyl and cyclopentadienyl systems in Practice items.** 20.3: helium and water. 20.4:
water and methanol.

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (the registry stores Å, so multiply by 100 in the script). Energies in
  kJ mol⁻¹ where a Part I quantity is compared (benzene's stabilization) and in eV where a spectrum is
  compared (1 eV per molecule corresponds to *eN*<sub>A</sub>, about 96.485 kJ mol⁻¹, computed from
  `constants.e` and `constants.N_A`); wavelengths in nm. Orbital energies in units of |*β*| where the model
  has no number.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.

**Overlap with Part III (written in parallel; cite by label only, never their numbers).**

- **15.1** (`sec-ch15-box`): the particle in a box applied to conjugated polyenes and to the **colors of
  cyanine dyes** (its examples; its registry entry holds the three oxacarbocyanines and β-carotene, with the
  box length and the electron count left as the writer's model choices). **The cyanine comparison is 15.1's:
  do not redo it.** You compare the Hückel chain with the box *model* (how the gap shrinks with chain
  length), with your own stated model choices; you may use β-carotene as the one measured polyene, citing
  15.1 for the box model, and you must not claim what 15.1's numbers were (it is a placeholder in SB). If your
  box numbers might differ from 15.1's because of a different box length, state your choice and let the
  chapter reader reconcile.
- **16.1** (`sec-ch16-ring`): the π electrons of a cyclic molecule as a particle on a ring; its registry
  note computes benzene's HOMO → LUMO for the ring at 211.7 nm, between the measured 204.2 and 254.8 nm bands,
  and says that electron repulsion splits the one model transition into three bands. **That benzene
  comparison is 16.1's**: cite it in a clause ("the ring model of Section 16.1 placed the first absorption in
  the right region"); do not repeat its calculation. Your ring formula's degenerate pairs are 16.1's ±*m*<sub>*l*</sub>
  pairs (cite: the same symmetry, the same pairing).
- **14.3** (`sec-ch14-operators`): eigenvalue equations for operators (term "eigenvalue" is probably 14.3's);
  a matrix eigenvalue equation is the same idea with a matrix in place of an operator. Cite 14.3; `\term`
  only what is new (matrix, eigenvector, characteristic equation if you name it).
- **18.1** (`sec-ch18-approx`): linear trial functions lead to secular equations; **19.2** (`sec-ch19-lcao`)
  solved the 2 × 2 case. Your Hückel equations are the same with more atoms: cite both in one sentence.
- **18.3** (`sec-ch18-pauli`): the Pauli principle (two electrons per orbital) for filling; **18.4**
  (`sec-ch18-terms`): Hund's rule for cyclobutadiene's two nonbonding electrons (cite in a clause).

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by
its target; a natural one is to 20.3 ("Section 20.3 removes the Hückel model's fixed parameters by computing
the field each electron feels"), which 20.3 delivers. Use it or none.

## 3. Prerequisites the reader brings

General chemistry and organic chemistry: conjugation, resonance structures of benzene (Kekulé structures),
aromaticity as a word and Hückel's rule as a recipe many have met, the colors of carrots and tomatoes as
"conjugated molecules" (qualitative). Part I: benzene's hydrogenation enthalpy against three cyclohexenes
(3.2, `sec-ch03-formation`, its stabilization number). Part III (parallel): the box model of conjugated
molecules (15.1), the ring (16.1), operators and eigenvalues (14.3), the variation principle and secular
equations (18.1), the 2 × 2 determinant (18.3), the LCAO with *α*, *β*, *S* (19.2), σ and π bonds (19.1),
HOMO (19.3), delocalized orbitals (20.1). Mathematics: determinants of 2 × 2 (18.3), polynomials and their
roots (a quadratic in *x*²), the cosine of multiples of an angle.

## 4. Notation (`spec/notation.md`)

**Listed:** *E*, *ψ* (§5); *S* overlap (§5; set to zero here); *λ* wavelength (§5); *h*, *c*, *e*, *N*<sub>A</sub>,
*m*<sub>e</sub> (§2).

**Not in notation.md; use these forms and list them in your note:**

- ***α***, ***β***: Coulomb and resonance integrals (19.2's forms; outline decision 9). *β* < 0; when you speak
  of its size, write |*β*|. Not spin functions.
- **Matrices:** bold upright or bold italic capital for a matrix, ***H*** (the Hückel matrix; propose bold
  italic as `spec/notation.md` §1 does for vectors, or bold upright: decide, say why), a bold lowercase
  ***c*** for the column of coefficients, **1** for the unit matrix (not *I*, which is the ionization energy in
  Chapters 19–20). Matrix elements *H*<sub>*ij*</sub> with italic atom indices *i*, *j*; coefficients *c*<sub>*i*</sub>. The
  Hamiltonian operator *Ĥ* (with hat) stays distinct from the matrix ***H***.
- ***x* = (*α* − *E*)/*β***, the reduced energy variable of a Hückel determinant (propose; *x*<sub>B</sub>, the mole
  fraction of Part I, always carries a label, and no position *x* appears in this section).
- **Level indices:** for a chain of *N* carbon atoms, *n* = 1, …, *N*, as for the box levels of 15.1 (so the
  two models' levels match one to one); for a ring, *m* = 0, ±1, ±2, … as 16.1's ring quantum number *m*<sub>*l*</sub>
  (write *m* and say it plays that role). Then write the **4*n* + 2 rule** as a name, and state it in words
  ("rings with 2, 6, 10, … π electrons"), so that its *n* never meets the chain index: if you write the rule
  with a symbol, use the index of the filled pairs explicitly and define it.
- ***N***, the number of carbon atoms in the π system (define it; it counts atoms here).
- ***E*<sub>π</sub>** (`E_\pi`), the total π energy, and the **delocalization energy** in words, or *E*<sub>deloc</sub>
  (`E_\mathrm{deloc}`), propose.
- **The HOMO–LUMO gap** as Δ*E* in words with its subscripts spelled out once, or Δ*E*<sub>HL</sub> (propose).

**Collisions:** *β* (Part V's 1/*k*<sub>B</sub>*T* is a different part); *λ* is the wavelength only (do not use it
for an eigenvalue: write eigenvalues as *E* or *x*); *N* (atoms here); *I* not used; *n* (chain index, and
the rule's *n*: above).

**Terms** (`\term` once each): Hückel method (or Hückel approximations), π electron approximation if it reads
as a term, matrix, eigenvector (and eigenvalue only if 14.3 does not term it: it does, by its outline row:
cite), characteristic equation (if named), delocalization energy, aromatic (aromaticity), antiaromatic if
used, 4*n* + 2 rule (Hückel's rule), lowest unoccupied molecular orbital (LUMO), HOMO–LUMO gap. Do not
`\term` Coulomb integral, resonance integral, secular determinant (19.2), HOMO (19.3), delocalized orbital
(20.1), conjugated polyene (15.1, probably), particle on a ring (16.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source; 3
should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every section; decide in your script how
to handle any that touch you, and say so in your note). **Yours: N10** (on the missing polyene maxima, below).
Hückel's history entry is supported by its title (N6 does not touch it). The Chapter 15–16
registry note (`work/ch15/registry_values.md`, with `work/ch15/flags_registry.json`) covers the cyanines,
β-carotene and benzene's bands.

**Your keys:**

- **Benzene's stabilization (3.2's number):** `species.C6H6.dHf_298_g` (82.9 kJ mol⁻¹),
  `species.C6H10.dHf_298_g` (−4.32), `species.C6H12.dHf_298_g` (−123.1), all gas, 298.15 K. Registry derive:
  hydrogenation enthalpies of cyclohexene −118.78 and benzene −206.00 kJ mol⁻¹; 3 × (−118.78) − (−206.00) =
  −150.3 kJ mol⁻¹. **3.2 printed these** (`s32-bz-h`, `s32-bz-3`, `s32-bz-diff`): recompute them in your script
  from the same keys (open `book/compute/ch03/ch03_02.py` and match its rounding so the printed values agree),
  and cite 3.2 for the result; never read 3.2's `\val` keys.
- **Bond lengths:** `species.C6H6.bond_length_CC_cccbdb` (1.397 Å; **not source-checked** in the Chapter 0
  check, CCCBDB was down, and not among the values the Chapter 19 check verified, since it was an existing
  key; 15.1 and 16.1 use it too: check the CCCBDB benzene page yourself if it is reachable, record the date
  in your note, and otherwise print it with the other bond lengths and say in your note that it is
  unverified), with ethane's C–C
  (1.536 Å) and ethene's C=C (1.339 Å) from 19.1's keys: benzene's bonds lie between single and double.
- **Absorption maxima:** `species.C40H56.uv_vis_absorption_hexane_photochemcad` (β-carotene, 451.0 nm in
  hexane, a polyene with 11 conjugated C=C, 22 π electrons); `species.C6H6.uv_bands_gas_james` (178.0 and
  204.2 nm, gas) and `species.C6H6.uv_absorption_cyclohexane_photochemcad` (254.8 nm, in cyclohexane): the two
  benzene entries come from different sources and phases, so keep them in separate sentences or say so;
  16.1 uses them, so cite 16.1 rather than build your own comparison on them.
- **History:** `history.huckel-benzene-1931` (Hückel 1931, Z. Phys. 70, 204; Crossref metadata; the paper was
  not read): attribute to Hückel only the treatment of benzene's π electrons in 1931 as the entry describes.
- **Constants:** `constants.h`, `c`, `e`, `N_A`, `m_e` (for the box model).

**Check values for your script** (computed by the packet agent, not to be typed; your script must reproduce
them): Hückel *x* values (*E* = *α* + *xβ*) for ethene ±1; butadiene ±1.618, ±0.618; hexatriene ±1.802,
±1.247, ±0.445; benzene 2, 1, 1, −1, −1, −2; cyclobutadiene 2, 0, 0, −2; delocalization energies 0.472|*β*|
(butadiene) and 2|*β*| (benzene) against isolated double bonds; HOMO–LUMO gap of a chain of 22 carbons
0.273|*β*|. With |*β*| = 75.2 kJ mol⁻¹ from benzene's 150.3 kJ mol⁻¹ (2|*β*|), the gap of benzene is 2|*β*| ≈
1.56 eV, far below its measured absorption (above 4.8 eV), and β-carotene's chain gap is about 0.21 eV, far
below 2.75 eV (451 nm). **This is the central caution of the section** (§10): one *β* cannot serve both
stabilization energies and spectra; the uniform chain also closes its gap too fast.

**Missing.** **No absorption maxima of the short linear polyenes** (butadiene, hexatriene, octatetraene)
from an open primary source: the registry agent found only a CC BY textbook (OpenStax Organic Chemistry,
217, 258, 290 nm, solvent not stated) and an unusable WebBook file. Do not add the textbook values unless
the part editor agrees (a secondary source without a solvent); compare trends in units of |*β*| and with the
box model instead, and use β-carotene as the one measured polyene. **Flag N10** found no open source for the
parent polyenes either; the PhotochemCAD collection (omlc.org, the book's source for β-carotene and the
cyanines) lists **1,4-diphenylbutadiene (in hexane) and 1,6-diphenylhexatriene (in cyclohexane)**, a
diphenylpolyene pair in different solvents whose maxima the checker did not read. You may add those two
with full source (opening the spectrum pages yourself, solvents stated), as end-capped polyenes that show the
red shift with chain length; they are not the parent polyenes, and the phenyl groups extend the π system, so
the Hückel chain must then include them or the comparison stays qualitative (say which). Otherwise keep the
measured comparison to β-carotene, and leave the cyanines to 15.1. No hydrogenation enthalpy of butadiene or
of cyclooctatetraene, and no data on cyclobutadiene (it is not isolable under ordinary conditions; say that
only with a source, or describe it as a model case: "a planar square ring of four carbons, as the Hückel
model treats it"). No bond-alternation lengths of long polyenes (the explanation of β-carotene's open gap is
qualitative and hedged). A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s202-…}` from `compute/ch20/ch20_02.py`. Values earlier chapters
printed are recomputed from the registry in your own script. In matplotlib labels write ° and * as plain
Unicode characters, never mathtext; π and β as plain Unicode Greek letters.

## 6. Math to explain at first use

The outline: "Matrices and their eigenvalues; finding eigenvalues numerically (static code and a figure, a
candidate for the interactives pass)". Decision 3: taught inside the section. Plan:

1. **In the text, not a Math note: matrices and their eigenvalues.** A matrix as a table of numbers that
   acts on a column of numbers (row times column, shown for 2 × 2); the Hückel equations for ethene as a
   matrix equation ***H c*** = *E* ***c***, an **eigenvalue equation** with the matrix in place of 14.3's
   operator (cite); its solutions require det(***H*** − *E* **1**) = 0, the condition 19.2's Math note gave for
   two equations (cite); the roots are the eigenvalues, and each root's column ***c***, normalized, is an
   **eigenvector**, the coefficients of one molecular orbital. Butadiene's 4 × 4 determinant gives a quartic
   in *x* that is a quadratic in *x*² (solve it exactly in a few lines), and benzene's 6 × 6 has the ring
   formula (or numbers from the script).
2. **Math note (one to four sentences): multiplying a matrix by a column**, at its first use: each entry of
   the result is a row of the matrix times the column, term by term, summed.
3. **Finding eigenvalues numerically, as text with Figure 1 and, if the build allows, a static listing.** For
   large matrices nobody expands the determinant: the numerical method a program uses repeats simple
   transformations until the matrix is diagonal (one sentence, no method named beyond that), and a student can
   check any eigenvalue by locating where det(***H*** − *E* **1**) changes sign (Figure 1, the determinant of
   butadiene against *x*, with its four zeros). **Static code.** The book has no code environment yet (no
   listings package in the tagged build; the packets of 10.3 and 11.2 showed steps instead). You may **try** a
   five-to-eight-line listing in the LaTeX kernel's `verbatim` environment (no new package), for example the
   Hückel matrix of butadiene built from a list of bonds and diagonalized with a standard numerical routine;
   keep it only if veraPDF still passes PDF/UA-2, the PDF tags it as text a screen reader can read, LaTeXML
   renders it as a `<pre>` block with no axe violation, and it reflows or scrolls acceptably at 320 px. If any of
   these fails, drop the listing, describe the procedure in three numbered sentences in the text, and say so in
   your note. Never runnable code, no `tryit`.

A cosine identity may be needed for the ring formula *E*<sub>*m*</sub> = *α* + 2*β* cos(2π*m*/*N*): if you derive it
(trial coefficients e<sup>2πi*mj*/*N*</sup>, 16.1's e<sup>i*mφ*</sup>, cite; Euler's formula, 14.1, cite), it is a
Challenge, not the text. Each Math note is one to four sentences; a step explained in a Math note is not
explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch10_03.tex` (a numerical method shown as steps and a figure, without code, following its packet),
`book/src/ch11_02.tex` (a fit done by the script and shown as a figure with a Math note), `book/src/ch03_02.tex`
(the benzene paragraph you build on), `book/src/ch01_04.tex` (roots of a polynomial found numerically, Math
note on the cubic), their practice and solution files, and `book/compute/ch10/ch10_03.py`. The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch20_02.tex` | replace the placeholder; starts `\section{$\pi$ electrons: delocalization and aromaticity}\label{sec-ch20-huckel}` (numbers as 20.2; check that the π in the heading reaches the contents, the running head, the PDF bookmarks and the HTML title correctly; if `$\pi$` misbehaves in a bookmark, use `\texorpdfstring` only if both builds accept it, otherwise ask in your note) |
| `SB/src/ch20_02_practice.tex` | `\practicegroup{sec-ch20-huckel}`, then `\practiceitem{prc-ch20-huc-…}{…}` and `\challengeitem{chl-ch20-huc-…}{…}` |
| `SB/src/ch20_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch20/ch20_02.py` | every number; writes `SB/compute/out/ch20_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch20_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch20/20-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P20.n and C20.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). In your
prose call them Practice items and Challenges.

Labels, hyphens only, free part starting with `huc-`: `eq-ch20-huc-…`, `fig-ch20-huc-…`, `tab-ch20-huc-…`,
`ex-ch20-huc-…`, `der-ch20-huc-…`, `prc-ch20-huc-…`, `chl-ch20-huc-…`. `\val` keys start with `s202-`.
Number the Hückel matrix equation (`eq-ch20-huc-eig`), the determinant condition (`eq-ch20-huc-det`), the
butadiene polynomial (`eq-ch20-huc-butadiene`), the ring formula (`eq-ch20-huc-ring`) and the chain formula
if you print it (`eq-ch20-huc-chain`); 20.3 may cite the matrix equation. Do not edit the chapter file
`SB/src/ch20.tex`, the opener stub, the placeholders, Chapters 0–19, the style files or the build scripts; if
you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements (no `tryit`, no `\tryit`).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s202/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch20\.S2|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s202/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s202/src/ch20_02.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its
`\keyidea`. **Matrices are the main reflow risk:** a 4 × 4 determinant in *x* fits a phone (about 300 px) only
if its entries are single symbols; benzene's 6 × 6 will not fit: show it only as a pattern in words or with
`\cdots`, or as a small table, and check the 320 px reflow; check that LaTeXML renders `vmatrix` and `pmatrix`
and that MathML reads them as matrices and determinants. If you keep a `verbatim` listing, run all the checks of
§6 item 3. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in
this order:

- **Lead, as text (after the entry, §11).** A model with one p orbital per carbon and two numbers, *α* and
  *β*, reproduces benzene's extra stability, explains why six π electrons in a ring are special, and orders the
  colors of polyenes; its fixed parameters also show where such a model stops.
- **One p orbital per carbon: the Hückel approximations, as text.** The π electrons treated apart from the σ
  framework (19.1's side-on p orbitals, cite); one 2p orbital per carbon; all Coulomb integrals equal to *α*;
  *β* only between bonded neighbors, zero otherwise; overlap set to zero (19.2's *S*, cite; the asymmetry of
  19.2 is lost, said in a clause). Each assumption stated plainly, as an approximation.
- **Energies as the eigenvalues of a matrix, as text with Math note 1 (ethene).** §6 item 1; ethene's two
  levels *α* ± *β*, the π bond's two electrons in the lower, and the eigenvectors (1, 1)/√2 and (1, −1)/√2: 19.2's
  pair with *S* = 0.
- **Four carbons in a row, as text with Figure 1 (butadiene).** The 4 × 4 determinant and its polynomial in *x*,
  solved exactly (script checks); the four levels and their nodes (0, 1, 2, 3, as in the box of 15.1, cite);
  *E*<sub>π</sub> for four electrons against two ethene π bonds: the **delocalization energy** (`\term`), 0.472|*β*|
  (script). Figure 1: the determinant against *x* with its four zeros, the "numerical" view (§6 item 3).
- a **Worked example** (`ex-ch20-huc-benzene`): "What resonance integral does benzene's extra stability
  imply?" Benzene's six levels from the ring formula (or the script), *E*<sub>π</sub> = 6*α* + 8*β*, against three
  ethene bonds 6*α* + 6*β*: delocalization energy 2|*β*|; set equal to 3.2's 150.3 kJ mol⁻¹ (recomputed, cite)
  to get |*β*| (script). What the student would ask: is this *β* the same as 19.2's for H<sub>2</sub><sup>+</sup>? (No:
  different atoms, distance and model; it is a fitted parameter.) Your turn: butadiene's predicted
  delocalization energy with that |*β*|, in kJ mol⁻¹ (answer in brackets; no measured value is stored, so say it
  is a prediction).
- **Rings that close a shell: aromaticity, as text with Figure 2.** The ring formula (`eq-ch20-huc-ring`):
  one lowest level and then degenerate pairs (16.1's ±*m* pairs, cite); filling them closes a shell at 2, 6,
  10, … electrons, the 4*n* + 2 rule (`\term`, stated in words); cyclobutadiene, as the planar square model:
  four electrons leave two in a degenerate nonbonding pair (Hund's rule, 18.4, cite), and its delocalization
  energy is zero (script), so the model gives no stabilization and an open shell (antiaromatic, if you term it;
  hedge any claim about the real molecule). Aromatic (`\term`) defined by the closed shell and the
  stabilization. Figure 2: the level diagrams of benzene and cyclobutadiene with electrons. Benzene's six equal
  bonds (139.7 pm, between 19.1's single and double bond, script) close the loop with 3.2's statement that its
  bonds are "neither single nor double" (cite).
- a **Common misconception** worded as the wrong idea: "Some students picture benzene as flipping back and
  forth between its two Kekulé structures, single and double bonds trading places." Reply: the molecule has
  one structure, with six equal bonds (the measured length); the two Kekulé structures are a bookkeeping device
  of the electron-pair picture (19.1's resonance in brief, cite), whose combination describes one state, not two
  alternating ones; the Hückel orbitals describe the same state directly, delocalized over the ring. "Not X but
  rather Y" if it reads naturally. The chapter varies its openers: 20.1 "It is tempting to think …", 20.3 "A
  common reading of …", 20.4 "It seems natural to expect …".
- **Longer chains, smaller gaps: the HOMO–LUMO gap and the colors of polyenes, as text with (optionally)
  Figure 3.** LUMO and HOMO–LUMO gap (`\term`s; HOMO is 19.3's): the gap of a chain of *N* carbons from the
  chain formula or the script, 2|*β*| for ethene, smaller for butadiene and hexatriene, and shrinking roughly as
  1/*N* for long chains, the same trend as 15.1's box model (cite; both models are uniform chains, so the
  agreement in trend is expected). Longer conjugated chains absorb at longer wavelengths, the ordering behind
  the colors of carotenoids. **Then the honest caution, with numbers from the script:** with the |*β*| from
  benzene's stability, the predicted gaps are several times too small (benzene's 2|*β*| against its first
  bands, cite 16.1 for those; β-carotene's chain gap against its 451 nm), and the uniform chain closes its gap
  too fast: real long polyenes alternate short and long bonds, which keeps the gap open (hedged, qualitative,
  no stored lengths). The model gives patterns (level order, degeneracies, nodes, the 4*n* + 2 rule, trends),
  not absolute energies. Optional Figure 3: the gap against *N* for the Hückel chain (in units of |*β*|) and the
  box model (with stated box-length choice), both on the same relative scale, normalized to ethene or to
  butadiene; only if it carries the trend better than one sentence and Table 1.
- **Optional Table 1** (`tab-ch20-huc-levels`): molecule, *N*, π electrons, *E*<sub>π</sub> in terms of *α* and *β*,
  delocalization energy/|*β*|, HOMO–LUMO gap/|*β*|; for ethene, butadiene, hexatriene, benzene,
  cyclobutadiene.

Box count: Worked example, Common misconception, plus one Math note; never two of a type adjacent. An In
practice box only if a real application with a stored number fits (none is planned: carotenoid colors are
15.1's ground, and graphene or conducting polymers would need sourced data). No A look back (the 1931 history
is a clause in the lead), no historical image.

Figures (two, optionally three):

1. **Eigenvalues are the zeros of a determinant** (`fig-ch20-huc-det`): det(***H*** − *E* **1**) for butadiene,
   in units of *β*⁴, against *x* from about −2.5 to 2.5 (or against *E* in units of |*β*| above and below *α*),
   computed; the four zeros marked and labeled with their values (from the script); a thin zero line. Message:
   the four orbital energies of butadiene are where its secular determinant crosses zero.
2. **Six electrons close a shell, four do not** (`fig-ch20-huc-rings`): Hückel level diagrams of benzene and
   cyclobutadiene side by side (computed eigenvalues), levels as short horizontal lines on an axis in units of
   |*β*| relative to *α*, electrons as arrows (two parallel arrows in cyclobutadiene's nonbonding pair).
   Message: benzene's six π electrons fill three bonding levels, while cyclobutadiene's last two sit in
   nonbonding levels.
3. **Optional: the gap shrinks with chain length** (`fig-ch20-huc-gap`), as above.

Each figure with caption (finding first; "computed from the Hückel model"), alt text and long description
through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where
it really helps), for example: the Hückel levels of the allyl system (three carbons), and the π energies of the
cation, radical and anion (Math skill: a 3 × 3 determinant expanded along its first row); the
cyclopentadienyl anion from the ring formula, and whether it satisfies the 4*n* + 2 rule; showing that
(1, 1)/√2 is an eigenvector of ethene's matrix (Math skill: matrix times column); hexatriene's delocalization
energy in units of |*β*| and in kJ mol⁻¹ with benzene's |*β*| (a prediction); the HOMO–LUMO gaps of ethene,
butadiene and hexatriene in units of |*β*|, and their ratios compared with the box model's ratios (cite 15.1);
the coefficients of butadiene's HOMO from the script and where its nodes lie. Challenges 1–3, for example:
derive the ring formula from trial coefficients that repeat around the ring (cite 16.1 and 14.1 for the
complex exponential); show that the chain gap approaches 2π|*β*|/(*N* + 1) for long chains and compare with
the box model's dependence on *N* for a box whose length grows in proportion to *N*; cyclobutadiene against two
ethenes, and why a planar square ring would distort (hedged). Each with a full worked solution whose numbers
come from the compute script. Vary contexts (dyes and pigments, the laboratory, materials). Avoid the cyanines
(15.1), benzene's absorption bands as a new calculation (16.1), heteroatoms (no stored parameters) and
Hartree–Fock (20.3).

**Interactives.** None in the text. In your note, name where one would go: a Hückel solver in which the student
draws a chain or ring of up to about twelve carbons and sees the levels, the electrons and the
delocalization energy (Figures 1 and 2 and the listing, if kept, are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put
long qualifications after it rather than between subject and verb or verb and object; short fronted phrases
and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does benzene lie 150 kJ mol⁻¹ below three ordinary double bonds, and why are rings of six
  π electrons special?
- **Answer:** Spreading the π electrons over all six carbons lowers their energy by 2|*β*| in the Hückel model,
  which fixes |*β*| from 3.2's number; rings with 2, 6, 10, … π electrons fill closed shells of degenerate
  pairs, while four leave two electrons unpaired; the same matrix arithmetic orders the HOMO–LUMO gaps of
  chains, but a model with one fixed *β* gives patterns, not absolute energies.
- **Steps** (one per subsection):
  1. One p orbital per carbon (the approximations).
  2. Energies as the eigenvalues of a matrix (matrices, ethene, Math note).
  3. Four carbons in a row (butadiene, numerical eigenvalues, delocalization energy, Figure 1).
  4. Six carbons in a ring (benzene, Worked example, the misconception).
  5. Rings that close a shell (4*n* + 2, cyclobutadiene, Figure 2).
  6. Longer chains, smaller gaps (gaps, colors, box model, the caution).
- **Entry: a number the book already has, and a historical episode.** Section 3.2 found benzene
  150 kJ mol⁻¹ lower in enthalpy than three cyclohexene double bonds (cite, recomputed), and could only say
  that its bonds are "neither single nor double"; in 1931 Hückel treated benzene's π electrons with the model
  this section builds (attribute only what the history entry supports). By the end of the first page the reader
  knows that the section explains that number and the special status of six π electrons. The other Chapter 20
  entries differ: 20.1 a puzzle (water's two lone-pair bands), 20.3 the method itself, 20.4 a striking number.

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **3.2** (`sec-ch03-formation`): "Bond enthalpies fail badly where the bonds of a molecule do not act as
  independent units, and benzene is the classic case": hydrogenation of benzene (`s32-bz-h`), three times
  cyclohexene (`s32-bz-3`), the difference (`s32-bz-diff`), "Its six carbon–carbon bonds are all equivalent,
  neither single nor double". Also the Quick example on cyclohexene's hydrogenation (**taken**) and the
  Challenge `chl-ch03-frm-benzene` (benzene's atomization enthalpy from bond enthalpies: **taken**). You cite
  the stabilization and explain it; do not redo the hydrogenation arithmetic as a new example.
- **5.1** (`sec-ch05-gibbs`): benzene among the compounds with Δ<sub>f</sub>*G*° > 0 (Table 5.2); context only.
- **7.2–7.4**: benzene–toluene mixtures (as liquids); unrelated.
- **2.5** (`sec-ch02-dependence`): benzene's expansion coefficient (Table 2.3); unrelated.
- **0.1** (`sec-ch00-units`): photon energy and wavelength, `eq-ch00-uni-photon`; cite for converting a gap to a
  wavelength.

Molecules and data already used elsewhere: benzene as a liquid and as a thermochemical example (Chapters 2–7);
cyclohexene's hydrogenation (3.2). In Part III (parallel, cite only): the cyanines and β-carotene (15.1's box
model), benzene's absorption bands and the ring model (16.1). Nothing on Hückel theory, matrices or aromaticity
exists before this section.
