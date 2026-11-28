# Writer note: Section 19.1 Potential-energy curves and the electron-pair bond

Writer agent (claude-opus-5-5), 2026-11-14, prompt writer_common_v4, packet of 2026-11-14.
Sandbox: `sandboxes/s191` (short book, Part III). Files: `src/ch19_01.tex`,
`src/ch19_01_practice.tex`, `src/ch19_01_solutions.tex`, `compute/ch19/ch19_01.py`,
`figures/ch19_01_curve.{pdf,svg,csv}`, `figures/ch19_01_vb.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question:** What holds two hydrogen atoms together, and how deep is the hold?
- **Answer:** Two electrons with paired spins, shared between both nuclei, lower the energy of the
  molecule along a potential-energy curve whose well is 4.748 eV deep (script), but the bond breaks
  for less, 4.478 eV, because the molecule keeps its zero-point energy; the same pairing, with s and
  p orbitals mixed to point along the bonds, describes the bonds and angles of methane, ethene and
  acetylene.
- **Entry:** a historical episode, the 1927 paper of Heitler and London (only what its title
  supports, flag N6), turned at once into the physics: paired spins attract, parallel spins repel,
  and the Lewis electron pair gains a physical reason. The lead says that the section draws the
  curve, measures its depth and carries the pairing to bond angles.
- **Steps (one subsection each):**
  1. *Electrons follow the nuclei*: the mass ratio, the Born–Oppenheimer approximation, the curve
     as the one-dimensional case of 11.1's surface; H2 and D2 share one curve.
  2. *A well with a floor above its bottom*: R_e, D_e, the zero-point level, D_0; the curvature
     (Math note) as 15.3's force constant; D_0 at 0 K against 3.2's bond enthalpy at 298.15 K;
     Worked example (HF, Your turn N2).
  3. *Two spins and one bond*: the spin-paired product function, its computed curve against the
     measured one (Figure 2), the exchange term as the source of most of the bond, ionic
     structures and resonance in brief.
  4. *Bonds along the axis and beside it*: σ and π; C–C, C=C, C≡C lengths; 3.2's second bond.
  5. *Mixing s and p to match the angles*: one bond per unpaired electron, carbon's four bonds,
     sp³, sp², sp against measured angles (Table 1), C–H lengths, NH3 and H2O, the misconception.

## Length

`prose_stats`: 3,005 words (includes about 70 words of table cells; equations not counted),
153 sentences, median 19 words, 0 short paragraph openers, 2 colons (0.7 per 1,000), "hence" 2,
"notice" 1, "very"/"really" 0. Target 3,200 (4 pages × 800); range 2,560–3,840. I end about 6%
below the target because the outline's scope is covered: the packet's split (650 words on the
pair picture, 650 on hybrids) is met, and the remaining budget would have gone into padding. The
section prints on exactly four pages (9–12 of the short book), so the page budget holds.
Share of words before the main result: the well depth (4.748 eV) and the reason the bond breaks
for less are stated in the lead at 3.5% of the words; the derived numbers (D_0, E_0, D_e of H2)
arrive at 30%.

## First sentences of the paragraphs, in order

1. In 1927, Walter Heitler and Fritz London published a paper whose title promises a quantum-mechanical account of the interaction of neutral atoms and of the homopolar bond.
2. A proton is 1836 times heavier than an electron, so the electrons of a molecule move far faster than its nuclei.
3. Separating the two motions in this way is the Born–Oppenheimer approximation.
4. Notice that the masses of the nuclei do not enter Eq. 19.1, only their charges and positions.
5. The potential-energy curve of the hydrogen molecule (Figure 19.1) has three parts.
6. The depth of the minimum below the separated atoms is the well depth D_e.
7. Near its minimum the curve is close to a parabola, [Eq. 19.2].
8. (Math note) At the bottom of a well the slope dV/dR is zero, and this condition fixes R_e.
9. For H2 the measured vibrational wavenumber and the reduced mass give k_f = 575.1 N m⁻¹.
10. The molecule itself never rests at the bottom of its well.
11. Of the two, the dissociation energy is the one that thermochemistry measures.
12. The bond dissociation enthalpy of H2 in Section 3.2, 436.0 kJ/mol, is 3.9 kJ/mol more than D_0, yet the two numbers describe the same bond.
13. (Example 19.1) Hydrogen fluoride, whose solution in water etches glass, holds one of the strongest single bonds.
14. The zero-point energy is 4.1% of the well depth of HF, less than the 5.7% of H2.
15. The curve of Figure 19.1 rests on measurement, and we now ask how two neutral atoms produce it.
16. The spins decide which of the two combinations a pair of electrons may take.
17. The energy of the paired function follows from the Schrödinger equation through integrals over the two 1s orbitals.
18. Most of the depth of this well comes from the second, swapped term of Eq. 19.4.
19. The computed well holds 67% of the measured depth, and its minimum lies 13 pm too far out.
20. The product function misses, among other things, the arrangements in which both electrons sit on the same atom.
21. The bond of H2 is symmetric about the line through the two nuclei.
22. Two p orbitals that stand side by side, both perpendicular to the axis, overlap instead above and below it.
23. Each added bond between two carbon atoms pulls them closer together, from 153.6 pm in ethane to 133.9 pm in ethene and 120.3 pm in acetylene.
24. In the electron-pair picture an atom forms one bond for each unpaired electron it can offer, and hydrogen, with one, forms one bond.
25. Four combinations of the four orbitals do point the right way, [φ1, φ2].
26. Mixing atomic orbitals of one atom like this is hybridization, and the combinations are hybrid orbitals.
27. Mixing the s orbital with fewer p orbitals gives the two other common kinds of hybrids.
28. The share of s in a hybrid also shows up in the lengths of the C–H bonds.
29. Ammonia and water have four electron pairs around the central atom, as methane does, and are usually described with sp³ hybrids as well.
30. (Misconception) It is tempting to say that methane is tetrahedral because its carbon atom is sp³ hybridized.

## Registry numbers check (work/ch19/flags_registry.json): how each finding is handled

- **N4 (mine):** the reduced mass of ¹H2 uses `nuclides.H-1`; k_f = 575.1 N m⁻¹ (asserted in the
  script), matching 15.3's value as the packet reports it.
- **N6 (mine, should-fix):** the history entries rest on Crossref metadata only. The text
  attributes to Heitler and London only the year and what their title says ("a paper whose title
  promises a quantum-mechanical account of the interaction of neutral atoms and of the homopolar
  bond"), and to Born and Oppenheimer only that they "published a paper on the quantum theory of
  molecules in 1927" (their title) and that the approximation carries their names. No "first",
  no "origin of valence-bond theory", no claim that their paper separates the motions. The model
  (spin-paired product of two 1s orbitals) is described as physics, and every number for it is
  this script's own result. The years reach the text through `\val`, asserted from the stored
  source strings.
- **N1, N2** (O2⁺/N2⁺ states, 19.3), **N3** (20.4 frequencies), **N5, N7** (19.4 dipoles,
  Pauling values), **N8** (20.1), **N9** (19.2), **N10** (20.2, 20.4): no value of 19.1 is
  affected.

## The computed 1927-type model (script)

Closed-form overlap, Coulomb and exchange integrals of two unscaled 1s orbitals (the two-electron
exchange integral in Sugiura's form with exponential integrals). S, J, K, J′ and the hybrid
integral (AA|AB) are checked against numerical quadrature in elliptic coordinates at three
distances (agreement better than 1e-8 E_h). Results: paired spins D_e = 3.16 eV at 1.64 a0
(86.9 pm), as the packet's check values say (about 3.1 eV at about 1.64 a0); parallel spins
repulsive at every distance (asserted from 0.6 to 8 a0); the curve lies above the Morse-form
measured curve everywhere in the plotted range (asserted). Two additions beyond the packet, both
computed and both short in the text:
- the single product φA(1)φB(2) without the swapped term gives only 0.53 eV (17% of 3.16 eV), so
  most of the bond comes from the exchange term. **Please check:** I had remembered a textbook
  figure near 0.25 eV for this function; my value rests on integrals checked by quadrature, so I
  kept it, but a science checker should confirm it.
- covalent plus ionic structures, 2 × 2 variation (exponent still 1): D_e = 3.23 eV, ionic
  weight 0.16 relative to the covalent part (the text says "with the weight that gives the lowest
  energy").

## Other decisions

- D_0 to 0.1 kJ/mol and three decimals in eV (chapter rule); D_e is the sum of the printed values
  in each unit separately (458.2 kJ/mol; 4.478 + 0.270 = 4.748 eV), both within rounding of the
  unrounded sum (asserted). The ZPE share uses printed values: HF 24.53/591.1 = 4.1% (the
  unrounded ratio is 4.150%, which would round to 4.2; the printed-input rule decides).
- 3.2's bond dissociation enthalpy (436.0) and π increment (253.5) and C–C bond enthalpy (347.8)
  are recomputed with 3.2's own rounding chain from the same registry keys, never read from its
  `\val` keys. The 0 K versus 298.15 K difference (3.9 kJ/mol) is explained in one hedged sentence
  in the text; the ratio to N_A k_B T (1.6) and the 3/2 heat-capacity argument are left to P19.2.
- The well depth versus thermal energy: D_e/(N_A k_B T) = 185 at 298.15 K, computed here (Section
  0.1's "about two hundred times RT" refers to the bond enthalpy; not repeated).
- Figure 1.6 is a schematic without numbers, so the contrast with it stays qualitative.
- Geometry table: angles to 0.1° for one precision per column (CH4 109.5, NH3 106.7, H2O 104.5);
  the text gives methane's 109.47° beside arccos(−1/3) = 109.47°. Acetylene's angle is "linear" in
  words (not stored). Molecule names moved to the caption so the table fits one column.
- The H2/D2 sentence cites 15.3 for "the same force constant" without printing a number.
- "sp$^3$" throughout (text, table, practice), as the packet suggests.
- Carbon's promotion (one 2s electron into 2p) is one hedged sentence ("at an energy cost that two
  additional bonds can repay"), no number, no heading.
- "Two helium atoms form no bond" is qualified "in this picture" (He2 has only a van der Waals
  well).
- Worked example: one Example (HF, Your turn N2), one Math note, one misconception (opener "It is
  tempting to say", as the packet assigns). No In practice, no A look back, no historical image.
- One forward pointer, to 19.2 (the orbital picture), at the end of the pair-bond subsection.

## Symbols to add to spec/notation.md §5 (packet forms, shared by the four Chapter 19 writers)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *R*, *R*<sub>e</sub> | internuclear distance; equilibrium bond length (collides with the gas constant, absent from 19.1) | 19.1 | proposed |
| *V*(*R*) | potential energy of a molecule against *R* | 19.1 | proposed |
| *E*<sub>el</sub>(*R*) | electronic energy for fixed nuclei (Eq. 19.1) | 19.1 | proposed |
| *D*<sub>e</sub>, *D*<sub>0</sub> | well depth; dissociation energy from the lowest level | 19.1 | proposed |
| *E*<sub>0</sub> | zero-point energy (15.3's symbol wins if it differs) | 19.1 | proposed |
| *k*<sub>f</sub> | force constant (15.3) | 15.3 | in use |
| *φ*<sub>A</sub>(1), *φ*<sub>1</sub>…*φ*<sub>4</sub> | atom-centered orbitals, hybrids | 19.1 | proposed |
| *θ* | bond angle (table heading) | 19.1 | proposed |
| *x*<sub>e</sub>*ν̃* | anharmonicity term, used with *ν̃* as the harmonic wavenumber in C19.1 (avoids ω_e) | 19.1 | proposed |

Spin functions as arrows ↑↓, not α/β (19.2 uses α, β for integrals).

## Registry

No value added. Keys used: listed in the script docstring. `species.H2.bond_length_HH_cccbdb`
(not source-checked) is not used; the Huber–Herzberg r_e is.

## Interactive (not built)

A slider for R moving a point along Figure 19.1, showing V, the slope and the parabola; Figure 19.1
is the static equivalent.

## Practice and challenges

P19.1 photon that breaks N2 (127.0 nm), P19.2 the 0 K/298 K difference in N_A k_B T, P19.3 (Math
skill) curvature from three points (576 N m⁻¹ against 575.1), P19.4 (Math skill) tetrahedral angle
from the dot product, P19.5 propyne's two kinds of C–H bonds, P19.6 zero-point share of N2.
C19.1 D2 on the H2 curve (D_0(D2) = 439.6 kJ/mol), C19.2 force constant and minimum of the
computed paired-spin curve (430 N m⁻¹, 87.2 pm), C19.3 normalization and orthogonality of sp³
hybrids. All numbers from the script.

## Builds and checks (2026-11-14, final)

- Print: `PASS ...\sandboxes\s191\book_print.pdf ua2` (veraPDF). The section prints on pages 9–12
  of the short book (PDF pages 15–18); `column_gaps.py --pages 15-18`: 0 columns with a gap over
  10%. The only Overfull boxes are in the chapter-opener stubs of Chapters 19 and 20 (lines 5),
  not in my files.
- HTML: "Conversion complete: No obvious problems". Axe (FILTER as given, 19 pages, 76 runs):
  **0 violations**; the 320 px reflow check flags only Chx1.html (known front-matter page). The
  first audit found an `empty-table-header` (table rows whose header cell held only math; fixed by
  writing CH$_4$ etc.) and three 320 px overflows (the D_0 align line, the geometry table, three
  long inline expressions in the solutions); all fixed before the final audit. Table numeric cells
  right-align in HTML; MathML alt texts read R_e, D_e, D_0, k_f, cm⁻¹ as expected; "sp$^3$" comes
  out as text "sp" with a superscript 3.
- Coordinator's `\vect` macro (message during the run): the only bold vectors were in P19.4's dot
  product, now `\vect{a}`, `\vect{b}`; both builds above were run after the change.
- A PowerShell edit of the compute script read it as ANSI once and garbled three minus signs in
  the long descriptions; found and fixed (true minus via a helper `um()`); long descriptions also
  no longer contain underscores (they broke LaTeXML).
- prose_stats (final): 3,009 words, median 19, 0 short openers, 0.7 colons per 1,000.

## Unresolved / for the checkers

- Confirm the single-product well (0.53 eV) of the 1927-type model (see above).
- "Section 15.3 found the same force constant for H2 and D2" relies on the packet's account of
  15.3's registry note; 15.3 is a placeholder in my sandbox.
- The opener stub's Why it matters and Before you start are still the orchestrator's placeholders.
