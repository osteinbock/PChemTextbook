# Writer note: Section 19.2 One electron, two nuclei: the LCAO method

Writer, 2026-11-14. Sandbox `sandboxes/s192` (short book, Part III). Prompt: `work/prompts/writer_common_v4.md`.
Files: `src/ch19_02.tex`, `src/ch19_02_practice.tex`, `src/ch19_02_solutions.tex`, `compute/ch19/ch19_02.py`
(writes `compute/out/ch19_02.tex`, `figures/ch19_02_curves.{pdf,svg,csv}`, `figures/ch19_02_orbitals.{pdf,svg,csv}`).

## Storyline (written before drafting)

- **Question.** How can a single electron hold two protons together, and what does the simplest orbital
  of a molecule say about bonding in general?
- **Answer.** A sum of the two atoms' 1s orbitals, with coefficients fixed by the variation principle,
  gives two levels. The bonding level binds the ion; the antibonding level rises further than the bonding
  one falls, because the overlap enters the two energies with opposite signs; and better trial functions
  climb down a ladder of energies to the bond that thermochemistry measures, never past it.
- **Steps** (one subsection each):
  1. A trial orbital built from two atoms (the LCAO; the variation principle of 18.1 makes it a test).
  2. Three integrals that decide the bond (*S*, *α*, *β*; the Hamiltonian convention stated).
  3. Two equations, two energies (secular equations with a Derivation, Math note on the vanishing
     determinant, *E*±, *ψ*±).
  4. Why the antibonding orbital climbs further (the factor (1 + *S*)/(1 − *S*), Figure 1, Worked
     example, misconception).
  5. Better trial functions, lower energies (the ladder, Table 1).
  6. Where the electron goes (Figure 2), closing on the entry.
- **Entry: a striking number.** Take one electron away from H2 and the two protons still hold together
  with 59 percent of the bond energy of H2 (both *D*0 from the script). One shared electron already makes
  most of a bond; no electron pair is needed. (19.1 opens with 1927 history, 19.3 with a puzzle, 19.4 with
  the result: this entry differs from all three.)

The storyline was kept as planned. The subsection headings are the packet's suggestions ("A trial orbital
built from two atoms", "Three integrals that decide the bond", "Two equations, two energies", "Why the
antibonding orbital climbs further", "Better trial functions, lower energies", "Where the electron goes");
none is on the packet's list of headings to avoid.

## Paragraph first sentences, in order

(From `src/ch19_02.tex`; X marks math, boxes included.)

1. Take one electron away from a hydrogen molecule, and the two protons still hold together.
2. We now build the simplest molecular orbital for this electron, a sum of the two atoms' 1s orbitals, and let the variation principle of Section 18.1 choose how much of each it contains.
3. When the two protons are far apart, the electron sits in the 1s orbital of one of them, φA on nucleus A or φB on nucleus B, with the energy E1s = −Eh/2 of a hydrogen atom (Section 17.1).
4. A one-electron wavefunction that extends over a whole molecule is a molecular orbital.
5. The trial function of Eq. 19.x is a guess, and the variation principle of Section 18.1 turns it into a test.
6. The energy of the trial function depends on the Hamiltonian, and we must first say which one we use.
7. The first measures how much the two atomic orbitals occupy the same space.
8. The second integral, the Coulomb integral, is the energy of the electron in φA in the field of both nuclei.
9. Far apart, the electron cloud of A looks like a point charge from nucleus B, so the attraction is close to e²/4πε0R and nearly cancels the repulsion of the nuclei that we add later.
10. It comes from the third integral, the resonance integral, a cross term between the two orbitals.
11. The variation principle asks for the coefficients that make the energy of Eq. 19.x lowest.
12. (Derivation) We assume that φA and φB are real and normalized, that the two nuclei are alike, and that R is fixed.
13. (Derivation) At the minimum, the partial derivative of E with respect to each coefficient, the other held fixed, is zero (Section 2.5).
14. Both equations are linear in cA and cB, and the right side of each is zero.
15. (Math note) Two equations ax + by = 0 and cx + dy = 0 always have the solution x = y = 0, which here would mean no orbital at all.
16. The condition is the secular determinant set to zero.
17. The normalization integral of either orbital is cA²(2 ± 2S), and setting it to 1 gives ψ±.
18. The two orbitals are built from the same atomic orbitals and differ only in the relative sign of the two parts.
19. The two energies of Eq. 19.x are best compared from α, the energy the electron would have in either atomic orbital alone.
20. Only in the limit S → 0, at large distances, do the two shifts become equal and opposite, and then both vanish.
21. The normalization factors of Eq. 19.x offer one way to read the asymmetry.
22. Adding the repulsion of the nuclei to each energy gives the two potential-energy curves.
23. (Example) Calculate the energies of the bonding and antibonding orbitals of H2+ at R = 2.00 a0 (106 pm) …
24. (Misconception) Some students expect the antibonding orbital to rise by exactly as much as the bonding orbital falls …
25. The variation principle that fixed the coefficients also ranks trial functions.
26. The first improvement keeps two 1s orbitals but lets their size vary.
27. Larger sets of functions give the electron more shapes to choose from, and the energy keeps falling.
28. The ladder also shows why bond energies are hard to calculate.
29. The value from measurement rests on a thermochemical cycle built from measured ionization energies.
30. This is the value quoted in the opening paragraph, and it is measured from the lowest vibrational level of the ion.
31. The two orbitals of Eq. 19.x differ most clearly in where they put the electron.
32. The antibonding orbital does the opposite, because subtracting φB from φA cancels the two exactly wherever they are equal.
33. Both densities are unchanged by a rotation about the axis, so the profiles of Figure 19.x also convey their shapes in space.
34. We can now account for the ion of the opening paragraph.

**Share of words before the main result** (E± = (α ± β)/(1 ± S), `eq-ch19-lca-epm`): 1,440 of 3,398 words of
prose (boxes included, tables and displays excluded), 42 percent. The first printed page already states the
two-level result in words (lead paragraph 2).

## Length

`tools/prose_stats.py`: **3,558 words** (median sentence 21 words; 6 short sentences, 1.7 per 1,000; 0 short
paragraph openers; 4 colons, 1.1 per 1,000; 40 paragraphs, none over six sentences outside the counter's
display joins). Target 4,000 (5 pages × 800); band 3,200–4,800. I end 11 percent below the target, inside the
band, because the scope is covered and the section carries 11 numbered or displayed equations, a table and
two figures whose words prose_stats does not count (captions, long descriptions and displays). I added the
paragraphs that teach something (the near-cancellation of α's attraction with the nuclear repulsion, the
normalization reading of the asymmetry, the total-energy-versus-bond-energy lesson of the ladder) and
stopped short of padding.

## Builds and checks

- Print: `PASS ...\sandboxes\s192\book_print.pdf ua2` (veraPDF PDF/UA-2), no undefined references; the
  two Overfull boxes in the log are in the chapter-opener stubs (Ch. 19 and 20), not in this section.
  `tools/column_gaps.py --pages 15-20`: 0 columns with a gap over 10 percent.
- HTML: LaTeXML clean for this section (two MathParser warnings in the solutions were removed by
  rewriting the expressions). axe-core with the FILTER of the brief: 19 pages, 76 runs, **0 violations**.
  The 320 px reflow test first found eight displays and two inline formulas wider than 320 px (secular
  equations, β, the Example's α/β and V± lines, the D0 cycle, C19.1's integrals, P19.2's quadratic formula,
  C19.2's force constant, C19.3's average); all were split into shorter aligned lines or separate math
  pieces. Second audit: only Chx1.html (known front matter) and the solutions page overflowed, the latter
  from two inline formulas, since split. Final audit after the last builds: 19 pages, 76 runs, 0 violations, and only Chx1.html (known) wider than 320 px. LaTeXML reports no warnings for this section.
- The 2 × 2 determinant renders in MathML as an `mtable` between two `|` fences (LaTeXML's `vmatrix`), which
  screen readers announce as a determinant or as a matrix between vertical bars; the alttext keeps
  `\begin{vmatrix}`. α, β, S, E±, ψ±, E_h and a0 come out as `mi`/`msub` with the expected characters.
- No vectors in this section (the new `\vect` macro is not needed).

## Figures, table, boxes

- **Figure 19.x `fig-ch19-lca-curves`**: V±(R) − E1s in eV against R in pm (50–400 pm), from the
  two-orbital model; the aug-cc-pVQZ minimum (105.7 pm, −2.79 eV) as a single point labeled "large-basis
  calculation"; dotted zero line. Garnet solid (bonding), steel blue dashed (antibonding). CSV of the
  plotted curves at 25 pm steps.
- **Figure 19.x `fig-ch19-lca-orbitals`**: two panels, ψ+² and ψ−² along the axis at R = 2.00 a0 (106 pm),
  each with the average of the two atomic densities (dark gold, dash-dot); nuclei marked by triangles; the
  node labeled. CSV at 0.25 a0 steps.
- Both figures rendered and inspected (PNG previews); labels moved off the curves after the first look.
- **Table 19.x `tab-ch19-lca-ladder`**: six rungs, four columns (trial function, R_e/pm, D_e/eV, origin); row labels "Two 1s orbitals", "Minimal Gaussian set", "Two scaled 1s orbitals", "Large set of functions", "Larger set of functions", "From measurement", explained in the table note.
- Boxes: Derivation (`der-ch19-lca-secular`), one Math note (the vanishing determinant), Worked example
  (`ex-ch19-lca-energies`), Common misconception ("Some students expect …"). No two boxes of the same type
  adjacent. No In practice box (no real application of H2+ with a stored number found), no A look back, no
  historical image.

## Departures from the packet, and why

- **Derivation box scope.** The packet puts the whole chain (quotient → secular equations → Math note →
  determinant → E± → coefficients) inside the Derivation. I kept only quotient → secular equations in the
  box and put the determinant, its two roots and the coefficients in the running text, with the Math note
  where the determinant first appears. Reason: the box "may be skipped on a first reading", yet E±, ψ± and
  the determinant condition are the section's main results and are cited by 19.4 and 20.2; a reader who
  skips the box must still meet them. Nothing is derived twice.
- **Ladder order.** The rows are ordered by energy, not as the packet lists them: the database's minimal set
  of Gaussian functions (STO-3G, 2.250 eV) lies *between* the unscaled LCAO (1.764 eV) and the LCAO with a
  varied exponent (2.354 eV). The text says so and gives a hedged reason (a fit only imitates the orbital
  it replaces). Basis-set names do not appear in the text or the table (20.3's terms); "large set" =
  cc-pVTZ, "larger set" = aug-cc-pVQZ.
- **Optional Z_eff row included.** I derived the scaled integrals (S(w), ζj(w), ζk(w), and
  α = ζ²/2 − ζ − ζj(w), β = −ζ²S/2 + ζ(ζ − 2)k(w), w = ζR/a0) and checked every closed form, including the
  kinetic cross term, against Gauss–Legendre quadrature in elliptic coordinates at five (ζ, R) pairs
  (agreement better than 1e-9). Result: Z_eff = 1.24, R_e = 106 pm, D_e = 2.354 eV.
- **Worked-example distance.** R = 2.00 a0 (106 pm), "chosen close to the minimum of the large-basis
  calculation", as the packet suggests; Figure 2 uses the same R. The misconception uses the LCAO's own
  minimum (2.49 a0, S = 0.46) so that its numbers do not repeat the Example's.
- **The two attraction integrals** are printed by value in the Example (0.4725 and 0.4060 E_h at
  2.00 a0) and their closed forms are given in Challenge C19.1, as the packet allows; only S's closed form is
  in the text.
- **Packet's suggested Challenge "show E± follows from the determinant and cA = ±cB"** is not used,
  because the text does exactly that; the three Challenges are the R → 0 limit, the curvature against the
  measured force constant, and the average of the two levels (the misconception, generalized).

## Registry: values used, flags handled

No registry value was added. Keys used: `constants.{E_h, a_0, e, N_A, h, c, m_p}`,
`species.H2+.hf_calc_cccbdb`, `species.H2+.diatomic_constants_X_huber_herzberg`,
`species.H2.ionization_energy_cccbdb`, `atomic_data.ionization_energies_asd` (H I),
`species.H.dHf_0_g_cccbdb`, `species.H2.diatomic_constants_X_huber_herzberg` (r_e, for one comparison).

Flags in `work/ch19/flags_registry.json`, handled in the script (comments at the top of `ch19_02.py`):

- **N9 (mine).** The cycle D0(H2+) = D0(H2) + IE(H) − IE(H2) is the WebBook's own route (note 9), giving
  2.651 eV. The spectroscopic r_e (1.052 Å) is quoted only to the picometer (105 pm, as the registry note
  asks) and named "from spectroscopy"; the curves and the text compare with the database's Born–Oppenheimer
  minimum (105.7 pm), which note 7 of the same page confirms. The registry entry's "presumably D_0" wording
  is the registry agent's to fix (N9's suggested fix); it does not affect any printed number.
- **N4.** Reduced mass in C19.2 is half the proton mass (`constants.m_p`), not from the standard atomic
  weight.
- N1, N2, N3, N5, N6, N7, N8, N10 concern values this section does not use.

Derived quantities (all from the script): D0(H2) = 432.1 kJ/mol = 4.478 eV; D0(H2+) = 2.651 eV
(255.7 kJ/mol, 59 percent of H2's); zero-point energy ν̃/2 − ν̃x_e/4 = 1144 cm⁻¹ = 0.142 eV, stated as an
approximation; D_e(measured) ≈ 2.651 + 0.142 = 2.793 eV, 3 meV above the aug-cc-pVQZ 2.790 eV (the
comparison holds to the printed figures, so it is printed); LCAO R_e = 2.49 a0 (132 pm), D_e = 1.764 eV
(packet's check values reproduced: S(2.00 a0) = 0.586, V+ = −1.46 eV, V− = +9.23 eV).

Printed results follow from printed inputs: the script rounds every intermediate it prints (helper `rnd`,
built on the shared `sig()`), computes each printed step from those, and asserts agreement with the
unrounded values. Two places differ in the last digit because of rounding of printed inputs, and the
solution says so: P19.2's quadratic gives −0.9648 E_h against −0.9649 E_h from Eq. E±; C19.3's direct check
gives 0.11525 E_h against 0.1152 E_h.

## Notation (proposals for `spec/notation.md` §9, Chapter 19 forms of the packet)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *α* | Coulomb integral ∫φA Ĥ φA dτ (electronic Hamiltonian, no nuclear repulsion) | 19.2 | proposed (outline decision 9) |
| *β* | resonance integral ∫φA Ĥ φB dτ (same Hamiltonian) | 19.2 | proposed (outline decision 9) |
| *φ*A, *φ*B | atom-centered orbitals (LaTeX `\varphi`, as the book writes the fugacity coefficient) | 19.2 | proposed |
| *ψ*±, *E*± | bonding and antibonding orbital and their energies | 19.2 | proposed |
| *c*A, *c*B | LCAO coefficients | 19.2 | proposed |
| *R*, *R*e | internuclear distance, its value at the minimum (19.1's) | 19.1/19.2 | proposed |
| *r*A, *r*B | electron–nucleus distances, upright labels | 19.2 | proposed |
| *E*h | hartree, e²/4πε0a0 (defined in a clause at first use here; Chapter 17's definition wins if it has one) | 19.2 | proposed |
| *E*1s | energy of the hydrogen 1s orbital, −Eh/2 | 17.1/19.2 | proposed |
| *V*±(*R*) | potential-energy curves, E± plus the nuclear repulsion | 19.1/19.2 | proposed |
| *Z*eff | varied 1s exponent (18.2's symbol) | 18.2 | proposed |

No other new symbols. Ionization energies are written in words (no symbol), and the force constant in
C19.2 is written in words as well. The 2 × 2 determinant uses `vmatrix`.

## Other notes for checkers and the editor

- Hamiltonian convention stated once in the text, as the packet asks ("Books differ in this choice …").
- "Resonance integral" is separated from valence-bond resonance in one clause; "secular equations" is not
  `\term`ed (18.1's), "secular determinant" is.
- Terms set: linear combination of atomic orbitals, LCAO, molecular orbital, overlap integral, Coulomb
  integral, resonance integral, secular determinant, bonding orbital, antibonding orbital, nodal plane.
- Citations by label to placeholders: 13.1 (waves, the interference analogy), 14.2 (only ψ² observed), 14.3
  (swap symmetry of the Hamiltonian integral for real functions; orthogonality integral), 15.3 (harmonic
  zero-point energy and force constant), 17.1 (E1s, hydrogenlike −Z²Eh/2), 17.2 (the 1s orbital formula in
  P19.4), 18.1 (variation principle; linear trial functions lead to secular equations), 18.2 (Z_eff), 18.3
  (2 × 2 determinant; opposite spins), 19.1 (Born–Oppenheimer, D0, De, Re, potential-energy curve,
  valence-bond resonance, H2's bond length). The chapter reader should check that 14.3 states the
  Hermitian-type symmetry I lean on in the Derivation ("for real functions, the integral of a Hamiltonian
  does not change when the two functions swap places"); if it does not, the sentence stands on its own.
- One forward pointer: Section 19.3 fills orbitals like these with the electrons of heavier atoms (last
  paragraph). The R → 0 limit and the united atom are in a Challenge, not promised in the text.
- Hedged causal story at Figure 2: the text says what the figure shows and that the accepted explanation
  (kinetic as well as potential energy) is beyond the section.
- Interactive (not added, per the rules): a slider for R that redraws ψ±, their densities and the two
  energies; Figures 1 and 2 are its static equivalent.
- Unrounded check values printed by the script: LCAO Re 2.4928 a0, De 1.7641 eV; Zeff 1.2380 at 2.0033 a0,
  De 2.3540 eV; LCAO curvature 96.5 N/m against 159.9 N/m from ω_e.
