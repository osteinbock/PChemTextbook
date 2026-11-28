# Hinweise für OS, Kapitel 9

Übersetzer Kapitel 9 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **Indizes links/rechts.** stil_de.md §4a nennt „y_left, y_right (Trapezregel, Kap. 5, 9)“ → y_links, y_rechts. In
   Kapitel 9 sind es $E^\circ_\mathrm{right}$, $E^\circ_\mathrm{left}$ (Gl. 9.3) und $a_\mathrm{left}$,
   $a_\mathrm{right}$ (Konzentrationselement, Gl. 9.8); ich habe sie nach derselben Zeile zu „rechts“, „links“ gemacht.
   Membranindizes nach §4a: $[\mathrm{J}]_\mathrm{innen}$, $[\mathrm{J}]_\text{außen}$, auch bei $\mu_\mathrm{J}$ und
   $a_\mathrm{J}$ (Makro `\dechneunaussen` in `macros/ch09.tex`, wegen des ß als Text gesetzt).
2. **Index mem erklärt.** Erste Verwendung im Buch ist 9.3 (in Kapitel 0–8 kommt er nicht vor): „das Membranpotential
   $E_\mathrm{mem}$ (mem von engl. *membrane*)“. A_DH (Kap. 7) und w_nvol (deutsch) brauchen keine Erklärung.
3. **Englisch einmal genannt (§3b)**, wie `english_gloss_candidates.md` vorsieht: Zellspannung (9.1, *cell potential*;
   „EMK“ nennt das Englische selbst), Standardwasserstoffelektrode (9.2, „(Normalwasserstoffelektrode; engl. *standard
   hydrogen electrode*, SHE)“; das Kürzel SHE steht dort, weil es der Grund für den Kandidaten ist),
   Konzentrationselement (9.3, *concentration cell*).
4. **„voltaic cell“.** Das Englische sagt „galvanic cell, also called a voltaic cell“; „Voltasche Zelle“ ist im
   Deutschen kaum üblich. Ich schreibe „galvanische Zelle, auch galvanisches Element genannt“ und erfülle damit zugleich
   die Termbank (einmal: „galvanisches Element“).
5. **Zellspannung und Standardpotential.** $E$ und $E^\circ$ einer Zelle oder Reaktion heißen „Zellspannung“,
   „Standardzellspannung“, $E^\circ$ eines Redoxpaars „Standardpotential“, wie die Termbank trennt. Wo das Englische
   „the standard potential of the cell“ oder „of the reaction“ sagt (9.2, 9.3, Ü zu 9.2), steht deshalb
   „Standardzellspannung“; „potential“ allein bei Elektroden bleibt „Potential“.
6. **pH probe → „pH-Sonde“.** Labore sagen „pH-Elektrode“ oder für die Kombination „Einstabmesskette“; „pH-Elektrode“
   wäre in 9.1 („die Elektrode im Inneren der meisten pH-Elektroden“) doppeldeutig, „Einstabmesskette“ für Studierende
   ein Fachjargon, den das Englische nicht hat.
7. **Titel als Fragen.** Zwei Beispieltitel sind im Englischen Fragen bzw. Sätze („How much work can a gram of zinc
   deliver?“, „Why copper(I) is unstable in water“); nach §5a als Nominalgruppen: „Arbeit aus einem Gramm Zink“, „Die
   Instabilität von Kupfer(I) in Wasser“.
8. **Fotos mit englischer Beschriftung.** In den Langbeschreibungen der beiden Fotos (Brennstoffzelle, Stahl) stehen
   die Beschriftungen im Bild wörtlich in Anführungszeichen; beim Brennstoffzellenfoto habe ich „im Bild weiß und auf
   Englisch beschriftet“ ergänzt (das Englische sagt nur „labeled in white“), damit ein Screenreader-Nutzer die
   englischen Zitate einordnen kann. Die Bildunterschrift erklärt PGM-free als „ohne Metalle der Platingruppe
   hergestellt (PGM-free)“.
9. **„dead cell“ → „leere“ Zelle**, wie man im Deutschen von Batterien spricht; „tote“ klänge übersetzt.
10. **Membrankapazität.** „specific capacitance“ (V9.x Membran) heißt „flächenbezogene Kapazität“; „Kapazität“ allein
    ist in 9.3 schon die Batteriekapazität (Termbank: nicht mit der Kondensatorkapazität verwechseln).
