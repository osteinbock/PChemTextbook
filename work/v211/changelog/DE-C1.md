# DE-C1 changelog: English 2.1.1 carried into German Chapters 0–13 (2026-11-25)

Brief: `work/v211/carry_over.md`. Paths under `translations/de/`; line numbers are those of the German files before
this set (HEAD fe3e5b1a, DE-C's caption pass). Item IDs as in `work/v211/changelog/T1.md`, `T2.md` and `F.md`.
Details (English change, old → new): `translations/de/checks/v211_changes.md`, section "Chapters 0–13 (DE-C1)".

| File:line | Old → new (short) | Item |
| --- | --- | --- |
| src/ch00_01.tex:203–204 | die unübliche Mischform kcal² kJ⁻¹ → kcal² kJ⁻¹, zwar ebenfalls eine Einheit der Energie, aber nicht die gesuchte | N06 |
| src/ch00_02.tex:177 | positiven Basis $a$ → $a\neq1$ | N15 |
| src/ch01_02.tex:225 | verkleinert den Exponenten → verkleinert den Betrag des Exponenten | S01 |
| src/ch01_02.tex:287 | Der Exponent am Maximum ist gleich 1 → $-1$ | S01 |
| src/ch01_02_solutions.tex:22 | $Mv^2/(2RT)=\val{s12-e3-expo}$ → $-Mv^2/(2RT)=-\val{s12-e3-expo}$ | S01 |
| src/ch01_02_solutions.tex:39–45 | exponent $-Mv^2/(2RT)$ = $-v^2/v_\mathrm{w}^2$; $-4$, $-1$, $-\frac{1}{4}$ | S01 |
| src/ch02_04.tex:59 | wie schnell der Druck fällt → wie der Druck mit wachsendem Volumen fällt | S02 |
| src/ch03_03.tex:282–285 | two routes equated, 4 → 3 lines (nearest merge: the German line 2 is 307 px in the 298 px HTML column) | p. 62 eq |
| src/ch05_03.tex:336, 338 | diesen Ausdruck → diese Enthalpie; dieser Teil → der zweite Teil (German already two sentences) | p. 99 dense |
| src/ch05_03.tex:345–346 | integrated Gibbs–Helmholtz, 4 → 3 lines (English layout) | p. 99 eq |
| src/ch06_02.tex:327–330 | tangent lines, 4 → 2 lines (English layout) | p. 114 eq |
| src/ch07_02.tex:300–301 | ln W, 4 → 3 lines (English layout) | p. 132 eq |
| src/ch07_05.tex:329 | Fig. 7.12 caption: deren Steigung mit … wächst → deren Gefälle mit … wächst (the steepness of the falling line; „dem Betrag nach“ cost Chapter 7 a page) | S03 |
| strings/ch07_04.py:120–124 | s74-f2-long: unterhalb/oberhalb des azeotropen Stoffmengenanteils des Ethanols; English comment updated | N13 |
| strings/ch04_03.py:13 | FIG „Adiabate“ → „Adiabate,\nGas wird kälter“ and „Adiabate,\nGas wird\nwärmer“ (y 3.0, 7 pt) | Fig. 4.7 (OS 10:26) |
| strings/ch04_03.py:28–29 | s43-flow-alt: eine Wärmepumpe gibt Arbeit plus Wärme der Außenluft als Wärme ab (154 characters) | N08 |
| strings/ch04_03.py:48–50 | s43-fig-cycle-long: „während sich das Gas abkühlt“, „während sich das Gas erwärmt“ | Fig. 4.7 (OS 10:26) |
| src/ch09_01_practice.tex:28–29 | wenn jedes Elektron ein Kupferion reduziert → wenn der gesamte Strom Kupferionen reduziert | S04 |
| src/ch09_02.tex:498–499 | ΔrH° display: “× 0.4149 V” joined to its line, 6 → 5 lines (English layout) | Eq. p. 178 |
| src/ch09_03.tex:282 | alt text: Kette einzelner Löcher → Kette kurzer Furchen | Fig. 9.4 |
| src/ch09_03.tex:287–288 | long description: einzelner kleiner Löcher …; jedes → einzelner Furchen …; jede | Fig. 9.4 |
| src/ch09_03.tex:296–297 | caption (DE-C's sentence form): Einzelne Löcher → Einzelne kurze Furchen | Fig. 9.4 |
| src/ch09_03_practice.tex:63–65 | Konzentrationsverhältnis / Membranpotential → Konzentrationsgradienten / die elektrische Kraft des Membranpotentials / dieser elektrischen Kraft | S05 |
| src/ch10_01.tex:82–84 | Bis t ist die Steigung auf … gefallen, um etwa den Faktor … kleiner → Bei t beträgt die Steigung …, dem Betrag nach um etwa den Faktor … kleiner | S06 |
| strings/ch10_01.py:41 | s101-fig1-long: um etwa den Faktor #17 kleiner → dem Betrag nach um etwa den Faktor #17 kleiner | S06 |
| src/ch10_05_solutions.tex:32–33 | Die Geschwindigkeit ist die des langsamen Schritts → Die Geschwindigkeit der Gesamtreaktion ist die Geschwindigkeit $v=…$ von Schritt 2, der das Produkt bildet | N01 |
| src/ch11_01.tex:176 | der Exponent gleich $E/(RT)$ → $-E/(RT)$ | S07 |
| src/ch11_01.tex:485–486 | Die Gleichung hat die Gestalt → Der Exponentialfaktor der Gleichung hat die Gestalt; new sentence: Gleichgewichtskonstante ohne den Freiheitsgrad entlang der Reaktionskoordinate, überführt in $k_\mathrm{B}T/h$ (Abschnitt 27.1) | Eyring 11.1 |
| src/ch11_02.tex:120–121 | Das Verhältnis $K=\khin/\krueck$ … (Abschnitt …) → Das Verhältnis $\khin/\krueck$ …, bei festem Standardzustand proportional zu $K$ (Abschnitt …), | N02 |
| src/ch11_02.tex:130 | also $K$ → proportional zu $K$ | N02 |
| src/ch11_02_solutions.tex:22–23 | Die Gleichgewichtskonstante $K=\khin/\krueck$ ändert sich … → Das Verhältnis $\khin/\krueck$ ändert sich …, und ebenso wenig die Gleichgewichtskonstante $K$, zu der es bei festem Standardzustand proportional ist | N02 |
| src/ch11_03.tex:295–296 | Eq. 11.14: Y update on one line, 6 → 5 lines (English layout) | Eq. 11.14 |
| src/ch12_02.tex:380–382 | diesen Strom …, eine Stoffmenge an A pro Zeiteinheit, den Ausdruck → diesen gesamten Strom … den Ausdruck …. Dieser Strom ist eine Stoffmenge an A pro Zeiteinheit, nicht pro Flächeneinheit wie eine Stromdichte. | S08 |
| src/ch12_02.tex:404 | den Strom zu einem einzelnen B → den gesamten Strom zu einem einzelnen B | S08 |
| src/ch13_01.tex:25 | zwei beliebige Punkte → zwei aufeinanderfolgende Punkte | S22 |
| src/ch13_02.tex:87 | unbeschränkt wächst, wenn λ gegen null geht → an der unteren Grenze $\lambda=0$ gegen $-\infty$ geht und das Integral diesen Wert abzieht | S09 |

English changes carried: 36 of 36 (T1 14 of 14; T2 19 of its 20 Chapter 9–13 rows, the 20th being the unchanged
source line of fig-ch10-rat-tangent; F 3, the Fig. 4.7 labels, its long description and N08; F's photo rows for
Figs. 7.6 and 7.9 need nothing in German). Chapter 8 has no English change.

Gates: `de_v211c1_a` (0–6) and `de_v211c1_b` (7–12) GATE PASSED; `de_v211c1_c` (13) print only (gate stopped at the
orchestrator's request). Details and pages: `translations/de/checks/v211_changes.md`, section Gates.
