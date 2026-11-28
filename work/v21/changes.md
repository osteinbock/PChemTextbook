# English version 2.1: what changed from 2.0 (2026-11-24)

All items decided by OS on 2026-11-22 and 2026-11-23 (`work/v2/v2.1_notes.md`, `work/v21/plan.md`). One line per
change, with its reason, in `work/v21/changelog/ch03.md`, `ch10.md`, `ch13.md`, `ch17.md`, `ch25.md`.

| Where | Change |
| --- | --- |
| 13.2 | New: the Stefan–Boltzmann law (Eq. 13.12), σ from h, c and k_B, and the net power skin at 33 °C radiates to walls at 298 K (50 W m⁻²; new registry entry, Kingma et al. 2014). A math note rolled into two sentences to make room. |
| 17.3 | New: the normal Zeeman effect (2l + 1 levels spaced by μ_B B, three lines under Δm_l = 0, ±1, the anomalous effect named); the term-symbol paragraph trimmed, with a forward reference to Section 18.4; "at every angle" in the ring condition. |
| 13.4 | Back to four boxes: In practice "Seeing with electron waves" cut (its idea kept as one sentence), one math note folded into the text. |
| 17.2 | Quick example with Δr and ≈ for a finite shell; the math note on n² growth rewritten plainly. |
| 3.1 | Eq. 3.4: the sum label B(g), and the sentence before it says the sum runs over the gases only. |
| 10.4 | Key idea and summary: the slope "gives the activation energy"; C10.10 with (T/K)^n; "other sets of measurements" for the IUPAC fit; "E_a/R = 1711 K". |
| 25.1 | Practice item: "energy level" in the stem, "two levels" in (c). |
| notation.md | σ also the Stefan–Boltzmann constant, in 13.2 only. |
| Front matter | Prints "Version 2.1" (title page, suggested citation, preface). |
| 10.4 | "E_a/R = 1706 K ± 35 K" no longer breaks after the ±. |
| 13 main-text passages | Fewer numbers (OS, 2026-11-24: "ask what each number is for"; when the equation is displayed above or cited, report the result): 3.2, 4.2 (two), 5.2, 8.3, 9.2, 9.3, 10.4, 12.2, 19.4, 20.4, 24.2, 24.3. No value changed. Reasons per passage in `changelog/numbers.md`. |
| 0.1, 7.2, 11.3 | RT in kJ only; O₂ solubility in °C only; the first Euler step as −2, 2, 0.98, 1.02 (the table keeps four decimals). |

Effects elsewhere: equations after Eq. 13.11 are renumbered by one (13.12 → 13.13, …), so cross-references in
Chapters 22, 23, 25 and 26 and in the solutions print the new numbers; a few index entries of Chapter 13 move one page.
No other text changed (page-by-page text comparison with the v2.0 PDF: 54 pages differ, every difference one of the
above).

Result (final build, 2026-11-24 11:39): 649 pages (as 2.0), PDF/UA-2 pass, no undefined references; HTML 241 pages,
axe-core 964 runs with 0 violations, 320 px reflow FAIL 0 (the same five overhangs as 2.0); regression against 2.0:
0 untraced. Against the morning's 2.1 candidate (`releases/OpenPChem_v2.1rc1_2026-11-24_0138.pdf`): 45 pages differ,
all on the pages of the rows added on 2026-11-24 or later pages of the same chapter (`pdf_diff_v21b.txt`).
