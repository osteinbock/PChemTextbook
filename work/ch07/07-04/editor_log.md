# Editor log: Section 7.4 Phase diagrams of binary mixtures

Editor (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-12, prompt `work/prompts/editor_common_v2.md`.
Sandbox `sandboxes/s74`. Files changed: `src/ch07_04.tex`, `src/ch07_04_exercises.tex`,
`src/ch07_04_solutions.tex`, `compute/ch07/ch07_04.py` (and its outputs: `compute/out/ch07_04.tex`,
three figures with CSV), `registry/data.json` (notes of the writer's Merriman entry only; no value
changed).

## Root fixes (orchestrator's list)

- **Azeotrope position.** The script now finds the x = y crossing of the Kamihama data (the one sign
  change of y − x, between x = 0.869 and 0.901) and interpolates x and T linearly: x = 0.895, T =
  351.26 K. Text, alt text, long description, figure pointer and CSV row all print that value, and it
  agrees with Merriman's 1 atm azeotrope (0.895 from 4.4% water), which the script asserts. P7.3's
  solution now says so. The registry agent's derive note of `materials.ethanol_water.vle_101kPa_kamihama`
  still says "between 0.901 and 0.914"; that entry is not the writer's, so it is not edited here
  (for the registry agent at merge).
- **Merriman threshold.** 9.33 kPa is a row with no azeotrope, not a threshold; the problem and its
  solution now say "at 0.0933 bar there is no azeotrope / it has disappeared", as the misconception
  box does. The registry note now records the sources' thresholds (about 80 and 75 mm).
- **Vapor composition beside an azeotrope.** Minimum-boiling: the vapor lies closer to the
  azeotrope's composition than the liquid on both sides (with the measured pair 0.972 → 0.969 beyond
  it). Maximum-boiling: it lies farther, richer in water below the azeotropic acid concentration and
  in hydrogen chloride above it.
- **Entropy of mixing** "positive, as it is for an ideal mixture".
- **Criterion for one liquid.** Rewritten through the lever rule: two layers lie on the straight line
  joining their points on a plot of ΔmixG against composition; where the enthalpy makes the plot
  bulge upward, that line lies below the curve and two layers win even where ΔmixG < 0; above the
  critical solution temperature the plot stays bowl-shaped.
- **Three-phase points** only on the eutectic diagram.
- **Ethanol–water long description** corrected (liquid curve steep, vapor curve gentle) and rewritten
  for two panels, 146 words.
- **Azeotrope corner.** Figure 7.2 has a second panel, x = 0.80–1.00, T = 351.20–351.50 K, with the
  crossing marked by a diamond ("azeotrope, y = x"); the caption describes both panels.
- **Phase-rule count:** the chain μA(1) = μA(2) = ⋯ = μA(P) has P − 1 equal signs; other pairs follow.
- **Atmospheric pressure:** "1 atm" throughout (text, captions, figure panels, exercises), with
  "(1.01325 bar)" where a calculation uses the number, as Chapters 1 and 3 do; the Kamihama (101.3 kPa)
  and Tsuji (101 kPa) pressures are 1 atm to the figures given (asserted in the script); the reduced
  Merriman pressures are in bar (0.265, 0.127, 0.0933 bar). The 1.01325 now comes from
  `standards.atm`.
- **Notation in the E7.5 solution:** z_phenol, x_phenol(heptane-rich), x_phenol(phenol-rich), set as
  align lines.
- **P7.1 answerable:** recast with the ratio p_A*/p_B* held at its printed 360 K value (2.54): each
  plate multiplies x_A/x_B by the ratio, n = ln 892/ln 2.54 = 7.29, so eight plates; the solution
  adds that full stepping with temperature-dependent vapor pressures also gives eight (asserted),
  that the ratio drifts only from 2.38 to 2.60, and that total reflux gives the minimum count.
- **Figure labels:** Figure 7.1(b) axis raised to 390 K so "(b)" clears the curves; the lens label of
  (b) moved out with a leader; (a)'s lens label moved to the wide part; step numbers removed; Figure
  7.3 is taller and its "liquid + solid cyclohexane" label sits clear of the 240 K tick and the
  eutectic line; end-point markers drawn over the spine; all figure text 8 pt; the x_C6H6 axis label
  (4 pt sub-subscript) became "Mole fraction of benzene". Rendered and inspected.
- **Figure 7.1 long description** 143 words (was 182). **CSV** of Figure 7.1 adds the four staircase
  rows and a "Row" column.
- **Pure freezing points:** the long description of Figure 7.3 no longer prints the measured pure
  end points (278.59, 279.63 K), so the section prints one set (278.69 and 279.8 K, the fusion data,
  as Chapters 4 and 6 print benzene's).
- **Style:** the "number of phases P" sentence, the cloud-point "this curve", the backward
  "because", and the lead sentence rewritten.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | crossing is between 0.869 and 0.901 | crossing computed (0.895), text, alt, long description, pointer, CSV |
| S2 | accept | "farther from the azeotrope" wrong when read literally | both kinds of azeotrope described in usable terms |
| S3 | accept | contradicts the triethylamine sentence | "positive, as it is for an ideal mixture" |
| S4 | accept | negative ΔmixG is not the criterion | criterion stated via the chord on the ΔmixG plot |
| S5 | accept | liquid and vapor curves swapped | long description rewritten |
| S6 | accept | only the eutectic has a three-phase point | sentence corrected |
| S7 | accept | approximation condition required (style guide §4) | "with ΔfusH taken as independent of temperature" |
| S8 | accept | stepping is total reflux | one sentence in the P7.1 solution |
| S9 | accept | 0.19 K mixes two sources | printed to one figure, "only about 0.2 K" |
| N1 | accept | same as S1 | as S1 |
| N2 | accept | 9.33 kPa is a row, not a threshold | worded as a row in P7.3 and its solution |
| N3 | accept | writer's registry note inaccurate | note, derive (0.895) and source (Young 1922, 4.43%) corrected; values unchanged |
| N4 | accept | Chapters 4 and 6 print 9.866 | sig 4 |
| N5 | accept | typed pressures | 1.01325 from standards.atm; Kamihama and Tsuji pressures asserted; Merriman pressures computed |
| N6 | accept | printed difference should be exact | 0.33905 |
| ST1 | accept | verb held back | split into two sentences |
| ST2 | accept | backward "because" | "gives …, so the enrichment is set by the ratio" |
| ST3 | accept | counts below ten spelled out | `s74-dist-n-word` in text, caption, long description; word forms in P7.1 |
| ST4 | accept | mechanical phrase | "When the number of phases in equilibrium is P" |
| ST5 | accept | appositive read as a list | paired em dashes, both places |
| ST6 | accept | "this curve" without antecedent | dome-shaped curve named first |
| ST7 | accept | duplicate of S3 | as S3 |
| ST8 | accept | duplicate of S6 | as S6 |
| ST9 | accept | four forms of one pressure | 1 atm throughout, bar where computed |
| ST10 | accept | lo/hi and bare z | species and phase labels |
| ST11 | accept | stuttering appositives | sentence rewritten |
| ST12 | accept | definition restated | clause dropped |
| ST13 | accept | term used before its definition; "this lowest point" | sentence reordered |
| ST14 | accept | borrowed label | "a ``lens'' for its shape" at first use |
| ST15 | accept | idiom | "stops working in severe cold" |
| ST16 | accept | intensifier on unsourced claim | "in columns of this kind" |
| ST17 | reject | "The phase rule" is a standard name, kept under the title principle (CHANGELOG 2026-11-12) | none |
| P1 | accept | same as S4 | as S4 |
| P2 | accept | P − 1 needs its reason | chain sentence added |
| P3 | accept | same as S2 | as S2 |
| P4 | accept | resolved at the root | Kamihama crossing and Merriman agree (0.895); solution notes it |
| P5 | accept | not answerable from the book | problem recast with constant vapor-pressure ratio |
| P6 | reject | the set already practices the lever rule (E7.2, E7.5) and the eutectic arithmetic; replacing E7.6 is a rewrite, not a fix | none |
| P7 | accept | collecting step shown | intermediate equation in the Math note (still four sentences) |
| P8 | accept | duplicate of ST6 | as ST6 |
| P9 | accept | interpolation method not stated | method clause with the differences shown |
| P10 | accept | duplicate of ST10 | as ST10 |
| P11 | accept | beyond-azeotrope claim invisible | measured pair 0.972 → 0.969 and panel (b) |
| P12 | accept | common alternative names (style guide §6) | "dew-point curve", "bubble-point curve" once |
| P13 | accept | rearranged form needed to check the numbers | one sentence after the display |
| B1 | accept | "(b)" on the curves | ylim 350–390 K |
| B2 | accept | label on the 240 K tick; marker under spine | label moved, figure taller, clip_on=False |
| B3 | accept | azeotrope corner unreadable | zoom panel (b) |
| B4 | accept | label 3 K off its curve | placed along the curve |
| B5 | accept | text below 8 pt | all 8 pt; step numbers removed; axis label without sub-subscript |
| B6 | accept | lens label crowded | moved to the wide part of the lens |
| B7 | accept | 182 words | 143 words |
| B8 | accept | staircase not in the data | four step rows in the CSV |
| B9 | accept | two sets of pure freezing points | measured end-point numbers dropped from the long description |

Counts: science 9 accepted; numbers 6 accepted; style 16 accepted, 1 rejected; pedagogy 12
accepted, 1 rejected; build 9 accepted. Nothing deferred.

Headings: none renamed ("The phase rule", "Azeotropes", "Simple eutectics", "Fractional
distillation" and "Partially miscible liquids" are standard names).

For the merge (not questions for the editor-in-chief): the registry agent's derive note of
`vle_101kPa_kamihama` and `work/ch07/registry_values.md` (7.4 block, "Missing or uncertain") still
place the azeotrope between 0.901 and 0.914; both should read "x = y near 0.895 (interpolated between
0.869 and 0.901), 351.26 K".

## Checks after editing

- `compute/ch07/ch07_04.py` reruns cleanly (200 values; new asserts: one y = x crossing at the lowest
  boiling point, Merriman 1 atm = Kamihama crossing at 0.895, Kamihama pressure 1 atm to four figures,
  constant-ratio plate count = stepped count, Figure 7.2 long description ≤ 150 words). Every `\val`
  key used is defined. All three figures rendered and inspected (PNG at 300 dpi).
- `build_figures.ps1`, `build_print.ps1`: veraPDF "PASS book_print.pdf ua2"; no undefined references,
  multiply defined labels or overfull boxes. `build_html.ps1`: "Conversion complete: No obvious
  problems".
- Axe (`audit_all.js`, FILTER `/^(Ch7\.S4|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab):
  first run found the new E7.5 lever-rule fraction 8–48 px too wide at 320 px (solutions page
  Chx1.Sx6, one scrollable-region-focusable); the fraction was split into inline pieces and short
  align lines. Final run: 13 pages, 52 runs, 0 violations, no 320 px overflow. `axe.min.js` removed.
- `prose_stats`: 3,249 words (target 3,200), median 22, 3 short sentences, 0 short openers, 1 colon
  (0.3 per 1,000).
