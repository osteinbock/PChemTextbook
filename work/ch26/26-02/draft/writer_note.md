# Writer note: Section 26.2 Statistical entropy

Writer agent, 2026-11-15. Sandbox `sandboxes/s262`.

## Storyline (written before drafting)

- **Question.** Chapter 4 built entropies from heat capacities measured from a few kelvin upward. Can the
  entropy of a gas be computed instead from what spectroscopy tells about its molecules, and what does it mean
  when the two routes disagree?
- **Answer.** The entropy of a sample is U/T + k_B ln Q. For atoms that is the Sackur–Tetrode equation, which
  reproduces the tabulated entropies of the noble gases from the mass alone; molecules add a smaller rotational
  and vibrational share. The computed and the calorimetric entropies agree except where a crystal froze in
  disorder, and the measured difference is the residual entropy of Section 4.4.
- **Entry.** The striking result: argon's tabulated S° reproduced to the last printed figure from its mass,
  T, p° and three constants.
- **Steps (one subsection each).**
  1. Entropy from the partition function: S = U/T + k_B ln Q from S = k_B ln W and the most probable
     configuration (25.1's count, Stirling, Boltzmann fractions); the gas form with Q = q^N/N!; T → 0.
  2. A monatomic gas: the Sackur–Tetrode equation, its reading (mass, T, p), the slope check, the noble gases;
     Worked example (argon), Your turn (neon); helium at its boiling point as the Trouton exception in numbers.
  3. Rotation and vibration: S_R, S_V, S_E; σ and the convention sentence; Table 1 (N2, CO, CO2); Quick example
     (S_R of N2); misconception (translation dominates).
  4. Two routes to the same entropy: statistical against calorimetric; CO and ice; Figure 1 (measured excess
     against the counts R ln 2 and R ln 3/2).
  5. Mixing as a count: Eq. 7.9 from the Sackur–Tetrode logarithm; two samples of one gas gain nothing (the N!).
  Then A look back (Sackur and Tetrode, h from mercury vapor).

## Files

- `sandboxes/s262/src/ch26_02.tex`, `ch26_02_practice.tex` (6 practice items, 2 challenges),
  `ch26_02_solutions.tex` (each solution ends with `\par Answer: …`; `\answer` is not defined in SB).
- `sandboxes/s262/compute/ch26/ch26_02.py` → `compute/out/ch26_02.tex`, `figures/ch26_02_routes.{pdf,svg,csv}`.
- Figure 26.1 (`fig-ch26-ent-routes`, the only figure; number as printed in the short book). Table 26.1
  (`tab-ch26-ent-motions`). Example 26.x (`ex-ch26-ent-argon`). Numbered equations `eq-ch26-ent-SQ`,
  `eq-ch26-ent-Sq`, `eq-ch26-ent-st`, `eq-ch26-ent-rot`, `eq-ch26-ent-vib`. Terms: statistical entropy,
  Sackur–Tetrode equation. No photograph.

## Length

2,998 words (prose_stats, boxes included, practice and solutions not counted) against the target of 3,200
(4 pages × 800), 6 percent below the target and inside the band; it prints on 3.5 pages of the short book. The scope is covered; the shortfall is
mostly in the "two routes" subsection, which the packet budgeted at 650 words but which has no calorimetric
gas entropies to discuss (registry: missing), so it stays near 500. I did not pad it.

Prose stats: 134 sentences, median 21 words, 0 short paragraph openers, 3 colons (1.0 per 1,000), no short
pairs. "Hence" once in the text (A look back), once in a solution. Words before the main result
(Eq. eq-ch26-ent-SQ): 369 of 2,998, 12 percent.

## Paragraph first sentences, in order

1. The tables list the standard molar entropy of argon at 298.15 K as 154.846 ± 0.003 J K⁻¹ mol⁻¹.
2. The entropy of a sample is its energy divided by the temperature plus k_B times the logarithm of its
   partition function.
3. Three steps, each familiar from earlier chapters, turn this count into the thermodynamic entropy.
4. In a gas the molecules cannot be told apart, and Q = q^N/N! (Section 26.1).
5. (Math note) A logarithm turns a product into a sum and a power into a factor, …
6. The third law is contained in Eq. 26.1 as well, as its low-temperature limit shows.
7. An atom of a noble gas has no rotation or vibration, and its electronic ground state is single.
8. (Math note) The derivative of the logarithm of a power follows from the power rule for logarithms, …
9. Inserting U and q into Eq. 26.2 gives S = Nk_B[ln(V/NΛ³) + 5/2], with 3/2 from the energy and 1 from the N!.
10. (Example 26.1, argon; Your turn, neon)
11. The other noble gases agree with the tables as closely as argon does, …
12. Like every result built on Q = q^N/N!, the Sackur–Tetrode equation has a limit of its own.
13. The same equation puts Section 4.2's exceptions to Trouton's rule into numbers.
14. Molecules add rotation and vibration to translation, and each adds its own term to the molar entropy.
15. The symmetry number σ of Section 25.3 needs a word here.
16. (Quick example, S_R of N2)
17. Table 26.1 collects the contributions for nitrogen, carbon monoxide and carbon dioxide.
18. Carbon dioxide, the third gas of the table, shows where vibration begins to count at room temperature.
19. (Misconception: translation dominates)
20. A gas now has two entropies that can be compared, one counted from its molecular levels and one built from
    heat capacities …
21. Carbon monoxide fails the test, and in an instructive direction.
22. Ice tells the same story as carbon monoxide, and here the match with the count is closer.
23. The comparison also tells which of the two routes to trust when they disagree.
24. The entropy of mixing of Section 7.2 follows from the Sackur–Tetrode logarithm in a few lines.
25. Two samples of the same gas, at the same temperature and pressure, gain nothing when they are joined.
26. (A look back: Planck's constant from a vapor pressure)

## Decisions and things I was unsure about

- **Derivation of S = U/T + k_B ln Q.** Done in the text (no Derivation box, so the Quick example stays) through
  25.1's count W = N!/ΠN_i! for N distinguishable molecules over molecular states, Stirling, and the Boltzmann
  fractions, which gives S = U/T + k_B ln q^N; then one sentence carries the same count over to the copies of a
  canonical ensemble with Q in place of q^N. I chose this route because it needs no symbol for the number of
  ensemble copies (none is in notation.md, and 26.1's choice is unknown to me); the ensemble step is stated in
  words. A part editor may want 26.1's symbol there once 26.1 exists.
- **Θ_R from B_e** (Part V convention). With B_e the sums of Table 26.1 fall 0.05–0.07 J K⁻¹ mol⁻¹ below the
  CODATA values; the text says so and shows that B_0 = B_e − α_e/2 brings N2 to 191.60 against 191.61. The
  registry note's "N2 rotation 41.179" used B_0; my 41.14 uses B_e, as the convention asks. Table at two
  decimals, so the agreement and the small shortfall are both visible (one decimal would have shown a
  confusing 0.1 miss in every row).
- **Tabulated noble-gas entropies are statistical.** The text says that the agreement "is no accident, because
  tables of gas entropies are themselves computed from molecular data in this way", following the chapter-wide
  rule. The entry keeps the striking number but does not sell it as an experimental test.
- **"For most substances the two routes agree within the uncertainty of the calorimetry."** Stated in words,
  without a number, because the registry holds no calorimetric gas entropy (orchestrator note 1). If an editor
  with library access adds the N2 or HCl values (Giauque and Clayton 1933; Giauque and Wiebe 1928), one number
  belongs in that sentence and a third bar in the figure.
- **Figure 26.1 (fallback, registry note 1 and packet change 2).** Two measured residual entropies (CO, ice)
  against the counts R ln 2 and R ln(3/2), as bars with dashed count lines; caption and long description say
  "measured" for the bars and "counts" for the lines; no invented calorimetric bar.
- **CO residual (registry check N3).** Printed as 4.6 J K⁻¹ mol⁻¹ (two figures); the text names Clayton and
  Giauque (1932) as the measurement (history entry `giauque-co-residual`); the source of the number remains the
  secondary preprint quotation, which an editor should replace. Text: "somewhat below this count", with the
  hedged clause on partial ordering ("probably what happened"). The fraction (80%) appears only in P26.5 and the
  long description.
- **Helium at its boiling point in the text** (outline scope "the Trouton exceptions of Section 4.2 in numbers"):
  one paragraph with the Sackur–Tetrode entropy of the vapor (37.6, an ideal-gas upper estimate, hedged) against
  Δ_vap S = 19.49 and Trouton's 85.7; hydrogen goes to P26.3 (translation only, said so). No q_T/N is printed
  (25.3's number); the text cites 25.3 for "few translational states".
- **Isotopes of argon.** The Worked example says in words that the average mass serves (mass inside a logarithm)
  and that isotope mixing is excluded by convention; no number, because the registry holds no isotopic
  composition of argon.
- **Mixing equation.** Written with x_J (the 2026-11-13 decision) and cited as Eq. 7.9, "which writes the mole
  fractions of the gases as y_J".
- **Seven figures in the argon chain.** R = 8.314463 and the exact h, k_B, N_A appear only inside the Worked
  example (and P26.1's solution), and the Method says why. Each printed step follows from the printed previous
  one; the script asserts that the chain gives the precise value to three decimals.
- **The Look back** uses only the statement of `history.sackur-tetrode-1912` (check N10: the arXiv abstract
  supports it). It says "more than a decade before quantum mechanics", which rests on the book's own history
  entries (Schrödinger 1926), not on the Sackur–Tetrode entry.
- **Values earlier chapters print** are recomputed and asserted against `book/compute/out`: R ln 2 (5.763, 4.1
  and 4.4), R ln 3/2 (3.37), ice 3.4 ± 0.2 and the refined 3.41 (4.4), He and H2 boiling points and Δ_vap S
  (4.22, 20.37 K; 19.49, 44.41) and Trouton's mean 85.7 (4.2, recomputed from the six liquids).
- **Numbers from 25.x not printed as mine**: q_R(N2) appears only as a step of the Quick example; q_T/N of He at
  its boiling point is not printed. 25.3 may print Θ_R(N2) with B_0 (the registry note's 2.8626 K); I print
  2.875 K from B_e, the convention of the packet. The chapter reader should check that 25.3 and 26.2 agree.

## Registry

- **Added to SB registry:** `species.CO.molar_mass` = 28.0101 g mol⁻¹, NIST WebBook carbon monoxide page
  (https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080, "Molecular weight", read 2026-11-15), for the translational
  entropy of CO with the natural isotopic composition. Written with `tools/registry_json.py dump()`; a script
  checked that every other entry is unchanged.
- **Findings handled:** N3 (two figures for CO), N9 (only S_298_g used, never the JANAF rows), N10 (Look back
  uses only the checked statement); orchestrator note 1 (fallback figure); "trip on" note on the WebBook
  saturation entropies (only differences used).

## Notation to propose (spec/notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *S*<sub>T</sub>, *S*<sub>R</sub>, *S*<sub>V</sub>, *S*<sub>E</sub> | translational, rotational, vibrational and electronic contributions to the molar entropy (upright subscripts, as *q*<sub>T</sub> …; molar without an m) | 26.2 | proposed |
| *S*<sub>m</sub>°(stat), *S*<sub>m</sub>°(cal) | statistical and calorimetric values of one standard entropy | 26.2 | proposed; the text writes them in words and does not use the labels |
| *Θ*<sub>A</sub>, *Θ*<sub>B</sub>, *Θ*<sub>C</sub> | rotational temperatures of a nonlinear molecule (P26.4, C26.1) | 26.2 | proposed (25.3 may already use them) |
| *N*<sub>*i*</sub>, *ε*<sub>*i*</sub>, *g*<sub>0</sub> | populations of molecular states, their energies; number of lowest states of the sample | 25.1, 26.2 | decision 8 (N_i, ε_i); g_0 for the sample's ground degeneracy here |

## Interactive (not built)

A slider for mass and temperature on the Sackur–Tetrode entropy, with the five tabulated noble gases as fixed
points, would fit after the noble-gas paragraph; Example 26.1 and the noble-gas comparison are its static
equivalent.

## Build results (final, 2026-11-15)

- `build_figures.ps1`: all Part V scripts ran; Figure 26.1 rendered and inspected (PDF), labels clear of bars.
- `build_print.ps1`: veraPDF `PASS … book_print.pdf ua2`; no undefined references, no overfull boxes. The
  section prints on pages 4–7 of the short book; `column_gaps.py --pages 4-7`: 0 columns over 10 percent.
- `si_comma_check.py`: 0 hits in siunitx (one plain-math hit in my file, `s262-p4-h2o-prod` = 11,189 in a
  solution, which is allowed).
- `build_html.ps1`, then headless axe with `audit_s262.js` (FILTER of the packet): 24 pages, 96 runs,
  0 violations, no page wider than 320 px. The first run found two pages too wide at 320 px (an inline
  Math note sum and the argon mass chain in 26.2; four long products in the solutions); all were split at
  relation or operator signs and the rerun is clean. axe.min.js removed from `html/` afterward.
