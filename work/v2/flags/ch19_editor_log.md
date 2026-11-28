# Editor log, Chapter 19 (version 2 lead, 2026-11-22)

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | Right: I(X) + T_e is the energy to reach A or B only if they had X's zero-point energy; the triage wording "reached at its potential minimum" was inexact | C19.7(b) key: "as if A and B had the zero-point energy of X"; letter PC-248 updated; question 3 |
| science S2 | accept | PC-741 ripple: the text uses "single product" for φ_A(1)φ_B(2) alone, so "product function" for the sum confuses | "The paired function misses" (19.1); C19.2 prompt "spin-paired sum of two products", "about the paired function"; key "The paired function of …" |
| numbers N1 | accept | The guard digit of S came from the rounded R/a_0, exponential and polynomial; with the item's inputs at full precision S = 0.7527 | ch19_02.py: S from full precision, R/a_0 to four decimals, exponential to five, polynomial to five decimals, asserted to reproduce S; S 0.7527, 1 ± S 1.7527, 0.2473, factor 7.09; second distance 0.3896 unchanged |
| numbers N2 | reject | The answer 3.60 eV is the guard-digit result PC-031 asks for; the Example's four-decimal steps are a display choice, and the checker marks the answer correct | none |
| style S1 | accept | Seven introductory phrases of the same forms had been missed | commas at ch19_01.tex:88, ch19_02.tex:186, ch19_02_solutions.tex:75, ch19_03.tex:177, 406, 408, ch19_03_solutions.tex:71; letter count 52 |
| style S2 | accept | The second appositive read as the triplet's energy | "at room temperature (0.0257 eV at 298 K)" |
| style S3 | accept | A 12-word clause between subject and verb | PC-822 sentence split: "That of gaseous H₂ is zero, because the tables take the gas as the reference form of hydrogen at every temperature, so that …" |
| style S4 | accept | figures_and_accessibility.md §5 asks for the kind of figure | alt text "Graph of hydrogen's potential energy against …" |
| style S5 | accept | Clearer quantity/unit heading | CSV header "Minimum from a large set of functions/eV" |
| style S6 | accept | "Meet" is odd for filling | "go into the 1πg pair" |
| style S7 | accept | Part labels were inexact | letter: "P19.8(a) and (b)", "P19.25 … in (a) … in (c)" |
| style S8 | accept | Serial comma in the letter | three lists in the letter |
| build B1 | accept | Eq. 19.4 on one line is 342 px in a 298 px column at 320 px; the pass-15 join was wrong | v1 two-line form restored; changelog and letter corrected |
| build B2 | accept (join undone) | Eq. 19.15 on one line is 353 px in the 266 px example box | v1 form restored; the suggested break at the relation sign was built and measured, but the 16 px overhang of v1 stayed (282 px in 266 px), so v1 is kept; the reflow tool reports it as an overhang, not a failure |
| build B3 | accept | Eq. 19.19 on one line is 309 px in 298 px | v1 two-line form restored |
| build B4 | accept | Pre-existing, but on a page this edit changes and in the gate's per-element check: "antibonding electrons" wrapped and half hidden at 320 px | Eq. 19.14 set as three lines (alignment at the start) |
