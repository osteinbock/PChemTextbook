# Chapter 6 editor log: chapter reader's flags

Chapter editor, 2026-11-12. Flags: `work/ch06/flags_chapter.json` (C1–C23). Working copy:
`sandboxes/c06/`; only Chapter 6 files changed (`src/ch06_opener.tex`, `src/ch06_0N*.tex`,
`compute/ch06/ch06_0N.py`, `figures/ch06_02_three.*` new). Registry values untouched.

Printed forms chosen for the whole chapter (each from one registry key, rounded with the shared
`sig()` or to fixed decimals, matching Chapters 1–5 where they print the quantity): normal melting
point of water 273.15 K (as 4.2; 6.3 keeps 273.1525 K only in its Clapeyron comparison); triple
point of water 273.16 K and 611.657 Pa (`H2O.p_triple`, sig 6); triple point of carbon dioxide
216.59 K and 5.18 bar (`CO2.p_triple`, sig 3); critical temperature of water 647.10 K (as 1.4);
normal boiling point 373.12 K and 1 atm = 1.01325 bar (as 3.1, 4.2); dry ice 194.7 K (3.1 and 4.2
say "about 195 K"); fusion of water 6.007 kJ mol⁻¹ and 21.99 J K⁻¹ mol⁻¹ (as 4.2); graphite–diamond
pressure of 5.3, 1.5 GPa.

Owners of repeated examples: freeze-drying, 6.3 (In practice box); the ice column under a glacier,
6.3; the 7 mK shift of the melting point from the triple point to 1 atm, 6.3; diamond at room
conditions, 6.2 (the metastable term). The other sections refer to the owner.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener was the one-line stub, without a number or the chapter's real scope | `ch06_opener.tex`: Why it matters (69 words; La Paz boiling-point drop and supercritical CO₂ at 200 bar, 320 K, both through `\val`); Before you start (55 words) with `\ref`s to 1.4, 3.1, 4.2, 5.3, 5.4, 2.2, 2.4 |
| C2 | accept | Three printed values for one quantity | `s61-w-Tm` now 273.15 (6.1 lead, melting point, solutions, long description); 6.2 and 4.2 already 273.15; 6.3's 273.1525 stays as the computed value of its comparison |
| C3 | accept | Triple points printed at four precisions | Water: 611.657 Pa in 6.1 (`s61-w-pt`, sig 6), 6.2 (`s62-ptp`), 6.3 (`s63-pt-Pa`; `s63-ptp-bar` 0.00612 bar removed, text now "611.657 Pa"). CO₂: 5.18 bar and 216.59 K in 6.1, 6.2 P (`s62-p2-p`, `s62-p2-T`, results recomputed from printed inputs, unchanged at their figures), 6.3 (`s63-co2-pt`); 6.1 E3 now gives 5.18 bar instead of 0.51795 MPa (`s61-c-pt-MPa`, `s61-atm-MPa` removed); CSVs follow |
| C4 | accept | 647, 647.1, 647.10 K for one value | `s63-Tc`, `s64-Tc` now 647.10 K from `H2O.Tc` |
| C5 | accept | 373.1 K and 1.013 bar in 6.4 against 373.12 K and 1.01325 bar elsewhere | `s64-Tb`, `s64-pex`; the 22 K, 0.3 K and 3.1 K results are unchanged |
| C6 | accept | 194.69 K in 6.3 against 194.7 K in 6.1 | `s63-di-Tmeas` to one decimal |
| C7 | accept | 6.01 / 22.0 in 6.2 against 6.007 / 21.99 in 4.2 and 6.3 | 6.2 prints 6.007 kJ mol⁻¹ and 21.99 J K⁻¹ mol⁻¹ by 4.2's route; products recomputed from printed values (Example gap 220 J mol⁻¹, E2 330 J mol⁻¹, P1 15.7 K, P3 440 J mol⁻¹, all unchanged at their figures). Section 3.1's 6.01 at the triple point is outside this chapter: the Chapter 3 editor's call |
| C8 | accept | The long description printed 1.54 GPa where 5.3 and the text print 1.5 GPa | `s61-fk-long` and the carbon CSV take 5.3's printed 1.5 GPa |
| C9 | accept | The 7 mK step told in 6.1 and 6.3 | 6.3 owns it; 6.1 drops its two numbers and points to Section 6.3 (`s61-w-dp-MPa`, `s61-w-Tm-diff` removed) |
| C10 | accept | Freeze-drying in three sections, twice with the same 100 Pa and 253 K | 6.3's In practice box owns it. 6.1's Quick example replaced: ice warmed at 1.00 kPa melts at 273.16 K and boils at 280.1 K, a 6.9 K liquid window (new `s61-qe-*` keys). 6.2: lead says "ice at low pressure"; the 100 Pa paragraph ends by naming "the freeze-dryer of Section 6.3"; `exr-ch06-coe-dryer` reset as snow in dry winter air (same numbers) |
| C11 | accept | Three ice-column calculations; 6.3 owns the glacier | `exr-ch06-coe-glacier` now ice and water squeezed by a chosen 250 bar in a laboratory press, three parts; ρ, g, h keys removed; solution follows |
| C12 | accept | 6.2's Derivation repeated 5.4's argument step for step, and its slopes were re-derived | Derivation box replaced by two sentences citing Section 5.4 (two phases in place of the two regions); Eq. `eq-ch06-coe-equal` kept; the slopes introduced as those of 5.4, re-derivation from 5.2/5.3 dropped. "The derivation took…" now "The argument took…" |
| C13 | accept | 6.3 re-displayed 6.2's equality with the same gloss | Display and gloss replaced by a citation of Eq. `eq-ch06-coe-equal`; the d*μ* display inside the Derivation stays (it is the step used) but cites Eqs. `eq-ch06-coe-dmudt` and `eq-ch06-coe-dmudp` |
| C14 | accept | Diamond at room conditions told five times | 6.1's paragraph cut to one sentence pointing to Section 6.2, which keeps it as the example of "metastable"; 6.1 P (c) already cites 6.2 and stays |
| C15 | defer | Notation decision for the part editor (*μ*<sub>B</sub>(1) against *μ*<sub>B</sub>(l), primes or named phases) | None needed now: after the edits (1) and (2) appear only in Eq. `eq-ch06-coe-equal` (phases named in words) and in 6.3's Derivation, never in a sentence beside (l) |
| C16 | defer | Notation decision (*p*\*(l) against a subscript or words) | None |
| C17 | accept | 6.3 cited 1.4 for something 1.4 does not say | Citation moved to Section 6.1 for the merging of liquid and vapor |
| C18 | accept | Wrong cross-reference, and partial derivatives are in use since Chapter 2 | Sentence on the curly ∂ dropped |
| C19 | accept | 5.3 already says G<sub>m</sub> curves downward | One clause citing 5.3; the water numbers kept; the *C*<sub>*p*,m</sub>/*T* clause dropped |
| C20 | accept | 7.3 will cite a three-phase *μ*–*T* plot the chapter did not show; the figure was cheap from 6.2's existing model | New Figure `fig-ch06-coe-three` (ice, liquid, vapor at 1 atm, 248.15–398.12 K; caption, alt text, long description, CSV through `\val`), introduced before the two magnified panels; forward sentence now names both shifts (freezing point down, boiling point up) |
| C21 | accept | 6.4's second Math note restated the power rule; inline log rule repeated 6.3's Math note | Second Math note points to the first; inline rule replaced by a pointer to 6.3's Math note |
| C22 | reject | The canner exercise practices the Your turn's method at the other end of the guides' stated range, ordinary practice within one section; the suggested replacement (the 8850 m summit) is the high-altitude setting the 6.3 packet excludes | None |
| C23 | reject | Low-confidence suggestion; part (c) asks the student to apply the stated conclusion to the drops just computed, which is legitimate practice, not an error | None |

Counts: 19 accepted, 2 rejected, 2 deferred (both notation, to the part editor with
`notation_proposals_ch06.md`).

Checks after the edits (sandbox `c06`): all four Chapter 6 compute scripts rerun; build_figures,
build_print and build_html complete; veraPDF `PASS ... book_print.pdf ua2`; axe-core on the 16
Chapter 6, exercise, solution and index pages (64 runs, 320 px and 1000 px, details closed and
open): no violations, no overflow at 320 px.

Notes for the orchestrator: Section 7.3 can cite `fig-ch06-coe-three` for both colligative shifts.
Section 3.1 prints the enthalpy of fusion at the triple point as 6.01 kJ mol⁻¹, against 6.007 in
4.2 and Chapter 6 (Chapter 3 editor). The labels `der-ch06-coe-equal` and the keys removed above were
used nowhere outside Chapter 6.
