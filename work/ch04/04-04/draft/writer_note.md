# Writer note: Section 4.4 Entropy at absolute zero and above

Writer, 2026-11-12. Sandbox `sandboxes/s44`. Files: `src/ch04_04.tex`, `src/ch04_04_exercises.tex`,
`src/ch04_04_solutions.tex`, `compute/ch04/ch04_04.py` (writes `compute/out/ch04_04.tex` and
`figures/ch04_04_heptane.{pdf,svg,csv}`), registry additions in `registry/data.json`.

## Length

prose_stats (section file only, boxes included): about 3,890 words against the target 4,800
(6 pages x 800); range 3,840-5,760. That is 81 percent of the target, just inside the lower edge.
Median sentence 23 words, 0 short paragraph openers, 3 colons (0.8 per 1,000 words).

Why below the target: every item of the outline row and packet is covered (third law and the
perfect crystal, Debye extrapolation, numerical integral with its Math note, transitions, worked
example, S°m table and trends, residual entropy of CO and ice with Pauling's derivation, reaction
entropies with the Delta nu_g rule, its limits and its temperature dependence). I added what
carried new content (the k_B ln 2 point, the third law for changes, the effect of data spacing,
the soft/hard elements, why ice stays random, the glucose case, Eq. for Delta_r S°(T), Delta S_tot
for ammonia). Further length would have meant history the registry cannot source (Nernst, Planck,
the CO measurement), a second data set the registry does not hold (a solid-solid transition or a
gas from boiling), or repetition. The packet's split gave 1,600 words to the heat-capacity part;
it has about 1,500 with the example.

## Builds (sandbox s44, 2026-11-12)

- build_figures.ps1: all compute scripts and TikZ figures built. The figure was rendered and
  inspected; two rounds of label fixes.
- build_print.ps1: no undefined references, no overfull boxes; veraPDF
  `PASS ... book_print.pdf ua2` (final run after the last edit: see the report).
- build_html.ps1: "Conversion complete: No obvious problems" (earlier runs had MathParser
  warnings from a parenthesis split across align lines and from units after `\quad\times`; both
  restructured).
- axe (audit_all.js, FILTER for Ch4.S4, Ch4, Ch4.Sx*, Chx*, idx; 10 pages, 40 runs at 320 and
  1000 px, details closed and open): 0 violations in every run. The first two runs found
  horizontal overflow at 320 px (Eq. 4.1, the Debye display, the trapezoid lines of the example,
  the glucose equation, Eq. 4.5, and long inline expressions in the solutions); after splitting
  them the last run had no overflow. axe.min.js removed; my browser tab closed.
- Note for the merge: one print build was killed mid-run and left a corrupt book_print.aux in the
  sandbox; I deleted the .aux and rebuilt. Nothing else outside the sandbox was touched.

## What the section contains

- Key idea, lead (the enthalpy-has-no-zero contrast and the one-sentence parallel with Section 3.2).
- "A zero point for entropy": W = 1, the third law, perfect crystal (\term), not motionless
  (one plain sentence, no zero-point formula), absolute entropy (\term; "third-law entropy" named
  once), a finite number of extra arrangements is undetectable (k_B ln 2), the third law as a
  statement about changes between perfect crystals, and why heat capacities must vanish.
- "Entropy from heat capacities": Eq. 4.x `eq-ch04-thl-abs` (sum of the Debye term, two integrals
  and the fusion step), adiabatic calorimetry in one sentence pointing to Section 3.3, the Debye
  T^3 law `eq-ch04-thl-debye` written as a proportionality through the lowest point (no a, no
  Theta_D), S = C/3 `eq-ch04-thl-low`, Math notes on the power rule and on the trapezoid rule,
  Figure `fig-ch04-thl-heptane` (two panels), Worked example `ex-ch04-thl-heptane`, the shares of
  the four contributions, and the effect of halving the data spacing.
- "Standard molar entropies": \term, Table `tab-ch04-thl-entropies` (13 substances by phase),
  trends: phase jump (with the gas/liquid volume ratio), mass (He/Ar), size and flexibility
  (heptane/octane), stiffness (diamond/graphite; Al, Cu, Na, K in the text).
- "Residual entropy": CO and R ln 2 with the history (Clayton and Giauque 1932), how a residual
  entropy is found (statistical minus calorimetric; the one forward pointer outside Chapter 4,
  to Chapter 23), Common misconception, ice and the ice rules, Derivation `der-ch04-thl-ice`
  (Pauling's count), measured value (Giauque and Stout 1936) and the refined count (IAPWS).
- "Standard reaction entropies": \term, `eq-ch04-thl-rxn`, Math note on signed sums, no
  "entropy of formation" (graphite combustion as the case that shows it), the sign rule from
  Delta nu_g, Quick example (ammonia), liquid against vapor water, the glucose combustion where
  the rule fails, `eq-ch04-thl-rxnT` (temperature dependence, the entropy partner of Kirchhoff's
  law; needed by P1), and Delta S_sur and Delta S_tot for the ammonia synthesis without the
  Gibbs energy.
- Boxes (4): Worked example, Common misconception, Derivation, Quick example. No In practice
  box, no Look back, no \tryit.
- Exercises 7, problems 2; every number from the script.

## Registry findings (work/ch04/flags_registry.json) and how the script handles them

- N1 (supercooled water), N2, N3, N8, N9, N10: not used in this section.
- N4: methane combustion only (E4); no alkane liquids burned.
- N5: sucrose is not used; glucose (the only WebBook value) is in the table instead.
- N6: no open source for the calorimetric entropy of CO was found (see below), so the text gives
  R ln 2 and the history sentence and no measured CO number; ice carries the measured comparison.
  The 1 atm / 1 bar correction does not enter anywhere: the ice residual entropy is a property of
  the crystal, and the heptane data are for a condensed phase.
- N7: no gas-phase entropies of benzene or methanol were needed.
- n-heptane on the 1948 scale: the script carries the liquid integral to 298.15 K by
  interpolating Cp linearly between the 295 K and 298.16 K rows and compares with the paper's
  value at 25 °C (327.98). The heat capacities in the paper are Csat (at saturation pressure);
  the text calls them C_p,m, as is usual for a condensed phase far below its critical point.
- The script does not use the paper's Debye-function fit for the calculation; it uses the pure
  T^3 law from the 20 K point (as the packet asks) and compares with the paper's S(20 K), which
  comes from that fit. The difference (0.5 J K-1 mol-1) is nearly all of the 0.5 J K-1 mol-1 by
  which the integrated total (327.4) falls below the paper's 327.98; the text says so.

## Registry values added (sandbox `registry/data.json`)

- `species.C.S_298_s_diamond` = 2.3782 J K-1 mol-1, NIST WebBook (diamond, CAS 7782-40-3,
  S°solid,1 bar), from DeSorbo, J. Chem. Phys. 21, 876 (1953). Diamond is neither a CODATA key
  value nor in NIST-JANAF (JANAF's index has only C-002, graphite, as a solid). The WebBook also
  lists 2.448 (Pitzer 1938) and 0.0720 (Desnoyers and Morrison 1958, apparently partial).
- `species.H2O.ice_residual_entropy_measured` = 0.82 ± 0.05 cal_th K-1 mol-1, measured by Giauque
  and Stout, JACS 58, 1144 (1936) (paywalled, not read), as quoted in Berg, Muguruma and Okamoto,
  Phys. Rev. B 75, 092202 (2007), arXiv:cond-mat/0609211v2, Eq. (4). The script converts with
  `standards.cal_th`. An editor with library access may want to confirm it in the JACS paper.
- History: `giauque-co-residual` (Clayton and Giauque 1932; NAS memoir by Pitzer and Shirley,
  1996, p. 47), `pauling-ice-1935` (Pauling, JACS 57, 2680 (1935), metadata checked on Crossref;
  content via Berg et al. and the memoir, p. 48), `giauque-stout-ice-1936`. The DOIs of the three
  JACS papers were checked on Crossref (titles, pages, years).
- Not added: a measured residual entropy of CO. The registry agent's lead (USBM Bulletins 592 and
  477, N6) was not followed up for lack of time; the text does not need it.

## Notation and things I was unsure about

- Proposed for notation.md §9: none needed. I wrote the Debye law as a proportionality through
  the lowest measured point, so no Theta_D; the residual entropy is written in words.
- Used in the forms of notation.md or the packet: T_low (descriptive subscript, the lowest
  measured temperature), T' as the integration variable, T_trs for the melting point (named in
  words), Delta nu_g (Section 3.1's symbol; not in notation.md, please check against the merged
  3.1), Delta_r C_p° and C°_p,m in Eq. `eq-ch04-thl-rxnT` (check against Section 3.3's Kirchhoff
  notation), Delta S_sur.
- Labels beyond the packet's three: `eq-ch04-thl-low` (S = C/3) and `eq-ch04-thl-rxnT`
  (temperature dependence), both cited later in the section or its problems.
- "Every gas in the table lies above every liquid of comparable size": helium (126.2) is above
  water (70.0) but below n-heptane (328.0); the sentence is qualified by "of comparable size".
- The tabulated S° of liquid water includes the residual entropy because CODATA's value is
  anchored to the statistical entropy of the vapor; I am confident of this but did not find it
  stated in a source opened today. The checker may want to confirm.
- The third law as a statement about changes between perfect crystals is given without names or
  dates (no Nernst or Planck history added); the packet allowed leaving the names out.
- Historical image: none. The packet says none is needed; Giauque's or Pauling's portraits are
  excluded. A figure from Giauque and Stout (1936) of ice's heat capacity would teach something,
  but the paper is paywalled and its license unknown, so I propose nothing.
