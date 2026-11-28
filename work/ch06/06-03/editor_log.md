# Editor log: Section 6.3 Phase boundaries

Editor, Chapter 6 wave, 2026-11-12. Sandbox `sandboxes/s63/`. Files edited: `src/ch06_03.tex`,
`src/ch06_03_exercises.tex`, `src/ch06_03_solutions.tex`, `compute/ch06/ch06_03.py` (and its
outputs: `compute/out/ch06_03.tex`, `figures/ch06_03_vapor.{pdf,svg,csv}`), and the writer-added
registry entry `materials.pressure_canner` in `registry/data.json` (written with
`tools/registry_json.py dump()`, round trip byte-identical before the edit).

## Points raised by two or more checkers, fixed at the root

- **Nonideality near the critical point** (science S1, pedagogy P7): the text now says that the
  falling enthalpy makes the true curve less steep at high temperature and that the vapor's
  nonideality, which steepens it, cancels much of that fall; this agrees with the P1(c) solution.
- **Bias of the fitted enthalpy** (science S2, numbers N2): the script now fits the same rows to
  the ln p that the measured ΔvapH(T) gives for an ideal vapor (trapezoid rule in 1/T) and prints
  the ratio of the two slopes, `s63-fit-bias` = 0.4% (0.419%), against the 1.6% at the boiling point.
- **Benzene** (numbers N1): Tb and ΔvapH at the normal boiling point now come from
  `species.C6H6.saturation_enthalpies` (1 atm row), the key Sections 3.1 and 4.2 read, printed as
  353.22 K and 30.75 kJ/mol; the Trouton mean is built as `ch04_02.py` builds it (85.670, printed
  85.7); ΔvapH at 298.15 K from the same key (33.86).
- **A for the contact area** (numbers N9, pedagogy P13, build B3): the P2 solution states the
  weight divided by the contact area in words; m and A are gone.
- **Skating box** (science S5, style S11): one sentence with the two mechanisms as the Y of
  "not X but rather Y", one hedge ("How much each contributes is still an open question").
- **"Splits rock"** (science S4): dropped; the sentence ends "bursts pipes".
- **15 psi and 250 °F** (numbers N4): E6 now states the USDA range as printed (240–250 °F at
  10–15 psi) and compares the 15 psi estimate with the upper end; the registry row gains
  `p_gauge_psi_range` and `T_F_range`, and its conditions say the source does not pair 15 psi with
  250 °F.
- **"-22%"** (numbers N3, build B2): printed as the magnitude, "22% too low".
- **Heading** (style S14): subsection "The slope of a coexistence line" (close to Atkins 4B.2(a),
  "The slopes of the coexistence curves", per the checker's memory, medium confidence) renamed
  "The Clapeyron equation", a standard name kept under the editor-in-chief's title principle
  (CHANGELOG 2026-11-12); the Derivation box, which had the same title, is now "Equal chemical
  potentials along a boundary". Needs a CHANGELOG row at merge (OS standing approval).

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | text contradicted P1(c) and the physics | high-temperature clause rewritten (above) |
| science S2 | accept | 1.6% is the bias at 373 K only | `s63-fit-bias` computed and printed (0.4%); sentence compares it with 1.6% |
| science S3 | accept | "because ice is less dense" explains the sign, not the size | size: both phases condensed and nearly equally dense; sign: ice less dense |
| science S4 | accept | rock frost cracking is mainly ice segregation; no source | "splits rock" dropped |
| science S5 | defer | wording fixed under style S11; the review source it asks for is a new registry entry, outside the editor's files | question below |
| science S6 | accept | slope changes about 14% by 39 MPa; "barely" overstated it | "change only slowly ... holds to within a few percent up to the pressure under a thick ice sheet, as the comparison with the measured melting curve below shows" |
| science S7 | accept | Kirchhoff explains the gentle fall, not the collapse near Tc | Kirchhoff credited up to the boiling point; "falls faster still as liquid and vapor become alike" |
| science S8 | accept | invited "the line turns vertical at Tc" | "fall to zero together, so their ratio, the slope, stays finite" |
| science S9 | accept | vapor to solid is deposition | "is deposited there as ice" |
| science S10 | accept | conditions printed as 268 K and 263 K, computed at 268.15 and 263.15 K | IAPWS pressures at the printed temperatures, two figures (62 MPa, 110 MPa); unused `s63-pipe-p-bar` removed |
| numbers N1 | accept | must match Sections 3.1 and 4.2 | benzene from `saturation_enthalpies` (above) |
| numbers N2 | accept | same as S2 | the checker's method implemented; 0.42% reproduced |
| numbers N3 | accept | hyphen-minus and odd "off" | "22% too low" |
| numbers N4 | accept | source gives only the range | E6 and registry row (above) |
| numbers N5 | accept | whole °F do not justify 0.1 K | 389 K, 394 K |
| numbers N6 | accept | 10.5 psi has three figures | 0.724 bar, 1.03 bar; absolute pressure to the gauge value's decimals (2.04 bar); E6 answer 394.2 K |
| numbers N7 | accept | Span–Wagner fit good to 1.5% | 46.8 bar/K; E1 temperatures to 0.1 K (218.6 K both) |
| numbers N8 | accept | "slightly" against 15–27% | sentence removed from the long description (also B1) |
| numbers N9 | accept | A is the Helmholtz energy | P2 solution in words |
| numbers N10 | reject | concerns Section 4.2, not 6.3 | none; for the chapter reader |
| numbers N11 | accept | one source of truth for chosen values | `S_SK_M`, `S_SK_A`, `S_SK_A2` defined once and used everywhere |
| style S1 | accept | several 37–39-word sentences | five split ("The derivation assumed ...", "We write p* ...", sublimation ratio, the Kirchhoff sentence, the closing sentence); the lead's close shortened; median stays 23 |
| style S2 | accept | roadmap and unexplained "canner" | "These two equations set ... inside a pressure cooker ..." |
| style S3 | accept | same as science S3 | see science S3 |
| style S4 | accept | abstract nominalization | "Pressure moves the melting point so little that the effect shows only in a fine detail of the phase diagram." |
| style S5 | accept | two ideas in one paragraph | carbon dioxide sentence is its own paragraph, opening with a full claim |
| style S6 | accept | two "therefore" in a row | second is "hence" |
| style S7 | accept | Math note repeated the step | "This step is called separating the variables; ..." |
| style S8 | accept | a law does not make a quantity change | "By Kirchhoff's law ..., the enthalpy of vaporization falls ..." |
| style S9 | accept | awkward adverbial | "Plotting vapor pressures measured at a few temperatures in this way is a standard route ..." |
| style S10 | accept | verb separated from subject; "N times lower" | "... and is deposited there as ice, because ... only 1.07 Pa, a factor of 58 below that at the product" |
| style S11 | accept | empty Y in "not X but rather Y" | Y names the two mechanisms; one hedge sentence |
| style S12 | accept | dangling participle, pressure that "says" | rewritten with P10 |
| style S13 | accept | container paragraph split the ice-sheet argument | moved to directly after the misconception box |
| style S14 | accept | heading close to Atkins | renamed (above); Derivation retitled |
| style S15 | accept | "for a vapor" is the wrong subject | key idea: "the logarithm of a vapor pressure falls almost linearly with 1/T" |
| style S16 | accept | panel b is negative | caption and long description: "departure ... negative below the line" |
| style S17 | accept | fragment | "(c) The assumption of a constant enthalpy of vaporization is most to blame." |
| pedagogy P1 | accept | sign step skipped | Math note ends with the definite integral, −(ΔvapH/R)(1/T2 − 1/T1) |
| pedagogy P2 | accept | third approximation never placed | "... in front of the integral, because by the third approximation it does not change with temperature" |
| pedagogy P3 | accept | reciprocal step skipped | intermediate ΔvapH/[T(RT/p*)] and the reciprocal shown |
| pedagogy P4 | accept | doubling interval not reproducible | "(ln 2 divided by 5.95% per kelvin)" |
| pedagogy P5 | accept | rearrangement skipped | "multiplying both sides of Eq. ... by −R/ΔvapH and adding 1/T1 gives" |
| pedagogy P6 | accept | 6141 K and 3.714e-4 K⁻¹ unexplained | general form −(ΔsubH/R)(1/T2 − 1/T1) written first |
| pedagogy P7 | accept | same as science S1 | see S1 |
| pedagogy P8 | accept | same as science S8 | see S8 |
| pedagogy P9 | accept | 2.8 times the pressure is not the difference | closing contrasts the temperatures (pond far colder than the 0.51 K shift; sheet base can sit at its melting point); opener "where ice is already close to its melting point"; `s63-gl-ratio` removed |
| pedagogy P10 | accept | relation not written | "Dividing ρgh by the slope ... needs a thickness h = (13.47 MPa)/(ρg), about 1500 m" |
| pedagogy P11 | accept | same as style S13 | see S13 |
| pedagogy P12 | accept | no exercise evaluates the Clapeyron equation; three repeat one calculation | E3 (Denver, a repeat of the Worked example) replaced by benzene at its normal boiling point: Clapeyron slope from ΔvapH and the WebBook molar volumes (3.120 kPa/K, with the cm³ to L step), and the fall of the boiling point for a 1.0 kPa storm drop (0.32 K); label `exr-ch06-bnd-benzene` |
| pedagogy P13 | accept | same as numbers N9 | see N9 |
| pedagogy P14 | accept | cm² to m² step hidden | P2 solution writes 0.50 × 10⁻⁴ m² "because a square centimeter is 10⁻⁴ m²" |
| pedagogy P15 | accept | same as science S3 | see S3 |
| pedagogy P16 | accept | sign of the product and kJ to J left implicit | Worked example shows −(2.045 × 10⁻⁴ K⁻¹) × (−0.4514) and ΔvapH as 40,650 J/mol |
| pedagogy P17 | accept | same as style S7 | see S7 |
| pedagogy P18 | accept | two names for one quantity | term now reads "sublimation pressure, the vapor pressure of a solid, that is, ..." |
| pedagogy P19 | accept | same as style S15 | see S15 |
| pedagogy P20 | accept | Trouton's rule is also an approximation | E4(c) names the three approximations of the Clausius–Clapeyron equation |
| build B1 | accept | long description 178 words | cut to 148 words |
| build B2 | accept | same as numbers N3 | see N3 |
| build B3 | accept | same as numbers N9 | see N9 |
| build B4 | accept | axis label not quantity calculus | "Departure from the line/%" |
| build B5 | accept | panel label belongs upper left | (b) upper left; vertical range of panel b raised to +10% so the label clears the zero line (rendered and checked) |
| build B6 | reject | rendered and checked: Arial's asterisk already sits at superscript height, while mathtext $p^*$ lifts it far above the p and leaves a gap before the slash | none |
| build B7 | reject | no section change; the table CSS is shared | none; for the orchestrator |

## Counts

| Checker | Accept | Reject | Defer |
| --- | --- | --- | --- |
| science (10) | 9 | 0 | 1 |
| numbers (11) | 10 | 1 | 0 |
| style (17) | 17 | 0 | 0 |
| pedagogy (20) | 20 | 0 | 0 |
| build (7) | 5 | 2 | 0 |

## Checks after editing

- `compute/ch06/ch06_03.py` rerun; every `\val` key in the three source files exists; figure
  rendered and inspected (panel label clears the zero line); long description 148 words.
- `build_figures.ps1`, `build_print.ps1`: no undefined references; veraPDF
  `PASS ... sandboxes\s63\book_print.pdf ua2`. `build_html.ps1`: "Conversion complete: No obvious
  problems".
- axe (`audit_all.js`, FILTER for Ch6.S3, Ch6, Ch6.Sx*, Chx*, idx): 12 pages, 48 runs, 0
  violations. The first run found a 320 px overflow on the solutions page (the new E3 solution's
  ΔvapV expression); split at the relation sign, rebuilt, rerun: no overflow. `axe.min.js` removed.
- `prose_stats`: 3,232 words, median sentence 23, 1 short opener, 0.3 colons per 1,000 words.

## Deferred to the editor-in-chief

1. (S5) The skating box states two mechanisms (frictional melting, a liquid-like surface layer)
   with no registry source. Add a checked review source to the registry (the checker suggests
   Slater and Michaelides, Nat. Rev. Chem. 3, 172 (2019), or Rosenberg, Physics Today 58(12), 50
   (2005)), or cut the box to the numbers alone?
2. Notation (from the packet, carried by the writer): *p*\* for the vapor and sublimation pressure;
   phase labels 1 and 2 in parentheses; *ρ*, *g*, *h* in *ρgh*. For the chapter batch.
3. Heading rename "The Clapeyron equation" (style S14) needs a CHANGELOG row.
