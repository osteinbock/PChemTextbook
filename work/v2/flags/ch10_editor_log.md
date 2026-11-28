# Chapter 10, version 2: lead's log of the check step

2026-11-22. The four checkers (science, numbers, style, build) could not be started: the Agent tool refused with
"Concurrent subagent limit reached (20). Do not retry." while the other chapter leads' agents were running. No flag
files exist for Chapter 10, so no flag was accepted, rejected or deferred. The chapter needs its four checkers run
before or after the merge.

What the lead checked itself instead:
- Print build of the short book: 71 pages (v1 short book also 71; Chapter 10 still printed pp. 13–38, its solutions
  pp. 65–69), no undefined references, veraPDF PDF/UA-2 PASS.
- HTML build: LaTeXML "Conversion complete: No obvious problems". axe-core (wcag2a/aa, wcag21a/aa, best-practice) on
  the nine changed pages (Ch10, Ch10.S1–S5, Ch10.Sx1–Sx2, Chx6.Sx1 solutions) at 320 and 1000 px, details closed
  and open: 36 runs, 0 violations. `tools/v2_reflow_check.py` on the same pages: 0 FAIL, 0 page overflow (one
  overflow on the solutions page, from a v1 inline chain, fixed as NEW-ch10-3), 4 OVERHANG within the viewport.
- `compare.py` against the v1 inventory: 98 differences, 0 untraced.
- Figure 10.7 rendered in color and grayscale after the marker change; mechanism displays of 10.5 rendered in print.
- Every changed value recomputed and checked by hand where the solution prints its steps (P10.11, C10.4, P10.22b);
  C10.14(c) percentages asserted in the script against the exact A, A* solution.

## Fix step, 2026-11-22 (after the four checkers ran; flag files ch10_science, ch10_numbers, ch10_style, ch10_build)

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | "k₁/(k₂ − k₁) = 0.100 times the fraction" reads as a false equation | ch10_03.tex technetium box: "the fraction of decays that feed it times k₁/(k₂ − k₁) = 0.100" |
| science S2 | accept | the 8.4% is a difference of two K_c values | "0.035 in log₁₀ K_c"; letter PC-364 likewise |
| numbers N1 | accept | k_obs is an asked result; give it to the two figures of k | P10.11 solution adds "or 1.3 × 10⁻² s⁻¹ to the two figures of k" (new key s102-p4-kobs2) |
| numbers N2 | accept | 39 s and 41 s did not reproduce "about 3% longer" | C10.4 times printed with one guard figure, 39.4 s and 40.5 s; wording of style S10 |
| numbers N3 | accept | −31.905 + 4.95 was a rounding tie | m x₁ printed as −4.948 |
| numbers N4 | accept | docstrings contradicted the v2 keys | one sentence in the docstrings of ch10_02.py, ch10_03.py, ch10_04.py |
| numbers N5 | accept | letter used v1 numbers without saying so | note under the letter heading |
| style S1 | accept | eleven missed D23 commas after openers ending in a symbol or number | commas at all eleven sites |
| style S2 | accept | eleven missed D23 commas after openers of four or more words, plus "For other orders," | commas at all twelve sites |
| style S3 | accept | "at constant volume" attached to the stoichiometric number | Key idea 10.1 opens "At constant volume, a reaction has one rate, …" |
| style S4 | accept | "is that it is" | "A common reading of chemical equilibrium makes it the point at which the reaction stops." |
| style S5 | accept | same as science S1 | as science S1 |
| style S6 | accept | long insertion between subject and verb | weighted fit as its own sentence |
| style S7 | accept | "hence" pointed past the definition | "Because every nucleus has the same chance to decay, the activity is proportional …" |
| style S8 | accept | two evaluations, not one | "the evaluations state" |
| style S9 | accept | "By then" lost its time | "At the end of the induction period, 4.19 ms, …" |
| style S10 | accept | said twice | "the exact time, with the unrounded values carried, is 40.5 s, about 3% longer" |
| style S11 | accept | said twice | "the slope against 1/T is −1.706 × 1000 K" |
| style S12 | accept | two appositives read as two quantities | "which is about 2.6 successive half-lives" |
| style S13 | accept | "while" could read as contrast | "as long as elimination stays zero order" |
| style S14 | accept | NEW-ch10-3 missing from the letter | letter entry added |
| style S15 | accept | cancellation misplaced | "The comparison of the ratio, in which A cancels, with the 20% uncertainty of k itself at 298 K is gone." |
| style S16 | accept | letter incomplete on changed values | every changed printed value of P10.11, P10.22(b), C10.4 listed |
| build | — | no flags | — |

Accepted 23, rejected 0, deferred 0. Changelog section "Fix step" traces each change; compare.py: 0 untraced.

Final gate after the fixes (2026-11-22): print 72 pages (Chapter 10 pp. 13–38 and its solutions, 5 pages, unchanged;
the extra page is in the Data collection, which make_data.py generates from `book/` and other chapters' merges
changed), 0 undefined references, veraPDF PDF/UA-2 PASS; LaTeXML "Conversion complete"; axe 0 violations on the ten
changed pages (Ch10, Ch10.S1–S5, Ch10.Sx1–Sx2, Chx6.Sx1, idx; 40 runs); v2_reflow_check 0 FAIL, 0 page overflow;
compare.py 112 differences, 0 untraced. The HTTP server the lead started on port 8770 is stopped.
