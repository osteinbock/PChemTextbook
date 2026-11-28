# German string-value audit: chapters 00–09

## Coverage

Audited the current user-visible German values in all **39** chapter string modules `translations/de/strings/ch00_*.py` through `ch09_*.py` (**2,610 lines**) and the relevant shared mappings in `translations/de/strings/common.py` (**285 lines**). English lookup keys, comments, identifiers, empty dictionaries, extraction scaffolding, and compiled `__pycache__` files were excluded. No high-confidence defect was found in the shared values in `common.py`.

## High-confidence current defects

1. **`translations/de/strings/ch00_01.py:61`**
   - Current: `Energien pro Mol, logarithmische Achse: RT bei Raumtemperatur liegt unter Wasserstoffbrücke, sichtbaren Photonen, kovalenten Bindungen und Verbrennung.`
   - Replace with: `Energien pro Mol, logarithmische Achse: RT bei Raumtemperatur liegt unter den Energien einer Wasserstoffbrücke, sichtbarer Photonen, kovalenter Bindungen und einer Verbrennung.`
   - Reason: The current coordination mixes a bare singular with dative plurals and omits the relation actually being compared. The English value says that RT lies below the listed **energies**, not below the objects as such.

2. **`translations/de/strings/ch00_02.py:73`**
   - Current: `... dass jede Halbwertszeit dieselbe waagerechte Strecke und denselben senkrechten Abfall ausmacht, einen Faktor ein halb.`
   - Replace with: `... dass jede Halbwertszeit dieselbe waagerechte Strecke umfasst und die Konzentration dabei jeweils um den Faktor ein halb abnimmt.`
   - Reason: `einen Faktor ein halb` is left unattached and is not a grammatical German expression of the multiplicative decrease.

3. **`translations/de/strings/ch01_02.py:23–24`**
   - Current: `Erwärmen von #0 auf #1 K erhöht den Anteil schneller als #2 m/s von #3 auf #4.`
   - Replace with: `Erwärmen von #0 auf #1 K erhöht den Anteil der Moleküle mit Geschwindigkeiten über #2 m/s von #3 auf #4.`
   - Reason: `den Anteil schneller als ...` lacks the noun or relative clause to which the comparison belongs; as written, `schneller` can incorrectly modify `erhöht`.

4. **`translations/de/strings/ch02_01.py:17–18`**
   - Current: `Schema eines Systems in seiner Grenze: Wärme und Arbeit, die hineingehen, zählen positiv, solche, die es verlassen, negativ.`
   - Replace with: `Schema eines Systems innerhalb seiner Systemgrenze: Wärme und Arbeit, die hineingehen, zählen positiv, solche, die es verlassen, negativ.`
   - Reason: A system is not idiomatically `in seiner Grenze`; the intended spatial relation is `innerhalb seiner Systemgrenze`.

5. **`translations/de/strings/ch05_03.py:41–42`**
   - Current: `Die Kurve des idealen Gases steigt um Kilojoule pro Mol, flüssiges Wasser bleibt nahe null.`
   - Replace with: `Die Kurve des idealen Gases steigt um mehrere Kilojoule pro Mol, flüssiges Wasser bleibt nahe null.`
   - Reason: `um Kilojoule` requires a quantity word in German. The English plural “by kilojoules per mole” means several kilojoules, not an unspecified bare unit.

6. **`translations/de/strings/ch06_04.py:39–40`**
   - Current: `Ihre Summe, die durchgezogene Kurve, steigt bis zu einem Maximum vom #8-Fachen der thermischen Energie ...`
   - Replace with: `Ihre Summe, die durchgezogene Kurve, steigt bis zu einem Maximum in Höhe des #8-Fachen der thermischen Energie ...`
   - Reason: `ein Maximum vom ...-Fachen` is not idiomatic for the numerical height of a maximum.

7. **`translations/de/strings/ch07_04.py:94`**
   - Current: `Zwei Phasendiagramme von Benzol und Toluol: Die Dampfkurve liegt auf der benzolreichen Seite der Flüssigkeitskurve, bei fester Temperatur und bei #0 atm.`
   - Replace with: `Zwei Phasendiagramme von Benzol und Toluol, eines bei fester Temperatur und eines bei #0 atm: Die Dampfkurve liegt jeweils auf der benzolreichen Seite der Flüssigkeitskurve.`
   - Reason: The current placement makes both conditions appear to apply simultaneously to the curve. The English value describes two diagrams, one at fixed temperature and the other at the stated pressure.

8. **`translations/de/strings/ch07_04.py:140`**
   - Current: `Offene Quadrate, durch eine gestrichelte Linie verbunden, gemessen, fallen ... Gefüllte Kreise, durch eine durchgezogene Linie verbunden, gemessen, fallen ...`
   - Replace with: `Gemessene offene Quadrate, die durch eine gestrichelte Linie verbunden sind, fallen ... Gemessene gefüllte Kreise, die durch eine durchgezogene Linie verbunden sind, fallen ...`
   - Reason: The isolated postposed `gemessen` has no natural syntactic attachment in either sentence.

9. **`translations/de/strings/ch08_03.py:41–42`**
   - Current: `Die beiden kreuzen sich bei einhalb bei pH #5, ... mit einer gepunkteten waagerechten Linie bei einhalb.`
   - Replace with: `Die beiden kreuzen sich bei einem Anteil von jeweils einem Halb bei pH #5, dem pKa-Wert, den eine gepunktete senkrechte Linie markiert; eine gepunktete waagerechte Linie liegt bei einem Halb.`
   - Reason: `einhalb` is not the standard spelling or inflected form here; the noun is `ein Halb`, after `bei` dative `einem Halb`. The replacement also removes the unclear attachment of the final `mit` phrase.

## Total

**9 high-confidence actionable defects.** No optional style-only suggestions are included.
