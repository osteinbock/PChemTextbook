# Writer note: Section 3.2 Standard enthalpies of formation

Writer agent, sprint wave 2, 2026-11-12. Sandbox `sandboxes/s32/`. Files: `src/ch03_02.tex`,
`src/ch03_02_exercises.tex`, `src/ch03_02_solutions.tex`, `compute/ch03/ch03_02.py`,
`figures/src/ch03_02_route.tex` (+ `ch03_02_values.tex` written by the script),
`figures/ch03_02_fuels.{pdf,svg,csv}`, `figures/ch03_02_route.{pdf,svg}`, one registry entry
(`registry/data.json`, `species.OH`).

## Length

2,900 words by `tools/prose_stats.py` (target 3,200, range 2,560-3,840): about 300 words, or 9%,
below the target. The outline scope is covered in both halves (formation enthalpies: definition,
reference states, the zero convention, the sum and its derivation, the table, fuels and foods per
gram, higher and lower heating values, a reactor; bond enthalpies: dissociation, atomization, mean
values derived from the table, the estimate, its error for one reaction, benzene, the phase, the
misconception). After the first draft (2,630 words) I added three pieces of real content (heat per
mole of O2 as the explanation of the oxygen trend, with acetylene as the counter-case; the weak
second C-C bond; the bond estimate for methane burned to liquid water). Further material I
considered would have repeated Section 3.1 (per mole of reaction, Hess cycles) or 3.3 (how the
values are measured), or needed values the registry lacks (densities for energy per liter, CH3
radical for the first C-H dissociation), so I stopped rather than pad.

Prose stats: median sentence 22 words, 0 short paragraph openers, 0.3 colons per 1,000 words,
1 short pair, 3.8 short sentences per 1,000 words.

## Boxes, figures, table

Four boxes, none of the same type adjacent: Derivation 3.x (the sum rule, with the methane route),
Worked example (methanol reactor, heat per metric ton and plant cooling load; Your turn: methanol
from CO2), Common misconception (breaking bonds releases energy; methane, with atomization
enthalpies, exact), Quick example (cyclohexene hydrogenation from bond enthalpies, 15% error).
No In practice box: the four-box limit was used up and the reactor carries the Worked example; the
reactor and the food values are real applications that could move into an In practice box if the
editor prefers a fifth box or drops the Quick example.

- Figure `fig-ch03-frm-route` (TikZ, levels to scale from the script): route through the elements
  versus direct combustion of methane. The degree sign is set as the text glyph `\mbox{°}`
  in this figure, because Fira Math renders `^\circ` as a tiny dot (checked by rendering).
- Figure `fig-ch03-frm-fuels` (matplotlib bar chart, CSV): energy per gram of eight fuels and
  foods, labels give the oxygen mass fraction; one message (more oxygen, less per gram; hydrogen
  leads).
- Table `tab-ch03-frm-table`: 30 standard enthalpies of formation at 298.15 K.

## Decisions to check

1. **One precision for the section.** The table prints every value rounded to 0.1 kJ/mol (the
   column needs consistent precision, `formatting.md` §8), and every later calculation (examples,
   bond enthalpies, exercises, figure) uses the printed values, so a student working from the table
   gets the book's numbers exactly. The table note says so. Consequence: the methane combustion
   enthalpy is -890.2 here, against -890.297 (-890.3) from the unrounded registry values that
   Section 3.1 may print. If the editor prefers full precision, change `F` in the script to the
   unrounded `full` dict; everything else follows.
2. **Registry flag N2 (methane from JANAF, alkanes from Pittam and Pilcher).** The text now says
   that the 0.06% gap between the computed and measured combustion enthalpy of methane "reflects the
   different evaluations behind the two numbers" and that such agreement tests the consistency of
   the table more than the method. For the bond enthalpies I use scheme B (ethane, propane, butane
   from one source set); methane's own C-H (415.9) is quoted only as the methane value and differs
   from the alkane value by 3.0 kJ/mol; the 0.4 kJ/mol source spread moves it by 0.1.
3. **Flag N5 (bond enthalpies differ from familiar tables).** Only derived values are printed, each
   with its derivation in the text; no table of "usual" mean bond enthalpies.
4. **Flag N6 (methanol vapor -202.0 against about -201 elsewhere).** The table keeps -202.0 (one
   decimal, consistent column); the Worked example prints the per-ton heat to three figures
   (2.86 GJ), which the 1 kJ/mol spread (about 1% of -91.5) supports. Glucose: energy per gram
   printed to three figures (15.6 kJ/g), within the -2805 versus -2808 spread.
5. Flags N1, N3, N4, N7 do not concern this section.
6. Ethanol, glucose and tristearin formation enthalpies are derived from measured combustion
   enthalpies (as the registry instructs); the figure then recomputes their combustion enthalpies
   from the rounded table, which reproduces the measured values within 0.3 kJ/mol (glucose
   -2804.8 against -2805.0).
7. The methanol Worked example uses methanol vapor at 298.15 K and states that the reactor runs
   hotter (pointer to Section 3.3 only). The plant size (1,000 metric tons a day) is a chosen
   condition, not a claim about real plants.
8. The claim that food labels count energy in kilocalories and the names "higher and lower heating
   value" are stated without a registry source (general knowledge, no number attached).
9. "Probably because the same strong bonds of carbon dioxide and water form in every case": a
   hedged interpretation of the near-constant heat per mole of O2 (438-484 kJ for the seven carbon
   fuels). No source; it follows from the section's own bond enthalpies.

## Registry value added (sandbox only)

- `species.OH.dHf_298_g` = 38.987 kJ/mol, hydroxyl radical, NIST-JANAF table H-038 'Hydroxyl (OH)
  H1O1(g)', row 298.15 K (https://janaf.nist.gov/tables/H-038.txt), also 38.99 on the WebBook
  (Chase 1998, "Data last reviewed in June, 1977"). Not a CODATA key value (the CODATA table has
  only OH- (aq)); no uncertainty stated. Used for the first and second O-H dissociation enthalpies
  of water (498.8 and 428.2 kJ/mol). Newer evaluations may differ by a few kJ/mol; that would not
  change the point (the two steps differ by about 70 kJ/mol). Needs copying into `book/registry`.

## Notation proposals (`notation.md` §9)

- Δ<sub>c</sub>*H*° for the standard enthalpy of combustion (`\Delta_\mathrm{c}H^\circ`), as the
  packet says 3.1 and 3.3 use.
- Δ<sub>at</sub>*H*° for the standard enthalpy of atomization (`\Delta_\mathrm{at}H^\circ`, IUPAC "at").
- Bond enthalpies have no symbol; the text names them in words ("the mean C-H bond enthalpy").
  Eq. 3.x (`eq-ch03-frm-bonds`) is written with `\text{bonds broken}` and `\text{bonds formed}`.

## Other

- Bonds are written in text mode (C--H, C=O, O=O); no triple bond appears.
- No `\tryit`, no forward pointer outside Chapter 3 except one unnumbered mention that whether a
  compound decomposes "needs the Gibbs energy, not the enthalpy alone" (no section reference).
- Section 3.1's Math note on signed sums is pointed to, not repeated.
- Labels: `eq-ch03-frm-sum` (the central relation, for Section 3.3), `eq-ch03-frm-bonds`,
  `der-ch03-frm-sum`, `ex-ch03-frm-methanol`, `fig-ch03-frm-route`, `fig-ch03-frm-fuels`,
  `tab-ch03-frm-table`; exercises `exr-ch03-frm-*`.

## Builds (final sources, 2026-11-12)

- `build_figures.ps1`: both figures built; `ch03_02_route` SVG keeps 60 text elements. Both figures
  rendered and inspected (no overlaps; the degree-sign fix above came from that look).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references or overfull
  boxes in the log. Pages of Section 3.2 rendered and checked.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch3.S2 has 4 box titles.
- axe (tools/axe/audit_all.js, FILTER `/^(Ch3\.S2|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  three rounds. Round 1 found `scrollable-region-focusable` on Ch3.S2 at 320 px and 320 px overflow
  on Ch3.S2 and the solutions page (two wide displays, one wide inline sum); round 2 left overflow
  on the solutions page (three inline sums); round 3 on the final sources: 9 pages, 36 runs,
  0 violations, no overflow at 320 px. Long displays are set as `align*`/`align` lines and inline
  chains split at relation or sign, as `formatting.md` requires.
- In the HTML the bonds read "C–H" (en dash, text), not a math minus.
- I started the `static` preview server (port 8770) because none was running, and left it running
  since other agents may be auditing on it; `axe.min.js` was removed from `html/` afterward.
