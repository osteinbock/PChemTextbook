# Fehler im englischen Original, Kapitel 6

Übersetzer Kapitel 6, 2026-11-22. Grundlage: book/src, Commit 976908b.

Keine Fehler gefunden, die eine Änderung des englischen Textes verlangen.

Zwei Beobachtungen ohne Handlungsbedarf:

- `book/figures/src/ch06_04_capillary.tex` verwendet „water“ und „mercury“ zugleich als Farbnamen
  (`\definecolor{water}`) und als Knotentext. Das Skelettwerkzeug meldete deshalb je zwei Vorkommen; die
  deutsche Ersetzung ist in `strings/ch06_04.py` auf den Knoten verengt. Kein Fehler im Englischen, aber eine
  Falle für andere Übersetzungen dieser Abbildung.
- `ch06_01.tex` und `ch06_03.tex` nennen die steile Linie „melting line“, die gemessene Kurve „melting curve“. Im
  Deutschen ist beides „Schmelzkurve“; die Unterscheidung trägt „gemessene“.
