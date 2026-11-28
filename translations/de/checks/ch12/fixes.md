# Fixes, Kapitel 12 (Antwort auf lang_flags.md)

Übersetzer Kapitel 12, 2026-11-22.

## Übernommen

- Fehler und Pflichtkorrekturen: L1–L15, alle wie vorgeschlagen. L14 mit der vorläufigen Wahl des Orchestrators
  (os_items_full.md, Punkt 11): „Form mit Haftbedingung / mit Gleitbedingung".
- Vorschläge: L16–L40, alle übernommen. L34 („Irrfahrer") nach Punkt 12 umformuliert: „unabhängig diffundierender
  Moleküle". L40 an allen genannten Stellen („nach oben / nach unten gekrümmt"); die Definition im Mathe-Hinweis („wie
  sich die Kurve biegt, ihre Krümmung") bleibt, weil sie das Wort erst einführt.
- Punkte für OS 2, 4, 5 nach dem Rat des Prüfers: $x_\mathrm{rms}$ bleibt „quadratisch gemittelte Verschiebung";
  „Stoffmengenstromdichte" bleibt; „Geschwindigkeit der Zusammentreffen" bleibt.
- Buchweite Regel (Dezimalzahlen in Aufzählungen mit Semikolon): Bildunterschrift Abb. 12.3
  („\SI{0,01}{s} (durchgezogen); 0,1 s (gestrichelt) und 1 s"); in Ü12 (Wärmetransportzelle) „bei 298 K, nämlich …",
  damit Temperatur und Leitfähigkeit nicht als Liste gelesen werden.

## Abgelehnt

Keine.

## Folgeänderungen

- terms_new.md: „double-pane window" → „Zweischeiben-Isolierglas, Scheibenzwischenraum"; „stick, slip" → „mit
  Haftbedingung, mit Gleitbedingung"; Zeile „walker" gestrichen.

## Abbildungen (nach STATUS: READY)

- `strings/ch12_01.py`, `strings/ch12_02.py` gefüllt; `run_de.py --look` bestanden (zwei Alternativtexte mit 153
  Zeichen, Warnung, unter der Grenze). Vorschauen angesehen: keine Beschriftung berührt eine Kurve.
- „cleft height" als „Spaltbreite"; Prozent in Beschreibungen ausgeschrieben (der Runner lehnt % in Werten ab);
  drei Viskositätswerte in s121-fig2-long mit Semikolon getrennt (buchweite Regel).
