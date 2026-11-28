# Writer note: Section 7.4 Phase diagrams of binary mixtures

Writer (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-12, prompt `work/prompts/writer_common_v2.md`.
Sandbox `sandboxes/s74`.

## Files

- `sandboxes/s74/src/ch07_04.tex` (section), `ch07_04_exercises.tex` (6 exercises, 3 problems),
  `ch07_04_solutions.tex`.
- `sandboxes/s74/compute/ch07/ch07_04.py` (every number; writes `compute/out/ch07_04.tex`, 189 values).
- Figures: `figures/ch07_04_benzene_toluene.{pdf,svg,csv}` (two stacked panels, one column),
  `ch07_04_ethanol_water.{pdf,svg,csv}`, `ch07_04_eutectic.{pdf,svg,csv}`.
- Registry: two entries added to `sandboxes/s74/registry/data.json` (below).

## Length

3,045 words by `tools/prose_stats.py` (target 3,200; range 2,560–3,840), boxes included,
exercises excluded. Median sentence 20 words, no short paragraph openers, 1 colon (0.3 per 1,000),
no paragraph over six sentences, no sentence over 40 words outside display-joined fragments, no
sentence opening with a cross-reference. "hence" 1, "accordingly" 2, "notice" 0. I stayed slightly under the target because the packet's split
(about 900 + 400 + 650 + 350 + 450 + 450 words) is met and each topic is kept to its essentials as
the outline asks.

## Registry values added (writer, with sources)

1. `materials.ethanol_water.azeotrope_pressure_merriman`: azeotrope composition (mass percent water)
   and boiling temperature at eight pressures, 1451.3 to 70.0 mmHg. Source: R. W. Merriman, J. Chem.
   Soc., Trans. 103, 628–636 (1913), doi:10.1039/CT9130300628, **read through a secondary
   reproduction**, C. Simmonds, *Alcohol: Its Production, Properties, Chemistry, and Industrial
   Applications* (Macmillan, 1919), "Azeotropic Mixtures", open at chestofbooks.com. The primary
   article is behind the RSC paywall, so the table was not checked against it. The web text of the
   table is garbled; I matched the columns by the running text (760 mm: 78.15 °C, 4.4 percent water by
   weight) and by the pure-ethanol column. **The numbers checker should verify this entry**, ideally
   against the RSC page images. Used for the misconception (4.4% at 101.3 kPa, 2.7% at 26.5 kPa,
   none at 9.33 kPa), the lead (95.6% ethanol), the In practice box and P7.3. Why: the registry agent
   found no second pressure for the azeotrope (registry_values.md, "Missing or uncertain"), and the
   packet's misconception needs one.
   - Consistency: Merriman's 760 mm composition is x_ethanol 0.895; Kamihama's data bracket the
     azeotrope at 0.901–0.914. I use one source per statement (Kamihama for the figure and the mole
     fractions in the text, Merriman in mass percent for the pressure dependence), so the two never
     meet in one sentence, but a careful reader could compare them.
   - mmHg converted as the torr (101.325/760 kPa).
2. `materials.fuel_ethanol.astm_d4806_water_max` = 1.0 volume percent (ASTM D4806, as reproduced in
   the DOE/NREL *Handbook for Handling, Storing, and Dispensing E85 and Other Ethanol-Gasoline
   Blends*, February 2016, Appendix D, Table D2, p. 31; read in the PDF). The text says "the US
   standard for fuel ethanol", without the standard's number.

Not found or not added: the ethanol content of a fermentation broth (no open source I would trust in
the time; the box says "mostly water" without a number); a maximum-boiling azeotrope with numbers
(hydrogen chloride–water is named in one clause without numbers); a calcium chloride eutectic (the
road-salt exercise does without it).

## Registry check findings (work/ch07/flags_registry.json)

None affects this section's numbers. N4 (cyclohexane ΔfusH 2.68 kJ/mol has three figures, from a
compilation) concerns P7.2: I print it with three figures and the ideal eutectic to 0.1 K; the
conclusion (16 K below the measured eutectic) does not depend on the third figure. N1/N2 concern the
Lee isotherms, which I do not use.

## Decisions and deviations from the packet

- **Eutectic figure shows measured data only**, not the ideal liquidus curves the packet asked for.
  With the ideal curves the figure was crowded and carried two messages: the ideal curves miss the
  data by up to 15 K near the eutectic (the registry agent's note says so) and cut through the region
  labels. The text gives the ideal equation and two comparisons with numbers (272.25 against 272.50 K
  near pure benzene; 223.45 against 238.42 K at x = 0.349), and P7.2 computes the ideal eutectic
  (215.8 K against 232.11 K measured). The editor may prefer the packet's version.
- **Ethanol–water figure**: measured points joined by straight segments; end points are the pure
  boiling points (water 373.12 K from the WebBook row, ethanol 351.45 K from the WebBook Antoine fit).
  The azeotrope region near x = 0.8–1 is flat at this scale (the azeotrope is only 0.19 K below pure
  ethanol); I did not add an inset.
- **Benzene–toluene T–x–y at 1 atm** is computed from Raoult's law with the WebBook vapor pressures,
  ln p interpolated linearly in 1/T between registry rows (as the registry's derive note says); the
  bubble temperature is found by bisection. The worked example uses 370 K and the p–x diagram
  360 K, both registry rows, so no interpolation enters a printed input.
- Lever rule displayed as two align lines (320 px reflow).
- The phase rule: the Derivation sits right after Eq. 7.(phaserule), then its use. The fixed-pressure
  form is written F = C − P + 1 with the reason in words, as the packet asks. The number of phases is
  always "the number of phases P" at first use; I never write p and P in one equation.
- Bisection is credited to the Math note of Section 1.4 (`sec-ch01-vdw`), which already explains it;
  Section 8.4's Math note comes later.
- Partially miscible liquids: phenol–heptane (the registry's pair), tie line at 306 K by linear
  interpolation of each branch (0.137, 0.828); UCST 327.3 K at x_phenol 0.52 (two figures, the
  stored uncertainty is ±0.02). Lower critical solution temperature (triethylamine–water) in one
  clause, no number.
- Hydrogen chloride–water named as the negative-deviation case without numbers.
- In practice box: molecular sieves described as zeolites whose pores admit water but not ethanol, in
  words (no number).
- E7.? (degrees of freedom of brine with ice) says "ignoring the vapor", to keep the count unambiguous.
- No historical image (packet). No interactive.

## Builds

- Print: `build_print.ps1` final run 2026-11-12 18:00, veraPDF "PASS ... book_print.pdf ua2"; no
  undefined references from this section.
- HTML: `build_html.ps1` "Conversion complete: No obvious problems". Axe audit
  (`tools/axe/audit_all.js`, FILTER `/^(Ch7\.S4|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 13 pages,
  52 runs, 0 violations, no 320 px overflow. The first audit found two 320 px overflows (the lever-rule
  line of the worked example and the two liquidus equations in the P7.2 solution); both were split
  and the second audit is clean. `axe.min.js` removed afterward.

## Notation used (for the chapter reader's batch)

A and B upright labels, A = benzene (the more volatile) in the vapor–liquid diagrams; formula labels
for named mixtures ($x_\mathrm{C_6H_6}$) and words for phenol ($x_\mathrm{phenol}(\text{heptane-rich})$);
superscript * for pure substances ($p_\mathrm{A}^*$, $T_\mathrm{A}^*$); $z_\mathrm{A}$ for the overall
mole fraction (no confusion found; I would keep it); $n(\mathrm{l})$, $n(\mathrm{g})$; $F$, $C$, $P$ for
the phase rule. Terms: pressure–composition diagram, tie line, lever rule, temperature–composition
diagram, fractional distillation, theoretical plate, azeotrope, partially miscible, critical solution
temperature, liquidus, eutectic, phase rule, component, degrees of freedom. The Antoine coefficients
stay inside the compute script.

## Unsure

- Whether the Merriman table read from a 1919 reproduction is acceptable as a registry source without
  the primary article (see above).
- "Refineries separate benzene from toluene in exactly this way" and the molecular-sieve sentence are
  general statements without a registry source.
- Step label "4" in Figure 7.(bt)(b) sits in a narrow step; legible but tight.
