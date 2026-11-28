# German edition: English 2.1.1 changes carried over (v211_changes.md)

## Chapters 0–13 (DE-C1)

Translator DE-C1 (Opus 5.5, claude-opus-5-5), 2026-11-25. Brief `work/v211/carry_over.md`. Source: `git diff e070eff5
HEAD -- book/src book/compute`, reasons in `work/v211/changelog/T1.md`, the Chapter 9–13 rows of `T2.md` and the
Chapter 4 and 7 rows of `F.md`; figure strings from the translators' list in `work/v211/reports/F.md` and T2's
`s101-fig1-long`. Only the changed passages were touched, in the wording left by DE-C's caption pass (fe3e5b1a; the
Fig. 7.12 and Fig. 9.4 fixes are made in the new caption sentences). Line numbers are those of the German files before
this set.

Counts (script, comments stripped) for every changed `.tex` file: `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`,
`\begin`, `\nonumber` and `\\` change by the same amount as in the English file (by 0, except `\\`, which follows the
new English line breaks), and the `\val` keys match the English as multisets. Three files differ from the English by
the same count before and after (ch00_02 one extra `\term`, ch09_03 and ch09_03_practice one `\SI` fewer: older
German choices in passages this set did not touch). `compute/run_de.py ch04_03 ch07_04 ch10_01` passes.

| file | English change (item) | German old → new |
| --- | --- | --- |
| src/ch00_01.tex:203–204 | "leaves kcal² kJ⁻¹, which no energy carries" → "still a unit of energy but not the one we want" (N06) | „bleibt die unübliche Mischform $\mathrm{kcal^2\,kJ^{-1}}$ stehen“ → „bleibt $\mathrm{kcal^2\,kJ^{-1}}$ stehen, zwar ebenfalls eine Einheit der Energie, aber nicht die gesuchte“ (the German never said "no energy"; the new clause carries the English point) |
| src/ch00_02.tex:177 | "any positive base a" → "a ≠ 1" (N15) | „positiven Basis $a$“ → „positiven Basis $a\neq1$“ |
| src/ch01_02.tex:225 | "shrinks the exponent" → "shrinks the magnitude of the exponent" (S01) | „verkleinert den Exponenten“ → „verkleinert den Betrag des Exponenten“ |
| src/ch01_02.tex:287 | "the exponent at the peak equals 1" → "−1" (S01) | „Der Exponent am Maximum ist gleich 1“ → „… gleich $-1$“ |
| src/ch01_02_solutions.tex:22 | P spd-area (a): the exponent is −Mv²/(2RT) = −… (S01) | `$Mv^2/(2RT)=\val{s12-e3-expo}$` → `$-Mv^2/(2RT)=-\val{s12-e3-expo}$` |
| src/ch01_02_solutions.tex:39–45 | P spd-exp: −Mv²/(2RT) equals −v²/v_mp²; exponents −4, −1, −1/4 (S01) | „der Exponent $Mv^2/(2RT)$ gleich $v^2/v_\mathrm{w}^2$“ → the same with both minus signs; „ist der Exponent 4, … ist er 1“ → „$-4$ … $-1$“; „$\frac{1}{4}$“ → „$-\frac{1}{4}$“ |
| src/ch02_04.tex:59 | "depends on how fast the pressure falls" → "on how the pressure falls as the volume grows" (S02) | „wie schnell der Druck fällt“ → „wie der Druck mit wachsendem Volumen fällt“ |
| src/ch03_03.tex:282–285 | two routes equated, 4 → 2 lines (p. 62 eq) | nearest merge, 4 → 3 lines: line 1 as in English (ΔrH°(T₁) + ∫ Produkte); the English line 2 with „Reaktanten“ was 307 px in the 298 px HTML column (a new OVERHANG in the first gate), so ΔrH°(T₂) keeps its own line, as in v2.1 |
| src/ch05_03.tex:336–338 | "We split this enthalpy …"; "Divided by T², the second part leaves …, whose integral is …" (p. 99 dense) | the German already had two sentences here; „Wir zerlegen diesen Ausdruck“ → „Wir zerlegen diese Enthalpie“, „wird dieser Teil zu“ → „wird der zweite Teil zu“ |
| src/ch05_03.tex:345–346 | integrated Gibbs–Helmholtz, 4 → 3 lines (p. 99 eq) | the English layout |
| src/ch06_02.tex:327–330 | tangent lines μB(l), μB(s), 4 → 2 lines (p. 114 eq) | the English layout |
| src/ch07_02.tex:300–301 | ln W: −N_B ln N_B moved up, 4 → 3 lines (p. 132 eq) | the English layout; the text's „erste … zweite … dritte“ line now holds, as in English |
| src/ch07_05.tex:329 | Fig. 7.12 caption: "whose slope grows in magnitude with \|z₊z₋\|" (S03) | „deren Steigung mit $\|z_+z_-\|$ wächst“ → „deren Gefälle mit $\|z_+z_-\|$ wächst“ (finding sentence of DE-C's caption; *Gefälle* is the steepness of a falling line, so the magnitude without a longer phrase: „Steigung dem Betrag nach“ made the caption one line longer and Chapter 7 one page longer; alt text and long description unchanged, as in English) |
| strings/ch07_04.py:120–124 | s74-f2-long (Fig. 7.8): "Below the azeotropic ethanol mole fraction, the vapor squares lie to the right of the liquid circles; above it, to the left" (N13) | „Die Quadrate des Dampfes liegen unterhalb des Azeotrops rechts von den Kreisen der Flüssigkeit und oberhalb links davon.“ → „Unterhalb des azeotropen Stoffmengenanteils des Ethanols liegen die Quadrate des Dampfes rechts von den Kreisen der Flüssigkeit, oberhalb davon links.“ (English comment lines updated) |
| strings/ch04_03.py:13 (FIG) | Fig. 4.7: the one key "adiabat" → "adiabat, gas cools" (2 → 3) and "adiabat,\ngas warms" (4 → 1) (OS 10:26) | „Adiabate“ → „Adiabate,\nGas wird kälter“ (two lines, so that it stays inside the frame) and „Adiabate,\nGas wird\nwärmer“ (three lines, y = 3.0, 7 pt, between the ticks at 2 and 4 bar and clear of the curve and its arrow; „Gas erwärmt sich“ touched the curve; checked in `build/look/de_ch04_03_cycle.png`) |
| strings/ch04_03.py:28–29 | s43-flow-alt (Fig. 4.5): "…into work; a heat pump delivers as heat the work it receives plus outdoor heat" (N08) | „…in Arbeit um, eine Wärmepumpe liefert ihre Arbeit plus Wärme aus der Außenluft.“ → „…in Arbeit um; eine Wärmepumpe gibt Arbeit plus Wärme der Außenluft als Wärme ab.“ (154 characters; English 160) |
| strings/ch04_03.py:48–50 | s43-fig-cycle-long (Fig. 4.7): "… to state 3 (…) as the gas cools"; "… to state 1 as the gas warms" | „… zu Zustand #12 (#13 L, #14 bar).“ → „… (#13 L, #14 bar), während sich das Gas abkühlt.“; „… steil zu Zustand #19 an.“ → „… an, während sich das Gas erwärmt.“ |
| src/ch09_01_practice.tex:28–29 | P9.4: "if all of the current reduces copper ions" (S04) | „wenn jedes Elektron ein Kupferion reduziert“ → „wenn der gesamte Strom Kupferionen reduziert“ |
| src/ch09_02.tex:498–499 | ΔrH° display: "× 0.4149 V" joined to its line, 6 → 5 lines (Eq. p. 178) | the English layout |
| src/ch09_03.tex:282 | Fig. 9.4 alt text: "a chain of short grooves along grain boundaries after brief heating" | „eine Kette einzelner Löcher“ → „eine Kette kurzer Furchen“ („nach kurzem Erhitzen“ stays) |
| src/ch09_03.tex:287–288 | Fig. 9.4 long description: "a chain of separate grooves" | „eine Kette einzelner kleiner Löcher …; jedes ist viel kürzer“ → „eine Kette einzelner Furchen …; jede ist viel kürzer“ |
| src/ch09_03.tex:296–297 | Fig. 9.4 caption: "separate short grooves along the boundaries in (a)" | „Einzelne Löcher entlang der Grenzen in (a)“ → „Einzelne kurze Furchen entlang der Grenzen in (a)“ (DE-C's sentence form; „Gräben“ stays for the trenches) |
| src/ch09_03_practice.tex:63–65 | C9 pump: "concentration gradient and the electrical force of the membrane potential … helped by that electrical force" (S05) | „gegen ihr Konzentrationsverhältnis und gegen das Membranpotential … gegen ihr Konzentrationsverhältnis, aber vom Membranpotential unterstützt“ → „gegen ihren Konzentrationsgradienten und gegen die elektrische Kraft des Membranpotentials … gegen ihren Konzentrationsgradienten, aber von dieser elektrischen Kraft unterstützt“ (term base: Konzentrationsgradient) |
| src/ch10_01.tex:82–84 | "the slope is −X, smaller in absolute value by a factor of about" (S06) | „Bis $t=…$ ist die Steigung auf … gefallen, um etwa den Faktor … kleiner“ → „Bei $t=…$ beträgt die Steigung …, dem Betrag nach um etwa den Faktor … kleiner“ (the German "gefallen" had the same error) |
| strings/ch10_01.py:41 | s101-fig1-long (Fig. 10.1): "smaller in absolute value by a factor of about" (S06) | „um etwa den Faktor #17 kleiner“ → „dem Betrag nach um etwa den Faktor #17 kleiner“ |
| src/ch10_05_solutions.tex:32–33 | P10.33(a): "The overall rate is the rate of step 2, which forms the product," (N01) | „Die Geschwindigkeit ist die des langsamen Schritts, $v=…$,“ → „Die Geschwindigkeit der Gesamtreaktion ist die Geschwindigkeit $v=…$ von Schritt 2, der das Produkt bildet,“ (formula at its noun, stil_de §3c) |
| src/ch11_01.tex:176 | Derivation 11.1: the exponent is $-E/(RT)$ (S07) | `$E/(RT)$` → `$-E/(RT)$` |
| src/ch11_01.tex:485–486 | "Its exponential has the shape of K …"; new sentence: an equilibrium constant with one degree of freedom of the activated complex, its motion along the reaction path, removed and turned into $k_\mathrm{B}T/h$ (Section 27.1) (Eyring 11.1) | „Die Gleichung hat die Gestalt von $K=…$“ → „Der Exponentialfaktor der Gleichung hat die Gestalt von $K=…$“; new: „Dieser Exponentialfaktor ist eine Gleichgewichtskonstante, aus der ein Freiheitsgrad des Übergangszustands, seine Bewegung entlang der Reaktionskoordinate, herausgenommen und in den Faktor $k_\mathrm{B}T/h$ überführt worden ist (Abschnitt~\ref{sec-ch27-rates}).“ (term base: activated complex = Übergangszustand; 11.1 and 27.1 call the path Reaktionskoordinate) |
| src/ch11_02.tex:120–121 | misconception box: "Their ratio k_f/k_r, proportional to K at a fixed standard state (Section 10.3)" (N02) | „Das Verhältnis $K=\khin/\krueck$ der beiden Konstanten (Abschnitt …)“ → „Das Verhältnis $\khin/\krueck$ der beiden Konstanten, bei festem Standardzustand proportional zu $K$ (Abschnitt …),“ |
| src/ch11_02.tex:130 | "…, proportional to K," (N02) | „also $K$“ → „proportional zu $K$“ |
| src/ch11_02_solutions.tex:22–23 | P11.10(c): "The ratio k_f/k_r changes by a factor of 1, …, and neither does the equilibrium constant K, to which it is proportional at a fixed standard state." (N02) | „Die Gleichgewichtskonstante $K=\khin/\krueck$ ändert sich um den Faktor 1, also gar nicht.“ → „Das Verhältnis $\khin/\krueck$ ändert sich um den Faktor 1, also gar nicht, und ebenso wenig die Gleichgewichtskonstante $K$, zu der es bei festem Standardzustand proportional ist.“ |
| src/ch11_03.tex:295–296 | Eq. 11.14: Y update on one line, 6 → 5 lines | the English layout |
| src/ch12_02.tex:380–382 | "gives this total flow …, an amount of A per unit time, not per unit area like a flux." (S08) | „ergibt für diesen Strom in die Kontaktkugel, eine Stoffmenge an A pro Zeiteinheit, den Ausdruck $…$.“ → „ergibt für diesen gesamten Strom in die Kontaktkugel den Ausdruck $…$. Dieser Strom ist eine Stoffmenge an A pro Zeiteinheit, nicht pro Flächeneinheit wie eine Stromdichte.“ (12.1 and the term base call the flux Stromdichte, the flow Strom) |
| src/ch12_02.tex:404 | "Multiplying the total flow into one B" (S08) | „den Strom zu einem einzelnen B“ → „den gesamten Strom zu einem einzelnen B“ |
| src/ch13_01.tex:25 | "separates two consecutive points at the same stage" (S22) | „zwei beliebige Punkte im gleichen Stadium“ → „zwei aufeinanderfolgende Punkte im gleichen Stadium“ |
| src/ch13_02.tex:87 | "because −λ⁻³/3 tends to −∞ at the lower limit λ=0, and the integral subtracts it" (S09) | „weil $-\lambda^{-3}/3$ unbeschränkt wächst, wenn $\lambda$ gegen null geht“ → „weil $-\lambda^{-3}/3$ an der unteren Grenze $\lambda=0$ gegen $-\infty$ geht und das Integral diesen Wert abzieht“ |

Nothing to do: Figs. 7.6 and 7.9 (photos, shared files from `book/figures/thirdparty/`; the German credits do not print
the gamma); the CSV of Fig. 4.7 (unchanged); Chapter 8 (no English change); `registry/images.json` (no "pits" text).
The two English displays left at their v2.1 layout (p. 53, p. 82) are unchanged in German.

### Gates (2026-11-25, jobs de_v211c1_*; evidence in `build/gate/de_v211c1_a`, `_b`)

`build_de.ps1 -Chapters … -Job de_v211c1_a|b|c` and `gate_de.ps1` with the same arguments, one at a time. English aux
snapshot of 2026-11-24 11:25. Pages "before" are DE-C's builds of the same chapter groups (`de_c_a.pdf`, `de_c_b.pdf`,
`de_c_c.pdf`), chapter spans from the PDF outline.

| Job | Chapters | PDF/UA-2 | /Lang | axe (runs, violations) | reflow 320 px | numbers | fallbacks | gate | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| de_v211c1_a | 0–6 | PASS | de-DE | 236, 0 | FAIL 0, OVERHANG 2 | 0 problems | 0 | GATE PASSED | 0: 16 → 16, 1: 19 → 19, 2: 21 → 21, 3: 16 → 16, 4: 26 → 26, 5: 21 → 21, 6: 22 → 22 |
| de_v211c1_b | 7–12 | PASS | de-DE | 200, 0 | FAIL 0, OVERHANG 1 | 0 problems | 0 | GATE PASSED | 7: 28 → 29, 8: 22 → 22, 9: 17 → 17, 10: 30 → 30, 11: 21 → 21, 12: 13 → 13 |
| de_v211c1_c | 13 | print only | | | | | | stopped (orchestrator, before the whole-book build) | 13: 24 → 24 |

German pass of the HTML: 0 problems in both gated jobs; 0 overfull boxes in all three print logs. `collisions_de.py`:
no hit in a changed passage. Two fixes were made after these gates and are not yet rebuilt (the whole-book gate
covers them): (1) the new OVERHANG of group A was the 3.3 display (`Chx1.Sx7.EGx73`, 307 px in 298 px), now 3 lines
instead of 2; the other OVERHANG is the existing one of DE-C's gate. (2) Chapter 7 grew by a page because the Fig. 7.12
caption gained a line („dem Betrag nach“); the caption now says „deren Gefälle mit $|z_+z_-|$ wächst“, one character
shorter than the 2.1 wording, so the page should come back.

## Chapters 14–27 (DE-C2)

Translator DE-C2 (Opus 5.5, claude-opus-5-5), 2026-11-25. Brief `work/v211/carry_over.md`. Source: `git diff e070eff5
HEAD -- book/src book/compute`, reasons in the Chapter 14–16 rows of `work/v211/changelog/T2.md`, all of `T3.md` and
the Chapter 15 and 17 rows of `F.md`; figure strings from the translators' lists in `work/v211/reports/F.md` and
`T3.md`. Only the changed passages were touched, in the wording left by DE-C's caption pass; the new caption of
Fig. 17.6 and the changed caption of Fig. 18.2 follow `stil_de.md` §7. Line numbers are those of the German files after
this set; the short list with item IDs is `work/v211/changelog/DE-C2.md`.

Counts (script) for every changed `.tex` file: `\label`, `\ref`/`\eqref`, `\val`, `\term`, `\SI`, `\begin`,
`\eqbreak` and `\\` equal the English file's (except `\\` in ch25_03, one more: the q_ortho break kept, see below);
`tools/numbers_de.py` passes for Chapters 14, 15, 17–20 and 22–27; `compute/run_de.py ch17_02 ch18_02 ch20_03 ch26_01`
passes. Line endings kept per file (CRLF or LF).

| file | English change (item) | German old → new |
| --- | --- | --- |
| src/ch14_01.tex:102 | "a quantity that acts on a function and returns another function" (S10) | „die auf eine Funktion wirkt, statt sie zu multiplizieren“ → „die auf eine Funktion wirkt und wieder eine Funktion liefert“ |
| src/ch14_04.tex:12 | baseball "has a smallest possible velocity spread of only" (S11) | „hat eine Geschwindigkeitsunschärfe von nur“ → „hat eine kleinstmögliche Geschwindigkeitsunschärfe von nur“ |
| src/ch15_03.tex:290 | ψ₁ on one line, 4 → 3 lines (Eq. p. 298) | the English layout |
| src/ch15_03_solutions.tex:4–6 | P15.15: "the Gaussian wavefunction of Eq. 15.11, whose probability density \|ψ₀\|² does not change in time" (N04) | „die Gauß-Funktion aus Gl. …, eine zeitlich unveränderliche Wahrscheinlichkeitsdichte, die sich über einen Bereich um $r_\mathrm{e}$ verteilt“ → „die gaußförmige Wellenfunktion aus Gl. …, deren Wahrscheinlichkeitsdichte $\lvert\psi_0\rvert^2$ sich zeitlich nicht ändert und sich über einen Bereich um $r_\mathrm{e}$ verteilt“ |
| src/ch17_01.tex:108 | Eq. 17.2: the two terms of V_eff on one line, 4 → 3 lines (EQ) | the English layout |
| src/ch17_01.tex:336–337 | "Dividing the energy difference by hc gives the wavenumber ν̃ = ν/c = 1/λ" (S12) | „Teilen durch $hc$ macht aus der Frequenz die Wellenzahl $\tilde{\nu}=1/\lambda$“ → „Teilen wir die Energiedifferenz durch $hc$, so erhalten wir die Wellenzahl $\tilde{\nu}=\nu/c=1/\lambda$“ |
| src/ch17_02.tex:491–497 | text at Fig. 17.6: six orbitals; "Of these, only 3p_z has a radial node, and its surface is cut open …; in 4f_xyz (l = 3), they are the planes xy, yz, and xz, which divide it into eight lobes of alternating sign." (17.6 item 2) | „für 1s, $2\mathrm{p}_z$, $3\mathrm{d}_{z^2}$ und $3\mathrm{d}_{xy}$; keines dieser Orbitale hat einen Radialknoten, und die $l$ Winkelknoten … verlaufen durch die Lücken zwischen ihren Keulen.“ → „für 1s, $2\mathrm{p}_z$, $3\mathrm{p}_z$, $3\mathrm{d}_{z^2}$, $3\mathrm{d}_{xy}$ und $4\mathrm{f}_{xyz}$. Von diesen Orbitalen hat nur $3\mathrm{p}_z$ einen Radialknoten; seine Fläche ist aufgeschnitten, damit die inneren Keulen innerhalb seiner Knotenkugel zu sehen sind. Die $l$ Winkelknoten … verlaufen durch die Lücken zwischen den Keulen. Bei $4\mathrm{f}_{xyz}$ ($l=3$) sind es die Ebenen $xy$, $yz$ und $xz$, die das Orbital in acht Keulen mit abwechselndem Vorzeichen teilen.“ |
| src/ch17_02.tex:518–529 | caption of Fig. 17.6: radial node of 3p_z, six orbitals, the cut quarter, axis reaches 1s, 2p, 3p, 3d, 4f (17.6 item 1) | new by §7: „Keulen mit entgegengesetztem Vorzeichen sind durch Winkelknoten getrennt, die durch die Lücken zwischen ihnen verlaufen. Bei $3\mathrm{p}_z$ trennt sie außerdem ein Radialknoten, die Kugel zwischen seinen inneren und äußeren Keulen. Gezeigt sind Isoflächen der Orbitale 1s, …, $3\mathrm{p}_z$, … und $4\mathrm{f}_{xyz}$ des Wasserstoffs. … Das dem Betrachter zugewandte Viertel der $3\mathrm{p}_z$-Fläche ist weggeschnitten, damit die inneren Keulen sichtbar werden. … Die Achsenlinien reichen vom Kern aus \val{s172-f4-ax-1s}~$a_0$ weit (1s), \val{s172-f4-ax-2p}~$a_0$ (2p), \val{s172-f4-ax-3p}~$a_0$ (3p), \val{s172-f4-ax-3d}~$a_0$ (3d) und \val{s172-f4-ax-4f}~$a_0$ (4f).“ (was: „reichen für 1s, 2p und 3d \val{…}, \val{…} und \val{…}~$a_0$ weit vom Kern“; the unit now stands at each value, so no list of bare decimals) |
| strings/ch17_02.py:18 | new panel title "3p$_z$, cut open" (17.6) | „3p$_z$, geöffnet“ („aufgeschnitten“ ran through the panel's z axis; checked in `build/look/de_ch17_02_orb3d.png`) |
| strings/ch17_02.py:42–43 | new CSV cells "3p z, inner lobe", "3p z, outer lobe" (17.6) | „3p z, innere Keule“, „3p z, äußere Keule“ |
| strings/ch17_02.py:99–100 | s172-f4-alt: "Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and 4f xyz; gaps between lobes mark nodes." | „Isoflächen in drei Dimensionen von 1s, 2p z, 3p z (aufgeschnitten), 3d z Quadrat, 3d xy und 4f xyz; Lücken zwischen den Keulen markieren Knoten.“ |
| strings/ch17_02.py:102–115 | s172-f4-long for six panels (11 numbers) | „Sechs Teilbilder zeigen die Flächen konstanten Betrags von psi, die #0 Prozent der Wahrscheinlichkeit einschließen. … Alle Abstände sind in Bohrschen Radien angegeben. 1s: eine Kugel mit dem Radius #1. 2p z: … unter der xy-Knotenebene, jede bis #2 reichend. 3p z, das vordere Viertel weggeschnitten: in jeder Hälfte eine kleine innere Keule, die bis #3 reicht, in einer schalenförmigen äußeren Keule mit entgegengesetztem Vorzeichen, die bis #4 reicht und jenseits der Knotenkugel mit dem Radius #5 liegt. 3d z Quadrat: …, bis #6 reichend, ein negativer Ring, bis #7 reichend, und zwischen ihnen die Knotenkegel unter #8 Grad zu z. 3d xy, von oben gesehen: vier Keulen zwischen den Achsen, mit abwechselndem Vorzeichen, bis #9 reichend. 4f xyz: acht Keulen in Richtung der Würfelecken, bis #10 reichend; ihr Vorzeichen wechselt an den Knotenebenen xy, yz und xz.“ |
| src/ch18_01_practice.tex:17 | P18.3: "The energy computed with the trial function x(L−x) lies …" (N10) | „Die Energie der Testfunktion $x(L-x)$ liegt“ → „Die mit der Testfunktion $x(L-x)$ berechnete Energie liegt“ |
| src/ch18_02.tex:31–32 | Eq. 18.6, helium Hamiltonian 3 → 2 lines, plain parentheses (EQ) | the English layout |
| src/ch18_02.tex:284, 288 | Fig. 18.2 caption: "Reducing the effective-charge parameter from 2 …"; "at $Z_\mathrm{eff}=2$" (N16) | „Verkleinert man die Orbitalladung von“ → „Verkleinert man den Parameter der effektiven Ladung von“; „bei der Orbitalladung \val{s182-Z}“ → „bei $Z_\mathrm{eff}=\val{s182-Z}$“ |
| src/ch18_02_practice.tex:22 | P18.13: "which fixes the effective charge of the model at 1" (S13) | „hält die Kernladung bei 1 fest“ → „legt die effektive Ladung des Modells auf 1 fest“ |
| strings/ch18_02.py:17–19, 38, 53, 63 | Fig. 18.2 annotation "first order ($Z_\mathrm{eff}=2$)", x axis, CSV heading, alt text, long description (N16) | „erste Ordnung\n(Orbitalladung #0)“ → „erste Ordnung\n($Z_\mathrm{eff}=#0$)“; „Orbitalladung, $Z_\mathrm{eff}$“ → „Parameter der effektiven Ladung, $Z_\mathrm{eff}$“ (also CSV); alt and long: „die Orbitalladung“ → „den Parameter der effektiven Ladung“, „bei der Orbitalladung #12“ → „bei einem Parameter der effektiven Ladung von #12“ |
| src/ch18_04.tex:375–376 | "so the lines used connect it with an excited level" (S14) | „daher enden die verwendeten Linien dort“ → „daher verbinden die verwendeten Linien es mit einem angeregten Niveau“ |
| src/ch19_04.tex:82–83 | Math note: "The electron's contribution to the charge assigned to each atom is then its charge times …" (N03) | „Die Ladung an jedem Atom ist dann ein gewichteter Mittelwert: das Produkt aus der Ladung des Elektrons und dem Anteil“ → „Der Beitrag des Elektrons zu der Ladung, die jedem Atom zugeordnet wird, ist dann das Produkt aus seiner Ladung und dem Anteil“ |
| src/ch19_04.tex:215–217 | Table 19.4 note: "N⁻ is not a bound anion; the table lists only atoms that form stable anions" (N07) | „weil sein negatives Ion $\mathrm{N^-}$ nicht stabil ist; das Atom hat also keine Elektronenaffinität, die sich angeben ließe“ → „weil $\mathrm{N^-}$ kein gebundenes Anion ist; die Tabelle nennt nur Atome, die stabile Anionen bilden“ |
| src/ch19_04.tex:251 | Δ for HF, 4 → 3 lines (EQ p. 370) | the English layout |
| strings/ch20_03.py:46–48 | s203-fig1-long: "Round 1 lowers the total energy of helium below the value computed with the starting orbital, that of a lone electron with no repulsion, by …" (N17) | „Runde #2 senkt die Energie der Anfangsschätzung, des Orbitals eines einzelnen Elektrons ohne Abstoßung, um #3 Millihartree.“ → „Runde #2 senkt die Gesamtenergie des Heliums um #3 Millihartree unter den Wert, den das Anfangsorbital ergibt, das Orbital eines einzelnen Elektrons ohne Abstoßung.“ |
| src/ch22_02.tex:83 | Math note "(the principal axes of inertia)" (S16) | „(die Hauptträgheitsachsen, deren Lage durch eine Symmetrieachse festgelegt wird)“ → „(die Hauptträgheitsachsen)“ |
| src/ch22_02.tex:297–300 | p. 420 passage in three sentences (DP) | „Klammern wir den gemeinsamen Faktor … aus und multiplizieren das Quadrat aus, so ergibt sich …, wobei … ist; die Differenz beträgt also …“ → „Beide Terme enthalten den Faktor $(J+1)^2$, ihre Differenz ist also … . Multiplizieren wir das Quadrat aus, so erhalten wir … . Die Differenz beträgt demnach $4(J+1)^3$, und die Linien liegen nun bei …“ |
| src/ch23_03.tex:179 | "In the usual linear cavity, two mirrors" (S17) | „In jedem Laser schicken zwei Spiegel“ → „Im üblichen linearen Resonator schicken zwei Spiegel“ (Resonator as in 23.3, line 220) |
| src/ch24_02.tex:233 | misconception: "Equivalent nuclei to which each nucleus outside the group couples equally" (S18) | „Äquivalente Kerne, die zudem mit jedem anderen Kern gleich koppeln“ → „Äquivalente Kerne, mit denen jeder Kern außerhalb der Gruppe gleich koppelt“ |
| src/ch24_02.tex:251–252 | definition: "each nucleus outside the group couples equally to all members of the group" (S18) | „wenn zusätzlich jeder von ihnen mit jedem anderen Kern des Moleküls gleich koppelt“ → „wenn zusätzlich jeder Kern außerhalb der Gruppe mit allen Kernen der Gruppe gleich koppelt“ |
| src/ch24_02.tex:285–286 | Example 24.2: "a methyl group without resolved coupling to other protons. Both candidates contain such a group and an ethyl group" (S19) | „eine Methylgruppe, deren benachbarter Kohlenstoff keine Protonen trägt. Beide Kandidaten enthalten diese beiden Gruppen“ → „eine Methylgruppe ohne aufgelöste Kopplung mit anderen Protonen. Beide Kandidaten enthalten eine solche Gruppe und eine Ethylgruppe“ |
| src/ch24_02.tex:295 | "no coupling to the CH₂ protons, because" ("either" dropped) (S19, flag C2) | „zeigt auch keine Kopplung“ → „zeigt keine Kopplung“ |
| src/ch24_02_solutions.tex:59–60 | P24.10 (d): "For magnetic equivalence, each nucleus outside the pair would have to couple equally to both of them." (S18) | „Magnetisch äquivalente Kerne müssten mit jedem anderen Kern gleich koppeln.“ → „Für magnetische Äquivalenz müsste jeder Kern außerhalb des Paares mit beiden gleich koppeln.“ |
| src/ch25_01.tex:184 | ln W chain, first relation on one line, 5 → 4 lines (EQ p. 468) | the English layout |
| src/ch25_01.tex:189–192 | "of the first line … the second line … the third, … the fourth" (EQ p. 468) | „der ersten beiden Zeilen … die dritte Zeile … die vierte … die fünfte“ → „der ersten Zeile … die zweite Zeile … die dritte … die vierte“ |
| src/ch25_01.tex:240–241 | "can have a maximum only where its partial derivative … is zero" (S20) | „ist … dort am größten, wo ihre partielle Ableitung“ → „kann … ein Maximum nur dort haben, wo ihre partielle Ableitung“ |
| src/ch25_02.tex:216–219 | Your turn: "ground level X, which has 3 states, while the a level has 2 … these two electronic levels" (LV, flag C1) | „des Grundzustands X, der aus … Zuständen besteht, während der a-Zustand aus … besteht“ → „des Grundniveaus X, das aus … Zuständen besteht, während das a-Niveau aus … besteht“; „elektronischen Zustände“ → „elektronischen Niveaus“ („a-Zustands“ at the start and „im a-Zustand“ stay, as in English) |
| src/ch25_02.tex:235–238 | "because its ground level is not a single state. The level X ³Σg⁻ …" (LV) | „weil sein Grundzustand kein einzelner Zustand ist. Sein Grundzustand X …; er ist ein Triplett … Er besteht“ → „weil sein Grundniveau kein einzelner Zustand ist. Das Niveau X …; es ist ein Triplett … Es besteht“ |
| src/ch25_02.tex:241, 243 | "The next level, a ¹Δg, consists of 2 states" (LV) | „Der nächste Zustand, a …“ → „Das nächste Niveau, a …“; „Er liegt“ → „Es liegt“ |
| src/ch25_02.tex:249 | "the a level has no share worth counting" (LV, flag C1) | „der a-Zustand hat keinen nennenswerten Anteil“ → „das a-Niveau hat keinen nennenswerten Anteil“ |
| src/ch25_03.tex:419–421 | x_para, q_para, q_ortho, 5 → 3 lines (EQ p. 478) | q_para joined as in English (5 → 4 lines); q_ortho keeps its break before × e: with „ungerade“ the joined line was 316 px in the 298 px HTML column at 320 px and widened the page (gate FAIL, de_c2_b) |
| strings/ch26_01.py:48 | s261-fig1-alt: "the peak near the mean" (N11) | „Das Maximum am Mittelwert“ → „Das Maximum nahe dem Mittelwert“ |
| src/ch26_02.tex:257–261 | Eq. 26.11: align → eqchain, \biggl[ … \biggr] (EQ) | the English layout |
| src/ch27_01.tex:268–270 | Eq. 27.4, 7 → 5 lines (EQ) | the English layout |
| src/ch27_01.tex:336–340 | "divides the ratio of partition functions in K‡ …; That ratio times k_BT/h is the pre-exponential factor A, while the Boltzmann factor stays apart. … the ratio A/A_coll counts this loss, and it is the steric factor P" (S21) | „teilt jeder solche Tausch $K^\ddagger$ daher ungefähr durch … Da die Zwei-Atom-Formel Term für Term das $A_\mathrm{Stoß}$ der Stoßtheorie wiedergibt, ist der Faktor, um den $K^\ddagger$ unter ihr liegt, gleich $A/A_\mathrm{Stoß}$, also der sterische Faktor $P$“ → „teilt jeder solche Tausch das Verhältnis der Zustandssummen in $K^\ddagger$ daher ungefähr durch … Dieses Verhältnis, multipliziert mit $k_\mathrm{B}T/h$, ist der präexponentielle Faktor $A$; der Boltzmann-Faktor bleibt davon getrennt. Da die Zwei-Atom-Formel Term für Term das $A_\mathrm{Stoß}$ der Stoßtheorie ergibt, erfasst das Verhältnis $A/A_\mathrm{Stoß}$ diesen Verlust; es ist der sterische Faktor $P$“ |
| src/ch27_02.tex:74–77 | Δ‡S°: align* → eqchain* (EQ p. 507) | the English layout |

Nothing to do: P14.26 (N09; the German „in einer … nm breiten Pore eines porösen Feststoffs“ already ties the width to
the pore), the 16.1 split (the German already has two sentences), Fig. 15.5 (arrow positions only; the German figure
is made from the English script), the 4f panel title and CSV cell of Fig. 17.6 (no English words), the code comment
of `ch18_02.py` (no output). The English displays T3 left at their v2.1 layout (p. 382, p. 498, Eq. 18.5, Eq. 17.3) are
unchanged in German.

### Gates (DE-C2)

| Job | Chapters | veraPDF UA-2 | /Lang | axe | reflow | numbers | fallbacks | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| de_c2_a | 14, 15, 17–20 | PASS | de-DE | 0 of 200 runs | FAIL 0, OVERHANG 3 (the 3 of DE-C's de_c_c) | 0 | 0 | PASSED |
| de_c2_b | 22–27 | PASS | de-DE | 0 violations, 1 page wider than 320 px | FAIL 1 (25.3, q_ortho joined) | 0 | 0 | FAILED: axe, reflow |
| de_c2_c | 25 (q_ortho split again) | PASS | de-DE | 0 of 48 runs | FAIL 0, OVERHANG 0 | 0 | 0 | PASSED |

Chapters 22–24, 26 and 27 passed every check in de_c2_b (its one failure is the 25.3 page; the one OVERHANG, in 27.1,
is the same display as in DE-C's de_c_d). No overfull box in any print log. Chapter 16 has no change and was not
rebuilt.

Pages (chapter body, chapter builds; before = DE-C's de_c_c, de_c_19 and de_c_d): 14: 23 → 23, 15: 20 → 20, 17: 19 →
20, 18: 21 → 21, 19: 23 → 23, 20: 24 → 24, 22: 28 → 28, 23: 17 → 17, 24: 16 → 16, 25: 23 → 23, 26: 17 → 17,
27: 12 → 12. Chapter 17 grows by one page: its last page was full in 2.1, and the six-panel Fig. 17.6 is 1.6 in
taller than the four-panel one, so eleven lines of the last practice item move to a new page (Fig. 17.6 stays on the
chapter's 12th page).
