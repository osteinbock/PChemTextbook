# Writer note: Section 17.1 The energy levels and spectrum of hydrogen

Writer agent (claude-opus-5-5), prompt writer_common_v4 + packet of 2026-11-14, sandbox `sandboxes/s171`.
Files: `sandboxes/s171/src/ch17_01.tex`, `ch17_01_practice.tex`, `ch17_01_solutions.tex`,
`compute/ch17/ch17_01.py` (writes `compute/out/ch17_01.tex`, 162 values), figures
`figures/ch17_01_veff.{pdf,svg,csv}` and `figures/ch17_01_levels.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question:** Why do hydrogen's lines obey a formula with a single constant, and what sets that constant?
- **Answer:** The Coulomb attraction makes the energy of a one-electron atom depend on one integer,
  E_n = −Z²(μ/m_e)hcR∞/n²; every line is the difference of two such levels, and R∞ is built from the
  electron's mass and charge, h, ε0 and c.
- **Entry (a striking number):** a formula that contains only constants of nature puts hydrogen's red line
  at 656.47 nm in vacuum, and the measured levels put it at 656.46 nm (about one part in 10⁵); the second
  paragraph says that the Schrödinger equation yields this formula, which Section 13.3 could only fit.
- **Steps (one subsection each):**
  1. An electron held by Coulomb's law: the potential, the Schrödinger equation in spherical
     coordinates (Math note 1), the kinetic energy split into a radial part and L̂²/(2μr²); why one
     electron makes the problem exactly solvable.
  2. Radial motion in an effective potential: ψ = R_nl Y_l^ml, the radial equation with the
     effective potential (Math note 2, Figure 17.1); a one-dimensional problem of the Chapter 15 kind.
  3. Energies that fall as one over n squared: the ground state by substitution (Derivation 17.1), the
     size of the atom as a compromise, the general result, a0, R∞, the hartree, the ionization energy;
     the misconception box on negative energies.
  4. Every line is a difference of two levels: Lyman and Balmer series, series limits, absorption by
     cold gas, Section 13.3's formula explained (Balmer's constant 4/R_H, air against vacuum), computed
     against measured (Table 17.1, Figure 17.2), Example 17.1.
  5. Heavier nuclei and the reduced mass: hydrogen-like ions and Z², the reduced mass, H against D, He+.

Changes from the packet's proposal: the second subsection is titled "Radial motion in an effective
potential"; a paragraph on the size of the atom as a compromise between kinetic and potential energy follows
the Derivation (it prepares the misconception box, mean kinetic energy = −E, without naming the virial
theorem); a paragraph on why cold hydrogen absorbs only Lyman lines (the 10.2 eV step is about 400 k_BT,
Section 0.1's comparison) was added to step 4.

## First sentences of the paragraphs, in order

1. A formula that contains nothing but constants of nature puts the red line of hydrogen at 656.47 nm in vacuum.
2. The Schrödinger equation of Section 14.1 yields that formula and explains its constant.
3. A hydrogen atom is a proton and an electron held together by the electrical attraction between their opposite charges.
4. For now we hold the nucleus fixed in space, as if it were infinitely heavy, and follow the electron alone.
5. (Math note) In spherical polar coordinates a point is fixed by three numbers, as in Section 16.3.
6. Rewritten in spherical polar coordinates, ∇² splits into a part that acts on r and a part that acts on the angles only.
7. That the atom has only one electron is what makes this problem solvable exactly.
8. Because the potential energy depends on r alone, the angles enter the Hamiltonian only through L̂², and the spherical harmonics of Section 16.3 take care of them.
9. Inserting this product into Ĥψ = Eψ, the operator L̂² acts on Y alone and returns the number l(l+1)ħ².
10. (Math note) The effective potential is a sum of two terms, and its shape follows from adding their curves point by point.
11. Accordingly, Eq. 17.2 describes a particle that moves along one coordinate, r, in the potential energy V_eff(r).
12. The three curves of Figure 17.1 show what the centrifugal term does.
13. The lowest energy should belong to the state without angular motion, l = 0, …
14. (Derivation) We assume the Coulomb potential …, a particle of mass μ, and l = 0 … / The radial equation needs the first derivative of R …
15. For hydrogen with a fixed nucleus, Z = 1 and μ = m_e, the length of the Derivation is the Bohr radius.
16. The size of the atom is a compromise between two energies.
17. Beyond the ground state, a full treatment of the radial equation … finds acceptable solutions only for the energies E_n = … (main result, Eq. 17.4).
18. The energy depends on n alone and not on l, although l appears in the radial equation.
19. The Coulomb energy at the distance a0 is a natural unit of energy for electrons in atoms, the hartree.
20. The ionization energy of an atom is the smallest energy that removes an electron from its ground state.
21. (Misconception) Some students read the negative energy of a bound electron as a sign error, or as a sign that its kinetic energy is negative.
22. An atom that drops from a level n2 to a lower level n1 emits a photon that carries away the energy difference.
23. The lines that end on n1 = 1 form the Lyman series, and those that end on n1 = 2 form the Balmer series.
24. Which of these lines a gas absorbs depends on which levels its atoms occupy.
25. With n1 = 2 and Z = 1, Eq. 17.6 is the formula of Section 13.3, and its constant is now explained.
26. The test of Table 17.1 is a stringent one, because the formula has no adjustable parameter left.
27. (Example 17.1) A hydrogen discharge lamp glows with a blue-green line, listed at 486.13 nm in air.
28. A hydrogen-like ion has a single electron around a nucleus of charge Ze, as in He+, Li2+ and Be3+.
29. The lengths shrink as 1/Z while the energies grow as Z², …
30. Until now the nucleus has stood still, but it does not.
31. For hydrogen m_N is the proton mass m_p, and … the ratio μ/m_e is 0.99946.
32. A nucleus so much heavier than the electron hardly moves, and that is why the correction is small.
33. Deuterium, the heavy isotope of hydrogen, tests the correction directly.
34. The helium ion repeats the test with a heavier nucleus, the alpha particle.

**Share before the main result.** The result is stated in words in the Key idea and in the second paragraph
(within the first 150 words). Eq. 17.4 itself appears after 46% of the words (1,694 of 3,703 by my count),
after the Derivation of the ground state, which the packet places before it.

## Length

prose_stats: 3,685 words (target 4,000; band 3,200–4,800), median sentence 21 words (the tool joins the
sentences around display equations, which inflates it), 1 short paragraph opener (the table header row,
an artifact of the tool; no real one), 2 colons (0.5 per 1,000), 1 "hence", 1 "Notice", 0 "very".
About 8% below the target: the outline's scope is covered, and the remaining budget would have gone into a
derivation of ∇² in spherical coordinates (16.3 owns it; the packet says no derivation) or into the radial
functions for n > 1 (17.2 owns them). The Derivation and Example are complete; I did not pad.

## Registry numbers check (work/ch17/flags_registry.json), how each finding is handled

- **N2 (should-fix).** (a) The H–D comparison uses only the two ionization limits: IE(D) − IE(H) =
  29.84 cm⁻¹ from NIST's values against 29.84 cm⁻¹ from the reduced masses (asserted equal to the printed
  digits in the script). The Hα–Dα shift is printed only as computed from the masses (0.18 nm) and is
  said to be computed; `species.D.balmer_alpha_asd` is not used. (b) For the formula-against-levels
  comparison (entry, Table 17.1, Example 17.1) the levels n = 2 and 3 are the all-level centroids
  (weights 2J + 1) computed from ASD's fine-structure rows (82259.111 and 97492.309 cm⁻¹), as N2
  recommends; n ≥ 4 are the shell rows (no fine-structure rows stored; the fine structure scales as 1/n³).
  The script asserts that using ASD's shell rows instead changes no relative difference by more than
  0.4 × 10⁻⁵, so "about one part in 10⁵" does not depend on the choice. The table note says the n = 2, 3
  levels are averages over their components.
- **N4.** No A values used.
- **N5.** The H limit and the He II, Li III, Be IV energies are called "NIST's evaluated value(s)", never
  measured; the levels n = 2–12 (evaluated experimental data, flag '') are called measured.
- **N11.** Ionization energies in eV from `atomic_data.ionization_energies_asd`; the cm⁻¹ table is not read;
  the script asserts that the H limit (cm⁻¹, level table) times hc/e equals the eV row.
- N1, N3, N6–N10, N12 concern keys this section does not use.

## Packet points I changed or could not follow

- **Li²⁺ and Be³⁺ departures from Z².** The packet suggested saying that the remaining departures of
  IE(Li²⁺)/IE(H) and IE(Be³⁺)/IE(H) from 9 and 16 (a few parts in 10⁴) come from relativity. That would be
  wrong: most of each departure is the reduced mass (hydrogen's light nucleus makes its own IE smaller;
  even an infinitely heavy Li nucleus gives 9 × 1.000545 = 9.0049 of the stored 9.0050). The text instead
  shows the remainder where it can be computed from stored masses: IE/(Z²(μ/m_e)hcR∞) − 1 is 1.1 × 10⁻⁵ for H
  and 4.5 × 10⁻⁵ for He⁺, "roughly four times as much", attributed to relativity with a hedge ("likely the
  main source"). P17.3(b) shows the reduced-mass point for Li²⁺ with the infinitely-heavy-nucleus limit.
- **μ from the start.** All equations carry μ from the first subsection ("with a fixed nucleus μ is
  m_e; the last subsection shows ... 0.99946 m_e"), so that R_H can be used in the line subsection before the
  reduced mass is derived. The value 0.99946 is quoted before Eq. 17.7 justifies it; an internal forward
  reference within the section.
- **Forward pointer (one).** "several angular states share each value of n, as Section 17.2 counts"
  (sec-ch17-orbitals), as the packet allows. No pointer to 17.3: the spin/relativity remainder is named in
  clauses without a section number.
- **13.3 pointer delivered.** "Eq. 17.6 is the formula of Section 13.3, and its constant is now explained";
  Balmer's form λ = (4/R_H)n²/(n² − 4) is derived and 4/R_H = 364.71 nm computed; the air fit "smaller by about
  3 parts in 10⁴" comes from the stored air (Ritz) and vacuum (levels) Balmer wavelengths (mean of the
  six lines, 2.7–2.8 × 10⁻⁴). I do not know how 13.3 writes the formula; the lead says only "a difference of
  two terms, 1/2² − 1/n², and a constant that had to be fitted". The chapter reader should check this
  matches 13.3.
- **Balmer's year** comes from `history.balmer-hydrogen-lines-1885` through \val. No other history.
- **Example 0.1's question shape** avoided: Example 17.1 identifies a transition from a wavelength.
- **Collision check.** μ is the reduced mass only; the trial length a (Derivation) and a0; R never bare
  (R∞, R_H, R_nl with the sentence "neither the gas constant nor the Rydberg constant").
- **k_BT** appears twice (Coulomb energy at a0 ≈ 1100 k_BT; the 1 → 2 step ≈ 400 k_BT at 298 K),
  citing Section 0.1; k_B from the registry.
- **Bond enthalpy of H2** (436.0 kJ/mol, 2ΔfH(H, g), the same derivation as Section 0.1) compared with the
  molar ionization energy (1,312 kJ/mol, ratio 3.0).

## Notation used that is not in spec/notation.md (for the chapter batch, §9)

R∞ (`R_\infty`), R_H (`R_\mathrm{H}`), E_h (`E_\mathrm{h}`), V(r) (potential energy), V_eff
(`V_\mathrm{eff}`), r, θ, φ (spherical polar; φ is the azimuth), ∇² (Laplacian, defined in a clause),
L̂² and l(l+1)ħ², Y_l^{m_l}(θ, φ), R_nl(r), m_N (`m_\mathrm{N}`), m_p, m_d (CODATA names), n1, n2 (lower and
upper level of a line), a (trial decay length in the Derivation only), λ_calc and λ_meas (table headings),
E_n. dτ is not used. ∂ for partial derivatives (Section 0.2).

**Possible duplicate term:** `\term{reduced mass}` here; Section 15.3 may also term it (packet note).
Terms defined here: Coulomb potential, radial equation, effective potential, Bohr radius, Rydberg constant,
hartree, ionization energy, Lyman series, Balmer series, series limit, hydrogen-like ion, reduced mass.

## Registry

No values added. Registry keys read: constants h, c, e, epsilon_0, N_A, k_B, m_e, m_p, m_d, m_alpha, R_inf
(value and uncertainty), a_0, E_h; species.H.energy_levels_asd, balmer_lines_asd, dHf_298_g;
species.D.energy_levels_asd; atomic_data.ionization_energies_asd; materials.visible_light.wavelength_range_nasa;
history.balmer-hydrogen-lines-1885. The script also checks that R∞, a0 and E_h follow from the formulas of the
text (asserts to 1e-9).

## Figures, table, boxes

- Figure 17.1 `fig-ch17-hyd-veff` (matplotlib): V_eff for l = 0, 1, 2 and the centrifugal term for l = 1, in eV
  against r/a0, fixed nucleus. The n = 2, 3 level lines were left out (they crowd the curves at the right).
- Figure 17.2 `fig-ch17-hyd-levels` (matplotlib, two panels): (a) levels n = 1–6 with three Lyman and four
  Balmer arrows labeled with computed vacuum wavelengths; (b) the lines up to n2 = 40 on a wavelength axis
  with the visible range (380–700 nm, NASA, registry) shaded. Both rendered and inspected; labels do not
  overlap. CSVs written.
- Table 17.1 `tab-ch17-hyd-lines`: six lines, λ_calc and λ_meas (vacuum), 10⁵Δλ/λ = 1.1–1.3.
- Boxes: Derivation 17.1, Common misconception ("Some students …"), Example 17.1; two Math notes. No
  In practice box, no history image, no interactives. Candidate interactive for the web edition: a slider
  for n2 that moves a line along the computed spectrum of panel (b) and highlights the two levels in (a).
- Practice: P17.1–P17.6 (P17.6 Math skill: minimum of V_eff, cites Section 1.2's Math note on a peak);
  Challenges C17.1 (Math skill: r e^{−r/2a0} by substitution, E2), C17.2 (m_e/m_p from IE(D)/IE(H) with
  m_d = 2m_p; off by 0.053% because m_d = 1.99901 m_p), C17.3 (series ranges; n1 = 3 and 4 overlap).
  Every number in items and solutions comes from the script; printed results are computed from printed
  inputs where a step prints them (Example 17.1, P17.3, C17.2).

## Builds and checks (final, 2026-11-14)

- Print (short book): `PASS ...\sandboxes\s171\book_print.pdf ua2`; no undefined references; no overfull
  box from my files (the two in the log are the ch19/ch20 opener stubs). Section on pp. 7–12 of the short
  book (PDF pages 13–18). `tools/column_gaps.py --pages 13-18`: 0 columns over 10%.
- HTML: "Conversion complete: No obvious problems"; Ch17.S1 has 3 box titles as h3.
- axe (`audit_all.js`, FILTER `/^(Ch17\.S1|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages,
  76 runs, **0 violations**; at 320 px only Chx1.html overflows (known front-matter page). A first run
  found empty-table-header (math-only header cells, LaTeXML guessed row headers) in Table 17.1 and four
  displays and eight inline chains wider than 320 px; fixed (transition merged into the Line column,
  text in every header, displays as align lines, inline chains split at relation signs). Table numeric
  cells right-align in HTML. axe.min.js removed afterward; my browser tab closed.
- prose_stats: 3,685 words, median 21, 1 "short opener" (the table header row, a tool artifact), 2 colons.
- Every figure rendered and inspected (Figure 17.2 needed one round: n = 3 and n = 4 labels moved apart).
