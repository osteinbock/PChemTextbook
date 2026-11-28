# Writer note: Section 1.1 The ideal gas

Writer, sandbox `sandboxes/s11`, 2026-11-11. Files: `src/ch01_01.tex`, `src/ch01_01_exercises.tex`,
`src/ch01_01_solutions.tex`, `compute/ch01/ch01_01.py` (writes `compute/out/ch01_01.tex` and
`figures/ch01_01_charles.{pdf,svg,csv}`), two registry additions in `registry/data.json`.

## What the section contains

- Subsections: Pressure; Temperature; The ideal gas law; Mixtures and partial pressures.
- One figure (Figure 1.1, `fig-ch01-ide-charles`): molar volume of nitrogen against Celsius
  temperature at 2, 4 and 6 bar, points from the registry's NIST reference-equation densities
  (`species.N2.low_pressure_isotherms`, 150–700 K), straight lines fitted to the points and
  extended to zero volume. The fitted zeros are −272, −270 and −269 °C, moving toward −273.15 °C
  as the pressure falls; the text says so in one sentence. This is real-gas behavior, but it is
  told only as "the meeting point approaches −273.15 °C as the pressure falls", without Z or any
  discussion of deviations (Section 1.3's territory).
- One table (Table 1.1, `tab-ch01-ide-air`): mole fractions and partial pressures of N2, O2,
  Ar and CO2 in dry air at 1 atm.
- Boxes (4): Common misconception (doubling a Celsius temperature), Quick example (molar volume
  at 273.15 K and 298.15 K, 1 bar), Worked example 1.1 (identifying a welding gas from its
  density; Your turn: mass of nitrogen in a flask), Quick example (oxygen partial pressure on
  Everest).
- Math notes (2): proportionality and inverse proportionality (with "linear is not
  proportional"); rearranging pV = nRT for one variable, with units traveling along.
- Numbered equations: `eq-ch01-ide-celsius`, `-combined` (pV/T constant), `-law` (pV = nRT),
  `-boyle` (p_i V_i = p_f V_f, as Chapter 2 needs), `-vm` (V_m^id = RT/p), `-molefrac`,
  `-partial` (p_B = y_B p), `-dalton` (p_B = n_B RT/V).
- Terms (`\term`): pressure, thermal equilibrium, gas constant, ideal gas law, equation of state,
  molar volume, ideal gas, mole fraction, partial pressure, Dalton's law. "Temperature scale"
  terms were not bolded: thermodynamic temperature and Celsius temperature are introduced in
  plain text; add `\term` if the editor wants index entries for them.
- Exercises E1.1–E1.6 (units; math skill: rearranging and deriving the combined gas law; sealed
  can heated in Celsius; breath-hold diver, Boyle; mass of air in a laboratory; heliox partial
  pressures) and problems P1.1–P1.2 (weather balloon; methane burned in a rigid vessel, total
  pressure unchanged). Full solutions, all numbers from the script.

## Registry values added (in `sandboxes/s11/registry/data.json`; merge into `book/`)

1. `standards.torr_per_atm` = 760 Torr atm⁻¹ (definition; IUPAC Green Book 3rd ed., Sec. 7.2,
   pressure conversion table, p. 233). I did not open the Green Book PDF to confirm the page;
   the registry agent cited p. 233 for the conversion table, and the definition
   1 Torr = 101325/760 Pa is standard. Please check the page number.
2. `materials.dry_air.pressure_everest_summit` = 253.0 Torr, measured on the summit (8,848 m) in
   October 1981. Source: West, Lahiri, Maret, Peters and Pizzo, J. Appl. Physiol. 54(5),
   1188–1194 (1983), doi:10.1152/jappl.1983.54.5.1188, abstract ("253.0 Torr (n = 1) at
   8,848 m"), read through NCBI E-utilities (PubMed 6863078). The same value appears in two
   other 1983 papers by West et al. The text says "measured", without names or dates.
   The entry's note records the assumption, used in the text, that the mole fraction of O2 on the
   summit equals the sea-level value (U.S. Standard Atmosphere 1976 treats the composition as
   constant to about 80 km); I did not open USSA 1976 to confirm the page.

## Symbols to propose (`spec/notation.md`)

- *M*, molar mass (Worked example 1.1, E1.5, P1.1).
- *p*<sub>B</sub>, partial pressure of species B.
- *y*<sub>B</sub> is used for the mole fraction in a gas mixture, as the packet asks; the
  notation row should read "mole fraction in a liquid, in a gas or vapor".
- *m* (mass) is used as the packet allows. *F*, *A* (force, area) are avoided; pressure is
  defined in words. *N*, *ρ* are not used.

## Things I could not follow or was unsure about

- **No In practice box.** `formatting.md` §5 lists `\begin{practice}{title}`, but neither
  `opchem-print.sty` nor `book_html.tex` / `opchemhtml.sty.ltxml` defines it, and I may not edit
  them. The Everest partial-pressure application is therefore a second Quick example. If the
  practice environment is added, that box is the natural candidate to convert.
- **Length.** `prose_stats.py` counts about 2,270 words of running prose (boxes included as it
  parses them), below the 2,560 lower end. The target is not a floor; the outline scope is
  covered, and I did not pad. The unused pages can return to the chapter.
- **Median sentence length** is 22 words (target about 18); colons 0.4 per 1,000 words; no
  real short paragraph openers remain (see Build results).
- **Forward pointers:** one explicit (Section 1.2 explains pressure and temperature
  molecularly); "the rest of this chapter measures real gases" against the ideal gas is a soft
  second one.
- **Kelvin definition:** the text says only that the triple point of water lies at 273.16 K on
  the thermodynamic scale and that R is exact because k_B and N_A are exact; it does not tell the
  2019 redefinition story (no history without a registry source).
- **Pure numbers typed:** "1 atm", "1 Torr", "1 Pa = 1 N m⁻²", "0 K", mole fractions "add up to
  1", and the stoichiometric numbers in P1.2(c) are definitions or mathematics, not data. The
  10^5 in P1.1's solution comes from the script (`s11-p1-pPa-exp`).
- **Worked example data:** the "measured" mass of argon in the bulb (3.207 g) is computed from
  the NIST reference-equation density at 300 K and 2 bar, so the 0.1% excess of the calculated
  molar mass over 39.95 g mol⁻¹ is real non-ideality, which the example states in one clause.
- `build_figures.ps1` runs every compute script in the sandbox, including Chapter 2's; their
  outputs in the sandbox were regenerated but not changed by me.

## Build results (2026-11-11, sandbox s11)

- `build_figures.ps1`: all compute scripts and TikZ figures built; Figure 1.1 rendered and
  inspected (labels clear of curves and axes after widening the axis to 560 °C).
- `build_print.ps1`: lualatex ×3 without errors or undefined references; section 1.1 fills
  about three printed pages (book pages 3–5). veraPDF:
  `PASS ...\sandboxes\s11\book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch1.S1 has 4 box titles.
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch1\.|Chx1\.Sx1)/`, i.e., the chapter page,
  all Chapter 1 pages and the Chapter 1 solutions page): first run 32 runs, 4 violations
  (`empty-table-header`: a table header cell holding only math, `$y_\mathrm{B}$`) and 320 px
  overflow on Ch1.S1 and Chx1.Sx1 (two long inline math chains). Fixed by spelling out the
  table headers ("Mole fraction, y_B") and splitting the chains; second run: 32 runs,
  **0 violations, no overflow**. The HTML of Eq. 1.1 first showed "θ/C°"; `\si{\degreeCelsius}`
  in the equation fixed it.
- `prose_stats.py`: about 2,270 words, median sentence 22 words, colons 0.4 per 1,000 words; the
  three "short openers" it lists are artifacts (a Quick example sentence with collapsed values,
  the table header row, and the table note).
