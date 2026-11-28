# Editor log: Section 3.3 Calorimetry and Kirchhoff's law

Editor, sprint wave 2, 2026-11-12. Sandbox `sandboxes/s33`. Files edited: `src/ch03_03.tex`,
`src/ch03_03_exercises.tex`, `src/ch03_03_solutions.tex`, `compute/ch03/ch03_03.py`,
`figures/src/ch03_03_bomb.tex`. No registry entry changed (the writer added none). The section
title was settled by the editor-in-chief before this pass. No historical image added: the section
tells no history (no Lavoisier–Laplace ice calorimeter or other episode), and the rule allows an
image only where the text already tells that history. No interactive element added.

## Science (science.json)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | k = −2 is not an exception to the power rule; only k = −1 is | Math note: "so that the τ^−2 term gives −1/τ" |
| S2 | accept | The cell difference gives the protein's heat capacity; the excess appears only after the folded baseline is subtracted | DSC paragraph 2: instrument reports the heat capacity of the protein; subtracting the folded-protein baseline leaves the excess heat capacity |
| S3 | accept | Some tabulated values come from equilibria or spectroscopy | Lead: "every" → "most" |
| S4 | accept | The converter heat load is the ideal-gas, 1 bar value; the condition must be stated (style_guide §4) | Example 3.x: "treating the gases as ideal" |
| S5 | accept | 7.1 K is the peak width at half height, not the range of unfolding | Number removed from the DSC opener; placed in the cooperativity sentence as the width of the peak at half its height |
| S6 | accept | Superheated liquid water can exist; it is not the stable phase | P3 solution: "is not the stable phase" |
| S7 | accept | Same as N3 | Fixed in the script (see N3) |

## Numbers (numbers.json)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | sig() never rounded values ≥ 10^n; fixed at the source | sig() now rounds with negative decimal counts; rerun: dsc-area 459 → 460 (text and long description); dsc-dHlow key removed (sentence cut, see P5); all other keys unchanged |
| N2 | accept | Interlaboratory mean and ranges were typed | Script reads the mean from the registry and parses both ranges from the entries' uncertainty strings; spread computed from them (still 15%) |
| N3 | accept | Printed product must follow from printed factors | qe-C computed from the printed 4.181: 836.2 J/K; q 1.396 kJ; result −55.9 kJ/mol unchanged |
| N4 | accept | Same, guard digit | n(ethanol) from the printed molar mass: 0.015194 mol; result unchanged |
| N5 | accept | Minus sign missing | Sensitivity sentence: −91.88 kJ/mol |
| N6 | accept | 0.882 K justifies three figures | E1 answer 10.2 kJ/K |
| N7 | accept | Positive certified value was called an "energy of combustion" | Example Method: "certified energy released by the combustion of benzoic acid" |
| N8 | accept | Same quantity at two precisions | Sensitivity sentence now prints −241.826 kJ/mol, as E5 (E5 left unchanged so its "same to the digits shown" comparison holds) |
| N9 | accept | Same issue as P9 | See P9 |
| N10 | accept | Docstring named registry entries no longer read | Docstring lists H+(aq), OH−(aq) instead of KCl(s), K+(aq), Cl−(aq) |

## Style (style.json)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| ST1 | accept | Announcement | Bridge sentence ends at "differ in heat capacity" |
| ST2 | accept | "very" | "obtained in high purity" |
| ST3 | accept | "very"; one-sentence paragraph | "very" dropped; sentence joined to the end of the preceding paragraph (before the Quick example) |
| ST4 | accept | 43 words | Split into two sentences |
| ST5 | accept | 48 words; "the extrapolation" had no referent | Suggested wording |
| ST6 | accept | Caption depended on the text | Caption gives pH, midpoint, Δ_unf H and Δ_unf C_p through \val |
| ST7 | accept | 11-sentence paragraph with five ideas | Split: (1) contacts, narrow transition, two-state model; (2) area = enthalpy, two parts, lysozyme values, area check |
| ST8 | accept | Identity sold as agreement | "The curve was computed with this value, and the shaded area ... returns it, ..., which confirms that this area is the enthalpy of unfolding" |
| ST9 | accept | Temperature dependence of Δ_unf H stated twice | 20 K numbers cut from the DSC subsection (with P4, P5); the Kirchhoff-subsection instance kept |
| ST10 | accept | Analogy sentence restated the differential form; limiting case said twice | Analogy sentence cut; second limiting-case sentence shortened |
| ST11 | accept | Math note repeated the sentence before it | "and so does their signed sum" dropped |
| ST12 | accept | Implicit "respectively" | Each C_p,m labeled by species, split at relation signs |
| ST13 | accept | "hence" 6 times | Dropped at the "size of the change" sentence and in the Math note; 4 remain |
| ST14 | accept | Appositive list | Paired em dashes |
| ST15 | accept | Comma chain in the definition | Resolved by the S2 rewording |
| ST16 | accept | Appositive read as further objects | Paired em dashes |
| ST17 | accept | Causal chain muddled | Suggested wording |
| ST18 | accept | "it ... it" ambiguous | "such a reaction mixture shrinks, and the atmosphere pushes in ... and does work on the system" |
| ST19 | accept | "small ... small" | Suggested wording |
| ST20 | accept | "in which ... and in which" | Suggested wording |
| ST21 | accept | Typed "sixty"; a number with a unit | "because each kelvin takes \SI{\val{s33-dsc-tperK}}{\second}" (new key) |
| ST22 | accept | Bridge sentence no longer led into the next subsection | Interlaboratory paragraph moved before the baseline-step paragraph, which now ends the DSC subsection on the bridge |
| ST23 | accept | Two ideas in one paragraph | New paragraph at "No jacket insulates perfectly" |
| ST24 | accept | Two ideas; "one more limit" had no antecedent | New paragraph: "Kirchhoff's law in either form also assumes ..." |
| ST25 | accept | Stiff "reflects that ... which" | "The minus sign is there because a reaction that ... raises the temperature" |
| ST26 | accept | Name the law where it is derived | Fits the P2 change: "... gives \term{Kirchhoff's law}," before the display; later naming sentence removed |
| ST27 | reject | "We" rate is a target, not a quota; adding it for its own sake is what the flag itself warns against | None |
| ST28 | accept | Redundant wording | "the reaction heat capacity can often be written as" |
| ST29 | accept | Title already renamed by the editor-in-chief (settled) | None by the editor |

## Pedagogy (pedagogy.json)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Same as S1 | See S1 |
| P2 | accept | Central result skipped the equation of the two routes | Displayed the two routes (align*, four short rows for 320 px), then one sentence: solving and combining the integrals gives Kirchhoff's law |
| P3 | accept | τ substitution and kJ units not restated; no term shown | Example Method: dT = (1000 K) dτ, so the terms come out in kJ/mol (as in Section 2.3); Answer shows the first term Δc_0(τ_f − τ_i) through \val |
| P4 | accept | Kirchhoff used before introduced | DSC step paragraph states the dependence qualitatively (unfolded protein takes up more heat per kelvin; lower midpoint, less heat); quantitative rule left to the Kirchhoff subsection |
| P5 | accept | Same calculation three times | 20 K instance cut; Kirchhoff-subsection instance and E3 remain |
| P6 | accept | Your turn at 500 K was a copy of printed numbers | Your turn at 600 K (crosses the 500 K break): −102.83 kJ/mol, tabulated −102.75 |
| P7 | accept | E2 (a) and (c) were answered in the text | (a) liquid octane (Δν_g = −4.5), (c) solid oxalic acid (Δν_g = +1.5, the case the text says behaves the other way); (b), (d) methane unchanged |
| P8 | accept (part deferred) | No DSC exercise; no endothermic coffee-cup exercise | Added E "dscflow": heat flow at the peak → excess heat capacity, then a triangle estimate of the peak area (440 vs 460 kJ/mol), all from the script. The cold-pack exercise is deferred: the only dissolution data in the registry (KCl) mix CODATA ions with a JANAF solid, which registry flag N1 found inconsistent, and the editor may not add registry values |
| P9 | accept | Book's lysozyme values lie outside the quoted interlaboratory ranges with no word on why | One sentence: the six midpoints lie about 4 K lower (\val{s33-lys-dTm-il}), and the enthalpy of unfolding falls with the midpoint (next paragraph), which accounts for much of the gap |
| P10 | accept | Same as S2 | See S2 |
| P11 | accept | Same as ST8 | See ST8 |
| P12 | accept | Same as ST10, ST11 | See ST10, ST11 |
| P13 | accept | "grows/falls" misread as magnitude | "becomes more positive ... more negative" |
| P14 | accept | Two integration rules used unnamed | "moves in front of the integral as a constant factor, the integral of dT from T_1 to T_2 is T_2 − T_1" |
| P15 | reject | Low-confidence suggestion; E4 already sits inside Kirchhoff's law (a reaction heat capacity), and a numeric version would duplicate E5 | None |

## Build (build.json)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Right ignition lead ended at the "stirrer" label | "stirrer" above the motor box, "thermometer" to the right of the tube top; rendered and checked |
| B2 | accept | Leader continued the left lead as one bent line | Leader angled from the label to the side of the left lead, below its top end |
| B3 | accept | Detached minus signs in P1 solution | Negative five-digit values written as one math piece, $-\text{\val{…}}\ \mathrm{kJ\,mol^{-1}}$ (\SI cannot take the comma separator); the minus cannot break from the number |
| B4 | accept | Capitalized index entry | "The technique of \term{differential scanning calorimetry} (DSC) measures ..." |
| B5 | accept | Bracket spanning align rows broke the MathML | Each term its own \SI on its own row, no bracket |
| B6 | reject | Cosmetic underfull lines; the page layout changes at the chapter merge | None (left for the typesetting pass) |

## Deferred to the editor-in-chief

1. P8 (part): a cold-pack (endothermic dissolution) exercise needs a consistent enthalpy of
   solution. Add the measured infinite-dilution value for KCl (Parker 1965, NSRDS-NBS 2, registry
   flag N1) to the registry, or take the solid and the ions from one evaluation?
2. Writer's notation proposals still awaiting the Chapter 3 batch (not decided here): Δ_c H°,
   Δ_c U; Δν_g; Δ_r C_p°; Δc_k; C_cal; Δ_unf H, Δ_unf C_p; the unfolding midpoint in words only.

## Checks after editing

- Compute script rerun (`python -I`): all asserts pass; changed keys only as listed above.
- `build_figures.ps1`: all figures built; `ch03_03_bomb` PDF + SVG (11 text elements), rendered
  and inspected: no wire ends at a label, no leader crosses an instrument.
- `build_print.ps1` (final sources): no undefined references, no overfull boxes;
  veraPDF `PASS ...\sandboxes\s33\book_print.pdf ua2`. Edited pages (39–40, solutions p. 54) looked at.
- `build_html.ps1`: "Conversion complete: No obvious problems" (the four MathParser warnings of
  B5 are gone; the 18 post-processing warnings are image-sizing notices).
- axe (`audit_all.js`, FILTER `/^(Ch3\.S3|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 9 pages,
  36 runs, 0 violations, no overflow at 320 px. `axe.min.js` removed afterward.
- prose_stats: 3,180 words (target 3,200), median sentence 22, 6 short sentences (1.9 per 1k),
  1 short paragraph opener (inside Example answer), colons 0.6 per 1k, no short pairs.
