# Writer note: Section 9.1 Electrochemical cells

Writer draft, 2026-11-12. Sandbox `sandboxes/s91`. Files: `src/ch09_01.tex`,
`src/ch09_01_exercises.tex`, `src/ch09_01_solutions.tex`, `compute/ch09/ch09_01.py`,
`figures/src/ch09_01_daniell.tex` (built to `figures/ch09_01_daniell.{pdf,svg}`), sandbox
`registry/data.json` (additions below).

## Length

2,898 words by `tools/prose_stats.py` (running text and boxes; displays, the figure and its caption not
counted) against the target of 3,200 (band 2,560–3,840): 9 percent below the target. Every item of the
outline scope and of the packet's ownership row is covered; the shortfall sits mainly in the lead
(about 230 words instead of 300) and the electrode types (about 350 instead of 450), where four
half-reactions said once needed no more. I did not pad further. Median sentence 19 words, 3.5 short
sentences per 1,000 words, no short paragraph openers, 0.3 colons per 1,000 words, "hence" once,
"accordingly" twice, no "notice", "very" or "really".

## Builds

- Figures: `build_figures.ps1`, `ch09_01_daniell` PDF + SVG (41 text elements); rendered and looked at
  (two rounds: the terminal signs were moved next to the electrode tops and enlarged).
- Print: `build_print.ps1`, no undefined references; veraPDF "PASS ... book_print.pdf ua2" on the
  final build after the last edit (2026-11-13). The section prints on about two and a half pages
  (book pages 140–142 of the sandbox PDF).
- HTML: `build_html.ps1`, "Conversion complete: No obvious problems"; Ch9.S1 has 4 box titles.
- axe: FILTER `/^(Ch9\.S1|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 15 pages, 60 runs (320 and
  1000 px, details closed and open): 0 violations. The first run found 320 px overflow on Ch9.S1 (the
  aligned half-reactions, an inline Δ<sub>r</sub>*H*° chain and the *E*° fraction in the Worked
  example) and on Chx1.Sx8 (P9.3's *E*° line); fixed (gather*, split inline math, *zF* computed first);
  second run: 0 violations, no overflow. `axe.min.js` removed afterward.
- MathML: the cell-diagram bars are `<mo>|</mo>` and `<mo>‖</mo>`, so a screen reader announces
  "vertical bar" and "double vertical bar"; the first diagram is also given in words in the text, and
  the figure's long description spells it out. LaTeXML puts an invisible-times operator between "Zn"
  and "(s)" (as for every state label in the book). e⁻ is `msup(e, −)` with an upright e; ion charges
  are `msup(Zn, 2+)`; *E*° is `msup(E, ∘)`. Readable; no new command proposed.

## Structure and boxes

- Lead: the zinc strip in copper sulfate (heat), then the same reaction split into two compartments;
  Daniell's 1836 cell in two sentences (history entry added, below). No historical image (see below).
- Subsections: "Two half-reactions in two places"; "Cell diagrams"; "Four kinds of electrode";
  "Electrical work and the reaction Gibbs energy"; "Driving a reaction backward". None of the banned
  headings of packet §1 is used; "Cell diagrams" is a standard name.
- Four boxes, no two of a type adjacent: Derivation (Δ<sub>r</sub>*G* = −*zFE*), Worked example
  (Daniell cell, "How much work can a gram of zinc deliver?", Your turn the copper–silver cell),
  Common misconception (battery as a tank of charge), In practice (aluminum smelting).
- Numbered equations: `eq-ch09-cel-drg` (Δ<sub>r</sub>*G* = −*zFE*) and `eq-ch09-cel-drgstd`
  (Δ<sub>r</sub>*G*° = −*zFE*°), as the packet suggested, for 9.2 and 9.3 to cite.
- One figure, `fig-ch09-cel-daniell` (TikZ schematic, two beakers with a salt bridge; the packet
  allowed this instead of Daniell's porous pot). Voltmeter, wire, electron arrows on top; ion arrows in
  the gap between bridge and wire; all part labels below the beakers or inside the part, so no leader
  lines. Rendered and checked; needs the human schematic review.
- Forward pointers: none. Section 8.1's pointer is delivered ("a cell at zero current measures
  Δ<sub>r</sub>*G* at the composition it actually holds, and so a voltmeter can replace a table"). No
  ln *Q*, no Nernst equation, no *K* formula, no electrode potentials or hydrogen-electrode scale.
- Terms (`\term`): electrochemical cell, electrodes, half-reactions, anode, cathode, salt bridge,
  galvanic cell (voltaic named once), electrolytic cell, electrolysis, cell diagram, cell potential
  (emf named once), Faraday constant, standard cell potential. Note: `\term{electrodes}` and
  `\term{half-reactions}` are plural in the text, so their index entries are plural.

## In practice: aluminum smelting chosen

The registry had no smelter data and no Al<sub>2</sub>O<sub>3</sub> Gibbs energies above 298 K, so I
added them (below). The box computes the least voltage at 960 °C (1233 K) from JANAF
Δ<sub>f</sub>*G* of Al<sub>2</sub>O<sub>3</sub> and CO<sub>2</sub>, interpolated linearly between the
1200 K and 1300 K rows: 1.192 V, against the DOE report's 1.2 V. It notes that the 298.15 K value
would be 1.711 V (so the 298.15 K value is not used for the smelter). Then electrical energy per kg at
4.60 V and 95 percent current efficiency: 52 MJ = 14 kW h per kg (two significant figures, set by the
"about 95 percent"), between the DOE's 12.9–13.5 kW h (typical 1999 cell) and 15.4 kW h (U.S. average
1995). Gibbs share 25 percent (12.8 MJ/kg), heat 39 MJ/kg. The recycled-aluminum clause is left out
(no registry number). Chlor-alkali became E9.4 (minimum voltage 2.188 V) and P9.2 (energy balance at a
stated 3.10 V).

## Registry values added (sandbox `registry/data.json`, all with source, `added_by`, `retrieved`)

Registry check N8 confirms these were missing. Every existing entry was compared with a backup before
and after the edit: none changed. Written with `tools/registry_json.py dump()`.

| Path | Value | Source |
| --- | --- | --- |
| species.Zn.molar_mass | 65.38 g mol⁻¹ | NIST WebBook, zinc (C7440666), "Molecular weight" |
| species.Al.molar_mass | 26.9815386 g mol⁻¹ | NIST WebBook, aluminum (C7429905) |
| species.Al2O3.janaf_gibbs_table | rows 298.15, 900, 1000, 1200, 1300 K (dfH, dfG, log Kf) | NIST-JANAF table Al-096 (alpha, corundum), https://janaf.nist.gov/tables/Al-096.txt |
| materials.aluminum_smelting.cell_temperature_doe | 960 °C | DOE/ITP, "U.S. Energy Requirements for Aluminum Production" (BCS Inc., Feb. 2007), p. 27 |
| materials.aluminum_smelting.cell_reaction_voltage_doe | 1.2 V at 960 °C | same, p. 32 |
| materials.aluminum_smelting.cell_voltage_doe | 4.60 V (modern cell, ACD 4.5 cm) | same, p. 45 |
| materials.aluminum_smelting.current_efficiency_doe | about 95 percent | same, p. 26 |
| materials.aluminum_smelting.energy_dc_1999_doe | 12.9–13.5 kW h (DC) per kg | same, Table 5.1, p. 26 |
| materials.aluminum_smelting.energy_us_average_1995_doe | 15.4 kW h per kg | same, p. 25 |
| history.daniell-cell-1836 | two solutions in a ceramic jar, no hydrogen bubbles, Atlantic cable communications | Linda Hall Library, "Scientist of the Day: John Frederic Daniell" (W. B. Ashworth, March 12, 2019); paper J. F. Daniell, Phil. Trans. 126, 107–124 (1836), doi:10.1098/rstl.1836.0012, checked on Crossref (the Royal Society page refused automated access) |

Page numbers in the DOE report are the printed ones (PDF page = printed + 14). The JANAF table
Al-098 is gamma alumina; Al-096 is the alpha form I used. Note for the registry agent: a single 1999
"typical cell" value and a 1995 U.S. average are dated; a newer open source (IAI statistics) was not
read.

## Registry check (work/ch09/flags_registry.json) and how I handled it

- N2 (AgCl/Ag not in Bratsch): P9.3 (zinc–silver chloride cell) uses AgCl only through CODATA
  formation values computed in the script, never as a tabulated potential, and the solution does not
  compare it with any table. The text names the silver–silver chloride electrode only as an electrode
  type, without a potential.
- N1 (Sn sign), N3–N7: not used here. The coordinator's Sn fix is present in my sandbox registry
  after my own edit (checked).
- N8: met by the additions above.
- Measured standard cell potentials: Daniell 1.101 V (Cu²⁺/Cu 0.339 − Zn²⁺/Zn −0.762) and Cu–Ag
  0.460 V (0.7993 − 0.339, three decimals, the coarser input), Ni–Ag 1.035 V for E9.2 (0.7993 −
  (−0.236)); all Bratsch, all M^z+/M couples, so the 1 atm basis (0.17 mV) is below the printed
  digits. The text calls them "the measured standard cell potential" without naming electrode values.

## Numbers and rounding

Chapter rule followed: Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*S*° and *T*Δ<sub>r</sub>*S*° to 0.1, and
Δ<sub>r</sub>*G*° to 0.1 kJ mol⁻¹ from the printed values; *E* from the printed Δ<sub>r</sub>*G*° and
*F* = 96,485 C mol⁻¹, to 0.001 V; differences in mV (Daniell 1 mV, Cu–Ag 2 mV). *S*°(Cu²⁺) is −98 in
CODATA (integer, ±4); Δ<sub>r</sub>*S*° is still printed to 0.1, as Section 5.1 did; a numbers checker
may prefer −20 J K⁻¹ mol⁻¹ for the Daniell cell. Charge per gram of zinc 2,952 C g⁻¹ and work per gram
3.246 kJ g⁻¹ (four figures from four-figure inputs). Every number reaches the text through `\val`,
including "1 V", "1 bar" and "1 kW h" (keys `s91-V1`, `s91-p`, `s91-kwh1`).

## Unsure about / for the editors

- The heading "Electrical work and the reaction Gibbs energy" and "Driving a reaction backward" are my
  own; please check them against the four contents pages.
- E9.3 states a refining cell at 0.300 V and P9.2 a chlor-alkali cell at 3.10 V as chosen exercise
  conditions, not as sourced industrial values.
- The misconception uses a water-wheel analogy (charge is not used up; the "height" is).
- Historical image: not added. I propose Daniell's 1836 figure of his cell from *Phil. Trans.* 126
  (public domain by age) if a clean scan with a verified license is found on Wikimedia Commons; I did
  not verify one.
- Notation (for the chapter batch): cell diagrams in math mode as the packet prescribes; e⁻ upright;
  no symbols for charge or current (written in words or as *zF*Δ*ξ*); overpotential written in words.
