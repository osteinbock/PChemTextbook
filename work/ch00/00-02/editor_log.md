# Editor log: Section 0.2 Functions, derivatives and integrals in physical chemistry

Editor agent, 2026-11-13. Prompt `work/prompts/editor_common_v4.md` plus the orchestrator's root points.
Sandbox `sandboxes/s02`. Files edited: `src/ch00_02.tex`, `src/ch00_02_practice.tex`,
`src/ch00_02_solutions.tex`, `compute/ch00/ch00_02.py` (and its outputs). No registry entry added.

## Root points (orchestrator) and how they were fixed once

| Point | Change |
| --- | --- |
| One value per printed factor | Misconception: "2.31 times ..., and the factor is ln 10" now "ln 10 times the true 8.02 d" (key `s02-mc-ratio` dropped; script asserts 18.5 d = 2.303 x 8.02 d). Decade time now printed by the route the text shows, 8.02 d/0.301 = 26.6 d (was 1/0.0375 = 26.7 d). Worked example: "6.65 half-lives" dropped; the check ends "between 48.1 and 56.1 d, where the answer lies". P0.4: RT printed as 2.910 kJ/mol and ln 3 as 1.0986, so the chain gives 6.39 kJ, the one-step value (asserted). g printed as 9.807 (as in 6.3, 6.4, 7.3); 14.7 m/s and 11.0 m unchanged |
| Figure 0.2 | Pressure axis raised to 6.5 bar (YMAX variable, used in set_ylim and the long description), so the 6.19 bar point at 4 L is drawn; the darker strip is now a gold rectangle with a 0.6 pt slate outline (slate on the gold tint passes 3:1). Long description says "outlined" |
| Ibuprofen and exposure | Text: "Once past its peak, the concentration ... falls in nearly the same way. We treat that fall as exponential, an approximation while the drug is still being absorbed". Area paragraph: the pharmacologists' attribution dropped; exposure is now stated as the section's own definition (area under the whole curve from the dose onward), and the area after the peak "leaves out the rise to the peak and is only part of it". C0.1 says "Treat the fall ... as exponential"; C0.1(b) solution says "into the area after the peak" |
| Argon Lennard-Jones (S3) | C0.2: "sigma and epsilon are parameters. Fitted to the viscosity of argon gas, they are ...". No Aziz well depth |
| Integration taught too thinly | Power rule for integrals used on the falling stone (distance as the area under v = gt, limits step shown) and in new P0.6 (work to separate a +e/-e ion pair, integral of r^-2 from 300 pm to infinity, limits step in the solution; e and epsilon_0 from the registry); "read backward" replaced by one line each showing the derivative reversed; limits step shown for the ibuprofen area (0 - (-1/k)) and ln 2V - ln V for the gas; quotient rule derived from the product rule in a two-line display; (a/b)^x = a^x/b^x added to the exponent rules with its one-clause reason |
| semi-log plot | 0.2 keeps the \term, now defined as "a plot with the logarithm of a quantity against a variable on an ordinary linear axis", attached to the ln N against t plot; the base-10 logarithmic axis follows as the common way to draw it. 10.2's "a plot of ln[A] against t, a semi-log plot" agrees. Orchestrator tells the Chapter 10 editor to drop 10.2's bold |
| Lead and repeats | Lead's last sentence cut; dN/dt paragraph de-duplicated; chain-rule restatement cut; blood-pH box ends without repeating 15%, 0.06, 0.30 (natural-log sentence and key `s02-bl-lnfac` dropped); "top" once |

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | fall after the peak is an approximation | see root point "Ibuprofen and exposure" |
| S2 | accept | exposure is the whole-curve area; clause unsourced | definition stated as the section's own; C0.1(b) "area after the peak" |
| S3 | accept | parameters are a viscosity fit | C0.2 says so |
| S4 | accept | true only for an ideal gas | lead: "An ideal gas that expands ..." |
| S5 | accept | iodine-131 sentence tied to ibuprofen figure | merged with Y2 |
| S6 | accept | rule fails for a = 0 | "(a ≠ 0)" added |
| S7 | accept | causal claim unsourced | box ends "which makes the pH a convenient way to report the acidity of blood" |
| S8 | accept | point above the axis | Figure 0.2 axis to 6.5 bar |
| N1 | accept | 2.31 vs 2.303 | "ln 10 times the true 8.02 d" |
| N2 | accept | 26.7 vs 26.6 | decade time 8.02 d/0.301 = 26.6 d, route printed |
| N3 | accept | g prints 9.807 in Part I | g = 9.807 |
| N4 | accept | long description vs axis | axis 6.5 bar from a YMAX variable |
| N5 | accept | 6.65 vs log2 100 = 6.64 | half-life count dropped; bracket in days |
| N6 | accept | 6.40 vs 6.39 | RT 2.910, ln 3 1.0986, 6.39 kJ |
| N7 | accept | comments wrong | P5 comment explains the synthetic 71.1 MBq datum; P3 comments 0.0166 and 0.050 |
| Y1 | accept | announcement | sentence cut |
| Y2 | accept | said twice | merged sentence |
| Y3 | accept | restatement | sentence cut |
| Y4 | accept | dense, repeated numbers | ln sentence and final repeat cut (wording per S7) |
| Y5 | accept | "top" three times | reworded |
| Y6 | accept | serial comma | both places |
| Y7 | accept | duplicate \term | 0.2 keeps it; 10.2 for the Chapter 10 editor |
| Y8 | accept | awkward | P0.4 reworded |
| Y9 | accept | awkward | "kept to a third figure for the steps below" |
| Y10 | accept | announcement | "The rules for derivatives give it ..." |
| Y11 | accept | overclaim | "The first and third rules have direct uses in decay" |
| Y12 | accept | one term | "base-10 logarithm" |
| Y13 | accept | mixed construction | Your turn reworded |
| Y14 | accept | figure draws no chords | "approached by chords on the curve of Figure 0.1(a)" |
| Y15 | accept (light) | fingerprint light; optional | one "therefore" now "hence"; no other change |
| Y16 | accept | as S8 | Figure 0.2 |
| P1 | accept | power rule for integrals unused | falling stone in the text; new P0.6 with n = -2 |
| P2 | accept | blanket "read backward" | one line per rule |
| P3 | accept | limits skipped | a = -k named, 0 - (-1/k) line, e^0 = 1 |
| P4 | accept | (a/b)^x missing | added with reason |
| P5 | accept | quotient rule not shown | two-line derivation from the product rule |
| P6 | accept | two definitions of semi-log plot | definition broadened so 10.2's use agrees; 10.2 drops bold (orchestrator) |
| P7 | accept | Chapter 10's two-point k | sentence cut |
| P8 | accept | proportionality stated twice | proportionality sentence cut in the first subsection |
| P9 | accept | d ln x/dx without reason | one sentence from x = e^y |
| P10 | accept | used before taught; repeated later | sentence cut |
| P11 | accept | rule not named | "by the rule a^x/a^y = a^(x-y)" |
| P12 | accept | partial notation unpracticed | P0.3 solution writes (∂p/∂T)_V = nR/V |
| P13 | accept | variable of the power rule | "applied with t as the variable" |
| P14 | accept | as S8 | Figure 0.2 |
| B1 | accept | clipped curve | axis 6.5 bar |
| B2 | accept | strip 1.4:1 | slate outline |

Counts: science 8 accepted; numbers 7 accepted; style 16 accepted; pedagogy 14 accepted; build 2
accepted. None rejected or deferred.

## Builds and checks

Final builds after the restart (2026-11-13, 21:50–22:49), from the current source, with
`book_print.aux` and `.toc` deleted first.

- `build_print.ps1`: no undefined references; veraPDF
  `PASS ...\sandboxes\s02\book_print.pdf ua2`. Chapter 0 numbers as 0 (Figure 0.1–0.2, Eq. 0.1–0.5,
  P0.1–P0.6, C0.1–C0.2). Section 0.2 is on printed pages 2–7 (PDF pages 4–9).
- `column_gaps.py --pages 4-9`: 0 columns with a gap over 10%.
- HTML (scratchpad copy of `build_html.ps1`, `--timeout=2400`): "Conversion complete: No obvious
  problems". The earlier 320 px overflows (doubling integral, ibuprofen area) were fixed by splitting
  those displays into more `align*` lines.
- axe (`audit_all.js` logic, FILTER `/^(Ch0\.S2|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations, no page wider than 320 px. `axe.min.js` removed afterward.
- prose_stats: 3,823 words (target 4,000), median 19, 0 short openers, 0.3 colons per 1,000 words.

## Progress at shutdown (2026-11-13, 18:32)

- **Flags done:** all 47 decided and edited (science 8, numbers 7, style 16, pedagogy 14, build 2;
  all accepted, none rejected or deferred), plus every root point of the orchestrator. All edits are
  saved in `sandboxes/s02` (`src/ch00_02.tex`, `_practice.tex`, `_solutions.tex`,
  `compute/ch00/ch00_02.py`); the compute script has been rerun (all asserts pass) and
  `build_figures.ps1` completed (Figure 0.2 rendered and inspected: axis to 6.5 bar, outlined strip).
- **Flags left:** none. prose_stats after the edits: 3,823 words, median 19, 0 short openers,
  0.3 colons per 1,000 words.
- **Builds run:** HTML build 1 completed ("Conversion complete: No obvious problems"); axe on 17
  pages, 68 runs: 0 violations, but `Ch0.S2.html` overflowed 320 px (the doubling-integral and the
  ibuprofen-area displays). Both displays split; HTML build 2 completed: 0 violations, still a 3 px
  overflow from the first line of the ibuprofen-area display, now split once more (in the source).
  Print build 1 was stopped to pick up the first fix; print build 2 failed on the truncated `.aux` it
  left; print build 3 and HTML build 3 were stopped at 18:31 for the shutdown (no s02 lualatex or
  LaTeXML process remains). No veraPDF result yet for the edited source.
- **What remains:** delete `sandboxes/s02/book_print.aux` and `book_print.toc` (the stopped build may
  have left them truncated), then run `.\build_print.ps1` (veraPDF) and the HTML build
  (scratchpad copy `build_html_s02_editor.ps1`, `--timeout=2400`); axe audit with the FILTER (copy
  `axe.min.js` into `html/`, remove it afterward); `column_gaps.py` on the section's pages; fill in
  "Builds and checks" and report.
