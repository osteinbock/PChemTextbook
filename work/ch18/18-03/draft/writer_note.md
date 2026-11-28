# Writer note: Section 18.3 The Pauli principle and the order of filling

Writer agent (claude-opus-5-5), prompt `work/prompts/writer_common_v4.md`, 2026-11-14. Sandbox
`sandboxes/s183` (short book, Part III). Files: `src/ch18_03.tex`, `src/ch18_03_practice.tex`,
`src/ch18_03_solutions.tex`, `compute/ch18/ch18_03.py` (writes `compute/out/ch18_03.tex`, 162
values, and `figures/ch18_03_ie.{pdf,svg,csv}`).

## Storyline (written before drafting)

- **Question:** Why does lithium's third electron not join the other two in 1s, and how does the
  rule that keeps it out give the periodic table its shape?
- **Answer:** Electrons cannot be told apart, and their wavefunction changes sign when two are
  swapped. A Slater determinant has this property and vanishes when two electrons share a
  spin–orbital, so an orbital holds at most two electrons. Filling the subshells in the order set by
  penetration builds the configurations (with exceptions where 3d and 4s nearly meet), the blocks
  and periods of the table, the rise and fall of ionization energies and the growth of atoms down a
  group; in the heaviest atoms relativity contracts the s orbitals.
- **Entry:** a puzzle with three measured ionization energies (He 24.59 eV, Li+ 75.64 eV, Li 5.39
  eV); the second paragraph says that the section finds the rule and builds the table with it.
- **Steps (one subsection each):**
  1. Swapping two electrons: indistinguishability, antisymmetry (Eq. 18.1), spin functions and
     spin–orbitals.
  2. A determinant that changes sign: the Math note, the Slater determinant (Eq. 18.2), the Worked
     example on helium (Eq. 18.3).
  3. No two electrons in one state: the Pauli principle (main result), the puzzle answered, exchange.
  4. Filling the subshells: the building-up principle, the order from penetration, Hund's rule in a
     clause, the shape of the table, Cr and Cu, the misconception.
  5. Ionization energies and sizes across the table: Figure 18.1, the dips, the 3d metals, the fall
     down a group, Table 18.1 (sizes), the hydride proxy across period 2, relativistic effects.

## Length

2,999 words by `prose_stats.py` (target 3,200, range 2,560–3,840): 6 percent below the target.
Everything in the outline row and the packet's §10 list is covered; the remaining gap would have
needed padding (the packet's 450 words on indistinguishability came out near 430, the trends near
800 with the 3d and group paragraphs I added). Words before the main result (the Pauli principle,
start of the third subsection): 1,117 of 2,999, 37 percent; the first two subsections are the
steps that build it. Median sentence 18 words, 12 short sentences (4.0 per 1,000), 1 short paragraph opener ("Two electrons are
identical in mass, charge and spin."), 1 colon (0.3 per 1,000 words), "hence" 1, "accordingly" 2, "therefore" 3,
"we" 8, no "notice", "very" or "really"; no paragraph over six sentences (by my splitter; the
Worked example's Answer is split into two paragraphs).

## First sentences of the paragraphs, in order

1. Helium holds each of its two electrons firmly, and removing the first one takes 24.59 eV.
2. The rule that does so follows from the fact that electrons cannot be told apart, and it limits every orbital to two electrons.
3. (Swapping two electrons) Two electrons are identical in mass, charge and spin.
4. Two functions with equal squares differ at most in sign, so either ψ(2,1) = ψ(1,2) or ψ(2,1) = −ψ(1,2).
5. To apply Eq. 18.1 we must write the spin of each electron into the wavefunction as well as its position.
6. Each spin function is normalized, and the functions α and β of the same electron are orthogonal …
7. (A determinant that changes sign) Helium's two electrons both occupy the 1s orbital in the orbital approximation of Section 18.2 …
8. Math note: A 2 × 2 determinant is a square array of four entries between vertical bars.
9. Consider two electrons and two spin–orbitals a and b, for example 1sα and 1sβ.
10. The factor 1/√2 normalizes ψ(1,2) when a and b are orthonormal.
11. Example 18.1 (helium's 1s, Method, Answer in two paragraphs, Your turn).
12. (No two electrons in one state) The zero of the Worked example holds in every atom.
13. Each orbital accordingly holds at most two electrons, and these two have opposite m_s.
14. That electron leaves for 5.39 eV, while the next one, taken from the 1s pair of Li+, needs 75.64 eV.
15. Antisymmetry also governs how electrons with parallel spins move relative to each other.
16. This effect of antisymmetry is called exchange, and it is not a new force …
17. Of two arrangements of the same electrons in the same subshell, the one with more parallel spins usually has the lower energy.
18. (Filling the subshells) The Pauli principle and the order of the orbital energies together give the ground states of atoms.
19. The order in which the subshells fill comes from the penetration of Section 18.2.
20. In the fourth period the 4s orbital, which penetrates the argon core deeply, falls below 3d.
21. Within a p subshell the electrons first take separate orbitals with parallel spins.
22. The building-up principle also gives the periodic table its shape.
23. Two elements up to krypton, chromium and copper, break the simple order.
24. In chromium one contribution is probably exchange, because [Ar]3d⁵4s¹ has six electrons with parallel spins and [Ar]3d⁴4s² only four.
25. Misconception: A common reading of the building-up order is that each orbital has a fixed energy …
26. (Ionization energies and sizes across the table) The shells show plainly in the measured first ionization energies of the elements (Figure 18.1).
27. From neon to sodium the ionization energy then falls by a factor of 4.19, to 5.14 eV.
28. Small dips interrupt the rise, and penetration and exchange explain them.
29. From scandium to zinc the ionization energy climbs slowly, from 6.56 to 9.39 eV …
30. Down a group the ionization energy falls, from 5.39 eV for lithium to 4.34 eV for potassium and 3.89 eV for cesium.
31. The sizes of atoms change in the opposite direction to the ionization energies.
32. Across a period no comparable series of single bonds between like atoms exists.
33. The heavy atoms of the sixth period add one more effect, because their inner electrons move at a sizable fraction of the speed of light c.

## Figures, table, boxes

- **Figure 18.1** `fig-ch18-pau-ie` (`figures/ch18_03_ie`): measured first ionization energies,
  Z = 1–36, garnet line with circles; noble gases filled squares, alkali metals open triangles,
  labels by symbol; dips at B, O, Al, S, Ga labeled in gray (slate-B, #565554). x ticks at the noble
  gases (2, 10, 18, 36). Alt text and long description from the script; CSV: Z, symbol, IE (eV, two
  decimals), configuration (Unicode superscripts). Rendered and inspected; no overlaps.
- **Table 18.1** `tab-ch18-pau-size`: X, shell n, X₂ bond length/pm, half bond length/pm, groups 1
  and 17 (seven rows). Element symbols instead of names, because the four-column header was 29 pt
  too wide for the column with names.
- **Boxes:** Math note (2 × 2 determinant), Worked example 18.1 (`ex-ch18-pau-helium`), Common
  misconception ("A common reading of the building-up order is …", the opener the packet assigns).
  No In practice, no A look back, no historical image (no history entries; no names, no dates).
- **Numbered equations:** `eq-ch18-pau-anti` (18.1), `eq-ch18-pau-slater` (18.2, the determinant and
  its expansion on two `gather` lines), `eq-ch18-pau-helium` (18.3, space part times spin part, on two
  lines).
- **Practice items (6) and Challenges (2):** `prc-ch18-pau-config`, `-shells`, `-parallel` (Math
  skill), `-newshell`, `-dips`, `-speed` (Math skill); `chl-ch18-pau-general`, `-alkali`. I left out
  the packet's open-ended Challenge on the dips among V, Co and Ni: an honest model answer needs the
  ground configurations of the ions (V⁺ is 3d⁴, not 3d³4s¹), which the registry does not store and
  the packet rules out. The Ne/Na ratio is in the text, so the practice item uses Ar/K and Kr/Rb.

## Decisions the editor may want to check

1. **Configurations** come from the registry through `\val` (`s183-cfg-…`), converted by the script
   from ASD's "[Ar].3d5.4s" to `[\mathrm{Ar}]3\mathrm{d}^{5}\,4\mathrm{s}^{1}`: upright subshell
   letters, **an explicit superscript 1** (1s²2s¹, [Ar]3d⁵4s¹) and a thin space between subshells.
   18.2 and 18.4 should use the same form. The predicted (building-up) configurations are computed
   by the script, which asserts that the order 1s 2s 2p 3s 3p 4s 3d 4p reproduces 34 of the 36
   stored ground configurations H–Kr and fails exactly for Cr and Cu (printed as "34 of the 36").
2. **Across the period: option (b)**, the hydride proxy, hedged and kept to two sentences: C–H in
   methane 108.7 pm to H–F 91.7 pm ("as we expect if the atoms shrink …"). Only CH₄ and HF are
   printed; NH₃ and H₂O are checked in the script (monotonic). Cutting these two sentences gives
   option (a) without other changes.
3. **Zinc and mercury:** the packet asks for "its lighter neighbor in the same group", but mercury's
   neighbor in group 12 is cadmium; zinc is two places up. I wrote "zinc, a lighter member of its
   group". Mercury's 234.3 K is the ITS-90 triple point, which the registry note says may be called
   the melting point (within 0.01 K).
4. **Relativistic paragraph:** four sentences (the packet allows two, a third for the ionization
   energies): one sets the scene (inner electrons move at a sizable fraction of c), one gives
   v/c ≈ Z/137 = 0.58 for mercury with the contraction, one gold's color and mercury's melting point
   (hedged: "accepted explanation", "largely"), one the ionization energies Au > Ag, Hg > Cd. The
   fine-structure constant is not named; 137 is printed from 1/α (3 s.f. in the text; 137.036 in
   P18.6 so that 79/137.036 = 0.576 reproduces).
5. **Exchange** stays qualitative, without integrals or symbols, and the mechanism is hedged as the
   packet asks ("The usual picture says … Careful calculations on atoms show, however, that the
   lowering also involves a closer approach of the electrons to the nucleus. The safe summary is
   that electrons with parallel spins keep apart and the energy is lower."). The dips at O and the
   chromium configuration use exchange with "in the usual account" and "probably".
6. **The 3d-metal paragraph** (slow rise from Sc to Zn) explains it by 3d electrons shielding the 4s
   electrons, hedged "in the usual picture". It makes no claim about which electron an ion loses.
7. **Forward pointer:** one, the packet's own ("general chemistry's Hund's rule, which Section 18.4
   explains with term symbols"). The Worked example says "a combination with no net spin" without
   naming the singlet.
8. **Lithium's 2s–2p gap** in the misconception box (1.85 eV) is recomputed from
   `species.Li.energy_levels_asd` (2p ²P1/2 − 2s), not read from 18.2's keys.
9. **The entry's "presumably held at least as firmly as helium's electrons"** is a hedged
   inference, not a number; no stored value gives a hypothetical 1s³ energy.
10. **Hedges in the trends:** "in the usual account" or "in the usual picture" appears three times
    (the dip at O, the 3d metals, the sizes down a group); the editor may thin them.
11. **Display layout:** Eqs. 18.2 and 18.3 are each a numbered one-line `equation` (the
    determinant; the space part) followed by an unnumbered display that continues it (`{}=` the
    expansion; `{}\times` the spin part); the expanded determinant in the Worked example is a
    two-line `gather*` without "ψ(1, 2) =" (the sentence before it names ψ(1, 2)). Reason: 320 px.
    `align` overflowed by about 100 px, because LaTeXML repeats the left column (ψ(1, 2), 61 px) on
    every row, and a two-line `gather` still overflowed by 5–40 px, because the equation-number
    column (about 48 px) is added to the widest line; inside the Worked example box only about 266 px
    are available. The determinant bars
    are `\left|\begin{matrix}…\end{matrix}\right|` (first draft: `vmatrix`, whose left bar rendered
    shorter than the right one in the browser's MathML). Brackets are never split across lines or
    inline math pieces (LaTeXML's math parser failed on split `\bigl[ … \bigr]`).

## Notation (for the chapter's batch to `spec/notation.md` §9)

- ψ(1, 2), ψ(2, 1): two-electron wavefunction; "1" stands for position and spin of electron 1.
- ψ_1s(1), ψ_2s(2): orbitals as 18.2 writes them.
- α(1), β(1): spin functions, m_s = +1/2 and −1/2 (in this section only; collisions as the packet
  lists; the text says once that the letters stand for nothing else here).
- Spin–orbital short form 1sα(1) = ψ_1s(1)α(1) (upright 1s, italic α), defined once.
- *a*, *b*: two general spin–orbitals in the Slater determinant, Eq. 18.2, and in C18.1 (italic;
  *a* and *b* are the van der Waals constants in Part I, a different part).
- *w*, *x*, *y*, *z*: entries of the generic 2 × 2 determinant in the Math note only; *x* = v/c in
  P18.6.
- v/c: speed of a 1s electron as a fraction of c (packet's form).
- Z_eff with E_h in C18.2 (18.2's symbol); **r** bold italic for a position in the P18.3 solution.
- No symbol for the ionization energy (words, as 18.2) and none for the radius (words: "half the
  bond length"; *r*_cov not needed).
- Determinant bars: `\left|\begin{matrix}…\end{matrix}\right|` in Eq. 18.2 and `smallmatrix`
  inside `\left|…\right|` in the Math note (inline). LaTeXML writes both as `<mo>|</mo>` around an
  `<mtable>`, so a screen reader reads a bar, a table of entries and a bar; the expanded second line
  of Eq. 18.2 carries the meaning in plain algebra.

## Registry values used and the numbers check (work/ch17/flags_registry.json)

No registry value was added. Used: `atomic_data.ionization_energies_asd` (IEs and configurations),
`atomic_data.homonuclear_bond_lengths_cccbdb` (Li₂–K₂, F₂–I₂), `species.CH4/NH3/H2O/HF` bond
lengths, `species.Li.energy_levels_asd`, `standards.its90_fixed_points` (Hg, Zn), `constants.alpha`,
`E_h`, `e`, `h`, `c`. Findings, as the script's docstring records:
- N1, N2, N4, N5, N7–N10: values this section does not read. No effect.
- N3 (Li I source, "not critically evaluated"): touches the one Li level used; the gap is printed to
  three significant figures (uncertainty 0.10 cm⁻¹ on 14,904 cm⁻¹). No effect.
- N6 (isotope clause of the IE table): irrelevant at two decimals. No effect.
- N11 (H₂ row duplicates species.H2): H₂ not used. No effect.
- N12 (radius definition): half the X₂ single-bond length down groups 1 and 17 (the table note
  calls it "one definition of an atom's covalent radius"); across period 2 the stored X–H lengths of
  CH₄–HF as a hedged proxy. CCCBDB's diatomic X–H lengths that N12 suggests are not stored and not
  used; if the editor prefers them, they would replace the two hydride numbers.

## Rounding

Ionization energies to two decimals; every ratio and derived value is computed from the printed
values (Ne/Na = 21.56/5.14 = 4.19; Li⁺/Li = 75.64/5.39 = 14.0; Ar/K 3.63; Kr/Rb 3.35; P18.6 chain
0.584 → 0.341 → 0.659 → 0.812 → 1.23; C18.2 ratio to E_h/2 = 13.606 eV printed to three figures,
then Z_eff = n√ratio). Bond lengths stored to 0.001 Å print as 0.1 pm; half bond lengths half-up to
0.1 pm in the table and to three significant figures in the text (from the printed table value).
Melting points to 0.1 K.

## Interactive (not added)

A periodic table in which hovering over or focusing an element shows its stored ground
configuration and first ionization energy and fills its orbital boxes, with parallel spins first;
static equivalent: Figure 18.1, its CSV and the text. Placement: after the paragraph on the shape of
the periodic table.

## Builds (final state, 2026-11-14 22:31)

- **Print:** `build_figures.ps1` and `build_print.ps1`: `PASS …\sandboxes\s183\book_print.pdf ua2`.
  No overfull box in the section (the first draft's table was 29 pt too wide; fixed). The two
  overfull boxes at "lines 5--5" are in the Chapter 19 and 20 opener stubs, not mine. Section on
  printed pages 8–11; `column_gaps.py --pages 8-11`: 0 columns with a gap over 10 percent (also 0
  over 3 percent). Every page of the section, the practice items and the solutions rendered and
  looked at.
- **HTML:** `build_html.ps1` (started only with fewer than four perl processes running):
  "Conversion complete: No obvious problems" (the earlier MathParser warnings from brackets split
  across lines are gone). axe-core over FILTER `/^(Ch18\.S3|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`:
  19 pages, 76 runs, **0 violations**; 320 px overflow only on Chx1.html (the known front-matter
  page). Ch18.S3.html no longer overflows (it did at 423 px and then 343 px in two earlier builds;
  see decision 11). Table numeric cells right-align. `axe.min.js` removed afterward; my browser tab
  closed.
- `prose_stats.py`: 2,999 words, median 18, short openers 1, colons 0.3 per 1,000.
