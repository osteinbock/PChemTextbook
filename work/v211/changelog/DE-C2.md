# DE-C2 changelog: English 2.1.1 carried into German Chapters 14–27 (2026-11-25)

Agent DE-C2 (Claude Opus 5.5, `claude-opus-5-5`). Brief: `work/v211/carry_over.md`. Paths under `translations/de/`;
line numbers are those of the German files after this set (base HEAD fe3e5b1a, with DE-C's caption pass). Item IDs as
in `work/v211/changelog/T2.md` (Chapters 14–16 rows), `T3.md` and `F.md` (Chapter 15 and 17 rows). Details (English
change, old → new): `translations/de/checks/v211_changes.md`, section "Chapters 14–27 (DE-C2)".

| File:line | Old → new (short) | Item |
| --- | --- | --- |
| src/ch14_01.tex:102 | eine Größe, die auf eine Funktion wirkt, statt sie zu multiplizieren → die auf eine Funktion wirkt und wieder eine Funktion liefert | S10 |
| src/ch14_04.tex:12 | eine Geschwindigkeitsunschärfe von nur → eine kleinstmögliche Geschwindigkeitsunschärfe von nur | S11 |
| src/ch14_04_practice.tex:16–17 | no change: the German („in einer … nm breiten Pore eines porösen Feststoffs“) already ties the width to the pore | N09 |
| src/ch15_03.tex:290 | ψ₁ on one line, 4 → 3 lines (English layout) | Eq. p. 298 |
| src/ch15_03_solutions.tex:4–6 | die Gauß-Funktion aus Gl. …, eine zeitlich unveränderliche Wahrscheinlichkeitsdichte, die sich … verteilt → die gaußförmige Wellenfunktion aus Gl. …, deren Wahrscheinlichkeitsdichte $\lvert\psi_0\rvert^2$ sich zeitlich nicht ändert und sich … verteilt | N04 |
| src/ch16_01.tex:311 | no change: the German already has two sentences („… keine kinetische Energie. Sein scharfes $L_z=0$ …“) | 16.1 split |
| src/ch17_01.tex:108 | V_eff on one line, radial equation 4 → 3 lines (English layout) | EQ (Eq. 17.2) |
| src/ch17_01.tex:336–337 | Teilen durch $hc$ macht aus der Frequenz die Wellenzahl $\tilde\nu=1/\lambda$ → Teilen wir die Energiedifferenz durch $hc$, so erhalten wir die Wellenzahl $\tilde\nu=\nu/c=1/\lambda$ | S12 |
| src/ch17_02.tex:491–497 | text at Fig. 17.6: four orbitals, „keines … hat einen Radialknoten“ → six orbitals; only 3p_z has a radial node, its surface cut open; the angular nodes of 4f_xyz are the planes xy, yz, xz (eight lobes of alternating sign) | 17.6 (item 2) |
| src/ch17_02.tex:518–529 | caption of Fig. 17.6 for six panels, by stil_de §7: second sentence on the radial node of 3p_z, six orbitals, the cut quarter, axis reaches with $a_0$ on each value (new keys s172-f4-ax-3p, s172-f4-ax-4f) | 17.6 (item 1) |
| strings/ch17_02.py:18 | new FIG „3p$_z$, cut open“ → „3p$_z$, geöffnet“ (fits beside the z axis; „aufgeschnitten“ crossed it) | 17.6 (item 1) |
| strings/ch17_02.py:42–43 | new CSV „3p z, inner lobe“, „3p z, outer lobe“ → „3p z, innere Keule“, „3p z, äußere Keule“ | 17.6 (item 1) |
| strings/ch17_02.py:99–115 | s172-f4-alt and s172-f4-long rewritten for six panels (11 numbers) | 17.6 (item 1) |
| — | Fig. 15.5 (arrows only) and the 4f panel title and CSV cell (no English words) follow from the English script | 15.5, 17.6 |
| src/ch18_01_practice.tex:17 | Die Energie der Testfunktion → Die mit der Testfunktion … berechnete Energie | N10 |
| src/ch18_02.tex:31–32 | helium Hamiltonian 3 → 2 lines, plain parentheses (English layout) | EQ (Eq. 18.6) |
| src/ch18_02.tex:284, 288 | Fig. 18.2 caption: die Orbitalladung → den Parameter der effektiven Ladung; bei der Orbitalladung \val{s182-Z} → bei $Z_\mathrm{eff}=\val{s182-Z}$ | N16 |
| src/ch18_02_practice.tex:22 | hält die Kernladung bei 1 fest → legt die effektive Ladung des Modells auf 1 fest | S13 |
| strings/ch18_02.py:17–19, 38, 53, 63 | annotation „erste Ordnung\n(Orbitalladung #0)“ → „erste Ordnung\n($Z_\mathrm{eff}=#0$)“; axis, CSV heading, alt text and long description: Orbitalladung → Parameter der effektiven Ladung | N16 |
| src/ch18_04.tex:375–376 | daher enden die verwendeten Linien dort → daher verbinden die verwendeten Linien es mit einem angeregten Niveau | S14 |
| src/ch19_04.tex:82–83 | Die Ladung an jedem Atom ist dann ein gewichteter Mittelwert: das Produkt … → Der Beitrag des Elektrons zu der Ladung, die jedem Atom zugeordnet wird, ist dann das Produkt … | N03 |
| src/ch19_04.tex:215–217 | Table 19.4 note: weil sein negatives Ion N⁻ nicht stabil ist; das Atom hat also keine Elektronenaffinität … → weil N⁻ kein gebundenes Anion ist; die Tabelle nennt nur Atome, die stabile Anionen bilden | N07 |
| src/ch19_04.tex:251 | Δ for HF 4 → 3 lines (English layout) | EQ (p. 370) |
| strings/ch20_03.py:46–48 | s203-fig1-long: senkt die Energie der Anfangsschätzung, des Orbitals … → senkt die Gesamtenergie des Heliums um … unter den Wert, den das Anfangsorbital ergibt, das Orbital … | N17 |
| src/ch22_02.tex:83 | (die Hauptträgheitsachsen, deren Lage durch eine Symmetrieachse festgelegt wird) → (die Hauptträgheitsachsen) | S16 |
| src/ch22_02.tex:297–300 | one sentence → three: the shared factor and the difference; expanding the square; the result and the line positions | DP (p. 420) |
| src/ch23_03.tex:179 | In jedem Laser → Im üblichen linearen Resonator | S17 |
| src/ch24_02.tex:233 | misconception: Äquivalente Kerne, die zudem mit jedem anderen Kern gleich koppeln → mit denen jeder Kern außerhalb der Gruppe gleich koppelt | S18 |
| src/ch24_02.tex:251–252 | definition: jeder von ihnen mit jedem anderen Kern des Moleküls → jeder Kern außerhalb der Gruppe mit allen Kernen der Gruppe | S18 |
| src/ch24_02.tex:285–286 | Example 24.2: deren benachbarter Kohlenstoff keine Protonen trägt. Beide Kandidaten enthalten diese beiden Gruppen → ohne aufgelöste Kopplung mit anderen Protonen. Beide Kandidaten enthalten eine solche Gruppe und eine Ethylgruppe | S19 |
| src/ch24_02.tex:295 | zeigt auch keine Kopplung → zeigt keine Kopplung | S19 (flag C2) |
| src/ch24_02_solutions.tex:59–60 | P24.10: Magnetisch äquivalente Kerne müssten mit jedem anderen Kern gleich koppeln → Für magnetische Äquivalenz müsste jeder Kern außerhalb des Paares mit beiden gleich koppeln | S18 |
| src/ch25_01.tex:184 | ln W chain 5 → 4 lines, plain parentheses (English layout) | EQ (p. 468) |
| src/ch25_01.tex:189–192 | der ersten beiden Zeilen … die dritte … die vierte … die fünfte → der ersten Zeile … die zweite … die dritte … die vierte | EQ (p. 468) |
| src/ch25_01.tex:240–241 | ist … dort am größten, wo → kann … ein Maximum nur dort haben, wo | S20 |
| src/ch25_02.tex:216–219 | Your turn: Grundzustands X, der …, während der a-Zustand …; elektronischen Zustände → Grundniveaus X, das …, während das a-Niveau …; elektronischen Niveaus („im a-Zustand“ stays, as in English) | LV (flag C1) |
| src/ch25_02.tex:235–238 | sein Grundzustand kein einzelner Zustand. Sein Grundzustand X …; er … Er → sein Grundniveau …. Das Niveau X …; es … Es | LV |
| src/ch25_02.tex:241, 243 | Der nächste Zustand, a …; Er liegt → Das nächste Niveau, a …; Es liegt | LV |
| src/ch25_02.tex:249 | der a-Zustand hat keinen nennenswerten Anteil → das a-Niveau | LV (flag C1) |
| src/ch25_03.tex:419–421 | q_para on one line, 5 → 4 lines; q_ortho keeps its break, because with „ungerade“ the joined line widened the HTML page at 320 px (316 px in a 298 px column; gate FAIL in de_c2_b) | EQ (p. 478) |
| strings/ch26_01.py:48 | s261-fig1-alt: Das Maximum am Mittelwert → Das Maximum nahe dem Mittelwert | N11 |
| src/ch26_02.tex:257–261 | Eq. 26.11 align → eqchain, \biggl[ … \biggr] (English layout) | EQ (Eq. 26.11) |
| src/ch27_01.tex:268–270 | Eq. 27.4 7 → 5 lines (English layout) | EQ (Eq. 27.4) |
| src/ch27_01.tex:336–340 | teilt … $K^\ddagger$ …; der Faktor, um den $K^\ddagger$ unter ihr liegt, gleich $A/A_\mathrm{Stoß}$ → teilt das Verhältnis der Zustandssummen in $K^\ddagger$ …; dieses Verhältnis mal $k_\mathrm{B}T/h$ ist $A$, der Boltzmann-Faktor bleibt getrennt; $A/A_\mathrm{Stoß}$ erfasst diesen Verlust und ist $P$ | S21 |
| src/ch27_02.tex:74–77 | Δ‡S° align* → eqchain* (English layout) | EQ (p. 507) |
