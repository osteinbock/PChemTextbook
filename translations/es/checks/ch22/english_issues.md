# English source issues found while translating Chapter 22

Translator es_tr22, 2026-11-24; English 2.1, commit 0130b9a0. No suspected errors of science or numbers.

| File:line | Kind | Note |
| --- | --- | --- |
| book/src/ch22_01.tex:100-102 | source wording? | "…emerges with more energy than it brought, while the dashed line in Figure 22.1 marks no level of the molecule." The "while" clause is unrelated to the anti-Stokes case it is attached to (it repeats the caption). Translated literally ("mientras que la línea discontinua…"); an English 2.2 candidate could make it a separate sentence. |
| book/src/ch22_04.tex:104-105 | source wording? | "(B̃₁ − B̃₀)J², which is negative and grows with J": it grows in magnitude. Translated literally. |
| book/src/ch22_01.tex:346 | source wording? | "only the value of the exponential at u = 0, 1, and its slope there, −1" reads as "at u = 0 and 1"; "at u = 0, which is 1," is unambiguous. Spanish now "en $u=0$, que es 1," (checker E9, fixer es_fix22). |
| book/compute/ch22/ch22_03.py, s223-fig2-long template | source wording? (R1) | "Forty points" and "all forty" are typed number words that would not follow a change in the fit range; the Spanish copies them as "Cuarenta" (checker, fixer es_fix22). |
