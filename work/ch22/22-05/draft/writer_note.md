# Writer note, Section 22.5 Normal modes of polyatomic molecules

Writer agent, 2026-11-15. Sandbox `sandboxes/s225`. Prompt: `work/prompts/writer_common_v4.md` plus
`work/prompts/writer_part4_2026-11-15.md`.

## Storyline (written before drafting)

- **Question.** CO2 has no dipole, yet it absorbs infrared light strongly enough to warm the planet. How do
  the vibrations of a polyatomic molecule decide what its infrared and Raman spectra show, and how do
  chemists read a compound from them?
- **Answer.** A molecule of N atoms has 3N − 6 normal modes (3N − 5 if linear). A mode absorbs if it makes
  the dipole oscillate, as CO2's bend and antisymmetric stretch do, and scatters if it changes the
  polarizability; a center of inversion keeps the two lists apart. Light H atoms and stiff double bonds
  give group frequencies that identify a compound. CO2's bend absorbs near the peak of Earth's infrared
  glow, where the escaping radiation then comes from colder air.
- **Entry.** 22.3's puzzle closed in the first paragraph (two of CO2's four vibrations make a dipole as
  they move), then a lead that names the five steps, so the first page shows where the section goes.
- **Steps (one subsection each).**
  1. Counting the ways to move: degrees of freedom, Math note, Eq. count, counts for water, CO2,
     methane and benzene.
  2. The modes of water and carbon dioxide: Figure 1 from Psi4 vectors; water's three bands assigned
     (20.4's numbers); CO2's four modes, g and u; the entry's puzzle closed with the dipole.
  3. What symmetry lets the spectrum show: 21.3's activity rules applied; exclusion rule; water, N2O and
     ethylene's silent twist as the cases the rule does not cover.
  4. Groups that keep their frequency: Table 1, why (reduced mass, stiffness), isotope check, Worked
     example (formic acid), misconception (every atom moves; CO2's two C=O bonds mix).
  5. Greenhouse gases: which gases absorb; Figure 2 (Planck curves per wavenumber, bend near the peak,
     escape from colder air); In practice with NOAA's numbers.

## Files

- `sandboxes/s225/src/ch22_05.tex`, `ch22_05_practice.tex`, `ch22_05_solutions.tex`
- `sandboxes/s225/compute/ch22/ch22_05.py` (every number; 151 values; figures and CSVs)
- `sandboxes/s225/compute/ch22/ch22_05_psi4.py` and `ch22_05_psi4.json` (+ `ch22_05_psi4_H2O.out`,
  `ch22_05_psi4_CO2.out`): Psi4 1.11, B3LYP/cc-pVTZ, optimization + frequencies of H2O and CO2, run
  2026-11-15 with `<tools>/psi4env\python.exe -I compute\ch22\ch22_05_psi4.py`. Only the
  normalized Cartesian displacement vectors are used (to draw Figure 1); the computed wavenumbers are used
  only to match vectors to modes and are never printed. Water's run reproduces 20.4's (1638.9, 3800.9,
  3901.7 cm⁻¹). With the system Python the helper exits at once and keeps the JSON, as 20.4's does.
- Figures: `figures/ch22_05_modes.{pdf,svg,csv}` (single column, water left, CO2 right, one row per kind of
  mode; arrows to scale from the vectors, one scale for all panels; CO2's axial arrows drawn above the
  atoms so neighbors' arrows do not collide), `figures/ch22_05_earth.{pdf,svg,csv}`.

## Registry

- **Added to the sandbox registry:** `species.D2O` (new key, `_name` "heavy water (deuterium oxide)") with
  `vibrational_frequencies_cccbdb`: 2671 (A1), 1178 (A1), 2788 (B2) cm⁻¹, CCCBDB Release 22, Experimental data
  for D2O, https://cccbdb.nist.gov/exp2x.asp?casno=7789200&charge=0, read 2026-11-15. Used only in P22.3
  (O–D estimate against measurement). **Flag for the registry checker:** the page's reference key for mode 3,
  1998Var:121, resolves to a paper on fluorosulfonic acid, apparently a reference error on the page; the
  value itself is the usual gas-phase ν3 of D2O. Please confirm against Shimanouchi. Written with
  `tools/registry_json.py` `dump()`.
- **Registry-check findings handled in the script** (header of `ch22_05.py`):
  - CO2 mode numbers: modes picked by CCCBDB description, printed as ν1 1333 (symmetric stretch), ν2 667
    (bend), ν3 2349 (antisymmetric stretch). 1333 is printed with a hedged two-sentence note (two Raman
    bands, energy shared with the bend's overtone near 2 × 667 = 1334); the term "Fermi resonance" is not used.
  - Acetone rows 19/20 (interchanged descriptions): acetone's C–H stretches are not used; only its C=O (mode 3)
    and C–C stretches (777, 1216).
  - **N2**: the per-wavenumber peak is computed from x = 2.821 (565 cm⁻¹ at 288 K); 10.06 µm is printed only as
    the peak per wavelength, and the text says (citing 13.2) that the two peaks differ because a distribution's
    peak depends on its variable. CO2's bend sits at 96% of the surface's peak, not on a flank.
  - **N4**: Earth's black-body temperature is computed from S and A (255.1 K), used only in P22.5; 254.0 K is
    never printed.
  - **N6**: the AIRS spectral OLR data set needs an Earthdata login (no account created), so Figure 2 is the
    computed model, said in the caption to be "a schematic model, not a measured spectrum of Earth". No band
    shape is drawn: the bend and the antisymmetric stretch are dotted lines.
- **The cold-air temperature** of Figure 2: 217 K (216.65 K) at 11 km, computed from
  `us_standard_atmosphere.T0` and `lapse_rate_0_11km`, with 11 km read from that entry's conditions ("layer 0
  to 11 km"). The script parses it rather than typing it. A tropopause temperature as its own registry entry
  would be cleaner (the 1976 report's Table 4, base of layer 1, 216.650 K) if the registry agent can check the page.
- **In practice years** (2025, 1750) are parsed from the NOAA entries' conditions, not typed. Pre-industrial
  CO2 is the forcing expression's C_o = 278.3 ppm (1750). Forcing: 2.37 W m⁻² (registry 2.372, printed to
  three figures as NOAA's text does), 0.99% of the 240 W m⁻² absorbed sunlight (S(1 − A)/4 = 240.2).
- Room temperature 298 K = round(`standards.T_conventional`), as 15.3 prints it.
- The "fingerprint" edge, 1500 cm⁻¹, is a convention, set once in the script (`FP`) and printed through
  `\val{s225-fp}`; it is not a datum.

## Decisions and deviations from the packet

- **Misconception changed as the packet proposes** (group frequency, not "no dipole, no absorption"), with the
  opener "It is easy to suppose …" (22.3 uses "A common reading of …"). Its coupling example is from the
  registry: CO2's two C=O bonds give 1333 and 2349 cm⁻¹, not two bands near acetone's 1731.
- **Worked example: formic acid** (not methanol or acetone), because it has all three groups (O–H 3570, C–H 2943,
  C=O 1770) and nine bands, six below 1500. Table 1 therefore holds C=O: formaldehyde, acetone; O–H: water
  (its two stretches), methanol; C–H: methane, ethane, ethylene, acetylene (ranges where a molecule has
  several stretches). Formaldehyde appears only as data in Table 1; 21.3's count of its species is not repeated.
  Your turn: HCN's C–H stretch against acetylene's.
- **Figure 1 is single column** (3 rows × 2 columns), not full width: `\figimage` sets the width to
  `\columnwidth`, which stays the column width inside `figure*`, and no section of the book uses `figure*`.
- **"degrees of freedom"** is set with `\opchemterm{degrees of freedom}\index{degrees of freedom!of molecular
  motion}`, because 7.4 already `\term`s the phrase (phase rule); the text says in one sentence that 7.4 uses
  the name for the intensive variables that can be changed independently.
- `\term`s: degrees of freedom (as above), symmetric stretch, antisymmetric stretch, exclusion rule, group
  frequency, greenhouse gas. Not termed: normal mode (21.3), bend.
- No D∞h species are printed; CO2's modes are labeled g/u in words. Water's species A1, A1, B2 cite 21.3.
- N2O appears in words only (no registry value needed): linear N–N–O, no center of inversion, all modes in both
  spectra. Ethylene's twist (1023 cm⁻¹, Au in the registry) is the "neither spectrum" example; its D2h label is
  not printed.
- Heat-capacity clause: hcν̃/k_BT = 3.22 for the bend at 298 K, Boltzmann factor 0.040, citing Figure 2.7 and
  Table 2.2.
- Forward pointers: none. The one pointer inside the section is to its own P22.3.
- Interactives (not in the text): an animation of each normal mode of water and CO2 with the oscillating dipole
  drawn beside the molecule (Figure 1 is its static equivalent); an infrared spectrum of formic acid whose bands
  the student clicks to see the mode.

## Notation (proposals for spec/notation.md §9)

| Proposed | Meaning | Status |
| --- | --- | --- |
| *N* | number of atoms in 3N − 6 (Eq. 22.1, `eq-ch22-nor-count`; 21.3 uses the same) | proposed (collides with populations N_u of 22.1, another section) |
| ν̃₁, ν̃₂, ν̃₃ | normal-mode labels in the spectroscopists' numbering (CO2: ν̃₂ the bend), said in the text to be labels | proposed (as 20.4) |
| *μ* with subscripts OH, OD | reduced masses of the O–H and O–D pairs, upright subscripts | uses notation §5 μ |

The emitted power per wavenumber has no symbol: the axis label says it in words and the text writes the
proportionality ν̃³/(e^{hcν̃/k_BT} − 1) without a symbol.

## Length

prose_stats: 3,115 words (target 3,200; range 2,560–3,840), 161 sentences, median 19 words, 0 short
paragraph openers, 0.6 colons per 1,000 words, 1 "short pair" (a false hit: "U.S." splits the sentence).
"hence" once; "accordingly" once; no "very", "really" or "notice"; no sentence opens with a
cross-reference; no paragraph over six sentences in the running text. The main result (Eq. count) appears
after about 375 words, 12% of the section. Slightly below the target because the
greenhouse part was kept to the spectroscopy, as the packet asks, and the boxes are short.

## First sentences of the paragraphs, in order

1. Carbon dioxide has no dipole moment, like the nitrogen and oxygen molecules that stay silent in the infrared spectrum of Section 22.3.
2. The reasoning that settles carbon dioxide holds for every molecule.
3. To fix where the atoms of a molecule are, we need three coordinates for each atom.
4. (Math note) Any motion of N atoms can be built from 3N independent motions, one for each coordinate.
5. The number of vibrations is therefore [Eq. count]. Each of these vibrations is a normal mode (Section 21.3) …
6. Water's three normal modes appear in the left column of Figure 22.1, drawn to scale from displacements computed with Psi4 …
7. In every mode every atom moves, and the arrows keep the center of mass in place …
8. Carbon dioxide is linear, so Eq. 22.1 gives it 4 modes …
9. Inversion through the carbon atom … sorts these modes into two kinds.
10. The same symmetry settles the puzzle of the opening, because it decides whether a mode can create a dipole.
11. The bend is also the softest motion of carbon dioxide.
12. The rules of Section 21.3 decide by its species whether a mode appears.
13. A center of inversion keeps the two lists apart, because inversion turns x, y and z into −x, −y and −z.
14. The rule says nothing about molecules without a center of inversion.
15. The Raman spectrum of carbon dioxide adds one complication, two bands near the symmetric stretch where one is expected.
16. In the infrared spectra of organic compounds, some bands stay nearly in place from one molecule to the next.
17. Two physical reasons keep a group's band in place, and both come from the oscillator of Section 15.3.
18. The second reason, stiffness, sets the C=O group apart from its neighbors.
19. Replacing hydrogen by deuterium tests the mass argument …
20. (Example 22.1, formic acid; Method; Answer; "A student may ask why the low bands cannot be read in the same way"; Your turn, HCN)
21. The bands that keep their place still move a little, and the shifts carry information.
22. (Misconception) It is easy to suppose that the C=O band of a ketone is the vibration of the C=O bond alone …
23. Nitrogen, oxygen and argon make up nearly all of dry air (Table 1.1), and none of them absorbs infrared light.
24. Earth's surface, at a mean temperature of 288 K, radiates nearly as a blackbody …
25. Near its bend, carbon dioxide absorbs so strongly that the infrared from the surface cannot escape directly.
26. (In practice) In 2025 the mean mole fraction of carbon dioxide in air far from local sources reached 425.62 ppm …

## Builds and checks (final, 2026-11-15)

- `build_figures.ps1`: ch22_05.py runs clean (151 values, asserts on every derived statement: center of mass
  fixed in every Psi4 mode, O moves no farther in the stretches than in the bend, mode counts equal the CCCBDB
  lists, C–H of formic acid and HCN inside the table ranges, long descriptions ≤ 150 words, alt texts ≤ 150
  characters). Both figures rendered and inspected (labels moved twice in Figure 2 to clear the curves).
- `build_print.ps1`: **veraPDF PDF/UA-2 PASS**; no undefined references or overfull boxes from the section;
  `column_gaps.py --pages 4-7`: 0 columns with a gap over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch22.S5.html h1 1, box titles 3, leftovers 0.
- Headless axe (`sandboxes/s225/axe_audit.js`, FILTER as in the packet): 19 pages, 76 runs, **0 violations,
  no overflow at 320 px**. The first audit found Ch22.S5 351 px wide at 320 px, caused by Eq. count written
  with `cases`; the display is now `3N-6` alone (numbered), with "and that of a linear molecule is 3N − 5" in
  the sentence. axe.min.js removed afterward.
- `si_comma_check.py`: 0 hits. prose_stats as above.
- Table 1 in HTML: marked header row, numeric cells right-aligned, three columns (fits 320 px).

## For human review

- Figure 1 is a molecular drawing (atoms, bonds, arrows) made in matplotlib from computed vectors, so it falls
  under the schematic rule (§4 of figures_and_accessibility.md): please check it. The water oxygen's arrows
  are very short (to scale) and print as small ticks; the long description gives their relative lengths.
- The D2O reference oddity above (registry checker).
- Whether the editor-in-chief wants the measured AIRS spectrum (needs an Earthdata account) in place of the
  computed Figure 2 (flag N6).
