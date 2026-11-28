# Writer note: Section 27.1 Rate constants from partition functions

Writer, 2026-11-15 (sandbox `sandboxes/s271`, prompt `work/prompts/part5_writers/27.1.md`,
common block v4 and the Part V addendum of 2026-11-15).

## Storyline (written before drafting)

- **Question.** Section 11.1 stated the Eyring equation without derivation and measured steric factors
  that collision theory could not explain. Where do the universal factor k_B T/h and the steric factor
  come from?
- **Answer.** Treat the activated complex as a molecule in quasi-equilibrium with the reactants, with one
  vibration replaced by the motion over the pass. That motion contributes k_B T/(h nu‡) to the complex's
  partition function and crosses at about nu‡, so k = kappa (k_B T/h) K‡. For two atoms this is
  collision theory term for term; for molecules, the rotations lost on forming the complex give the steric
  factor, within a factor of about five of Table 11.1 by counting; writing K‡ as a Gibbs energy gives
  Eq. 11.5.
- **Entry (result first).** For two atoms the partition-function formula returns Eq. 11.3 term for term;
  for the three reactions of Table 11.1 a count of lost rotations returns the measured steric factors to
  within a factor of about five. By the end of the first page the reader knows: one formula, two tests,
  then Eq. 11.5.
- **Steps (one per subsection).**
  1. The activated complex as a molecule (quasi-equilibrium, K‡, Figure 27.1).
  2. The motion over the pass (low-frequency limit, Math note, k_B T/h).
  3. Rate constant and transmission coefficient (Derivation, kappa; the one forward pointer, to 27.2).
  4. Two atoms: collision theory again (Eq. 11.3 recovered, one number for a stated pair).
  5. Molecules: the steric factor counted (Table 27.1, Worked example OH + CH4, Your turn F + CH4).
  6. The Eyring equation derived (first-order step; A look back).
  The Common misconception (k_B T/h read as a frequency of the complex) closes step 2, where the
  cancellation is first shown, so that it is not adjacent to the Derivation (packet §10 allows either
  place).

## Decisions and what I was unsure about

- **Counting rule (Eq. 27.5, `eq-ch27-rat-steric`).** Each rotation that the complex turns into a stiff
  vibration contributes (T/Theta_R)^(1/2), from the reactant's own rotational constant (a linear rotor's
  T/Theta_R shared between its two rotations; the same per-rotation rule used for methane, ignoring the
  pi^(1/2) of the nonlinear-rotor formula, said "roughly" in the text). Rotations lost = reactants'
  rotations − complex's rotations + 2 (the two-atom formula already holds two). Symmetry numbers are left
  out of the rotational factors and replaced by the number of hydrogen atoms the attacker can take (2 for
  H2, 4 for CH4). For F + H2 and F + CH4 this equals the ratio of symmetry numbers (2/1 and 12/3); for a
  Cs OH···H···CH3 complex a strict symmetry-number count would give 12 (the three staggered positions of
  the OH hydrogen counted as separate passes). I chose the plain "number of H atoms" (stated in the text as
  the counting rule) because the torsion of that complex is soft and the three positions are not separate
  passes in any useful sense; a science checker may want this said. With 12, OH + CH4 would be 0.028
  (3.7 times the measured value); the conclusion (order of magnitude) does not change.
- **Results.** Counted P: F + H2 0.59 (measured 0.29, 2.0 times too large), F + CH4 0.10 (measured 0.53,
  5.3 times too small), OH + CH4 0.0092 (measured 0.0075, 1.2). No row misses by more than ten-fold in the
  table; the F + CH4 row is shown as the honest failure (wrong order relative to F + H2), with the hedged
  reason (loose complex, soft bends). The electronic factor of F (C27.3, registry addition below) brings
  F + H2 to 0.28 but pushes F + CH4 to 0.047, eleven-fold below the measured value; the text says this in
  one clause and C27.3 shows it.
- **No activated-complex geometry** (registry notes, "missing"): the packet's fallback is used. P27.2 and
  C27.2 use a stated F–H–H geometry (0.155 and 0.077 nm) chosen in the script and called illustrative in
  the items. Psi4 was not used (the packet does not call for a computed geometry). C2 of the packet
  (F + H2 TST vs collision theory with a published geometry) is replaced by C27.2, the moment-of-inertia
  test with the illustrative geometry (I‡/(mu d_AB^2) = 0.46, corrected P 0.27).
- **Registry check N2** (Evans and Polanyi "independently"): the A look back says only "In the same
  year". Eyring's month (February) is in the stored statement and page locator.
- **Two-atom number.** A fluorine atom and a hydrogen atom, chosen for their masses (said so), r‡ =
  their pair diameter from 11.1's diameters (0.2838 nm): q_R‡ = 94.8, A = 6.50e-10 cm3 molecule-1 s-1
  both ways (the script asserts the two routes agree to 1e-12).
- **Values of Section 11.1** recomputed and asserted against `book/compute/out/ch11_01.tex`: k_B T/h at
  298 K (6.21e12), h/k_B T (0.16 ps), the three measured steric factors, E_min/R of F + CH4 (260 K), the
  JPL uncertainty factor (1.4), the F + H2 reduced mass (1.822) and pair diameter (0.2898 nm), M(F),
  M(H).
- **Delta‡E0 vs E_min**: said in one sentence (close, not identical; zero-point energies and the factors
  of T in front); for two atoms they coincide.
- **Quasi-equilibrium**: hedged in one clause ("plausible when the reaction is slow compared with the
  collisions that keep the reactants' energies in their Boltzmann distribution, and we take it on trust").
- **Forward pointer**: one, to Section 27.2 (recrossing and tunneling as departures of kappa from 1). The
  Eyring subsection says that a standard concentration enters for bimolecular reactions without naming
  27.2.
- **Word "very"** avoided: the outline's "very loose vibration" is written "a vibration that is barely
  held at all" / "vanishing frequency".

## Registry values added (sandbox `sandboxes/s271/registry/data.json`, for the merge)

- `species.OH.diatomic_constants_X_huber_herzberg`: T_e 0, omega_e 3737.761, omega_e x_e 84.8813, B_e
  18.9108, alpha_e 0.7242, D_e 19.38E-4, r_e 0.96966 Å; NIST WebBook SRD 69 (Huber and Herzberg),
  https://webbook.nist.gov/cgi/cbook.cgi?ID=C3352576&Mask=1000, ground-state row X 2Pi_i of 16O1H
  (read 2026-11-15; footnote 21 A_v = −139.21 cm-1 noted).
- `species.F.energy_levels_asd`: F I 2P3/2 0.000, 2P1/2 404.141 (unc 0.002), lowest 3s level 102405.71
  cm-1; NIST ASD 5.12, F I level list (CSV output read 2026-11-15).
  Both written with `tools/registry_json.py` `dump()`; a check confirmed nothing else changed.

## Proposed notation (spec/notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *ν*<sup>‡</sup> | frequency of the loose motion along the reaction coordinate (cancels) | 27.1 | proposed (packet decision 8) |
| Δ<sup>‡</sup>*E*<sub>0</sub> | molar energy of the complex's lowest level above the reactants' lowest levels | 27.1 | proposed (packet decision 8) |
| *q*<sup>‡</sup> | partition function of the complex without the reaction-coordinate factor | 27.1 | proposed (packet decision 8) |
| *r*<sup>‡</sup> | distance between the two atoms of a diatomic complex | 27.1 | proposed (packet decision 8) |
| *K*<sup>‡</sup>, *κ* | as in packet decision 8 (K‡ without the reaction-coordinate factor; transmission coefficient) | 27.1 | proposed |
| *q*<sub>V,new</sub>, *q*<sub>R,lost</sub> | products of the partition functions of the new vibrations and of the rotations lost on forming the complex (Eq. 27.5) | 27.1 | proposed |
| *Λ*<sub>AB‡</sub> | thermal wavelength of the complex (Λ of 25.3 with a label) | 27.1 | proposed |
| *q*<sup>‡</sup><sub>full</sub> | partition function of the complex including the reaction-coordinate factor (Derivation 27.1 only) | 27.1 | proposed |
| *δ*, *m* | length of the stretch at the top and effective mass (Challenge C27.1 only, local) | 27.1 | local |

## Interactive (not built)

A counting calculator: the reader picks the reactants' shapes (atom, linear, nonlinear) with their
rotational constants and the complex's shape, and sees the rotations lost, q_R,lost and the counted
steric factor, with Table 11.1's measured values marked. Table 27.1 and the Worked example are its static
equivalent.

## Length and shape

- **Words:** 3,803 (prose_stats, boxes included, practice and solutions excluded) against the target of
  4,000 (5 pages × 800); 5 percent below, inside the ±20 percent band. The outline's scope is covered;
  I did not pad (no Quick example or In practice, which the packet's box budget excludes).
- **prose_stats:** median sentence 21 words, 2.4 short sentences per 1,000, one short paragraph opener
  ("The powers of the temperature tell the same story."), 0.5 colons per 1,000; the two "short pairs" are
  the initials "M. G. Evans and M. Polanyi" split by the tool. "hence" once; no "notice", "very",
  "really". No sentence opens with a cross-reference (checked by search).
- **Share of words before the main result** (Eq. 27.3, `eq-ch27-rat-tst`): about 1,270 of 3,800, 33
  percent; the result itself is announced in words in the second lead paragraph.
- **Boxes:** Math note (low-frequency limit), Common misconception, Derivation 27.1, Math note
  (canceling factors), Worked example 27.1, A look back: four boxes of the counted kinds plus two Math
  notes; no two boxes adjacent without text between them.

## First sentences of the paragraphs, in order

1. For two atoms that react on contact, a rate constant built from partition functions returns the
   collision-theory result of Section 11.1, Eq. 11.3, term for term.
2. Both results follow from a single idea about the top of the pass.
3. (The activated complex as a molecule) Transition-state theory treats the activated complex as a molecule
   in equilibrium with the reactants, except for one motion that carries it over the pass.
4. The complex F···H···H of the reaction F + H2 makes this description concrete.
5. The theory rests on one assumption about how many complexes there are.
6. For a reaction A + B in the gas, we count concentrations as numbers of molecules per unit volume, … and
   write the equilibrium constant of the complex exactly as in Section 26.3.
7. The energy Δ‡E0 is measured between lowest levels, as Figure 27.1 shows, and not between the bottoms
   of the curve.
8. (The motion over the pass) The motion along the reaction coordinate still has to be counted.
9. [Math note] The vibrational partition function of Section 25.2 … is q_V = 1/(1 − e^−x).
10. The motion over the pass therefore contributes the factor k_B T/hν‡ to the partition function of the
    complex.
11. The same frequency also sets how fast the complexes leave.
12. [Misconception] Some students read k_B T/h as a vibrational frequency of the activated complex …
13. (Rate constant and transmission coefficient) Multiplying the number density of complexes by their rate
    of crossing gives the rate of reaction, and dividing by the reactant concentrations gives the rate
    constant.
14. The factor κ is the transmission coefficient, the fraction of complexes reaching the top that go on to
    products.
15. [Derivation 27.1: assumptions; First … Fourth …]
16. (Two atoms) The first test is the simplest reaction there is, two atoms A and B that meet and form a
    diatomic complex whose one vibration is the reaction coordinate.
17. Inserted into Eqs. 27.1 and 27.3 with κ = 1, these pieces give Eq. 27.4.
18. [Math note] A ratio of partition functions simplifies when each factor is written with its powers of
    mass, temperature and h.
19. The result is the collision-theory rate constant of Eq. 11.3, term for term.
20. The powers of the temperature tell the same story.
21. For a sense of the numbers, take a fluorine atom and a hydrogen atom, chosen here for their masses …
22. (Molecules) When the reactants are molecules, the bookkeeping changes in one essential way.
23. A linear rotor has q_R = T/Θ_R …, and this sum is shared between its two rotations.
24. The cost of one lost rotation depends on the molecule that loses it.
25. For F + H2 with a linear complex, the count is two rotations lost, both those of H2.
26. The same count, applied to all three reactions of Table 11.1, fills Table 27.1.
27. [Worked example 27.1, OH + CH4; Your turn F + CH4]
28. The fluorine–methane row is the honest failure of the table.
29. (The Eyring equation, derived) For a first-order step … the complex forms from a single reactant.
30. The split of Δ‡G into the enthalpy and the entropy of activation then follows as in Section 11.1.
31. [A look back] Transition-state theory appeared in print in 1935, in a paper by Henry Eyring and in one
    by M. G. Evans and M. Polanyi.

## Builds

- Figures: `.\build_figures.ps1` (ch27_01_pass PDF + SVG, 10 text elements).
- Print: `.\build_print.ps1`, veraPDF PDF/UA-2 PASS; no overfull boxes from this section after Table 27.1
  became `table*` (the six columns were 39 pt too wide for a column); column_gaps on pages 15–19: 0
  columns with a gap over 10 percent.
- HTML: `.\build_html.ps1`, "Conversion complete: No obvious problems". Headless axe with
  `audit_s271.js` (FILTER as in the packet): 24 pages, 96 runs, 0 violations, no page wider than 320 px.
  The first audit found three displays and three inline chains too wide at 320 px (Eqs. 27.1 and 27.4,
  the first Math note, P27.2, P27.3 and C27.1 solutions); all were split into aligned lines or shorter
  pieces, and the second audit passed. `axe.min.js` removed afterward.
- Final print build after the reflow fixes: PDF/UA-2 PASS; column_gaps pages 15–20: 0.
- `tools/si_comma_check.py`: no hit in this section's files.

## Figure for human review

Figure 27.1 (`fig-ch27-rat-pass`, TikZ, `figures/src/ch27_01_pass.tex`) is a schematic: flagged for human
review. Model curve with no numbers; the motion-over-the-pass arrow is drawn just above the top, the
Delta‡E0 arrow to the right of the curve so that it crosses no line.
