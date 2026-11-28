# Editor log: Section 3.2 Standard enthalpies of formation

Editor agent, 2026-11-12. Sandbox `sandboxes/s32/`. Files edited: `src/ch03_02.tex`,
`src/ch03_02_exercises.tex`, `src/ch03_02_solutions.tex`, `compute/ch03/ch03_02.py`,
`figures/src/ch03_02_route.tex`. Registry not touched. Sections 3.1 and 3.3 placeholders not touched.

**Rounding policy (orchestrator note; flag M3).** The section works explicitly from the rounded
table: every displayed calculation shows table entries, and the table note says that every
calculation uses the rounded values. That is the exception the chapter rule allows, and it keeps a
student's arithmetic from the table equal to the printed result. Switching to full precision would
have broken about a dozen displayed sums (octane by 0.4 kJ/mol). The one quantity Section 3.1 also
prints, the combustion enthalpy of methane, now also appears with its value from the unrounded data
(−890.3 kJ/mol) next to the table's −890.2. Tristearin's out-of-uncertainty round trip (M1) is
fixed separately.

**Historical image.** The section tells no history, so I added no image
(`figures_and_accessibility.md` §1).

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | "falls apart on standing" is a question of rate | "can decompose into its elements"; no rate hedge added |
| S2 | accept | the enthalpy of condensation is negative | "the heat that the vapor would release on condensing, 44.0 kJ per mole" |
| S3 | accept | the sign depends on the direction | "include …, subtracting it for each mole of liquid formed and adding it for each mole consumed" |
| S4 | accept | proteins do not burn to the flame's products in the body | "the energy of sugars and fats … burns them" |
| S5 | accept | sign error in a definition (same as Y11, P1) | "minus its standard enthalpy of combustion divided by its molar mass, −ΔcH°/M"; octane result printed as −47.9 kJ/g, then "releases 47.9 kJ per gram" |
| S6 | accept | the two sentences contradicted each other | "This zero follows from the definition; the convention lies in choosing the elements in their reference states as the common zero of the enthalpy scale." |
| S7 | accept | the Quick example counts only changed bonds without saying why | one sentence: bonds that survive appear in both sums and cancel |
| S8 | accept | "release" plus a negative value (same as M6, P1) | "the reaction enthalpy would be three times the value for cyclohexene, −356.4" |
| S9 | accept | a specific, true exception to a stated definition | "with rare exceptions such as phosphorus" |
| S10 | defer | methanol(g) is liquid plus saturation vaporization, about 1 kJ/mol from evaluated ideal-gas values; a new registry value is the registry agent's or the editor-in-chief's call | none (see question 1) |
| S11 | defer | OH(g) from JANAF 1977 versus ATcT; checker's value from memory, ATcT refuses automated access, so I cannot verify | none (see question 2) |
| M1 | accept | tristearin recomputed from the rounded table (−35804.5) lies outside the measured −35806.7 ± 1.8 | figure and CSV use the measured combustion enthalpies of ethanol, glucose, tristearin (their table entries were derived from them); caption says "measured directly for ethanol, glucose, and tristearin"; printed per-gram values unchanged, heat per mole of O2 for glucose 467 → 468 kJ |
| M2 | defer | same question as S10 | none |
| M3 | accept | chapter consistency of methane combustion | kept the rounded-table policy (stated in the table note, as the chapter rule allows); added the unrounded −890.3 kJ/mol beside −890.2 (new key `s32-dcH-ch4-full`) |
| M4 | accept | a mass given as an amount (same as P2) | Method: "the amount of methanol in it, n = m/M with m = 10^6 g, times −ΔrH°, because one mole of reaction makes one mole of methanol" |
| M5 | accept | difference of two kJ terms printed in kJ/mol | misconception box: "−802.2 kJ" |
| M6 | accept | merged with S2 and S8 | as S2, S8 |
| M7 | defer | thin-space grouping (86 400 s) versus commas in prose is a book-wide setting in the style files | none (see question 3) |
| Y1 | reject | the editor-in-chief keeps "Standard enthalpies of formation", the IUPAC name of the quantity (CHANGELOG 2026-11-12) | none |
| Y2 | accept | straw-man "not X but rather Y", and untrue for the fuels whose entries come from combustion (same as P5) | "These numbers come from a single short table, the same table …" |
| Y3 | accept | short emphatic sentence; one "Notice" fewer | "…whatever that requires, here 1/2 for oxygen." |
| Y4 | accept | odd wording in the analogy | "the difference in height between two peaks" |
| Y5 | accept | text and Derivation made the same argument | text keeps the two-stage picture in one sentence ("We can carry out any reaction on paper in two stages, …") and Hess's law; the state-function citation of Section 2.1 moved into the Derivation |
| Y6 | accept | 56-word sentence, two pointers to 3.1 | where-clause shortened to ν_B, signs, one pointer to Section 3.1 |
| Y7 | accept | "fall apart" suggests a spontaneous process | "are taken apart into" |
| Y8 | accept | awkward ellipsis | "passes the checks that any rule for reaction enthalpies must pass" |
| Y9 | accept | jargon (with P6) | "different data sources" |
| Y10 | accept | adjective in place of a number | "…, and Section 3.3 shows how the reaction enthalpy changes with temperature." |
| Y11 | accept | sign slip (same as S5) | as S5 |
| Y12 | accept | "the other direction" had no first direction (with P7) | "A compound that lies above its elements releases more than this pattern predicts." |
| Y13 | accept | "enthalpy it holds … comes out" and "a gram of fat stores" lean on the stored-energy picture the misconception box refutes (with P7) | "because its formation enthalpy lies 226.7 kJ/mol above graphite and hydrogen, and that difference adds to the heat of combustion"; "a gram of fat releases 2.6 times as much energy as a gram of sugar" |
| Y14 | accept | "small" in place of a number | "apart from the effect of the temperature difference (Section 3.3)" |
| Y15 | accept | digit before a spelled-out unit word | "forms 9 mol of water per mole of octane" (`\SI`) |
| Y16 | accept | ten-sentence paragraph with two ideas (with P3) | new paragraph for multiple bonds, opening with a full tying sentence (not a short opener) |
| Y17 | accept | US punctuation | "that is, two C–H bonds" |
| Y18 | accept | "nearly exact" without a number | "For butane, ten C–H and three C–C bonds give 5172.4 kJ/mol, the atomization enthalpy from the table to the last digit" (new key `s32-bu-est`, asserted equal in the script) |
| Y19 | accept | 43-word closing sentence with a vague "some tens" | split; "off by 17.5 kJ/mol for the hydrogenation of cyclohexene" |
| Y20 | accept | "which" pointed to the wrong noun | "a gap equal to the enthalpy of vaporization" |
| Y21 | accept | "we" below the voice target | via Y5 ("We can carry out …"); no other change |
| Y22 | accept | bare ν (notation.md §3) | E2 solution: ν_NO2 = +2, ν_NO = −2, ν_O2 = −1 |
| Y23 | accept | alt text 175 characters (same as B2) | as B2 |
| Y24 | accept | elliptical question | P1(c): "exceed methane in carbon dioxide released per megajoule" |
| P1 | accept | silent sign switches | as S5, S8, M4; E4 solution now starts "The energy released per gram is −ΔcH°/M" |
| P2 | accept | amount versus mass, and ν(CH3OH) = 1 (same as M4) | as M4 |
| P3 | accept | bookkeeping told, not shown | ethane step written out: (6 C–H + C–C) − (2 C–H + C–C) = 4 C–H, 2825.2 − 1173.6 = 1651.6 kJ/mol; ethylene's ΔatH° 2252.9 minus 1651.6 leaves 601.3 for C=C; C=O as half of ΔatH°(CO2, g) |
| P4 | accept | "gas-phase count of bonds" meant two different counts | "releases 88.0 kJ/mol more than methane burned to water vapor, because the two moles of water also condense" |
| P5 | accept | same as Y2 | as Y2 |
| P6 | accept | the comparison read as a test of an exact relation | "… reflects the different data sources behind the two numbers, because Eq. 3.x itself is exact. Many tabulated values … so such agreement tests the consistency of the table." (one "Notice" fewer) |
| P7 | accept | same as Y12, Y13 | as Y12, Y13 |
| P8 | accept in part | reaction not written | wrote C6H6(g) + 3 H2(g) → C6H12(g); did not add the suggested "misses by about this much" clause, because the bond count misses by 200.6 kJ/mol (P2), not by the 150.4 of the hydrogenation route |
| P9 | accept | prefix steps skipped | Worked example: 3.121e4 mol × 91.5 kJ/mol = 2.856e6 kJ = 2.86 GJ; 2.86e12 J/(86400 s) = 3.31e7 J/s = 33.1 MW; E7 solution: = 4.63e4 kJ = 46.3 MJ (new keys `s32-ex-qkJ`, `-qdayJ`, `-Pw`, `s32-e7-qkJ`) |
| P10 | accept | heat per metric ton, half the chapter's promise, was not practiced | new exercise E (`exr-ch03-frm-ammonia`): ammonia burned to NO and H2O(g) (nitric acid), ΔrH° = −906.0 kJ/mol, 13.3 GJ per metric ton of NH3, with full solution; all values from the script (`s32-e8-*`); exercises now 8 plus 2 problems |
| P11 | accept | Key idea dropped "standard" | "The standard enthalpy of any reaction follows …" |
| B1 | accept | ° in the axis label fell back to cmsy10 and read as ± | label written with a literal ° (and Unicode − and Δ) in Arial; SVG text now reads "°", PDF fonts only ArialMT and Arial-ItalicMT, PDF text "(−ΔcH°/M)" |
| B2 | accept | alt text 175 characters | "Enthalpy diagram: burning methane directly and going by way of the elements give the same enthalpy change." (107) |
| B3 | accept | 7.5 pt labels below the 8 pt minimum | fontsize=8; rendered, no overlaps |
| B4 | accept | CO2 label lacked its state | "ΔfH°(CO2, g)"; rendered, label clears the dashed arrow |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 9 | 0 | 2 |
| Numbers | 5 | 0 | 2 |
| Style | 23 | 1 | 0 |
| Pedagogy | 11 | 0 | 0 |
| Build | 4 | 0 | 0 |
| Total | 52 | 1 | 4 |

## Deferred questions for the editor-in-chief

1. **Methanol vapor (S10, M2).** The table's ΔfH°(CH3OH, g) = −202.0 kJ/mol is the liquid value
   plus the saturation enthalpy of vaporization at 298.15 K, not the ideal-gas standard value;
   JANAF and NBS give about −201. Should the registry agent add an evaluated ideal-gas value? It
   would move the Worked example (−91.5 kJ/mol, 2.86 GJ per metric ton, 33.1 MW) and its Your turn
   by about 1 percent.
2. **OH radical (S11).** The registry's ΔfH°(OH, g) = 38.987 kJ/mol is JANAF (reviewed 1977); the
   science checker recalls about 37.5 from the Active Thermochemical Tables (unverified; ATcT
   refuses automated access). Replace the source? The first and second O–H dissociation enthalpies
   of water (498.8, 428.2) would each move by about 1.5 kJ/mol; the point (they differ by about
   70) stands.
3. **Digit grouping (M7).** siunitx prints 86 400 s with a thin space, while `formatting.md` §7
   asks for commas in prose (the same example writes 1,000 metric tons). Book-wide setting in the
   style files: keep SI grouping inside `\SI`, or set `group-separator={,}`?

Also pending from the writer's note (not checker flags): notation proposals ΔcH° and ΔatH° for
`notation.md` §9, and copying `species.OH.dHf_298_g` into `book/registry`.

## Builds and checks (after editing, 2026-11-12)

- `python -I compute/ch03/ch03_02.py`: runs, all asserts pass (new: butane estimate equals the
  table's atomization enthalpy at the printed digit; unit-step exponents in range).
- `build_figures.ps1`: all figures built; `ch03_02_route` SVG 62 text elements. Both figures
  rendered and inspected: no overlaps; the fuels axis label reads "(−ΔcH°/M)/(kJ g⁻¹)" in Arial,
  no cmsy10 in the SVG or PDF.
- `build_print.ps1`: `PASS …\sandboxes\s32\book_print.pdf ua2`; no undefined references or
  overfull boxes in the log. Pages 38–41 of Section 3.2 rendered and checked.
- `build_html.ps1`: "Conversion complete: No obvious problems"; no ring operator (U+2218) in
  Ch3.S2.html; bonds read "C–H" as text.
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch3\.S2|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own browser tab): 9 pages, 36 runs, 0 violations, no overflow at 320 px. `axe.min.js` removed.
- `tools/prose_stats.py`: 2,994 words (target 3,200; range 2,560–3,840), median sentence 23,
  short paragraph openers 0, colons 0.3 per 1,000 words, short pairs 0.
