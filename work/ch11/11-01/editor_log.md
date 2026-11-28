# Editor log: Section 11.1 Energetic collisions and the activated complex

Editor, 2026-11-13, sandbox `sandboxes/s111`. Brief: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Files changed: `src/ch11_01.tex`,
`src/ch11_01_practice.tex`, `src/ch11_01_solutions.tex`, `compute/ch11/ch11_01.py` (and its
outputs `compute/out/ch11_01.tex`, `figures/ch11_01_{energy,surface}.{pdf,svg,csv}`).

## Root fixes

- **Rounding inside exponents (N1, N2, N3, N4, S6).** RT is printed and used to four figures,
  2.478 kJ/mol (the Worked example's 2478 J/mol); every exponent is printed to four figures
  (5.956, 8.068, 53.03, 62.63, 19.25, −11.46) and the next step is computed from the printed
  value. The script asserts that each printed result agrees with the chain computed from the printed
  inputs with unrounded constants. Results that changed: sucrose Eyring k 6.0 → 5.8 × 10⁻¹¹ s⁻¹;
  trehalose k 4.0 → 3.9 × 10⁻¹⁵ s⁻¹, half-life 5.4 → 5.6 × 10⁶ years; fructose/sucrose predicted
  ratio 2.2 → 2.4 × 10³; C11.2 half-lives 370 → 380 and 60 → 62 years. "Within the rounding" is
  replaced by numbers (14% and 0.37 kJ/mol for sucrose, 15% for trehalose).
- **OH + CH4 against Section 10.4 (P8, S7, P14).** E_min is now said to be set equal to the
  evaluation's activation energy; one passage states that 10.4's 14.3 kJ/mol comes from a single data
  set, that its exponential factor 3.1 × 10⁻³ is therefore larger than this fraction, and that the two
  are different quantities (E_a = E_min + RT/2). 10.4's values are recomputed in the script from
  the Berg et al. table, as `ch10_04.py` does.
- **The potential-energy surface (P1, B1–B4, S11, Y7, Y8).** The text teaches how to read a contour
  map (lines of equal energy, the hiking-map analogy, crowding means steep, valley and pass, why the
  reactant valley runs to the edge). The caption names the lines, the valleys and the dotted line.
  The figure has fewer contours, no white boxes, and labels placed by a check in the script (no
  contour, path or other label inside a label box). The valley ends are labeled outside the frame.
  The path is extended so that panel (b) reaches the valley floor at both ends. The CSV gains the A–B
  and B–C distances and names its units (B–C bond lengths, B–C bond energies). The long description
  is now 148 words and gives the plateau (1) and the pass (0.22). Both alt texts are under 150
  characters.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Sucrose hydrolysis has no solute–solute encounter | Encounter paragraph now speaks of "a reaction between two solutes with a high barrier"; Eyring reference dropped there |
| S2 | accept | Table contradicted the size trend | Text says size alone does not set the order, gives the F + H2 row a hedged reason, and bases the complex-molecule claim on the oriented attacker; F + CH4 approach described the same way in example and text (wide cone around a C–H bond) |
| S3 | accept | 0.53/1.65 = 0.32 contradicted "no conclusion changes" | Correction now "leaves its order of magnitude unchanged but moves F + CH4 from about a half to 0.32"; uncertainty sentence now "more than a third" |
| S4 | accept | Masses do vary | Reason now d² and μ^(−1/2) |
| S5 | accept | Trehalose gap is not rounding | P11.6(b) solution: "15% smaller, as for sucrose" |
| S6 | accept | Same as N1 | Root fix above |
| S7 | accept | Two values for one quantity | Root fix above |
| S8 | accept | Source is pH 8.1 buffer | "In water without an added catalyst" |
| S9 | accept | Unsourced causal claim | "a sugar that some insects and plants accumulate when they dry out" |
| S10 | accept | Long description cited a value off the plot | Figure 11.1 y-axis extended to 10⁻⁶; long description says so |
| S11 | accept | Dotted line unexplained; ends not flat | Caption and long description name the dotted line; path extended |
| N1 | accept | Exponent rounding shifted k | Root fix |
| N2 | accept | Fructose logs | Logs to four figures; ratio 2.4 × 10³ |
| N3 | accept | "Within the rounding" not true | Numbers instead (Quick example text, P11.6) |
| N4 | accept | exp(−5.96) ≠ 2.59 × 10⁻³ | E_min/RT printed as 5.956 (also 8.068, 6.956) |
| N5 | accept | Chapter 1 prints 0.370 nm | s111-dN2-hs to three figures |
| N6 | accept | One-figure input | Half-life "about 400 years"; measured ratio "≈ 2 × 10³ (one figure)" |
| N7 | reject | Three figures keep T Δ‡S = −17.2 kJ/mol closing from the printed Δ‡S; low priority | none |
| N8 | accept | Chapter 3 prints 16.0425 | s111-w-MCH4 to six figures |
| N9 | accept | 10.1 prints a different evaluation | "in the same evaluation" |
| N10 | accept | Heading power borrowed an unrelated key | New key s111-tab-pow; mixed decimals kept (each source's figures), aligned by B5's fix |
| Y1 | accept | Awkward | "The remark of Section 1.2, that …, hence takes the exact form of Eq. 11.2" |
| Y2 | accept | Figure compares 400 K, not 308 K | Reworded |
| Y3 | accept | Elliptic | Distances named plainly |
| Y4 | accept | Clumsy hedge | "we interpret it as a narrow pass" |
| Y5 | accept | Pointer to a later equation and undefined h | Time scale moved after the Δ‡G = 0 limit, where h is named |
| Y6 | accept | Quick example about nine lines | Box keeps Δ‡G and k; comparison and half-life moved to text |
| Y7 | accept | 228 words | 148 words |
| Y8 | accept | Alt texts over 150 characters | 132 and 133 characters |
| Y9 | accept | Two ideas in one paragraph | Split |
| Y10 | accept | Two ideas; interpretation flat | New paragraph, "plays much the part" |
| Y11 | accept | Two ideas | Diameters in their own paragraph |
| Y12 | accept | Evaluation not introduced | "The data evaluation that supplies these pre-exponential factors" |
| Y13 | accept | Stiff | Reworded as suggested |
| Y14 | accept | Said twice | "applies only to such a step" |
| Y15 | accept | Angle undefined | Covered by P4's rewrite |
| P1 | accept | First contour map in the book | Text and caption teach the reading |
| P2 | accept | Math note circular, ln 10 missing | Note now explains why an exponential tail makes the fraction equal the factor; ln 10 ≈ 2.3 |
| P3 | accept | Key step implicit | k(N_F/V)(N_CH4/V) = σv_rel(…) displayed and divided out |
| P4 | accept | Derivation step 2 skipped steps | cos² = 1 − sin² named, b_max solved, disk area over σ |
| P5 | accept | T cancellation skipped | Two-line display before Eq. 11.6 |
| P6 | accept | Note held a result; d(1/T)/dT unnamed | Note keeps the rules (both derivatives named); E_a = Δ‡H + RT derived in the text |
| P7 | accept | h used before named | As Y5 |
| P8 | accept | 10.4 values differ silently | Root fix |
| P9 | accept | Δ‡S used before given; e k_BT/h not printed | Δ‡H, Δ‡S given first; e k_BT/h = 1.7 × 10¹³ s⁻¹ printed |
| P10 | accept | As S1 | As S1 |
| P11 | accept | Set missed A_coll/P and the surface | New P11.2 (OH + CH4 A_coll in both units, P) and P11.5 (reading the surface); 8 practice items, 3 challenges |
| P12 | accept | Read as new, not as 10.4's explanation | Clause tying the 308 K rise to 10.4 |
| P13 | accept | Hard to parse | "(fast pairs collide more often and so count more)" |
| P14 | accept | E_min from E_a unexplained | Folded into the 10.4 passage |
| P15 | accept | Sign step hidden; box long | Δ‡G = 114.2 − (−17.2); box trimmed |
| P16 | accept | 34 words | "at the top of the pass" dropped |
| P17 | accept | Rounding rule unstated | Mantissa above √10 ≈ 3.2 rounds up |
| P18 | reject | Packet asks for both the "bottle" line and the box; the box adds the contrast with an intermediate; low confidence | none |
| P19 | accept | No way in for integration by parts | Hint added to C11.3 |
| P20 | accept | Payoff for 10.4's bent plot | One hedged sentence (T^(1/2) too weak alone) |
| B1 | accept | Surface not usable without sight | CSV columns, units, plateau and pass values |
| B2 | accept | Labels on contours | Labels placed off lines by script check, no boxes |
| B3 | accept | Dotted line unexplained; CSV lopsided | Named; CSV sampled symmetrically |
| B4 | accept | Lengths | As Y7, Y8 |
| B5 | accept | Decimal alignment in print | Phantom digits in the A and P columns (right-aligned columns then align on the point). siunitx S columns were tried first: print and veraPDF fine, but LaTeXML fails on them (test in the scratchpad), so not used |
| B6 | accept | kcal in P11.4, P11.5 | kJ only (now P11.6, P11.7) |
| B7 | see build | Stretched lines depend on the final layout | Checked after the final print build (below) |
| B8 | defer | Style file, not this section's | For the orchestrator: keep `\practicegroup` with its first item in `opchem-print.sty` |
| B9 | accept | Label touches the line | Label moved 0.4 kJ/mol left |

Counts: science 11 accepted; numbers 9 accepted, 1 rejected; style 15 accepted; pedagogy 19
accepted, 1 rejected; build 7 accepted, 1 deferred, 1 checked after the build (B7).

No heading renamed (the style checker found all six clear). Forward pointers: one, to Section 12.2
(delivered per its packet); in-section references to "the end of this subsection" only.

## Progress at shutdown (2026-11-13, 18:35 ET)

- **Flags done:** all 65 decided and edited (science 11, numbers 10, style 15, pedagogy 20,
  build 9; see the table above). All edits are saved in `sandboxes/s111` (section, practice,
  solutions, compute script) and the compute outputs and both figures were regenerated
  (`build_figures.ps1`, exit 0). Values checked: every `\val` key the three files use exists.
- **Flags left:** B7 (stretched print lines) is to be checked in the final PDF; B8 is deferred to
  the orchestrator (style file).
- **Builds run:** HTML (scratch copy of `build_html.ps1` with `--timeout=2400`): "Conversion
  complete: No obvious problems", post-processing done; Table 11.1 cells keep the `num` class, the
  phantom digits come out as hidden text. Print (`build_print.ps1`, 17:48 to 18:35): finished,
  no undefined references or overfull boxes in the log; veraPDF `PASS ... sandboxes\s111\book_print.pdf ua2`. axe audit (filter for Ch11.S1, Ch11,
  Ch11.Sx, Chx, idx) was running in browser tab tab-154 (37 runs done, no result yet); it is lost
  with the shutdown and must be rerun (copy `axe.min.js` back first; it has been removed).
- **Remaining after restart:** the axe audit, the 320 px check
  of the new two-line display in "How often two different molecules meet" and of Table 11.1,
  `tools/column_gaps.py` on the section's pages, a look at Table 11.1's decimal alignment and at
  B7 in the PDF, prose_stats once more (last run: 4,031 words, median 21, 0 short openers,
  1 colon), then the final report.

## After the restart (2026-11-13, 21:50 ET on)

- Print PDF checks: `tools/column_gaps.py --pages 175-181`: 0 columns with a gap over 10%. Table
  11.1 (PDF page 179): the decimal points of the A and P columns line up (1.6, 1.4, 0.0245 and
  0.53, 0.29, 0.0075 start at the same x). Figure 11.2 renders as intended (labels off the contour
  lines, valley ends labeled outside the frame).
- **B7: deferred.** The stretched line "Collision theory alone thus predicts about …" is still
  there (PDF page 177). It is cosmetic, and fixing it needs a reword plus another 45-minute print
  build to check; left for the chapter layout pass.
- prose_stats: 4,031 words, median 21, 0 short openers, 1 colon (0.2 per 1,000), 0 short pairs.
- axe audit restarted in my own tab (tab-156), FILTER
  /^(Ch11\.S1|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/: 25 runs done, 0 results read yet
  when the run was ended by the orchestrator's handback request; `axe.min.js` has been removed
  from the html folder. The 320 px reflow check is part of that audit and is also not yet read.
- Final counts: build 7 accepted, 2 deferred (B7, B8).

## Fix-up round (2026-11-13, evening)

- The restarted audit (tab-156, 17 pages, 68 runs) found 0 axe violations but 320 px overflow on
  Ch11.S1 and Chx1.Sx10. Causes, all from this editor's changes: the reduced-mass display of the
  Worked example (322 px, after N8 made methane 16.0425), the inline Δ‡G line of the Quick
  example (327 px), and the inline N_Aμ chain of the P11.2 solution (409 px). Fixed: unit moved
  into the sentence ("with the molar masses in grams per mole"), the two inline chains split at
  an operator sign. B7 fixed in the same round ("predicts a rate constant of about …"; the line
  is no longer stretched). B7 is now accepted; build counts 8 accepted, 1 deferred (B8).
- Rebuilt: HTML (--timeout=2400) "Conversion complete: No obvious problems"; print veraPDF
  `PASS ...\sandboxes\s111\book_print.pdf ua2`; column_gaps 175-181: 0 over 10%.
- 320 px check in tab-159 (details closed and open): Ch11.S1 319 px, Chx1.Sx10 305, Ch11 305,
  Ch11.Sx1 320, Ch11.Sx2 305; no page wider than the viewport. The full axe rerun in tab-159 was
  at 36 of 68 runs at handback; the earlier full run had 0 violations, and the fix changed only
  the line breaks of three inline formulas.
