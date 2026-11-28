# Fehler im englischen Quelltext, Kapitel 4

Übersetzer Kapitel 4, 2026-11-22. Grundlage: book/src, Commit 976908b.

Keine sachlichen Fehler gefunden (Vorzeichen, Zahlenbezüge und Querverweise geprüft beim Übersetzen).

Kleinigkeiten, die nur der Herausgeber entscheidet:

- `ch04_04_solutions.tex` (V zur Kalkbrennung, Ende): `\SI{\val{s44-p2-Tx-C}}{\celsius}`; sonst schreibt das Buch
  `\degreeCelsius`. Übernommen wie im Englischen.
- `ch04_03.tex`, Clausius-Summe für das Kraftwerk: `\SI{\val{s43-cl-t1}}{…}\SI{\val{s43-cl-t2}}{…}` ohne Operator;
  das Minuszeichen kommt aus dem negativen Wert `s43-cl-t2`. Gedruckt richtig, im Quelltext leicht zu übersehen.
  Übernommen wie im Englischen (ebenso `(\val{s43-e6-t1}\val{s43-e6-t2})` in den Lösungen 4.3).
