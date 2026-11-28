# Editor log, Chapter 20 (version 2 fix stage, 2026-11-22)

Chapter 20 lead (Opus 5.5). Flags from `ch20_science.json`, `ch20_numbers.json`, `ch20_style.json`, `ch20_build.json`.
The science and numbers checkers read the state before the pass-15 joins were undone (all six joins failed the 320 px
reflow check and were restored to v1; recorded in the changelog), the style and build checkers the state after.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| S1 (should-fix) | accept | CCSD's slope (5.0) exceeds CCSD(T)'s (4.6), so the new caption opener overclaimed | Fig. 20.7 caption: "CCSD(T), the most accurate of the four methods drawn, grows most steeply in cost between the two largest bases" (wording with ST6) |
| S2 (suggestion) | accept | −0.45° → −0.97° is more than "slightly" | P20.23(b) solution: "slightly" dropped; letter follows |
| N1 (should-fix) | accept | key names abbreviated in the changelog, so compare.py could not trace them | changelog row names `s204-t1-hf-e`, `s204-t1-mp2-e`, `s204-t1-ccsd-e` in full |
| N2 (should-fix) | accept | item IDs and figure label missing from two rows | changelog rows name `prc-ch20-huc-bisect`, `chl-ch20-huc-ring`, `chl-ch20-huc-gap`, `fig-ch20-hyb-walsh`; compare.py: 0 untraced |
| N3 (suggestion) | accept | twice the printed x no longer gave the printed gap | `s202-oc-x`, `s202-dp-x` printed with a guard digit (0.3473, 0.2846); unused `s202-oc-q`, `s202-dp-q` follow |
| ST1 (should-fix) | accept | "leave the ion" misread; removal missing | "…the energies needed to remove an electron and leave the ion in each of its states, and … each of these states…" |
| ST2 (should-fix) | accept | "its" attached to the basis | Key idea 20.3: "the Hartree–Fock energy nears a limit above the true one" |
| ST3 (should-fix) | accept | 46-word sentence | split after "two orbitals of equal energy." |
| ST4 (should-fix) | accept | insertion split verb and object | "…after the second. Measured by the mean square distance of the electron from the nucleus, its error is multiplied in each round by about −0.27, …" |
| ST5 (should-fix) | accept | verbless appositive, ambiguous "it" | "…which for helium is also the best orbital that a given set of functions can form. The variation principle tells us instead that a set able to form a given orbital can do no worse than that orbital." |
| ST6 (should-fix) | accept | three commas before the verb | caption opener reordered (with S1) |
| ST7 (should-fix) | accept | six D23 commas missed | added at ch20_03.tex (nine larger sets), ch20_03_solutions (6-31G; $|g'|>1$), ch20_03_practice (phosphoric), ch20_02_practice (ring), ch20_04.tex (for CCSD(T), the assumption) |
| ST8 (should-fix) | accept | letter misquoted 0.5 for 0.6 | letter corrected |
| ST9 (should-fix) | accept | NEW items had no letter entries | three entries added (NEW-ch20-1, -2, -3) |
| ST10 (suggestion) | accept | "blue" said twice | "…at 451.0 nm in hexane, and so looks orange." |
| ST11 (suggestion) | accept | three sentences opening with "It" | merged into two sentences, every number kept |
| ST12 (suggestion) | accept | box repeated the new pointer's first half | box opens "A first installation can still stop with a message…" |
| ST13 (suggestion) | reject | The two conceptual items deliberately ask for the central idea of their sections in the student's own words (D47: "checked like a misconception box"); a written answer that restates the text's reasoning is the intended check, and the 20.1 misconception box already covers the rabbit-ear assignment the flag proposes | none |
| build (0 flags) | — | PDF/UA-2 PASS, 0 undefined references, axe 0 violations, reflow failures only the pre-existing Table 20.3 mtext names, which the merged book CSS (`math mtext { white-space: nowrap; }`) removes | none |

Counts: science 2 accepted; numbers 3 accepted; style 12 accepted, 1 rejected; build 0; deferred 0.
