# Usage test: German wording in section 10.4 (before revision)

Input: `ch10_04_before_revision.tex`. Date of test: 2026-11-22. Read-only web work.

## Method and its limits (read first)

- The search tool returns a short machine summary of the top hits plus the URLs, not raw hit lists. "Source count" below is therefore the number of independent German pages that the summaries or fetched pages show using the phrase in a chemistry or physics context. It is a lower bound.
- Counts: **0** = not seen, **1** = one source, **2** = two sources, **3+** = three or more. **n/s** = not searched individually (everyday technical or mathematical standard word; it appeared in result text or is known standard, but I did not verify it). Items marked n/s are not claimed as verified.
- Pages fetched and read for phrase presence: de.wikipedia.org Arrhenius-Gleichung, Aktivierungsenergie, Van-'t-Hoff-Gleichung; the Freiburg PC I kinetics script (PDF, grep after text extraction; 8,500 words, so a weak negative).
- Source types seen: chemie.de Lexikon, Spektrum Lexikon, de.wikipedia, de.wikibooks Formelsammlung, studyflix, lernhelfer, doccheck Flexikon, medi-learn scripts, Uni Hamburg, KIT, Freiburg, Duisburg-Essen, Sachsen OER portal, Greifswald, HU Berlin lab scripts.
- Caveat on "0": for a few items the standard German phrase is certainly in print somewhere (for example "Exponentialfaktor"). A 0 here means my searches did not surface it, which is the signal the test is designed to give; a human should check these.

## 1. Full item list with source counts

| # | German item (as in the text) | Count | Note |
| --- | --- | --- | --- |
| 1 | Geschwindigkeitskonstante | 3+ | Wikipedia, doccheck, Spektrum |
| 2 | Strömungsrohr(messungen) | 0 | German hits say "Strömungsmethode" (Spektrum), "Strömungsreaktor" (Heidelberg thesis); "Strömungsrohr" only in my search wording |
| 3 | absolute Temperatur | n/s | |
| 4 | mittlere Geschwindigkeit der Moleküle | n/s | |
| 5 | Barriere / Energiebarriere | 3+ | Wikipedia "Energiebarriere überwinden", chemie.de, lernhelfer |
| 6 | Reaktanten | 2 | chemie.de and pharmawiki list it as a synonym; German sources mostly say Edukte, rarely Reaktanden (soft note, not flagged) |
| 7 | Produkte | n/s | |
| 8 | Hydroxylradikal | 2 | |
| 9 | energiereichere Stöße | n/s | Stoßtheorie 3+ |
| 10 | Maxwell-Boltzmann-Verteilung | 3+ | |
| 11 | Ausläufer der Verteilung | 0 | no German source ties "Ausläufer" to the high-energy tail of this distribution |
| 12 | Arrhenius-Gleichung | 3+ | |
| 13 | Aktivierungsenergie | 3+ | |
| 14 | Energie pro Mol Formelumsatz | 1 | "molarer Formelumsatz" in a Frankfurt thermodynamics script, about reaction enthalpy, not kinetics |
| 15 | präexponentieller Faktor | 3+ | Wikipedia, chemie.de, Hamburg |
| 16 | Frequenzfaktor | 3+ | |
| 17 | Exponentialfaktor | 0 | not on Wikipedia page; sources say Boltzmann-Faktor (chemie.de, Spektrum) |
| 18 | reine Zahl (dimensionslos) | n/s | |
| 19 | A trägt die Einheit von k | n/s | |
| 20 | Exponent geht gegen null | n/s | |
| 21 | Logarithmieren beider Seiten | 3+ | math pages (univie, Paderborn, studyflix) |
| 22 | Logarithmus eines Quotienten ist eine Differenz | 3+ | |
| 23 | Differenz von Logarithmen | 3+ | |
| 24 | Logarithmus eines Produkts ist die Summe | 3+ | |
| 25 | Logarithmus macht die Exponentialfunktion rückgängig | 0 | sources: "Umkehrfunktion", "ln hebt e^ auf", "die Exponentialfunktion verschwindet" |
| 26 | Wenden wir die Exponentialfunktion an | 0 | sources: "Potenzieren beider Seiten" (univie, 1), "Exponentieren" |
| 27 | Steigung | 3+ | |
| 28 | Achsenabschnitt | 3+ | |
| 29 | Gerade | n/s | |
| 30 | Linearisieren einer Gleichung | 1 | "Linearisierung" in one blog-type page; noun is surely standard, verb phrase unverified |
| 31 | Arrhenius-Auftragung | 0 | searched twice. German sources: Arrheniusgraph (chemie.de, Wikipedia, Wikibooks), Arrhenius-Plot (chemie.de), Arrhenius-Diagramm, Arrheniusdarstellung (studyflix) |
| 32 | Arrhenius-Diagramm | 2 | Marburg script text, Hamburg script ("Arrhenius-Diagramm") |
| 33 | Solltemperatur | 1 | "T-Soll" display in a Greifswald lab script |
| 34 | Streuung (von k) | n/s | |
| 35 | ungewichtete Ausgleichsgerade | 0 | "Ausgleichsgerade" 3+ (Wikipedia, Kiel, Köln); "ungewichtet" not seen; "gewichtete Regression" 2 (HU Berlin, ETH) |
| 36 | Methode der kleinsten Quadrate | 3+ | |
| 37 | Fehlerbalken | 3+ | Dresden, Kiel, Köln |
| 38 | Extrapolation | n/s | |
| 39 | Anpassung / angepasste Gerade | n/s | |
| 40 | Gewichtung mit dem Kehrwert der Varianz | 1 | HU Berlin uses weights 1/s_i² |
| 41 | relative Unsicherheit | n/s | |
| 42 | mit einem Lineal ablesen (Steigung) | 1 | Kiel: Lineal for drawing the line; slope reading is usually "Steigungsdreieck" |
| 43 | Achseneinheit | 0 | |
| 44 | durchgezogene Linie / gestrichelte Linie | n/s | |
| 45 | offenes Quadrat | n/s | |
| 46 | obere / untere Skala | n/s | |
| 47 | Dampfdruck, ln p gegen 1/T | 3+ | KIT, Wuppertal, Jena |
| 48 | Gleichgewichtskonstante | 3+ | |
| 49 | (integrierte) Van-'t-Hoff-Gleichung | 2 | Wikipedia gives the integrated form without the name "integrierte"; Reaktionsisobare in studyflix |
| 50 | Ableitung nach T | 3+ | Wikipedia Van't Hoff |
| 51 | Kettenregel | n/s | absent on Wikipedia Van't Hoff page; math standard |
| 52 | relativer Anstieg von k pro Kelvin | n/s | |
| 53 | gekrümmte Arrhenius-Auftragung | 1 | Hamburg script: "gekrümmter Verlauf im Arrhenius-Diagramm" |
| 54 | Ausklammern | n/s | |
| 55 | ln A fällt heraus | n/s | |
| 56 | Faustregel | 3+ | Wikipedia, chemie.de, lernhelfer |
| 57 | RGT-Regel (not used in text, German standard name) | 3+ | see flag |
| 58 | Reaktionsgeschwindigkeit verdoppelt sich bei +10 K | 3+ | |
| 59 | Temperaturerhöhung / Erwärmung | n/s | |
| 60 | Energieprofil | 1 | medi-learn "Energieprofil"; Wikipedia Aktivierungsenergie absent; common: Energiediagramm (studyflix, Hamburg), Reaktionsprofil (lexicon) |
| 61 | Reaktionsfortschritt (axis) | 0 | Reaktionskoordinate: Freiburg 1, medi-learn 1, Saarland 1 (3+) |
| 62 | Gipfel der Barriere | 1 | studyflix "Gipfel der Kurve" (school level); Wikipedia: "Kurvenmaximum", "Übergangszustand" |
| 63 | Hinreaktion / Rückreaktion | 3+ | Duisburg, Sachsen, chemie.de |
| 64 | Reaktionsenergie | 3+ | Duisburg, studyflix, Spektrum ("molare Reaktionsenergie ΔRU") |
| 65 | umkehrbarer Schritt | 0 | "umkehrbare Reaktion" 3+ (lernhelfer); "reversibler Elementarschritt" |
| 66 | einzelner Schritt (single step) | 0 | "Elementarreaktion" 3+, "Elementarschritt" 2 (Sachsen, lernhelfer) |
| 67 | Konzentrationseinheiten | n/s | |
| 68 | Standardkonzentration c° | 0 | searched; no German source found defining c° |
| 69 | Aktivität | n/s | |
| 70 | ideale Gase | n/s | |
| 71 | innere Standardreaktionsenergie | 0 | "molare Reaktionsenergie ΔRU" 1 (Spektrum) |
| 72 | Bildungsenthalpien | 3+ | chemie.de |
| 73 | Hochdruckgrenzfall | 0 | German theses use "Hochdruckgrenzwert", "high-pressure limit", k∞ |
| 74 | Rekombination | 3+ | KIT theses |
| 75 | Radikalrekombination | 0 | "Rekombinationsreaktion" (Stuttgart thesis) |
| 76 | Konsistenzprüfung | n/s | |
| 77 | Datenbewertung | 0 | searched; no German hit (English "evaluation" series IUPAC/JPL) |
| 78 | empfohlener Ausdruck / empfohlene Geschwindigkeitskonstante | 0 | |
| 79 | endothermer / exothermer Schritt | 3+ | doccheck, lernhelfer |
| 80 | Distickstofftetroxid | n/s | |
| 81 | Drei-Parameter-Ausdruck | 0 | searched; German: modifizierte Arrhenius-Gleichung (IUPAC term), "k = A0 T^a e^(-E/RT)" (Hamburg) |
| 82 | lokale Aktivierungsenergie | 0 | Hamburg: "scheinbare, experimentelle Aktivierungsenergie" (1) |
| 83 | Wasserstoffatom abstrahieren | 0 | no German source found; usual: H-Abstraktion / H-Atom abspalten |
| 84 | Reaktion dritter Ordnung | n/s | |
| 85 | negative Aktivierungsenergie | 1 | Sachsen OER (via vorgelagertes Gleichgewicht, sign argument) |
| 86 | vorgelagertes (schnelles) Gleichgewicht | 3+ | Sachsen OER, KIT PC I, Freiburg |
| 87 | langsamer Schritt (geschwindigkeitsbestimmender Schritt) | 3+ | |
| 88 | Troposphäre | n/s | |
| 89 | Luftpaket | 1 | ZAMG (meteorology); not seen with chemistry models |
| 90 | Klima- und Luftqualitätsmodelle | 3+ | Umweltbundesamt |
| 91 | Dissoziation | n/s | |
| 92 | Reaktionsgeschwindigkeit | 3+ | |
| 93 | Kehrwert (der Temperatur) | 3+ | Wikipedia, chemie.de |
| 94 | Temperaturabhängigkeit | 3+ | |
| 95 | Temperaturbereich | n/s | |
| 96 | Mathe-Hinweis (box title) | 0 | box name, not a corpus term; not tested |
| 97 | Stoßtheorie / Stoßzahl | 3+ | Wikipedia, chemie.de, Spektrum |
| 98 | Boltzmann-Faktor | 3+ | chemie.de, Spektrum |
| 99 | Elementarreaktion | 3+ | |
| 100 | Übergangszustand | 3+ | |
| 101 | Kc / Kp, Aktivität (Gl. K_c) | 3+ | |

## 2. Flagged items (0 or 1 source): "check"

| Text uses | Count | Usual German alternative | Evidence |
| --- | --- | --- | --- |
| Arrhenius-Auftragung | 0 | Arrhenius-Diagramm (2), Arrheniusgraph, Arrhenius-Plot | Wikipedia Arrhenius-Gleichung and chemie.de use "Arrheniusgraph"; chemie.de "Arrhenius-Plot"; a Marburg script and a Hamburg script "Arrhenius-Diagramm"; studyflix "Arrheniusdarstellung". "Auftragung" alone is common (4 hits in the Freiburg script) |
| Strömungsrohr(messungen) | 0 | Strömungsreaktor; "Flow-Tube-Experiment" | Heidelberg thesis "Strömungsreaktor"; Spektrum Lexikon "Strömungsmethode" |
| Exponentialfaktor | 0 | Boltzmann-Faktor exp(−Ea/RT) | chemie.de Boltzmann-Faktor; Spektrum Stoßtheorie: "Boltzmann-Faktor"; not on Wikipedia Arrhenius page |
| Ausläufer der Maxwell-Boltzmann-Verteilung | 0 | hochenergetischer Teil / Schwanz der Verteilung | chemie.de phrases it as "Anteil der Moleküle für große Geschwindigkeiten"; no source with "Ausläufer" in this context |
| Gipfel der Barriere (Energieprofil) | 1 | Maximum der Energiekurve, Übergangszustand, Energiemaximum | studyflix "Gipfel der Kurve"; Wikipedia Aktivierungsenergie: "Kurvenmaximum", "Übergangszustand", "Energiebarriere"; chemie.de Übergangszustand: "Zustand maximaler Energie" |
| Energieprofil | 1 | Energiediagramm, Reaktionsprofil | medi-learn "Energieprofil"; Hamburg and studyflix "Energiediagramm"; Wikipedia: absent |
| Reaktionsfortschritt (axis label) | 0 | Reaktionskoordinate (also Reaktionsweg) | Freiburg script, medi-learn, Saarland slides |
| Energie pro Mol Formelumsatz | 1 | molare Aktivierungsenergie in kJ/mol; "Energie pro Mol Umsatz" | "molarer Formelumsatz" only in Frankfurt thermodynamics script (reaction enthalpy) |
| Solltemperatur | 1 | eingestellte Temperatur / Temperaturstufen | Greifswald "T-Soll" display only |
| Datenbewertung | 0 | Evaluierung / evaluierte Daten (Datenevaluation) | no German hit; IUPAC and JPL series are "evaluation" |
| empfohlener Ausdruck | 0 | evaluierte (empfohlene) Arrhenius-Parameter, "empfohlene Werte" | no hit |
| Drei-Parameter-Ausdruck | 0 | modifizierte (erweiterte) Arrhenius-Gleichung, k = A·T^n·exp(−Ea/RT) | IUPAC Gold Book "modified Arrhenius equation"; Hamburg script gives the form without a name |
| Hochdruckgrenzfall | 0 | Hochdruckgrenzwert, Hochdruckgrenze, k∞ | KIT and Karlsruhe theses use Hochdruckgrenzwert/k∞ |
| Radikalrekombination | 0 | Rekombination (von Radikalen), Rekombinationsreaktion | Stuttgart thesis "Rekombinationsreaktion"; KIT "Rekombination" |
| Wasserstoffatom abstrahieren | 0 | H-Abstraktion; "ein H-Atom abspalten / entziehen" | no German source in context found |
| innere Standardreaktionsenergie | 0 | molare (Standard-)Reaktionsenergie Δ_rU° | Spektrum "molare Reaktionsenergie ΔRU" |
| Standardkonzentration c° | 0 | Standardkonzentration is plausible but unconfirmed; "Bezugskonzentration c° = 1 mol/L" | no German source defining c° found |
| lokale Aktivierungsenergie | 0 | scheinbare (experimentelle) Aktivierungsenergie, temperaturabhängige Aktivierungsenergie | Hamburg script: "scheinbare, experimentelle Aktivierungsenergie" |
| umkehrbarer Schritt | 0 | reversibler Elementarschritt / umkehrbare Elementarreaktion | Elementarreaktion 3+, umkehrbare Reaktion 3+ |
| einzelner Schritt | 0 | Elementarschritt / Elementarreaktion | Sachsen OER, lernhelfer |
| Logarithmus macht die Exponentialfunktion rückgängig | 0 | ln ist die Umkehrfunktion der e-Funktion; ln(e^x) = x | Frankfurt, Mainz, Basel, serlo |
| Wenden wir die Exponentialfunktion an | 0 | Exponentieren / "beide Seiten als Exponenten von e" / "Potenzieren beider Seiten" | univie worksheet "Potenzieren beider Seiten" (1) |
| ungewichtete Ausgleichsgerade | 0 | einfache (ungewichtete) lineare Regression / Ausgleichsgerade ohne Gewichtung | "Ausgleichsgerade" 3+, "gewichtete Regression" 2; "ungewichtet" not seen |
| Achseneinheit ("pro Achseneinheit") | 0 | pro Skalenteil / pro Einheit der Achse | no hit |
| Steigung "mit einem Lineal ablesen" | 1 | Steigungsdreieck | Kiel script: Lineal used for drawing the line |
| Linearisieren einer Gleichung | 1 | Linearisierung der Gleichung | noun in one source |
| Kehrwert der Varianz (als Gewicht) | 1 | Gewicht w = 1/σ² (Kehrwert des Quadrats der Unsicherheit) | HU Berlin Praktikum ("instrumentelle Gewichtung") |
| gekrümmte Arrhenius-Auftragung | 1 | gekrümmtes Arrhenius-Diagramm; "Abweichung von der Arrhenius-Geraden" | Hamburg script |
| negative Aktivierungsenergie | 1 | same phrase; also "negative scheinbare Aktivierungsenergie" | Sachsen OER only |
| Luftpaket | 1 | Luftpaket is the meteorological term; chemistry-model wording: "Luftmasse / Luftvolumen" | ZAMG only; low risk |

Soft notes (count 2, not flagged): Reaktanten (German chemists mostly write Edukte); Hydroxylradikal (Hydroxyl-Radikal also appears); Arrhenius-Diagramm (preferred alternative above).

## 3. Search count

- WebSearch queries: 43
- WebFetch calls: 4 (de.wikipedia Arrhenius-Gleichung, Aktivierungsenergie, Van-'t-Hoff-Gleichung; Freiburg PC I PDF, then read locally with pdftotext and grep)
- Total web requests: 47. About 60 of the 101 items have a direct count; 30 are marked n/s.
