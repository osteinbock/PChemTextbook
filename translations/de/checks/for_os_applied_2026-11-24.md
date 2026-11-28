# OS's verdicts on the "for OS" fluency items and the legend colon, applied (2026-11-24)

- Role: editor (`agents/editor.md`), brief `translations/de/agents/for_os_fix_brief.md`
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Basis: OS on `checks/fluency_for_os.md`: "everything looks good (I accept proposed changes)"; OS2 confirmed after
  the DWDS check of "gestrichelte".
- Method: each flag's **Now** was replaced by its **Proposed** exactly as written (a Python script that required a
  unique match and kept the passage's line endings); ch02 OS1 and OS2 with the Edit tool. Legend edits as exact
  fragment replacements, each fragment unique in its file. No `\val`, `\SI`, label, `\ref` or `\term` changed.
  Nothing committed.

## 1. For-OS items with a proposal

| Item | File | Old → new | Build |
| --- | --- | --- | --- |
| ch02 OS1 | ch02_01_solutions.tex:45 | "das seine Temperatur konstant hält" → "das die Temperatur des Gases konstant hält" | de_os_ch02: GATE PASSED |
| ch02 OS2 | ch02_04.tex:257–258 | "Durchgezogene Kurve, Adiabate …; gestrichelte Kurve, Isotherme" → "Durchgezogene Kurve: Adiabate …; gestrichelte Kurve: Isotherme" | de_os_ch02: GATE PASSED |
| ch04 F79 | ch04_03.tex:440 | "Beide Grenzen wachsen unbegrenzt" → "Beide Obergrenzen werden beliebig groß" | de_os_ch04: GATE PASSED |
| ch12 F31 | ch12_01_practice.tex:30–31 | "(b) bei … bar, beide Male bei … K, wie in einer Hochdruckzelle." → "(b) bei … bar wie in einer Hochdruckzelle, beide Male bei … K." | de_os_ch12: GATE PASSED |
| ch12 F83 | ch12_02.tex:465–466 | "Die entgegengesetzten Ladungen ziehen sich … an, und die beiden Ionen bewegen sich schneller" → "Erstens ziehen sich die entgegengesetzten Ladungen … an. Zweitens bewegen sich die beiden Ionen schneller" | de_os_ch12: GATE PASSED |
| ch13 F85 | ch13_02.tex:521 | "in der Größe, die es braucht" → "in der Größe, in die es gehört" | de_os_ch13: GATE PASSED |
| ch13 F106 | ch13_03.tex:60–61 | "braucht man demnach nur die Stoffe, deren" → "muss man demnach nur die Stoffe finden, deren" | de_os_ch13: GATE PASSED |
| ch13 F132 | ch13_03.tex:439–441 | "…, die die Überlegung aus Abschnitt … vorhersagt, …, und das Modell versieht …" → "…, die nach der Überlegung aus Abschnitt … zu erwarten ist, …. Das Modell versieht …" | de_os_ch13: GATE PASSED |
| ch15 F61 | ch15_02.tex:179–181 | "…, jede mit einer Konstante multipliziert, wieder eine Lösung mit dieser Energie." → "… wieder eine Lösung mit dieser Energie, wobei jede Lösung vorher mit einer Konstante multipliziert sein darf." | de_os_ch15: GATE PASSED |
| ch15 F96 | ch15_02_solutions.tex:18–20 | "ist ein arithmetischer Zufall des Seitenverhältnisses, eine zufällige Entartung, und" → "folgt allein aus der Arithmetik des Seitenverhältnisses; sie ist eine zufällige Entartung, und" | de_os_ch15: GATE PASSED |
| ch17 F55 | ch17_01_practice.tex:37–38 | "hat einen Kern der Ladung $2e$, das Alphateilchen, für das $\mu/m_\mathrm{e}=…$ ist." → "hat als Kern das Alphateilchen mit der Ladung $2e$; für dieses Ion ist $\mu/m_\mathrm{e}=…$." | de_os_ch17: GATE PASSED |
| ch17 F128 | ch17_03.tex:250–251 | "Ihr Betrag ist klein …, aber sie ist die Ursache der Dubletts." → "Die Spin-Bahn-Energie ist klein …, aber die Kopplung ist die Ursache der Dubletts." | de_os_ch17: GATE PASSED |
| ch26 F3 | ch26_01.tex:13–14 | "ein reales Gas ist dagegen" → "ein wirkliches Gas ist dagegen" | de_os_ch26: GATE PASSED |
| ch26 F67 | ch26_02.tex:388–390 | "Fehlerbalken, die für Eis angegebene Unsicherheit …; Gestrichelte Linien, die Abzählungen" → "Fehlerbalken, angegebene Unsicherheit für Eis …; Gestrichelte Linien, Abzählungen" (then the colon of §2) | de_os_ch26: GATE PASSED |
| ch27 F19 | ch27_01.tex:196–197 | "reagieren, und ein Komplex, … senkt ihn unter 1. … durch die Barriere hindurchsickert" → "reagieren. Ein Komplex, … senkt ihn unter 1. … durch die Barriere tunnelt" | de_os_ch27: GATE PASSED |
| ch27 F79 | ch27_02.tex:410–411 | "dass die Reaktanten unter ihren eigenen Zuständen im thermischen Gleichgewicht bleiben" → "dass die Besetzung der Zustände der Reaktanten im thermischen Gleichgewicht bleibt" | de_os_ch27: GATE PASSED |
| ch27 F92 | ch27_02_solutions.tex:35 | same change as F79 ("bleiben; nur" → "bleibt; nur") | de_os_ch27: GATE PASSED |
| ch19 F29 | ch19_01.tex:280 | "…, und er hat in der klassischen Physik kein Gegenstück." → "…; dieser Teil der Bindung hat in der klassischen Physik kein Gegenstück." | de_os_ch19: GATE PASSED |
| ch19 F30 | ch19_01.tex:282–284 | "Ein Atom, dessen Elektronen schon alle gepaart sind, wie Helium, hat keines anzubieten, und in diesem Bild" → "Ein Atom wie Helium, dessen Elektronen schon alle gepaart sind, hat kein ungepaartes Elektron anzubieten; in diesem Bild" (the proposal, not the alternative) | de_os_ch19: GATE PASSED |
| ch21 F9 | ch21_01.tex:39 | "scheint leer" → "scheint nichts zu bewirken" | de_os_ch21: GATE PASSED |
| ch21 F52 | ch21_01.tex:355–358 | "…, es dabei aber in der Ebene … lassen, während die $\mathrm{CH_2}$-Gruppe an jenem Ende … verdreht ist und dort kein Wasserstoffatom hat." → "… und es dabei in der Ebene … lassen. Die $\mathrm{CH_2}$-Gruppe an jenem Ende ist aber um eine Vierteldrehung verdreht und hat in dieser Ebene kein Wasserstoffatom." | de_os_ch21: GATE PASSED |
| ch21 F63 | ch21_01_solutions.tex:106–107 | "verknüpfen sich als Umdrehungen:" → "setzen sich wie Bruchteile einer Umdrehung zusammen:" (the proposal) | de_os_ch21: GATE PASSED |
| ch21 F87 | ch21_02.tex:439–440 | "…, mit dem Kurzbeispiel für $C_3$ und der Ebene, die die $x$-Achse enthält, für $\sigma_\mathrm{v}$." → "…. Nehmen Sie für $C_3$ das Kurzbeispiel und für $\sigma_\mathrm{v}$ die Ebene durch die $x$-Achse." | de_os_ch21: GATE PASSED |
| ch21 F89 | ch21_02_practice.tex:18–19 | "an der Ebene, die die $x$-Achse enthält, die unten" → "an der Ebene durch die $x$-Achse die unten" | de_os_ch21: GATE PASSED |
| ch21 F91 | ch21_02_practice.tex:56–59 | "die $x$ und $y$ verknüpfen … Schreiben Sie die drei Matrizen auf, für die Ebene, die die $x$-Achse enthält, und für die Ebenen bei … und …, und bestimmen" → "die $x$ mit $y$ verknüpfen … Schreiben Sie die drei Matrizen für die Ebene durch die $x$-Achse und für die Ebenen bei … und … auf, und bestimmen" | de_os_ch21: GATE PASSED |
| ch21 F95 | ch21_02_solutions.tex:140 | "Die Ebene, die die $x$-Achse enthält, liefert" → "Die Ebene durch die $x$-Achse liefert" | de_os_ch21: GATE PASSED |
| ch22 F83 | ch22_03.tex:20–21 | "der Steifigkeit der Bindung, die Abschnitt … in eine Kraftkonstante umgerechnet hat." → "der Steifigkeit der Bindung; Abschnitt … hat diese Steifigkeit in eine Kraftkonstante umgerechnet." | de_os_ch22: GATE PASSED |
| ch23 F120 | ch23_03_practice.tex:17–18 | "Licht bei … nm, ein für diese Aufgabe gewählter Wert." → "Licht bei … nm; die Pulsenergie ist für diese Aufgabe gewählt." | de_os_ch23: GATE PASSED |
| ch25 F69 | ch25_02.tex:226 | "liegen meist Elektronenvolt über" → "liegen meist einige Elektronenvolt über" | de_os_ch25: GATE PASSED |

Chapters 19–25 were edited only after all seven `checks/chNN/fluency_fixes.md` (19–25) reported GATE PASSED
(14:04). Chapters 20 and 24 have no for-OS item.

Left as they are (brief): ch06 6.4 and ch26 F39 (no proposal / present reading kept); ch14 F38 and ch26 F66
(already fixed by the orchestrator). Items in `fluency_for_os.md` that only report connectives or English 2.1 notes
carry no proposal and need no change.

## 2. Legend convention (style or marker name, colon, what it shows)

Only legend entries of the form "<Linien- oder Symbolart>, <was sie zeigt>" in `\caption{…}` were changed. Where a
legend list followed an introductory colon ("bei 1 bar: offene Kreise, Messwerte"), the colon before the list became
a period and the legend starts a new sentence, so that no sentence carries two colons (as in ch27_02.tex:344, which
already had the form "… gegen 1000 K/T. Durchgezogene Linie: die Grenze …").

| File (caption at line) | Entries changed |
| --- | --- |
| ch01_04.tex (110–111) | "Tabelle …: gepunktet, …; durchgezogen, …; gestrichelt, …" → "Tabelle …. Gepunktet: …; durchgezogen: …; gestrichelt: …" |
| ch02_04.tex (257–258) | OS2 (above) |
| ch04_02.tex (387–390) | Kreise:, Quadrate:, Dreiecke:, Rauten: |
| ch04_03.tex (156–157) | Durchgezogene Kurve:, gestrichelte Kurve:, strichpunktierte Kurven: |
| ch05_02.tex (459–461) | "bei … bar: offene Kreise, Messwerte …; gestrichelte Linie, die …" → "bei … bar. Offene Kreise: Messwerte …; gestrichelte Linie: die …" |
| ch06_03.tex (300–301) | Kreise:, gestrichelte Linie: |
| ch06_04.tex (357–358) | Gestrichelt:, strichpunktiert:, durchgezogen:, gepunktet: |
| ch07_04.tex (65) | "Flüssigkeiten: durchgezogen, Flüssigkeitskurve; gestrichelt, Dampfkurve." → "Flüssigkeiten. Durchgezogen: Flüssigkeitskurve; gestrichelt: Dampfkurve." |
| ch07_04.tex (233–234) | "atm: Kreise und durchgezogene Linie, die Flüssigkeit; Quadrate und gestrichelte Linie, der Dampf" → "atm. Kreise und durchgezogene Linie: die Flüssigkeit; Quadrate und gestrichelte Linie: der Dampf" |
| ch07_04.tex (381–382) | same form: "atm. Kreise und durchgezogene Linie: es bildet sich festes Benzol; Quadrate und gestrichelte Linie: es bildet sich festes Cyclohexan." |
| ch08_02.tex (387–388) | Kreise:, gestrichelte Linie: |
| ch08_04.tex (269–271) | "Abbildung …: durchgezogen, …; gestrichelt, …; strichpunktiert, …" → "Abbildung …. Durchgezogen: …; gestrichelt: …; strichpunktiert: …" |
| ch10_01.tex (378–380) | Kreise und durchgezogene Linie:, Quadrate und gestrichelte Linie: |
| ch10_04.tex (119–120) | Kreise und Quadrate:, durchgezogene Linie: |
| ch10_04.tex (434–439) | Durchgezogene Kurve:, gestrichelte Linie:, offenes Quadrat: |
| ch26_02.tex (386–390) | Balken:, Fehlerbalken:, Gestrichelte Linien: |
| ch26_03.tex (341–342) | durchgezogene Linie:, offene Kreise: |
| ch26_03.tex (430–432) | "(logarithmische Skala): gestrichelt, …; strichpunktiert, …; gepunktet, …; durchgezogen, …" → "(logarithmische Skala). Gestrichelt: …; strichpunktiert: …; gepunktet: …; durchgezogen: …" |
| ch19_02.tex (300–301) | "Wasserstoffs: durchgezogen, bindend; gestrichelt, antibindend; gepunktet, null." → "Wasserstoffs. Durchgezogen: bindend; gestrichelt: antibindend; gepunktet: null." |
| ch19_04.tex (317–320) | Schmale durchgezogene Balken:, breite gestrichelte Balken: |
| ch22_03.tex (414–415) | "gegen $v+\frac{1}{2}$: Punkte, berechnet …; gestrichelte Linie, Ausgleichsgerade …" → "gegen $v+\frac{1}{2}$. Punkte: berechnet …; gestrichelte Linie: Ausgleichsgerade …" ("schattiert die Fläche darunter, die …" has no comma and stays) |

In all, 21 captions with 54 legend entries, OS2's two included (in ch26_02, F67 first, then the colon).

Not changed, because they are not of this form: parenthetical style lists after the thing shown ("Stickstoff
(durchgezogen, Kreise)", "NaCl (Kreise, bis …)", "(gestrichelte Linie, durch den gefüllten Punkt)"); the reversed
form "(a) Ethanol, durchgezogene Linie" (ch07_01); prose with an apposition ("das schattierte Band, eine pH-Einheit
beiderseits des p$K_\mathrm{a}$-Werts, ist der Pufferbereich", ch08_03; "die gepunktete Kurve, $4\pi r^2$ mal …,
zeigt", ch17_02); "Fehlerbalken eine Standardabweichung" (ch11_02, no comma); "Geraden, berechnet aus den
Stern-Volmer-Konstanten …" (ch23_02, a caption sentence, not a legend list); and ch13_04.tex:392–393 ("Durchgezogen,
beide Spalte offen: die … Ereignisse"), where the entry already ends in a colon before the description and a second
colon would follow.

Strings (`translations/de/strings/*.py`): every alt text and long description with a style or marker word was read;
all are prose sentences with appositions ("Eine gestrichelte Kurve, die Debye-Extrapolation, steigt …"), none copies
the legend form, so no strings file was changed and `run_de.py` was not needed. (The figure label in ch05_04.py,
"gestrichelt, offene Symbole:\nallein aus $B$", already uses a colon.)

## 3. Rule files

- `spec/termbase_de_book.md`, row *catalytic proficiency*: "katalytische Proficiency" → "katalytische
  Leistungsfähigkeit" (the text's form in 11.2), with "OS, 2026-11-24"; status "gesperrt (OS, 2026-11-24)".
- `spec/stil_de.md` §7: one new item stating the colon convention for legends in captions (OS, 2026-11-24).

## 4. Builds and gates (job names de_os_chNN, one at a time)

`.\build_de.ps1 -Chapters N -Job de_os_chNN`, then `.\gate_de.ps1 -Chapters N -Job de_os_chNN`, one chapter
at a time (Chapters 19–25 after their fluency gates). Every build ran without a LaTeX error, so nothing needed
fixing; no PermissionError occurred.

| Chapter | Build (min) | German pass | Gate |
| --- | --- | --- | --- |
| 1 | 5.5 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 2 | 8.7 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 4 | 14.2 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 5 | 6.3 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 6 | 5.4 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 7 | 6.1 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 8 | 6.0 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 10 | 7.2 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 12 | 3.9 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 13 | 5.6 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 15 | 5.0 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 17 | 6.0 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 26 | 5.2 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 27 | 3.8 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 19 | 5.5 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 21 | 4.0 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0 (reflow OVERHANG 1, as in the fluency lead's gate de_flu_ch21), numbers_de 0 problems, English fallbacks 0 |
| 22 | 6.1 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 23 | 4.5 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
| 25 | 5.3 | 0 problems | GATE PASSED: veraPDF PDF/UA-2 PASS, /Lang de-DE, axe 0 violations, reflow FAIL 0, numbers_de 0 problems, English fallbacks 0 |
