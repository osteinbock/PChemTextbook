# ES-F2 fix log: flags ES-K2 (Spanish 2.1.1, Chapters 14–27)

Agent ES-F2 (claude-opus-5-5), 2026-11-25. Edits with the Edit tool, prose only; no `\val`, `\SI`, `\ref`, label,
math span or LaTeX structure touched. No build run (the Spanish whole-book build and gate follow).

| Flag | Severity | File | Result | Note |
| --- | --- | --- | --- | --- |
| K1 | should-fix | src/ch19_04.tex | applied | English: integral "fitted to the measured dipole of HF later in this section; a model, ..." — the levels are the model; proposed text matches. |
| K2 | should-fix | src/ch19_02.tex | applied | Both "es la del orbital" (a) and (c); curves are densities, not orbitals. |
| K3 | should-fix | src/ch26_02.tex | applied | "porque" removed; semicolon keeps the English parenthesis as a side remark. |
| K4 | should-fix | src/ch24_03.tex | applied | "sistema de referencia" for the rotating frame, as in the English "in a frame turning at". |
| K5 | should-fix | src/ch27_01.tex | applied | "contenido en" agrees with "cociente"; matches "the ratio of partition functions in K‡". |
| K6 | should-fix | src/ch14_02.tex | applied | Participle moved before the noun's complement. |
| K7 | suggestion | src/ch22_05.tex | applied | Explicit subject "Las curvas". |
| K8 | suggestion | src/ch18_04.tex | applied | "son valores medidos". |
| K9 | suggestion | src/ch18_04.tex | applied | "son valores tabulados". |
| K10 | suggestion | src/ch17_02.tex | applied with a different wording | Proposed "..., la que mira" still lets "la que" point to "superficie" or "cuarta parte" (pronoun rule). Applied instead: "Se ha recortado, de la superficie del $3\mathrm{p}_z$, la cuarta parte que mira hacia el observador," so the relative clause attaches only to "cuarta parte". |
| K11 | suggestion | src/ch26_01.tex | applied | "la profundidad de su pozo". |

Applied 11 (K10 reworded), rejected 0.

Files changed: translations/es/src/ch14_02.tex, ch17_02.tex, ch18_04.tex, ch19_02.tex, ch19_04.tex, ch22_05.tex,
ch24_03.tex, ch26_01.tex, ch26_02.tex, ch27_01.tex.
