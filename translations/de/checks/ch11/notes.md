# Hinweise für OS, Kapitel 11

Übersetzer Kapitel 11, Claude Opus 5.5 (`claude-opus-5-5`), hohe Stufe, 2026-11-22. Je Punkt: meine Wahl und ein Satz
Begründung.

1. **activated complex / transition state.** Das Englische führt „activated complex" als Begriff ein und nennt
   „transition state" die gleichwertige Alternative. Nach der Termbank ist der deutsche Begriff
   „Übergangszustand", mit „(aktivierter Komplex, eine ältere Bezeichnung)" einmal in 11.1; damit heißen
   Konfiguration und Theorie („Theorie des Übergangszustands") im Deutschen gleich, was im Text nirgends stört.
2. **encounter = Zusammentreffen.** Als `\term` lautet die Definition „Eine solche Begegnung in einer Flüssigkeit,
   die aus vielen Stößen besteht, heißt Zusammentreffen"; „encounter ceiling/limit" wird „Obergrenze der
   Zusammentreffen" (Beispiel 11.2, V11), weil die Termbank für „encounter-limited" keinen neuen Begriff will.
3. **Indizes.** A_coll → A_Stoß (Makro `\dechelfAstoss`), k_non → k_unkat (`\dechelfkunkat`), Δ‡G_non → Δ‡G_unkat,
   [Br⁻]_crit → [Br⁻]_krit, v_f/v_r → v_hin/v_rück, k_fructose → k_Fructose, „1 year" → „1 Jahr" (alles §4a). Der
   Auftrag nannte coll unter den zu erklärenden Indizes, §4a übersetzt ihn aber, also gibt es nichts zu erklären.
4. **Erklärte Indizes.** cat einmal bei Δ‡G_cat in 11.2 („der Index cat steht für katalysiert, von engl.
   *catalyzed*"), ads/des einmal bei k_ads („stehen für Adsorption und Desorption", ohne „engl.", weil die Wörter
   gleich sind). Neu, nicht in §4a: app in K_M,app („app von engl. *apparent*"), weil er ein englisches Wort
   abkürzt; bitte in die Liste von §4a aufnehmen oder streichen.
5. **katalytische Proficiency.** Die Termbank verlangt eine Erklärung beim ersten Mal; ich schreibe „(von engl.
   *proficiency*, Leistungsfähigkeit)". Das ist in 11.2 der dritte englische Hinweis nach Bedeckungsgrad und
   Wechselzahl (Richtwert: zwei je Abschnitt); Alternative wäre ein deutsches „katalytische Leistungsfähigkeit".
6. **FKN-Mechanismus.** Die Termbank sagt „einmal ausschreiben", das Englische tut es nie; ich habe „(nach Field,
   Kőrös und Noyes)" ergänzt, die einzige inhaltliche Ergänzung des Kapitels.
7. **Zahlenlisten mit Semikolon.** Wo das Englische Dezimalzahlen mit Kommas reiht (Wertepaare in Ü11 zu Sul2,
   Listen von Kehrwerten und Termen in den Lösungen), stehen Semikolons: „(2,5; 41,3)", „0,40; 0,20; 0,10 und
   0,05". Sonst wären Dezimal- und Listenkomma nicht zu unterscheiden; vorgeschlagen als Regel für stil_de.md §1.
8. **Titel.** Die beiden Fragetitel der Beispiele sind Nominalgruppen geworden; die Bildtitel „A clock that runs
   downhill" und „Cycles that remember/A cycle that forgets" wurden sachlich („Schwingungen fern vom
   Gleichgewicht", „Das Lotka-Volterra-Modell", „Der Brüsselator und sein Grenzzyklus"), weil wörtliche
   Fassungen im Deutschen verspielt klingen.
9. **Höhenlinienkarte.** „contour map" und „contour line" heißen „Höhenlinienkarte" und „Höhenlinie", weil der
   Text selbst mit der Wanderkarte vergleicht; die Bildtexte in `strings/ch11_01.py` sollten dieselben Wörter
   verwenden.

## Tools

- `build_de.ps1 -Chapters 11` (2026-11-22, 19 min): Druck besteht PDF/UA-2, HTML-Durchgang „0 problems“. Zwei
  überlange Zeilen des ersten Laufs selbst behoben (Tabelle 11.2: Spaltenköpfe „Änderung von X/Y“ durch
  $\mathrm{d}[\mathrm{X}]/\mathrm{d}t$ ersetzt; V11.3 a: Bruch in zwei Inline-Formeln geteilt). 10 englische
  Rückfälle bleiben: 7 Abbildungen und die Bildtexte der drei Abschnitte, weil `strings/README.md` noch nicht
  `STATUS: READY` meldet; die Module `strings/ch11_01.py` bis `ch11_03.py` sind nicht angelegt.
- `tools/numbers_de.py` meldete in `ch11_03.tex` die Spaltenbreiten `p{0.38\textwidth}` und `p{0.3\textwidth}`
  der FKN-Tabelle als Dezimalpunkte (Fehlalarm: Längenangaben im Tabellenkopf). Umgangen mit `p{.38\textwidth}`
  (dieselbe Länge); besser wäre, Argumente von `tabular` im Werkzeug auszunehmen.
- `strings/README.md` §Regeln verweist auf `spec/termbase_de.md`; gemeint ist wohl `spec/termbase_de_book.md`.
