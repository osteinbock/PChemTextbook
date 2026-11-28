# Chapter 10 editor log: chapter reader's flags

Chapter editor, 2026-11-13. Flags: `work/ch10/flags_chapter.json` (17, checker "chapter"). Working
copy: `sandboxes/c10` (Chapters 0–10 merged). Files changed: `src/ch10_opener.tex`,
`src/ch10_01_practice.tex`, `src/ch10_01_solutions.tex`, `src/ch10_02.tex`, `src/ch10_03.tex`,
`src/ch10_03_practice.tex`, `src/ch10_03_solutions.tex`, `src/ch10_04.tex`, `src/ch10_05.tex`,
`compute/ch10/ch10_05.py` (and its output `compute/out/ch10_05.tex`). No other chapter, no
registry value, no style file touched.

Counts: 14 accepted (one of them, C1, with no Chapter 10 edit), 0 rejected, 3 deferred to the
part editor (C8, C9 and the notation batch).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | Accept, no Ch. 10 edit | Chapter 10 already follows the 0.1 kJ/mol rule (57.1, 4.7); Chapter 8's 57.11 and 4.73 are converted in Part I's maintenance pass (orchestrator) | Nothing in Chapter 10; no hedge added |
| C2 | Accept | One printed form per quantity; the stored E/R = −530 K counts as three figures (formatting §7, trailing zeros), so −4.41 kJ/mol, as 10.4 prints it | `ch10_05.py`: `s105-no-Ea` to three figures (−4.41), assert updated; 10.5 now prints −4.41 in both places |
| C3 | Accept | The half-power unit conversion was worked three times; keep it worked once (the 10.5 practice item prc-ch10-mec-units, whose solution does it in full) and cited elsewhere | 10.1: part (c) of chl-ch10-rat-halforder and its solution removed; 10.5 Worked example: the re-derivation replaced by a clause citing 10.1's rule (factor to the overall order minus one, here 1/2) |
| C4 | Accept | Log rules and "the logarithm of a pure number" are taught once, in 10.1's Math note | 10.2 Math note: product rule and base-10 conversion replaced by a citation of 10.1, keeping ln of an exponential and equal factors on a log axis; 10.2 text: pure-number sentence cut to a clause citing 10.1 (no longer cites 5.3); 10.4: same, the "unit divides out" sentence dropped |
| C5 | Accept (cut) | The 10.5 In practice box repeated 10.4's cold-upper-air setting and, by its own conclusion, showed a temperature effect; cutting it keeps 10.5 whole (three boxes: misconception, Worked example, Derivation) | Box "Dinitrogen pentoxide in the cold upper air" removed; replaced by a short paragraph on what the high-pressure limits of 10.2–10.4 mean at 1 bar (see C14), with cross-references to P (prc-ch10-mec-n2o4) and C (chl-ch10-mec-assoc). The `s105-c2-*` keys are still computed (one is used by a challenge) |
| C6 | Accept | The stub's radicals clause was delivered nowhere and the collision frequency is not used; the thermodynamics contrast already opens 10.1 | Opener rewritten: "Why it matters" (about 60 words) with amoxicillin's half-life, carbon-14's half-life and the 2.8-fold rise of OH + CH4 over 56 K, all through `\val`; "Before you start" (about 60 words) lists 1.1, 1.2, 3.1, 6.3, 8.1 (K and K_c), 8.2 and 8.3 by `\ref` |
| C7 | Accept | The section's result is K_c, not the dimensionless K (orchestrator) | 10.3 Key idea: "whose ratio is the equilibrium constant $K_\mathrm{c}$" |
| C8 | Defer to part editor | Whether K_c carries units is a notation decision for the batch; 10.3–10.5 are each correct as they stand | None |
| C9 | Defer to part editor | Trial constants C, P, Q: a notation-batch decision; Q as the reaction quotient does not appear in 10.3, and italic C beside upright species C follows the book's quantity/species convention | None |
| C10 | Accept | Plain inconsistency inside 10.3: the same deviation was u in the text and x in the challenge | chl-ch10-seq-water and its solution rewritten with u = [A] − [A]_eq (the text's definition and sign); the derivation is unchanged in substance |
| C11 | Accept | The lifetime 1/k was used in three sections but never named | 10.2: "the lifetime 1/k, the time in which the concentration falls by the factor e" where 1/k first appears; 10.3: "mean lifetime" → "lifetime"; 10.5's "the dissociation takes about 78 s" left with the cut box |
| C12 | Accept | 10.5 re-taught 10.2's encounter argument; 10.3 used "elementary step" before 10.5 defines it | 10.5: clause "as Section 10.2 argued for two molecules of A"; 10.3: "for a reaction that happens in a single step" |
| C13 | Accept | Symbols defined earlier in the chapter were defined again (voice §6.6) | 10.2: "where ν_J … concentration" removed; 10.4: "where k is the rate constant …, T …, R …" replaced by "with two parameters, …"; "where K_c … rate constants" removed after the Derivation's first display; c° now "the standard concentration c° of Section 10.3" |
| C14 | Accept | Real continuity gap: the high-pressure limits of 10.2–10.4 were never connected to ordinary pressures | 10.5: new paragraph (in place of the cut box): N2O5 half-life with NO3 removed is about 16 s at 1 bar rather than 10 s at the high-pressure limit (new keys `s105-n5-th1`, `s105-n5-thinf`); N2O4 lies much farther from its limit (pointer to the practice item, not its answer); why the falloff cancels from the ratio is pointed to the challenge |
| C15 | Accept | 70.100 and 140.200 carry only trailing zeros; 70.1 and 140.2 give the same K | `ch10_05.py`: 500 K Gibbs energies to 0.1 kJ/mol (assert that 70.1 equals the table value); 10.5: the "kept to the table's last digit" clause removed |
| C16 | Accept | Numbered equations must be referenced | 10.2 cites Eq. eq-ch10-rat-law ("A rate law such as Eq. …"); 10.3 cites Eq. eq-ch10-tim-half1 for k = ln 2/t½ |
| C17 | Accept | 10.4 restated why OH + CH4 matters as if new | 10.4's lead now opens from 10.1's flow-tube measurements, repeated at several temperatures |

## Orchestrator decisions applied

| Item | Decision | What changed |
| --- | --- | --- |
| O1 | Section 0.2 (now written) defines "semi-log plot" as a term first (orchestrator, 2026-11-13) | 10.2: `\term{semi-log plot}` made plain text with a citation of Section 0.2; 10.2's use (ln[A] against t) agrees with 0.2's (ln y or log y against x), so no further change |

## Deferred questions for the part editor

1. C8: Does K_c carry units (10.3–10.5 practice) and should 8.1 add the unit to its 6.0 × 10⁻³, or the reverse?
2. C9: Replace 10.3's trial constants C, P, Q (Q is the reaction quotient elsewhere; C the third virial coefficient)?
3. The notation batch `work/ch10/notation_proposals_ch10.md`, including the step rates v_i of 10.5 against v_0 and v_{0,i} of 10.1, the three-parameter C, n, D of 10.4, subscript 0 (initial) against k_0, and α, β against α-/β-lactose. Symbols kept as the sections use them now.

## Builds and checks

- Compute: all five Chapter 10 scripts rerun (asserts pass); `.\build_figures.ps1` exit 0.
- Prose stats after the edits: 10.2 0.6 colons per 1k, 1 short opener (a table row); 10.4 0.4, 0;
  10.5 0.6, 1.
- Print, first attempt (17:27): failed with "TeX capacity exceeded, sorry [number of
  strings=475522]", as the orchestrator predicted for the merged book; not touched by the editor.
  Rerun started 17:57 after the orchestrator's string-limit fix in `build_print.ps1`; status at
  the end of this run is in the editor's report.
- HTML: built twice (the second after the orchestrator's semi-log decision), "Conversion complete:
  No obvious problems"; Ch10 pages each have one h1 and no leftovers.
- axe-core (FILTER `/^(Ch10(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab): 21 pages,
  84 runs (320 px and 1000 px, details closed and open), 0 violations, no page wider than 320 px.
  `axe.min.js` removed from `html/` afterward; own tab closed.

## Progress at shutdown (2026-11-13, 18:35 ET)

- **Flags:** all 17 decided and applied (14 accepted, 0 rejected, 3 deferred: C8, C9, notation
  batch), plus orchestrator decision O1 (semi-log plot). Every edit is saved in `sandboxes/c10`.
- **Builds run:** compute scripts and `build_figures.ps1` OK; HTML (with all edits) OK; axe clean.
  Print attempt 1 failed on the LuaTeX string limit (before the orchestrator's fix). Print attempt 2
  (with the fix, started 17:57) completed lualatex runs 1 and 2 without error (run 2 ended 18:32;
  a copy of that PDF is in the editor's scratchpad, not in the sandbox) and was stopped in run 3 at
  the shutdown notice, so `sandboxes/c10/book_print.pdf` and `.aux` are incomplete.
- **Remains:** one full `.\build_print.ps1` from `sandboxes/c10` (about 50 minutes) with veraPDF
  (PDF/UA-2), then `python -I tools/column_gaps.py sandboxes/c10/book_print.pdf --pages a-b` on
  Chapter 10's pages and any small fix a gap needs (a fix would need a further HTML rebuild only
  if it changes text).

## After the restart (2026-11-13, 21:50–23:00 ET)

- Stale `book_print.aux` (truncated), `.toc` (empty) and `.pdf` from the stopped run deleted
  (no `.out` existed).
- `.\build_print.ps1` (with the orchestrator's string-limit fix) completed all three lualatex
  runs and makeindex: 0 undefined references; veraPDF: `PASS …\sandboxes\c10\book_print.pdf ua2`.
  One overfull box of 1.3 pt, in the initial-rate table of 10.1 (`ch10_01.tex` lines 261–272),
  which no edit of this run touched; left as is.
- `python -I tools/column_gaps.py sandboxes/c10/book_print.pdf --pages 171-197` (Chapter 10,
  opener through C10.14, page 197; Chapter 11 starts on 198): 0 columns with a gap over 10% of the
  text height. No fix needed.
- Nothing remains for this run.
