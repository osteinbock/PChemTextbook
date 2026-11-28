# Editor log: Section 6.2 When two phases coexist

Editor, sandbox `sandboxes/s62`, 2026-11-12. Files edited: `src/ch06_02.tex`,
`src/ch06_02_exercises.tex`, `src/ch06_02_solutions.tex`, `compute/ch06/ch06_02.py` (and the
figures and `compute/out/ch06_02.tex` it writes). Read in full: CLAUDE.md, the five rule files,
the packet, agents/README.md, agents/editor.md, the writer note, the five flag files,
`work/ch06/registry_values.md`, `work/ch06/flags_registry.json` (registry flags N1-N6 touch no value
this section uses), and the last rows of spec/CHANGELOG.md.

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | Shift of the vapor from 1 bar against the liquid-ice gap does not decide sublimation (also pedagogy P2) | Freeze-dryer exercise rewritten: gives the vapor pressure of ice at 263.2 K (260 Pa, IAPWS sublimation equation via the script); (a) vapor at 100 Pa against ice, RT ln(100/260) = -2.09 kJ/mol; (b) liquid-ice gap 220 J/mol by Eq. dgtrs; (c) order of the three phases, so the ice sublimes; solution checks against the 253 K crossing of Figure 6.2. Keys e4-psub new, e4-ln and e4-dg recomputed, e4-ratio dropped |
| science S2 | accept | "too small to matter" is the wrong criterion (also pedagogy P5) | Misconception reply: "only where T times the difference in molar entropy is smaller than the difference in molar enthalpy" |
| science S3 | accept | Quantifier order made one pressure work at every temperature | "At any given temperature, a low enough pressure therefore gives the vapor the lowest chemical potential" |
| numbers N1 | accept | formatting.md §7 thousands comma | s62-vratio prints "1,600" (format as in ch04_04.py) |
| numbers N2 | accept | Same registry values print as 70.0 and 188.8 in Section 4.4 | E1 entropies to one decimal; answers unchanged (350, 944, 594) |
| numbers N3 | accept | Section 4.2 prints 9.866 kJ/mol and 35.40 J/(K mol) | E5 prints 9.866, 9866, 35.40; T dS now 9512 (4 figures), so (a) and (b) both give 354 |
| numbers N4 | accept | 30.14 L/mol is the real-gas value; 3.1 and 4.2 print the ideal 30.6 | Text says "a measured molar volume of"; ratio unchanged |
| numbers N5 | accept | 196.5 and 180.2 carry four figures from a step of 100 bar | Chose the flag's second option: "by exactly 100 bar"; rounding each to three figures (197, 180) would leave a printed gap of 16.3 that the printed values do not give |
| numbers N6 | accept | formatting.md §7 (K alongside °C) | E4 and P3 give the kelvin value in parentheses |
| numbers N7 | accept | The solution compared the curve value with itself | New key s62-p1-left10 (220 - 7.0 = 213), compared with ex-curve (213) |
| style S1 | accept | "the liquid solid" reads as a phase (also pedagogy P8) | Both captions: "Ice is drawn as a dashed line, the liquid as a solid line, and the vapor as a dash-dot line" |
| style S2 | accept | Figure 6.2 alt text hard to parse (also build B3) | Alt text: "... the vapor line crosses the ice line at 253 K; the liquid is never lowest." (about 145 characters) |
| style S3 | accept | Repeated the Math note and the figure paragraph | Paragraph cut to two sentences: the Math note's result for the chemical potentials, then why solids melt and liquids boil |
| style S4 | accept | Lead-in stated the Derivation's first display (also pedagogy P12) | Deleted the sentence on G as a sum over the phases; the closing sentence pointing to the Derivation stays |
| style S5 | accept | "does as much as" has no object | "a change of one kelvin accordingly shifts the chemical potential as much as a change of about 35 bar in pressure" |
| style S6 | accept | Comma chain hid the causal steps | Split into two sentences as suggested |
| style S7 | accept | "grows ... toward negative values" | "falls without bound" (Section 5.4's wording) |
| style S8 | accept | Contorted negation | "the liquid never has the lowest chemical potential, at any temperature" |
| style S9 | accept | "more than ice can hold" pictures ice holding vapor | "The vapor around the droplets is at p*(l), above the vapor pressure of ice, p*(s), so it condenses ..." |
| style S10 | accept | "times less than" | Resolved by the S1 rewrite; the sentence no longer exists |
| style S11 | accept (in part) | Median 23 words | Split the two sentences the flag names (pressure cooker; enthalpy against entropy); median still 23; no further sentences split, to keep the edit minimal |
| style S12 | accept | A balance is not an entropy | "this balance gives the entropy of transition" |
| style S13 | accept | Idiom "stays put"; ambiguous "which" | "...beside a deeper valley; the ball stays there until something lifts it over the rim." |
| style S14 | accept | Idiom | "The units agree" |
| style S15 | accept | "0.10 of RT"; "only" twice | "only 0.10 RT"; second "only" removed |
| style S16 | accept (in part) | Fingerprint thin, targets not quotas | One "therefore" changed to "hence" (equilibrium paragraph); no "we" sentences added |
| style S17 | accept (in part) | Box restated the enthalpy-entropy paragraph | Two sentences of the reply merged into one; the box keeps its criterion (S2) and its number |
| pedagogy P1 | accept | "the previous problem" pointed at the CO2 problem | Cloud problem (c) now states the curvature term and Δ_fus C_p = 38.2 J/(K mol) itself; no cross-reference (exercise labels give no number in the HTML edition); solution says "curvature term" |
| pedagogy P2 | accept | Same as science S1 | See S1 |
| pedagogy P3 | accept | e^0.10 = 1.11 step not shown | Kept the sentence and showed the step: "because ln(p2/p1) = 0.10 gives p2/p1 = e^0.10 = 1.11, the exponential undoing the logarithm"; new key s62-ex-fac |
| pedagogy P4 | accept | Two logarithm steps unexplained | "(the derivative of ln p is 1/p)" and "RT ln(2p/p°) − RT ln(p/p°) = RT ln 2" |
| pedagogy P5 | accept | Same as science S2 | See S2 |
| pedagogy P6 | accept | "exists only" contradicts metastable liquids | "the liquid is the stable phase only in a window between two crossings" |
| pedagogy P7 | accept | "more than RT" pointed the wrong way | Dropped the RT comparison for diamond; the gap now cites Section 5.3, which prints the same 2.9 kJ/mol; the section's last sentence already says equal potentials do not give rates. Key s62-RT298 removed |
| pedagogy P8 | accept | Same as style S1 | See style S1 |
| pedagogy P9 | defer | A schematic three-line panel is a new figure, a design question for the editor-in-chief | None |
| pedagogy P10 | accept | Sign step silent | "... = Δ_fus S (T_trs − T), with the minus sign taken into the second bracket" |
| pedagogy P11 | accept | Unit identity without origin | "because 10^-6 m^3 × 10^5 Pa = 0.1 J" |
| pedagogy P12 | accept | Same as style S4 | See style S4 |
| pedagogy P13 | accept | Labels on the band (also build B1) | See build B1 |
| build B1 | accept | Labels touching the band | Panel (a) "ice" offset −0.18 → −0.32 kJ/mol, panel (b) "liquid" −0.35 → −0.9; rendered at 300 dpi and in grayscale: both clear of the band |
| build B2 | accept | goldA is not a figure fill | Band now #E7DCC4 (gold tint, figures_and_accessibility.md §3); still visible in grayscale |
| build B3 | accept | Same as style S2 | See style S2 |
| build B4 | accept | CSV headers read "mu" and "mol-1" | Headers "Ice, chemical potential/(kJ mol−1)" etc., with the true minus, as the Chapter 1 CSVs write units |

Counts: science 3 accepted, 0 rejected, 0 deferred; numbers 7/0/0; style 17/0/0; pedagogy 12/0/1;
build 4/0/0.

## Changes outside the flags (from the task brief)

- Statements of Chapter 5 results now follow `book/src/ch05_03.tex` and `ch05_04.tex`:
  dG = V dp − S dT is cited to Section 5.2 (`sec-ch05-maxwell`), as 5.3 does; the two slopes of G to
  Section 5.3; "for one mole of a pure substance the same equations hold with the molar quantities"
  (5.3's wording), and the slopes of μ_B as those of the molar Gibbs energy because μ_B = G_m
  (5.4's wording, cited to `sec-ch05-fugacity`). Replaces "Dividing by the amount ...".
- Diamond's 2.9 kJ/mol matches s53-di-dG (2.9) and is now cited to Section 5.3.

## Questions for the editor-in-chief (deferred)

1. P9: add a small schematic panel (not to scale) with all three lines of water at 1 atm and both
   crossings, or keep the two to-scale zoomed panels (the writer's reason: at full range the ice
   and liquid lines differ by about 2 percent of the axis)?
2. Notation batch for Chapter 6 (from the writer note, not decided here): p* for the vapor pressure
   of a pure liquid or solid (used as p*(l), p*(s) in the cloud problem and its solution);
   μ_B(1), μ_B(2) for generic phases in the Derivation and Eq. coe-equal, which look like μ_B(l);
   T_trs; Δ_trs G = μ(new) − μ(old), molar; Δ_fus C_p (liquid minus ice); μ_H2O as the axis label.

## Builds and checks

- `python -I compute/ch06/ch06_02.py`: all asserts pass (including the new ones: vapor at 100 Pa
  below ice at 263.15 K, consistent with the 253 K crossing). Both figures rendered at 300 dpi and
  in grayscale and inspected: labels clear of the band, band visible in grayscale.
- `build_figures.ps1`: completed (only MiKTeX "not checked for updates" notices).
- `build_print.ps1`: no undefined references, no errors; veraPDF
  `PASS ...\sandboxes\s62\book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems"; no ltx_ERROR or merror in Ch6.S2,
  Ch6.Sx2, Chx1.Sx5.
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch6\.S2|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab, closed afterward; axe.min.js removed): `{pages: 12, runs: 48, viol: [], overflow: []}`.
- `prose_stats.py`: words 2,968, median sentence 23, short sentences 0.7 per 1k, short openers 0,
  colons 0.3 per 1k, short pairs 0.
