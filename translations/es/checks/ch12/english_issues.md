# Chapter 12: suspected issues in the English source (translator es_tr12, 2026-11-24)

English 2.1, commit 0130b9a0. Nothing was changed in `book/`; the Spanish translates what is meant.

| File:line | English | Issue | Spanish |
| --- | --- | --- | --- |
| book/src/ch12_01.tex:215 | "while the smaller heat capacity costs a factor of \val{s121-he-fc}" (0.599) | source wording? "Costs a factor" with a factor below 1 does not say whether the conductivity is multiplied or divided (the pilot's "costs a factor" pattern, R43c). Meant: the conductivity is multiplied by 0.599. Candidate for 2.2: "while the smaller heat capacity multiplies it by \val{s121-he-fc}". | "mientras que la menor capacidad calorífica reduce la conductividad, multiplicándola por el factor 0.599" |
