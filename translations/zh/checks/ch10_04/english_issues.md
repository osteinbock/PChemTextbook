# Suspected issues in the English source (ZH-T1, 2026-11-26)

English 2.1.1, commit 8ae61457. None of these was changed in the Chinese; the Chinese translates the meaning the
section supports (style_zh R48). No "source error?" found: the numbers, signs and directions checked by hand
(the 倍 sentences against the computed values in `book/compute/out/ch10_04.tex`) are consistent.

| No. | File, line | English | Kind | What the Chinese does |
| --- | --- | --- | --- | --- |
| 1 | `book/compute/ch10/ch10_04.py`, `s104-fig2-long` (already in `checks/questions_zh.md` Part C) | "about #21 times above the line" | source wording? On a logarithmic axis "times above" is a ratio of k values, not a distance | states the ratio: 其 k 约为直线给出值的 #21 倍 (as the Spanish did) |
| 2 | `book/src/ch10_opener.tex`, line 11–12 | "the difference between the reaction enthalpy and internal energy of gases" | source wording? elliptical: "reaction enthalpy and reaction internal energy" is meant (Δ_rH against Δ_rU, the subject of 10.4's Derivation) | 气体的反应焓与反应热力学能之差 (the reaction quantity made explicit) |
| 3 | `book/src/ch10_04.tex`, line 74 | "measurements were made at seven nominal temperatures with methane from each of two gas canisters" | source wording? "each of two" could read as one canister per temperature; Fig. 1 and its long description show both canisters at every temperature | 在七个标称温度下分别用两个气瓶中的甲烷测得 (both canisters at each temperature) |
| 4 | `book/src/ch10_04_solutions.tex`, line 63 | "The same warming therefore changes 1/T less, by the factor 1.16" | source wording? "less by the factor f" (f > 1) is the construction R46 asks to rephrase; the meaning is clear | made the larger quantity the subject: 室温附近的变化是较高温度下的 1.16 倍 |
| 5 | `book/src/ch10_04.tex`, line 364 | "An exothermic step shows the other side of Figure 10.x" | source wording? the figure shows an endothermic step; "the other side" means the mirror case, not the other side of the same barrier (the subsection's own phrase "seen from both sides" uses "side" in that second sense) | 对应于图 …的另一种情形 ("the other case of the figure") |
