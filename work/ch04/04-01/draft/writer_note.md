# Writer note: Section 4.1 Spontaneous change and the dispersal of energy

Writer, Chapter 4 wave, 2026-11-12. Sandbox `sandboxes/s41`.

## Files

- `src/ch04_01.tex` (section), `src/ch04_01_exercises.tex` (7 exercises, 2 problems),
  `src/ch04_01_solutions.tex` (full worked solutions)
- `compute/ch04/ch04_01.py` writes `compute/out/ch04_01.tex` (all `\val{s41-...}`),
  `figures/ch04_01_microstates.{pdf,svg,csv}` and `figures/src/ch04_01_values.tex`
- `figures/src/ch04_01_arrangements.tex` (TikZ; arrangements and counts from the values file)

## Length

prose_stats: **3,879** words (97 percent) against the target of 4,000 (5 pages x 800), median sentence
22 words, 0 short paragraph openers, 1 colon (0.3 per 1,000 words). Slightly below the target
because the packet's scope is covered and the remaining items belong to neighbors: the entropy
of a cooling cup over its whole cooling, the heat route to nR ln 2 and Trouton (4.2), engines
(4.3), absolute and reaction entropies (4.4). I did not add history or a second worked example
to fill space.

## Structure

Lead (valve between two flasks; one chance in 10^(1.81 x 10^23) for a mole); The direction of
change (examples, `\term{spontaneous change}`, equilibrium end point, not fast, energy is not the
criterion: melting ice, KCl dissolving, free expansion with q = w = 0); Counting microstates
(four molecules, `\term{microstate}`, `\term{macrostate}`, Math note on counting, binomial
coefficient, equal probabilities, table for N = 4, 10, 100, 1000, figure of the narrowing, the
mole, "not drawn into the empty space but rather ..."; energy dispersal in words with the
Maxwell–Boltzmann picture); Entropy (`\term{entropy}`, S = k_B ln W, state function, S = 0 for
W = 1 with a pointer to 4.4, Math note on logarithms, additivity, Derivation of nR ln 2,
Common misconception on disorder); The entropy of the surroundings (dS_sur = -q/T with the plain
words argument for 1/T, dS_sur = -dH/T, Quick example on methane, KCl sign); The second law
(`\term{second law of thermodynamics}`, Eq. dS_tot >= 0, reversible equality, dS_tot =
dS - dH/T at constant T and p as the bridge to Chapter 5 without naming G, free expansion,
fluctuations for ten molecules); Heat flows from hot to cold (Eq. for two large bodies, limit
to reversible transfer, Worked example: the first 1.00 kJ leaving the coffee, with a check that
the coffee cools by only 0.96 K; Your turn with ice water).

Boxes: Derivation, Common misconception, Quick example, Worked example (four, none adjacent of
the same type). No In practice, no Look back, no interactive element.

Labels for the neighbors (as the packet suggested): `eq-ch04-spo-boltzmann` (S = k_B ln W),
`eq-ch04-spo-sur` (dS_sur = -q/T), `eq-ch04-spo-tot` (dS_tot = dS + dS_sur >= 0). Also
`eq-ch04-spo-sur-h` (dS_sur = -dH/T), `eq-ch04-spo-double` (dS = nR ln 2, from counting; for
4.2 to cite), `eq-ch04-spo-binom`, `eq-ch04-spo-hotcold`; `der-ch04-spo-double`,
`ex-ch04-spo-coffee`, `fig-ch04-spo-four`, `fig-ch04-spo-narrow`, `tab-ch04-spo-counts`.

Pointers: one outside Chapter 4 (Chapter 23, at the Boltzmann formula, including the 1/T);
4.4 once (S = 0 for W = 1), 4.2 once (the whole cooling of the coffee); Section 3.1 once
(enthalpy says nothing about rates, one sentence, no box).

## Registry findings (flags_registry.json) and how the script handles them

None of the ten findings touches a value this section uses. N1 (sign of the heat-capacity
correction for freezing supercooled water) concerns an example listed under 4.1 in the registry
notes; I did not use supercooled water at all, because the packet assigns freezing and finite
bodies (the copper blocks too) to 4.2, and the system's entropy change there needs the integral
of C/T. N2, N3, N8, N9 concern 4.3; N4–N7 and N10 concern 4.2 and 4.4 data that the script does
not read. The script says so in its docstring. The registry notes' derived numbers were not
copied; everything is recomputed.

## Registry values used (none added)

constants.k_B, constants.N_A (R = k_B N_A); standards.T_celsius_zero; species.CH4.dHc_298_g_measured
(-890.7 kJ/mol; its temperature, 298.15 K, is parsed from the entry's conditions field rather
than typed); species.C6H12O6.dHc_298_s and molar_mass; species.KCl.dHf_298_s,
species.K+.dHf_298_aq, species.Cl-.dHf_298_aq; species.H2O.molar_mass, cp_liquid_298K_1bar,
saturation_enthalpies (298.15 K row, for the vaporization enthalpy in E5).

## Things I was unsure about

1. **Notation to propose (notation.md §9).** N_L, number of molecules in the left half (n is
   the amount of substance in the same section, so it cannot be used); N_cell, number of cells
   in the derivation (m is mass elsewhere); W_even in the figure axis (W at the even split);
   W_1, W_2 for two separate systems. As the packet asked: dS_sur, dS_tot, q_sur, T_hot,
   T_cold. Descriptive subscripts in examples and solutions: dS_coffee, dS_room, dS_kitchen,
   dS_freezer.
2. **The 1/T of dS_sur** is argued in plain words (a narrow speed distribution in a cold body
   gains relatively more arrangements from the same heat), then stated as exact with the
   statistical treatment behind it and the Chapter 23 pointer. No parcel-of-energy model was
   needed; if the editor wants a number behind the argument, an Einstein-solid count (quanta
   shared among oscillators) would do it, but it needs energy levels, which style_guide §1
   keeps out of Part I.
3. **"Spontaneous" defined** as "can occur by itself, once whatever holds it back is removed";
   I added one sentence that every spontaneous change ends in equilibrium.
4. **The equal-probability assumption** is stated as "the basic assumption of statistical
   thermodynamics, whose consequences agree with experiment", without a name (the "principle of
   equal a priori probabilities" could be added in Chapter 23).
5. **E5 (towel)** uses the WebBook saturation enthalpies at 298.15 K with a room at 298 K (25 °C,
   converted without decimals); the 0.05% mismatch is far below the three figures printed.
   **E7 (KCl)** treats the standard dissolution enthalpy as the actual one, and says so.
6. **Model integers written as digits**: the table's N column (4, 10, 100, 1000), "N = 10" and
   "N = 1000" in the figure, 52 cards, 2^6 and 2^20 in solutions. They define models, as the
   packet allows; every count and probability derived from them is computed.
7. **The ten-molecule fluctuation** ("one snapshot in 512 on average") assumes uncorrelated
   snapshots, which is implicit and fine at this level.

## Historical image (proposed, not added)

The text names the Boltzmann formula but tells no history, so by figures_and_accessibility §1
no image belongs here now. If the editor wants one: a photograph of Boltzmann's grave in the
Zentralfriedhof, Vienna, with "S = k. log W" engraved (Wikimedia Commons has several; those I
know of are CC BY-SA, case by case, and the engraving writes k without the subscript and "log"
for the natural logarithm). It would need a checked history source (the grave and the formula)
in the registry and one sentence of history in the text. Not verified on a file page.

## Builds

- `build_figures.ps1`: both figures built and inspected (rendered PNGs); the TikZ SVG keeps
  its labels as text. The plot first had three curves (N = 10, 100, 1000), but every leader to
  the N = 1000 spike crossed the N = 100 curve, so it shows N = 10 and N = 1000 only; N = 100 is
  in Table 4.1.
- `build_print.ps1`: veraPDF "PASS ... book_print.pdf ua2" (final run, after all edits). The
  section fills about 4.3 printed pages in the sandbox build.
- `build_html.ps1`: "Conversion complete: No obvious problems". An intermediate run warned
  about a bracket split across two inline math pieces in the KCl solution; rewritten in words.
- axe (audit_all.js, FILTER for Ch4.S1, Ch4, Ch4.Sx*, Chx*, idx): 10 pages, 40 runs,
  **0 violations, no overflow at 320 px**. The first run found empty-table-header (math-only
  column headings; now "Molecules, N" and "Microstates, 2^N") and 320 px overflow from long
  inline chains (Quick example and solutions; now split at operators). axe.min.js removed.
- prose_stats: 3,879 words, median 22, 6 short sentences (1.5 per 1k), 0 short paragraph
  openers, 0.3 colons per 1k, no short pairs.
