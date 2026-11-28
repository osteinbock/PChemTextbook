# Writer note: Section 8.1 Reaction Gibbs energy and the equilibrium constant

Writer agent, 2026-11-12. Sandbox `sandboxes/s81/`. Files: `src/ch08_01.tex`,
`src/ch08_01_exercises.tex`, `src/ch08_01_solutions.tex`, `compute/ch08/ch08_01.py` (writes
`compute/out/ch08_01.tex` and `figures/ch08_01_gxi.{pdf,svg,csv}`).

## Length

3,471 words by `tools/prose_stats.py` (boxes included, exercises and solutions excluded) against
the target of 4,000 (5 pages x 800; band 3,200-4,800), so about 530 words below the target and
inside the band. Why below: every item of the packet's scope is covered, and I added what genuinely
served it (the approach to the minimum from pure NO2, the finite Delta G against the slope, the
enthalpy and entropy factors of K, the Kc number for N2O4, the phase-change link to Section 6.2).
The remaining pages would have gone to restating Section 7.5's activity material, which the packet
says not to re-teach, or to a fifth box. Median sentence 21 words (Chapters 5-6 measure 22-23),
one short paragraph opener, 1 colon in running prose, no sentence over 40 words outside displays.

## What the section contains

- Key idea, lead (sealed tube of N2O4: positive standard reaction Gibbs energy, yet a NO2 mole
  fraction of 0.32 at 1 bar).
- Subsections: the Gibbs energy of a reacting mixture (G(xi) for 1 mol N2O4, the straight line and
  the mixing term, the minimum, the same minimum from pure NO2, the reaction Gibbs energy as the
  slope, what Delta_r means, the slope -infinity at xi = 0); the reaction quotient (mu = mu° + RT ln a,
  Q as a product with the first `\prod` of the book explained in one sentence, ammonia Q written out,
  K, the Math note, Q/K, Derivation, the sign rule with a 50:50 mixture); the size of K (RT ln 10 per
  factor of ten, Table 8.1, Worked example on N2O4 with a JANAF cross-check and a Q = K check at
  the figure's minimum, Your turn on ammonia, K as enthalpy factor times entropy factor, the
  misconception); activities in K (gases ideal and real, solutes, the solvent, pure solids and
  liquids with graphite, heterogeneous equilibrium and the limestone Quick example, the Section 5.1
  crossover as K = 1, vaporization as K = p*/p° tied to Section 6.2's equal chemical potentials);
  what K refers to (pure number, 1 bar against 1 atm, Kp and Kc with a number for N2O4, reversed,
  multiplied and added equations, the Chapter 9 pointer, the closing line on tables of formation
  Gibbs energies).
- Equations numbered with the packet's labels: `eq-ch08-rgk-slope`, `-drg`, `-q`, `-k`
  (Delta_r G° = -RT ln K, with K = exp(...) unnumbered beside it), `-qk`. Also
  `der-ch08-rgk-k`, `ex-ch08-rgk-n2o4`, `fig-ch08-rgk-gxi`, `tab-ch08-rgk-k`.
- Boxes (four): Derivation, Worked example, Common misconception, Quick example. One Math note
  (exponential and logarithm as inverses). No In practice box, no history, no historical image.
- Forward pointers: one each to 8.2 (how K climbs with temperature, in the limestone paragraph),
  8.3 (solute activities applied to acids, bases and salts), 8.4 (real-gas activity at converter
  pressure), and the one outside Chapter 8, Chapter 9 (Delta_r G = -zFE, no equation number).
- Exercises E1-E6 and problems P1-P2 (`exr-ch08-rgk-no`, `-brown`, `-ammonia`, `-vapor`,
  `-graphite`, `-million` (Math skill), `-isomer`, `-atm`), each with a full solution from the script.

## Numbers and the Chapter 8 rule

- Every Delta_r H°, T Delta_r S° and Delta_r G° is printed to 0.01 kJ/mol and every Delta_r S° to
  0.01 J/(K mol); Delta_r G° = printed Delta_r H° - printed T Delta_r S°; K = exp(-Delta_r G°/RT)
  with the printed RT = 2.479 kJ/mol, and the script asserts that the unrounded RT gives the same
  two figures. Results: N2O4 <=> 2 NO2, Delta_r G° = +4.73 kJ/mol, K = 0.15; N2 + 3 H2 <=> 2 NH3,
  -32.81 kJ/mol, K = 5.6 x 10^5; limestone +131.21 kJ/mol, K = 1.0 x 10^-23 (Section 5.1 prints
  131.2; asserted). These match the registry note's derivations (4.729, -32.814).
- The figure's minimum (xi = 0.19 mol, x(NO2) = 0.32) is found numerically (golden section) and
  checked against the closed form in an assert only; the text reads it off the curve, as the
  packet asks, and the algebra stays with 8.4.
- Large and small K are printed as mantissa and exponent keys.
- Table 8.1 uses round, exact Delta_r G° values (chosen inputs), so it uses the unrounded RT.
- The enthalpy and entropy factors are printed to three figures (from exponents printed to three
  decimals) so that their product reproduces the printed K; with two figures the ammonia product
  came out 5.4 x 10^5 against K = 5.6 x 10^5.
- Chosen inputs (in the script's header): 1 mol N2O4, the x(NO2) = 0.50 and 0.10 mixtures, the
  table rows, 10 bar and 100 bar for graphite, 0.100 mol/kg of solute, K = 10^6, and the
  illustrative isomerization with Delta_r G° = -3.00 kJ/mol (no registry pair of isomers exists;
  n-butane has no isobutane partner).
- The "1" in 1 mol, 1 atm, b° and c° also reaches the text through `\val`.

## Registry

- No registry values added. Used: dHf/S of NO2, N2O4 (JANAF), NH3, N2, H2, O2, NO, CO2, CaCO3,
  CaO; dGf_298_g of NO2 and N2O4 (cross-check in the Worked example); C.Vm_298_s (graphite, for
  the activity of a solid); H2O.liquid_states_1bar (density at 298.15 K) and molar mass;
  H2O.saturation_enthalpies (the 298.15 K row, p* = 0.0317 bar, for E4);
  materials.dry_air.co2_mole_fraction_2025; materials.haber_bosch.operating_pressure;
  history.standard-pressure-1982; standards.atm, p_standard, T_conventional.
- The packet suggested molar volumes of CaCO3 or CaO for the activity of a solid; the registry has
  neither, and graphite's molar volume (USGS Bulletin 2131, already in the registry) serves
  instead, so nothing needed adding.
- No measured K or composition for N2O4 near room temperature is in the registry, so the Worked
  example does not compare with experiment.

**Registry flags** (`work/ch08/flags_registry.json`): N1 (Haber-Bosch production year), N3 (Kb of
ammonia) and N4 (entry counts) concern values this section does not use. N2 (K is dimensionless,
not bar²) is the point the section teaches; every K here is a pure number referred to 1 bar, and
Kp's habit of carrying units is named in the text. Nothing to change in the script.

## Notation

- Used as the packet specified: b° and c° (not yet in notation.md; Section 7.5's form), superscript
  * for the pure substance (mu_A*, p*), K_p and K_c with upright subscripts only in the paragraph
  on general chemistry's constants, G(xi) as a function. xi_eq was not needed.
- New in the text and possibly worth a notation line: the product sign Prod_B (first use in the
  book, explained in one sentence) and Delta G without subscript for the finite change of the whole
  mixture (one sentence contrasting it with Delta_r G).

## Unsure about / for the editors

- The figure has two stacked panels (G and its slope). The packet allowed the second panel "if it
  helps"; it carries the misconception box and the sign rule, so I kept it.
- The claim that quicklime in air takes up CO2 "until it has turned back into calcium carbonate"
  is thermodynamics only; the rate is not discussed.
- Chapter 7 is still a placeholder: every reference to it is by section label only (7.1, 7.2,
  7.5), and the mixing term is described in words, not with Section 7.2's equation.
- `\prod` with a subscript renders as a large operator in display and in the HTML MathML; see the
  build notes below.

## Builds

- `build_figures.ps1`: all compute scripts and TikZ figures ran; `ch08_01_gxi` rendered and
  inspected (labels moved once so "mixture" does not sit on the zero line).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references. Section 8.1
  occupies about four printed pages (pp. 115-119 of the sandbox PDF) plus a column of exercises.
- `build_html.ps1`: "Conversion complete: No obvious problems" (an earlier version of the G(xi)
  display split `\bigl[...\bigr]` across lines and gave two MathParser warnings; rewritten).
- axe (`audit_all.js` method, FILTER as given, 14 pages, 56 runs at 320 and 1000 px, details closed
  and open): 0 violations, no page wider than 320 px. Two rounds of fixes before that: the table
  header "$K$" alone counted as an empty header (now "Equilibrium constant, $K$"), and three displays
  (two in the Derivation, one in the Worked example) plus one inline expression in P8.1 were
  split for the 320 px reflow. `\prod` reaches MathML as `<munder><mo>∏</mo>`, which screen readers
  announce as a product.
- `axe.min.js` removed from `html/` afterward; my browser tab closed.
- Note: `\atm` is not a siunitx unit in this setup; I wrote "1~atm" as text, as Section 5.1 does.
