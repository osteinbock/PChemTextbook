# Hinweise für OS, Kapitel 4

Übersetzer Kapitel 4 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **Wortindizes, die §4a nicht nennt.** Nach dem Grundsatz „buchinterne Abkürzungen englischer Wörter werden deutsch“:
   ΔS_coffee, ΔS_room → ΔS_Kaffee, ΔS_Raum (Beispiel 4.1); ΔS_kitchen, ΔS_freezer → ΔS_Küche (Makro
   `\dechvierKueche` in `macros/ch04.tex`, wegen des Umlauts), ΔS_Gefrierschrank (Lösungen 4.1); W_even → W_gleich
   (Bildunterschrift 4.1; die Achsenbeschriftung im Zeichenkettenmodul muss dasselbe sagen); T_ice, T_sea → T_Eis,
   T_Meer (Lösungen 4.3); T_sur → T_Umg (Clausius-Ungleichung, folgt ΔS_Umg). Der Index L in N_L bleibt (links).
2. **Wasser groß W.** Für Wasser (C_w, T_w, ΔS_w in den Lösungen 4.2) steht C_W, T_W, ΔS_W wie in §4a (C_W), damit
   es nicht mit T_w (warm) verwechselt wird.
3. **Englisch einmal genannt (§3b):** Arbeitsmedium (engl. *working substance*) in 4.3, obwohl dort kein `\term`
   steht (die Kandidatenliste setzt es in 4.03; in Kapitel 2 ohne Zusatz verwendet); Leistungszahl (engl.
   *coefficient of performance*, COP) in 4.3; Nullpunktsentropie (Restentropie; engl. *residual entropy*) in 4.4.
   Dazu nach Termbank einmal „(Nernstsches Wärmetheorem)“ beim dritten Hauptsatz. In den Formeln bleibt COP.
4. **„Glaskolben“ für flask** im ganzen Kapitel (auch für *bulb* in Ü4.3), weil in 4.3 der Kolben im Zylinder
   vorkommt (Regel des Koordinators, wie Kapitel 2).
5. **Carnot-Titelseite (Abb. in 4.3).** Alternativtext und ausführliche Beschreibung zitieren die englische
   Buchseite (Thurston 1897) wörtlich auf Englisch, weil das Bild diesen Text zeigt; die Beschreibung selbst ist
   deutsch. In der Bildunterschrift ist Carnots französisches Zitat beibehalten, die englische Erklärung von
   „meteors“ auf „météores“ bezogen.
6. **„Third-law entropy“** ist nach Termbank umschrieben: „oft auch nach dem dritten Hauptsatz benannt“ und „Entropie
   nach dem dritten Hauptsatz“.
7. **Wortwert `s42-tr-n`** („six“) erscheint im Satz „die sechs Flüssigkeiten von Diethylether bis Toluol“; im
   Zeichenkettenmodul `strings/ch04_02.py` muss er „sechs“ heißen (Modul steht noch aus).
8. **Wärmepumpen-Feldtest (4.3, bleibt nach §3b).** Die gemessene Größe heißt in Deutschland „Jahresarbeitszahl“
   (JAZ); ich habe den Namen nicht ergänzt, weil das Englische keinen Begriff nennt. Vorschlag: einmal in Klammern,
   falls OS es wünscht.
9. **Titel frei formuliert:** 4.4 „Entropy at absolute zero and above“ → „Der dritte Hauptsatz und absolute
   Entropien“; „Why no engine can do better“ → „Die obere Grenze für jede Maschine“; Kapitel „Entropy and the arrow of
   change“ → „Entropie und die Richtung spontaner Vorgänge“ (Alternative: „Entropie und der zweite Hauptsatz“).
10. **Hot/cold im Text:** Mit den Indizes w, k steht im Fließtext 4.1 „ein warmer Körper bei T_w, ein kalter bei
    T_k“; bei den Reservoiren nach Termbank „heißes, kaltes Reservoir“. Beides zusammen liest sich ohne Erklärung.
