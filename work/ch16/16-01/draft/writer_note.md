# Writer note: Section 16.1 Motion on a ring

Writer agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch16/16-01/packet.md`. Sandbox `sandboxes/s161` (short book, Part III). Files:
`src/ch16_01.tex`, `src/ch16_01_practice.tex`, `src/ch16_01_solutions.tex`,
`compute/ch16/ch16_01.py` (writes `compute/out/ch16_01.tex`, `figures/ch16_01_{waves,levels}.{pdf,svg,csv}`).

## Storyline (written before drafting)

- **Question:** What happens to the angular momentum and the energy of a particle that can move
  only around a circle?
- **Answer:** Its wavefunction must join itself after a full turn, so its angular momentum about
  the axis comes only in whole multiples of ħ, L_z = m_l ħ, and its energy is m_l²ħ²/2I: a lowest
  level at zero, every higher level twofold, one state for each sense of circulation. Six π
  electrons on a ring of benzene's size then absorb near 212 nm, among the bands benzene shows.
- **Entry:** the result itself (16.2 opens with a puzzle, 16.3 with the orbital shapes), followed
  at once by the reason (the wave must join itself) and the test (benzene).
- **Steps, one subsection each:**
  1. *Rotation recalled*: φ in radians (Math note 1), ω, I = mr², L = Iω, E = L²/2I in analogy to
     p²/2m; the Quick example gives the energy scale ħ²/2I for an electron on benzene's ring.
  2. *A wave that must join itself*: the Schrödinger equation on the ring (chain rule from s to φ),
     the cyclic boundary condition (Math note 2), whole wavelengths around the circumference,
     normalized wavefunctions.
  3. *Angular momentum in whole units of ħ*: L̂_z = −iħ d/dφ, L_z = m_l ħ, E = m_l²ħ²/2I, twofold
     degeneracy, the classical limit; Figure 1.
  4. *A ring with no zero-point energy*: the m_l = 0 state, the misconception against the box.
  5. *Two directions, one energy*: running and standing waves with the same energy.
  6. *Benzene as a ring of electrons*: the Worked example, Figure 2, the measured bands (table),
     what the model leaves out, the ring current in words.

## Paragraph first sentences, in order

1. An electron that can move only around a ring carries angular momentum about the ring's axis only in whole multiples of ħ.
2. The simplest rotating object is a point mass m held on a circle of radius r, like a bead that slides without friction on a circular wire.
3. (Math note) An angle in radians is the arc length divided by the radius, φ = s/r, so a full turn … is 2π rad.
4. When the angle changes at the rate ω = dφ/dt, the angular velocity, the particle covers the arc r dφ in the time dt.
5. Rotation also has a momentum of its own, and it is the quantity that quantum mechanics will restrict.
6. Several point masses that turn together about one axis add their moments of inertia, because each contributes its own mr²ω to the angular momentum.
7. The kinetic energy of the particle follows from its speed, E = … = L²/2I.
8. The quantum rule of the opening sentence changes this picture, and the classical energy already tells us by how much.
9. (Quick example) An electron on a ring of radius 139.7 pm, the size of the benzene ring, has I = m_e r² = …
10. Thermal motion at room temperature therefore cannot supply even one unit of this energy, and the rotation of an electron around a molecular ring is quantum through and through.
11. We assume that forces we need not describe hold the particle at the radius r, so that it can move only along the circle.
12. The free particle's solutions are complex exponentials of position (Section 14.1).
13. The ring, however, is not an endless line, because the angles φ and φ + 2π name the same point.
14. (Math note) A function that returns to its value after each full turn, as cos φ and sin φ do, is periodic with the period 2π.
15. The cyclic boundary condition also has a plain picture in terms of wavelengths.
16. The constant A in front of the exponential follows from normalization (Section 14.2).
17. The whole-wavelength picture already suggests what the quantum number m_l means physically.
18. Acting on a ring state, the operator brings down i m_l, … so L̂_z ψ = m_l ħ ψ.
19. A state with a sharp angular momentum pays for it with a completely uncertain angle.
20. The energies follow from Eq. 16.1 with L = L_z = m_l ħ, … the same energies that the Schrödinger equation gave, now restricted to whole numbers.
21. The energy depends on m_l², so the states +m_l and −m_l have the same energy.
22. A ring is closely related to the particle in a box of Section 15.1.
23. The size of the energy unit decides whether the steps matter.
24. The lowest state of the ring, with m_l = 0, differs from the lowest state of every box.
25. (Misconception) It is tempting to think that every confined particle keeps a zero-point energy, as the particle in a box of Section 15.1 does.
26. The states e^{+i m_l φ} and e^{−i m_l φ} describe the two senses of circulation.
27. Because the two states share one energy, any combination of them also solves Eq. 16.2 with that energy.
28. A standing wave has the energy of its level, but it has no sharp angular momentum.
29. Neither pair of states is more correct than the other, because both describe the same twofold level.
30. Benzene's six carbon atoms form a regular hexagon, and each contributes one π electron to a cloud that general chemistry pictures as spread around the whole ring.
31. (Example) Treat the six π electrons of benzene as independent electrons on a ring of radius 139.7 pm …
32. The levels and the transition of Figure 16.2 can now be set against benzene's measured ultraviolet spectrum, which has three bands (Table 16.1).
33. Two further checks show how far the comparison can be trusted.
34. The model gives one transition where the molecule shows three, and the reason lies in what the model leaves out.
35. The two senses of circulation of the ring states have a further, magnetic consequence.

**Share of words before the main result.** The main result, L_z = m_l ħ (Eq. 16.6, `eq-ch16-rin-lz`),
first appears as a display after 1,554 of 3,420 words (45%). The lead states it in its first
sentence, so the reader knows the destination from the start; the energies follow two paragraphs
after the display.

## Length

`tools/prose_stats.py` (final): **3,420 words** (displays excluded), 168 sentences, median 20
words, 8 sentences under 10 words, 0 short paragraph openers, 1 colon (0.3 per 1,000), no short
pairs. Target
5 × 800 = 4,000 (3,200–4,800): **below the target, inside the range.** Why: the outline's scope is
covered, every step of the storyline has its subsection, and the packet's split assigned 750 words
to the classical recall, for which the registry holds no data (the packet asks to keep it in
symbols); I added what the recall needs (several masses and the moment of inertia, torque in words,
conservation) and stopped there. The other places where words could go (more on the ring current,
the 4n + 2 rule, the real orbitals) belong to Chapter 24, Section 20.2 and Sections 16.3/17.2. The
print section fills about four pages (book pages 6–9 of the short book, the last half page shared
with the chapter end).

## Registry

- No registry value added. Keys used: `constants.h, c, e, m_e, m_p, k_B`;
  `species.C6H6.bond_length_CC_cccbdb`, `uv_bands_gas_james`, `uv_absorption_cyclohexane_photochemcad`
  (wavelength only; ε is not printed).
- **Registry numbers check (`work/ch15/flags_registry.json`), N1–N8:** none touches these keys.
  N1 and N5 (CO), N2, N3, N7, N8 (enzyme, corral, STM) and N4, N6 (nuclide note, trailing zeros of
  H2 and D2) are not used here. The proton mass enters only C16.2, through `constants.m_p`
  (CODATA), not the `nuclides` group of N4. Nothing to handle in the script beyond stating this in
  its docstring.
- The two benzene entries are kept apart as the packet asks: separate sentences, and a "Sample"
  column (gas, solution) plus a table note naming cyclohexane and saying they come from different
  measurements. The weaker gas band is described by its first peak ("begins near 204 nm, where its
  first peak lies"; the table note says "the weaker band at its first peak"), never as a maximum. The weakest band's 4.87 eV is computed from
  254.8 nm and the table note says so.
- Printed results follow from printed inputs: the script asserts for every chain (I, ħ²/2I in J and
  eV, ΔE, λ, the practice values) that the rounded and the exact chain agree. To make that hold,
  ħ is printed to five figures (1.0546 × 10⁻³⁴ J s) in the Quick example, and ΔE and λ to three
  (5.86 eV, 212 nm); the level energies in Figure 2 and its long description are to three figures
  (1.95, 7.81, 17.6 eV).

## Departures from the packet, and things I was unsure about

1. **Challenge 2.** The packet proposed "derive L̂_z = −iħ d/dφ from −iħ d/ds" as a challenge. The
   text already does exactly this step (the packet's "Delivering" asks for it, for 16.2), so the
   challenge would repeat it. I replaced it with C16.2: a particle of the proton's mass on benzene's
   ring against k_BT (9 states below k_BT against 1 for the electron), which gives the classical
   limit a number. The chain-rule practice remains in the text and in P16.2.
2. **Extra numbered equations.** Besides the four the packet names, I numbered the ring
   Schrödinger equation (`eq-ch16-rin-se`), the cyclic boundary condition (`eq-ch16-rin-cyclic`)
   and the operator (`eq-ch16-rin-lzop`), because the text and the challenges refer to them; 16.2
   may want to cite `eq-ch16-rin-lzop` by section only, as the packet says.
3. **Why three bands.** I say, hedged as the accepted explanation, that the four HOMO → LUMO
   promotions change L_z by one unit (+1 → +2, −1 → −2) or three units (+1 → −2, −1 → +2), that
   repulsion separates them, and that the one-unit pair gives the strong band while the three-unit
   pair splits into the weaker and the weakest. This is the standard perimeter-model assignment
   (¹E1u from ΔM = ±1; ¹B1u, ¹B2u from ΔM = ±3), consistent with the registry note, but the
   registry has no source for the assignment itself. The science checker should confirm it; if it
   is judged too much, the paragraph shrinks to the registry note's sentence. No symmetry labels
   are printed and nothing is said about selection rules.
4. **"very weak" → "weakest".** The packet's wording "very weak" collides with the style list
   ("very"); the text and table say "weakest band".
5. **Ring current.** In words, hedged ("in the ring model their circulations no longer cancel";
   "the accepted explanation of several unusual magnetic properties of benzene"), no number, no
   pointer to Chapter 24.
6. **Figure 1 colors.** Each panel has one curve, so all four use garnet (solid) with the ring as a
   slate dotted reference line and navy dots at the nodes; a four-color scheme would encode
   nothing. Labels inside the rings ("m_l = 2", "4 nodes"). One message, shown four times. Figure 2
   is a matplotlib schematic computed from the model (dots, not spin arrows; the arrow in steel
   blue with its label in the same color).
7. **Time dependence.** "Combined with its time dependence (Section 14.1), each is a running wave
   whose crests move around the ring" assumes 14.1 introduces the factor e^{−iEt/ħ}; if it does not,
   the clause should cite the section that does.
8. **Uncertainty.** "A free particle with a sharp momentum spreads over the whole line
   (Section 14.4)" assumes 14.4 says this; it is the standard illustration. No angle–angular
   momentum inequality is written (it is delicate for a periodic variable).
9. **"colorless liquid".** The example ends "in keeping with benzene being a colorless liquid":
   a general-chemistry fact, no number.
10. **Forward pointer:** one, "Section 16.2 lets the axis point anywhere in space", as the packet
    suggests.
11. **Chosen values (said to be chosen in the text):** the 200 pm ring with 10 π electrons (P16.1),
    the 5% wider ring (P16.5), I = 3.0 × 10⁻⁴⁶ kg m² and L = 6.0 × 10⁻³⁴ J s (P16.7), 30° (P16.4).

## Notation used (for `work/ch16/notation_proposals_ch16.md`)

φ angle around the ring (rad, `\varphi`, as Part I's fugacity coefficient); ω angular velocity
dφ/dt (said once to be the same kind of quantity as 13.1's angular frequency); I moment of inertia,
I = mr²; L angular momentum (signed number for motion in a plane), L_z its component along the
ring's axis, L̂_z its operator; r ring radius; s arc length (only in the change of variable);
m a mass, m_e the electron mass, m_p the proton mass (C16.2); m_l the quantum number, always with
its subscript, also in exponents; λ wavelength of the wave on the ring; E energy. No *g*, no *v*,
no *k*, no box length *L* (the box length is written 2πr).

## Interactive (not built)

A ring on which the real part of e^{i m_l φ} turns in time, with a slider for m_l (0–4) and a
switch between a running wave (the ripple rotates, the density stays uniform) and a standing wave
(the ripple pulses in place, the nodes stay fixed). Static equivalent: Figure 16.1.

## Builds and checks

- `build_figures.ps1`, then `build_print.ps1`: no undefined references; the only overfull boxes are
  in the Chapter 19 and 20 opener stubs (not mine). veraPDF:
  `PASS ...\sandboxes\s161\book_print.pdf ua2`.
- `tools/column_gaps.py --pages 12-16`: 0 columns with a gap over 10 percent.
- Figures rendered and inspected (both PDFs and the print pages 12–16); no overlaps.
- `prose_stats.py` (final): 3,420 words, median 20, 8 short sentences, colons 0.3 per 1,000, no
  short openers. "hence" once, "accordingly" once, "Notice that" once, no "very", "really",
  "simply". No sentence opens with a cross-reference.
- HTML (`build_html.ps1`): "Conversion complete: No obvious problems". MathML reads
  e^{i m_l φ} as msup(e, i ⁢ m_l ⁢ φ), L̂_z, −iħ d/dφ and ħ²/2I sensibly. The bands table has a
  marked header row and right-aligned numeric cells.
- axe, first run (FILTER as given, 19 pages, 76 runs): 2 `empty-table-header` nodes on Ch16.S1
  (headers made only of math, λ/nm and E/eV; fixed by writing "Wavelength, λ/nm" and
  "Energy, E/eV" as other tables do) and 320 px overflow on Ch16.S1 (the Quick example's inline
  chain) and Chx4.Sx1 (my P16.7 solution); both fixed by splitting the inline math at relation and
  division signs. Chx1 (the authors page) also overflows: the known front-matter issue, not mine.
- Fixes after the first audit: the bands table now has short headers with text units
  ("λ/nm", "E/eV", text outside math) and short row labels (strong, weaker, weakest, ring model;
  gas, solution, computed), with "maxima / first peak / cyclohexane" moved into the table note;
  Eqs. 16.4, 16.6, 16.7 lost their "m_l = 0, ±1, ±2, …" tails (stated in the text after Eq. 16.4),
  because they overflowed at 320 px.
- **Final:** print PDF/UA-2 PASS ...\sandboxes\s161\book_print.pdf ua2; column gaps 0;
  HTML "Conversion complete: No obvious problems"; axe (FILTER as given, 19 pages, 76 runs):
  **0 violations**; at 320 px only Chx1.html (front-matter authors page, known, not mine) is wider
  than the screen. axe.min.js removed again; my browser tab closed.