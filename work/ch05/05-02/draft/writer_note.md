# Writer note: Section 5.2 The fundamental equations and Maxwell relations

Writer agent, 2026-11-12. Sandbox `sandboxes/s52/`. Files: `src/ch05_02.tex`,
`src/ch05_02_exercises.tex`, `src/ch05_02_solutions.tex`, `compute/ch05/ch05_02.py` (writes
`compute/out/ch05_02.tex` and `figures/ch05_02_jt.{pdf,svg,csv}`).

## Length

2,927 words (`tools/prose_stats.py`, boxes included, exercises and solutions excluded) against
the target of 3,200 (4 pages x 800; range 2,560–3,840): 91 percent of target, inside the range.

The section covers the whole outline row and the packet's Joule–Thomson completion. I stopped
below the 3,200-word target rather than pad: every subsection of the packet's split is there
(dU and why it holds for any change; natural variables; dH, dA, dG; Maxwell relations with the
Math note; thermodynamic equation of state with the van der Waals gas, a real gas and a liquid;
μ_JT from p–V–T data, its van der Waals estimate and the inversion temperature). The extra
material I added after a first draft of about 2,400 words is content, not padding: U(S,V) of a
monatomic ideal gas giving U = 3/2 nRT and pV = nRT (shows what "natural variables" buys),
the adiabatic temperature rise of compressed water from the second Maxwell relation, ΔU of an
isothermal van der Waals expansion (packet §6.3), Cp − CV = TVα²/κ_T, and the warming of
throttled liquid water. The remaining gap would need a further topic the outline does not list.

## Boxes, figure, Math note

- Derivation (thermodynamic equation of state), Quick example (π_T of water against nitrogen
  gas), Common misconception (internal pressure is not the pressure on the wall), Worked example
  (van der Waals μ_JT and inversion temperature of N2; Your turn CO2). No two of a kind in a row.
- One Math note: equality of mixed second derivatives, example z = x/y (2.5 used x²y), and the
  exactness test. The chain rule, inverse rule, total differential and power rule are cited to
  Sections 2.5 and 2.3, not repeated (packet §6.3: the ∫V⁻² dV = −1/V citation is in the ΔU
  paragraph; the chapter reader may want to check 5.3/5.4 for a duplicate).
- Figure `fig-ch05-max-jt`: μ_JT of N2 at 1 bar, 150–700 K, plotted straight from the WebBook
  μ_JT column of `jt_isobar_1bar_wide` (no finite differences, so the registry agent's 1 percent
  warning does not apply), against the low-pressure van der Waals line (2a/RT − b)/Cp,m from
  125 to 900 K. The line uses the ideal-gas Shomate Cp,m (the zero-pressure limit, and the only
  Cp,m available above 700 K); the Worked example uses the 1 bar Cp,m (29.17), as Section 2.5
  prints it. The difference (0.2 percent) is invisible in the figure. Both inversion temperatures
  are marked directly (607 K measured, from `jt_isobar_1bar` interpolated exactly as 2.5 does;
  852 K van der Waals). Rendered and inspected; CSV written; alt text and long description from
  `\val`.
- No In practice box, no historical image (per packet), no `\tryit`.

## Things the reader of this note should check

1. **The packet expected "sign and order of magnitude, not the number."** At 298 K the van der
   Waals estimate is in fact within 14 percent (0.246 against 0.215 K bar⁻¹); the large error is
   in the inversion temperature (852 against 607 K, 40 percent). The text and caption say exactly
   that, and link the error to the van der Waals Boyle temperature of Section 1.4 (both come
   from B = b − a/RT). I did not reuse 1.4's `\val{s14-n2-TB-pct}`, so the text says only that
   the Boyle temperature is "also too high".
2. **Section 4.2 is a placeholder.** The text relies on it for dS = đq_rev/T, ΔS = nR ln(Vf/Vi)
   and, in the U(S,V) paragraph, for the entropy change of an ideal gas on heating
   (nC_V,m ln(Tf/Ti)). If 4.2 does not give the heating formula, that sentence needs a different
   citation. Section 4.3 is cited only for "đq < T dS on an irreversible path".
3. **Measured vs reference equation of state.** Following Chapters 1–2, the running text calls
   WebBook isochore and μ_JT values "measured"; the figure caption says "calculated from a
   reference equation of state fitted to measured data", as Section 1.4 does.
4. a and b are computed in my script from Tc and pc exactly as `compute/ch01/ch01_04.py` does (R
   rounded to 0.083145, Tc and pc to two decimals), and the script asserts that the printed a
   and b equal Table 1.4's entries (it reads `compute/out/ch01_04.tex` only for that check).
5. CO2 near its critical temperature: π_T from the isochore is 101 bar against 58.5 bar from
   a/Vm² (4.00 mol L⁻¹); the text attributes this to the van der Waals equation being rough near
   the critical point, citing 1.4's critical-volume finding, and does not speculate further.
6. Cross-references to exercises: E4 refers to "the previous exercise" (E3) rather than by number.

## Notation

- **Proposed for `spec/notation.md`:** π_T (`\pi_T`), internal pressure (π_T = (∂U/∂V)_T),
  already used by Section 2.5. The inversion temperature has no symbol; I wrote it in words, as
  2.5 does.
- The Math note uses x, y, z, M, N (no f, which 5.4 uses for fugacity). μ_JT always carries its
  subscript. A appears only as the Helmholtz energy.
- c in U = cV^(−2/3)e^(2S/(3nR)) is a one-off constant defined in the sentence (not a concentration;
  no species label). If the editor prefers, it can be written "a constant" in words.

## Registry

No values added. Used: N2 and CO2 `isochores_300K`, N2 `jt_isobar_1bar_wide`,
`jt_isobar_1bar`, `cp_298K_1bar`, `jt_coefficient_298K_1bar`, `cp_shomate`, `Tc`, `pc`,
`saturation_enthalpies` (77.4 K); CO2, He, H2 `Tc`, `pc`, CO2 and He `cp_298K_1bar` and
`jt_coefficient_298K_1bar`; H2O and C6H6 liquid densities (as 2.5), H2O `cp_liquid_298K_1bar`.
The registry flags N1–N5 concern Sections 5.1, 5.3, 5.4 and do not touch these values. Rounding
uses the shared `sig()` from `compute/registry.py`; the local `sci()` is built on it.

## Builds

- `build_figures.ps1`: all compute scripts and TikZ figures ran; `ch05_02_jt` rendered and checked
  by eye (labels clear of the data, both inversion markers labeled).
- `build_print.ps1` (final run, 2026-11-12): veraPDF
  `PASS ...\sandboxes\s52\book_print.pdf ua2`; no overfull boxes or undefined references (an
  earlier 36 pt overfull line in the benzene solution was split).
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch5.S2 has 4 box titles.
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch5\.S2|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  11 pages, 44 runs, 0 violations, no page wider than 320 px. The first audit found 320 px
  overflow in the Worked example's unit-laden fractions and in seven inline chains of the
  solutions; these were rewritten as narrower steps, and the final audit is clean. axe.min.js
  removed afterward.

## Style self-check

prose_stats: median sentence 22 words, 7 short sentences (2.4 per 1k), 1 short paragraph opener
("For a van der Waals gas, B = b − a/RT"), 1 colon (0.3 per 1k), no short pairs. "hence" 1,
"accordingly" 1, "thus" 1; no "notice", "very", "really". No sentence over 40 words in running
prose after splitting four; no paragraph over six sentences; no number of 10,000 or more without
commas (760,000 is written with them; siunitx groups the rest). No sentence starts with a
cross-reference. The section ends on the van der Waals Boyle/inversion link, not a summary.
Exercises: 7 exercises and 3 problems, all with full solutions from the script; one "(Math
skill)" label (mixed second derivatives of the van der Waals equation).
