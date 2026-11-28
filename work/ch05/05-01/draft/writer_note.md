# Writer note: Section 5.1 Helmholtz and Gibbs energies

Writer, 2026-11-12. Sandbox `sandboxes/s51/`. Files: `src/ch05_01.tex`, `src/ch05_01_exercises.tex`,
`src/ch05_01_solutions.tex`, `compute/ch05/ch05_01.py` (writes `compute/out/ch05_01.tex`,
`figures/ch05_01_lime.{pdf,svg,csv}`).

## Length

`tools/prose_stats.py`: 3,827 words against the target of 4,000 (5 pages x 800), 4% below,
inside the ±20% band. The packet's scope is covered; I stopped rather than pad. Two tables, one
figure, four boxes (Derivation, In practice, Worked example, Common misconception), two Math notes.
Prose stats: 0 short paragraph openers, 0.3 colons per 1,000 words, median sentence 23 words
(above the 18 of the voice file; the derivation-heavy subsections run long). "hence" 2, "accordingly"
3, "Note that" 1; no "notice", "very" or "really".

## What the section does

- Criteria derived from ΔS_tot ≥ 0 and ΔS_sur = −q/T (4.1), with q = ΔU at constant V and q = ΔH at
  constant p; A = U − TS and G = H − TS (`eq-ch05-gib-a`, `eq-ch05-gib-g`, labels as the packet
  suggested); ΔG = ΔH − TΔS (`eq-ch05-gib-dghs`); ΔG = −TΔS_tot (`eq-ch05-gib-gtot`); maximum work
  w ≥ ΔA (`eq-ch05-gib-wmax`) and w_nonexp ≥ ΔG (`eq-ch05-gib-wnonexp`); crossover T = ΔH/ΔS
  (`eq-ch05-gib-cross`); Δ_rG° = Σν_B Δ_fG°(B) (`eq-ch05-gib-rg`, as the packet suggested).
- Derivation box from the Clausius inequality in integrated form (ΔS ≥ q/T at constant T_sur),
  so it needs no differentials of A or G and stays clear of 5.2. Nothing is differentiated with
  respect to T or p; no d*U* = *T*d*S* − *p*d*V*, no chemical potential, no *Q*, *K* or *RT* ln *Q*.
- Δ*A* of the isothermal ideal-gas expansion is checked against `eq-ch02-wrev` in one sentence; no
  integral, so no ∫d*x*/*x* Math note was needed.
- Math notes: the Legendre transform in words (where A is defined), and a one-sentence signed-sum
  note at `eq-ch05-gib-rg` citing 3.1.
- Forward pointers: one outside the chapter, Section 8.1 (`sec-ch08-constant`), for the reaction
  Gibbs energy at actual composition ("goes to completion" in one sentence, no box). Inside the
  chapter: 5.2 (natural variables, in the Math note) and 5.3 (temperature dependence, twice: the
  sign-case subsection and the Worked example).
- Chapter 4 is cited by section label only (4.1, 4.2, 4.3, 4.4); no Chapter 4 equation is cited.
  The text states ΔS = nR ln(V_f/V_i) and the Clausius inequality dS ≥ đq/T_sur as 4.2 and 4.3
  will; the chapter reader should confirm the forms match once Chapter 4 merges.

## Numbers and the registry

- No registry values added. Δ_fG° is derived in the script from Δ_fH° and S° (registry convention),
  asserted against the JANAF values in `work/ch05/registry_values.md` (all within 0.05 kJ/mol;
  NH3 within 0.05 by CODATA's Δ_fH°; diamond 2.9 as USGS tabulates).
- One precision for the section, as in 3.2: Table 5.1 prints Δ_fH° and Δ_fG° to 0.1 kJ/mol
  (flag N3: a derived Δ_fG° keeps the decimals of its Δ_fH°; no input here has fewer than one
  decimal), and every later calculation uses the printed values, so the worked example's two
  routes agree exactly (131.2 kJ/mol). Shared `sig()` from `registry.py` is used; no local copy.
- Flag N2: Δ_fG°(NH3) is printed as −16.4 kJ/mol, consistent with a JANAF −16.4 at one decimal.
  I avoided the ammonia synthesis reaction (2 NH3: −32.8 here vs −32.7 from JANAF in 5.3).
- Flag N4: diamond Δ_fG° printed as 2.9 kJ/mol (one decimal).
- Chosen inputs (in the script, reaching the text through `\val`): Carnot comparison between
  800 K and 300 K; ideal gas 1.00 mol at 298 K doubling its volume; E4 argon 1.50 mol, 300 K,
  5.00 to 15.0 L; E5 70.0 kg person, 1.00 g glucose; P1 furnace at 1500 K.
- No measured efficiency of a real fuel cell is in the registry, so none is printed.

## Notation (proposals for notation.md §9)

- *w*<sub>nonexp</sub>: non-expansion work done **on** the system (electrical work, muscle
  work); the most a process can deliver is −*w*<sub>nonexp</sub> ≤ −Δ*G*. Used as the packet
  proposed. In the derivation I also wrote *w*<sub>exp</sub> for the expansion work, so
  *w* = *w*<sub>exp</sub> + *w*<sub>nonexp</sub>; please decide it with the other.
- Δ<sub>f</sub>*S*° (entropy of formation): used in the text and E1 with the §1 process-subscript
  convention; not listed separately in notation.md.
- Crossover temperature: written in words, with the equation T = ΔH/ΔS "(where ΔG = 0)"; no new
  symbol.

## Things I was unsure about

- **Historical image: proposed, not added.** The text names Gibbs and Helmholtz only as the names
  of the functions; it tells no history, and the registry has no Gibbs or Helmholtz source, so by
  §1a there is no place for an image. Candidate if an editor wants a short look-back: a figure
  from Gibbs, "A Method of Geometrical Representation of the Thermodynamic Properties of Substances
  by Means of Surfaces", Trans. Connecticut Acad. 2, 382–404 (1873), public domain in the US;
  license, scan quality and a `history` source would need checking. A look-back box would also be
  the fifth box.
- Sign-case table: the "never" example is ozone formation (3 O2 → 2 O3), and the same reaction is
  the "driving a change with ΔG > 0" example (ozone generator), so the two places reinforce each
  other. Ozone is used as the always/never pair and limestone as the low-T/high-T pair.
- "Quicklime exposed to carbon dioxide at room temperature turns back into calcium carbonate" is a
  qualitative statement backed only by Δ_rG° at 1 bar; I avoided "from the air" because the
  air's CO2 partial pressure needs Chapter 8.
- The misconception's "nitric oxide formed in an engine leaves with the exhaust" has no number of
  its own beyond Δ_rG°; 3.2's exercises use the same engine context.
- The water-vaporization exercise (E3) compares the crossover at 1 bar (370 K) with the normal
  boiling point at 1 atm (373.12 K); the solution names both approximations.
- The packet suggested P3 (fuel cell against heat engine); the In practice box covers that, so I
  wrote two problems instead of three.
- No interactive elements (no `\tryit`).

## Builds

- `build_figures.ps1`: ran; `ch05_01_lime` rendered and inspected (labels placed clear of the
  lines after two rounds).
- `build_print.ps1`: lualatex clean (no overfull boxes or undefined references after fixes);
  veraPDF `PASS ... book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe (`audit_all.js` logic, FILTER `/^(Ch5\.S1|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  first run 4 violations (`empty-table-header`, a math-only header) and 320 px overflow on
  Ch5.S1 and the Chapter 5 solutions page. Fixes: text in that header; the sign-case table set as
  a full-width table with reaction names (equations in the table note); the conditions
  "(constant T and V)" etc. moved out of the displays into the surrounding sentences; long
  inline math in the Worked example and the solutions split at relation and operator signs.
  Final run: 11 pages, 44 runs, **0 violations, no overflow**. `axe.min.js` removed afterward.
- The sign-case table is a `table*` (full page width in print), because four columns with
  quantity-calculus headings do not fit one column.
