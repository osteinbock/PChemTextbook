# Fixes, Kapitel 1 (Übersetzer, 2026-11-22)

Grundlage: `checks/ch01/lang_flags.md` (58 Flaggen: 1 error, 17 should-fix, 40 suggestions) und die vorläufigen
Entscheidungen in `checks/os_items_full.md`, Punkte 1–5 und 7.

## Angewendet

- **Alle 18 error- und should-fix-Flaggen** (L1–L18), im vorgeschlagenen Wortlaut.
- **Alle 40 Vorschläge** (L19–L58), im vorgeschlagenen Wortlaut. Bei L55 steht jetzt an beiden Stellen
  „um den Faktor … zu groß“.

## Abgelehnt

Keine.

## Vorläufige Entscheidungen (os_items_full.md)

- **Punkt 1, Gasflasche / Stahlflasche.** „Gasflasche“ bleibt für gas cylinder. Wo der Stahl genannt ist, steht
  „Stahlflasche“: Beispiel 1.3 („Methan in einer Stahlflasche“, im Text „die Flasche“) und die Einleitung von 1.4.
  „Stahlzylinder“ kommt nicht mehr vor. Für Fahrzeuge (1.3) bleibt „Tank“.
- **Punkt 2, excluded volume.** Der Begriff heißt jetzt „ausgeschlossenes Volumen“, bei der Einführung in 1.3 einmal
  mit „(Kovolumen; engl. *excluded volume*)“. In 1.4 steht er an drei Stellen (Text zweimal, Lösung Ü1.18 einmal).
  „Eigenvolumen“ kommt nicht mehr vor; in 1.2 heißt es „ihr eigenes Volumen“ (L6).
- **Punkte 3–5:** Die Erklärung des Index c bei T_c bleibt, ebenso die Glosse *kinetic model* und der Hinweis auf
  Charles.
- **Punkt 7, Listen von Dezimalzahlen mit Semikolon.** Geändert an sechs Stellen: V1.6, Lösung V1.6 (drei Werte),
  V1.8 b, Lösung V1.8 a, b und c. In der Lösung V1.9 b und in Beispiel 1.3 standen zwei Zahlen nur durch ein
  Satzkomma getrennt; dort ist jetzt ein Wort eingefügt („also“, „eine Masse von“). Ganzzahlige Listen
  (Geschwindigkeiten in 1.2) behalten das Komma.

## Begleitdateien

- `terms_new.md`: Graham's law → „Grahamsches Gesetz (der Effusion)“ (L32); excluded volume → ausgeschlossenes
  Volumen (Kovolumen); steel cylinder → Stahlflasche.
- `titles.md`: Beispiel 1.3 heißt „Methan in einer Stahlflasche“.

## Abbildungen (strings/ch01_01.py … ch01_04.py)

- Aus den Skeletten gefüllt, `run_de.py --look` ohne Fehler für alle vier Abschnitte (ch01_04 mit
  `--trust-english-out`, infra_B_report.md §4). Zwei Alternativtexte gekürzt (155 und 154 Zeichen auf unter 150).
- Alle acht Vorschauen in `build/look/` angesehen: keine Beschriftung berührt eine Kurve, Achse oder andere Beschriftung.
- `common.py` übersetzt „Compression factor, $Z$“ mit „Kompressionsfaktor, $Z$“; die Termbank sperrt „Realgasfaktor“.
  Die Module ch01_03 und ch01_04 überschreiben das. Vorschlag: den Eintrag in `common.py` ändern (nicht selbst geändert).
- Listen von Dezimalzahlen in den ausführlichen Beschreibungen mit Semikolon (Punkt 7).
