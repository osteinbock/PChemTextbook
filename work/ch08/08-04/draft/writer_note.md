# Writer note, Section 8.4 Calculating equilibrium compositions

Writer (Claude, claude-opus-5-5), 2026-11-12. Sandbox `sandboxes/s84`. Files: `src/ch08_04.tex`,
`src/ch08_04_exercises.tex`, `src/ch08_04_solutions.tex`, `compute/ch08/ch08_04.py` (writes
`compute/out/ch08_04.tex`, 205 values), `figures/ch08_04_ammonia.{pdf,svg,csv}`.

## Length

Target 3,200 words (4 pages × 800). `tools/prose_stats.py` counts 2,318 words of running prose
(displays, tables and the figure excluded; 111 sentences, median 21 words, no short paragraph
openers, no colons); a rough count that keeps inline math, tables and captions gives about 3,040.
The section is therefore below the target on the prose measure, within the ±20 percent band on the
inclusive one. Why it ends here: the outline's scope is covered (extent tables, the closed-form and
numerical routes, simultaneous equilibria, the ammonia synthesis at converter conditions, the
nonideal correction, Haber–Bosch); the history is limited to what two checked sources state (no Le
Rossignol, no laboratory year); the historical image is proposed, not added; the runnable example is
deferred; and the optional loop schematic was not drawn. Median sentence length is 21, a little
above the 18 the voice file aims for; "hence" appears once.

## What the section contains

- Bookkeeping: Eq. `eq-ch08-cmp-amounts` (n_B = n_B(0) + nu_B xi), the interval of physical extents
  `eq-ch08-cmp-limits`, and the extent-of-reaction table for the ammonia synthesis
  (`tab-ch08-cmp-nh3`, species as rows, five columns, narrow for 320 px). One paragraph shows the
  same equilibrium reached from pure ammonia (negative extent).
- Worked example `ex-ch08-cmp-n2o4`: N2O4 under a piston at 298.15 K, 1.00 and 0.100 bar (the
  quadratic, root between 0 and 1); Your turn is the inverse question (pressure for half
  dissociation). K by the chapter rule: dG_r = 4.73 kJ/mol from JANAF dHf and S, K = 0.15, and
  compositions from K = 0.15 as printed.
- Ammonia at 700 K and 200 bar: Eq. `eq-ch08-cmp-nh3`, the square-root shortcut for the 1:3 feed
  (a quadratic, x = 0.461, y(NH3) = 0.30), 1 bar for contrast (0.0030), the comparison with 8.2's
  factor (p/p°)^2 = 4.0 × 10^4 (a hundredfold rise in y), the "x is small" shortcut (works at 1 bar,
  gives x = 1.22 at 200 bar), a Common misconception box (small K does not mean little product when
  the amount of gas changes), the 1:2 feed as the genuine quartic, the Math note, bisection shown
  for three steps, back-insertion check, and the numpy.roots remark (two real roots, the other at
  1.2, beyond the hydrogen limit).
- Figure `fig-ch08-cmp-ammonia`: y(NH3) against p (1–1000 bar, log axis) at 600, 700 and 800 K,
  1:3 feed, ideal gases, operating point marked, industrial pressure range (Royal Society 2020)
  shaded. Rendered and inspected; labels sit on their curves with a white background, no
  overlaps. CSV, alt text and long description from the script.
- Simultaneous equilibria: steam reforming (1) and water-gas shift (2) at 1000 K, 1 bar, 3 mol
  steam per mol methane; table `tab-ch08-cmp-reform` with two extents; Eq. `eq-ch08-cmp-two`;
  nested bisection, cross-checked with scipy.optimize.fsolve in the script; back-insertion; the
  composition; the coupling (reforming alone leaves 1.4% methane, with the shift 1.5%, and the
  hydrogen yield rises from 2.96 to 3.36 mol per mol methane); pressure (10 bar leaves 31%).
- In practice box, "The Haber–Bosch process": conditions (Royal Society 2020), single-pass
  equilibrium conversion (computed, 46%), the loop, condensation (Tc of NH3), recycle, purge of
  inerts, scale (176 Mt in 2018, about half the world's population, 1.8% of world energy), history
  in two sentences.
- Real gases at converter pressure: Eq. `eq-ch08-cmp-real` with K_phi; phi_B from ln phi = Bp/RT
  with the van der Waals B from critical constants (Sections 1.4, 5.4), each gas assigned its
  pure-gas phi at the mixture's T and p; K_phi = 0.59, y(NH3) 0.34 instead of 0.30; the direction
  is stated as reliable and the size as an estimate.
- Exercises: E setup (SO2 oxidation with N2, set up only), E water dissociation at 1500 K (Math
  skill, small-extent cube root and its check), E N2O4 at 350 K (JANAF), E ammonia 1:4 feed
  (bisection). Problems: P shift reactor at 600 K on the reformer gas (quadratic), P fugacity
  correction at 300 bar, P acetic acid at 1.0 × 10^-6 mol/kg (cubic with water's ions; the
  sqrt(Ka c) approximation gives more H+ than the acid holds).

## Registry findings (work/ch08/flags_registry.json) and how they are handled

- N1 (176 Mt is for 2018): the script sets PROD_YEAR = 2018 and the text says "in 2018". I did not
  edit the registry agent's `conditions` field; it should be corrected at the merge as N1 suggests.
- N2 (K dimensionless): no K is printed with a unit; the reforming K_1 is a pure number.
- N3 (Kb of ammonia): not used here.
- N4 (counts in the registry note): not mine.

## Registry values added (sandbox `registry/data.json`, written with tools/registry_json.py dump;
a re-dump of the unchanged file was byte-identical before the edit)

- `materials.haber_bosch.energy_share` = 0.018 ("around 1.8% of global energy output each year";
  steam methane reforming over 80% of that energy). Royal Society 2020 (same briefing as the
  existing haber_bosch entries), p. 6, read from the page image.
- `materials.haber_bosch.hydrogen_source` (statement): hydrogen for ammonia comes predominantly from
  steam reforming of methane; "almost exclusively via steam reformation of fossil fuels. Most
  ammonia plants rely on the steam reformation of natural gas". Same briefing, p. 6, p. 12, and
  Figure 9 p. 13 (primary and secondary reformation and the shift reaction as separate steps).
- `materials.haber_bosch.fertilizer_share` = 0.8 ("Agricultural fertilisers account for 80% of
  annual ammonia production"), same briefing, p. 10. Printed as "most of it for fertilizer".
- `history.haber-pressure-catalyst`: Science History Institute, Scientific biographies, Fritz Haber
  (high pressure and a catalyst; scaled up at BASF by Carl Bosch). The page dates Haber's success to
  1905, which other accounts put in 1909, so the book prints no year for the laboratory work.
- `history.bosch-basf-oppau-1913`: BASF, History, Chronology, "1913 / First Ammonia Synthesis Plant"
  (Karlsruhe partner Haber; BASF team under Bosch from 1908; first plant at Oppau, north of
  Ludwigshafen, in 1913).

Not found in open sources and therefore not used: Le Rossignol and the date of the Karlsruhe
demonstration (the Springer chapter that has them redirects to a login; NobelPrize.org returned 403
to automated access); typical steam-reformer temperature, pressure and steam-to-carbon ratio (the
Royal Society hydrogen briefing of 2018 gives none); single-pass conversion of real converters;
measured equilibrium ammonia fractions at high pressure (Larson and Dodge); fugacity coefficients of
the mixture. Consequences: the reformer case (1000 K, 1 bar, steam:methane 3) is presented as an
example, not as plant conditions; the one-pass figure is the equilibrium conversion, with "a real
converter converts less" in words; the nonideality number is an estimate from van der Waals B.

## Departures from the packet, and things I was unsure about

- **Inert gas does not make the ammonia equation a quartic.** The packet (§6.2) says that with
  inert gas in the feed the equation becomes a genuine quartic. For a 1:3 feed with a moles of argon,
  the equation is 4x^2(4 + a − 2x)^2 = 27 K (p/p°)^2 (1 − x)^4; both sides are still perfect squares,
  and the square root gives a quadratic. Only a feed ratio other than 1:3 breaks the shortcut. I
  therefore used the 1:2 feed as the numerical case and mention argon only in the In practice box.
- **x = ξ/mol.** To keep the tables narrow and the algebra readable I write the extent as the pure
  number x = ξ/mol (and x_1, x_2 for two reactions), following Section 1.4's x = V_m/(L mol^-1). It
  is a local variable, defined where used, not a new symbol; the chapter reader may prefer ξ/mol
  throughout.
- **Symbols from the packet's list:** n_B(0), ν_B,1 and ν_B,2, K_1 and K_2, K_φ (Eq.
  eq-ch08-cmp-real), φ_B with a label. ξ_eq not needed.
- **Feed amounts typed in the text and tables** (1 mol N2 and 3 mol H2; 2 mol NH3; 1 mol N2O4;
  1 mol CH4) and the coefficients of the algebra derived from them (4 − 2x, 27, 8x ≈ s) are typed:
  they are the definition of the bookkeeping, not data, and appear inside the algebra. Every other
  number, including temperatures, pressures and the steam ratio, comes through \val.
- **History years** (1908, 1913) are typed in the In practice box, as Sections 1.1 and 1.4 type
  theirs; the sources are in the registry's history section.
- **K of the reforming reactions** is printed as K_1 = 26 and K_2 = 1.4 (two figures, chapter rule);
  the compositions follow from these printed values, which is why back-insertion returns 26 and 1.4.
- **Steam reformer at 1 bar.** At 1 bar almost all methane reacts (1.5% left); I added the 10 bar
  number (31% left) to show the pressure effect without claiming plant conditions.
- **Fugacity estimate.** The van der Waals B values from critical constants (N2 +15, H2 +22, NH3
  −35 cm3/mol at 700 K) are rough; with measured mixture data the size of K_phi would change. The text
  says so. If the registry later holds Larson–Dodge data or evaluated fugacity coefficients, the last
  subsection should compare with them.

## Historical image (proposed, not added)

The packet allows one image of the apparatus or the first plant. I did not download any image:
downloading a file needs the editor-in-chief's explicit go-ahead in this setup, and I could not
verify a license on a file page without opening it. Candidates to check: a photograph of Haber's
laboratory apparatus for the continuous high-pressure synthesis (preserved, for example, in a
museum collection; museum photographs are often CC BY-SA, case by case) or an early photograph of
the Oppau plant (1913–1914; check publication before 1931 and the photographer). It would go in the
In practice box's neighborhood as a numbered figure via \figphoto, with a long description saying
where the high-pressure vessel, the gas circulation and the ammonia condenser are.

## Runnable example (deferred to the interactives pass)

The runnable Python example belongs after the paragraph that bisects the 1:2 feed (the paragraph
after the Math note in "Ammonia at converter conditions"). It would let the reader set T (600–800 K,
from the JANAF table), p (1–1000 bar) and the N2:H2 feed ratio, run the bisection on ln Q − ln K
over the interval of Eq. eq-ch08-cmp-limits, print the steps and the root, and compare with
numpy.roots. Its static equivalent is Figure `fig-ch08-cmp-ammonia` (the 1:3 feed at three
temperatures) together with E8 "ratio" (other feeds). A second, optional one: the nested bisection
for the reformer with T, p and the steam ratio as controls.

## Not done

- Optional synthesis-loop schematic (compressor, converter, condenser, recycle, purge): not drawn;
  the In practice box reads without it, and schematics need a human review round.

## Builds

- build_figures.ps1: all compute scripts and figures rebuilt; ch08_04_ammonia rendered and inspected.
- build_print.ps1: PDF/UA-2 PASS (veraPDF), no undefined references (final build after all edits).
- build_html.ps1: "Conversion complete: No obvious problems" (an earlier MathParser warning on the
  displayed reaction pair went away when the two reactions moved inline).
- axe (audit_all.js, FILTER `/^(Ch8\.S4|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 14 pages,
  320 and 1000 px, details closed and open): 56 runs, 0 violations, no page wider than 320 px. First run found empty-table-header (math-only
  headers) and 320 px overflow from the limits equation, the displayed reaction pair and two long
  inline chains in the solutions; all fixed. axe.min.js removed from html/ afterward.
- Section 8.1–8.3 placeholders carry the labels `sec-ch08-constant`, `sec-ch08-shifting`,
  `sec-ch08-solution`; all references resolve. Equation numbers in this sandbox start at 8.1
  because the placeholders hold no equations; they renumber at the merge.
