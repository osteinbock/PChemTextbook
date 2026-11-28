# Editor log: Chapter 1 Gases, chapter reader's flags

Editor, 2026-11-11. Flags: `work/ch01/flags_chapter.json` (22 flags, checker "chapter").
Working copy: `sandboxes/c01` (files to be merged into `book/` by the orchestrator).
Rule files read in full; decisions follow `agents/editor.md` (minimal fixes, no hedges).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | 1.3 (fewer wall collisions, molecules not slower) and 1.4 (softer impacts, same number of impacts) told incompatible mechanisms. 1.3 is the correct equilibrium picture: the speed distribution at the wall is set by T as everywhere else, and the attraction lowers the number of molecules that reach the wall | 1.4 only: the "hits the wall with less momentum ... soften their impacts" sentences now say that the one-sided pull means fewer molecules strike the wall (Section 1.3 by `\ref`), and the (n/V)^2 argument counts the fraction held back (proportional to n/V) times the molecules approaching the wall (proportional to n/V). 1.3 unchanged |
| C2 | accept (RT part rejected) | 1.1 states that calculations use 8.3145 and 0.083145; 1.4 printed 0.0831446 and a 1.3 solution 8.314. The printed RT values (24.943, 24.94, 24.9434) are roundings of one exact value, each to the precision its step needs, so they stay | `ch01_04.py`: R = 0.083145 L bar K⁻¹ mol⁻¹ throughout 1.4 (table a, b reproduce from it; Ar Z_c 0.290 → 0.289, NH3 a 4.2215 → 4.2216, H2O a 5.5349 → 5.5350); `s14-R-lbar` 0.083145. `ch01_03.py`: key `s13-R4` (8.314) replaced by `s13-R5` (8.3145) in the E solution |
| C3 | accept | Two molar volumes (0.0981, 0.0982) for one state | Resolved with C4: the 1.3 exercise no longer uses the 100 bar state. `ch01_03.py` now asserts that the printed density inverts to the same molar volume as the registry density, so the rounding trap cannot return |
| C4 | accept | The 1.4 worked example answered the 1.3 exercise (same gas, same state) | `ch01_03.py`: exercise exr-ch01-rea-zco2 moved to CO2 at 320 K and 75 bar (Z = 0.611); text unchanged (all through `\val`) |
| C5 | accept | Same vapor pressure printed as 67 and 67.1 bar | `s13-co2-psat` to three figures (67.1 bar), as in 1.4 |
| C6 | accept (1.4 part) | T_c of N2 and CO2 printed with two precisions in 1.4 | `s14-co2-Tc`, `s14-n2-Tc` print the table's two decimals (304.13, 126.19 K); the isotherm figure's legend, long description and CSV header now say 304.13 K. Section 2.5 (126 K, `s25-n2-Tc`) is outside Chapter 1: passed to the orchestrator |
| C7 | accept | N2 at 300 K, 200 bar printed as 7.587 and 7.59 mol L⁻¹ | `s14-n2-rho200` to four figures (7.587), with an assert that it equals `s13-p2-rho` |
| C8 | accept | B of N2 at 300 K printed as −4.6 (table) and −4.55 (problem); CH4 at T_r = 1.2 as 229 K and 228.7 K | 1.3 problem exr-ch01-rea-tank now uses the table value (−4.6, with a Table `\ref`); its answers recomputed (B′p 0.037, Z 0.963); key `s13-n2-B` removed. `s14-cs-n2-T12`, `s14-cs-ch4-T12` to four figures (151.4, 228.7 K) |
| C9 | accept | Boyle temperatures of N2 and Ar computed twice by two methods | 1.3 is the source. 1.4 text, problem and solution print `\val{s13-tb-n2}`, `\val{s13-tb-ar}` and the argon B of Table 1.3 (`\val{s13-tab-b-ar}`, with a Table `\ref`). `ch01_04.py` reads those printed values from `compute/out/ch01_03.tex` (stops if the file is older than `ch01_03.py` or the registry) for its percentages; its own spline fit, `s14-n2-TB-meas`, `s14-p1-TBmeas` and `s14-p1-Bmeas` are gone. Printed numbers unchanged (326 K, 409 K, 31%, 24%) |
| C10 | accept | One constant under two registry keys | `registry/data.json`: kept `R_reference_eos` (has the check record), merged the note of `R_eos_srd69` into it, deleted `R_eos_srd69`; `ch01_04.py` reads `R_reference_eos` |
| C11 | accept | 1.4 re-taught the excluded volume of 1.3 in nearly the same words | 1.4's first subsection now opens from "the excluded volume of Section 1.3" and goes straight to nb; the repeated explanation of why the pressure rises is cut |
| C12 | accept | n/V was "amount density" (1.3), "concentration" and "density" (1.4) | 1.4 uses 1.3's "amount density" where n/V or mol L⁻¹ is meant (two places in the text, problem exr-ch01-vdw-estimate and its solution). Qualitative "density" left. The part editor may still pick another name in the notation batch |
| C13 | accept in part; x for the cubic deferred | n served as the amount and as the power-rule exponent in 1.4; the derivation's x^m/x^n and the Math note's y(x) added generic symbols | Derivation: the two derivatives and the two power quotients written out in V_m (no n, m, x). Math note: starts from 1.2's peak (C16) and names the derivatives in words, so y(x) is gone. Remaining: x = b/V_m (substitution into 1.3's series) and x = V_m/(L mol⁻¹) in the worked example and problem exr-ch01-vdw-roots still share x; choosing another letter is a notation decision (deferred) |
| C14 | accept | m is a sample's mass in 1.1 and one molecule's mass in 1.2 | 1.2: "molecules, each of mass m". Whether 1.2 needs its own symbol stays in the notation batch |
| C15 | defer | z vs Z and σ (cross-section vs Lennard-Jones) are notation decisions | none |
| C16 | accept | Maximum from a zero derivative was used in 1.2 but explained in 1.4 | 1.2 Math note gains one sentence (a peak has a horizontal tangent, so the derivative is zero); the 1.4 Math note starts from it |
| C17 | accept | R = N_A k_B and k_B redefined in 1.2 | 1.2 recalls it with a `\ref` to Section 1.1 |
| C18 | reject | The contradiction behind it is fixed under C1, and the "37%" echo is gone with C4. The remaining 1.3 sentence uses the editor-in-chief's "not X but rather Y" pattern with different, correct content; no rule bars it | none. Question for the editor-in-chief: the example sentence in `voice_textbook.md` §1.3 says "fewer and softer wall collisions", which the book now contradicts ("fewer", not "softer") |
| C19 | reject | The three argon items test different skills (B′p estimate, interpolation, van der Waals comparison); 1.4's problem reusing 1.3's measured values is a deliberate link, now from one source (C9) | none |
| C20 | defer | The In practice environment is missing from the style files, which only the orchestrator edits; no history source exists for A look back | none |
| C21 | accept | Checked in the rebuilt HTML: `Derivation~\ref` renders the right number (1.2 shows "Derivation 1.1", 1.4 "Derivation 1.3", matching their box titles), so 1.3's workaround is no longer needed | 1.3: "as the derivation below shows" → "(Derivation~\ref{der-ch01-rea-bprime})" |
| C22 | defer | The opener (`src/ch01_opener.tex`) is the orchestrator's file | none |

Cross-references: the chapter's sections had no plain-text section numbers; the new
references above are all `\ref`s.

## Summary

- Accepted 17 (C1–C14, C16, C17, C21; C2 without its RT sub-point, C6 for Chapter 1 only,
  C13 in part); rejected 2 (C18, C19); deferred 3 (C15, C20, C22), plus the deferred
  remainder of C13.
- Deferred questions:
  1. Notation batch (part editor): z for collision frequency next to Z, and σ for the
     cross-section next to the Lennard-Jones σ (C15); the letter for V_m/(L mol⁻¹) in the
     van der Waals cubic, which shares x with the geometric-series substitution in 1.4 (C13);
     whether 1.2 needs its own symbol for the mass of one molecule (C14); "amount density"
     as the chapter's name for n/V (C12).
  2. Orchestrator: the In practice environment for both wrappers (C20); "derivatives and
     integrals (calculus)" in the opener's Before you start (C22); Section 2.5 prints the
     N2 critical temperature as 126 K against 126.19 K in Table 1.x (C6).
  3. Editor-in-chief: `voice_textbook.md` §1.3's example "fewer and softer wall collisions"
     now disagrees with the book, which says fewer, not softer (C1, C18).
- Files changed in `sandboxes/c01`: `src/ch01_02.tex`, `src/ch01_03.tex`,
  `src/ch01_03_exercises.tex`, `src/ch01_03_solutions.tex`, `src/ch01_04.tex`,
  `src/ch01_04_exercises.tex`, `src/ch01_04_solutions.tex`, `compute/ch01/ch01_03.py`,
  `compute/ch01/ch01_04.py`, `registry/data.json`; regenerated `compute/out/ch01_0*.tex` and
  `figures/ch01_0*` (the isotherm figure's legend now reads 304.13 K).

## Checks after editing (2026-11-11)

- Compute scripts `ch01_01.py` to `ch01_04.py` rerun; all asserts pass.
- `build_figures.ps1`, `build_print.ps1`, `build_html.ps1` from `sandboxes/c01`, run again after
  the last source edit: veraPDF `PASS ... book_print.pdf ua2`; LaTeXML "Conversion complete: No
  obvious problems".
- axe-core 4.14 (`tools/axe/audit_all.js`, filter Ch1, Ch1.S*, Ch1.Sx*, Chx*, idx): 11 pages,
  44 runs (320 px and 1000 px, details closed and open), 0 violations, no horizontal overflow
  at 320 px.
- `prose_stats`: 1.2 has 1 short opener and 1.0 colons per 1,000 words; 1.4 has 0 and 0.4.
