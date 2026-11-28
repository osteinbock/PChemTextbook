# Writer note, Section 4.2 Entropy changes in physical processes

Writer agent (Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-12. Sandbox `sandboxes/s42`.

## Files

- `sandboxes/s42/src/ch04_02.tex` (section), `ch04_02_exercises.tex` (7 exercises, 3 problems),
  `ch04_02_solutions.tex` (full worked solutions)
- `sandboxes/s42/compute/ch04/ch04_02.py` (every number; writes `compute/out/ch04_02.tex`)
- Figures: `figures/ch04_02_trouton.{pdf,svg,csv}` (Trouton plot, 17 liquids),
  `figures/ch04_02_water.{pdf,svg,csv}` (entropy of water from ice at 250 K to vapor at 400 K,
  1 atm, relative to ice at 250 K). Both rendered and inspected; labels moved twice to clear
  markers and the axes.
- Labels as the packet suggested: `eq-ch04-ent-def`, `eq-ch04-ent-iso`, `eq-ch04-ent-heat`,
  `eq-ch04-ent-trs`, plus `eq-ch04-ent-tv`, `der-ch04-ent-tv`, `ex-ch04-ent-ice`,
  `fig-ch04-ent-water`, `fig-ch04-ent-trouton`.

## Length

3,728 words (tools/prose_stats.py) against the target of 4,000 (5 pages x 800; band 3,200-4,800),
7 percent below the target. Median sentence 22 words, 0 short paragraph openers, 0.3 colons per
1,000 words, 3 "Notice that". Why below: every item of the outline row and the packet's ownership
list is covered (dS = đq_rev/T and the state-function argument, 1/T as the integrating factor shown
with two paths, isothermal expansion, free and one-step expansion with the surroundings, heating
at constant p and V with the Math note, T and V together with both limiting checks, transitions
including sublimation and transitions away from T_trs, Trouton's rule with all three kinds of
exception explained, total entropy for coffee, mixing and single-bath heating). The heating and
transition parts came out about 100 words shorter each than the packet's split because the worked
example and figure carry their numbers; I stopped rather than pad. In print the section fills about
four and a half pages.

## Boxes

Four: Derivation (T and V together), Worked example (ice from the freezer to 25 °C), Quick example
(Trouton estimate for octane), Common misconception (the cooling coffee, which answers the opener).
One Math note (the integral of dT/T, also covering dV/V). No In practice box, no historical image
(the section tells no history), no interactives.

## Registry

- **Added:** `species.C8H18.dHvap` = 34.41 kJ mol-1 at 398.8 K (n-octane, Majer and Svoboda 1985
  via the NIST WebBook phase-change page, https://webbook.nist.gov/cgi/cbook.cgi?ID=C111659&Units=SI&Mask=4,
  retrieved 2026-11-12; the WebBook's Tboil is 398.7 ± 0.5 K). Written with
  `tools/registry_json.py dump()`; the diff against `book/registry/data.json` is exactly this entry
  (12 lines). Reason: the Quick example needs a liquid that is not among the six nonpolar liquids
  that fix the Trouton value, so the estimate is a real test rather than a circular one.
- Everything else comes from the Chapter 4 registry entries listed in `work/ch04/registry_values.md`,
  plus `CO2.dHsub` (Chapter 3) for one sentence on dry ice.

## Registry numbers check (work/ch04/flags_registry.json)

- **N1 (supercooled water, heat released):** affects my problem on supercooled water. The compute
  script computes the enthalpy change of the freezing water as
  -dfusH + (Cp,l - Cp,s)(Tm - T), so the heat released (5.627 kJ mol-1 at 263.2 K) is smaller than
  dfusH, and asserts that sign. At 263.2 K (-10.0 °C, converted with the decimal rule) the total is
  +0.80 J K-1 mol-1. The numbers are computed from the registry, not copied from the notes or the
  flag (the flag's 263.15 K and 273.16 K give slightly different digits).
- N10 (misplaced unit in two notes): no effect on any value I use.
- N2, N3, N5-N9 concern Sections 4.3 and 4.4 only.

## Decisions and things I was unsure about

1. **Pressure of the transition data.** All entropies of vaporization and fusion are at 1 atm (normal
   boiling and melting points). The text says so once and gives the size of the 1 atm/1 bar
   difference for a vapor (R ln 1.01325 = 0.11 J K-1 mol-1); no ° sign on them.
2. **Water's enthalpy of fusion** is computed by Chapter 3's method at the triple point (6.007 kJ
   mol-1) and divided by the 1 atm melting point (273.152519 K from IAPWS R10, printed 273.15 K).
   The difference from dividing by 273.16 K is in the fifth digit (21.992 vs 21.991).
3. **Ice heat capacity** is taken as constant at its IAPWS value at the melting point (no other ice
   data in the registry), in the worked example (from 255 K) and in the figure (from 250 K); the
   caption says so. Real ice Cp is a few percent lower at 250 K, which changes the ice segment by
   about 0.1 J K-1 mol-1.
4. **Trouton value** is the mean of six nonpolar liquids (benzene, cyclohexane, n-hexane, toluene,
   CCl4, diethyl ether): 85.7 J K-1 mol-1, range 84.4-87.0. Diethyl ether is weakly polar; I counted
   it with the nonpolar liquids because it has no hydrogen bonds.
5. **Explanation of the low-boiling exceptions** goes through the vapor volume (R ln(Tb ratio) by the
   isothermal-expansion result), which brings N2, Ar and CH4 to 84.8, 85.4 and 83.0. This is the
   standard (Hildebrand) argument, given without the name; it reuses Eq. ent-iso and needs no new
   physics. H2 and He get one clause and the one pointer outside Chapter 4 (Chapter 23).
6. **Free and one-step expansion** are in the isothermal subsection (with the surroundings' share),
   and the last subsection treats heat-flow processes (coffee, mixing, single-bath heating). The
   Clausius inequality is not stated; one sentence points to Section 4.3.
7. **Mixing hot and cold water** appears in the text (packet listed it among the content of 4.2); the
   problems use a copper block quenched in water instead, so the text and problems do not repeat.
8. **Temperatures:** converted with half-up rounding to the input's decimals (-10.0 °C -> 263.2 K,
   80.0 °C -> 353.2 K); Python's round() would have given 263.1 K, which I caught and replaced.

## Notation to propose (notation.md §9)

- ΔS_sur, ΔS_tot (`\Delta S_\mathrm{sur}`, `\Delta S_\mathrm{tot}`), as the packet asked all four
  Chapter 4 writers to use.
- T_trs (`T_\mathrm{trs}`) for the temperature of a transition, named in words at each use
  ("the normal boiling point"); Chapter 3 is a placeholder in my sandbox, so I could not check its form.
- Δsub S appears once (dry ice); Δ_sub is already a listed process subscript.

## Builds

- Print: `build_print.ps1`, no undefined references or overfull boxes in the log; veraPDF
  `PASS ...\sandboxes\s42\book_print.pdf ua2` (final build, 2026-11-12).
- HTML: `build_html.ps1`, "Conversion complete: No obvious problems" (the usual LaTeXML
  image-size warnings only); Ch4.S2.html has 4 box titles as headings.
- axe-core (tools/axe/audit_all.js, FILTER `/^(Ch4\.S2|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  10 pages, 40 runs (320 px and 1000 px, details closed and open). First run: 0 violations, but the
  Chapter 4 solutions page (Chx1.Sx3.html) overflowed at 320 px because of long inline math chains
  in my solutions; I split them at relation and multiplication signs and set the P4.3 integral on
  four lines. Final run: 0 violations, no page wider than 320 px. axe.min.js removed afterward.
- prose_stats: 3,728 words, median sentence 22, 0 short openers, 0.3 colons per 1,000 words.

## Not done or unresolved

- No interactives (as instructed). No historical image (the section tells no history).
- Chapter 3 is a placeholder in my sandbox, so references to it are by section label only (3.1 for
  transition enthalpies, 3.3 for Kirchhoff's law and the lysozyme DSC data); the Ch. 3 equation
  numbers for Kirchhoff's law could be cited once Chapter 3 is merged.
- Lysozyme exercise uses the registry's 110 kcal/mol and 62 °C (Seelig and Seelig), the same entry
  Chapter 3 uses; if Section 3.3 prints the interlaboratory values instead, the exercise should
  switch to match.
