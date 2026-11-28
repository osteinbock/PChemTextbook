# Chapter 27: editor log of the checker flags (version 2)

Lead (Opus 5.5), 2026-11-22, sandbox `sandboxes/v2c27`. Science: 0 flags. Numbers N1–N5, style Y1–Y10, build B1–B2.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| N1 | accept | 3657/1.374 gives 2661.6, not the printed 2662.3 | `s272-p3-muod` 1.789 → 1.7888 and `s272-p3-r` 1.374 → 1.3736 (guard figures), asserted in `ch27_02.py`; 1.7888/0.9481 and 3657/1.3736 now give the printed 1.3736 and 2662.3 |
| N2 | accept | 3.41/0.825 gives 4.13 against the printed 4.14 | C27.4(b) rate constants printed with a guard figure (6.398e-15, 9.153e-16, 3.415e-14, 8.254e-15); their ratios give 6.99 and 4.14, asserted |
| N3 | accept | a guard figure should be what the printed step gives | `chain_exp` now prints the exponent as the quotient of the printed inputs when that stays within one unit of the unrounded value and reproduces the result: `s272-w-x` 1.903 → 1.904; `s271-p2-lamg` 22.062 → 22.063 (Λ from the printed m); `s272-p2-kL` 3.826 → 3.825 (6.21e12 × e^−14.30). No final changes |
| N4 | reject | C27.2 is not a PC-031 site; its v1 chain (1.18/2.54 = 0.46, corrected P 0.27) is kept and the changelog says so. Recomputed at full precision the step would read 0.47 while the corrected P stays 0.27, which breaks the next step; recorded as a question for OS | none |
| N5 | accept | the step starts from 14.76 while the prompt prints 14.8 | P27.8 solution opens "With E_a = R × 1775 K = 14.76 kJ/mol, kept with a guard figure, and 2RT = 4.96 kJ/mol" |
| Y1 | accept | formatting.md §6: step numbers in the second column, remark joined by a comma | "&&(1, −1), quasi-equilibrium" and "&&(2), crossing" |
| Y2 | accept | "stretch" meant both the segment δ and the bond motion in 27.1 | "whose bond stretching is the reaction coordinate"; "because stretching the bond of the pair is the motion over the pass" |
| Y3 | accept | 40-word sentence, subject separated from verb | split: "… no frequency of its own. Its effective mass m and the length δ of the stretch enter the argument, but both cancel …" |
| Y4 | accept | absolute phrase; the Math note said the same again | "Averaged over all complexes in the stretch, with those moving backward counted as zero, …"; Math note sentence ends at "over all velocities" |
| Y5 | accept | inverted partitive | "and only the complexes at the top that move toward the products count" |
| Y6 | accept | D23 missed three openers ending in a number or symbol | "In 1935, H. Eyring"; "For F + CH₄, it becomes" (C27.3 solution); "In the sense of S = k_B ln W, this is" (C27.5 solution) |
| Y7 | defer to OS | δ is defined in 27.1 for that section only, as v1's C27.1 did; recording it in `spec/notation.md` §9 needs OS's approval of a rule-file change | none; question in `work/v2/questions/ch27.md` |
| Y8 | accept | Key idea about 37 words and an ambiguous "ratio of … and …" | "Counting the activated complex as a molecule in equilibrium with the reactants, apart from its motion over the pass, gives k as k_BT/h times a ratio of partition functions times the barrier's Boltzmann factor." (33 words) |
| Y9 | accept | both conceptual answers above about 60 words | 27.1: "so more complexes sit there" dropped ("The number of complexes there grows …" carries it); 27.2: last two sentences merged |
| Y10 | accept | serial comma; Figure 27.3 data change missing from the letter | letter corrected |
| B1 | accept | the new [AB‡] display widened Ch27.S1 at 320 px | split before K‡ (align*, two lines) |
| B2 | accept | Eq. 27.5 fails at 320 px (v1 defect), and Ch27.S1 is a changed page that must pass the gate | "(number of equivalent passes)" → "(equivalent passes)" in the display; the sentence before defines the number of equivalent passes |
