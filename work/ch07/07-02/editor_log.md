# Editor log: Section 7.2 Ideal mixtures and ideal solutions

Editor, 2026-11-12. Sandbox `sandboxes/s72`. Files changed: `src/ch07_02.tex`,
`src/ch07_02_exercises.tex`, `src/ch07_02_solutions.tex`, `compute/ch07/ch07_02.py` (and its
outputs `compute/out/ch07_02.tex`, `figures/ch07_02_{mixing,deviation,raoult}.*`).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Long description of Figure 7.3 had water reaching Raoult near pure ethanol; the data show the reverse | `s72-fig3-long` rewritten: water starts on Raoult near pure water and falls along its Henry line near pure ethanol; ethanol merges with Raoult near pure ethanol; the ethanol Henry line runs through its most dilute point only |
| S2 | accept | Dividing by p_J* removes only the pure-liquid part of the temperature change | Text says it removes "the part of that change that comes from the pure liquids", and a Notice-that sentence says the points belong to different temperatures (not an isotherm); script docstring corrected |
| S3 | accept | One-point Henry line cannot show that ethanol "follows" it; slope precision; temperature unstated | Paragraph says what the figure can show: all water points with water mole fractions up to 0.10 lie at 2.3 to 2.5 times their mole fraction, close to one Henry line (slope 2.5); for ethanol only the most dilute point is dilute enough, the next lies below the line, slope "about 5, uncertain by about 2" (from the registry's 0.056 in y); K_H/p* stated "near 368 K, the boiling point at that end"; caption's finding reworded ("approaches Raoult's law when nearly pure and lies far above it when dilute") |
| S4 | accept | Henry's law is not linear for a solute that dissociates or reacts (the table note already says so for CO2) | "holds for any solute that dissolves without dissociating or reacting, as its mole fraction approaches zero" |
| S5 | accept | Least work is large per mole of impurity, tiny per mole of product; cannot explain prices | P7.2 solution ends "costs the most work per mole of impurity removed"; main text "Per mole of impurity removed, the last traces are ... the hardest to take out" |
| S6 | accept | 314 ppm (USSA 1976) is below every Mauna Loa annual mean; not "the air of the 1970s" | E7.4 reframed: (a) the 314 ppm of the standard composition of dry air of the U.S. Standard Atmosphere, a reference model whose other mole fractions Table 1.x uses; (b) the global mean of 2025; (c) "by what percentage is (b) higher than (a)"; solution reworded; script variable renamed. The registry note on materials.dry_air.composition ("the CO2 value reflects the 1970s") is wrong for the same reason and needs the registry agent (not a 7.2 entry; not edited) |
| S7 | accept | Condition is the average of A–A and B–B | "held as strongly as the average of an A–A and a B–B pair" |
| S8 | accept | μ_A*(l) is taken at p_A*, not at the pressure over the solution | One clause: "strictly at the pressure p_A*; the small difference ... changes the chemical potential of a liquid negligibly (Section 5.3)" |
| S9 | accept | Slope goes to minus infinity | "grows without limit in magnitude" (merged with P3) |
| S10 | accept | Same as N5/B3 | see N5 |
| N1 | accept | Same as S6 | see S6 |
| N2 | accept | Ethanol slope 5 ± 2 | Ethanol slope printed to one figure with its uncertainty (computed from the registry uncertainty string); water slope kept at two figures (2.5), supported by five dilute-water points with ratios 2.3–2.5 (S3) |
| N3 | accept | Requested results derived from the two-figure K_H were printed to three figures | Mole fractions that are answers (Worked example, Your turn, E7.4) and every P7.3 step from K_H(T) now two figures; the intermediate mol/L concentration of the Worked example, Your turn and E7.4 carries one guard figure, said once in each place. Worked example still 8.5 mg/L (3% above 8.26); Your turn 6.9 mg/L; E7.4 0.46 and 0.63 mg/L (was 0.47, 0.63) |
| N4 | accept | False zero in 0.009340 | Argon printed as the registry gives it, 0.00934 (as Chapter 1); ln and term unchanged |
| N5 | accept | sig() returns ASCII hyphen | Long description of Figure 7.1 builds negatives with a true minus (umin()); assert added |
| N6 | accept in part | Hand-typed data in the script | Kamihama pressure and the dilute-point y uncertainty now parsed from the registry entry's conditions and uncertainty strings; K_H uncertainty computed from Sander's value; 37 °C marked as a chosen exercise input |
| N7 | accept | mant_exp used Python's format rounding | Mantissa now from the shared sig(), with carry to the next decade |
| N8 | accept | The ratio used benzene's enthalpy only | Two ratios from the printed values: benzene's 15 times, toluene's 16 times |
| N9 | accept | Year typed beside a registry value | `s72-co2-year` taken from the registry key name; used in E7.4 |
| Y1 | accept | Box title near-identical to Atkins 5A.2(a) | Derivation renamed "Two ideal gases mixed at constant temperature and pressure" (standing title rule; please record in spec/CHANGELOG.md) |
| Y2 | reject | Both subsection headings are a law's name plus a standard quantity name; the title principle keeps standard names (CHANGELOG 2026-11-12) | none |
| Y3 | accept | Sentence opened with a cross-reference | "The entropy of mixing, Eq. 7.x, also follows ..." |
| Y4 | accept | Sentence opened with a cross-reference (and the suggested fix opened with one too) | "The colligative properties of Section 7.3 start from Eq. 7.x, ..." |
| Y5 | accept | "Boiling temperature" as a name | "the temperature at which the mixture boils" (text), "boiling point of the mixture" (caption, CSV header, script) |
| Y6 | accept | Celsius without kelvin | 10.0 °C (283.2 K), 30.0 °C (303.2 K) |
| Y7 | accept | Same in exercises | E7.4 25 °C (298 K); E7.5 37 °C (310 K), part (b) and its solution in kelvin |
| Y8 | accept | Implicit "respectively" | Split into coal-plant and gas-turbine sentences |
| Y9 | accept | Implicit "respectively" | "pure benzene has ... and pure toluene one of ..." |
| Y10 | accept | Implicit "respectively" and ambiguous "They" | Values named per liquid; ratios per liquid (with N8) |
| Y11 | accept | An amount does not rise | "When a small amount is removed ..., its chemical potential rises ..." |
| Y12 | accept | Embedded question as subject | "The choice of a reference state for this constant, the standard state of a solute, is left to Section 7.5." |
| Y13 | accept | Ambiguous "it" | "A gas hence passes from a pure sample into a mixture that contains it whenever the two are connected (Section 5.4)." |
| Y14 | accept | Opening paragraph has only the Gibbs energy | "ΔmixG = −1.41 kJ/mol, the number of the opening paragraph, and ΔmixS = ..." |
| Y15 | accept | Two ideas in one paragraph | New paragraph at "Read backward, ..." |
| Y16 | accept | Odd wording | "makes up 0.72 of the vapor by mole fraction" |
| Y17 | accept | "the second equation" pointed at an unseen display | "These are the first two lines below. Subtracting the second from the first ..." |
| Y18 | accept | "N times smaller", factor stated twice | "smaller ... by a factor of 27, so ... dissolves that many times more readily" |
| Y19 | accept | Two-sentence paragraph | Joined to the previous paragraph |
| Y20 | accept in part | Connective and "we" rates | "therefore" → "hence" (trace sentence), "thus" → "accordingly" (air), "We can also obtain the entropy of mixing ... by counting"; no further "we" added |
| Y21 | accept | Roadmap sentence in the lead | Deleted "We derive that formula first for ideal gases and then for liquids." |
| Y22 | accept in part | "measured as numbers" awkward; closing placement allowed by the packet | "are quantified in Section 7.5"; ending on the azeotrope consequence kept |
| Y23 | accept | "because" misattached | "In the classic example, acetone and chloroform, a hydrogen bond forms ..." |
| Y24 | accept | British "power station" | "power plant" (text and script docstring) |
| Y25 | accept | Borrowed label on first use | "escaping tendency" in quotation marks |
| Y26 | accept | Same as S1 | see S1 |
| P1 | accept | Counting algebra skipped steps | ln W = ln N! − ln N_A! − ln N_B! by the logarithm rules of Section 4.1's Math note; the −N, +N_A, +N_B cancel "because N = N_A + N_B"; new middle line −N_A ln(N_A/N) − N_B ln(N_B/N) by ln a − ln b = ln(a/b); N_A/N = x_A; Nk_B = nR explained in words (number of molecules = amount × Avogadro constant, Avogadro constant × k_B = R), avoiding the symbol N_A, which here counts molecules of A |
| P2 | accept | Stirling note gave no reason | One sentence: one more factor raises ln N! by about ln N, and the slope of N ln N − N is ln N (product rule); note now four sentences |
| P3 | accept | Slope ln y_B − ln y_A stated without its steps | Product rule d(uv) = u dv + v du with d ln y/dy = 1/y gives ln y + 1; dy_A/dy_B = −1; the +1 terms cancel; "grows without limit in magnitude" |
| P4 | accept | Two small steps unstated | Volume proportional to amount at the same T and p; ln(1/y) = −ln y (Section 2.2) |
| P5 | accept | Method of the averaged minimum hidden | "the Gibbs energy of mixing of the depleted gas minus that of the feed, divided by the amount of carbon dioxide removed" |
| P6 | accept in part | No exercise uses Eq. idl-mu or the x form numerically | E7.3 part (c): chemical potential of benzene relative to the pure liquid (−2.27 kJ/mol) and ΔmixG (−1.67 kJ/mol) and ΔmixS (5.60 J/K/mol) per mole of the x = 0.400 solution, with solution; no deviation-reading exercise added |
| P7 | accept | Slope = K_H/p* step and temperature unstated | Henry's law on this scale, p_J/p_J* = (K_H/p_J*) x_J, written in the text; "near 368 K, the boiling point at that end" (with S3) |
| P8 | accept | Key idea 34 words | Trimmed to 30 words; Henry's law not added (one thing to remember) |
| P9 | reject | The text gives the sign reason in one clause before Eq. gmix; the Math note is the packet's place for the x ln x argument; low-confidence suggestion | none |
| B1 | accept | ^{\ast} became a currency sign in the SVG | Axis label written ^{*}; SVG now uses Arial only (no cmsy10) |
| B2 | accept | "minimum, −ln 2" on the x-axis, cut by ticks; term labels grazing curves | Minimum label beside the dot; both term labels moved just below the minima of their own curves, clear of all lines (rendered and inspected) |
| B3 | accept | Same as N5 | see N5 |
| B4 | accept | Alt text 165 characters; long description 160 words | All three alt texts ≤ 150 characters and all long descriptions ≤ 150 words, enforced by asserts in the script |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 10 | 0 | 0 |
| Numbers | 9 | 0 | 0 |
| Style | 25 | 1 | 0 |
| Pedagogy | 8 | 1 | 0 |
| Build | 4 | 0 | 0 |

(Partial acceptances counted as accepted: N6, Y20, Y22, P6.)

## Notes for the orchestrator

- Heading rename: Derivation box "The Gibbs energy of mixing two ideal gases" → "Two ideal gases mixed
  at constant temperature and pressure" (standing title rule); add a CHANGELOG row.
- Registry: the conditions note of materials.dry_air.composition says "the CO2 value reflects the
  1970s"; 314 ppm is below every Mauna Loa annual mean from 1959 on (numbers checker N1). The
  registry agent should correct the note; E7.4 no longer dates the value.
- Printed values that changed: Worked example x_O2 4.8 × 10⁻⁶ (was 4.78 × 10⁻⁶), Your turn
  3.9 × 10⁻⁶ (was 3.92 × 10⁻⁶), E7.4 0.46 mg/L (was 0.47), P7.3 intermediates to two figures
  (answers unchanged), ethanol Henry slope "about 5" (was 5.3).
- prose_stats after editing: 3,734 words (target 4,000; range 3,200–4,800), 0 short openers,
  0.3 colons per 1,000 words, one short pair (the Derivation's math-only sentences, an artifact).

## Builds (final, 2026-11-12 about 20:15)

- compute/ch07/ch07_02.py rerun (asserts on alt-text length, long-description words and true minus
  signs pass); build_figures.ps1 run; Figures 7.1 and 7.3 rendered and inspected.
- build_print.ps1: veraPDF `PASS ... book_print.pdf ua2`; no undefined references; page 100 inspected.
- build_html.ps1: "Conversion complete: No obvious problems".
- axe (FILTER `/^(Ch7\.S2|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 13 pages, 52 runs,
  0 violations, 0 pages wider than 320 px. axe.min.js removed afterward.
