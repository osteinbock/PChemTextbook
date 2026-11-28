# Writer note: Section 20.1 Two views of the same bonds: hybrids and delocalized orbitals

Writer, 2026-11-14. Sandbox `sandboxes/s201`.

## Storyline (written before drafting)

- **Question.** Every Lewis structure gives water two identical lone pairs, yet its photoelectron
  spectrum shows two lone-pair bands 2.2 eV apart. Which picture is right?
- **Answer.** Both. The delocalized orbitals and the localized bonds and lone pairs are two choices of
  orbitals for the same eight valence electrons, related by a change of basis that leaves the total
  electron density unchanged. Energies belong to the delocalized orbitals, transferable bonds to the
  localized ones, and the bond angle can be read in either picture: as the s share of two hybrids, or as
  the energy of an orbital that falls when the molecule bends.
- **Steps (one subsection each).**
  1. *Four energies for eight electrons*: the spectrum (Table 1), the four orbitals by shape and role,
     Figure 1; the two top levels are lone-pair levels of different energy.
  2. *Same electrons, different orbitals*: the change of basis (Math note), the density identity, what
     each view is good for (transferable bonds; definite energies), the puzzle resolved, the
     misconception.
  3. *Hybrids of any proportion*: the angle relation derived from the orthogonality of two hybrids,
     the s shares add to one, Worked example (water; Your turn H2S).
  4. *Bending changes the orbital energies*: the Walsh diagram (Figure 2), four against eight valence
     electrons, H2O against H2S; the s–p mixing that lowers 3a1 on bending is the s share of the
     hybrids seen from the other side.
- **Entry: a puzzle** (the packet's proposal; 20.2 opens with a number from Section 3.2 and history,
  20.3 with the method, 20.4 with a striking number). By the end of the lead the reader knows the
  answer is "both, for different purposes".

The storyline held through drafting. One change from the packet's ordering: the misconception sits at
the end of step 2 (it is about the two views, and its reply is the density identity), so the boxes run
Math note, misconception, Worked example, never two of a type adjacent.

## Files

- `sandboxes/s201/src/ch20_01.tex`, `ch20_01_practice.tex` (5 Practice items, 3 Challenges),
  `ch20_01_solutions.tex` (full solutions for all 8).
- `sandboxes/s201/compute/ch20/ch20_01.py`: every number; writes `compute/out/ch20_01.tex`,
  `figures/ch20_01_levels.{pdf,svg,csv}` and `figures/src/ch20_01_values.tex`.
- `sandboxes/s201/figures/src/ch20_01_walsh.tex` (TikZ schematic) and its PDF and SVG.

## Length

- `tools/prose_stats.py`: **2,883 words** of running text, boxes and table (figure captions not
  counted; they add about 120). Target 3,200 (range 2,560–3,840). About 3,000 with captions, so
  roughly 200 below the target, inside the range. Why: the scope (four orbitals, change of basis,
  angle relation, Walsh diagram) is covered, and the packet keeps out the obvious extensions (computed
  orbital energies and Koopmans are 20.3's; no other AH2 molecules; no stored data for H2S, NH3, BeH2
  spectra). I did not pad.
- Median sentence 18 words; 0 short paragraph openers; colons 0.7 per 1,000 words; 33 paragraphs,
  none over six sentences. "hence" 1, "notice" 1, "accordingly" 2, "very"/"really" 0. No sentence opens
  with a cross-reference (two that did were reworded). No number of 10,000 or more.
- **Share before the main result.** The answer ("both pictures are right ... two choices of orbitals
  for the same electrons") is stated in the lead's second paragraph, after 7% of the words (the lead
  is 214 words). The formal result, the density identity Eq. 20.2, comes after 1,034 words, 36%.

## Paragraph first sentences, in order

1. Every Lewis structure of water gives its oxygen atom two identical lone pairs, often drawn as two
   "rabbit ears" above and below the plane of the molecule.
2. Both pictures are nonetheless right, because they are two choices of orbitals for the same eight
   valence electrons.
3. Of the ten electrons in a water molecule, two fill the oxygen 1s orbital, far deeper than the
   others, and take no part in bonding.
4. The shapes of the four orbitals follow from which atomic orbitals can combine (Section 19.2).
5. The two deeper orbitals are the ones that hold the hydrogen atoms to the oxygen atom.
6. Chemists name these orbitals by the symmetry of the molecule, 1b1, 3a1, 1b2 and 2a1 from the top,
   and here the labels serve only as names.
7. Each of these orbitals belongs to the molecule as a whole.
8. The top two levels of the diagram hold the electrons that a Lewis structure calls lone pairs, yet
   the two levels are neither alike nor equal in energy.
9. The bonds and lone pairs of a Lewis structure are orbitals as well.
10. (Math note) Replacing two orbitals by their normalized sum and difference is a change of basis.
11. Like ψ1 and ψ2, the new orbitals are normalized and orthogonal (Section 14.3), as P20.3 shows.
12. Water's localized orbitals follow from its delocalized ones in two such steps.
13. The localized set is not unique, although the density it describes is.
14. The two pictures are not rivals, because they answer different questions about the same electrons.
15. In the orbital picture of Section 19.2, each delocalized orbital is a solution of the one-electron
    problem of the whole molecule and has its own energy.
16. The puzzle of the lead dissolves once the two lone pairs are written out in this way.
17. (Misconception) It is tempting to think that the localized and the delocalized orbitals describe
    two different distributions of the electrons, so that the photoelectron spectrum of water proves
    the localized picture wrong.
18. Water's localized bond orbitals start on oxygen as hybrids, combinations of its 2s orbital and its
    2p orbitals.
19. For two equivalent hybrids, the angle between the bonds fixes f_s.
20. The last integral needs a picture of a p orbital that points in some direction.
21. This relation ties the angle to the s character alone.
22. (Example 20.1) How much s character do water's bonding hybrids have?
23. The answer to the Your turn shows how far sulfur departs from oxygen.
24. The delocalized picture reads the bond angle from orbital energies instead of hybrids.
25. As the molecule bends, these orbitals turn into water's four, and their energies move apart.
26. Which way the molecule goes depends on how many of these orbitals are filled.
27. Hydrogen sulfide has the same eight valence electrons as water and bends further, to 92.11°,
    close to the left edge of Figure 20.2.
28. The two readings of the angle are one argument in two languages.

## Registry

- **No registry values added.** Used: `species.H2O.photoelectron_vertical_be_pohl`;
  `species.{H2O,NH3,H2S,CH4}.bond_angle_*_cccbdb`; `species.{O,H,H2O,C,CH4,C2H6,C3H8}.dHf_298_g` (to
  recompute Section 3.2's mean O–H bond enthalpy, 463.5 kJ/mol, and its methane and alkane C–H values,
  415.9 and 412.9 kJ/mol, the same way 3.2 does; the script reproduces 3.2's printed values exactly);
  `constants.e`, `N_A`, `k_B`; `standards.T_conventional`.
- **Registry numbers check (`work/ch19/flags_registry.json`).** N8 is the one that touches this
  section: the script never reads the Pohl entry's `ion_state` field, and the text, table, figure and
  long description label the bands by orbital only, so neither the source's misprinted X 2A1 nor any
  ion-state label is printed. N1–N7, N9 and N10 concern values this section does not use (O2+, N2+,
  scaled frequencies, H2 reduced mass, dipole moments, history entries, electronegativities, polyenes,
  cost exponents); nothing to handle.
- **Precision.** Ionization energies at 0.1 eV as stored; the 2.2 eV gap converts to 2.1×10² kJ/mol
  (two figures; the unrounded product 212.3 appears only in the P20.4 solution as an intermediate).
  Angles printed to 0.01°, water's 104.4776° rounded to 104.48° to match H2S and NH3 (104.5° in the
  Figure 2 caption). Every cosine and s character is computed from the printed angle (cosines to four
  figures, s characters to three), so printed results follow from printed inputs.
- Packet check values reproduced and asserted in the script: water 0.200, H2S 0.0355 (packet "about
  0.036"), NH3 0.223, CH4 0.250. The pairwise relation for three equivalent hybrids is checked with
  explicit C3v vectors, and the full set of four water hybrids (bonds 0.200, lone pairs 0.300) is
  checked to be orthonormal and to use px, py, pz once each; the lone-pair angle (115.4°, C20.3) agrees
  with that construction.

## Notation (proposals for spec/notation.md §9, in the packet's chapter-wide forms)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *ψ*₁, *ψ*₂ / *φ*₁, *φ*₂, *φ*± | delocalized / localized orbitals (hybrids, bond orbitals, lone pairs) | chapter-wide rule from 19.1 |
| *f*ₛ (`f_\mathrm{s}`) | s character (s share) of a hybrid | chosen instead of the mixing parameter *λ*, which is the wavelength in Part III and in 20.2; the hybrid is written f_s^{1/2} s + (1 − f_s)^{1/2} p, so no λ appears at all. *f* is the fugacity in Part I only |
| *θ* | H–A–H bond angle | no Celsius temperature or polar angle in this section |
| 1b₁, 3a₁, 1b₂, 2a₁ (`$1\mathrm{b}_1$`) | water's valence orbitals | names only; symmetry is Chapter 21's |
| *I*(1b₁) | ionization energy from an orbital | as 19.3 and 19.4 write it |
| s, p₁ (upright) | the oxygen 2s orbital and a 2p orbital along bond 1, inside a linear combination | orbital names, not quantities |

Terms (`\term`): delocalized orbitals, localized orbitals, s character, Walsh diagram. "Change of basis"
is left in plain words in the Math note. Not termed (owned elsewhere): hybrid, HOMO, photoelectron
spectroscopy, Slater determinant, molecular orbital, lone pair.

## Figures

1. `fig-ch20-hyb-levels` (matplotlib, measured data, CSV): water's four vertical ionization energies on
   an inverted axis (*I*/eV, 10 to 35 eV, the HOMO at the top), two electron arrows per level, orbital
   name, value and a short description per level, the 2.2 eV gap marked. Rendered and checked; one
   label overlap fixed in the first round.
2. `fig-ch20-hyb-walsh` (**TikZ schematic; needs the human editor's review**): qualitative energies of
   the four valence orbitals of AH2 from 90° to 180°, water's labels at the bent end, words at the
   linear end, dashed markers at the measured angles of H2S and H2O (positions from the script). The
   curve shapes are written by the script as E = E_lin + slope × (1 + cos θ), flat at the linear end as
   symmetry requires; the slopes are chosen only to show the trends (3a1 falls steeply, 1b2 rises,
   1b1 changes little, 2a1 falls slightly). **Private check, not printed:** a Psi4 1.11 HF/cc-pVDZ scan
   of H2O (r = 0.958 Å) and H2S (r = 1.336 Å) from 90° to 180° (scratch script, 2 threads) gives
   exactly these four trends for both molecules: for water 3a1 falls by 0.134 Eh from 180° to 90°,
   1b2 rises by 0.090 Eh, 2a1 falls by 0.059 Eh and 1b1 by 0.035 Eh. No computed orbital energy is
   printed (they are 20.3's). Note for the editor: in that check 1b1 falls slightly rather than staying
   flat; the figure and text say "changes little" and draw a small fall.

## Things I was unsure about

- **Water's localized orbitals** are described as two steps (mix 2a1 and 3a1 into an inward and an
  outward a1 combination, then sum and difference with 1b2 and with 1b1). This is a correct change of
  basis, but the actual weights depend on the localization criterion; the text says the localized set
  is not unique and that criteria differ. The packet's phrase "equivalent combinations of 1b1 and
  3a1" was softened to "1b1 and an a combination" because the lone-pair a1 part also contains 2a1.
- **3a1's description** ("much of its density lies on the side of oxygen away from the hydrogen
  atoms") is the standard qualitative picture, hedged with "much"; no computed orbital plot supports
  it in the book.
- **BeH2** is named only as the prediction of the diagram ("rather than a measured fact"); no
  measured angle is stored.
- **H2S explanation** ("3s and 3p mix less readily") is called a rule of thumb, as the packet asks. The
  closing paragraph links the two views through the s share that bending moves from the bonds to the
  lone pairs (linear: bonds f_s = 1/2 each by Eq. 20.3, lone pairs pure p; bent water: bonds 0.400 in
  total, lone pairs 0.600). The science checker should confirm that this reading of 3a1's fall (s
  mixing into the orbital with the largest lone-pair share) is stated carefully enough.
- **Section 14.3** is cited both for orthogonality (packet) and for "a combination of two states of
  different energy has no definite energy" (operators and what a measurement returns); please check
  that 14.3 delivers the second point.
- **MathML of the orbital labels**: LaTeXML renders `$1\mathrm{b}_1$` as mn 1, invisible times, then
  msub(mi b normal, mn 1): upright b with a subscript digit, as asked, but with an invisible-times
  operator between 1 and b. Screen readers normally do not speak it; if the build checker wants it
  gone, a text form `1b\textsubscript{1}` would avoid it, at the cost of the chapter-wide math form.
- **Forward pointer**: one, to Section 20.3 ("The orbital energies themselves are computed in Section
  20.3, which compares them with the spectrum"), as the packet proposes; 20.3 must deliver it.
- Practice items carry two "(Math skill)" labels (P20.1 cosine relation, P20.3 expanding a product),
  as the packet suggested.

## Interactive (not built; for the interactives pass)

A viewer in the change-of-basis paragraph that rotates water's two lone-pair orbitals continuously
from the delocalized pair (1b1 and the outward a1 combination) to the two equivalent rabbit ears with a
slider for the rotation angle α, showing each orbital and their summed density, which stays fixed. The
static equivalents are Figure 20.1, Eq. 20.2 and C20.1 (any α).

## Builds (2026-11-14)

- Print: `build_print.ps1`, veraPDF **PASS ... book_print.pdf ua2**. Two Overfull hbox warnings come
  from the stub chapter openers of Chapters 19 and 20 (not this section). Section on pages 16–19 of
  the short book; `tools/column_gaps.py --pages 16-21`: 0 columns with a gap over 10%.
- HTML: `build_html.ps1`, "Conversion complete: No obvious problems". Axe audit with the given FILTER:
  19 pages, 76 runs, **0 violations**; at 320 px only Chx1.html overflows (known front-matter
  problem). A first audit found Ch20.S1 and the solutions page (Chx4.Sx1) too wide at 320 px; fixed by
  setting the density identity and the overlap expansion as narrower aligned lines and splitting long
  inline chains in the P20.3 and C20.1 solutions at relation signs.
- Coordinator's `\vect` macro (message during the run): this section uses no vector symbols, so
  nothing changed.

## No new commands needed; no historical image; no In practice box (no stored application number).
