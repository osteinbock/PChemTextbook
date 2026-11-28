# Writer note: Section 16.3 Motion on a sphere and the rigid rotor

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s163`. Files: `src/ch16_03.tex`,
`src/ch16_03_practice.tex`, `src/ch16_03_solutions.tex`, `compute/ch16/ch16_03.py`,
`figures/src/ch16_03_coords.tex` (TikZ), `figures/ch16_03_{coords,harmonics}.*`, `harmonics.csv`.

## Storyline (written before drafting)

- **Question.** What happens when a particle can move freely over the whole surface of a sphere, as
  the bond direction of a rotating diatomic molecule does about its center of mass?
- **Answer.** Its wavefunctions are the spherical harmonics, labeled by *l* and *m*<sub>*l*</sub>, with
  energies *l*(*l* + 1)*ħ*²/2*I* shared by 2*l* + 1 functions. Their shapes are the s, p and d patterns
  of general chemistry, and with *I* = *μr*<sub>e</sub>² the same ladder gives the rotational levels of a
  diatomic molecule, whose first step for CO matches the line received from interstellar gas to
  within half a percent.
- **Steps** (one subsection each):
  1. *Where a point on a sphere is*: spherical polar coordinates, the volume element (Math note),
     Figure 16.1.
  2. *Energies set by l alone*: the Hamiltonian *L̂*²/2*I*, the eigenvalues of Section 16.2 (its pointer
     delivered), the (2*l* + 1)-fold degeneracy, the energy scale, no zero-point energy, the *l* = 1
     check on cos *θ*.
  3. *The shapes behind s, p and d*: the spherical harmonics for *l* = 0, 1, 2, their densities and
     nodal directions, Figure 16.2.
  4. *Two atoms on a rigid rod*: *I* = *μr*<sub>e</sub>², the rigid rotor and *E*<sub>*J*</sub>, the HCl Worked
     example, the misconception on spacing; the In practice box closes with the CO line.
- **Entry.** A familiar picture: the s, p and d shapes that every general-chemistry student has
  drawn are not hydrogen's alone but the shapes of any particle that moves freely over a sphere.
  The lead then states the energies, says that a rotating molecule is such a particle, and gives the
  CO result (0.46%) in its last sentence, so the reader knows the destination by the end of the
  first printed page. (16.1 opens with the result, 16.2 with a puzzle.)

## Length

2,828 words by `tools/prose_stats.py` (boxes included), against the target 3,200 (88%; the band is
2,560–3,840). I stopped below the target because the outline's scope is covered and what is left
would be padding: the Worked example and the In practice box carry their arithmetic in displays
(which the count leaves out) rather than in prose, so they came out near 300 and 330 words instead
of the packet's 450 and 400, and the misconception is short, as the packet asked. Additions made
to reach this length are content, not filler: the energy scale (an electron on an atom-sized sphere
against HCl), the sign of the lobes, the rotor's wavefunction as an orientation of the bond, and
the correspondence-principle paragraph (2/*J*).

## First sentences of the paragraphs, in order

1. The s, p and d orbitals that every general-chemistry student has drawn, a sphere, a pair of lobes and a cloverleaf, are not peculiar to the hydrogen atom, or even to electrons.
2. A rotating diatomic molecule is a particle of this kind in disguise.
3. A point on a ring is fixed by one angle, the angle φ of Section 16.1.
4. The polar angle θ is measured from the positive z axis; it runs from 0 at the top of the sphere to π at the bottom.
5. The Cartesian coordinates follow from Figure 16.1, in which the point lies at the height r cos θ above the xy plane.
6. (Math note) A small change of each coordinate moves the point along one of three perpendicular directions …
7. The area element also tells us how to normalize a wavefunction that depends on the two angles only.
8. Consider a particle of mass m that is held at a fixed distance r from a center but is otherwise free to move over the sphere, the particle on a sphere.
9. Written in the two angles, the operator for the square of the angular momentum is [Eq. 16.1].
10. Since Ĥ is L̂² divided by a constant, the eigenfunctions of L̂² are also the eigenfunctions of the Hamiltonian.
11. The two quantum numbers come from two conditions on an acceptable wavefunction (Section 14.2).
12. Because the energy depends on l but not on m_l, the level with l = 1 holds three states of equal energy, …
13. The size of all these steps is set by the moment of inertia alone, through the factor ħ²/2I.
14. The lowest level, with l = 0, has zero energy, and its one wavefunction is the same in every direction.
15. One eigenvalue can be checked directly with Eq. 16.1.
16. The spherical harmonics with l up to 2 have simple forms.
17. For l = 0 the density is a sphere, the same in every direction, as for an s orbital.
18. The two lobes of Y₁⁰ also differ in sign, positive above the xy plane and negative below it, …
19. With l = 2 the shapes gain lobes and nodes, most visibly for m_l = 0.
20. The trend with m_l agrees with the vector model of Section 16.2.
21. The p_x and p_y orbitals of general chemistry, with their lobes along x and y, are not among these functions.
22. A diatomic molecule rotates about its center of mass, which lies on the bond, closer to the heavier atom.
23. The molecule therefore turns like a single particle of mass μ on a sphere of radius r_e.
24. A particle on a sphere with I = μr_e² is the rigid rotor.
25. The wavefunctions of the rotor are the spherical harmonics Y_J^{m_J}(θ, φ) of the bond direction, …
26. Relative to the energy already stored, the steps shrink as the molecule climbs, since (E_{J+1} − E_J)/E_J = 2/J.
27. The model assumes a bond that neither stretches as the molecule turns nor vibrates while it does.
28. (Example 16.1) A molecule of hydrogen chloride, H³⁵Cl, has the equilibrium bond length r_e = 127.4552 pm.
29. The rotational step of HCl is about 5.5 times that of carbon monoxide, which the In practice box below computes.
30. (Misconception) A common expectation, carried over from the oscillator of Section 15.3, is that the rotational levels of a molecule are evenly spaced as well.
31. (In practice) Carbon monoxide, ¹²C¹⁶O, has the relative atomic masses 12 and 15.99491 and the bond length r_e = 112.8323 pm.
32. The line measured in the laboratory lies at 115.2712 GHz, a wavelength of 2.6008 mm.

**Share of words before the main result.** The energies *l*(*l* + 1)*ħ*²/2*I* are stated in the lead's
third sentence (about 60 words in, 2%). Their numbered display, Eq. 16.2, comes after 794 of the
2,828 words (28%), after the coordinates and the operator *L̂*².

## Style checks (prose_stats and the common list)

Median sentence 19 words; 1 short paragraph opener ("One eigenvalue can be checked directly with
Eq. 16.1."); colons 1.4 per 1,000 words, never two colon sentences in a row; no paragraph over six
sentences (the In practice paragraph counts 11 only because the initials R. W., K. B., A. A. split it);
the two remaining "short pairs" are the same initials. "hence" once in the section (once more was
changed to "thus" in a solution), "Notice" once, "accordingly" twice, "very" and "really" never.
No sentence over 40 words except where the tool glues a sentence to a display. No number of 10,000
or more. The section does not end by summarizing itself (it ends in the In practice box).

## Registry check (work/ch15/flags_registry.json) and how each finding is handled

All in the docstring of `compute/ch16/ch16_03.py`:
- **N1** (1970 CO record): the box says only that Wilson, Jefferts and Penzias "reported carbon
  monoxide in the Orion Nebula from this line", July 1970, never "first". The year and the month are
  read from the history entry (the month asserted in its source string); the line frequency and
  wavelength are not taken from the history statement but computed from `rotational_lines_cdms`. I
  left out "and eight other galactic sources", which only the checker's reading supports. The sandbox
  registry still has the old locator ("title and bibliographic record only"); the editor's fix is
  pending.
- **N5**: the wavelength is computed, c/ν = 2.600758 mm, printed 2.6008 mm (asserted in the script).
- **N6**: H₂ is not used; the one stored string with a trailing zero that matters, the J = 1–0
  frequency, is read from its `printed` field.
- **N4**: no effect on numbers. N2, N3, N7, N8 concern other sections.
- The registry derive (*B* from *r*<sub>e</sub> reproduces *B*<sub>e</sub> for HCl and CO) is an assert in the
  script; *B̃* is never printed. Only the J = 1–0 line of CO is used.

## Registry values added

None. Everything comes from the Chapter 15–16 registry entries (constants h, c, k_B, N_A, m_u, m_e,
e; nuclides H-1, H-2, C-12, O-16, Cl-35, Cl-37 with the chlorine isotopic compositions; HCl and CO
`diatomic_constants_X_huber_herzberg`; CO `rotational_lines_cdms`; `history.co-interstellar-1970`).
Chosen (not data) values, marked as illustrations in the text: the radii 100 pm (energy scale) and
350 pm (P16.3), *J* = 10 for the 2/*J* example, and 298 K (the packet's temperature rule).

## Numbers that a checker may question

- **Misconception**: the HCl steps print 2.63, 5.25 and 7.88 meV, each rounded from the unrounded
  value; doubling the printed 2.63 gives 5.26. The text says "in the ratio 1 : 2 : 3", which is exact.
  I kept the correctly rounded values rather than values derived from a rounded first step.
- **Worked example chain**: to keep every printed result reproducible from the printed inputs, the
  relative atomic masses print to 7 figures, *μ* to 6, *r*<sub>e</sub> with all stored digits (127.4552 pm),
  *I* to 4; the script asserts each step against the unrounded calculation. P16.4 prints *I* of CO to
  6 figures for the same reason (its ladder is built from ħ²/2*I* = 0.23945 meV).
- DCl's reduced mass is 1.90441 *m*<sub>u</sub> (the packet's rough check had a slightly different value; the
  step, 327 GHz, agrees).
- The packet's split put "about 0.46 percent high": printed as 0.46%, from (115.8 − 115.2712)/115.2712
  with the printed values, equal to the unrounded 0.456%.

## Notation used (not in spec/notation.md; for work/ch16/notation_proposals_ch16.md)

- *r*, *θ*, *φ* spherical polar coordinates (θ polar from +z, 0 to π; φ azimuth, 0 to 2π), written
  `\varphi` in LaTeX, the same glyph as the fugacity coefficient of Section 5.4. **16.1 must use the
  same glyph for its ring angle**; please check when the chapter is merged.
- *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*) (`Y_l^{m_l}`), and *Y*<sub>*J*</sub><sup>*m*<sub>*J*</sub></sup> for the rotor.
- *I* moment of inertia; *r*<sub>e</sub> equilibrium bond length; *J*, *m*<sub>*J*</sub>, *E*<sub>*J*</sub>.
- *m*<sub>1</sub>, *m*<sub>2</sub>, *r*<sub>1</sub>, *r*<sub>2</sub>: masses of the two atoms and their distances from the center of mass
  (derivation of Eq. 16.4 only); *m*<sub>H</sub>, *m*<sub>Cl</sub> in P16.5.
- *m*<sub>u</sub>, the atomic mass constant (registry `constants.m_u`), used to write reduced masses as
  0.979593 *m*<sub>u</sub>; *m*<sub>e</sub> electron mass (listed).
- *L̂*², *L̂*<sub>*z*</sub>, *Ĥ* (16.2's forms). The volume element is written out, without a symbol (dτ would
  collide with the proposed *τ* of 2.3, and d*V* with a potential energy).

## Deviations from the packet, and other decisions

- **One more numbered equation**: *L̂*² in the two angles (`eq-ch16-rot-l2`, Eq. 16.1 in the sandbox),
  because the *l* = 1 check in the text and Challenge C16.1 refer to it. It is written as two terms
  on two aligned lines, with no bracket spanning the lines (a spanning bracket left LaTeXML's math
  parser unable to parse the display). The packet's four
  numbered equations are all there (`-sphere`, `-ylm`, `-inertia`, `-rotor`).
- *L̂*² is stated without derivation, with a clause on where it comes from (16.2's components and the
  chain rule).
- The integer conditions on *l* and *m*<sub>*l*</sub> are stated (single-valued around z; finite at the poles),
  not derived.
- Statements about parallel sections that I rely on: 16.1 gives *E* = *L*²/2*I*, *I* = *mr*², the ring
  function e<sup>i*m*<sub>*l*</sub>*φ*</sup>/(2π)<sup>1/2</sup> and no zero-point energy on the ring; 16.2 gives *L*² = *l*(*l* + 1)*ħ*²,
  *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*, the component operators and the cones of the vector model; 15.1 gives the
  node and the correspondence principle (terms); 15.3 gives the reduced mass, the equally spaced
  oscillator levels and the same curve for H₂ and D₂; 14.2 normalization and acceptable
  wavefunctions; 13.2 the photon. "Its second term is *L̂*<sub>*z*</sub>²/sin²*θ*, the operator of the ring"
  assumes 16.1 or 16.2 writes *L̂*<sub>*z*</sub> = −i*ħ* ∂/∂*φ*; P16.6 states it in full anyway.
- **Forward pointers**: one, to Section 17.2 (`sec-ch17-orbitals`) for p<sub>*x*</sub> and p<sub>*y*</sub> as
  combinations of *Y*<sub>1</sub><sup>±1</sup>, as the packet allows. None to Chapter 22. "Orbitals combine"
  (the sign of the lobes) is said without a pointer.
- Claims without a registry number, worded qualitatively: "a line received from gas clouds across the
  Galaxy" (CDMS: detected in the interstellar medium; the 1970 record), and "cold gas between the
  stars emits hardly any visible light" (hedged as "one of the few ways"). The clause on why the rigid
  rotor misses (the longer average bond in *v* = 0) is hedged ("The likely reason") and follows the
  registry check (*B*<sub>0</sub> = *B*<sub>e</sub> − *α*<sub>e</sub>/2); centrifugal distortion is left out.
- No historical image (none free, as the packet says). Figure 16.1 is a TikZ schematic and needs a
  human editor's review (spec §4); I rendered it and fixed label overlaps over four rounds.
- **Interactive (not built)**: a rotatable three-dimensional view of |*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>|² with selectors for
  *l* (0–3) and *m*<sub>*l*</sub>, placed after Figure 16.2; Figure 16.2 is its static equivalent.
- Long description of Figure 16.2 writes *m*<sub>*l*</sub> as "ml" after saying "m sub l (written ml below)",
  because the body fonts have no subscript-l glyph.

## Builds and checks (final state)

- `build_figures.ps1`: compute script runs (all asserts pass); `ch16_03_coords` PDF + SVG (19 text
  elements); `ch16_03_harmonics` PDF, SVG, CSV. Both figures rendered and inspected.
- `build_print.ps1`: no undefined references;
  `PASS ...\sandboxes\s163\book_print.pdf ua2`. The three overfull boxes in the log are in the
  Chapter 19 and 20 opener stubs, not in this section. Section on pp. 6–9 of the short book,
  practice pp. 9–10, solutions pp. 15–16.
- `tools/column_gaps.py --pages 12-16` and `--pages 21-22`: 0 columns with a gap over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems" (earlier runs showed LaTeXML
  math-parser warnings for brackets split across aligned lines; those displays were rewritten).
- **axe**: the browser pane had no free tab (tab cap reached by other agents, retried after a wait),
  so I ran `tools/axe/audit_all.js` unchanged, with the FILTER of the brief, in headless Chrome
  through the DevTools protocol (scratch script `s163_axe_cdp.js`, own profile, removed afterward):
  19 pages, 76 runs, **0 violations**. 320 px reflow: only `Chx1.html` (front matter, the known
  copyright-page overflow) is wider. My section page and the solutions page overflowed at first
  (the harmonics display, the HCl fraction, long inline products); the displays were split and
  the inline products broken at × until neither page is wider than 320 px.
- MathML: `Y_l^{m_l}` is `msubsup` with an `msub` superscript; sin θ dθ dφ, J(J + 1) and ħ²/2I are
  ordinary MathML; GHz, meV, pm and ° come from siunitx.
- `axe.min.js` removed from `html/`.
