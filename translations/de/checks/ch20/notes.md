# Notizen für OS, Kapitel 20

Übersetzer Kapitel 20 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Stellen, an denen ich unsicher war; jeweils
meine Wahl und ein Satz Begründung.

1. **E_corr → E_korr** (20.4, Gl. 20.x und Tabelle 20.4, Lösungen) nach stil_de.md §4a. Eine eigene Erklärung „korr von
   …“ habe ich nicht eingefügt: Der Index ist jetzt deutsch, und die Definition stellt „die Korrelationsenergie
   $E_\mathrm{korr}$“ unmittelbar nebeneinander. Falls §4a (Liste „corr (Kap. 20)“) dennoch einen Klammerzusatz will,
   gehört er an diese Stelle.
2. **E_xc bleibt** (20.4) mit einmaligem „(xc von engl. *exchange–correlation*)“ nach §4a (beibehaltener englischer Index
   wird erklärt). E_xc steht nicht in der §4a-Tabelle; Vorschlag: dort ergänzen. x_c (Zentrum einer Gauß-Funktion,
   20.3) habe ich ohne Erklärung gelassen (c liest sich auch als Zentrum).
3. **„4n+2 rule (Hückel's rule)“** → „\term{Hückel-Regel}, die $4n+2$-Regel“; danach „Hückel-Regel“, wie die Termbank es
   sperrt; in der Kernaussage „Hückel-Regel ($4n+2$)“, weil sie vor der Definition steht.
4. **„mean field“ und „average field“** heißen beide „mittleres Feld“ (Termbank); das Englische wechselt zwischen beiden
   Wörtern ohne Bedeutungsunterschied.
5. **Bedienelemente in 20.4** deutsch, wie sie ein Studierender mit deutschem System sieht: Editor unter Windows
   „Dateityp“ → „Alle Dateien“, TextEdit „Format“ → „In reinen Text umwandeln“. `cd Documents` bleibt (so heißt der
   Ordner im Dateisystem auch unter deutschem Windows und macOS). Die Antworten des Installationsprogramms (yes, no, y)
   bleiben englisch, weil Miniforge englisch fragt.
6. **verbatim-Blöcke:** Die beiden Psi4-Eingaben bleiben Zeichen für Zeichen englisch (ch20_04.py prüft die zweite). Im
   NumPy-Programm von 20.2 habe ich die beiden Kommentare übersetzt (`# C-Atome`, `# Bindungen`); der Code ist unverändert.
7. **Namen der Basissätze:** Die Auflösungen „Slater-type orbital from three Gaussians“ und „polarized valence double,
   triple, and quadruple zeta“ bleiben englisch in Anführungszeichen, weil die Kürzel nur englisch aufgehen; die
   deutsche Bedeutung steht für STO-3G daneben.
8. **Englisch einmal genannt** (§3b, `english_gloss_candidates.md`): *HOMO–LUMO gap* (20.2), *basis set* und
   *polarization functions* (20.3), *level of theory* und *scale factor* (20.4). Dazu zwei Auflösungen englischer
   Kürzel, die keine Glossen im Sinn von §3b sind: CCSD (*coupled cluster with singles and doubles*) und xc (Punkt 2).
   „SCF“ habe ich nicht aufgelöst.
9. **Abbildung 20.1 (Niveauschema):** Die Beschriftung „lone pair, out of plane“ heißt „freies Paar, senkrecht“, weil
   „senkrecht zur Ebene“ die Abbildung breiter als eine Spalte machte (das Skript prüft die Breite); die Bildunterschrift
   und die ausführliche Beschreibung sagen es vollständig. In Abbildung 20.6 stehen die Legendentexte in 6,5 pt statt
   7 pt, damit „3 Gauß-Funktionen“ in Teil (a) passt.
10. **„Cusp“** (20.3): „Spitze (Cusp)“; in der deutschen Quantenchemie ist „Cusp“ (Kato-Cusp) üblich, „Spitze“ allein
    wäre für Studierende verständlicher. Frozen-Core-Näherung und Single-Point-Energie bleiben als in deutschen
    Programmen übliche Lehnwörter (terms_new.md).
