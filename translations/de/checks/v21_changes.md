# German edition: English 2.1 changes carried over (v21_changes.md)

Translator (Opus 5.5, claude-opus-5-5), 2026-11-24. Source: `git diff v2.0 ac0de40a -- book/src book/compute`, reasons in
`work/v21/changelog/ch03.md`, `ch10.md`, `ch13.md`, `ch17.md`, `ch25.md`. Only the changed passages were touched; every
`\val`, `\SI`, label, `\ref` and `\term` follows the English (counts checked per file: equal, except the existing keyed
`\term[g-Faktor des Elektrons]` in 17.3, unchanged).

| file | English change | German old → new |
| --- | --- | --- |
| ch03_01.tex (Eq. 3.4) | lead-in "We write the sum …, which runs over the gases B(g) only, as"; sum label B(g), period in the equation | „Wir schreiben [Gl.] für die Summe der stöchiometrischen Koeffizienten allein der gasförmigen Spezies. Sie ist eine reine Zahl" → „Wir summieren die stöchiometrischen Koeffizienten nur über die Gase $\mathrm{B}(\mathrm{g})$ und schreiben [Gl. mit `\sum_{\mathrm{B}(\mathrm{g})}`, Punkt]. Diese Summe ist eine reine Zahl" (`B\ (Gas)` → `B(g)`) |
| ch10_04.tex (Key idea) | "measures the barrier that a reaction must cross" → "gives the activation energy" | „die Barriere misst, die eine Reaktion überwinden muss" → „die Aktivierungsenergie liefert" |
| ch10_04.tex (weighted fit) | "gives $E_\mathrm{a}/R=$ \SI{s104-f-EoRw}" | „ergibt \SI{…}{\kelvin}" → „ergibt $E_\mathrm{a}/R=\SI{…}{\kelvin}$" |
| ch10_04.tex (In practice, last paragraph) | "combine the measurements of many laboratories" → "combine other sets of measurements" | „die die Messungen vieler Labore zusammenfassen" → „in denen andere Messreihen zusammengefasst sind" |
| ch10_04_practice.tex (V10.10) | "$k=CT^n\exp(-D/T)$, with $T$ in kelvins," → "$k=C(T/\mathrm{K})^n\exp(-D/T)$," | „$k=CT^n\exp(-D/T)$, mit $T$ in Kelvin," → „$k=C(T/\mathrm{K})^n\exp(-D/T)$, mit" |
| ch10_04_solutions.tex (V10.10 a) | $\ln(T/\mathrm{K})$; "with $C$ divided by its unit" | „$n\ln T$ (mit $C$ und $T$ jeweils durch ihre Einheit geteilt) … von $\ln T$" → „$n\ln(T/\mathrm{K})$ (mit $C$ durch seine Einheit geteilt) … von $\ln(T/\mathrm{K})$" |
| ch10_04_solutions.tex (V10.10 b) | "combines other, older sets of measurements" | „fasst ältere Messungen vieler Labore zusammen" → „fasst andere, ältere Messreihen zusammen" |
| ch10_04_solutions.tex (V10.10 c) | "With $(T/\mathrm{K})^n=$" | „Mit $T^n=$" → „Mit $(T/\mathrm{K})^n=$" |
| ch13_02.tex (mean energy) | math note rolled into two sentences (values s132-mn-* dropped) | Mathe-Hinweis „Schreiben wir $x=…$ für die Größe einer Stufe …" gestrichen → zwei Sätze am Absatzende: „Mit der Stufengröße $x=h\nu/(k_\mathrm{B}T)$ in Einheiten der thermischen Energie lässt sich Gl. … als … lesen. Für kleines $x$ ist $\mathrm{e}^x-1\approx x$ (Gl. …), und das Verhältnis nähert sich 1, dem klassischen Wert; für großes $x$, wo die 1 neben $\mathrm{e}^x$ vernachlässigbar ist, fällt es wie $x\,\mathrm{e}^{-x}$." |
| ch13_02.tex (after the Rigel paragraph) | new Stefan–Boltzmann paragraph, Eq. `eq-ch13-pho-sb`, σ = 2π⁵k_B⁴/(15h³c²) = s132-sb × 10⁻⁸ W m⁻² K⁻⁴ | new: „Die gesamte Abstrahlung wächst steil mit der Temperatur. Integrieren wir die Planck-Verteilung (Gl. …) über alle Wellenlängen, so erhalten wir eine zu $T^4$ proportionale Gesamtenergiedichte und mit ihr die Leistung, die jede Flächeneinheit … abstrahlt. Diese Leistung folgt dem \term{Stefan-Boltzmann-Gesetz} [Gl. Leistung/Fläche = σT⁴], mit der \term{Stefan-Boltzmann-Konstante} $\sigma=…$, deren Wert … beträgt." |
| ch13_02.tex (In practice, warm bodies) | skin at 33 °C (306 K) radiates 500 W m⁻², walls send nearly as much back, net loss σ[(306 K)⁴ − (Troom)⁴] = 50 W m⁻²; "The estimates are rough … The peak used the core temperature, warmer than the skin" | new: „Das Leuchten führt auch Wärme ab. Haut ist in einem angenehm temperierten Raum im Mittel etwa … °C (… K) warm. Nach Gl. … strahlt sie … ab, doch die Wände mit … K strahlen fast ebenso viel zurück, und der Nettoverlust $\sigma[…]$ beträgt …"; „Die Abschätzung ist … grob. Die Haut ist kühler als das Körperinnere, und sie ist nahezu" → „Die Abschätzungen sind … grob. Für das Maximum haben wir die Temperatur des Körperinneren verwendet, die höher ist als die der Haut, und die Haut ist nahezu" |
| ch13_04.tex (after the Quick example) | new sentence: electrons through s134-em-kV kV have λ = s134-em-pm pm, far below bond distances, short enough for electron microscopes to show single atoms | new: „Nach derselben Kurzformel haben Elektronen, die mit einer Spannung von … kV beschleunigt wurden, die Wellenlänge $\lambda=…$. Sie liegt weit unter den Abständen gebundener Atome und ist kurz genug, dass Elektronenmikroskope einzelne Atome sichtbar machen." |
| ch13_04.tex (In practice box) | "Seeing with electron waves" cut | box „Aus der Praxis: Das Elektronenmikroskop" gestrichen (s134-vis-*, s134-em-ratio, s134-em-rel no longer printed, as in English) |
| ch13_04.tex (two-slit fringes) | math note sin θ ≈ θ folded into the text | Mathe-Hinweis gestrichen; „… bei winzigen Winkeln. Für einen Winkel weit unter einem Radiant gilt im Bogenmaß $\sin\theta\approx\theta$ (Abschnitt …), mit dem relativen Fehler $\theta^2/6$, der nahe den ersten Streifen, bei etwa $10^{…}\ \mathrm{rad}$, nur … beträgt. Ersetzen wir $\sin\theta$ in Gl. … durch $\theta$, so liegen die hellen Streifen bei" (was „Die hellen Streifen liegen dann bei") |
| ch17_02.tex (Quick example) | dr → Δr; "=" → "≈" | `\mathrm{d}r` → `\Delta r` (twice), `=` → `\approx` |
| ch17_02.tex (math note n²) | rewritten, same values | „Wächst eine Größe wie $n^2$, so vervielfacht eine Multiplikation von $n$ mit … Ein solches Gesetz verwendet man am einfachsten als Verhältnis. Der … Radius … ist um den Faktor" → „Wächst eine Größe wie $n^2$, so ändert sie sich mit dem Quadrat des Faktors, mit dem wir $n$ multiplizieren: Das …-Fache von $n$ ergibt das …-Fache der Größe, das …-Fache von $n$ das $10^{…}$-Fache. Der … Radius … ist daher um den Faktor" |
| ch17_03.tex (ring condition) | "at every angle after one full turn" | „nach einem vollen Umlauf zu ihrem eigenen Wert" → „nach einem vollen Umlauf bei jedem Winkel zu ihrem eigenen Wert" |
| ch17_03.tex (after Eq. 17.15) | new normal Zeeman effect paragraph (s173-zee-B, s173-zee-cm), anomalous Zeeman effect named | new paragraph „Das Bahnmoment zeigt sich, wenn sich das Atom in einem homogenen Feld entlang $z$ befindet. … Diese Aufspaltung heißt \term{normaler Zeeman-Effekt}. … der anomale Zeeman-Effekt." |
| ch17_03.tex (spin moment) | "this rule" → "the rule for orbital motion" | „wie diese Regel vorhersagt" → „wie die Regel für die Bahnbewegung vorhersagt" |
| ch17_03.tex (term symbols) | paragraph trimmed; forward reference to Section 18.4 | d- and s-level examples, „auch bei einem einzigen Elektron", $2j+1$, the 3d ²D₅/₂ reading cut → „Der Großbuchstabe gibt $l$ an (S, P, D für $l=0$, 1, 2), der hochgestellte Index ist $2s+1=2$ und der tiefgestellte Index $j$. … Abschnitt~\ref{sec-ch18-terms} überträgt diese Termsymbole auf Atome mit mehreren Elektronen." |
| ch25_01_practice.tex (Ü prc-ch25-bol-solvent) | stem "energy level"; (c) "the two levels" | „von einem tieferen in einen höheren Zustand" → „von einem tieferen in ein höheres Energieniveau"; „(c) Wenn jeder der beiden Zustände ein einzelner Zustand ist" → „(c) Wenn jedes der beiden Niveaus ein einzelner Zustand ist" |
| spec/termbase_de_book.md | new terms | 4 rows: Stefan-Boltzmann-Gesetz, Stefan-Boltzmann-Konstante (after Wiensches Verschiebungsgesetz), normaler Zeeman-Effekt, anomaler Zeeman-Effekt (after Bohrsches Magneton); status „neu v2.1" |

## Language checker (`checks/v21_lang_flags.md`, Opus 5.5, 6 flags: 0 errors, 1 should-fix, 5 suggestions)

- L1 (should-fix) accepted: 17.3 „… genau eine Energie gehört, und jede Linie spaltet sich in drei auf:" → „… genau eine Energie gehört und jede Linie sich in drei aufspaltet:" (the threefold splitting is a consequence, as in the English "so … and").
- L2 rejected: „nur auf, wo" → „wenn": „wo" in the sense „in den Fällen, in denen" is correct; preference.
- L3 rejected: „ändert sich mit dem Quadrat" → „wächst um das Quadrat": „um das Quadrat" reads as an additive increase, which is wrong.
- L4 rejected: „kurz genug, dass" → „so kurz, dass": both correct (Duden „genug, dass"); preference.
- L5 rejected: „Haut ist" → „Die Haut ist": the generic noun without article is correct; preference.
- L6 rejected: „die Wände mit … K" → „die … K warmen Wände": both correct; preference.

## Gates (2026-11-24, job names de21_chNN; evidence in `build/gate/de21_chNN/`, logs `build/de21_chNN_build.txt`, `_gate.txt`)

Pages "before" are the last chapter PDFs of 2026-11-22 (`de_chNN.pdf`, `de_ch25_fix.pdf`), not a v2.0 rebuild.

| Chapter | build | PDF/UA-2 | /Lang | axe (runs, violations) | reflow 320 px | numbers_de | fallbacks | gate | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 20 → 20 |
| 10 | ok | PASS | de-DE | 52, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 37 → 36 |
| 13 | ok (`-Aux ..\..\sandboxes\v21_ch13\book_print.aux`) | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 30 → 30 |
| 17 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 24 → 24 |
| 25 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 29 → 29 |

German pass of the HTML: 0 problems in every chapter. `collisions_de.py`: no hit in a changed passage (the hits in
Chapters 3, 10, 13, 17 are in unchanged text: tables, line lists, solutions). The Chapter 13 build also refreshed the
English aux snapshot from `book/book_print.aux` (complete pass of 2026-11-24 00:29, 2010 labels). New index entries
appear as Stefan-Boltzmann-Gesetz, Stefan-Boltzmann-Konstante (13) and normaler Zeeman-Effekt (17).

## Left for the orchestrator

- `checks/ch13/titles.md` still lists the cut box „Aus der Praxis: Das Elektronenmikroskop" (record, not edited).
- No questions for OS (no `v21_questions.md`); the checker's two "for OS" notes: lock the four new term-base rows
  (now „neu v2.1"); „ein höheres Energieniveau" in 25.1 is correct (the English says "higher", not "upper").

## Second set (number-heavy sentences, 2026-11-24)

Translator (Opus 5.5, claude-opus-5-5), 2026-11-24. Source: `git diff b9dbd2ab 86552bd9 -- book/src book/compute`, reasons
in `work/v21/changelog/numbers.md` and `work/v21/numbers_brief.md` (OS's rule: ask what each number is for; when the
equation is displayed above or cited, report the result). Where the English removed arithmetic, the German removed the
same arithmetic and the same `\val` keys. `frontmatter_version.tex` (2.1): nothing to do, the German build reads the
English file. Only the changed passages were touched.

| file | English change | German old → new |
| --- | --- | --- |
| ch00_01.tex (units check) | RT reported in kJ only; s01-RT-J dropped | „… ${}=\SI{…}{\joule\per\mole}$, wobei sich die Kelvin wegkürzen, also \SI{…}{\kilo\joule\per\mole}." → „… ${}=\SI{…}{\kilo\joule\per\mole}$, wobei sich die Kelvin wegkürzen." |
| ch03_02.tex (Irrtum, bond energies) | the two sums (s32-at-ch4 + s32-mc-2o2, s32-at-co2 + s32-mc-2h2o) dropped, totals kept | „erfordert die Zerlegung von einem Mol CH₄ und zwei Mol O₂ in Atome [Summe] = …, während der Aufbau … [Summe] = … freisetzt" → „kostet es … kJ, ein Mol CH₄ und zwei Mol O₂ in Atome zu zerlegen, während der Aufbau … … kJ freisetzt" |
| ch04_02.tex (N₂ heated) | pressure, joining temperature and the constant-C_p entropy dropped; "heated at constant pressure", "the initial heat capacity, held constant, gives … % too little" | „Für Stickstoff bei … bar, von … auf … erwärmt, ergibt das Polynom …, die bei … K aneinandergefügt sind, den Wert …, während die Wärmekapazität bei … K, konstant gehalten, … ergibt, … % zu wenig." → „Wird Stickstoff bei konstantem Druck von … auf … erwärmt, so ergibt das Polynom … mit den beiden Koeffizientensätzen aus Tabelle … den Wert …. Halten wir dagegen die Wärmekapazität bei der Anfangstemperatur konstant, so erhalten wir … % zu wenig." |
| ch04_02.tex (water) | T_m, T_b → "at the melting point", "at the normal boiling point" | „bei \SI{s42-w-Tm}{K}" → „am Schmelzpunkt"; „bei \SI{s42-w-Tb}{K}" → „am Normalsiedepunkt" |
| ch05_02.tex (ΔU of N₂) | bracket, L bar and the L bar → J conversion dropped; "the last line, with the a of Table 1.x, gives ΔU = … J" | „so beträgt die Klammer …, und ΔU = [Produkt] = … L bar oder … J (weil 1 L bar = … J ist)" → „so ergibt die letzte Zeile mit dem Wert von $a$ aus Tabelle~\ref{tab-ch01-vdw-critical} das Ergebnis ΔU = … J" |
| ch07_02.tex (oxygen solubility) | kelvin values in parentheses dropped (°C only) | „bei … °C (… K), bei … °C (… K) dagegen nur" → „bei … °C, bei … °C dagegen nur" |
| ch08_03.tex (AgCl) | the two sums of formation values and pK_sp dropped | „Aus den Bildungswerten folgt ΔrH° = [Summe] = … und ΔrS° = [Summe] = …; bei … K ist also ΔrG° = …, K_sp = … und pK_sp = …." → „Aus den Bildungswerten folgen ΔrH° = … und ΔrS° = …; bei … K ist also ΔrG° = … und K_sp = …." |
| ch09_02.tex (activity term) | ln γ± product and 2 × RT/F × … dropped; the shift kept | „Mit dem Faktor … aus dem Mathe-Hinweis ist ln γ± = … = …; dieser Term hebt E also um [Produkt] = … mV über …" → „Dieser Term hebt E um … mV über …" |
| ch09_03.tex (oxygen couple) | oxygen and pH terms dropped; "the equation gives E = … V, well below E° = … V; almost all of the drop comes from the pH term" | „Bei … K, wo RT/F = … ist, beträgt der Sauerstoffterm … = …, und bei pH … beträgt der pH-Term … = …, sodass E = … − … − … = … ist." → „Bei pH … und … K ergibt die Gleichung E(O₂/H₂O) = … V, weit unter E° = … V; fast die ganze Absenkung geht auf den pH-Term zurück." |
| ch09_03.tex (iron couple) | log rewriting and Nernst term dropped; drive in kJ per mole | „Wir wählen für die Rechnung einen niedrigen Wert … und mit ln(1/x) = −ln x wird der Nernst-Term zu … also zu … = …. Damit ist E = … − … = …. … das entspricht 2F × … = … kJ mol⁻¹, bezogen auf das gelöste Eisen." → „…; wir wählen einen niedrigen Wert … und die Nernst-Gleichung ergibt E(Fe²⁺/Fe) = … V. … das entspricht … kJ pro Mol gelösten Eisens." |
| ch10_04.tex (fit published) | `\pm\nobreak` | `\pm\SI` → `\pm\nobreak\SI` (same spot) |
| ch10_04.tex (NO + O₃) | E_a/R values and T1 dropped; "One study, which reached T3, found a local activation energy of … below T2 and of … above it" | „Eine Studie fand E_a/R = … zwischen … und … und … zwischen … und …, lokale Aktivierungsenergien von … und …" → „Eine Studie, deren Messungen bis … K reichten, fand unterhalb von … K eine lokale Aktivierungsenergie von … und oberhalb davon eine von …" |
| ch11_03.tex (first Euler step) | keys s113-eu-fx0, -fy0, -x1, -y1 → the -txt keys (no four decimals) | same sentence, the four keys replaced by s113-eu-fx0-txt, -fy0-txt, -x1-txt, -y1-txt (the table keeps the four-decimal keys, as in English) |
| ch12_02.tex (Stokes–Einstein) | interpolated η and the product dropped; factors reported | „Eine in ln η lineare Interpolation … ergibt bei … K den Wert η = …; der vorhergesagte Faktor ist also (…/…) × (…/…) = … × … = …, in guter Übereinstimmung … Fast der gesamte Anstieg …" → „Das Verhältnis der absoluten Temperaturen liefert den Faktor …, das Verhältnis der Viskositäten, linear in ln η aus den tabellierten Werten interpoliert, den Faktor …. Zusammen ergeben sie den vorhergesagten Faktor …, in guter Übereinstimmung mit dem gemessenen Faktor …, und fast der gesamte Anstieg …" |
| ch19_04.tex (HCl dipole) | root and δ × μ_ion product dropped | „die Werte (Δα² + 4β²)^½ = …, δ = … und μ = δμ_ion = … × … D = … D" → „die Werte δ = … und μ = δμ_ion = … D" |
| ch20_04.tex (CCSD(T) slope) | log ratio dropped; times reported, "the ratio gives b = …" | „Für CCSD(T) ist b = ln(…/…)/ln(…/…) = …/… = …." → „Bei CCSD(T) steigt die Rechenzeit zwischen diesen beiden Basissätzen von … s auf … s, und das Verhältnis ergibt b = …." |
| ch24_02.tex (DMF coalescence) | Δν product and k_c product dropped; k_c ≈ one figure | „liegen die beiden Linien um Δν = … × … = … Hz auseinander, und Gl. … ergibt den Wert k_c = … × … = … s⁻¹, oder etwa … s⁻¹ auf die eine signifikante Stelle, die der Verschiebungsunterschied von … ppm hergibt" → „entspricht der Verschiebungsunterschied von … ppm einem Abstand der beiden Linien von … Hz, und Gl. … ergibt k_c ≈ … s⁻¹, gerundet auf die eine signifikante Stelle, die der Verschiebungsunterschied hergibt" |
| ch24_03.tex (EPR at X band) | hν and gμ_B products dropped | „beträgt die Photonenenergie hν = … = …, und für das freie Elektron ist gμ_B = … = …. Nach Gl. … liegt die Resonanz bei" → „liegt die Resonanz des freien Elektrons nach Gl. … bei" |

Counts (script, comments stripped): `\val`, `\SI`, `\ref`/`\eqref`, `\label` and `\term` per changed file match the English,
and each count changed by the same amount in both editions (English b9dbd2ab → HEAD, German HEAD → working copy); the
`\val` keys match as multisets. Three absolute differences predate this set and lie in unchanged passages: ch09_03 `\SI`
(English 115, German 114), ch24_02 `\term` (12, 11), ch24_03 `\term` (19, 16).

### Gates (2026-11-24, job names de21b_chNN; evidence in `build/gate/de21b_chNN/`, logs `build/de21b_chNN_prep.txt`, `_build.txt`, `_gate.txt`)

Steps 1–2 (figures, values, wrappers) ran for all 13 jobs one after the other, then print and HTML with `-Reuse` in two
parallel waves (7 and 6 jobs), so that no job rewrote the shared value files while another read them; then the gates one
after the other. English aux snapshot of 2026-11-24 00:29 (2010 labels; an English build was writing `book_print.aux`).
Pages "before" are the latest earlier German PDF of each chapter (`de21_chNN.pdf` for 3 and 10, otherwise `de_chNN*.pdf`).

| Chapter | build | PDF/UA-2 | /Lang | axe (runs, violations) | reflow 320 px | numbers_de | fallbacks | gate | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 20 → 20 |
| 3 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 20 → 20 |
| 4 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 32 → 32 |
| 5 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 1 | 0 problems | 0 | GATE PASSED | 27 → 27 |
| 7 | ok | PASS | de-DE | 52, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 35 → 35 |
| 8 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 28 → 28 |
| 9 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 22 → 22 |
| 10 | ok | PASS | de-DE | 52, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 36 → 36 |
| 11 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 1 | 0 problems | 0 | GATE PASSED | 26 → 26 |
| 12 | ok | PASS | de-DE | 40, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 17 → 17 |
| 19 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 30 → 30 |
| 20 | ok | PASS | de-DE | 48, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 30 → 30 |
| 24 | ok | PASS | de-DE | 44, 0 | FAIL 0, OVERHANG 0 | 0 problems | 0 | GATE PASSED | 21 → 21 |

German pass of the HTML: 0 problems in every chapter. The two overhangs (5.1, 11.1) are aligned equations 1–2 px wider
than their paragraph, inside the viewport, in sections this set did not touch. The one overfull box (Chapter 8, 4 pt,
ch08_04.tex) is the same as in the earlier `de_ch08.pdf`. `collisions_de.py`: no hit in a changed passage (the hits are in
tables, displayed equations and unchanged text; the Chapter 24 hit, „1,3 ppm, 166 Hz", is also in `de_ch24_fix.pdf`).
