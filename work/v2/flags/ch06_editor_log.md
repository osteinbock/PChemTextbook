# Chapter 6 lead: checker step and flags

2026-11-21/22, Chapter 6 lead (Opus 5.5, high effort), sandbox `sandboxes/v2c06`.

## The four checkers could not be started

Step 2 of `work/v2/prompts/lead.md` asks for four fresh checker agents (science, numbers, style, build). Both
attempts to start them (about 23:05 and 23:35 ET) were refused by the harness: "Concurrent subagent limit reached.
You can run 20 subagents at once. Do not retry." The other overnight leads and their checkers held all 20 slots. So
there are no `ch06_<role>.json` flag files. The lead ran the four roles' mechanical checks itself (below); an
independent read by fresh checkers is still owed and should run before or after the merge, when slots are free.

## Checks the lead ran in place of the checkers

- Numbers: all four compute scripts rerun in a scratch copy; `compute/out/ch06_0[1-4].tex` byte-identical to the
  sandbox. Every changed value is listed in the changelog (24 printed values plus new keys), all intended; figure CSV
  files unchanged against v1. Regression `compare.py`: 87 differences, 0 UNTRACED; no item without a solution, no
  dangling reference.
- Science (self-review): the Ehrenfest equation re-derived (dV_m = V_m(α dT − κ_T dp) in both phases, equal V_m and
  dV_m, so dp/dT = Δα/Δκ_T); the PC-232 bound (S°(CO2, g, 298.15 K) bounds the gas entropy at 216.6 K and 1 atm from
  above, so 19 J/mol bounds every change over 0.089 K, against the vapor's 2.94 kJ/mol lead); PC-091 (0/0 at the
  critical point); PC-093 signs (h < 0 for θ > 90°, depth −h).
- Found and fixed by the lead during the self-review: the P6.10 solution printed gains of 491 and 451 J/mol with a
  guard-digit gap of 41 J/mol, which a student cannot reproduce; the gains now carry the four figures of the molar
  volumes (491.3, 450.5) and the gap is 40.8 J/mol.
- Style: D23 rescreened by script after the edits (no remaining opener ending in math without a comma); serial
  commas rescreened; prose statistics per section (short openers and colons unchanged except one colon in the new
  6.3 paragraphs: 0.6 per 1,000 words); letter entries checked against the diff.
- Build: see the Build section of `work/v2/changelog/ch06.md`.

## Flags

None recorded (no checker ran).

## Fix editor: decisions on the four checkers' flags (2026-11-22)

The four independent checkers ran after the slots freed (science 2, numbers 4, style 20, build 1 flags). Every flag
was accepted; none rejected or deferred.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | Precise measurements give the He-4 lambda heat capacity a sharp, finite, nearly logarithmic peak; "grows without bound" holds for a fluid at its critical point | 6.3: "rises to a sharp, nearly logarithmic peak …, and the heat capacity of a fluid grows without bound at its critical point" |
| science S2 | accept | With two enthalpies printed, "the difference" was ambiguous | P6.16(c): "most to blame for the error in (b)?" |
| numbers N1 | accept | 376.2 − 373.12 gives 3.1, not the printed 3.0 | C6.10: s64-p2-T printed to five figures, 376.15 K |
| numbers N2 | accept | 28.2/26.39 gives 6.9%, not 6.7% | C6.7: s63-p1-pb printed as 28.17 bar |
| numbers N3 | accept | 1.63/0.330 gives 4.9, not 5.0 | P6.9: s62-e2-vap printed as 1.634 kJ/mol |
| numbers N4 | accept | 280.1 − 273.16 gives 6.9, not 7.0 | Quick example 6.1: boiling point 280.12 K, span 6.96 K |
| style S1 | accept | "no enthalpy" misread; long sentence | "so the enthalpy and the volume of transition are zero. Instead, the second derivatives …" |
| style S2 | accept | repeated list as a paragraph opener | "The transitions treated so far share a feature …" |
| style S3 | accept | two ideas in one paragraph | new paragraph at "Few real transitions …" |
| style S4 | accept | elementary step skipped | "equating the two changes and dividing by V_m gives Δα dT = Δκ_T dp, so that …" |
| style S5 | accept | chain of appositives | the bound written as one product, S° × ΔT ≈ 19 J/mol |
| style S6 | accept | "does not change" twice | "leaves its pressure unchanged, this difference stays the same" |
| style S7 | accept | "Lowering … lowers" | "Releasing the pressure at the end lowers …" |
| style S8 | accept | "so as long as" misread | sentence split: "… restore the pressure. As long as …, the gauge therefore reads …" |
| style S9 | accept | formatting §7 form | "room temperature (298 K)" |
| style S10 | accept | "a drop of 1.43 K" ambiguous | "so the 1.43 K by which the weight of the ice lowers that point decides …" |
| style S11 | accept | "unnamed" tells the student nothing | "in a subglacial canyon" |
| style S12 | accept | screen-reader clarity | long description of Fig. 6.8: "(h is measured upward and is negative here). Its meniscus …" |
| style S13 | accept | "its" ambiguous | "so the water level in the beaker does not change" |
| style S14–S18 | accept | D23 sites the first pass missed | 18 commas in 6.1–6.4, the Fig. 6.6 caption and two 6.2 solutions |
| style S19 | accept | letter incomplete | D24 entry now names 2.21 × 10⁷ Pa and "at 1 atm" |
| style S20 | accept | 65 words is "about 60", not "under 60" | letter: "about 60 words" |
| build B1 | accept | the long description of Fig. 6.7 should match the prose | s63-fig-long: "298 K" |

Changelog and letter updated for every change. Gate after the fixes: below.

## Gate after the fixes (2026-11-22)

Compute scripts rerun; print 63 pages, no undefined reference, veraPDF PDF/UA-2 PASS, column gaps 0 (pp. 13–31);
LaTeXML "Conversion complete: No obvious problems"; axe-core 4.14 on 8 pages (Ch6.S1–S4, Ch6.Sx1, Ch6.Sx2, Chx6.Sx1,
Chx5.Sx1; 320 and 1000 px, details closed and open): 32 runs, 0 violations, no page wider than 320 px;
`tools/v2_reflow_check.py` on the same pages: FAIL 0, OVERHANG 0; `compare.py`: 97 differences, 0 UNTRACED.
