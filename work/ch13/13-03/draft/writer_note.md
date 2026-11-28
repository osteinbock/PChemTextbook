# Writer note: Section 13.3 Discrete energies in atoms and solids

Writer agent (claude-opus-5-5), 2026-11-14, prompt writer_common_v4 + packet `work/ch13/13-03/packet.md`.
Sandbox `sandboxes/s133`. Files: `src/ch13_03.tex`, `src/ch13_03_practice.tex`,
`src/ch13_03_solutions.tex`, `compute/ch13/ch13_03.py` (writes `compute/out/ch13_03.tex`,
`figures/ch13_03_levels.{pdf,svg,csv}`, `figures/ch13_03_solids.{pdf,svg,csv}`),
`figures/thirdparty/fraunhofer_solar_spectrum_1817.jpg`, one new entry in `registry/images.json`.

## Storyline (written before drafting)

- **Question:** Light comes in packets (13.2); what shows that matter itself, atoms and solids, holds
  energy only in fixed amounts?
- **Answer:** Atoms emit and absorb only sharp wavelengths, and hydrogen's line wavenumbers are
  differences of two terms, so each line is a jump between two fixed energy levels, hν = ΔE. Solids
  hold less heat than the classical 3R because their vibrations take energy only in steps hν, which
  thermal motion rarely supplies when hν ≫ k_BT (Einstein); a spread of slower vibrations gives the
  Debye T³ law of 4.4 at the lowest temperatures.
- **Steps (one subsection each):**
  1. Light at only certain wavelengths: sodium's two yellow lines in a flame and dark in sunlight;
     emission and absorption spectra; A look back on Fraunhofer and on Kirchhoff and Bunsen.
  2. Hydrogen's lines follow one formula: seven measured lines, Balmer's form fitted with one
     constant (Table), rewritten as a difference of two terms (Math note 1); the one forward pointer
     (to 17.1).
  3. Each line is a jump between two levels: sharp lines mean fixed energies, hν = ΔE; the terms are
     levels (figure); absorption is the same jump upward; sodium's doublet as two upper levels.
  4. Solids that hold less heat than they should: equipartition gives 3R (Dulong–Petit); graphite,
     copper and lead (data); the misconception.
  5. Vibrations that take energy in steps: Einstein's model with Planck's mean energy, its two limits
     (Math note 2), the fitted Einstein temperatures (figure), the Worked example; the Debye link.
- **Entry:** a striking number (seven hydrogen lines fit a one-constant formula to within a few
  picometers), turned at once into the claim that two kinds of evidence, sharp lines and cold solids,
  show fixed energies. Followed the packet's storyline without change.

## First sentences of the paragraphs, in order

1. Seven lines in the light of glowing hydrogen gas … fall on a formula with a single adjustable constant.
2. A flame colored yellow by a pinch of table salt shows the simplest case.
3. The same two wavelengths also appear the other way around.
4. (A look back) In 1814 and 1815 Joseph von Fraunhofer … reported … that the spectrum of sunlight is crossed by dark lines …
5. (A look back) The explanation came in 1860 from Gustav Kirchhoff and Robert Bunsen.
6. Atoms in the cooler gas of the Sun's atmosphere absorb, at the same sharp wavelengths, the light that the same atoms emit in a flame.
7. Hydrogen, the simplest atom, gives a line spectrum whose regularity is visible at a glance.
8. A formula of the form [Eq. 13.1] describes this crowding …
9. A formula with one constant that matches every line of the table this closely is no coincidence, and its form also explains the crowding.
10. The formula shows its meaning best when it is turned upside down.
11. (Math note) An expression 1/n1² − 1/n2² … is a difference of two terms …
12. A difference of two terms is what a difference of two energies looks like, and this is the key to the lines.
13. Multiplied by hc, the formula of Eq. 13.2 turns each line of hydrogen into an energy difference …
14. In electronvolts, the jump from level 3 … releases a photon of 1.89 eV.
15. Steps of this size are large on the scale of thermal energy.
16. The picture of levels also predicts lines that the series does not contain.
17. Absorption runs the same jump upward, from the lower level to the upper one.
18. Sodium shows the same arithmetic with two upper levels instead of a ladder.
19. Solids give the second piece of evidence, through a number that classical physics predicts without any adjustable constant.
20. Figure 13.3 sets three elements against this rule …
21. Classical physics has no room for such differences, because equipartition gives every vibrating atom the same share …
22. (Misconception) A common reading of the classical rule is that every solid at room temperature holds 3R per mole of atoms …
23. Lead and copper also rise somewhat above 3R at the higher temperatures of the figure.
24. In 1907 Albert Einstein applied Planck's quantum theory to the vibrations of atoms in a solid …
25. Planck's mean energy of such an oscillator … is ⟨E⟩ = …
26. At high temperature, T ≫ Θ_E, a step hν is small compared with k_BT.
27. (Math note) The factor e^(−hν/k_BT) is a Boltzmann factor …
28. Fitting Θ_E to measured heat capacities tests the model against real solids, one number per solid.
29. With these values the copper curve … stays within 3% of every measured point from 100 K to 300 K.
30. The three solids fall in the order that Section 4.4 gave for their entropies, now with a reason.
31. (Example 13.1) At 298.15 K the measured molar heat capacity of graphite is 8.517 J K⁻¹ mol⁻¹ …
32. The single frequency shows its limits at the lowest temperatures, and graphite shows how the model fails there.
33. The Debye law refines Einstein's picture without changing its central point.

**Share of words before the main result** (hν = ΔE, Eq. 13.3, first displayed in step 3): 35%
(1,239 of 3,492 words by the `prose_stats` counting). The Balmer fit (step 2), the other half of the
atomic evidence, appears at about 20%.

## Length

`prose_stats`: 3,624 words of running text (figure captions, alt text, long descriptions and the
table excluded), median sentence 18 words, 2 colons (0.6 per 1,000), no real short paragraph opener
(the two it lists are table rows). With the four captions and the table note, about 3,900 words,
just below the 4,000 target and inside 3,200–4,800. The scope is covered; I stopped rather than pad.
The packet's split had 450 words on the A look back; the box is shorter (about 200), because the two
history entries hold only that much sourced fact.

## Decisions and things I was unsure about

- **Worked example: graphite at 298.15 K** (`ex-ch13-dis-graphite`), not copper at 100 K. A
  non-circular copper example did not work: the copper fit leaving out the 100 K row gives 198 K and
  overshoots the 100 K point by 14%, because only three rows remain and the 300 K rows sit near 3R.
  Graphite's fit uses ten rows; the 298.15 K row is one of them, and leaving it out moves Θ_E by only
  10 K (1176 against 1166 K), so it does not dominate. The example says so openly ("shows how well one
  Θ_E serves the whole range rather than testing a new point"). It pays off the misconception box
  (graphite holds a third of 3R). Your turn: copper at 100 K. The packet's suggested Your turn
  (graphite at 1000 K) is not used.
- **Fit rule (one rule for both solids):** least squares on C_p,m/3R over every JANAF row up to
  1000 K with C_p,m < 3R: copper 100, 200, 298.15, 300 K (4 rows) → 229.9 K; graphite 100–1000 K
  (10 rows) → 1165.8 K. Printed to the nearest 10 K (230 K, 1170 K): a leave-one-out test moves the
  graphite value between 1145 and 1190 K. All later numbers are computed from the printed 230 and
  1170 K. Rows above 3R are left out because the model cannot exceed 3R.
- **Max residual 5 pm, not 4 pm.** The registry check gives residuals ≤ 0.04 Å with the unrounded
  λ∞ = 3646.004 Å; with the printed λ∞ = 364.600 nm the Hα residual is 5 pm, and the table is
  computed from the printed constant so that it reproduces. The text says "within 5 pm" and "less
  than one part in 100,000".
- **Air and vacuum (flag N1).** Sodium photon energies come from the vacuum ASD level wavenumbers
  (2.1044 and 2.1023 eV, splitting 17.196 cm⁻¹ = 0.002132 eV), never from air wavelengths. Hydrogen
  energies (1.89 eV for Hα, 3.40 eV for the limit) are given to three figures, where air and vacuum
  agree; the script asserts this. The fit uses the air wavelengths as stored, and the text says once
  that the fitted constant is an air value. P13.2 practices the air–vacuum difference.
- **N8:** wavelengths printed with NIST's decimals, which I read on the NIST page (2026-11-14):
  6562.8518, 4861.3615 (4 decimals), 4340.462, 3970.072, 3889.049, 3835.384 (3), and **4101.74 (2)**;
  in nm one decimal more. Sodium 5889.950 and 5895.924 Å → 588.9950 and 589.5924 nm.
- **N10, N11:** no action. Einstein's 1907 diamond data were not read or stored; graphite stands in
  for diamond as the packet allows. N2–N7, N9, N12 concern other sections.
- **No Rydberg constant, no Bohr orbits.** The fitted 4/λ∞ = 1.09709 × 10⁵ cm⁻¹ is printed without a
  symbol. Level energies E_n = −hc(4/λ∞)/n² + constant are measured from level 2 in the figure; the
  text says the lines cannot fix the zero.
- **Lowest level not zero.** Planck's mean energy is "measured from its lowest level"; the vibrations
  take steps "above its lowest level"; no statement that motion stops at T = 0.
- **The Ritz-type paragraph** ("The picture of levels also predicts lines that the series does not
  contain") is my addition beyond the packet's list; it motivates C13.3 and does not name Paschen or
  any series (17.1's). The challenge calls the 1875 nm line a prediction.
- **Calcium H and K** are left out (identification not sourced). Fraunhofer's letters C and F are not
  linked to hydrogen (registry labels unsourced).
- **Spelled-out counts** ("seven", "three components") come through `\val` as words
  (`s133-nlines-W`, `s133-nlines-w`, `s133-ncomp-w`), and JANAF row temperatures (100, 200, 400,
  500, 1000, 2000 K) through `s133-T…` keys.
- **⟨E⟩** for Planck's mean energy is not in `spec/notation.md`; I assume 13.2 uses the same form.
  Please check against 13.2.
- **Equipartition** is cited to 13.2 for the half k_BT per quadratic term including potential energy
  (1.2 gives only the kinetic part, Eq. 1.11, cited too).

## Notation used that is not in notation.md (for the chapter batch)

| Proposed | Meaning | Status |
| --- | --- | --- |
| *n*, *n*₁, *n*₂ | whole numbers labeling hydrogen lines and levels (not yet called quantum numbers) | as packet |
| *λ*∞ | series limit of Balmer's formula (air value 364.600 nm) | propose |
| Δ*E*, *E*_upper, *E*_lower, *E*_n | energy difference of two levels; level energies (upright descriptive subscripts) | propose |
| *Θ*_E | Einstein temperature, *hν*/*k*_B (upright E) | propose |
| ⟨*E*⟩ | Planck's mean energy of an oscillator above its lowest level | check with 13.2 |
| *x* | Θ_E/T, inside the Worked example and P13.5 only (said in the text) | local |

## Historical image (Fraunhofer's plate)

Commons file "Fraunhofer solar spectrum with sodium D line, 1817.jpg" (packet decision 2). File page
read 2026-11-14: author Fraunhofer (1787–1826), date 1817, public-domain notice for life + 100 years
or fewer, PD-old-100-expired, Public Domain Mark 1.0; source the 1817 Denkschriften paper (the scan
appears to be from a modern book reproduction, Hufbauer 1991, Fig. 2.6, which adds no copyright to a
2D PD work). Downloaded the original (2,576,054 bytes), looked at it in full (no watermark or stamp;
halftone screen and specks only), cropped to the band with B, C, D, E and the color names (removing
the brightness curve "Fig. 6" above it), grayscale, 1,400 px wide. Recorded in
`SB/registry/images.json` with the crop box. Used with `\figphoto` as Figure 13.1, beside the
A look back box.

## Interactive (none added)

An Einstein curve with a slider for Θ_E over the graphite, copper and lead data would help; its static
equivalent is Figure 13.3 (`fig-ch13-dis-solids`).

## Registry values added

None to `data.json`. One image entry in `registry/images.json`.

## Cross-references outside the section

`sec-ch13-waves`, `sec-ch13-photons` (placeholders; cited by label only, never their equations),
`sec-ch17-hydrogen` (the one forward pointer, label from the SB placeholder `src/ch17_01.tex`),
`sec-ch00-units`, `sec-ch00-estimates`, `eq-ch01-spd-ke`, `sec-ch01-vdw` (bisection),
`sec-ch02-heatcap`, `sec-ch04-thirdlaw`, `eq-ch04-thl-debye`, `sec-ch11-collisions`. 13.2 is cited
for: the photon, equipartition, Planck's mean energy (restated unnumbered) and its two limits. Please
check that 13.2 delivers the equipartition statement including the potential-energy share and the
large-argument limit, as its packet says.

## Builds and checks (final, 2026-11-14)

- Print: no undefined references; `PASS …\sandboxes\s133\book_print.pdf ua2`. The section takes
  printed pages 3–7 (with the chapter's practice items on 7–8). Two overfull boxes in the log come
  from the stub openers of Chapters 19 and 20, not from this section.
- `column_gaps.py --pages 3-8`: 0 columns over 10%.
- HTML: "Conversion complete: No obvious problems". axe (FILTER as given): 19 pages, 76 runs,
  **0 violations**; at 320 px only `Chx1.html` (front matter, known) is wider than the screen. A first
  run found an `empty-table-header` (the table's `$n$` header, now "Level n") and four displays wider
  than 320 px (Eqs. 13.3 and 13.4 and two in the Worked example); all fixed and rerun.
- The photo's long description is in a details element; the Balmer table's numeric cells carry the
  `num` class and right-align; MathML alttext reads Θ_E and λ∞.
- Figures rendered and looked at (levels ladder, solids plot); labels fanned out where the hydrogen
  levels crowd.
- `prose_stats`: 3,624 words, median 18, 2 colons, 1 listed short opener (a table note, not prose).
  "hence" once, no "notice", "very" or "really".

## Unresolved

- The C_p/C_V hedge ("a few percent near room temperature") carries no number; the registry has no
  C_V data for these solids.
- Calcium H and K and Fraunhofer's C and F are not linked to elements, by the registry note.
- Several unused keys remain in `compute/out/ch13_03.tex` (harmless).
