# Writer note: Section 7.2 Ideal mixtures and ideal solutions

Writer, 2026-11-12. Sandbox `sandboxes/s72`. Files: `src/ch07_02.tex`, `src/ch07_02_exercises.tex`,
`src/ch07_02_solutions.tex`, `compute/ch07/ch07_02.py` (writes `compute/out/ch07_02.tex`),
`figures/ch07_02_{mixing,raoult,deviation}.{pdf,svg,csv}`.

## Length

`tools/prose_stats.py` counts 3,371 words of running text, boxes and the table (displays and
figure captions excluded; median sentence 20 words, no short paragraph openers, 0.3 colons per
1,000 words); with the three figure captions the section is about 3,550 words against the target
of 4,000 (range 3,200–4,800). It ends below the target
because the outline's scope is covered in full and the remaining packet split was generous for
two parts: the In practice box needed about 330 words, not 500, to make its two numbers and its
consequence (plus the extension to capturing 90 percent), and the departures subsection is at its
budget. I did not add a fifth box or pad the derivations. One addition beyond the packet uses the
room: a paragraph that recovers the entropy of mixing of an ideal solution by counting
arrangements (Section 4.1's binomial coefficient and Boltzmann formula, with a Math note on
Stirling's approximation), which gives the "entropy alone" claim a molecular basis.

## Structure

Key idea; lead with the air number; "Mixing ideal gases" (Eq. mugas, nitrogen and argon numbers,
Derivation 7.x of Δ_mix G, Δ_mix S, Δ_mix H = 0, Δ_mix V = 0; Eqs. gmix and smix; Math note on
x ln x; the Section 4.2 check in one sentence; figure of Δ_mix G/nRT; trace and air numbers; least
work of separation); In practice (CO2 capture); "Raoult's law and ideal solutions" (Eq. raoult,
benzene–toluene figure, one sentence and one number on the vapor composition with a pointer to
7.4, μ_A(l) by subtracting two chemical potentials as an align, Eq. mu, ideal solution, counting
arrangements with the Stirling Math note); Common misconception; "Henry's law and ideal-dilute
solutions" (Eq. henry, solute chemical potential with the constant containing K_H and one pointer
to 7.5, table of K_H, gas solubility and temperature); Worked example (oxygen in a lake; Your turn
at 1,600 m); "How real mixtures depart from both laws" (ethanol–water figure, positive and negative
deviation, pointers to 7.5 and 7.4). Four boxes, no two of the same type adjacent.

Labels for the merged chapter: eq-ch07-idl-mugas, -gmix, -smix, -raoult, -mu, -henry;
der-ch07-idl-gmix; fig-ch07-idl-mixing, -raoult, -deviation; tab-ch07-idl-henry;
ex-ch07-idl-oxygen; exercises exr-ch07-idl-nitrox, -airterms, -benzene, -co2lake, -diver,
-concentrator; problems exr-ch07-idl-duhem, -impurity, -oxygentemp.

## Registry

Read `work/ch07/registry_values.md` and the final `work/ch07/flags_registry.json` in full.

Values I added to the sandbox registry (`sandboxes/s72/registry/data.json`, both pages opened and
read by me; written with `tools/registry_json.py dump`, diff = only the two additions):

1. `species.O2.dissolved_solubility_benson_krause`: the Benson–Krause equation for the oxygen
   solubility of fresh water under water-saturated air at 1 atm (mg/L), five coefficients. Source:
   USGS Office of Water Quality Technical Memorandum 2011.03 (July 13, 2011), Attachment, Eq. 7,
   p. A4, https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf (original: Benson
   and Krause, Limnol. Oceanogr. 25, 662 (1980) and 29, 620 (1984)). Used as the measured value
   the Henry's-law estimate is tested against (8.26 mg/L at 25 °C; 11.3 and 7.56 mg/L at 10.0 and
   30.0 °C).
2. `materials.power_plant_flue_gas` (new materials key with `_name`): `co2_fraction_coal_boiler`
   [0.12, 0.14] and `co2_fraction_gas_turbine` [0.03, 0.04], mole fractions (% by volume, dry).
   Source: IPCC Special Report on Carbon Dioxide Capture and Storage (2005), Chapter 2, Table 2.1,
   p. 79, https://www.ipcc.ch/site/assets/uploads/2018/03/srccs_chapter2-1.pdf. Used in the In
   practice box.

Both need the orchestrator's merge into `book/registry/data.json` and the registry check.

How I handled the registry checker's findings that touch this section:
- **N1** (Lee et al. uncertainty at 353.15 K is 0.3–0.5 kPa, not 0.2–0.3): the figure compares
  Lee's 353.15 K total pressures with the Raoult line through the WebBook end points. The largest
  departure is 2.4 percent (1.25 kPa at x = 0.207), partly because the WebBook pure-component
  pressures lie 0.6 and 1 percent above Lee's own end points. The script rounds the largest
  departure up and the text says "within 3 percent" (`s72-bt-maxdev-pct`), so the claim holds
  without leaning on the stated uncertainty.
- **N2** (no WebBook rows near 333.15 K): I use only the 353.15 K isotherm, where the WebBook rows
  at 352.5 and 355 K bracket the temperature (interpolation across 2.5 K).
- N3–N5 do not concern this section.

Henry's law constants: Sander gives Hscp (mol m-3 Pa-1) to two significant figures; the script
converts to K_H = c_w/Hscp with c_w at 298.15 K (registry note), prints K_H to two figures, and
every answer derived from it to two figures. The text says once that tables use the inverse form
and prints no second symbol. Temperature dependence (P3, the diver exercise at 37 °C, and the
"releases about 12 kJ/mol" sentence) uses Sander's B, written as a number in kelvin, never as a
symbol (B is the virial coefficient).

## Decisions and things I was unsure about

1. **Second figure (deviations).** The registry holds no isothermal partial pressures of a
   nonideal pair; the chapter's ethanol–water set (Kamihama) is isobaric at 101.3 kPa, with the
   boiling temperature running from 351 to 368 K. I plot each component's partial pressure
   (y p) divided by the pure liquid's vapor pressure at the boiling temperature of that point
   (ethanol: WebBook Antoine fit, valid to 366.63 K, so the most dilute point at 368.18 K is a
   1.5 K extrapolation; water: IAPWS-95 curve). On this scale Raoult's law is the diagonal and the
   data are still "shown, named, not quantified". The ratio is in effect x γ, the activity, but the
   text never names it (7.5's topic). The Henry lines go through the origin and the most dilute
   point of each component (slopes 5.3 and 2.5); the most dilute ethanol point carries a large
   ThermoML uncertainty (0.056 in y), so the slope is approximate, and the text says "about". An
   isothermal ethanol–water set at 298.15 K would make a cleaner figure if the registry agent can
   find an open one.
2. **Why ethanol–water deviates.** The packet's explanation (weaker A–B attractions) is the
   simplest picture, but ethanol–water mixing is exothermic at room temperature over much of the
   range, so the positive deviation there is not an enthalpy effect. The text gives the simple
   picture with "In the simplest picture" and then says candidly that it is not the whole story
   for ethanol and water. I did not add a number for the heat of mixing (none in the registry).
   Acetone–chloroform is named as the negative-deviation example without a number (no registry
   data); a science checker may want a source or a number.
3. **The vapor-composition number** (0.72 benzene over the equimolar liquid) is the one sentence
   the packet allows, with a pointer to 7.4.
4. **In practice box** goes beyond the packet in one paragraph: the least work averaged over
   capturing 90 percent of the CO2 of a 13 percent flue gas (6.8 kJ/mol, from Δ_mix G before and
   after; the first moles 5.1, the last 10 kJ/mol). The 13 percent is the middle of the IPCC range
   and 90 percent is a chosen capture fraction, both stated in the script.
5. **Temperatures.** 298.15 K is printed where the chosen standard temperature or the Henry's-law
   data temperature is meant (gas mixing, In practice, exercises). The lake water is "25 °C
   (298 K)". P3 prints 10.0 °C (283.2 K) and 30.0 °C (303.2 K) and computes the estimate at the
   printed kelvin values; the measured values use t + 273.15 (difference negligible).
6. **Exercise context with a pressure I chose**: the diver's total pressure (4.00 bar) and the
   nitrox mole fraction (0.320) are inputs set in the script, not data. The diver exercise treats
   plasma as water with c_w at 298.15 K and the lung gas as dry air; both simplifications are
   stated in the question.
7. The packet's suggested soft-drink exercise needs a cited bottling pressure, which I did not
   find in the registry; I replaced it by CO2 in lake water in the 1970s and 2025 (the 1970s value
   from the standard composition of dry air), which also shows that the rise does not depend on
   K_H.
8. "Problem" cross-reference: the text cites the Gibbs–Duhem problem as `(\ref{exr-ch07-idl-duhem})`,
   which prints as P7.n.
9. Section 5.4's cited labels (`eq-ch05-fug-muid`, `eq-ch05-fug-f`) and those of 5.1, 5.3, 4.1,
   4.2, 1.1 all exist in the sandbox; Chapter 6 and Sections 7.1, 7.3–7.5 are cited by section
   label only.

## Notation used that is not in notation.md (for the chapter batch)

Species labels A and B upright (A solvent or first component); J as a running label in sums
(Σ_J y_J ln y_J) and in the deviation figure's axis (p_J/p_J*); superscript * for a pure substance
(p_A*, μ_A*(l)); K_H in bar in the form p_B = K_H x_B; formula labels for named species
(x_C6H6, p_O2, y_N2). Antoine coefficients stay inside the script. No new symbols beyond the
packet's list.

## Builds (final, 2026-11-12 about 18:10)

- `build_figures.ps1`: all compute scripts run; three figures rendered and inspected (labels moved
  twice to clear the curves).
- `build_print.ps1`: lualatex three passes, no undefined references or overfull boxes from this
  section; veraPDF `PASS ... book_print.pdf ua2`. Pages 96–101 and the solutions page inspected.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe (tools/axe/audit_all.js, FILTER `/^(Ch7\.S2|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  13 pages, 52 runs, 0 violations, 0 pages wider than 320 px. The first audit found three pages
  wider than 320 px (two wide derivation displays, the worked-example display, a long inline formula
  in P7.3 and two in the E7.1 solution); all were split and the final audit is clean. axe.min.js
  removed from html/ afterward.
- Gotcha logged for others: a `\val` value with a thousands comma inside `\SI{}` prints as a
  decimal (1,600 m became "1.600 m"); the key now holds 1600.
