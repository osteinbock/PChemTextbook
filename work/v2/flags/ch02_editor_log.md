# Editor log, Chapter 2 (version 2, Sections 2.2–2.5, chapter files, book-wide passes in 2.1)

Fix editor: the chapter lead (Opus 5.5, high effort), 2026-11-22. Flags in `ch02_science.json`, `ch02_numbers.json`,
`ch02_style.json`, `ch02_build.json` (build: no flags). Every change is recorded in `work/v2/changelog/ch02.md` and,
where the letter quoted the old wording, in `work/v2/letter/ch02.md`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | Every motion takes up more energy as T rises; what grows is the energy per kelvin | ch02_03.tex: "take up more energy per kelvin as the temperature rises"; needed-elsewhere note for the ch25 quotation updated |
| science S2 | accept | An insulated cylinder cannot cool the air in (b) | C2.8: "insulated" dropped; "so quickly that no heat escapes" keeps (a) adiabatic |
| science S3 | accept | The one-step path is not at constant temperature throughout (the point of PC-139) | con-paths answer: "for an ideal gas that starts and ends at the bath temperature, it is zero" |
| science S4 | accept | 9.71 K is the first kilometer's drop, not the general rate | ch02_04.tex: "cools by about as much for every additional kilometer"; key s24-qe-dT2 removed from ch02_04.py |
| science S5 | accept | Letter called the one-step expansion isothermal | letter D47 entry reworded |
| numbers N1 | accept (with S4) | Same sentence; the next kilometer gives 9.6 K | as S4 |
| style S1 | accept | Garden path ("heat capacity that changes") | 2.4 lead: "When an ideal gas with constant heat capacity changes reversibly and adiabatically, …" |
| style S2 | accept | "as it warms" was lost | ch02_05.tex: "is heated in a sealed rigid vessel" |
| style S3 | accept | D23 commas missing in the new answer | "…bath temperature, it is zero"; "On the reversible path, the gas" |
| style S4 | accept | formatting.md §6, sentence rewritten here | Math note: "In Section 0.2, we found …" |
| style S5 | accept | Letter misstated Part I's treatment | PC-816 entry: a monatomic gas stores energy only in translation |
| style S6 | accept in part | Answers were longer than counted | con-cpcv shortened (about 56 words); con-paths about 65 words after S3, kept (every clause carries a step); counts corrected in the changelog |
| style S7 | accept in part | D23 comma in the second clause; the length comes from the condition PC-010 requires | "on a reversible path, an ideal gas …"; no rewording |
| style S8 | accept | Comma before a manner clause, not asked for | "to … bar so quickly that no heat escapes" |
| style S9 | accept | Triage wording names both works in one sentence | ch02_05.tex: "The work done on the gas as it is pushed into the plug, minus the work the gas does as it leaves, equals its change in internal energy, so …" |
| style S10 | accept | "each" had no antecedent | "With one more digit kept in $q_p$ and $w$, …" |
| style S11 | accept | Serial comma in the letter | letter: "heat, work, and boundaries"; "ΔU, q, and w" |

Accepted 16 (science 5, numbers 1, style 9 in full or part, build 0), rejected 0, deferred 0.
