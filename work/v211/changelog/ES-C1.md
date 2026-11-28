# ES-C1 changelog: English 2.1.1 carried into Spanish Chapters 0–8 (2026-11-25)

Brief: `work/v211/carry_over.md`. Paths under `translations/es/`; line numbers are those of the Spanish files before
this set (HEAD e62add3d). Item IDs as in `work/v211/changelog/T1.md` and `F.md`. Details (English change, old → new):
`translations/es/checks/v211_changes.md`, section "Chapters 0–8 (ES-C1)".

| File:line | Old → new (short) | Item |
| --- | --- | --- |
| src/ch00_01.tex:209 | una unidad que no tiene ninguna energía → que sigue siendo una unidad de energía, pero no la que buscamos | N06 |
| src/ch00_02.tex:181 | base positiva $a$ → $a\neq1$ | N15 |
| src/ch01_02.tex:232 | reduce el exponente → reduce el valor absoluto del exponente | S01 |
| src/ch01_02.tex:293 | el exponente en el máximo es igual a 1 → $-1$ | S01 |
| src/ch01_02_solutions.tex:22 | $Mv^2/(2RT)=\val{s12-e3-expo}$ → $-Mv^2/(2RT)=-\val{s12-e3-expo}$ | S01 |
| src/ch01_02_solutions.tex:39–46 | exponent $-Mv^2/(2RT)$ = $-v^2/v_\mathrm{mp}^2$; vale $-4$, $-1$, $-\frac{1}{4}$ | S01 |
| src/ch02_04.tex:61 | depende de la rapidez con que baja la presión → depende de cómo baja la presión al aumentar el volumen | S02 |
| src/ch03_03.tex:301–304 | two routes equated, 4 → 2 lines (English layout) | p. 62 eq |
| src/ch05_03.tex:337–341 | splitting sentence → two sentences (“esta entalpía”; “Dividida entre $T^2$, esta segunda parte deja …, cuya integral es …”) | p. 99 dense |
| src/ch05_03.tex:345–346 | integrated Gibbs–Helmholtz, 4 → 3 lines (English layout) | p. 99 eq |
| src/ch06_02.tex:327–330 | tangent lines, 4 → 2 lines (English layout) | p. 114 eq |
| src/ch07_02.tex:304–305 | ln W, 4 → 3 lines (English layout) | p. 132 eq |
| src/ch07_05.tex:324–325 | Fig. 7.12 caption: cuya pendiente crece con → crece en valor absoluto con | S03 |
| strings/ch07_04.py:93–94 | s74-f2-long: below/above the azeotropic ethanol mole fraction | N13 |
| strings/ch04_03.py:16 | FIG “adiabática” → “adiabática,\nel gas se enfría” and “adiabática,\nel gas\nse calienta” (moved, 7 pt) | Fig. 4.7 (OS 10:26) |
| strings/ch04_03.py:43–45 | s43-flow-alt: una bomba de calor entrega como calor el trabajo recibido más calor exterior (159 characters) | N08 |
| strings/ch04_03.py:74–76 | s43-fig-cycle-long: “a medida que el gas se enfría”, “a medida que el gas se calienta” | Fig. 4.7 (OS 10:26) |

English changes carried: 17 of 17 rows of T1 (14) and F for Chapter 4 (3). Figs. 7.6 and 7.9 (photos) need nothing;
Chapter 8 has no English change.

Gates (`translations/es/build/gate/es_v211c1_0_1_2`, `es_v211c1_3_4_5`, `es_v211c1_6_7`): all GATE PASSED; pages per
chapter unchanged (0: 15, 1: 19, 2: 20, 3: 15, 4: 24, 5: 20, 6: 21, 7: 27).
