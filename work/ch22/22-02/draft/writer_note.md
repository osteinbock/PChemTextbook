# Writer note: Section 22.2 Rotational spectra

Writer agent, 2026-11-15. Sandbox `sandboxes/s222`. Files: `src/ch22_02.tex`, `src/ch22_02_practice.tex`,
`src/ch22_02_solutions.tex`, `compute/ch22/ch22_02.py` (writes `compute/out/ch22_02.tex` and
`figures/ch22_02_co.{pdf,svg,csv}`), registry additions in `registry/data.json`.

## Storyline (written before drafting)

- **Question:** How can the lines that a radio telescope or a microwave spectrometer records give the length of a
  bond, even for a molecule that exists only between the stars?
- **Answer:** A polar molecule takes up one unit of rotation per photon, so its lines lie at 2B̃(J + 1), evenly spaced
  by 2B̃; B̃ gives the moment of inertia and hence the bond length r0; the lines close up slightly at high J because
  the turning molecule stretches, and their strengths follow the populations of the levels, which peak well above
  J = 0 (near J = 7 for CO at 298 K), while the strongest measured line lies higher still (J = 13 ← 12).
- **Steps** (one subsection each):
  1. Rotational levels in wavenumbers (B̃, F̃(J), B̃0 against B̃e).
  2. Three kinds of rotor (Math note on moments of inertia; linear, symmetric, spherical; asymmetric in a clause).
  3. Only polar molecules, one step at a time (permanent dipole; ΔJ = ±1 from the photon and parity; lines at
     2B̃(J + 1); emission seen by radio telescopes).
  4. From line spacing to bond length (Worked example on CO; Table 1; isotopic substitution for polyatomics).
  5. Lines that close up and lines that fade (distortion; populations and J_max; Figure 1; misconception; In
     practice).
- **Entry:** a historical episode read backward. 16.3 went from r_e to the line; here we go from the lines to the
  bond. Two sentences recall 16.3 (cited, no retelling, no date); the lead then states the result (r0 of CO, the
  population peak) on the first printed page.

## Length

2,941 words by `prose_stats.py` (target 3,200; range 2,560–3,840), 8% below the target. The scope of the outline row
is covered: the remaining 250 words would have gone into either the symmetric-rotor energy formula and its K
structure (kept to one display, as the packet asks) or more on intensities, which 22.1 owns. I stopped rather than
pad. Print: the section runs from the middle of page 4 to the top of page 7 of the short book (about 3.4 pages
with the figure and table, the chapter opener above it).

Prose stats: median sentence 21 words, 4.8 short sentences per 1,000, 2 short paragraph openers (one is the Quick
example's first line, the other the table row the tool reads as a paragraph), colons 0.7 per 1,000, "hence" once,
"note that" once, no "notice", "very", "really". Share of words before the main result: the r0 of CO and the
population peak are stated in the lead (156 of 2,779 counted words, 6%); the line formula 2B̃(J + 1) appears at
word 1,262 (45%).

## First sentences of the paragraphs, in order

1. The rigid rotor of Section 16.3 started from a known bond length, predicted the first rotational line of carbon
   monoxide, and found it close to the line that radio astronomers had received from the Orion Nebula.
2. A polar molecule absorbs microwaves and far-infrared light in a comb of nearly evenly spaced lines.
3. Spectroscopists quote the energies of molecular levels as wavenumbers, … because a wavenumber is what a
   spectrometer reads and because it is proportional to the energy.
4. The rotational constant is the moment of inertia in disguise, so a light molecule has a large B̃ and a widely
   spaced ladder.
5. A measured rotational constant belongs to a molecule that vibrates while it turns.
6. A diatomic molecule has the same moment of inertia about every axis through its center of mass that is
   perpendicular to the bond.
7. (Math note) The moment of inertia of a molecule about an axis through its center of mass is I = Σ m_i r_i².
8. According to these three moments, molecules fall into three kinds, each with its own pattern of levels.
9. In a spherical rotor, such as CH4 or SF6, all three moments are equal.
10. A molecule takes up energy from light only if the light can exert a force on it that oscillates at the right
    frequency.
11. The specific selection rule, which limits how far J can change in one absorption, is ΔJ = ±1.
12. The lines fall at 2B̃, 4B̃, 6B̃, and so on, evenly spaced by 2B̃.
13. (Quick example) Carbonyl sulfide, OCS, is a linear rotor with B̃ = 0.20286 cm⁻¹.
14. The same lines appear in emission, and that is how radio telescopes see them.
15. Reading a bond length from a spectrum reverses the chain of Section 16.3.
16. (Worked example 22.1, CO's r0 from its first two lines.)
17. The same steps for several diatomic molecules give Table 22.1.
18. A linear molecule with two different bonds, such as OCS, poses a harder problem.
19. The comb of a real molecule is not perfectly even.
20. The heights of the lines tell a different story, about how many molecules can absorb.
21. The most populated level follows from setting the derivative of Eq. 22.5 with respect to J to zero.
22. (Math note) The derivative uses the product rule … and the chain rule, Eq. 0.4.
23. For CO at 298 K, k_BT/2hcB̃ = 53.9, and Eq. 22.6 gives J_max = 6.8.
24. The peak moves with temperature, but only as the square root of T.
25. (Misconception) Some students expect the most populated rotational level to be J = 0.
26. (In practice) By October 2026, astronomers had identified about 350 molecules in interstellar clouds and in the
    shells of gas around stars.

## Decisions and things I was unsure about

- **Population peak against strongest line (registry note, "what a writer will trip on").** The text, the figure and
  the misconception say which is which: the most populated level at 298 K is J = 7 (J_max = 6.8 from Eq. 22.6, and
  the integer maximum of the computed populations, both asserted), the line from it is J = 8 ← 7, and the strongest
  line in the CDMS catalog at 300 K is J = 13 ← 12 (1496.9 GHz). The text explains the gap by the extra frequency
  factors (energy per photon and the excess of absorption over stimulated emission). The script checks that
  populations × ν² × (J+1)/(2J+1) reproduce the catalog's peak (never printed). The packet's "near, not exactly at,
  J_max" was wrong for CO; the text says "well above".
- **Figure 22.1 has two panels** compared directly on one frequency axis: (a) populations of the lower levels at
  298 K, computed from the measured constants; (b) the catalog's relative line strengths at 300 K (the catalog's
  temperature; the caption says so). One message: populations and line strengths peak in different places. Sticks
  at the catalog frequencies (26 of the 30 plotted lines measured, 4 catalog-calculated; CSV marks which).
- **Key idea kept.** "Better than a thousandth of a nanometer" is supported: the line uncertainties (0.0005 MHz)
  fix r0 to about 1e-6 pm, and treating the spacing as exactly 2cB̃ (neglecting distortion) moves r0 by 0.003 pm
  (both computed and asserted < 1 pm in the script). The text adds that the vibration (r0 against r_e, 0.26 pm),
  not the measurement, limits the meaning of a bond length.
- **Worked example** uses the J = 1 ← 0 and 2 ← 1 lines (the spacing), runs from lines to r0 = 113.09 pm, and
  closes the 0.26 pm gap to 16.3's r_e; it does not repeat 16.3's forward calculation. h is printed to six figures
  and m_u to seven, said in the Method. Your turn: 13C16O's J = 1 ← 0 line from the reduced-mass ratio
  (110.19 GHz, predicted, not compared with a measured value since the registry has none).
- **Plain B and D avoided.** Frequency-unit constants are written cB̃ and cD̃ (no new symbol), because the section
  mentions the virial B and notation.md §8 requires the tilde on the rotational constant.
- **Table 22.1:** HF, HCl, HBr (H81Br), HI, CO, N2. B̃0 is measured for CO (CDMS B0) and HI (Huber–Herzberg bracketed
  value = B0, registry note); for HF, HCl, HBr, N2 it is B̃e − α̃e/2 (α not printed; the table note says "computed
  for that level from tabulated constants"). N2's dipole cell says "none". Caption range 0.2 to 1.1 pm.
- **Interpretation hedged:** "most likely because the light hydrogen atom swings farthest in the zero-point
  vibration" for the larger r0 − r_e of the halides.
- **In practice:** "about 350" (CDMS asks for "about"; 349 listed, October 2026). I did not write "since 1970",
  because molecules such as OH and NH3 were found before CO (the count is not a count since 16.3). One more number:
  NaCl's dipole (8.971 D, registry) and the μ² ratio to CO (about 6400). I did not mention N2 or O2 on the list:
  O2 was found through a magnetic-dipole rotational line, which would contradict a simple reading of the gross rule.
- **Microwave oxygen:** "Nitrogen, carbon dioxide, and methane absorb no microwaves through rotation" leaves out O2
  on purpose (its magnetic-dipole microwave absorption).
- **Symmetric rotor:** one display, F̃(J,K) = B̃J(J+1) + (C̃ − B̃)K² for the oblate NH3, and the statement that ΔK = 0
  leaves the lines at 2B̃(J+1). NH3 constants from JPL (9.947, 6.228 cm⁻¹), never the misprinted CCCBDB A = B.
- **Forward pointers:** one, to 22.4 ("How the constant changes in the higher vibrational levels shows up in the
  infrared bands of Section 22.4"). In-section references to P22.2 and C22.3 are not forward pointers to sections.
- **22.1's pointer delivered:** the gross rule (permanent dipole) and ΔJ = ±1 are in "Only polar molecules, one step
  at a time". The ΔJ = 0 exclusion uses 17.3's parity argument (Y_J has parity (−1)^J).
- **Doppler:** one clause says laboratory and astronomical frequencies differ by a small Doppler shift from the
  cloud's motion, citing 22.1 for the effect (22.1 owns Doppler broadening).
- **16.3's challenge on the classical L at 298 K** (J ≈ 7 for CO) is related to J_max = 6.8; not repeated or cited.

## Registry values added (sandbox `registry/data.json`, written with `tools/registry_json.py dump`)

1. `nuclides.C-13.relative_atomic_mass` = 13.00335483507 (printed "13.00335483507(23)"), NIST Atomic Weights and
   Isotopic Compositions v4.1, https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=C&ascii=ascii2&isotype=some,
   block "Mass Number = 13"; read 2026-11-15. Used for the 13CO Your turn.
2. `materials.interstellar_medium.dark_cloud_gas_temperature_bergin2007` = 10 K (one figure, "about 10 K"),
   E. A. Bergin and M. Tafalla, Annu. Rev. Astron. Astrophys. 45, 339 (2007), doi:10.1146/annurev.astro.45.071206.100404,
   read in arXiv:0705.3765: PDF p. 2 "temperatures a few degrees above the 2.7 K cosmic background (T ∼ 10 K)", PDF
   p. 21 "NH3 observations of dense cores typically indicate gas temperatures of about 10 K". Used in P22.2 and C22.3.

The 1000 K of P22.2 (a heated laboratory cell) and the population ratio 0.55 of C22.3 are chosen inputs, said so in
the items.

## Registry check findings (work/ch21/flags_registry.json)

N3 (last catalog line is J = 40–39 at 4564005.6399 MHz): read from the registry and asserted; only J ≤ 30 plotted.
N1, N2, N4–N7 concern 22.3–22.5. The note's NH3 warning and the population/strength warning are handled as above.

## Notation proposals (notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| F̃(J) | rotational term E_J/hc in cm⁻¹ (with distortion, Eq. 22.4) | 22.2 | proposed |
| B̃0, B̃e | rotational constant in the lowest vibrational level, at the bottom of the well (upright subscripts) | 22.2 | proposed |
| r0 | bond length from B̃0 (beside r_e) | 22.2 | proposed |
| N_J | population of rotational level J | 22.2 | proposed |
| J_max | most populated rotational level (continuous estimate) | 22.2 | proposed |
| K | quantum number of rotation about a symmetric rotor's axis | 22.2 | proposed |
| C̃ | rotational constant about the symmetry axis of a symmetric rotor (with B̃ about the perpendicular axes) | 22.2 | proposed |
| cB̃, cD̃ | rotational and distortion constants in frequency units (no new letter; plain B and D avoided) | 22.2 | proposed usage |

## Interactive (not built)

Where one would go: Figure 22.1(a) with a temperature slider (10 K to 1000 K), the stick heights and the J_max marker
moving as T changes; Figure 22.1 is its static equivalent. The outline names it as the interactive candidate.

## Figure and table

- Figure 22.1 `fig-ch22-rot-co` (`figures/ch22_02_co.{pdf,svg,csv}`), one column, two stacked panels, sticks only,
  no line shapes; top axis in cm⁻¹ (computed). Alt text and long description from the script (`s222-fig-alt`,
  `s222-fig-long`). Rendered and looked at; labels moved twice to keep leader lines off the sticks.
- Table 22.1 `tab-ch22-rot-constants`: five columns, quantity-calculus headings, marked header row, table note on how
  r0 and B̃0 were obtained.

## Builds and checks

- `build_figures.ps1`, `build_print.ps1`: PDF/UA-2 PASS in veraPDF (final build 2026-11-15). No undefined
  references or unknown `\val` keys.
- `si_comma_check.py`: 0 hits. The one value with a thousands comma, `s222-p4-jcube` (27,000), stands outside `\SI`.
- `column_gaps.py --pages 4-7`: 0 columns with a gap over 10%. An earlier layout left a one-line tail of the Worked
  example at the top of a column; trimming the Method removed it (the float positions will move once 22.1 is
  written).
- Axe (headless, FILTER of the packet, 19 pages, 76 runs): 0 violations. The 320 px reflow check first flagged
  Ch22.S2 (the line derivation, the distortion display and two inline chains) and the solutions page (six inline
  chains); all were split at relation signs or set as aligned lines.
- MathML: B̃, F̃(J) and D̃ come through as `\tilde` accents (mover with the tilde), so screen readers announce them.

