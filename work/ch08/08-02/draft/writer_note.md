# Writer note: Section 8.2 Shifting an equilibrium

Writer agent, 2026-11-12. Sandbox `sandboxes/s82/`. Files: `src/ch08_02.tex`,
`src/ch08_02_exercises.tex`, `src/ch08_02_solutions.tex`, `compute/ch08/ch08_02.py`
(writes `compute/out/ch08_02.tex` and `figures/ch08_02_ammonia.{pdf,svg,csv}`).

## Length

`tools/prose_stats.py` counts **2,830 words** in the section (boxes included, displays excluded):
inside the band of 2,560-3,840 but below the 3,200 target. Why below: the scope of the outline row
and the packet's owner table is covered, and the material that would fill the remaining page
belongs to neighbors. The G(xi) picture, the definitions of Q and K and the activities are 8.1's;
equilibrium compositions, extent tables, the Haber-Bosch story and nonideal gases at converter
pressure are 8.4's; the registry holds no checked source for van 't Hoff or Le Chatelier, so the
optional two history sentences are left out; the optional TikZ figure of Q and K on a log scale
is left out because the text carries the two levers (pressure moves Q, temperature moves K) in
words and in Eq. 8.x. I added content only where it carries a number the student can use (the
fractional change of K per kelvin, the intercept Delta_r S/R, the condensed-phase pressure factor,
the syringe demonstration, the argon purge), not padding. Split as planned: composition about 550,
pressure about 850, Le Chatelier with box and catalyst about 600, temperature with the example and
the ammonia trade-off about 1,000 (rough).

Prose statistics: median sentence 20 words, 0 short paragraph openers, 0.7 colons per 1,000
words, no short pairs; no sentence over 40 words and no paragraph over six sentences (my check
with the prose_stats parsing); "hence" once in the section (once more in the solutions),
"notice" once, no "very" or "really".

## Structure and boxes

Key idea; lead paragraph (the sealed tube and the converter, then Delta_r G = RT ln(Q/K)
displayed once, unnumbered, citing 8.1); subsections "Adding or removing a substance",
"Pressure", "Le Chatelier's principle and catalysts", "Temperature and the van 't Hoff equation".
Boxes: Quick example (pressure factor at 200 bar), Common misconception (Le Chatelier and the
nitrogen counterexample), Worked example 8.x "The brown gas in a sealed tube". No Derivation box:
the van 't Hoff equation is two lines from Eq. 5.x (eq-ch05-gtp-ghr) and is done in the text. Two
Math notes: powers of a ratio (Section 2.4's rule, cited as sec-ch02-adiabatic) and the chain rule
for d ln K/d(1/T) (citing 5.3's Math note for d(1/T)/dT). The catalyst is text, not a box, after
the misconception box; I did not swap the two.

Numbered equations, as the packet asked: `eq-ch08-shf-qp` (Q in mole fractions and total
pressure), `eq-ch08-shf-vth` (differential van 't Hoff), `eq-ch08-shf-vthint` (integrated, constant
Delta_r H). The quotient of equilibrium mole fractions K_y is an unnumbered `align*` display. All
wide displays are `align`/`align*` lines.

Figure 8.x `fig-ch08-shf-ammonia`: ln K of the ammonia synthesis against 1000 K/T, 298.15-1000 K,
JANAF points ("tabulated"), dashed line of the integrated equation through the JANAF 298.15 K
point with the JANAF Delta_r H(298.15 K) = -91.8 kJ/mol, dotted line at 700 K, temperature scale on
top. Rendered and inspected; no overlaps. CSV, alt text (under 150 characters) and long
description (about 120 words, "kelvin" spelled out, "equilibrium constant K" at first mention) come
from the script.

## Terms and index

`\term{Le Chatelier's principle}`; `\opchemterm{van 't Hoff equation}\index{van 't Hoff
equation!temperature dependence of $K$}` per the orchestrator note, with one clause saying the name
is also on the osmotic-pressure law of Section 7.3 (`sec-ch07-colligative`, placeholder). "Catalyst"
is not termed (Chapters 1-6 use the word only in an exercise of 3.2; general chemistry knows it).

## Notation (for the chapter batch)

- *y*_B for gas mole fractions, as Section 1.1 (not *x*_B). If 8.4's tables use *x*_B, one of us
  changes.
- *K*_y (italic y), defined once in words as the quotient of the equilibrium mole fractions, not a
  thermodynamic constant.
- *K*(*T*_1), *K*(*T*_2) functional forms.
- Delta_r V for the reaction volume (one paragraph, condensed-phase pressure factor), following the
  Delta_r convention; Section 5.3 used "reaction volume" in words.
- The product sign is explained in one clause at Eq. 8.x ("multiplies one factor for each gas, as
  Sigma adds one term"); 8.1 may already define it, in which case the clause can go.
- In the chain-rule Math note I use *u* = 1/*T* as a local dummy variable.

## Registry

No values added. Every number comes from `compute/ch08/ch08_02.py` through `\val{s82-...}`.

- Registry check flags: N1 (176 Mt is for 2018): this section prints no production figure, so it
  is unaffected. N2 (K dimensionless): followed throughout; no K carries a unit. N3 and N4 concern
  8.3 and the registry note.
- Source choices, one source per table: N2O4/NO2 is JANAF throughout (dfH and S at 298.15 K for
  Delta_r G = 4.73 kJ/mol by the chapter rule, the Gibbs tables for the comparison and the Your turn).
  Ammonia K(298.15 K) = 5.6 x 10^5 follows the chapter rule from CODATA (Delta_r H = -91.88,
  Delta_r S = -198.11, Delta_r G = -32.81); the figure plots the JANAF Gibbs table at every temperature
  and its line uses the JANAF Delta_r H(298.15 K) = -91.8 (caption names JANAF). The text prints both
  -91.88 (CODATA, with K) and -91.8 (JANAF, with the slope 11,040 K, computed from the printed -91.8),
  which agree at the printed precision; a reader may still notice two values.
- Delta_r G(700 K) = +54.38 kJ/mol (twice the JANAF dfG, recomputed, not read from 5.3's key; 5.3
  printed 54.4) gives K = 8.8 x 10^-5. I print 54.38 so that the K follows from the printed input
  (54.4 would give 8.7).
- Comparison values for the Worked example at 273 K and 373 K and the K = 1 temperature from the
  tables are ln K interpolated linearly in 1/T between JANAF rows (250/298.15, 350/400, 300/350 K);
  the text says "interpolated between the rows of the table".
- E4 water-gas shift: K at 600 K and 800 K from the JANAF Gibbs tables of CO, CO2 and H2O(g); the
  comparison Delta_r H(700 K) = -37.9 from the JANAF dfH columns (CO and CO2 Gibbs tables,
  H2O janaf_table_gas). 8.4 uses this reaction for simultaneous equilibria; my exercise only reads
  Delta_r H from two K values, no compositions.
- E5 water: CODATA dfH and S of H2O(l) and H2O(g); measured p* at 298.15 K from the saturation
  row; the boiling point under 1 bar (372.8 K) interpolated in the IAPWS vapor-pressure curve
  (ln p linear in 1/T between the 370 K and 375 K rows).
- P2 lime kiln: CODATA as Section 5.1 (Delta_r H 179.0, Delta_r S 160.2, crossover 1117 K, all
  recomputed); CO2 mole fraction of dry air 425.62 ppm (NOAA 2025, `materials.dry_air.co2_mole_fraction_2025`)
  at 1.01325 bar.
- Haber-Bosch ranges (Royal Society 2020): 150-300 bar and 350-500 degC, printed as 623-773 K
  (converted temperatures keep the 0 decimals of their inputs).

Chosen values (stated as chosen or typical in the text or obviously so): converter pressure 200 bar
(inside the registry range; the value 8.4 uses); misconception mixtures 0.60/0.30/0.10 and
0.20/0.60/0.20 with 1.0% added nitrogen; a reaction volume of -10 cm3/mol ("a round" value) for the
condensed-phase factor; E1 tripling, E2 doubling, E3 10% argon, P3 warming by 10 K to 308.15 K.

## Unsourced statements in words (for the science checker)

- The syringe demonstration with NO2 (darkens on compression, then fades partly, stays darker than
  before): standard physics of the equilibrium, no timing claimed.
- Esterification driven by distilling off water; ammonia condensed out of the loop gas and the
  unconverted gas recycled; argon from air building up in the loop and a purge stream: in words,
  without numbers, as the packet allows.
- "At room temperature the reaction is far too slow" cites Section 5.3, which said so.

## Cross-references and things to check at the merge

- In my sandbox Section 5.3 already cites `sec-ch08-shifting` (not the old `sec-ch08-response`),
  so no ?? from that.
- 8.1, 8.3 and 8.4 are cited by section label only. I rely on 8.1 for: Delta_r G = RT ln(Q/K),
  ln K = -Delta_r G/RT, activities p_B/p for ideal gases and 1 for pure solids and liquids, and
  K = p*/p for vaporization. If 8.1 does not state the last, the sentence "(Section 8.1)" after it
  should cite 7.2 or be reworded.
- Forward pointer used once: "K is the ratio of the forward and reverse rate constants
  (Chapter 10)", typed as Chapter~10 because no Chapter 10 label exists in the sandbox.
- The Common misconception box cites P8.x (`exr-ch08-shf-nitrogen`) for the general y_N2 > 1/2
  result.

## Builds

- Print: PDF/UA-2 PASS (veraPDF); no undefined references or unknown `\val` keys in the log.
- HTML: LaTeXML "No obvious problems" after one fix: `\SI{6{,}869}` broke LaTeXML's `\num`
  ("{ Not matched"), so numbers under 10,000 inside `\SI` are now plain (6869, 4569) and the one
  number over 10,000 (11,040 K) is written outside `\SI` as `\val{...}\ \mathrm{K}`.
- axe: 14 pages (Ch8, Ch8.S2, Ch8.Sx1-2, Chx1-2 and their Sx pages, idx), 56 runs, 0 violations,
  no 320 px overflow (the first run found one overflow in the E4 solution, split at the times sign).

## Exercises

Five exercises and three problems: E (composition, N2O4 tripled), E (compression of three reactions:
2NO + O2 smog, N2 + O2 engines with Delta nu_g = 0, CaCO3 lime kiln with a solid), E (argon at
constant V and constant p), E (Math skill: slope of ln K against 1/T with its unit, water-gas
shift), E (boiling point of water as K = 1, against Clausius-Clapeyron); P (d ln Q/d n_N2 > 0
exactly when y_N2 > 1/2, and hydrogen always lowers Q), P (lime kiln in air, 797 K against the
1 bar crossover 1117 K), P (N2O4: 10 K of warming against halving the pressure, factors 2.11 and 2).
The packet asked for the last comparison "in one table"; I kept it as prose in the problem and the
solution to avoid a table inside a solution entry (both editions).
