# Editor log, Chapter 7 (version 2)

Chapter 7 lead, 2026-11-22.

## Checker round: not run

The four checker agents (science, numbers, style, build) could not be started: the Agent tool refused all four
with "Concurrent subagent limit reached (20) ... Do not retry", while the other chapter leads of wave 1 were running.
No `work/v2/flags/ch07_<role>.json` exists, so there are no flags to accept, reject or defer. The chapter needs this
round before it is merged; the orchestrator can start the four checkers with the prompt of `work/v2/prompts/lead.md`
once slots are free.

## Lead's own checks in place of the round (not independent)

- Regression: `compare.py` against v1, Chapter 7, with the changelog: 126 differences, 0 UNTRACED.
- Numbers: all five scripts rerun; every changed `\val` (49 numeric values and six long descriptions) is listed in
  the changelog. On review, three guard-digit changes contradicted the rule "data the text states are used as
  stated" and were undone before the final build: the K_H ratio (27, from the table), the equimolar benzene–toluene
  partial pressures (0.505 + 0.195 bar, from the stated 1.01 and 0.389 bar) and the plasma osmotic pressure (7.29 bar,
  with the stated density 0.993 kg/L).
- Build: print short book with no undefined references and no overfull boxes; veraPDF PDF/UA-2 PASS; HTML
  "Conversion complete: No obvious problems"; axe-core 4.14 on the eight Chapter 7 pages at 320 and 1000 px, details
  closed and open: 32 runs, 0 violations, no page overflow; `tools/v2_reflow_check.py`: one FAIL, the ln W display of
  7.2 that the lead had joined (310 px in a 298 px column), so the join was undone; the final figures are in the
  changelog's build section.
- Style: `tools/prose_stats.py` on 7.1–7.5 before and after: short openers, colons and short pairs unchanged.
- Figures: Figs. 7.2, 7.4 and 7.9 rendered and looked at (new axis labels and term labels clear of the curves).

## Fix round (2026-11-22, after the four checkers ran)

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | defer (other chapter) | Ripple of OS [055] into 26.2; the coordinator assigns it to the Chapter 26 lead | listed under "Needed elsewhere" |
| science S2 | defer (other chapter) | Same, ch26_01 solution | listed under "Needed elsewhere" |
| science S3 | accept | Intercepts give μ − μ* only for the molar quantity | "applied to the Gibbs energy of mixing per mole of mixture" (7.4, PC-099 text) |
| science S4 | accept | The drop at the freezing point is smaller, not similar | "an even somewhat smaller drop" in the P7.13 answer |
| numbers N1 | accept | D25: four digits ungrouped | `s75-e6-RT` 2,479 → 2479 |
| numbers N2 | accept | Units restored in the Fig. 7.10 long description | "0.05 mol/kg of CaCl2 (ionic strength 0.15 mol/kg)", "0.1 mol/kg (ionic strength 0.3 mol/kg)"; remaining trims recorded in the changelog |
| numbers N3 | accept | OS should see every step whose printed operands no longer give the printed result | Letter D24 entry lists the ~20 steps; question 2 points to it |
| numbers N4 | accept | Changelog slip and count | n(g) 0.25 mol; 47 printed values (two changed keys are not printed) |
| numbers N5 | accept | D24(c) in the 7.5 narrative | 7.5:7 and 7.5:250 → 298 K (`s75-T-r`); A_DH, Fig. 7.10 caption, Example 7.5 keep 298.15 K |
| style S1 | accept | Key idea 39 words | "…in proportion to the mole fraction of dissolved particles; …" (33 words); letter count corrected |
| style S2 | accept | D23 in a sentence the PC-470 edit wrote | "At x = 0, this slope …" |
| style S3, S4 | accept | D23 misses in edited lines | commas added (7.2) |
| style S5 | accept | D23 misses | five commas (7.2 Key idea, 7.1:244, two solutions of 7.5, one of 7.3) |
| style S6 | accept | Misparse after PC-558 | "…a B–B pair, and when the molecules are similar…" |
| style S7 | accept | Same as N2; trims now recorded | see N2 |
| style S8 | defer to OS | Whether γ, p, a follow x_ethanol is morning question 1 | none |
| style S9 | accept | Said the heat twice | "Although the mixing itself exchanges no heat, …" |
| style S10 | accept | 43-word sentence | split; "Each component accordingly has …" |
| style S11 | accept | Equation as a noun phrase | "Condensing the first bubble of vapor in the Your turn of Example 7.4, with y_A = 0.622, …" |
| style S12 | accept | Two "so" | semicolon form |
| style S13 | accept | Ambiguous "along it" | "along a tie line" |
| style S14 | accept | Comma splice exposed by PC-664 | semicolon |
| style S15 | reject | The triage item PC-871 asks for the basis of the 13% feed explicitly | none |
| build B1 | accept | Same as N2 | see N2 |
| build B2 | accept | Alt text contradicted the new caption | "…partial pressures and their sum are straight lines; measured totals lie close to the sum." |
