# Editor log: Section 26.1 The canonical ensemble

Editor agent (claude-opus-5-5), 2026-11-15. Brief: `work/prompts/part5_checks/26.1_editor.md` with
`editor_common_v4.md` and `writer_part5_2026-11-15.md`. Sandbox `sandboxes/s261`.

## Root points of the brief, and where they were fixed

| Root point | Fix (once) | Flags it closes |
| --- | --- | --- |
| Figure 2 fitted to its own data | Interaction paragraph rewritten: the fit follows all 10 values within 0.7 cm3/mol from 150 to 700 K and crosses zero at 410 K "where the data do at 409 K"; it shows that a steep wall and an r^-6 well carry B through its sign change and cannot test the potential, because its parameters were chosen to match these values; "in good agreement with" removed. Caption: finding limited to 150-700 K, and "so the agreement is a property of the fit, not a test of the potential" | S3, S6, P2, ST13 |
| Viscosity verdict rests on one set | "The set of C0.x, a single published fit to argon's viscosity, has a well depth of only k_B x 93.3 K ... That set serves the viscosity but not B." No parameters from other sets added. C1(b) says "the set fitted to the viscosity of argon in C0.x"; its solution says "This viscosity set ... its well" | S4, ST12 |
| (dU/dbeta)_V = -<E^2> + U^2 written out | "Together, (dU/dbeta)_V = -<E^2> + U^2, and with U = <E>," before Eq. 26.3 | P3 |
| Product rule | Math note now opens with the product rule, cited to Section 0.2 | P4 |
| C2 recast | C2 is now two different gases A and B: (a) excess 2N ln 2 exactly, factorials cancel; (b) for one gas, ln(2N)! - 2 ln N! = 2N ln 2 by Stirling, so the excess vanishes; (c) k_B times 2N_A ln 2 = 11.5 J/K equals the mixing entropy of Eq. 7.9 (new key s261-c2-kex, asserted equal to s261-mc-smix). The misconception box is unchanged | P1, ST17 |
| Figure 26.1 data table one sorted grid | Script writes the sorted union of the two grids, no duplicate 1.00 (asserted); header "N = 10,000" | B1, N8 |
| Relative spread in the lead | "The spread of that energy relative to its mean falls with the size of the sample" | S1 |
| a = b counting holds for integer spin only | "A pair with a = b appears once, which is right for particles of integer spin; for particles of half-odd spin, which Section 18.3 keeps out of a shared state, the term should not appear at all. ... miscounts the second"; later "now miscounted" | S2 |
| Thirteen significant figures | Script counts from the leading digit of the printed U (10^3 J) to that of the printed spread (10^-9 J): 13, asserted | S5, N1 |
| 0.08% | Percentage computed from the printed 12.48 and 12.47 | N2 |
| k_B T = 4.116e-21 J | From the exact k_B, asserted against Section 12.2's printed s122-p3-kTa (the constants page's value); P6 answers unchanged | N3 |
| Copper 24.442 | Printed to five figures, asserted against s133-cu-cp298 and s42-p2-cpCu; Your turn answers unchanged | N4 |
| 1% width 0.975-1.025 | Bounds found by root finding to three decimals, asserted | N7 |

## One row per flag

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Only the relative spread falls with N | Lead sentence (root) |
| S2 | accept | 18.3 teaches both cases; the "as it should" is boson-only | Derivation 26.1, two places (root) |
| S3 | accept | Fit reproduces its own data; not evidence | Interaction paragraph (root) |
| S4 | accept | One set (Svehla 1962) cannot speak for viscosity fits in general | Text, C1 item and solution name the one set; final verdict attached to that set; no recalled HCB values (root) |
| S5 | accept | Thirteen, from the printed U and spread | Script (root) |
| S6 | accept | Data cover 150-700 K only | Caption (root) |
| S7 | accept | Q grows with T only with energies counted from the lowest state | Clause citing Section 25.2 |
| S8 | accept | Ergodic statement garbled | "spends a fraction of the time in each state equal to the fraction of the copies that are in that state at any one instant" (with ST5) |
| S9 | accept | Separation of momenta and positions is the classical limit | "In the classical limit, which suits argon, the motions of a monatomic gas still separate from the positions." |
| N1 | accept | Same as S5 | Script (root) |
| N2 | accept | Printed result from printed inputs | 0.06% -> 0.08% (root) |
| N3 | accept | Constants page prints 4.116 | Script, assert against Chapter 12 (root) |
| N4 | accept | Same value prints the same way across chapters | 24.44 -> 24.442 (root) |
| N5 | accept | Values earlier chapters print must be asserted | Asserts added: Ar C_V,m (s24-tab-ar-cv), H2O C_p,m (s31-w-cp), N2 molar mass (s11-M-N2), Cu V_m (s53-Vm-cu), B at 150 and 700 K and T_B (s13-fig-b-long) |
| N6 | reject | 832 is half of the printed 1663 (831.5), which the rule "printed results follow from printed inputs" requires; either reading is defensible | none |
| N7 | accept | Two decimals understated the interval | Long description 0.975-1.025 (root) |
| N8 | accept | Same as B1 | Script (root) |
| N9 | reject | The registry note in work/ch25 is outside this section's files and prints nowhere; the section prints its own correct values (T_B 319 K) | none; for the orchestrator to correct the note if wanted |
| P1 | accept | C2 repeated the box | C2 recast with two different gases (root) |
| P2 | accept | Same as S3 | Interaction paragraph and caption (root) |
| P3 | accept | Sum of the two product-rule terms not written | Line before Eq. 26.3 (root) |
| P4 | accept | First use of the product rule in Chapter 26 | Math note, cite Section 0.2 (root) |
| P5 | accept | One-line identity, style_guide §5a | "Because U is a constant equal to <E>, the variance is <E^2> - 2U<E> + U^2 = <E^2> - <E>^2." |
| P6 | accept | Math note read as if the chain rule were new; reciprocal step unsaid | Math note: "The chain rule, used above for Eq. 26.2, also differentiates 1/Q"; "so its reciprocal is dT/dbeta = -k_B T^2" |
| P7 | accept | The -1 in the exponent was unexplained | One sentence: states between E and E + dE are the slope of the count, proportional to E^(3N/2-1) dE, each with e^(-beta E) |
| P8 | accept | N! orders cited at no cost | "(N! counts the orders of N objects, Section 4.1)" |
| P9 | accept | Single atom's 82% stated three times | Sentence cut from the Worked example; the verdict stays |
| P10 | accept | Figure 2 label floated; color alone tied it | Labels moved next to their series and name them: "from isotherm data (squares)" beside the 150 K square, "Lennard-Jones, fitted (curve)" under the curve at high T; rendered and checked |
| B1 | accept | Out-of-order CSV and duplicate row | One sorted grid (root) |
| B2 | accept | Display split across pages | First three lines of the variance align* end with \\* |
| B3 | accept | Same as P10 | Figure 2 labels |
| ST1 | accept | Idiom in the opening sentence | "far from fixed" |
| ST2 | accept | "Both observations" pointed back three sentences | Opening reordered: calorimeter and Chapter 2 in one sentence, then "Both observations are true.", then Chapter 25 against the crowd |
| ST3 | accept | Boltzmann factor attached to nothing | "with a probability proportional to the Boltzmann factor" |
| ST4 | accept | "Mental copies"; ensemble equated with a number | "an imagined collection of a large number N of copies" |
| ST5 | accept | Same as S8 | Same edit |
| ST6 | reject | The sentence adds the formula and the normalization; not a repeat | none |
| ST7 | accept | 40-word sentence opened with a cross-reference, "which" misattached | "The entropy of Section 26.2 is built from k_B ln Q; without the N!, joining two one-mole samples of the same gas would raise it by the entropy of mixing of Eq. 7.9, 11.5 J/K, a gain no measurement finds." (the section's one forward pointer, kept) |
| ST8 | accept | One-sentence announcing paragraph | Deleted; the Math note follows the paragraph on the single N! |
| ST9 | accept | Elliptical ending | "just as it has twice the volume and twice the energy" |
| ST10 | accept | "Bracket" for round parentheses | "the term in parentheses" (twice) |
| ST11 | accept | Garden path | "replaced by the integral of the Boltzmann factor of the total potential energy over the positions of all the molecules" |
| ST12 | accept | Near-tautological closing in the voice file's own frame | Closing now "That set serves the viscosity but not B." (with S4) |
| ST13 | accept | Same as S6 | Caption (root) |
| ST14 | accept | Long insertion between subject and verb | "This condition holds for molecules that can be told apart by where they sit, such as ..." |
| ST15 | reject | "Independent molecules" is a plain standard term; the match is unsure (low confidence) and the revised rule 4 keeps standard names | none |
| ST16 | accept | Same as P6 | Math note opening (P6's first option) |
| ST17 | accept | Same as P1; fixed by recasting C2, box kept as the evidence | C2 (root) |

## Beyond the flags

- C2's new $\ln(2N)!$ did not parse in LaTeXML; written $\ln[(2N)!]$, which parses. Eq. 26.6's second line
  written `&{}\times\int ... \left( ... \right)`; LaTeXML still reports "not_parsed" for that integral (MathML is
  produced, as a flat row). It was there before this edit; left for the build of the merged chapter.
- A long inline chain in C2's solution split for the 320 px reflow.

## Checks after editing

- Compute script: exit 0, all asserts pass (new: thirteen figures, Ar C_V,m, H2O C_p,m, N2 M, Cu V_m and C_p,m,
  k_B T against Chapter 12, B grid ends against Figure 1.7's long description, sorted CSV, 0.975/1.025, C2 k_B
  times the excess equals 2R ln 2).
- Figures rebuilt; Figure 26.2 rendered and inspected (labels beside their series).
- `tools/si_comma_check.py`: 0 hits in siunitx (one plain-math hit in Chapter 1's copy, not this section).
- prose_stats: 3,175 words (target 3,200), 155 sentences, median 20, 9 short (2.8 per 1,000), 0 short openers,
  1 colon (0.3 per 1,000), 0 short pairs.
- Final print build: veraPDF PASS (PDF/UA-2), no undefined references. HTML build: 4 warnings (2 image sizing, the
  sandbox's usual; 2 not_parsed on Eq. 26.6, as noted above).
- column_gaps pages 4-8: 0 columns with a gap over 10%.
- Headless axe (audit_s261.js, packet FILTER): 24 pages, 96 runs, 0 violations, no page wider than 320 px;
  axe.min.js removed afterward.

Counts: science 9 accepted, 0 rejected, 0 deferred; numbers 7 accepted, 2 rejected (N6, N9), 0 deferred;
pedagogy 10 accepted; build 3 accepted; style 15 accepted, 2 rejected (ST6, ST15), 0 deferred.
No heading renamed. No deferred questions; the writer's notation proposals (E_i, script N, Delta E_rms,
E_p(r)) remain open in the writer note for the part editor.
