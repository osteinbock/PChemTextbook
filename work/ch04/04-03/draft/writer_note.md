# Writer note: Section 4.3 Heat engines and the Carnot cycle

Writer agent, 2026-11-12. Sandbox `sandboxes/s43/`. Files: `src/ch04_03.tex`,
`src/ch04_03_exercises.tex`, `src/ch04_03_solutions.tex`, `compute/ch04/ch04_03.py` (writes
`compute/out/ch04_03.tex`, `figures/ch04_03_cycle.{pdf,svg,csv}`, `figures/src/ch04_03_values.tex`),
`figures/src/ch04_03_flows.tex` (TikZ), `figures/thirdparty/carnot_reflexions_plate_1824.jpg`;
registry additions in `registry/data.json` (history) and `registry/images.json`.

## Length

About 3,060 words of printed text (section body, boxes and captions; alt text, long descriptions,
exercises and solutions not counted; my own count with LaTeX and display math stripped).
`tools/prose_stats.py` counts 2,626 (it drops figures, displays and short fragments). Target
5 × 800 = 4,000; the band is 3,200–4,800, so the section ends about 140 words below the lower edge.
In the print build it fills about 5 pages of the PDF (pp. 40–45, shared with the chapter opener
and the 4.4 placeholder), with three figures, one of them a full-column historical plate.

Why below the target: the scope of the outline row and the packet (engines and efficiency; Carnot
cycle with Derivation and Math notes; why no engine does better; Kelvin and Clausius statements and
their equivalence; Clausius inequality with a worked irreversible case; refrigerators and heat
pumps; a real plant and real heat pumps against their limits; Carnot's history and plate) is covered
in full. The packet's split put 1,100 words on the Carnot cycle; the cycle, its numbers, the
Derivation and both Math notes came to about 1,000 without padding. I added content rather than
words where it taught something (the steam loop in hardware, why the cold body is needed, why
the adiabats keep the cycle reversible, the engine-independent entropy view of the Carnot result,
Thomson's temperature scale, the cost of a temperature gap, which lever moves the limit more, the
one-step expansion under the Clausius inequality, how a refrigerator loop works). Further text
would repeat. The unused pages go back to the chapter.

## Boxes, figures, Math notes

- Boxes (4): Derivation (efficiency of the ideal-gas Carnot cycle), Common misconception (worded as
  the packet suggested), Worked example (NETL coal plant, Your turn with the cooling-water inlet
  temperature), In practice (heat pumps, Fraunhofer field trial). No two of a type in a row.
- Math notes (2): cyclic integrals (builds on 2.1's note, which already introduced the circle on
  the integral sign and wrote ∮dU = 0; mine adds ∮dS = 0 and ∮đw ≠ 0, with the cycle's net work);
  the log of an inverted ratio and equal powers of ratios (one sentence, before the Derivation,
  not inside it: a mathnote inside a derivation box is untested in LaTeXML). The chapter reader
  may remove a duplicate if 4.1 or 4.2 explains ln(a/b) = −ln(b/a) as well.
- Figures (3):
  1. `fig-ch04-car-flows` (TikZ, adapted from the build test's heat_engine.tex): (a) the NETL plant
     (40/60 percent), (b) an air-source heat pump at the measured SPF 3.1 (32/68 percent per unit
     of heat delivered). Arrow widths and every label from the compute script through
     `ch04_03_values.tex`; build-test numbers (823 K, 303 K) not used. Rendered and checked.
  2. `fig-ch04-car-cycle` (matplotlib, not TikZ): the Carnot cycle of 1.00 mol of monatomic ideal
     gas, 600 K and 300 K, V1 = 5.00 L, V2 = 15.0 L, with states 1–4, direction arrows, the
     enclosed area shaded. I used matplotlib because the curves are a function plot with real
     numbers that the text and Derivation use, which also gives the CSV the spec asks for data
     plots. The first trial (500 K/300 K, V2/V1 = 2) gave a cycle too thin to read; the wider
     temperature ratio fixed it. The leader line from the "net work" label crosses the hot
     isotherm once (it has to leave the shaded area); no label sits on a curve.
  3. `fig-ch04-car-plate` (historical image, `\figphoto`): the folding plate of the 1824
     *Réflexions* (Figs. 1–5; Fig. 1 is the cylinder with bodies A and B). See below.

## Historical image

`figures/thirdparty/carnot_reflexions_plate_1824.jpg`, from the Wikimedia Commons scan of the 1824
first edition (`File:Sadi_Carnot_-_Reflexions_sur_la_puissance_motrice_du_feu,_1824.djvu`), page
132, which the file history says was added from the BnF copy. License read on the file page:
Public domain, Creative Commons Public Domain Mark 1.0 (published 1824, author died 1832). Looked
at in full: no watermark or stamp; faint show-through of text and the plate's fold, not touching
the drawings. Cropped to the drawn area (crop box in `images.json`). Commons also has a small
upload of Fig. 1 alone (`File:Carnot_engine.jpg`, 329 × 721 px, PD-Art tags but missing the
license parameter); I did not use it.

## Registry values added (sandbox `registry/data.json`, `history` section)

All from pages read on 2026-11-12, with quotes in the entries:
- `carnot-questions` (the two questions of the *Réflexions*; efficiency independent of the working
  substance), `carnot-caloric` (caloric as a weightless fluid), `carnot-clapeyron` (Clapeyron's
  1834 reformulation; ideas taken up by Clausius and Thomson): MacTutor biography of Sadi Carnot.
- `thomson-kelvin` (Thomson made Baron Kelvin in 1892) and `thomson-scale-1848` (absolute
  temperature scale based on Carnot's theory, 1848): MacTutor biography of William Thomson.
- `carnot-plate-1824` (content of Fig. 1: cylinder abcd, piston cd, bodies A and B at constant
  temperatures, A the hotter): the book's own text on French Wikisource; one folding plate:
  University of Liège catalog record.
- `registry/images.json`: the plate, with file page, original URL, license, crop and checks.

No numerical data values were added; every number comes from existing registry entries.

## Registry numbers check (`work/ch04/flags_registry.json`) and this section

- N3: handled in the compute script. 593 °C is printed as 866 K; the Carnot limit as 64.0% (three
  figures); the condenser saturation temperature as 311.5 K (the 50.8 mmHg pressure fixes T to
  about 0.02 K). The printed temperatures reproduce the full-precision limit (asserted).
- N2 (gauge pressure): the main-steam pressure is not used.
- N9 (EIA basis unknown): the fleet efficiencies appear only as fleet averages (lead paragraph;
  one sentence saying the average coal plant falls further below the reference plant's limit,
  which holds whether EIA is on an HHV or LHV basis). The methane problem (`exr-ch04-car-methane`) states its assumption
  and its solution says the basis is not given.
- N8 (no refrigerator COP): no measured refrigerator COP is quoted; the freezer appears only with
  its Carnot limit at chosen temperatures.
- N1, N4–N7, N10 concern other sections.

## Values I chose (not measurements), all set once in the compute script

Ideal-gas cycle (1.00 mol monatomic, 600 K/300 K, 5.00 L to 15.0 L); the temperature-gap case
(gas at 500 K); the one-step expansion (1.00 mol, 300 K, volume doubled); freezer −18 °C in a
22 °C kitchen; heat pump delivering at 35 °C from 0 °C air or 10 °C ground (the Fraunhofer page
gives no temperatures, as the registry note says; the text says "if the heat is delivered at …");
the 10 K steps of the lever comparison; exercise data.

## Notation proposals (for notation.md §9)

- *T*<sub>hot</sub>, *T*<sub>cold</sub>, *q*<sub>hot</sub>, *q*<sub>cold</sub> (packet forms;
  *q*<sub>cold</sub> < 0 for an engine).
- *η* for efficiency, *η* = −*w*/*q*<sub>hot</sub>; collision row with viscosity (Part II).
- COP, upright (`\mathrm{COP}`), with words saying which device: refrigerator COP =
  *q*<sub>cold</sub>/*w*, heat-pump COP = −*q*<sub>hot</sub>/*w*. The two limits are numbered
  separately (`eq-ch04-car-cop-ref`, `eq-ch04-car-cop-hp`) so no subscripted COP is needed.
- *T*<sub>sur</sub> for the temperature of the surroundings in the Clausius inequality.
- States 1–4 of the cycle as subscripts (*V*<sub>1</sub> … *V*<sub>4</sub>).
- I avoided a separate symbol for the Carnot efficiency; the text writes 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub>.

## Labels for Chapter 5

`eq-ch04-car-eta` (η = 1 − T_cold/T_hot), `eq-ch04-car-clausius` (dS ≥ đq/T_sur), also
`eq-ch04-car-eff`, `eq-ch04-car-firstlaw`, `eq-ch04-car-cop-ref`, `eq-ch04-car-cop-hp`,
`der-ch04-car-eta`, `ex-ch04-car-plant`, figures `fig-ch04-car-flows`, `-cycle`, `-plate`.

## Things I was unsure about

- Cross-section claims I rely on: 4.1 gives ΔS_sur = q_sur/T for surroundings that keep their
  temperature and ΔS_tot ≥ 0, and says heat across a finite temperature difference is
  irreversible (I cite 4.1 for that in the adiabats paragraph); 4.2 gives dS = đq_rev/T and the
  isothermal ΔS = nR ln(V_f/V_i) (cited in the one-step expansion). If 4.1 does not say the
  "finite difference is irreversible" part, the citation there should change to Section 2.2.
- The thermodynamic temperature paragraph says the thermodynamic temperature "can be defined" by
  the Carnot ratio. Section 1.1 introduces T only operationally (kelvin, triple point). The chapter
  reader may want this softened or moved.
- The Example says part of the gap to the limit arises before the steam (flue-gas losses); this
  is standard but carries no registry number (NETL gives a boiler efficiency in its report, not in
  the registry).
- A slider for T_cold/T_hot remains a good later interactive (not added, per the sprint rule).
- `\oint`: renders in print (TeX Gyre Termes Math) and in HTML as `<mo>∮</mo>` (U+222E, which
  screen readers announce as "contour integral"), with the LaTeX in `alttext`. Fine as is.

## Builds (sandbox s43, 2026-11-12)

- `build_figures.ps1`: all compute scripts and TikZ figures; `ch04_03_flows` PDF + SVG (27 text
  elements); `ch04_03_cycle` PDF, SVG, CSV from matplotlib. Both rendered and inspected.
- `build_print.ps1`: lualatex ×3, no undefined references; veraPDF `PASS … book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems" (an earlier version of the methane
  solution with a bracket split across math pieces gave two MathParser warnings; rewritten).
- axe-core 4.14 (`tools/axe/audit_all.js`, FILTER `/^(Ch4\.S3|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  10 pages × 320/1000 px × details closed/open = 40 runs): 0 violations in every run. The 320 px
  reflow check first flagged three displays (a Derivation line, the methane solution, the
  Example's limit line); each was split at its relation signs. Final run on the final HTML:
  `{"pages":10,"runs":40,"viol":[],"overflow":[]}`. axe.min.js removed afterward.
