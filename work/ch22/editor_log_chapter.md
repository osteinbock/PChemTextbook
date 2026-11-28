# Chapter 22 editor log (chapter reader's flags)

Editor of Chapter 22, 2026-11-15, model claude-opus-5-5, brief `work/prompts/part4_checks/ch22_editor.md`.
Working copy `sandboxes/k22` (short book of Part IV). Flags: `work/ch22/flags_chapter.json` (C1-C25) and the
Chapter 21 reader's items that concern Chapter 22 (rows marked 21-…), as the brief lists them.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener still printed the stub (error) | `ch22_opener.tex`: Why it matters (67 words; CO's bond length through `\val{s222-ex-r0}`; greenhouse effect and organic identification named, not retold) and Before you start (ten prerequisites by `\ref`) |
| C2 | accept | Two HCl dipoles (1.093 D at r_e, 1.1085 D in v = 0) looked contradictory | 22.3: one clause where the v = 0 value appears, saying it lies a little above the r_e value of Table 22.2 and Section 19.4 |
| C3 | accept | hcN_A printed 11.96 in 22.5, 11.963 elsewhere | `ch22_05.py`: `s225-c3-hcna` to five figures (11.963); result 30.0 kJ/mol unchanged |
| C4 | accept | The v = 1 population of HCl was computed in 22.1 and 22.3 | 22.3 item `prc-ch22-vib-hot` keeps only the Hermite and hot-band parts; it takes N1/N0 from the 22.3 text at 298 K and from P22.x of 22.1 in the 1500 K flame (`ch22_03.py` reads 22.1's printed ratio) |
| C5 | accept | "Which absorb IR" asked in 22.3 and 22.5 | 22.5 `prc-ch22-nor-gases`: part (a) dropped; the stem states that CO and HCl absorb (Section 22.3); solution and answer trimmed |
| C6 | accept | 22.1 owns Figure 22.2 and the beta-carotene/benzene pair (decision) | No change in Chapter 22; Chapter 23's editor makes 23.1 cite 22.1 |
| C7 | accept | Two misconception boxes opened "Some students" | 22.4: "A common picture of a Raman line is light emitted by a molecule that first absorbed the laser light." |
| C8 | defer | One isotope markup for the book is a book-level decision (macro) | Inside Chapter 22, mechanical unification to the prescript form: all 40 `\mathrm{H^{35}Cl}`-type markups now `\mathrm{H}^{35}\mathrm{Cl}`, like `^{12}\mathrm{C}^{16}\mathrm{O}` |
| C9 | accept | R was a ratio in 22.1 and the gas constant in 22.5 | 22.1 `chl-ch22-lig-oximeter` and solution: the ratio written A_red/A_ir throughout; 22.5's RT kept (gas constant), which the notation batch reports |
| C10 | accept | 22.4 said 13.3 subtracted observed lines; it built lines from terms | 22.4: "Where Section 13.3 found each line as a difference of two terms, here we subtract two lines to leave only the terms they do not share." |
| C11 | accept | 22.3's Answer lines ran into the last sentence | `ch22_03_solutions.tex`: every "Answer:" in its own paragraph (blank line before it), 8 of 8 |
| C12 | accept | Generic absorber J met the quantum number J in 22.1 | 22.1 text, practice and solutions: [B] (notation.md §3); two absorbers written with B and C |
| C13 | accept | HCl's r_e printed 127.5 pm in 22.3, 127.46 elsewhere | `ch22_03.py`: `s223-re` and Figure 22.3's long description at 0.01 pm (127.46) |
| C14 | accept | One constant at two precisions within 22.3 | `ch22_03.py`: HCl's nu_e printed 2990.95 and HBr's 2648.98 in text and items, as in the table; dependent results (dF, Example comparison, DCl) recomputed from the printed values, unchanged at their precision except the HBr spacings (third decimal) |
| C15 | accept | 17.7 against 17.89 kJ/mol unexplained | 22.3: clause "which is the anharmonic value against the harmonic 17.89 kJ/mol of Table 15.3" (`s223-hcl-E0h-kJ`, computed in 22.3's script) |
| C16 | accept | 22.1's item used the r_e step 21.19 cm-1, 22.2 the measured 2B_0 | `ch22_01.py`: step = 2(B_e - alpha_e/2) = 20.88 cm-1 from the registry, as 22.2; stem cites Section 22.2; populations recomputed |
| C17 | accept | Same maxima printed with different rounding in 22 and 23 | 22.1 already prints 254.8 and 451.0 nm; no change in Chapter 22 |
| C18 | accept | Four hot temperatures (1000, 1500, 2000 K) in five items | One flame at 1500 K through 22.1's `s221-p3-T`: 22.2 `prc-ch22-rot-jmax` (cell 1000 K to the flame), 22.3 hot band (via C4), 22.4 `prc-ch22-ban-flame` (2000 K to 1500 K); 22.4's Raman thermometer ratio 0.100 to 0.107 so its answer is that flame, 1500 K; scripts assert 22.1's value |
| C19 | accept | 22.1 stated the point of 22.4's misconception | 22.1: the last two scattering sentences cut to one clause ("while the dashed line ... marks no level of the molecule") |
| C20 | accept | 22.4 re-taught rotational parity | 22.4: cites the inversion of Section 22.2 in one sentence; the cos theta example removed |
| C21 | accept | 22.2 and 22.3 opened their first subsections alike | 22.3: "As Section 22.2 did for the rotor, we divide the levels ... by hc and obtain the vibrational terms" |
| C22 | accept | 3N - 6 and the normal-mode definition taught in 21.3 and again in 22.5 | 22.5: one sentence cites 21.3 for the six motions set aside and the normal modes; the Math note keeps the linear case only; the repeated definition removed |
| C23 | accept | Isotope item repeated 16.3's ratio test; "which" item half repeated 22.2 | 22.4 `prc-ch22-ban-isotope` now asks B_1 and r_1 of H37Cl (130.3 pm, the H35Cl value; `ch22_04.py` new keys); `prc-ch22-ban-which` asks only rotational Raman and cites 22.2 for absorption |
| C24 | accept | Linear approximation used in 22.1, explained only in 22.3; 22.3 cited 15.3's odd-function note | 22.1: one-line explanation at first use (value and slope at zero), written e^-u = 1 - u (x is a coordinate there); 22.3's Math note now cites 22.1 for it, and 22.3 cites 22.1's odd-function note |
| C25 | accept | 425.62 ppm opened 22.3 and 22.5's box; ppm defined at the second use | 22.3 defines ppm (micromoles per mole) at first use; 22.5's box refers back to Section 22.3's value |
| 21-C24 | accept | 22.5's count used ammonia, which 21.3 counts | 22.5 `prc-ch22-nor-count` (a): phosphine, PH3 (6 modes); the registry holds no PH3 fundamentals, so the solution's check against measured fundamentals is stated for (b) to (e) only |
| 21-species | accept | Species printed A_1 inside \mathrm | 22.5: \mathrm{A}_1, \mathrm{B}_2 as in Chapter 21 |
| 21-methane | accept | Methane's C-H range includes the Raman-only stretch | 22.5 Table note: methane's lower value (2917 cm-1) is its A_1 stretch, Raman only (Section 21.3) |
| 21-gu | accept | 22.1's 1s to 2s argument should be the atomic instance of 21.3's g/u rule | 22.1: cites 21.3's g/u rule at the start of the hydrogen example; the closing sentence that pointed to 21.3 removed; the rule is not taught again |
| Notation batch | defer | `notation_proposals_ch22.md` goes to the editor-in-chief | Inside Chapter 22: the ratio R (22.1), the absorber J (22.1), r as a ratio (22.4 thermometer, now N1/N0), x and y of the Birge-Sponer Math note (22.3, now the plot's own variables) and x in 22.5's Planck challenge (now the exponent written out) each removed, so each symbol has one meaning per section. Left for the batch: d tau (volume element, the book's convention in 36 places) beside the lifetime tau in 22.1; s (oxygen saturation, 22.1); RT in 22.5; x as the depth of the Beer-Lambert slice and as the coordinate in 22.1 |

Build fix (orchestrator's note): Eq. 22.17 (`eq-ch22-ban-branches`) was 7 px too wide at 320 px; each branch
now runs over three aligned lines. The new isotope solution's inline chain was split as well. Final checks: PDF/UA-2
PASS; column gaps 0 on pp. 24-42; axe 0 violations on 53 pages, no page wider than 320 px; si_comma_check 0 hits in
Chapter 22 (one plain-math hit in `ch01_01_solutions.tex`, another chapter, left alone).

Counts: 28 accepted (24 of the chapter reader's 25 flags and 4 Chapter 21 items), 0 rejected, 1 deferred (C8), plus
the notation batch deferred to the editor-in-chief.

Deferred questions for the editor-in-chief:
1. C8: one isotope macro for the book (orchestrator's proposal); Chapter 22 now uses the prescript form throughout.
2. Notation batch, with four Chapter 22 cases still open: d tau beside tau in 22.1; s for the oxygen saturation;
   the gas constant R in 22.5's zero-point challenge against the packets' rule "R never means the gas constant in
   Chapter 22"; x as both depth and coordinate in 22.1.

Files changed (sandbox k22): `src/ch22_opener.tex`; `src/ch22_01.tex`, `ch22_01_practice.tex`, `ch22_01_solutions.tex`;
`src/ch22_02.tex` (isotope markup only), `ch22_02_practice.tex`, `ch22_02_solutions.tex`; `src/ch22_03.tex`,
`ch22_03_practice.tex`, `ch22_03_solutions.tex`; `src/ch22_04.tex`, `ch22_04_practice.tex`, `ch22_04_solutions.tex`;
`src/ch22_05.tex`, `ch22_05_practice.tex`, `ch22_05_solutions.tex`; `compute/ch22/ch22_01.py` to `ch22_05.py`.
