# Writer note: Section 12.1 Fluxes driven by gradients in gases

Writer, 2026-11-13. Sandbox `sandboxes/s121`. Files: `src/ch12_01.tex`, `src/ch12_01_practice.tex`,
`src/ch12_01_solutions.tex`, `compute/ch12/ch12_01.py` (writes `compute/out/ch12_01.tex`),
`figures/ch12_01_pressure.{pdf,svg,csv}`, `figures/ch12_01_temp.{pdf,svg,csv}`.

## Length

About 3,030 words by `tools/prose_stats.py` (running text and boxes; displays, captions and the
table not counted), against the target of 3,200 (4 pages × 800; range 2,560–3,840), so 5 percent
below the target and inside the range. The scope of the outline row is covered; I did not pad
further. Median sentence 18 words, no short paragraph openers, 1 colon (0.3 per 1,000 words), no
short pairs, one "hence", no "notice", "very" or "really". In print the section runs from page 174
(opener page) to 177, four pages, with two figures and one full-width table.

## Choices the packet left to me

- **Diameters.** Every kinetic-theory estimate uses Svehla's Lennard-Jones size parameters as
  hard-sphere diameters (N2 0.3798, Ar 0.3542, He 0.2551 nm), with one clause in the Worked example
  that they too come from viscosity data, fitted with a more complete model. Chapter 1's hard-sphere
  diameters are used only in C12.2 (`chl-ch12-flx-circular`), which shows that with them the
  elementary η is 32/(15π) = 0.679 of the measured value for every gas by construction (the script
  asserts this for all five gases). The comparison with measurement is carried by the two
  diameter-free ratios ρD/η and κM/(ηC_V,m); the argon estimates with Svehla's diameter (53, 69 and
  28 percent of the measured D, η, κ) appear only to show that the shortfalls differ in the
  proportions the ratios give (the script asserts f_η/f_D = ρD/η and f_η/f_κ = κM/(ηC_V,m)).
- **Comparison table** (`tab-ch12-flx-compare`, six columns): one source per row family, Kestin et
  al. 1984 for Ar and He, Boushehri et al. 1987 for N2, all at 300 K and 1 atm; D converted to 1 bar
  with D ∝ 1/p and said so in the Worked example and the table note; ρD is pressure-independent, so
  the ratio is computed with both at 1 atm. N2 has no κ in its source: the κ and second-ratio cells
  print "---" and the note says why. Helium's D is labeled as ³He in ⁴He (registry reading) in the
  table note, which also says that the mass difference raises its ρD/η.
- **Figure 2** (`fig-ch12-flx-temp`) plots η/η(300 K) rather than η itself, so that one dotted
  slope-½ line serves all three gases. With absolute η and three slope-½ lines, the reference lines
  interleave with the data curves (at 700 K: Ar curve, He curve, Ar line, N2 curve, He line, N2
  line). Labels with leader lines carry the fitted slopes; absolute values at 300 K are in the long
  description and all values in the CSV. The temperature axis runs to 1500 K (ticks only to 700 K)
  to leave room for the labels inside the frame.
- **Table 12.1 is full width** (`table*`): at six columns it was 59 pt too wide for one column. Its
  source sits early in "Denser, but no more viscous" so that it floats to the top of the page where
  the ratios are discussed; in HTML it therefore appears one subsection before its discussion. The
  two ratio headers read "Ratio ρD/η" and "Ratio κM/(ηC_V,m)" because axe flags header cells that
  contain only math as empty.
- **Figure 1** panel (a) uses the WebBook isotherm densities including the p = 0 row (n/V = 0 there
  is exact); panel (b) starts at the 1 bar value (`viscosity_298K_1bar`, same WebBook source and
  temperature) and uses the isotherm from 5 bar, so no zero-density extrapolation is plotted. The
  density at 1 bar in the text (0.0403 mol/L) is p/RT, said so in the text ("ideal gas law"); it is
  not stored.
- **No schematic** of molecules crossing a plane: the Derivation's words seemed enough, and
  schematics need a human review.
- **No forward pointer** to Section 12.2.
- **History:** none, no image. The misconception box does not say who predicted or confirmed the
  pressure independence of η.
- **Symbols:** Fick's law uses x (as the packet asks); viscosity and conduction use z across the
  flow; the Derivation works in z and says that for diffusion z plays the role of x. For a pure gas
  the κ estimate is written with n/V (amount of substance per volume) rather than [B], so that ρ =
  M n/V reads directly; Fick's law keeps c_B.
- **"1 bar" and "1 atm"** print through `\val{s121-p0}` (= 1), and the atm conversion through
  `\val{s121-atm-bar}` (1.01325, exact).
- **Kinematic viscosity and thermal diffusivity** are named once in words (no symbols, not \term) to
  give the two ratios a physical reading: each compares how fast two things spread. The complete
  theory's values (6/5, 5/2) are not quoted, so no new registry source was needed.
- The packet's "about 30 percent less" for argon prints as 31% (from the stored 298.15 K values);
  helium 6.0 times nitrogen.

## Notation used that is not in notation.md (proposals for the chapter batch, §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *J*<sub>B</sub> | flux of B, amount crossing unit area per unit time, mol m⁻² s⁻¹ | 12.1 | proposed |
| *J*<sub>*q*</sub> | energy transferred as heat per unit area and time, W m⁻² | 12.1 | proposed |
| *x*, *z* | positions along and across a flow (italic) | 12.1 | proposed |
| *v*<sub>*x*</sub> | flow velocity of a gas layer in the *x* direction | 12.1 | proposed |
| *F*/*A* | viscous force per unit area (flux of *x*-momentum), *A* an area | 12.1 | proposed |
| *Q* | (inside Derivation 12.1 only) a quantity carried per molecule | 12.1 | proposed, local |

ρ is mass density as in Part I; n/V, N/V, m, M, σ, λ, v_mean as in Section 1.2.

## Cross-references to sections written in parallel

- `sec-ch10-rates` (Section 10.1, in the Gradient Math note: "the rate of a reaction is a slope in
  time"). The label is in `work/ch10/10-01/final/src` and in the sandbox placeholder, so it resolves
  in my build; it prints the correct number only after the merge if 10.1 keeps that label.
- No reference to Chapter 11 or Section 12.2 in my files. (The orchestrator's opener stub cites
  `sec-ch11-collisions`, which resolves to the sandbox placeholder.)

## Registry

- No registry value added. All inputs are existing keys (listed in the script header).
- Registry check `work/ch11/flags_registry.json` (N1–N11): none concerns the gas data used here;
  nothing to handle in the script. No ch12 registry notes or flags file exists; I used the ch11 ones.
- The unread erratum to Boushehri et al. 1987 (JPCRD 17, 255 (1988)) could touch the N2 D and η of
  the table; its content is unknown. Nothing in the text.
- **Svehla diameters for He**: Svehla's He σ is method 2 (viscosity data) but ε/k is quantum
  (method 22); with it, the elementary η of helium is about half the measured value rather than about
  two thirds as for Ar and N2. I do not discuss helium's estimate in the text (only P12.4 uses it,
  for κ).

## Things I was unsure about

- "Double-glazed windows are often filled with argon" (In practice) is stated without a registry
  source, as general knowledge; gap width (16.0 mm) and temperature difference (20.0 K) are chosen
  and said to be illustrative; κ at 298.15 K is used although a window gap is usually colder.
- The two reasons for the ratios (persistence of velocity; faster molecules carry more energy and
  cross more often) are the packet's, stated in words and attributed to "the complete theory".
- P12.6 (`prc-ch12-flx-n2ratio`) explains nitrogen's lower κM/(ηC_V,m) (1.95) by saying that
  rotational energy does not depend on a molecule's speed, so it lacks the advantage of translational
  energy. This is my physical reading, not a sourced statement; an editor may prefer to drop the
  explanation and keep the number.
- The temperature explanation (soft repulsion, shrinking effective diameter) is hedged ("The likely
  reason").

## Builds and checks

- Print (`build_print.ps1`, run 3, 2026-11-13 18:05, the text in its final form, Figure 12.2 before
  its last label fix): veraPDF `PASS ... book_print.pdf ua2`; no undefined references; no overfull
  boxes. `tools/column_gaps.py --pages 174-178`: 0 columns over 10 percent.
- HTML (scratch copy of `build_html.ps1` with `--timeout=2400`, 17:49): "Conversion complete: No
  obvious problems". Afterward only `figures/ch12_01_temp.svg` and the two CSV files changed; they
  were copied into `html/` by hand (LaTeXML only copies them).
- axe (`tools/axe/audit_all.js` logic, FILTER `/^(Ch12\.S1|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations, no page wider than 320 px. `axe.min.js` removed afterward.
- `prose_stats.py`: words 3,033, median 18, short openers 0, colons 0.3 per 1,000, short pairs 0.

## Progress at shutdown (2026-11-13, 18:3x ET)

- **Written and saved:** the section text (`src/ch12_01.tex`), 6 Practice items and 3 Challenges
  (`src/ch12_01_practice.tex`), all 9 solutions (`src/ch12_01_solutions.tex`), the compute script
  (`compute/ch12/ch12_01.py`, run; `compute/out/ch12_01.tex` current), both figures with CSV, alt
  text and long descriptions, and this note.
- **Left:** one confirming print build after the last Figure 12.2 change (axis widened to 1500 K so
  the slope labels sit inside the frame; checked by rendering the figure PDF). That build (run 4,
  started 18:08) was stopped or finished at shutdown, see the line below. Nothing else is open in
  text, figures, practice items or solutions.
- **Run 4 result:** stopped by me at 18:38 during its third LuaLaTeX pass (it could not finish
  before 18:40). `book_print.pdf` in the sandbox is therefore from an interrupted build and must not
  be used; after the restart, rerun `build_print.ps1` once and confirm PASS. The run 3 PDF passed
  with the same text; only the figure's label placement changed.
- `build_print.ps1` was updated by the orchestrator (LuaTeX string limit); kept unchanged by me.

## After the restart (2026-11-13, 21:49–22:50 ET)

- Deleted the stale `book_print.aux` and `book_print.toc` left by the stopped run.
- `build_print.ps1` (final text and figures): veraPDF
  `PASS ...\sandboxes\s121\book_print.pdf ua2`; no undefined references, no overfull boxes;
  `column_gaps.py --pages 174-178`: 0 columns over 10 percent. Figure 12.2 checked by eye on page
  177: the slope labels sit inside the frame.
- HTML rebuilt (scratch copy with `--timeout=2400`): "Conversion complete: No obvious problems".
  axe with the section FILTER: 17 pages, 68 runs, 0 violations, no page wider than 320 px;
  `axe.min.js` removed afterward.
- Nothing is left open.
