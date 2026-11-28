# Editor log: Section 1.1 The ideal gas

Editor, sandbox `sandboxes/s11`, 2026-11-11. Files edited: `src/ch01_01.tex`,
`src/ch01_01_solutions.tex`, `compute/ch01/ch01_01.py`, `registry/data.json` (the writer's
`torr_per_atm` entry only). Flag ids carry the checker's prefix (sci-, num-, sty-, ped-, bld-),
because the science and style files both use S1, S2, ….

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| sci-S1 | accept | 24.8 L is RT/p, not the real CO2 volume (24.7 L at 298 K) | Lead now uses the registry's NIST densities of H2 and CO2 at 300 K and 1 bar; both round to 25 L (script asserts it); text "each fills about 25 L" |
| sci-S2 | accept | Uniform pressure contradicts the air-column and Everest passages without a condition | "In a gas at rest in a container of laboratory size the pressure has the same value throughout" |
| sci-S3 | accept | Paragraph promised the three laws but recovered p ∝ T instead of Avogadro's law | First sentence "contains the gas laws of general chemistry as special cases"; Avogadro case V = (RT/p)n added; p ∝ T kept as a further case |
| sci-S4 | accept | Plotted lines meet zero volume at −272 to −269 °C, not exactly at 0 K | Caption: "grows nearly in proportion" |
| sci-S5 | accept | Equal response holds only at low pressure | "because at low pressure they all respond …" |
| sci-S6 | accept | What matters is the zero of the scale, not the unit | "only on a scale that starts at absolute zero" |
| sci-S7 | accept | Alveolar pO2 is lower than the dry-air value | "it is the oxygen partial pressure, not the total pressure, that drives …" |
| sci-S8 | accept | Bourdon tube is not spring-loaded; manometers read a height | "measure the bending of a diaphragm or of a curved metal tube, or the height of a liquid column" |
| sci-S9 | accept | Table CO2 partial pressure not reproducible from printed y (same as num-N5) | Script computes every printed p_B from the printed (rounded) y_B; CO2 now 0.000432, N2 0.7911 |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| num-N1 | accept | Same as sci-S1 | See sci-S1 |
| num-N2 | accept | "About" paired with the exact 1.01325 bar | New key `s11-atm-bar-r` (1.0); "about 1.0 bar" |
| num-N3 | accept | 20.0 °C + 273.15 is known to tenths (addition rule, formatting.md §7) | Misconception and E3 temperatures to one decimal, halves rounded up: 293.2, 313.2, 586.3 K, 313.2 °C; 298.2, 323.2 K. Ratios unchanged |
| num-N4 | accept | P2(a) printed partial pressures (0.416 + 1.25) did not add to 1.66 | p_CH4 and p_O2 in P2(a) printed to four figures (0.4157, 1.247); total stays 1.66 bar |
| num-N5 | accept | Same as sci-S9 | See sci-S9 |
| num-N6 | accept | RT 22.711 / 1 bar printed as 22.71 | Quick example molar volumes to five figures (22.711, 24.790 L mol−1) |
| num-N7 | accept | n not reproducible from the printed RT | `s11-ex-n` computed from the printed RT (0.080183 mol); M unchanged (40.00) |
| num-N8 | accept | Source location conflated two pages | Registry source now cites Sec. 7.2, p. 138 for the definition and p. 233 for the conversion table (page numbers from the checker; I did not open the Green Book) |
| num-N9 | accept | Pressures typed into the alt text and long description | Strings built from FIG_P |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| sty-S1 | accept | "Avogadro's principle" is the Atkins term; US general chemistry says Avogadro's law | "Avogadro's law" at both places |
| sty-S2 | accept | Charles's and Boyle's laws stated twice; dangling "which is Charles's law" | Reordered sentence ("…, and this proportionality is Charles's law"); the gas-law list shortened to names with conditions in parentheses |
| sty-S3 | accept | "Step" is odd; one-kelvin sentence repeated the idea | "uses a degree of the same size as the kelvin"; sentence deleted |
| sty-S4 | accept | A pressure is not a weight; mechanical "large, because" chain | "This pressure equals the weight of the air above each square meter of ground, a mass of 10.3 metric tons." |
| sty-S5 | accept | "rather" without the "not X" half | Semicolon version as suggested |
| sty-S6 | accept | Dangling participle | "When we substitute …" |
| sty-S7 | accept | Same as sci-S3 | See sci-S3 |
| sty-S8 | accept | 46-word sentence with two ideas | Sentence ends at the display; sum rule is its own sentence (with ped-P11) |
| sty-S9 | reject | 43 words is within "about 40"; one idea, reads well | none |
| sty-S10 | accept | Six numbers in one claim | "meet the temperature axis between −269 °C at 6 bar and −272 °C at 2 bar" |
| sty-S11 | accept | Loose wording | "a small unit for gas pressures" |
| sty-S12 | accept | Imperative in running derivation | "We take the gas …" |
| sty-S13 | accept | Caption must say "computed"; "lines are straight lines" | "computed from the reference equation of state …; the lines are straight-line fits to the points, extended to zero volume" |
| sty-S14 | reject | The climber sentence contrasts partial pressure with mole fraction, a different point from total pressure; the suggested "a third" would be a hand-typed number | none |
| sty-S15 | accept | Molar volume glossed at first use, bolded later | `\term{molar volume}` moved to the first use (Figure 1.1 sentence); later sentence "gives the molar volume V_m = V/n" |
| sty-S16 | accept | Dalton sentence close to a commercial text's wording | "Each component of an ideal gas mixture hence exerts the pressure it would have alone in the same volume and at the same temperature, and these pressures add up to the total." |
| sty-S17 | accept | Awkward stoichiometry | "Each mole of methane consumes two moles of oxygen and forms one mole of carbon dioxide and two moles of water." |
| sty-S18 | accept | Same as num-N2 | See num-N2 |
| sty-S19 | reject | Earlier rearrangements now name their operation in place (ped-P2, ped-P3, "multiplying both sides"); the packet puts the Math note at pV = nRT, where the unit check first matters, and moving it would separate it from its example | none |
| sty-S20 | reject | Every value in both columns starts with "0.", so left alignment already aligns the decimal points | none |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| ped-P1 | accept | First quantity-calculus equation, no Chapter 0 | One sentence after Eq. 1.1: dividing a quantity by its unit leaves a pure number; same form labels table columns and axes |
| ped-P2 | accept | Misconception and E1.3 need T from θ | "Adding 273.15 to both sides gives the reverse conversion, T/K = θ/°C + 273.15" |
| ped-P3 | accept | Skipped algebra in the Boyle step | "Because pV stays constant by Boyle's law, p_f times the new volume equals p_iV_i, and dividing both sides by p_f gives …" |
| ped-P4 | accept | "Ideal gas" used before its definition | Limiting-law paragraph (with the `\term{ideal gas}` definition) moved before the molar-volume paragraph |
| ped-P5 | accept | Packet assigns temperature-scale terms to 1.1 | `\term` on absolute zero, thermodynamic temperature, Celsius temperature |
| ped-P6 | accept | Origin of 100 J per liter-bar not shown | "A liter is 10^−3 m^3, so one liter-bar equals 100,000 Pa × 10^−3 m^3, or 100 J, and dividing R by 100 J per liter-bar gives …" (exponent via `s11-litre-exp`) |
| ped-P7 | accept | k_B not a prerequisite | "the Boltzmann constant k_B, which is the gas constant per molecule" |
| ped-P8 | accept | Title promised density | Retitled "Identifying a gas by weighing a known volume" |
| ped-P9 | accept | "Other gases approach that same temperature" had no number | Argon at 2 bar from the registry's NIST isotherms, same fit: −271 °C (`s11-fit-ar-2`) |
| ped-P10 | accept | Same as sci-S2 | See sci-S2 |
| ped-P11 | accept | First summation sign, step skipped | Σp_B = Σy_B p = pΣy_B = p, naming the common factor |
| ped-P12 | accept | Unannounced switch to kmol | "n = pV/(RT) = 2,073 mol, or 2.073 kmol" |
| ped-P13 | accept | Same as sci-S1 | See sci-S1 |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| bld-B1 | accept | Line ends nearly touch the direct labels | Labels start at +32 °C instead of +22 °C; rendered and checked |
| bld-B2 | accept | Zero-volume reference line was solid | Dotted, as the 0 K line |
| bld-B3 | accept | Underfull box in the first Quick example | Sentence reordered so the R value comes at the end: "The product RT at 273.15 K is …, using R = …" |

## Counts

| Checker | Accept | Reject | Defer |
| --- | --- | --- | --- |
| Science | 9 | 0 | 0 |
| Numbers | 9 | 0 | 0 |
| Style | 16 | 4 | 0 |
| Pedagogy | 13 | 0 | 0 |
| Build | 3 | 0 | 0 |

## Build after editing (2026-11-11)

- Compute script rerun; Figure 1.1 rendered and inspected (labels clear of the lines).
- `build_figures.ps1` OK. `build_print.ps1`: `PASS ...\sandboxes\s11\book_print.pdf ua2`; no
  undefined references, no underfull boxes left in Section 1.1 (the Quick example needed a second
  rewording: "With R in liter-bar units, the product RT at 273.15 K is …").
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe-core (`audit_all.js`, 8 pages: Ch1, Ch1.S1, Ch1.Sx1–2, Chx1, Chx1.Sx1–2, idx): 32 runs,
  0 violations, no overflow at 320 px.
- prose_stats: 2,347 words, median sentence 22, short sentences 3.0 per 1k, colons 0.4 per 1k,
  2 short openers (both table artifacts: header row and table note), 0 short pairs.

## Questions for the editor-in-chief (from the writer's note, not from flags)

1. `\begin{practice}` (In practice box) is listed in formatting.md §5 but not defined in the
   style files; the Everest application is a second Quick example until it exists.
2. Notation proposals: *M* (molar mass), *p*<sub>B</sub> (partial pressure), and the
   *y*<sub>B</sub> row to read "mole fraction in a liquid, in a gas or vapor".
3. Convention for converted temperatures (num-N3): I applied the addition rule (20.0 °C →
   293.2 K). If the book prefers 293.15 K throughout, the chapter should decide once.
