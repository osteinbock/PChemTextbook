# Editor log: Section 1.4 The van der Waals equation and the critical point

Editor, sprint wave 1, 2026-11-11. Sandbox `sandboxes/s14`. Files edited: `src/ch01_04.tex`,
`src/ch01_04_exercises.tex`, `src/ch01_04_solutions.tex`, `compute/ch01/ch01_04.py`,
`registry/data.json` (one new constant, below). Figures rebuilt from the script.

## Orchestrator instructions applied (not flags)

- **Boyle temperatures** (orchestrator note, corrected mid-run): NIST densities are now reduced
  to Z with the R of the NIST equations of state, 8.31451 J K-1 mol-1, added to the sandbox
  registry as `constants.R_eos_srd69` with its sources (the four equations of state) and a note
  restricting its use; the CODATA R stays everywhere else. B(T) is the intercept of the straight
  line of (Z - 1)/rho against rho, as before; T_B is the zero of a cubic spline through B(T) on
  the stored 50 K grid instead of a straight line between 300 and 350 K (400 and 450 K).
  Results: N2 326.2 K, Ar 408.5 K, printed in whole kelvins as **326 K** and **409 K**, the values
  the orchestrator gave for Section 1.3. The same R_EOS reduction is applied to every other NIST
  density in the section (corresponding-states Z, the worked example's Z, P3); no printed value
  changed except the argon B at 300 K (-15.1 to -15.2 cm3 mol-1).
- **Merge note**: add `constants.R_eos_srd69` to `book/registry/data.json` together with the four
  `isotherms_Tr_1.2_2.0` entries (N11); Section 1.3 may add the same constant under another key.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | Nitrogen at 300 K does solidify at very high pressure; only a separate liquid is ruled out | Lead: "never forms a separate liquid, however hard it is compressed" |
| science S2 | accept | The paragraph put the measured flat line and the real liquid on the van der Waals loop; the equal-area line lies at 45.0 bar | Real liquid described without the loop; equal-area pressure computed in the script (`s14-loop-peq`, 45.0 bar) and stated as "well above the measured vapor pressure" |
| science S3 | accept | Agreement at 100 bar is fortuitous (26% off at 125 bar on the same measured isotherm) | One sentence added after the agreement: "partly fortunate; at 125 bar ... 26% too large" (`s14-ex-p2`, `s14-ex-pct2`) |
| science S4 | accept | CO2 is elongated, not "long and rodlike"; nitrogen is linear too | Suggested wording (more elongated; orientation-dependent attraction) |
| science S5 | accept | Showcase pair was the worst-agreeing one | Pair changed to nitrogen (151 K) and methane (229 K), new key `s14-cs-ch4-T12` |
| science S6 | accept | 2.3% printed as "2" made "within 2%" untrue | Printed with one decimal (2.3), same fix as numbers N6 |
| numbers N1 | accept | 50 K linear interpolation biased T_B high | New method (above): 326 K; overestimate now 31% |
| numbers N2 | accept | Same as N1 for argon | 409 K; overestimate now 24% (509/408.5) |
| numbers N3 | accept | Printed terms did not subtract to the printed p | Terms printed with four figures (54.56, 14.63 bar), assertion in script |
| numbers N4 | accept | Same for E1 | 120.5 and 36.84 bar, assertion in script |
| numbers N5 | accept | Table a, b did not reproduce from the printed Tc, pc, R | Tc and pc printed to two decimals, a with four decimals, R as 0.0831446; a and b computed from the printed Tc, pc; assertion that the table reproduces from its own entries |
| numbers N6 | accept | See science S6 | `s14-cs-spread-simple` with one decimal |
| numbers N7 | accept | Hand-typed numbers in Figure 1.2 alt text and long description | All built from axis limits, Tr variables and the data |
| numbers N8 | accept | 3b had one more figure than b | `s14-e3-3b` to three significant figures (0.111) |
| numbers N9 | accept | B printed with two figures where three are justified and match the arithmetic | -22.4 cm3 mol-1, assertion in script |
| numbers N10 | accept | ZRT did not follow from the printed Z | ZRT and the estimate from the printed Z, T and p (10.90; 8.44 mol/L); the solution's "within 2%" became "2% below it" because the estimate is 2.003% below |
| numbers N11 | accept | Sandbox registry lacks five fields of the book registry | No section change; merge instruction recorded above |
| style S1 | accept | 47-word sentence | Split in two |
| style S2 | accept | 54-word sentence in the Math note | Suggested four-sentence version |
| style S3 | accept | "hence" five times | Two removed (lines 57 and 323; "then" at 323); three remain |
| style S4 | accept | Opening sentence restated the two corrections | Deleted; paragraph opens with the limiting case |
| style S5 | accept | Box repeated the lead's CO2 example | CO2 sentences cut from the box |
| style S6 | accept | Values stranded after the location | Suggested rewrite |
| style S7 | accept | Same stranding in the long description | Long description split as suggested |
| style S8 | accept | "By a wide margin", "a few percent" replace numbers the section has | Replaced with Zc 0.375 against 0.229-0.304 and the 2.3% spread |
| style S9 | accept | Closing sentence repeated the pair and paired N2 with the outlier CO2 | Sentence deleted (with pedagogy P10) |
| style S10 | accept | Missing serial commas | Added (section text, table note, Figure 1.2 caption) |
| style S11 | accept | Missing serial commas | Added in E1.5 and P1.2 |
| style S12 | accept | Missing serial commas | Added in the E1.2 and P1.2 solutions |
| style S13 | accept | Missing serial commas | Added in the Figure 1.2 long description |
| style S14 | accept | Division of the second condition by 2 was unstated | "and dividing the second equation by 2" |
| style S15 | accept | Same as numbers N7 | See N7 |
| style S16 | accept | "Momentarily" and a hanging appositive | "At one temperature, that of the solid curve in Figure 1.1, they merge into a single point where the isotherm is flat, while it falls everywhere else. This point is the critical point." |
| style S17 | accept | Inverted relative clause | "whose speeds are set by the temperature" |
| style S18 | accept | Anthropomorphism | "The ideal gas law cannot describe this" |
| style S19 | accept | Colloquial | "their physical meaning decides among them" |
| style S20 | accept | Claim without a number | One sentence: water (a 5.5349, Tc 647.10 K) against helium (a 0.0346, Tc 5.20 K), from the table keys |
| style S21 | accept | Zc defined only inside the skippable Derivation | Defined with `\term` in the running text (with pedagogy P7) |
| style S22 | accept | Alt text overstated "on one curve" | "fall nearly on one curve" |
| style S23 | accept | Forward pointer to Section 6.1 is five chapters away; voice_textbook.md §6.4 (rule file) wins over the packet's allowance | Pointer dropped; the section now has no forward pointer |
| style S24 | accept | Idiom; these are units | "The units are consistent" |
| style S25 | accept | "Critical constants" probably matches an Atkins subheading, and the subsection does more | Renamed "Van der Waals constants from critical data" (subsection, not an outline title) |
| pedagogy P1 | accept | Bracket choice unexplained; it fails for the Your turn | Two sentences on choosing the bracket (above b; ideal value when attractions dominate, a larger value otherwise) |
| pedagogy P2 | accept | Bisection never shown working | First halving step (midpoint 0.158, sign +, lower half kept) and the 12 steps to an interval below 0.0001, all from the script |
| pedagogy P3 | accept | Expanded line missing | Display of p Vm^3 - p b Vm^2 = RT Vm^2 - a Vm + ab added |
| pedagogy P4 | accept | Powers, chain rule, division by 2 and the step to 3b implicit | Terms written as powers, n = -1 and -2, chain rule named, division by 2, quotient rule for powers, Vm/3 = b |
| pedagogy P5 | accept | Steps described in the wrong order and skipped | Tc/pc quotient displayed; rearranging, inserting b and squaring in order |
| pedagogy P6 | accept | Factoring and the R cancellation hidden | Clauses on RT = 8aTr/(27b) and 3bVr - b = b(3Vr - 1) |
| pedagogy P7 | accept | See style S21 | Zc defined in the critical-volume paragraph; the box keeps the 3/8 algebra |
| pedagogy P8 | accept | Equal Z at equal pr, Tr needs equal Zc; the table is itself a test | Sentence Z = Zc pr Vr / Tr after Eq. 1.7; figure paragraph cites the near-equal Zc of N2, Ar, CH4 (0.286-0.290) against CO2 (0.275) |
| pedagogy P9 | accept | Box repeated the lead and sat far from where Tc is taught | CO2 sentences cut; box moved to follow the critical-point paragraph |
| pedagogy P10 | accept | End-of-section summary | Closing sentence deleted; the section ends on its own consequence |
| pedagogy P11 | accept | Mixed message N2/CO2 | See science S5 |
| pedagogy P12 | accept | Tc scales with a/b, not a | "a large a relative to b" |
| pedagogy P13 | accept | Quick example used a before it was given | a of CO2 stated in the box with a table reference |
| pedagogy P14 | accept | "Dividing V by n" did not describe the step | "Writing V = nVm ... cancels n from both terms" |
| pedagogy P15 | reject | A number on the last line of a three-line display group is standard, and nesting aligned in equation risks the 320 px reflow and the MathML tagging | none |
| pedagogy P16 | accept | Solution printed only signs | The four values of the cubic printed from the script |
| pedagogy P17 | reject | One message per panel (figures_and_accessibility.md §2); the text now gives the measured and the equal-area pressures in numbers | none |
| build B1 | accept | 373 px inline chain in the E1.1 solution | Chain split: Vm - b stated first, then RT/(Vm - b) = 120.5 bar |
| build B2 | accept | Figure 1.2 floated past the chapter summary | Figure environment moved before "Written in reduced variables"; in the sandbox PDF it now prints on the page of its first reference, before the chapter summary (recheck after the merge) |
| build B3 | accept | Legend circle touched data markers | Legend placed in the empty band between the two reduced temperatures (rendered and checked) |
| build B4 | reject | The overlap is the figure's message; the caption says "nearly the same", the long description gives the ranges, and the CSV holds every value | none |
| build B5 | accept | Same as numbers N7 | See N7 |
| build B6 | defer (orchestrator) | Repeated title attributes come from the shared HTML pipeline, which this role may not edit | none |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 6 | 0 | 0 |
| numbers | 11 | 0 | 0 |
| style | 25 | 0 | 0 |
| pedagogy | 15 | 2 | 0 |
| build | 4 | 1 | 1 |

## Deferred

- B6 (to the orchestrator, not a question for the editor-in-chief): the solution links' title
  attributes repeat the section number once per preceding exercise; fix in `postprocess_html.py`
  or the LaTeXML binding.
- No questions for the editor-in-chief.
