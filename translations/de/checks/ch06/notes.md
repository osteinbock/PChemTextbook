# Hinweise für OS, Kapitel 6

Übersetzer Kapitel 6 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **Gasflasche, Stahlflasche.** Nach der Anweisung des Koordinators (2026-11-22) steht „steel cylinder“ als
   „Stahlflasche“ (6.1, CO₂ bei Raumtemperatur) und „cylinder“ sonst als „Gasflasche“ bzw. „Flasche“ (Beispiel 6.1,
   Ventil). Termbank G sperrt noch „Stahlzylinder“; die Zeile sollte entsprechend geändert werden.
2. **„Leans backward / forward“** (Schmelzkurve) heißt „nach links / nach rechts geneigt“, jeweils mit dem Zusatz
   „also zu tieferer / höherer Temperatur hin“, wie im Englischen. Die Temperatur liegt in allen Diagrammen auf der
   waagerechten Achse; „nach hinten geneigt“ wäre eine Lehnübersetzung.
3. **Young-Laplace-Gleichung.** Das Englische sagt „Laplace equation“; die Termbank sperrt „Young-Laplace-Gleichung“,
   und so steht es überall, auch in Lösungen. „Laplace-Druck“ mit „(Kapillardruck)“ einmal.
4. **r_krit und ΔG_krit.** stil_de.md §4a nennt r_crit → r_krit; ich habe ΔG_crit (Barrierenhöhe, 6.4) ebenso als
   ΔG_krit geschrieben. Vorschlag: §4a-Zeile um ΔG_crit ergänzen. Der kritische Radius heißt nach Termbank
   „kritischer Keimradius“, auch beim Tropfen; im Satz „Das Wort ‚critical‘ hat nichts mit dem kritischen Punkt zu
   tun“ steht entsprechend „Das Wort „kritisch“ …“.
5. **Normalschmelzpunkt** für „normal melting point“ (analog zu Normalsiedepunkt, Termbank B); nicht in der Termbank.
6. **Kein neuer englischer Index zu erklären.** Alle beibehaltenen Indizes (trs, fus, vap, sub, c, s in A_s, ex, i,
   f, m, id) sind in Kapitel 0–3 eingeführt; das Kapitel nennt die Größen nur deutsch (Umwandlungsentropie usw.).
   Drei §3b-Glossen wie in `english_gloss_candidates.md`: Modifikationen (Polymorphe; engl. *polymorphs*),
   Phasengrenzlinie (Koexistenzlinie; engl. *phase boundary*), beide 6.1, Keimbildung (Nukleation; engl.
   *nucleation*), 6.4. Einmal genannte Alternativen nach Termbank: Phasenumwandlung, Kapillardruck,
   Kapillaraszension, Randwinkel.
7. **Druckeinkochtopf** für „pressure canner“ (6.3). Den amerikanischen Einkochtopf mit Manometer gibt es in
   Deutschland kaum; psi und °F bleiben, wie im Englischen, weil die Aufgabe auf amerikanische Anleitungen Bezug
   nimmt. Alternative: „Druck-Einkochtopf“ oder „Dampfdrucktopf“.
8. **„Bumping“ → Siedeverzug, „boiling chip“ → Siedestein** (6.4). Siedeverzug meint im deutschen Labor sowohl das
   Überhitzen als auch das stoßartige Aufsieden; der englische Satz „which chemists call bumping“ ist so wiedergegeben.
9. **Abbildungen 6.2: „Wasser“ statt „Flüssigkeit“** als Linienbeschriftung (alle drei Abbildungen zeigen Wasser:
   Eis, Wasser, Dampf); „Flüssigkeit“ war zu lang und kreuzte in `ch06_02_three` die Kurve. In 6.1 ist „Flüssig-/keit“
   getrennt, weil das Wort im Kohlenstoffdiagramm an den Rand stieß. `common.py` übersetzt „Compression factor“ mit
   „Kompressionsfaktor“; die Termbank sperrt „Realgasfaktor“ (betrifft Kapitel 1, nicht 6).
10. **Freiere Stellen.** „Skater“ → „Person“ (Irrtumskasten 6.3 und `chl-ch06-bnd-edge`), um das generische Maskulinum zu
    vermeiden; „food chemist“ (V6.1) → „in der Lebensmittelchemie“; „Kaffee ohne Coffein“ (IUPAC-nahe Schreibung,
    wie Caesium; Duden: auch Koffein); „guides“ (gepunktete Linien) → „Hilfslinien“.
