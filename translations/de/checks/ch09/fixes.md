# Korrekturen nach lang_flags.md, Kapitel 9

Übersetzer Kapitel 9 (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-22.

## Übernommen

- Fehler L1 und alle Soll-Korrekturen L2–L22 wie vorgeschlagen. L3: alle Komposita „Sauerstoff-, Wasserstoff-, Eisen-,
  Zink-, Zinn-, Silber-, Iod-, Metallpaar“ → „…-Redoxpaar“ (27 Stellen), „Eisen(III)-Eisen(II)-Paar“ → „Redoxpaar
  Eisen(III)/Eisen(II)“, „Eisen(II)-Paars“ → „Redoxpaars Eisen(II)/Eisen“; bloßes „Paar“ direkt nach „Redoxpaar“ bleibt
  (Vorgabe des Koordinators).
- Vorschläge L23–L31, L33–L41, L43 wie vorgeschlagen; L44 erster Teil („Disproportionierung von Kupfer(I)“, titles.md
  angepasst).
- OS-Punkte (vorläufig, Koordinator): „pH-Elektrode“ statt „pH-Sonde“ (9.2, 4 Stellen; „Sonde“ allein → „Elektrode“),
  „Einstabmesskette“ einmal (9.2: „Eine pH-Elektrode, genauer eine Einstabmesskette, vereint …“), 9.1 „im Inneren der
  meisten pH-Messketten“; Indizes links/rechts ohne Erklärung (deutsche Wörter); „\val{s93-e7-n} solchen Zellen“ bleibt.

## Geändert übernommen oder abgelehnt

- L32 (Ü9.7 Lösung): geändert. „das \num{…}-Fache“ hätte `\val{s91-e6-ratio}` ein zweites Mal gesetzt (die
  Zahlenprüfung verlangt jeden Schlüssel so oft wie im Englischen). Jetzt: „entspricht $…$ ${}=\num{…}$ Einheiten von
  $RT/F$“, passend zur Frage „in Einheiten von $RT/F$“.
- L42: geändert ohne „rasch“ („bewegt sich … hin“); „rasch“ steht nicht im Englischen.
- L44 zweiter Teil abgelehnt: „Aluminiumgewinnung“ bleibt; der Kasten behandelt die ganze Energiebilanz der Hütte,
  nicht nur das Verfahren.
- Foto der Brennstoffzelle: „auf Englisch beschriftet“ bleibt, weil das Foto englischen Text zeigt (Vorgabe: nur
  streichen, wenn das Foto keinen englischen Text zeigt).

## Weiter

- Figurenmodule `strings/ch09_01.py` bis `ch09_03.py` gefüllt; `run_de.py` läuft für alle drei durch, Vorschauen
  (`build/look/de_ch09_*.png`) ohne Überlappungen. `TIKZ_KEEP = ["in"]` in ch09_01 („Zink in ZnSO₄(aq)“).
- `\SI`-Zahl in 9.3 und Ü9.24 um je eins kleiner als im Englischen, wegen L13 („12-V-Batterie“ als `\val{…}-V-…`).
