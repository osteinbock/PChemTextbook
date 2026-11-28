# Editor log: Section 3.1 Transition and reaction enthalpies

Editor agent, sandbox `sandboxes/s31`, 2026-11-12. Files changed: `src/ch03_01.tex`,
`src/ch03_01_exercises.tex`, `src/ch03_01_solutions.tex`, `compute/ch03/ch03_01.py`, and two
registry edits in `registry/data.json` (below). Rule files of 2026-11-12 applied (In practice box,
converted temperatures, word target, no `\tryit`, historical-image rule).

## Science (7 flags: 7 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | P2 asked for the broth's cooling load from pure-substance values without saying so | P2 now states the model: solid glucose, pure liquid ethanol, enthalpies of dissolving neglected; solution says so too |
| S2 | accept | Example wording equated the standard value with the heat in the broth | "Calculate the standard reaction enthalpy, for solid glucose and pure liquid ethanol, at ..." |
| S3 | accept | Key idea was false as a general statement (Table 3.1 is not standard-state data) | Key idea starts "Tabulated enthalpy changes ..." |
| S4 | accept | The larger enthalpy per kilogram is not why dry ice keeps samples frozen | Now: per kilogram it absorbs more heat, and at its low temperature it keeps samples frozen |
| S5 | accept | Wrong causal link for "hypothetical" | Hypothetical because no real gas is ideal at p°; the pressure dependence explains the 6 J/mol |
| S6 | accept | Only mixtures within the flammability limits ignite | "A spark ignites a mixture in the right proportions at once" (also style S19) |
| S7 | accept | Freezer is colder than the triple point | E3.4 now says the triple-point values serve as an estimate for the colder freezer; solution adds one sentence (with pedagogy P9) |

## Numbers (8 flags: 6 accepted, N5 in part; 1 rejected, 1 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Half of −890.7 printed with one decimal too many | `s31-ch4-c-half` rounded to one decimal: 445.4 |
| N2 | accept | Printed 2.52/0.26 gives 9.7, text said 9.5 | `s31-e5-ratio` to one significant figure ("about 10 times"), matching the two-figure cooling term |
| N3 | reject | The example states its inputs to 0.1 kJ/mol and the decimal-place rule for sums gives −69.8; rounding to −70 would break the visible arithmetic | none |
| N4 | defer (chapter reader / merge) | Whether 3.2 prints a derived methane value (−890.3) beside 3.1's measured −890.7 can be judged only at chapter level; 3.1 itself uses one value consistently | none |
| N5 | accept in part | 195 K is the temperature of the ΔsubH row, not a sourced sublimation point; the WebBook page lists no Tsub (checked 2026-11-12) | Text now says dry ice sublimes at "about 195 K" and gives its enthalpy "there", as the registry note ("near the sublimation point of dry ice at 1 atm") supports. Registry entry for the exact sublimation point at 1 atm not added (no open source verified); proposal for the registry agent |
| N6 | accept | "kJ mol⁻¹ per mole of hydrogen" doubles the "per mole" | E3.2 gives the value with its own equation, H₂ + ½O₂ → H₂O(l) (with style S23, pedagogy P6) |
| N7 | accept | Year typed in the script | Added `"year": 1982` to `history.standard-pressure-1982` (sandbox registry, the writer's entry); script reads it |
| N8 | accept | Merge instruction, correct | No section change. For the merge: insert only the writer's three entries, the new `year` field and `species.C6H6.molar_mass` into `book/registry/data.json`; do not copy the sandbox file |

## Style (24 flags: 24 accepted, S1 already settled by the editor-in-chief; 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept (settled) | Title renamed by the editor-in-chief (CHANGELOG 2026-11-12) | already in the sandbox |
| S2 | accept | "hence" 11 times | Now 3 (Math note, Eq. 3.4 lead-in, ΔvapU sentence); others removed or replaced |
| S3 | accept | "Notice the overall minus sign" was emphasis, and the explanation read backward | Replaced (with pedagogy P2) |
| S4 | accept | "Notice" at line 118 guarded no misreading | "Both exceed ..., because every transition enthalpy belongs to a temperature; ..." |
| S5 | accept | Stacked appositives | Split into two sentences, plimsoll description in parentheses |
| S6 | accept | "Reference state" belongs to 3.2 | "an agreed set of conditions" (also pedagogy P11) |
| S7 | accept | Term used before its definition | Δc H° defined as "the enthalpy change for burning one mole ... with every species in its standard state" |
| S8 | accept | Stacked phrases | "a balanced chemical equation that gives the physical state of every species and the enthalpy change of the reaction" |
| S9 | accept | "because" clause did not explain the main clause | Split as suggested |
| S10 | accept | "pure number ... in units of moles" | Reworded (also pedagogy P13) |
| S11 | accept | Consequence left unlinked | "Accordingly, the ΔrU measured ..." |
| S12 | accept in part | Long sentences | Split three (extent of reaction, misconception, ΔvapU volumes). Not split: the lead sentence (lead would exceed six sentences) and the Math note (would exceed four sentences) |
| S13 | accept | Temperature stated twice | Dropped "while the temperature stays fixed" (kept "at constant temperature and pressure", so the next sentence's "At constant pressure" is not repeated twice in a row) |
| S14 | accept | Repetition | "returns to its initial state and so to its initial enthalpy" |
| S15 | accept | Ambiguous "Freezing water" | "Water that freezes at its triple point" |
| S16 | accept | Lead closed like a table of contents; "small correction" undercut the end | Last three sentences merged into two; "A correction for the gas formed or consumed ..." |
| S17 | accept | Third forward pointer | Removed "Section 3.3 describes such instruments" (also pedagogy P5) |
| S18 | accept | "stays in the ethanol" near the "contains heat" picture | "Burning the ethanol releases the rest" |
| S19 | accept | Idiom | with science S6 |
| S20 | accept | Oxygen does not turn into CO₂ | "consumes six moles of oxygen and forms six moles of carbon dioxide" |
| S21 | accept | "change ... changes" | "the passage from reactants to products changes H" |
| S22 | accept | "drop of steam" | "Steam of mass 1.00 g, at the normal boiling point of water, condenses ..." |
| S23 | accept | Double "per mole" | with numbers N6 |
| S24 | accept | Nonstandard phrase | "the vaporization of two moles of water" |

## Pedagogy (18 flags: 18 accepted, P7 in part; 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Math note lacked the rule for adding equations | Fourth sentence: adding equations adds the stoichiometric numbers; a species on both sides drops out |
| P2 | accept | Eq. 3.4 appeared without its algebra | Two signed sums shown in an `align*`; sign explained via Δc H(B) = products minus B, opposite to H_m(B) in Eq. 3.3 |
| P3 | accept | Step to Eq. 3.3 skipped | Sentence: each species changes H by ν_B Δξ H_m(B); summing and dividing by Δξ gives Eq. 3.3 |
| P4 | accept | Vapor pressure is reserved for 6.3 | Removed the 0.0317 bar (key `s31-w-psat-298` deleted); "the vapor that coexists with it" |
| P5 | accept | Third forward pointer | with style S17 |
| P6 | accept | Basis of the given value unclear | with numbers N6 |
| P7 | accept in part | No exercise on standard states | New E3.1 (lime burning: standard state of each species, which is hypothetical, 1 atm vs 1 bar). Hess's law is practiced in P3.1 and the Your turn; no further Hess item, because the registry holds no other independent pair of combustion enthalpies outside the example's |
| P8 | accept | P2(b) repeated the example | P2(b) replaced: Δν_g = +2 and the work done by the escaping CO₂ per kilogram (27.5 kJ), combining Hess's law with the ΔH–ΔU relation |
| P9 | accept | Figure printed the sum | E3.4 gives fusion and vaporization values and no longer points to the figure |
| P10 | accept | Caption relied on size not shown | Molar-mass column added (`species.C6H6.molar_mass` = 78.1118 g/mol added to the registry from the WebBook species page, checked 2026-11-12); caption names the hydrogen-bonded liquids and says "than their molar masses suggest" |
| P11 | accept | with style S6 | — |
| P12 | accept | "path" collides with the thermodynamic meaning | "how the molecules rearrange on the way from reactants to products" |
| P13 | accept | with style S10 | — |
| P14 | accept | with science S3 | — |
| P15 | accept | Sign of the work open; ideal gas law uncited | "the vapor does the work pΔV ≈ pV_m(g) = RT ... on the atmosphere (Eq. 1.x)" |
| P16 | accept | E3.1 tested three ideas; (c) duplicated E3.4 | Part (c) dropped (keys `s31-e1-3RT`, `s31-e1-U` removed) |
| P17 | accept | same as science S1 | — |
| P18 | accept | "hence" did not follow | "By the rules of the Math note, a reaction enthalpy belongs to its equation as written." |

## Build (3 flags: 2 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Handled by the pipeline (postprocess writes ° for the superscript ring) | none in the section |
| B2 | accept | Decimals not aligned | Table columns `lrrr` |
| B3 | reject | Tried: an all-math heading makes axe report `empty-table-header` (MathML-only `th` has no text for axe), a real violation, while the wrap after "(" at 320 px is readable and causes no scrolling | Kept the book's convention `$\Delta_\mathrm{vap}H$/(\si{...})`, as in Section 1.2 |

## Registry check (`work/ch03/flags_registry.json`)

N2 (methane): the section prints only the measured −890.7 and never compares it with a derived
value (see numbers N4 for the chapter-level question). N4 (fusion at 273.16 K): every use names the
triple point. N6 (glucose −2805.0 vs −2808): see numbers N3. N1, N3, N5, N7 concern 3.2 and 3.3.

## Other decisions

- **Historical image:** none added. The section tells no history that an image of an experiment
  or apparatus would teach (its only history is IUPAC's 1982 change of standard pressure).
- **Interactives:** none (rule of 2026-11-12).
- **Notation proposals** (for the Chapter 3 batch, notation.md §9; deferred to the part editor):
  Δ_trs, Δ_c, Δν_g, n_gas (writer note).
- Unused keys `s31-ch4-M`, `s31-p1-g`, `s31-w-dvapU-pct` left in the script (harmless).

## Builds and checks (after all edits)

- `compute/ch03/ch03_01.py` (python -I): runs, every `\val` key used is defined; 3 unused keys.
- `build_figures.ps1`: all figures built (ch03_01_levels unchanged, 33 text elements).
- `build_print.ps1`: `PASS ...\sandboxes\s31\book_print.pdf ua2`; no Overfull boxes, no undefined
  references. (The first four-column table was 54 pt too wide; fixed by naming the liquids
  without formulas and heading the column "Boiling point/K", the note says normal boiling point.)
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch3.S1 4 box titles, 0 leftovers.
- axe-core, FILTER `/^(Ch3\.S1|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`: 9 pages, 36 runs,
  0 violations, no overflow at 320 px. `axe.min.js` removed; my tab closed.
- `prose_stats.py`: 3,172 words (target 3,200), median sentence 22, 0 short paragraph openers,
  0.3 colons per 1,000 words, no short pairs.

## For the pipeline (not a section edit)

The postprocess maps `^\circ` on a base symbol to °, but the two bare `$^\circ$` in the
"Standard states" paragraph (the sentence naming the sign, "This book writes $^\circ$
throughout") still reach the HTML as `<sup>∘</sup>` (U+2218, ring operator).
