# Writer note: Section 21.3 Symmetry and selection rules

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s213`. Prompts: `writer_common_v4.md`
and `writer_part4_2026-11-15.md`.

## Storyline (written before drafting)

- **Question.** Methane has nine vibrations, yet its infrared spectrum shows fundamental bands at only
  two wavenumbers; how can symmetry alone, with no energy calculated, say which motions light can
  drive and which orbitals can combine?
- **Answer.** An integral over all space vanishes unless its integrand, taken as a product of
  species, contains the totally symmetric species. The same rule keeps water's out-of-plane 2p
  orbital on oxygen, sorts a molecule's vibrations into species, and lets only the species of x, y
  or z absorb infrared light and only the species of a quadratic function scatter Raman light.
- **Steps** (one subsection each):
  1. Integrals that vanish: from the odd function of Section 15.3 to the general rule
     (`eq-ch21-sel-rule`), with the Math note on direct products; orbitals of different species
     never mix.
  2. Orbitals built to match the symmetry: the sum and difference of water's two 1s orbitals are
     a1 and b2 (SALC), each meets only oxygen orbitals of its own species (Figure 1); 20.1's 1b1
     derived.
  3. Counting vibrations by symmetry: normal mode, 3N − 6, Gamma_3N from unmoved atoms, reduction,
     water 2A1 + B2 (Table 1); Worked example on formaldehyde.
  4. Which vibrations a spectrometer sees: the transition integral (one pointer, to 22.1),
     infrared and Raman rules, intensity is not symmetry, methane closed (A1 + E + 2T2), degeneracy,
     the misconception, electronic transitions with the g/u rule and one sentence on weak
     forbidden bands, In practice on Psi4's labels.
- **Entry.** A striking count: methane's nine vibrations against its two infrared fundamentals,
  then in the second paragraph the rule that settles it and what it decides. (21.1 opens with a
  puzzle, 21.2 with the result.)

## Packet changes kept

All four of the packet's changes to the section structure are kept: (1) the odd-function argument
is recalled from 15.3 (Math note) and the parity rule from 17.3, not from 22.1; (2) the entry is
methane; (3) the Worked example is CH2O; (4) the misconception is "an infrared-inactive vibration
does not happen at all", and weak forbidden bands get one sentence in the electronic paragraph
(no Laporte rule, no vibronic coupling, no d–d bands, no term symbols, no spin rule, no pointer to
Chapter 23).

## Paragraph first sentences, in order

1. A methane molecule has five atoms and nine independent ways to vibrate, yet its infrared spectrum shows fundamental bands at only two wavenumbers, 3019 and 1306 cm⁻¹.
2. Behind this count lies a property of integrals over a whole molecule.
3. The simplest case is already familiar from the harmonic oscillator.
4. The argument carries over to any symmetry operation of a molecule.
5. In the language of Section 21.2, each operation R multiplies a function of a one-dimensional species by its character χ(R).
6. Most integrals of chemistry, an overlap integral for example, contain a product of two functions. (Eq. 21.1)
7. (Math note) The species of a product, the direct product Γ1 × Γ2, follows from multiplying the characters operation by operation.
8. For two species of one dimension, the product is totally symmetric only when the two are the same.
9. A single hydrogen 1s orbital of water belongs to no species of C2v.
10. The two orbitals together, however, form a representation of the group.
11. The two species belong to the sum and the difference of the two orbitals.
12. A combination of equivalent orbitals built in this way, so that it belongs to a single species, is a symmetry-adapted linear combination (SALC).
13. Each combination can mix only with oxygen orbitals of its own species, as Figure 21.1 shows.
14. The out-of-plane 2px orbital finds no partner, because b1 × a1 = b1 and b1 × b2 = a2, and neither product contains a1.
15. Symmetry has thus sorted water's six valence atomic orbitals into three of species a1, two of species b2 and one of species b1 before any energy is known.
16. The vibrations of a molecule sort into species in the same way.
17. The number of normal modes follows from counting the coordinates of the atoms.
18. To find the species of the modes, we attach three small arrows to each atom, along x, y and z, and ask how all 3N arrows transform together.
19. In water, E and the reflection σv′(yz) in the molecular plane leave all three atoms in place, while C2 and σv(xz) leave only the oxygen atom.
20. The nine coordinates include the three translations, which have the species of x, y and z, and the three rotations, which have those of Rx, Ry and Rz.
21. Water accordingly has two vibrations of species A1, the symmetric stretch and the bend, which keep the full symmetry of the molecule at every instant.
22. (Example 21.1, CH2O; Your turn NH3)
23. Light drives a transition between two states ψi and ψf only if the integral ∫ψf* x ψi dτ, or the same integral with y or z in place of x, differs from zero.
24. For a fundamental band, ψi is the vibrational ground state and ψf the state with one quantum in a single mode.
25. Raman scattering obeys a different rule, because the scattering depends on how the light's field deforms the electron cloud.
26. Both rules decide only whether a band can appear, not how strong it is.
27. In methane the two rules give different answers, and they settle the count of the opening paragraph.
28. A degenerate species such as E or T2 stands for more than one vibration at a single frequency.
29. (Misconception) A common reading of an infrared-inactive vibration is that the molecule does not vibrate that way at all.
30. The same integral governs electronic transitions, where ψi and ψf are electronic states.
31. Molecules with a center of inversion obey a rule of their own.
32. (In practice) The Psi4 run of Section 20.4 prints a species beside each of water's harmonic frequencies.

**Share of words before the main result** (Eq. 21.1, `eq-ch21-sel-rule`, in the sixth paragraph):
about 13 percent (467 of about 3,650 words of source text, counted with the key idea, figure and
table text); the reader meets the rule on the first printed page.

## Notation (Chapter 21 proposals, in the form of spec/notation.md section 9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*, *C*<sub>2</sub>, *C*<sub>3</sub>, *σ*<sub>v</sub>(*xz*), *σ*<sub>v</sub>′(*yz*), *σ*<sub>d</sub>, *S*<sub>4</sub>, *i* | symmetry operations, italic, upright descriptive subscripts (packet form) | 21.3 | proposed |
| *C*<sub>2v</sub>, *C*<sub>3v</sub>, *T*<sub>d</sub>, *D*<sub>6h</sub> | point groups, italic letter, upright subscript | 21.3 | proposed |
| A<sub>1</sub>, A<sub>2</sub>, B<sub>1</sub>, B<sub>2</sub>, E, T<sub>1</sub>, T<sub>2</sub>; a<sub>1</sub>, b<sub>1</sub>, 1b<sub>1</sub> | symmetry species upright; lowercase for one orbital or one mode | 21.3 | proposed |
| *χ*(*R*), *χ*<sub>*i*</sub>(*R*) | character of operation *R*; of species *i* | 21.3 | proposed |
| *h* | order of the group (Planck's *h* does not appear in 21.3) | 21.3 | proposed |
| *n*<sub>*i*</sub>, *n*(A<sub>1</sub>) | number of times species *i* occurs in a reduction | 21.3 | proposed |
| Γ<sub>1</sub> × Γ<sub>2</sub> | direct product (× rather than ⊗) | 21.3 | proposed |
| Γ<sub>3*N*</sub>, Γ<sub>vib</sub> | representation of the 3*N* displacements; of the vibrations | 21.3 | proposed |
| Γ<sub>1</sub> × Γ<sub>2</sub> ⊃ A<sub>1</sub> | "the reduced product contains A<sub>1</sub>" (Eq. 21.1; defined in words after the display) | 21.3 | proposed |
| *φ*<sub>a<sub>1</sub></sub>, *φ*<sub>b<sub>2</sub></sub> | water's hydrogen SALCs, (1s<sub>A</sub> ± 1s<sub>B</sub>)/√2, overlap neglected (said in the text) | 21.3 | proposed |
| *R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub> | rotations about the axes (character-table column) | 21.3 | proposed |

Reduction formula written as *n*<sub>*i*</sub> = (1/*h*) Σ<sub>*R*</sub> *χ*(*R*) *χ*<sub>*i*</sub>(*R*), the sum over every
operation (unnumbered display, cited to 21.2). If 21.2 writes it with class sizes *g*(*R*), only the display
changes; the challenges already say "each class counts once for each of its operations". Collisions
respected: no energy *E*, no Planck *h*, no amount *N*; *S* (overlap) is not used, the SALCs are
normalized with 20.1's √2 and the text says overlap is neglected. No macros defined.

Terms (`\term`, once each): direct product (Math note), symmetry-adapted linear combination (SALC
given once), normal mode, infrared active, Raman active, forbidden transition. Not termed: selection
rule, parity, orthogonal, transition dipole moment, polarizability, exclusion rule, vibronic coupling,
Laporte rule, totally symmetric species, character table.

## Registry and numbers

No registry value added. Used (all through `compute/ch21/ch21_03.py`, which writes
`compute/out/ch21_03.tex`): `species.H2O/CH4/CH2O/NH3/SO2.vibrational_frequencies_cccbdb`
(fundamentals; CH2O IR intensities for the "strength is not symmetry" sentence, 8.8 percent from
6.5 and 74.0 km mol⁻¹), and `compute/ch20/ch20_04_psi4.json` (Psi4 1.11 harmonic wavenumbers 1639,
3801, 3902 cm⁻¹ at four figures as 20.4 prints them; irreps A1, A1, B2). The script asserts that the
CCCBDB species labels agree with the species it computes for all five molecules, and that Psi4's labels
agree with Table 1.

- **Methane "two infrared bands"**: confirmed from a measured source. The CCCBDB experimental table
  stores infrared intensities (Person and Zerbi 1982) only for the two T2 fundamentals (3019 and
  1306 cm⁻¹); the A1 (2917) and E (1534) fundamentals are Shimanouchi's (Raman) values with no IR
  intensity. The script asserts exactly this. The misconception's "Raman band at 2917 cm⁻¹" is the
  stored A1 fundamental, which can only be observed in Raman.
- **Psi4 orientation**: checked in `book/compute/ch20/ch20_04_water.out` (all atoms at x = 0), so
  "Psi4 placed the molecule in the yz plane" is a statement about the run, not an assumption.
- **Water's lowest empty orbitals 4a1 and 2b2**: named from the virtual-orbital list of
  `book/compute/ch20/ch20_03_water_cc-pVTZ.out` (4A1, 2B2 lowest).
- **Registry check findings** (work/ch21/flags_registry.json, N1–N7): none concerns a value used here
  (they are 22.2–22.5 items: Birge–Sponer areas, Wien peak, CO line count, Earth's energy balance,
  HBr/HI D0, AIRS data, a Raman source). The note's CO2 mode-number warning does not apply (no CO2 here).
- Characters, class sizes, reduction sums and coefficients, mode counts, numbers spelled out in prose
  ("nine vibrations") and all species sums are generated by the script from 3 × 3 operation matrices
  (C2v, C3v, Td closed under multiplication, classes by conjugacy; T1, A2 and E of Td built from the
  rotations, det and the quadratic functions); orthogonality of every character table is asserted.
  Molecules are idealized shapes used only to count unmoved atoms. Structural words that are not results
  (three translations, three rotations, "four C–H bonds", class names such as 8C3) are typed.

## Things I was unsure about

- **Eq. 21.1 written with ⊃ A1.** Compact and common, but a new sign for the book; the text defines it
  and says A1g etc. replace A1 in other groups. An alternative is the words "contains the totally
  symmetric species" in the display, which is too wide for 320 px.
- **Water's b1 → a1 example** (1b1 → 4a1, field along x) is the real lowest excitation of water in
  orbital language; I did not attach an energy (no *E*, no *h* in this section).
- **"Formaldehyde's wag absorbs only 8.8% as strongly as its C=O stretch"**: a ratio of CCCBDB integrated
  IR intensities. I avoided the word "intensity" and the unit because 22.1 owns absorption. A checker may
  prefer to drop the sentence; it adds the candid limit (symmetry decides whether, not how much).
- **Raman reason** is one clause in words, as the packet asks ("how the light's field deforms the electron
  cloud, a response that transforms like a product of two coordinates"); polarizability is not named.
- **Benzene practice item** states that the ring breathing is g and Raman active without D6h tables;
  the point group D6h is named only in the note, not in the item.
- **Table 1 mode column** uses `\raggedright` inside a p column (no array package is loaded); please check
  it reads well in HTML.

## Interactive (not built; HTML only, for later)

A viewer of water's or formaldehyde's displacement arrows: the student picks an operation, sees which
atoms stay, and watches the Γ3N characters, the reduction and Γvib fill in, with the infrared and Raman
columns lighting up. Static equivalent: Table 1 and Example 21.1. It would sit after the paragraph on
water's Γ3N reduction.

## History image

None: the section tells no history.

## Length

`tools/prose_stats.py`: 3,056 words of prose including the boxes (Worked example, misconception, In
practice at 128 words), against the target of 3,200 (4 pages × 800; range 2,560–3,840), so 4.5 percent
below the target. The section prints on 3.5 pages of the short book (pages 9–12, with the chapter
opener). I stopped there because the scope of the outline row is covered; the obvious additions (ammonia's
SALCs, SO2, benzene) are practice items, and repeating them in the text would say things twice. Median sentence 18 words, 3.6 short sentences per 1,000,
0.7 colons per 1,000, no short paragraph openers (the one prose_stats lists is the table's header row),
no paragraph over six sentences. One "short pair" listed by the tool is a sentence that ends in a
display (Γvib), not two short sentences. No "hence", "notice", "very" or "really"; no sentence opens with
a cross-reference; no numbers of 10,000 or more.

## Practice items and challenges

P21.1 C2v direct products (Math skill) and the 2px–2py overlap; P21.2 ammonia's hydrogen SALCs (A1 + E)
and the nitrogen orbitals they meet; P21.3 SO2 (2A1 + B2, measured 1151, 518, 1362 cm⁻¹); P21.4 four
excitations in water (b1→a1 along x, b2→a1 along y, two forbidden); P21.5 benzene (30 vibrations; g
vibrations such as the ring breathing cannot absorb). C21.1 methane in Td with the Td characters printed
(closes the entry); C21.2 chloroform (3A1 + 3E); C21.3 dichloromethane (4A1 + A2 + 2B1 + 2B2; why the
a2 mode is Raman but not infrared active). Every solution ends with one "Answer: …" line. Numbering:
these are P21.1–P21.5 and C21.1–C21.3 only while 21.1 and 21.2 are placeholders.

## Builds and checks (2026-11-15)

- `build_figures.ps1`: compute script runs (all assertions pass); `ch21_03_salc` PDF + SVG (46 text
  elements). Figure rendered and looked at at 250 dpi and in the page; schematic needs a human
  editor's review (spec).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no overfull boxes from this section (the
  first build had a 3.7 pt overfull table, fixed with a p column).
- `build_html.ps1`, then the headless axe audit with the packet's FILTER (19 pages, 76 runs):
  **0 violations, 0 overflow**. The first audit found two pages wider than 320 px, both mine (Eq. 21.1
  on one line, the two SALCs side by side, and the methane reduction in the solutions); fixed by
  setting Eq. 21.1 and the SALCs as aligned lines and leaving the zero terms out of the methane sums.
  `axe.min.js` removed afterward; `sandboxes/s213/axe_audit.js` holds the filtered copy.
- `tools/column_gaps.py` pages 9–12: 0 columns with a gap over 10 percent.
- `tools/si_comma_check.py`: 0 hits.
- Not done: a screen-reader listen; MathML alttext of the species reads as `2\mathrm{A}_{1}+\mathrm{B}_{2}`.
