# Kapitel 8: Punkte für OS

Übersetzer Kapitel 8 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Je Punkt: meine Wahl und ein Satz Begründung.

1. **Acid "ionization" → „Dissoziation“** („zur Hälfte dissoziiert“, „Dissoziationsstufe“), nicht „Ionisierung“, die im
   Deutschen für das Abtrennen von Elektronen steht. Für „acidity constant“ (zweiter englischer Name) steht
   „Säuredissoziationskonstante“, die deutsche Nebenform.
2. **Indizes der Säure-Base-Konstanten (D19).** a und sp werden einmal erklärt („Der Index a steht für engl. *acid*“,
   „sp von engl. *solubility product*“), w und b nicht, weil sie im Deutschen gleich lesbar sind (Wasser, Base). Die
   Schulformen K_S, K_W, K_L sind einmal genannt; dazu, über D19 hinaus, K_B bei der Basenkonstante, damit die Reihe
   vollständig ist. Streichen, wenn D19 eng gemeint ist.
3. **„ICE table“** (8.4): „die allgemeine Form der Tabelle mit Anfangs-, Änderungs- und Gleichgewichtswerten aus der
   allgemeinen Chemie (engl. *ICE table*)“; der Name ist an deutschen Schulen nicht üblich, die Sache schon. Freiere
   Wiedergabe; die Termbank-Zeile „Umsatztabelle“ bleibt der Begriff.
4. **„feed“ → „Einsatzgemisch“** (das Gasgemisch, das in den Reaktor geht), „1:3-feed“ → „Einsatzgemisch 1:3“. Die
   Termbank hat keine Zeile; „Feed“ ist Verfahrenstechnik-Jargon, „Zulauf“ klingt nach Flüssigkeit.
5. **„converter“ → „Reaktor“, „ammonia converter“ → „Ammoniakreaktor“.** „Konverter“ denkt man im Deutschen eher an
   Stahlwerk oder Abgaskatalysator.
6. **„bicarbonate“ → „Hydrogencarbonat“** auch im klinischen Kasten (Titel „Der Hydrogencarbonatpuffer des Blutes“);
   die Medizin sagt oft „Bicarbonat“. Chemische Nomenklatur gewählt.
7. **„apparent“ (K′, pK′) → „scheinbar“**; die Biochemie sagt auch „apparent“. „Scheinbare Gleichgewichtskonstante“
   ist durchsichtig.
8. **Zwei ähnliche Titel:** „Gekoppelte Reaktionen“ (8.3, coupled reactions) und „Gekoppelte Gleichgewichte“ (8.4,
   simultaneous equilibria, Termbank, schwacher Beleg). Es sind verschiedene Begriffe; falls OS sie trennen will,
   wäre „Simultane Gleichgewichte“ für 8.4 möglich.
9. **Wortwerte in 8.4:** s84-q-side1..3 („above“, „below“) und s84-q-nreal („two“) erscheinen englisch, bis
   `strings/ch08_04.py` sie übersetzt. Die deutschen Sätze sind für „über“, „unter“, „zwei“ gebaut („liegt damit
   \val{s84-q-side1} $K$“, „noch immer \val{s84-q-side3} $K$“).
10. **b_acid → b_Säure** als Makro `\dechachtbsaeure` in `macros/ch08.tex` (stil_de.md §4a); erste Verwendung im Buch
    ist V8.x in 8.4, deshalb keine Erklärung nötig.
