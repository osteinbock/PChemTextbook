# Kapitel 10: Hinweise für OS (Übersetzer, Claude Opus 5.5, 2026-11-22)

Übersetzt: 10.1, 10.2, 10.3, 10.5 mit Übungen und Lösungen (aus `book/src`, Commit 976908b). 10.4 und die
Eröffnung aus dem Piloten bleiben im Wortlaut; eine mechanische Änderung an 10.4 steht unter Punkt 1.

## Für OS (9 Punkte)

1. **10.4 an die englische Quelle angeglichen (nur Gleichungsumgebungen).** Der Pilot stammt aus Commit
   da30ab0; danach hat das Englische in 10.4 zehn abgesetzte Gleichungen von `align`/`align*` auf
   `eqchain`/`eqchain*` mit `\eqbreak` umgestellt (Commit 4d943eb, Regel in formatting.md vom 2026-11-22).
   Ich habe in `translations/de/src/ch10_04.tex` genau diese zehn Umgebungen ebenso umgestellt (32 Zeilen,
   kein Wort geändert; die Zeilenenden CRLF der Datei bleiben). Grund: Die übrigen Abschnitte folgen dem
   heutigen Englisch mit `eqchain`; sonst bräche 10.4 als einziger Abschnitt bei 320 px anders um. Die
   Drei-Parameter-Gleichung bleibt `align*`, wie im Englischen.
2. **Beispiel-Aufgabenstellungen ohne „Sie“.** Englische Imperative in Beispielen („Use …“, „Derive …“)
   stehen als „Gesucht sind …“, wie im Piloten (Beispiel 10.4); „Sie“ nur in „Jetzt Sie“, Übungen und
   Vertiefungsaufgaben.
3. **k_obs → k_eff** (D21) erstmals in 10.1: „…, und $k_\mathrm{eff}$ ist die effektive
   Geschwindigkeitskonstante, die das Experiment beobachtet“. Das Wort „effektive“ erklärt den Index; es
   steht im Englischen nicht wörtlich da.
4. **Index „init“** in V10 (chl-ch10-mec-ssa), $[\mathrm{A}]_\mathrm{init}$: nicht in stil_de.md §4a.
   Behalten, wie i und f (D16); „init“ liest sich auch deutsch als „initial“. Bitte bestätigen oder
   $[\mathrm{A}]_\mathrm{anf}$ wählen.
5. **Blutalkohol in mg/dL** (10.2, Kasten „Aus der Praxis“, Übungen): Deutsche Leser kennen den
   Blutalkohol in Promille. Ich habe die englische Einheit gelassen (die Zahlen kommen aus dem Skript und
   dürfen sich nicht ändern) und nichts ergänzt.
6. **„apparent activation energy“ → „scheinbare Aktivierungsenergie“** (V10, chl-ch10-mec-ea). Die Termbank
   verbietet „scheinbar“ für die *lokale* Aktivierungsenergie; hier meint das Englische aber die
   zusammengesetzte (scheinbare) Aktivierungsenergie einer Konstante $k_2K_\mathrm{c}^{1/2}$, für die
   „scheinbar“ das übliche deutsche Wort ist.
7. **Englische Begriffe einmal genannt** nach Termbank I: *rate of reaction*, *rate constant* (10.1),
   *rate-determining step*, *Euler method* (10.3), *pre-equilibrium*, *steady-state approximation*,
   *falloff* (10.5). In 10.5 sind es damit drei, eins mehr als stil_de.md §3b („ein oder zwei je
   Abschnitt“) vorsieht; alle drei stehen in der Termbank. Dazu einmal „(auch Zeitgesetze)“ bei den
   integrierten Geschwindigkeitsgesetzen (10.2) und „(konsekutive Reaktionen)“ (10.3), beide nach Termbank.
8. **Tabelle 10.1, Spalte „Run“ → „Nr.“** statt „Versuch“: Mit „Versuch“ war die Tabelle im Druck
   15,6 pt zu breit (Probelauf `de_ch10` der Build-Agenten, 14:32). Überschrift und Text sagen „Versuch 3“.
9. **Titel 10.3 „Umkehrbare Reaktionen und Folgereaktionen“**: „Gleichgewichtsreaktionen“ vermieden, weil
   das Wort im Deutschen oft die Thermodynamik meint; „umkehrbar“ wie im Piloten („umkehrbarer Schritt“).
   Alle Titel stehen in `titles.md`.

## Tools

- Stand 2026-11-22 abends: `strings/README.md` endet mit `STATUS: READY`; `strings/ch10_01.py`, `ch10_02.py`,
  `ch10_03.py`, `ch10_05.py` sind gefüllt, `run_de.py --look` läuft ohne Fehler (drei Alternativtexte knapp
  über 150 Zeichen, Warnung), alle Vorschauen angesehen; in 10.5 steht „Niederdruck-/grenzwert“ in zwei
  Zeilen, sonst stieß das Etikett an die Achsenbeschriftung.
- `build_de.ps1 -Chapters 10`: keine Fehler, keine Overfull-Box, veraPDF PDF/UA-2 PASS, 0 englische Fallbacks,
  German pass 0 Probleme.
- Gate: eine Reflow-Überschreitung (V-Lösung 10.3, Formel mit $k_\mathrm{rück}$, 349 px) durch Teilen an
  Operatorzeichen behoben.
- `collisions_de.py`: zwei Kandidaten, beide unecht (Bruch in einer abgesetzten Gleichung; Achsenbeschriftung
  neben Teilstrich), gleich im Englischen.
- Kapitelmakros waren nicht nötig (`macros/common.tex` reicht).
