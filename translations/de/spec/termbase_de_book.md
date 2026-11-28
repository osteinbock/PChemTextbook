# Termbank Deutsch für das ganze Buch (termbase_de_book.md)

Version 0.3 (2026-11-22). Die 33 Punkte der OS-Liste sind entschieden (OS, 2026-11-22: alle Empfehlungen, außer 20, 23, 28, 30, 32 wie in `checks/os_review.md`, Abschnitt Entscheidungen); alle Zeilen sind gesperrt. Ersetzt nach Freigabe `termbase_de.md` (v0.1, nur
Abschnitt 10.4), dessen Zeilen hier eingearbeitet sind. Grundlage: die Recherchen in `termwork/research_p0-1.md`,
`research_p2.md`, `research_p3.md`, `research_p4-5.md`, `research_phrases.md`, `checks/research_subscripts.md`,
`checks/research_terms.md`, `termwork/usage_test_ch10_04.md` und eigene Prüfungen der deutschen Wikipedia über ihre API
(Titel und Weiterleitungen, Einleitungen; 2026-11-22). Symbole und Indizes stehen in `stil_de.md` §4a, nicht hier.

**Wie man die Tabellen liest**

- **Deutsch (gesperrt)**: genau diese Form verwenden, im Fließtext, in Bildbeschriftungen, Alternativtexten, CSV-Köpfen.
  Bei Zeilen mit Status **OS n** gilt die hier eingetragene Form als Vorschlag, bis OS Punkt n in
  `checks/os_review.md` entschieden hat; Übersetzer verwenden sie vorläufig.
- **Alternativen**: „einmal: X" = bei der Einführung (dem `\term`) einmal in Klammern nennen, danach nie; „nicht: X" =
  nie verwenden. Wie im Englischen (style_guide.md §6) wird eine gängige Alternative nur einmal genannt.
- **Beleg** (Kurzform): „Sk 28:7" = Zählung in heruntergeladenen Vorlesungsskripten (gewählte Form : Gegenform);
  „Sk" = in Skripten belegt, ohne Zählung; „WP" = deutscher Wikipedia-Artikel unter diesem Titel; „WP→X" = Weiterleitung
  auf Titel X; „Lex" = chemie.de- oder Spektrum-Lexikon; „(k)" = nur Kenntnis der recherchierenden Agenten, nicht an einer
  Quelle geprüft; „Std" = gewöhnliches Fachwort, nicht eigens geprüft. WP-Angaben mit „✓" wurden vom Entscheider am
  2026-11-22 per API nachgeprüft.
- **Status**: „gesperrt"; „OS n" (Punkt n der OS-Liste); „geändert Hn" = Entscheidung gegenüber `termbase_de.md`
  geändert, Begründung in Abschnitt H.
- Gleichrangige Regeln aus `stil_de.md`: Namen-Komposita immer mit Bindestrich (Hamilton-Operator, Coulomb-Integral,
  Hilbert-Raum), auch wo die Wikipedia zusammenschreibt; „Potential" (nicht „Potenzial", Sk 170:0); Photo- (nicht Foto-).

**Leitlinie für Wörter (entschieden, OS 2026-11-22, Punkt 1).** Wo Norm bzw. Wikipedia-Titel und die Vorlesungsskripte auseinandergehen,
gilt die Form der Skripte, wenn sie dort klar überwiegt, außer die Wikipedia bezeichnet sie ausdrücklich als veraltet
oder früher (so „Edukt", „Molenbruch"). Symbole folgen dagegen IUPAC (`stil_de.md` §4a), damit die Formeln in beiden
Ausgaben gleich bleiben. Die Zeilen unten sind nach dieser Leitlinie entschieden; fällt OS anders, ändern sich die mit
OS 1–4, 11, 19, 20 markierten Zeilen.

## A. Kernvokabular, das in vielen Teilen vorkommt

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| Gibbs energy | freie Enthalpie | f. | einmal: „(Gibbs-Energie)"; Symbol G | Sk 55:0; WP „Gibbs-Energie (auch freie Enthalpie)" ✓ | gesperrt (OS 2026-11-22, Punkt 2), geändert H1 |
| Helmholtz energy | freie Energie | f. | einmal: „(Helmholtz-Energie)"; Symbol A | Sk 35:0; WP-Titel „Freie Energie", Helmholtz-Energie→ ✓ | gesperrt (OS 2026-11-22, Punkt 2), geändert H1 |
| standard reaction Gibbs energy | freie Standardreaktionsenthalpie | | nicht: Standardreaktions-Gibbs-Energie | Sk (FR, TUC1) | gesperrt (OS 2026-11-22, Punkt 2) |
| reaction Gibbs energy | freie Reaktionsenthalpie | | | Sk 6; WP→Gibbs-Energie ✓ | gesperrt (OS 2026-11-22, Punkt 2) |
| standard Gibbs energy of formation | freie Standardbildungsenthalpie | | | Sk (FR) | gesperrt (OS 2026-11-22, Punkt 2) |
| standard molar Gibbs energy | molare freie Standardenthalpie | | | Analogie | gesperrt (OS 2026-11-22, Punkt 2) |
| Gibbs energy of mixing | freie Mischungsenthalpie | | | Sk (FR 1) | gesperrt (OS 2026-11-22, Punkt 2) |
| Gibbs energy of activation | freie Aktivierungsenthalpie | | | WP Theorie des Übergangszustandes | gesperrt (OS 2026-11-22, Punkt 2) |
| enthalpy, internal energy, entropy | Enthalpie, innere Energie, Entropie | | | Std | gesperrt |
| amount of substance | Stoffmenge | f. | einmal: „(oft ungenau ‚Molzahl' genannt)" | Std | gesperrt |
| number of moles | – | | nicht verwenden; „Stoffmenge" | | gesperrt |
| mole fraction | Stoffmengenanteil | m. | einmal: „(Molenbruch)" | WP ✓ („früher auch Molenbruch"); Sk 7:28 | gesperrt (OS 2026-11-22, Punkt 4) |
| amount concentration | Stoffmengenkonzentration, kurz Konzentration | | nicht: Molarität (WP: veraltet ✓) | WP ✓ | gesperrt |
| molality | Molalität | f. | | WP ✓ | gesperrt |
| ideal gas | ideales Gas | | nicht: perfektes Gas | Sk 267 | gesperrt |
| real gas | reales Gas | | | Std | gesperrt |
| standard state, standard pressure | Standardzustand, Standarddruck | | nicht: Normdruck, Normaldruck (1,013 bar) | Sk 35 | gesperrt |
| standard reaction enthalpy | Standardreaktionsenthalpie | | | Sk (FR 5) | gesperrt |
| standard reaction internal energy | Standardreaktionsenergie | | nicht: innere Standardreaktionsenergie | Lex („molare Reaktionsenergie Δ_RU"); Nutzungstest 0 für die alte Form | geändert H2 |
| energy of reaction | Reaktionsenergie | | | Lex; Nutzungstest 3+ | gesperrt |
| enthalpy of formation | Bildungsenthalpie | | | Sk 46 | gesperrt |
| equilibrium constant | Gleichgewichtskonstante | | nicht: Massenwirkungskonstante | WP→Massenwirkungsgesetz; Sk 63 | gesperrt |
| reaction quotient | Reaktionsquotient | | | WP | gesperrt |
| activity, activity coefficient | Aktivität, Aktivitätskoeffizient | | | Sk 94, 48 | gesperrt |
| chemical potential | chemisches Potential | | nicht: Potenzial | Sk 170:0; WP ✓ (Potenzial→Potential) | gesperrt (T2 erledigt) |
| extent of reaction | Reaktionslaufzahl | f. | einmal: „(Umsatzvariable)" | Sk 14 (3 Skripte); WP-Titel Umsatzvariable ✓ | gesperrt |
| stoichiometric number (signed) | stöchiometrischer Koeffizient | m. | einmal: „(stöchiometrische Zahl)"; Vorzeichen in der Definition sagen | Sk 34:0; WP-Titel Stöchiometrische Zahl, Koeffizient→ ✓ | gesperrt (OS 2026-11-22, Punkt 11), geändert H3 |
| mole of reaction (per) | pro Mol Formelumsatz | | „mol Formelumsatz"; nicht: Mol Reaktion | WP-Artikel Formelumsatz ✓; Lex | gesperrt |
| heat, work | Wärme, Arbeit | | nicht: Hitze | Std | gesperrt |
| heat capacity | Wärmekapazität | | | Sk 168 | gesperrt |
| vapor pressure | Dampfdruck | | | Sk 95 | gesperrt |
| boiling point, melting point | Siedepunkt, Schmelzpunkt | | Siedetemperatur nur, wo eine Temperatur gemeint ist | Sk 33:13, 20:12 | gesperrt |
| endothermic, exothermic | endotherm, exotherm | | „ein endothermer Schritt" | Sk | gesperrt |
| gas constant | Gaskonstante | | einmal: „(allgemeine Gaskonstante)" | WP; Sk 12 | gesperrt |
| Boltzmann constant | Boltzmann-Konstante | | | WP | gesperrt |
| Avogadro constant | Avogadro-Konstante | | nicht: Loschmidt-Zahl | WP; Sk 10 | gesperrt |
| state function | Zustandsfunktion | | Zustandsgröße für die Größe selbst | Sk 22 | gesperrt |
| reactants, products | Reaktanten, Produkte | m. (der Reaktant) | einmal: „(auch Ausgangsstoffe)"; nicht: Edukte | WP-Artikel Edukt: „veralteter Ausdruck … empfohlen Reaktant oder Ausgangsstoff" ✓; Skripte 7:5 für Edukte | gesperrt (OS 2026-11-22, Punkt 3) (bestätigt) |
| molar volume | molares Volumen | n. | nicht: Molvolumen | WP ✓ (Molvolumen→); Sk „Molvolumen" 57 | gesperrt (OS 2026-11-22, Punkt 10) |
| ideal gas law | ideales Gasgesetz | | einmal: „(allgemeine Gasgleichung)" | Sk 38 (TUC1) | gesperrt |
| isolated system | abgeschlossenes System | | nicht: isoliertes System (im Alltag „wärmegedämmt") | Sk 25:2; WP ✓ (Isoliertes System→) | gesperrt (OS 2026-11-22, Punkt 16) |
| pure number | reine Zahl | | „dimensionslos" als Adjektiv erlaubt | Std (k) | gesperrt (OS 2026-11-22, Punkt 9) |
| uncertainty | Unsicherheit | | nicht: Fehler, außer für einen echten Messfehler | Std | gesperrt |
| error bar | Fehlerbalken | m. | nicht: Unsicherheitsbalken | WP ✓; Praktika | gesperrt |
| least-squares line (fit) | Ausgleichsgerade (nach der Methode der kleinsten Quadrate) | f. | Verb „anpassen", Substantiv „Anpassung"; nicht: Fit, gefittet | WP Arrhenius-Gleichung; research_terms | gesperrt |
| weighted fit | gewichtete Anpassung | | | Praktika | gesperrt |
| significant figures | signifikante Stellen | | | Std | gesperrt |
| rule of thumb | Faustregel | | | WP; Lex | gesperrt |
| linearize | linearisieren | | | Std | gesperrt |
| derivative, partial derivative | Ableitung, partielle Ableitung | | | Sk 93; WP | gesperrt |
| chain rule | Kettenregel | | | WP | gesperrt |
| natural logarithm | natürlicher Logarithmus | | | Std | gesperrt |
| slope, intercept | Steigung, Achsenabschnitt | | | Std | gesperrt |
| plot (n.), plotted against | Diagramm (das Bild), Auftragung (das Auftragen); aufgetragen gegen | | nicht: Plot, geplottet | Praktika | gesperrt |
| evaluated (data, value, expression) | empfohlen (empfohlener Wert, empfohlener Ausdruck) | | „evaluated at x" (Mathematik) = „bei x ausgewertet"; nicht: evaluiert | Nutzungstest 0 für alle Formen | gesperrt (OS 2026-11-22, Punkt 14) |
| evaluation (of data) | Datenbewertung | | | Nutzungstest 0 | gesperrt (OS 2026-11-22, Punkt 14) |
| flask | Kolben | m. | für das bloße Behältnis „Gefäß"; insulated/vacuum flask = Dewar-Gefäß; nicht: Flasche (für Laborglas; die Gasflasche, engl. *cylinder*, ist ausgenommen, Zeile „(gas) cylinder") | WP Rundkolben, Dewargefäß ✓; OS-Einwand „Flasche" | gesperrt (OS 2026-11-22, Punkt 7); Geltungsbereich OS, 2026-11-24 |
| vessel, rigid vessel | Gefäß, starres Gefäß | n. | steel vessel = Stahlbehälter | Std (OS schlug „Gefäß" vor) | gesperrt (OS 2026-11-22, Punkt 7) |
| canister (gas) | Behälter | m. | „Behälter A", „Behälter B"; nicht: Kanister, Flasche (gilt für die Methanbehälter in Kap. 10, nicht für Gasflaschen) | OS, 2026-11-22 | gesperrt; Geltungsbereich OS, 2026-11-24 |
| (gas) cylinder | Gasflasche, im Zusammenhang kurz „Flasche" | f. | | Kap. 0, 1, 5, 6 (engl. *cylinder*); OS, 2026-11-24 | gesperrt |
| carbon dioxide, carbon monoxide | Kohlenstoffdioxid, Kohlenstoffmonoxid | | Kohlendioxid, Kohlenmonoxid gleich üblich | WP beide Titel ✓ | gesperrt (OS 2026-11-22, Punkt 8) (D6) |

## B. Kapitel 0–9 (Grundlagen, Thermodynamik)

Belege hier meist aus `research_p0-1.md` (330 WP-Titel per API geprüft, sieben Skripte gezählt: FR, TUC1, TUC2, ULM, RO,
KL). Zeilen aus Abschnitt A werden nicht wiederholt.

### Kapitel 0 Grundlagen

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| scientific notation | wissenschaftliche Notation | | einmal: „(Exponentialschreibweise)" | WP | gesperrt |
| mantissa | Mantisse | f. | | Std | gesperrt |
| SI prefixes | SI-Präfixe | n. (das Präfix) | einmal: „(Vorsätze)" | WP→Vorsätze für Maßeinheiten | gesperrt |
| defining constants | definierende Konstanten | | nicht: Naturkonstanten | PTB-Texte | gesperrt |
| mole | Mol | n., Pl. Mol | Einheit mol | WP | gesperrt |
| conversion factor | Umrechnungsfaktor | | | Sk | gesperrt |
| exponential function | Exponentialfunktion | | „e-Funktion" nur gesprochen | Sk 13 | gesperrt |
| power rule, product rule, quotient rule | Potenzregel, Produktregel, Quotientenregel | | | WP | gesperrt |
| integral, definite integral | Integral, bestimmtes Integral | | | WP | gesperrt |
| antiderivative | Stammfunktion | f. | | Std | gesperrt |
| semi-log plot | halblogarithmisches Diagramm | n. | einmal: „(einfach-logarithmische Darstellung)" | WP nur „einfach logarithmisch"; Sk 0 | gesperrt (schwacher Beleg) |
| log-log plot | doppelt-logarithmisches Diagramm | | | WP Logarithmische Darstellung | gesperrt |
| order-of-magnitude estimate | Größenordnungsabschätzung | f. | „Abschätzung der Größenordnung" | Sk „Größenordnung" 15 | gesperrt |
| geometric mean | geometrisches Mittel | n. | | WP | gesperrt |
| Fermi problem | Fermi-Problem | n. | einmal: „(Fermi-Frage)" | WP | gesperrt |
| linear approximation | lineare Näherung | | | WP Linearisierung | gesperrt |
| Taylor series | Taylor-Reihe | f. | „Taylor-Entwicklung" für das Entwickeln | WP Taylorreihe; Sk | gesperrt |

### Kapitel 1 Gase

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| equation of state | Zustandsgleichung | | | WP; Sk 23 | gesperrt |
| pressure, hydrostatic pressure | Druck, hydrostatischer Druck | | | WP | gesperrt |
| thermal equilibrium | thermisches Gleichgewicht | | | Sk 8; WP→Thermodynamisches Gleichgewicht | gesperrt |
| absolute zero | absoluter Nullpunkt | | | WP; Sk 21 | gesperrt |
| thermodynamic temperature | thermodynamische Temperatur | | | WP | gesperrt |
| Celsius temperature | Celsius-Temperatur | | | WP | gesperrt |
| partial pressure | Partialdruck | | nicht: Teildruck | WP; Sk 53 | gesperrt |
| Dalton's law | Dalton-Gesetz | | | WP | gesperrt |
| kinetic model (of a gas) | kinetisches Gasmodell | | im Titel auch „kinetische Gastheorie" | Sk 31 (Gastheorie) | gesperrt |
| number density | Teilchendichte | f. | einmal: „(Anzahldichte)" | WP ✓ (beide Artikel); Sk | gesperrt |
| amount density (n/V) | Stoffmengendichte | f. | | kein Beleg (WP fehlt ✓) | gesperrt (OS 2026-11-22, Punkt 24) |
| root-mean-square speed | quadratisch gemittelte Geschwindigkeit | | | WP Maxwell-Boltzmann-Verteilung | gesperrt |
| most probable speed | wahrscheinlichste Geschwindigkeit | | | WP; Sk 4 | gesperrt |
| mean speed | mittlere Geschwindigkeit | | | WP | gesperrt |
| relative speed | Relativgeschwindigkeit | | | Std | gesperrt |
| Maxwell–Boltzmann distribution | Maxwell-Boltzmann-Verteilung | | | WP | gesperrt |
| collision cross-section | Stoßquerschnitt | m. | | WP→Wirkungsquerschnitt; Sk | gesperrt |
| collision diameter | Stoßdurchmesser | | | Std | gesperrt |
| collision frequency | Stoßzahl | f. | einmal: „(Stoßfrequenz)" | WP ✓; Sk 25:0 | gesperrt |
| mean free path | mittlere freie Weglänge | | | WP; Sk 35 | gesperrt |
| compression factor | Realgasfaktor | m. | einmal: „(Kompressionsfaktor)"; nicht: Kompressibilitätsfaktor | WP-Titel ✓; TUC1 „besserer Name"; WP: Kompressionsfaktor = Synonym ✓ | gesperrt (OS 2026-11-22, Punkt 19), geändert H4 |
| intermolecular forces | zwischenmolekulare Kräfte | | | WP; Sk | gesperrt |
| virial expansion, virial coefficients | Virialentwicklung, Virialkoeffizienten | | | WP; TUC1 | gesperrt |
| Boyle temperature | Boyle-Temperatur | | | WP | gesperrt |
| van der Waals equation | Van-der-Waals-Gleichung | | | WP | gesperrt |
| isotherm | Isotherme | f. | | WP; Sk 55 | gesperrt |
| critical point, critical temperature | kritischer Punkt, kritische Temperatur | | | WP; Sk 49 | gesperrt |
| critical constants | kritische Größen | | | Sk 0 für alle Formen | gesperrt (schwacher Beleg) |
| critical opalescence | kritische Opaleszenz | | | WP | gesperrt |
| critical compression factor | kritischer Realgasfaktor | | folgt OS 19 | WP | gesperrt (OS 2026-11-22, Punkt 19) |
| reduced variables | reduzierte Variablen | | | Bielefeld; ULM | gesperrt |
| principle of corresponding states | Prinzip der korrespondierenden Zustände | | | Bielefeld | gesperrt (schwacher Beleg) |
| hard spheres | harte Kugeln | | | Std | gesperrt |
| excluded volume | Eigenvolumen | n. | einmal: „(ausgeschlossenes Volumen)" | Std (k) | gesperrt |
| Lennard-Jones potential | Lennard-Jones-Potential | | | Std | gesperrt |

### Kapitel 2 Energie, Wärme, Arbeit

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| system, surroundings, boundary | System, Umgebung, Systemgrenze | | nicht: Umwelt | Sk 204 | gesperrt |
| open, closed system | offenes, geschlossenes System | | | WP | gesperrt |
| diathermic | diatherm | | „wärmedurchlässig" zur Erklärung | WP; Sk | gesperrt |
| adiabatic | adiabatisch | | | WP; Sk 135 | gesperrt |
| first law of thermodynamics | erster Hauptsatz der Thermodynamik | | nicht: erstes Gesetz | WP; Sk 43 | gesperrt |
| external pressure | Außendruck | m. | | Sk 9 | gesperrt |
| reversible, irreversible change | reversible, irreversible Zustandsänderung | | „Prozess" wo das Englische „process" sagt | WP; Sk 47 | gesperrt |
| heat capacity at constant volume / pressure | Wärmekapazität bei konstantem Volumen / Druck | | einmal: „(isochore / isobare Wärmekapazität)" | Sk 25 | gesperrt |
| molar heat capacity | molare Wärmekapazität | | nicht: spezifische Wärme | WP | gesperrt |
| adiabatic process | adiabatische Zustandsänderung | | | WP | gesperrt |
| heat-capacity ratio | Adiabatenexponent | m. | einmal: „(Isentropenexponent)"; Symbol bleibt γ | WP→Isentropenexponent ✓; ULM | gesperrt |
| adiabat | Adiabate | f. | | WP; Sk 27 | gesperrt |
| internal pressure | Binnendruck | m. | nicht: innerer Druck | WP ✓; Sk 9 | gesperrt |
| total, exact, inexact differential | totales, exaktes, inexaktes Differential | n., Pl. Differentiale | | WP; Sk 33 | gesperrt |
| expansion coefficient | (thermischer) Ausdehnungskoeffizient | | | WP | gesperrt |
| isothermal compressibility | isotherme Kompressibilität | | | WP; Sk | gesperrt |
| cyclic rule | zyklische Relation | f. | | Bonn-Skript | gesperrt (schwacher Beleg) |
| throttling | Drosselung | f. | | TUC1; WP Joule-Thomson-Effekt | gesperrt |
| Joule–Thomson effect, coefficient | Joule-Thomson-Effekt, Joule-Thomson-Koeffizient | | | WP; Sk 30 | gesperrt |
| inversion temperature | Inversionstemperatur | | | WP; Sk 18 | gesperrt |
| work done on / by the system | am System / vom System verrichtete Arbeit | | nicht: geleistete Arbeit | Std | gesperrt |
| working substance | Arbeitsmedium | n. | nicht: Arbeitssubstanz | Bielefeld (k) | gesperrt |
| expansion work | Volumenarbeit | f. | | WP ✓ | gesperrt |
| one-step expansion | einstufige Expansion | | | Std | gesperrt |

### Kapitel 3 Thermochemie

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| enthalpy of transition | Umwandlungsenthalpie | | | FR; WP→Latente Wärme | gesperrt |
| enthalpy of vaporization, fusion, sublimation | Verdampfungs-, Schmelz-, Sublimationsenthalpie | | einmal: „(Verdampfungswärme)" usw. | WP; Sk 22 | gesperrt |
| thermochemical equation | thermochemische Gleichung | | | Schulsprache | gesperrt |
| standard enthalpy of combustion | Standardverbrennungsenthalpie | | | WP→Enthalpie; FR | gesperrt |
| heat of combustion | Verbrennungswärme | | | Std | gesperrt |
| reaction enthalpy | Reaktionsenthalpie | | nicht: Reaktionswärme | WP; Sk 61 | gesperrt |
| Hess's law | Satz von Hess | m. | einmal: „(Hessscher Wärmesatz)" | WP-Titel Hessscher Wärmesatz ✓ | gesperrt |
| standard enthalpy of formation | Standardbildungsenthalpie | | | WP→Enthalpie; FR | gesperrt |
| reference state | Referenzzustand | | | WP | gesperrt |
| bond dissociation enthalpy | Bindungsdissoziationsenthalpie | | | FR; WP→Bindungsenergie | gesperrt |
| enthalpy of atomization | Atomisierungsenthalpie | | | FR | gesperrt |
| mean bond enthalpy | mittlere Bindungsenthalpie | | nicht: durchschnittliche | Std | gesperrt |
| calorimeter, bomb calorimeter | Kalorimeter, Bombenkalorimeter | n. | | WP | gesperrt |
| calorimeter heat capacity | Wärmekapazität des Kalorimeters | | einmal: „(Kalorimeterkonstante)" | Praktika (k) | gesperrt |
| differential scanning calorimetry | dynamische Differenzkalorimetrie (DSC) | | | WP; TUC1 7 | gesperrt |
| Kirchhoff's law | Kirchhoffsches Gesetz | | | TUC1 | gesperrt |
| reaction heat capacity | Reaktionswärmekapazität | | | Analogie | gesperrt (schwacher Beleg) |
| unfolding (protein) | Entfaltung | f. | | Std | gesperrt |

### Kapitel 4 Entropie

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| spontaneous change | spontane Zustandsänderung | | nicht: freiwillig (veraltet) | WP; Sk 11 | gesperrt |
| microstate, macrostate | Mikrozustand, Makrozustand | | | WP; Sk | gesperrt |
| counting rule, multiplication rule (independent choices: a × b) | Abzählregel | f. | nicht: Multiplikationsregel (Kap. 4, 18, 25) | OS, 2026-11-24 | gesperrt |
| second law of thermodynamics | zweiter Hauptsatz der Thermodynamik | | | WP | gesperrt |
| entropy of transition, fusion, vaporization | Umwandlungs-, Schmelz-, Verdampfungsentropie | | | WP; FR | gesperrt |
| Trouton's rule | Troutonsche Regel | | | TUC1 | gesperrt |
| heat engine | Wärmekraftmaschine | f. | | WP ✓; Sk 41 | gesperrt |
| heat reservoir (hot, cold) | Wärmereservoir (heißes, kaltes) | n. | „Wärmebad" nur für eine Umgebung fester Temperatur | Sk 12:17 (Wärmebad); WP Wärmebad ✓, Wärmereservoir fehlt ✓ | gesperrt (OS 2026-11-22, Punkt 27) |
| efficiency (heat engine, energy conversion) | Wirkungsgrad | m. | nicht: Effizienz (gilt für Wärmekraftmaschinen und Energieumwandlung, nicht für die FRET-Transfereffizienz, Abschnitt E) | WP; Sk 96 | gesperrt; Geltungsbereich OS, 2026-11-24 |
| Carnot cycle, Carnot limit | Carnot-Prozess, Carnot-Wirkungsgrad | | | WP; Sk 26 | gesperrt |
| refrigerator | Kältemaschine; für das Gerät Kühlschrank | | | WP | gesperrt |
| heat pump | Wärmepumpe | | | WP | gesperrt |
| coefficient of performance | Leistungszahl | f. | | WP ✓ | gesperrt |
| Kelvin statement, Clausius statement | Formulierung von Kelvin, Formulierung von Clausius | | | WP | gesperrt |
| Clausius inequality | Clausius-Ungleichung | | | Bielefeld | gesperrt |
| third law of thermodynamics | dritter Hauptsatz der Thermodynamik | | einmal: „(Nernstsches Wärmetheorem)" | WP | gesperrt |
| perfect crystal | idealer Kristall | | nicht: perfekter Kristall | WP Dritter Hauptsatz; FR | gesperrt |
| absolute entropy | absolute Entropie | | „third-law entropy" umschreiben | TUC1 | gesperrt |
| Debye T³ law | Debyesches T³-Gesetz | | | WP Debye-Modell | gesperrt |
| standard molar entropy | molare Standardentropie | | | WP Standardentropie | gesperrt |
| residual entropy | Nullpunktsentropie | f. | einmal: „(Restentropie)" | WP ✓ (Restentropie fehlt ✓); Kiel: Restentropie | gesperrt |
| standard reaction entropy | Standardreaktionsentropie | | | Std | gesperrt |

### Kapitel 5 Freie Energien (Begriffe mit G und A siehe Abschnitt A, OS 2)

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| Legendre transform | Legendre-Transformation | | | WP | gesperrt |
| maximum work | maximale Arbeit | | | Sk 4 | gesperrt |
| non-expansion work | Nicht-Volumenarbeit | f. | nicht: Nutzarbeit (Technik: andere Bedeutung) | kein Skriptbeleg; WP Volumenarbeit ✓ | gesperrt (OS 2026-11-22, Punkt 25) |
| fundamental equation | Fundamentalgleichung | | | FR; TUC1 | gesperrt |
| natural variables | natürliche Variablen | | | WP Gibbs-Energie ✓ | gesperrt |
| Maxwell relations | Maxwell-Beziehungen | | nicht: Maxwell-Relationen | WP-Titel Maxwell-Beziehung | gesperrt |
| thermodynamic equation of state | thermodynamische Zustandsgleichung | | | Std | gesperrt |
| Gibbs–Helmholtz equation | Gibbs-Helmholtz-Gleichung | | | WP | gesperrt |
| fugacity, fugacity coefficient | Fugazität, Fugazitätskoeffizient | f. | | WP; TUC1 18 | gesperrt |
| trapezoid rule | Trapezregel | | | Bochum | gesperrt |

### Kapitel 6 Phasen

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| phase, phase transition | Phase, Phasenübergang | | einmal: „(Phasenumwandlung)" | WP; Sk 21:18 | gesperrt |
| polymorphs | Modifikationen | f. | einmal: „(Polymorphe)" | Sk 6 | gesperrt |
| phase diagram | Phasendiagramm | | | WP; Sk 71 | gesperrt |
| phase boundary (line in a diagram) | Phasengrenzlinie | f. | einmal: „(Koexistenzlinie)"; nicht: Phasengrenze (= Grenzfläche) | RO; TUC1 | gesperrt |
| melting, vapor, sublimation curve | Schmelzkurve, Dampfdruckkurve, Sublimationskurve | | | LMU-Übung | gesperrt |
| normal boiling point, standard boiling point | Normalsiedepunkt, Standardsiedepunkt | | | WP→Siedepunkt ✓ | gesperrt |
| triple point | Tripelpunkt | | | WP; Sk 31 | gesperrt |
| supercritical fluid | überkritisches Fluid | n. | nicht: überkritische Flüssigkeit | WP; RO | gesperrt |
| metastable | metastabil | | | WP | gesperrt |
| Clapeyron, Clausius–Clapeyron equation | Clapeyron-Gleichung, Clausius-Clapeyron-Gleichung | | | WP; Sk | gesperrt |
| first-, second-order, continuous transition | Phasenübergang erster, zweiter Ordnung, kontinuierlicher Phasenübergang | | | WP | gesperrt |
| sublimation pressure | Sublimationsdruck | | | RO 7 | gesperrt |
| surface tension | Oberflächenspannung | | | WP | gesperrt |
| Laplace equation, Laplace pressure | Young-Laplace-Gleichung, Laplace-Druck | | einmal: „(Kapillardruck)" | WP | gesperrt |
| capillary rise, depression | kapillarer Anstieg, Kapillardepression | | einmal: „(Kapillaraszension)" | WP Kapillareffekt | gesperrt |
| contact angle | Kontaktwinkel | | einmal: „(Randwinkel)" | WP | gesperrt |
| Kelvin equation | Kelvin-Gleichung | | | WP | gesperrt |
| supersaturated, supersaturation | übersättigt, Übersättigung | | | WP | gesperrt |
| nucleation (homogeneous, heterogeneous) | (homogene, heterogene) Keimbildung | | einmal: „(Nukleation)" | WP | gesperrt |
| critical radius | kritischer Keimradius | | | WP Kelvingleichung, Keimbildung | gesperrt |

### Kapitel 7 Mischungen

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| partial molar volume, quantity | partielles molares Volumen, partielle molare Größe | | | FR; TUC1 24 | gesperrt |
| Gibbs–Duhem equation | Gibbs-Duhem-Gleichung | | | WP | gesperrt |
| entropy of mixing | Mischungsentropie | | | WP; Sk 40 | gesperrt |
| Raoult's law, Henry's law | Raoultsches Gesetz, Henry-Gesetz | | | WP | gesperrt |
| ideal solution, ideal-dilute solution | ideale Lösung, ideal verdünnte Lösung | | | WP; TUC1 | gesperrt |
| positive, negative deviation | positive, negative Abweichung (vom Raoultschen Gesetz) | | | Std | gesperrt |
| colligative properties | kolligative Eigenschaften | | | WP | gesperrt |
| boiling-point elevation, freezing-point depression | Siedepunktserhöhung, Gefrierpunktserniedrigung | | | WP; FR | gesperrt |
| ebullioscopic, cryoscopic constant | ebullioskopische, kryoskopische Konstante | | | WP ✓ | gesperrt |
| semipermeable membrane, osmotic pressure | semipermeable Membran, osmotischer Druck | | | WP | gesperrt |
| isotonic, reverse osmosis, dialysis | isoton, Umkehrosmose, Dialyse | | | WP | gesperrt |
| pressure–composition diagram | Dampfdruckdiagramm | | | FR 5 | gesperrt |
| tie line | Konode | f. | | WP ✓ | gesperrt |
| lever rule | Hebelgesetz | | | TUC1; ULM 15 | gesperrt |
| temperature–composition diagram | Siedediagramm | | Fest-flüssig: Schmelzdiagramm | FR; Jena | gesperrt |
| fractional distillation | fraktionierte Destillation | | einmal: „(Rektifikation)" | WP | gesperrt |
| theoretical plate | theoretischer Boden | m., Pl. Böden | einmal: „(Trennstufe)" | FU Berlin; Jena | gesperrt |
| azeotrope | Azeotrop | n. | | WP | gesperrt |
| partially miscible | begrenzt mischbar | | Bereich: Mischungslücke | Sk | gesperrt |
| critical solution temperature | kritische Lösungstemperatur | | | WP | gesperrt |
| liquidus, eutectic | Liquiduslinie, Eutektikum (eutektischer Punkt) | n. | | WP; RO | gesperrt |
| phase rule, component, degrees of freedom | Gibbssche Phasenregel, Komponente, Freiheitsgrade | | | WP; Sk | gesperrt |
| water activity | Wasseraktivität | | | WP | gesperrt |
| hypothetical ideal-dilute solution | hypothetische ideal verdünnte Lösung | | | ohne Quelle | gesperrt (schwacher Beleg) |
| mean activity coefficient | mittlerer Aktivitätskoeffizient | | | WP Debye-Hückel-Theorie | gesperrt |
| ionic strength | Ionenstärke | f. | | WP | gesperrt |
| ionic atmosphere | Ionenwolke | f. | nicht: Ionenatmosphäre (in WP nicht belegt) | WP Debye-Hückel-Theorie | gesperrt |
| Debye–Hückel limiting law | Debye-Hückel-Grenzgesetz | | | WP | gesperrt |
| ideal count (van 't Hoff factor) | ideale Zählung | | umschreiben, kein Begriff | – | gesperrt |

### Kapitel 8 Chemisches Gleichgewicht

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| heterogeneous equilibrium | heterogenes Gleichgewicht | | | Std | gesperrt |
| Le Chatelier's principle | Prinzip von Le Chatelier | | einmal: „(Prinzip vom kleinsten Zwang)" | WP→Prinzip vom kleinsten Zwang | gesperrt |
| acid ionization constant | Säurekonstante | f. | | WP ✓ | gesperrt |
| pH | pH-Wert | m. | | Std | gesperrt |
| ion product of water | Ionenprodukt des Wassers | | | WP ✓ | gesperrt |
| buffer | Puffer | m. | Pufferlösung | WP | gesperrt |
| Henderson–Hasselbalch equation | Henderson-Hasselbalch-Gleichung | | | WP | gesperrt |
| solubility product | Löslichkeitsprodukt | | | WP→Löslichkeit ✓ | gesperrt |
| salt effect | Salzeffekt | | | WP | gesperrt |
| common-ion effect | Effekt gleichioniger Zusätze | | | Lex („gleichioniger Zusatz") | gesperrt |
| biochemical standard state | biochemischer Standardzustand | | | FR 3 | gesperrt |
| exergonic, endergonic | exergon, endergon | | | WP | gesperrt |
| coupled reactions | gekoppelte Reaktionen | | | Std | gesperrt |
| extent-of-reaction table | Umsatztabelle | f. | | kein Beleg | gesperrt (schwacher Beleg) |
| simultaneous equilibria | gekoppelte Gleichgewichte | | | kein Beleg | gesperrt (schwacher Beleg) |
| Haber–Bosch process, ammonia synthesis | Haber-Bosch-Verfahren, Ammoniaksynthese | | | WP | gesperrt |
| recycle | Rückführung | f. | | Verfahrenstechnik | gesperrt |

### Kapitel 9 Elektrochemie

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| electrochemical cell, galvanic cell, electrolytic cell | elektrochemische Zelle, galvanische Zelle, Elektrolysezelle | | einmal: „(galvanisches Element)" | WP; KL | gesperrt |
| anode, cathode, salt bridge | Anode, Kathode, Salzbrücke | | | WP | gesperrt |
| electrolysis | Elektrolyse | | | WP | gesperrt |
| cell diagram | Zellschema | n. | | KL (WP fehlt ✓) | gesperrt (schwacher Beleg) |
| cell potential | Zellspannung | f. | einmal: „(elektromotorische Kraft, EMK)"; nicht: Zellpotential | WP Zellspannung ✓, Zellpotential fehlt ✓; Sk EMK 33 | gesperrt (OS 2026-11-22, Punkt 26) |
| standard cell potential | Standardzellspannung | | folgt OS 26 | KL | gesperrt (OS 2026-11-22, Punkt 26) |
| Faraday constant | Faraday-Konstante | | | WP | gesperrt |
| standard hydrogen electrode | Standardwasserstoffelektrode | | einmal: „(Normalwasserstoffelektrode)" | WP ✓ | gesperrt |
| standard electrode potential | Standardpotential | n. | | WP ✓ | gesperrt |
| reference electrode | Referenzelektrode | | | WP | gesperrt |
| electrochemical series | elektrochemische Spannungsreihe | | | WP ✓ | gesperrt |
| Nernst equation, Nernst slope | Nernst-Gleichung, Nernst-Steigung | | | WP | gesperrt |
| glass electrode, ion-selective electrode | Glaselektrode, ionenselektive Elektrode | | | WP | gesperrt |
| temperature coefficient | Temperaturkoeffizient | | | WP | gesperrt |
| capacity (of a cell, in A h) | Kapazität | | nicht mit der Kondensatorkapazität verwechseln | WP Akkumulator | gesperrt |
| primary cell, rechargeable cell, battery | Primärzelle, wiederaufladbare Zelle (Akkumulator), Batterie | | | WP | gesperrt |
| fuel cell, sacrificial anode, cathodic protection | Brennstoffzelle, Opferanode, kathodischer Korrosionsschutz | | | WP | gesperrt |
| concentration cell | Konzentrationselement | n. | | WP ✓ | gesperrt |
| membrane, equilibrium, resting, action potential | Membran-, Gleichgewichts-, Ruhe-, Aktionspotential | | | WP | gesperrt |
| Daniell cell | Daniell-Element | | | WP ✓ | gesperrt |
| positive / negative terminal; nominal voltage | Pluspol / Minuspol; Nennspannung | | | Lex | gesperrt |
| couple (redox) | Redoxpaar | | | LMU | gesperrt |

## C. Kapitel 10–12 (Kinetik) mit den Zeilen aus termbase_de.md, Teil B

Belege meist aus `research_p2.md` (acht Skripte gezählt: KIT, TUC, FR, SN, MZ, LMU, MB) und `checks/research_terms.md`.

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| rate of reaction | Reaktionsgeschwindigkeit | | nicht: Reaktionsrate | WP ✓; alle Skripte | gesperrt |
| rate of change | Änderungsrate | f. (die Rate) | nicht: Änderungsgeschwindigkeit | OS, 2026-11-23 (kürzer, besser) | gesperrt |
| initial rate | Anfangsgeschwindigkeit | | | WP; Sk | gesperrt |
| rate law | Geschwindigkeitsgesetz | n. | „Zeitgesetz" nur für die integrierte Form, einmal nennen | WP ✓; Sk | gesperrt |
| integrated rate law | integriertes Geschwindigkeitsgesetz | | | SN | gesperrt |
| rate constant | Geschwindigkeitskonstante | f. | nicht: Ratenkonstante, Geschwindigkeitskoeffizient | WP ✓; Sk 8+ | gesperrt (T3 erledigt) |
| order; partial order; overall order | Reaktionsordnung; partielle Ordnung; Gesamtordnung | | „Ordnung bezüglich A" | WP→Geschwindigkeitsgesetz ✓ | gesperrt |
| first-, second-, third-, zero-order | erster, zweiter, dritter, nullter Ordnung | | im Fließtext ausgeschrieben | Sk | gesperrt |
| pseudo-first-order | pseudo-erster Ordnung | | | WP; Sk | gesperrt |
| stopped-flow method | Stopped-Flow-Methode | | | WP ✓ | gesperrt |
| flash photolysis | Blitzlichtphotolyse | | | WP Reaktionskinetik; KIT | gesperrt |
| method of initial rates | Methode der Anfangsgeschwindigkeiten | | | WP; SN | gesperrt |
| isolation method | Isolationsmethode | | | TUC | gesperrt |
| half-life | Halbwertszeit | | | WP ✓ | gesperrt |
| elimination half-life | Eliminationshalbwertszeit | | | DocCheck | gesperrt |
| radiocarbon dating | Radiokarbonmethode | | | WP ✓ | gesperrt |
| relaxation, relaxation time | Relaxation, Relaxationszeit | | Methoden: Relaxationsverfahren | WP ✓ | gesperrt |
| temperature jump | Temperatursprung | | | TUC; WP Relaxationsmethode | gesperrt |
| consecutive reactions | Folgereaktionen | | einmal: „(konsekutive Reaktionen)" | WP ✓; Sk | gesperrt |
| intermediate | Zwischenprodukt | n. | nicht: Intermediat (organische Chemie) | Sk 21:7 | gesperrt |
| rate-determining step | geschwindigkeitsbestimmender Schritt | | | WP ✓ | gesperrt |
| Euler method, Euler step | Euler-Verfahren, Euler-Schritt | | nicht: Euler-Methode | WP ✓; TUC | gesperrt |
| Arrhenius equation | Arrhenius-Gleichung | | | WP ✓ | gesperrt |
| Arrhenius plot | Arrhenius-Diagramm | n. | einmal: „(auch Arrhenius-Plot)"; nicht: Arrhenius-Auftragung | TUC, Hamburg, Marburg; WP-Titel „Arrheniusgraph" ✓ | gesperrt |
| Arrhenius expression (evaluated) | (empfohlener) Arrhenius-Ausdruck | | folgt OS 14 | Nutzungstest 0 | gesperrt (OS 2026-11-22, Punkt 14) |
| activation energy | Aktivierungsenergie | | „Arrhenius-Aktivierungsenergie" nur zur Abgrenzung | WP ✓ | gesperrt |
| local activation energy | lokale Aktivierungsenergie | | nicht: scheinbare Aktivierungsenergie (anderer Begriff) | Nutzungstest 0; Vorschlag des Tests ist falsche Physik | gesperrt |
| forward / reverse activation energy | Aktivierungsenergie der Hinreaktion / der Rückreaktion | | | KIT; Std | gesperrt |
| forward / reverse reaction | Hinreaktion / Rückreaktion | | | Sk 6+ | gesperrt |
| pre-exponential factor | präexponentieller Faktor | | einmal: „(auch Frequenzfaktor genannt)"; nicht: Stoßfaktor | WP Arrhenius-Gleichung; Sk 6+ | gesperrt |
| exponential factor exp(−E_a/RT) | Exponentialfaktor | | nicht: Boltzmann-Faktor (der Test-Vorschlag verwischt die Begriffe) | Std | gesperrt |
| three-parameter expression | Drei-Parameter-Ausdruck | | | Nutzungstest 0 („modifizierte Arrhenius-Gleichung" nicht ergänzen) | gesperrt |
| barrier, energy barrier | Barriere, Energiebarriere | f. | | Sk; WP | gesperrt |
| top of the barrier | Maximum der Barriere | | nicht: Gipfel | OS-Einwand; research_terms | gesperrt |
| energy profile | Energieprofil | n. | Bildtitel „Energiediagramm" möglich | Sk 0; WP fehlt für alle drei ✓ | gesperrt (OS 2026-11-22, Punkt 29) |
| progress of the reaction (axis) | Reaktionsverlauf | | nicht: Reaktionsfortschritt; „Reaktionskoordinate" ab 11.1 | research_terms | gesperrt |
| elementary reaction, elementary step | Elementarreaktion, Elementarschritt | | einmal sagen, dass beides dasselbe meint; „einzelner Schritt" erlaubt | WP ✓; Sk | gesperrt |
| molecularity; uni-, bi-, termolecular | Molekularität; uni-, bi-, trimolekular | | nicht: termolekular | WP ✓; Sk | gesperrt |
| (reaction) mechanism | (Reaktions-)Mechanismus | | | Sk | gesperrt |
| pre-equilibrium; fast equilibrium | vorgelagertes Gleichgewicht; schnelles vorgelagertes Gleichgewicht | | nicht: Vorgleichgewicht | MB; WP Geschw.-best. Schritt | gesperrt |
| steady-state approximation | Quasistationaritätsprinzip (nach Bodenstein) | n. | „Quasistationaritätsnäherung" erlaubt, wo das Englische „approximation" betont | WP Bodensteinsches Q. ✓; Sk | gesperrt |
| steady state | stationärer Zustand | | quasistationär bei Zwischenprodukten | Lex | gesperrt |
| induction period | Induktionsperiode | | | Lex | gesperrt |
| chain reaction, chain carriers | Kettenreaktion, Kettenträger | | | WP ✓; KIT | gesperrt |
| third body (M) | Stoßpartner | m. | „dritter Stoßpartner" bei trimolekularer Rekombination | FR; TUC | gesperrt |
| initiation, propagation, inhibition, termination | Kettenstart, Kettenfortpflanzung, Inhibierung, Kettenabbruch | | nicht: Kettenwachstum (Polymerchemie) | WP Kettenreaktion; KIT | gesperrt |
| chain branching | Kettenverzweigung | | | WP | gesperrt |
| Lindemann–Hinshelwood mechanism | Lindemann-Hinshelwood-Mechanismus | | | WP Lindemann-Mechanismus ✓ | gesperrt |
| energized molecule A* | energiereiches Molekül A* | | nicht: angeregt (elektronisch), aktiviert (Komplex) | KIT, WP gemischt | gesperrt (schwacher Beleg) |
| falloff | Übergangsbereich | m. | einmal: „(Fall-off-Bereich, engl. *falloff*)" (OS: klingt besser) | WP Lindemann (Bildunterschrift); Lex | gesperrt (OS 2026-11-22, Punkt 28) |
| high-pressure limit | Hochdruckgrenzfall; der Wert k∞: Hochdruckgrenzwert | | | Dissertationen KIT („Hochdruckgrenzwert") | gesperrt, ergänzt H5 |
| radical recombination | Radikalrekombination | | | Std (Testflagge war Fehlalarm) | gesperrt |
| association, dissociation | Assoziation, Dissoziation | | | Std | gesperrt |
| flow tube | Strömungsrohr | n. | | (k); WP fehlt ✓ | gesperrt (schwacher Beleg) |
| collision theory | Stoßtheorie | | nicht: Kollisionstheorie | WP ✓ | gesperrt |
| collision, encounter | Stoß, Zusammentreffen | | | Sk | gesperrt |
| energetic collisions | energiereiche Stöße | | nicht: energetische | Std | gesperrt |
| line of centers | Verbindungslinie der Mittelpunkte | | | Std | gesperrt |
| steric factor | sterischer Faktor | | | WP Stoßtheorie; Sk | gesperrt |
| potential-energy surface | Potentialfläche | f. | einmal: „(Potentialhyperfläche)" | WP Potentialhyperfläche ✓; HU Berlin | gesperrt |
| reaction coordinate | Reaktionskoordinate | | | WP ✓ | gesperrt |
| activated complex | Übergangszustand | m. | einmal: „(aktivierter Komplex, ältere Bezeichnung)" | WP ✓ (Aktivierter Komplex→Theorie des Übergangszustandes); TUC „veraltet" | gesperrt |
| Eyring equation | Eyring-Gleichung | | | WP→Theorie des Übergangszustandes ✓ | gesperrt |
| enthalpy, entropy of activation | Aktivierungsenthalpie, Aktivierungsentropie | | | MB | gesperrt |
| solvent cage | Lösungsmittelkäfig | m. | Phänomen: Käfigeffekt | Lex | gesperrt |
| diffusion control; diffusion-controlled | Diffusionskontrolle; diffusionskontrolliert | | | Lex; WP | gesperrt |
| encounter-limited reaction | diffusionskontrollierte Reaktion | | keinen neuen Begriff erfinden | Buch sagt: derselbe Fall | gesperrt |
| catalyst; homogeneous, heterogeneous catalysis | Katalysator; homogene, heterogene Katalyse | m., Pl. Katalysatoren | | WP ✓ | gesperrt |
| adsorption, desorption | Adsorption, Desorption | | | Sk | gesperrt |
| fractional coverage | Bedeckungsgrad | m. | | FR; WP Sorptionsisotherme | gesperrt |
| Langmuir isotherm | Langmuir-Isotherme | | | WP→Sorptionsisotherme ✓ | gesperrt |
| enzyme, substrate, active site | Enzym, Substrat, aktives Zentrum | n., n., n. | | WP ✓ | gesperrt |
| Michaelis–Menten mechanism | Michaelis-Menten-Mechanismus | | | WP Michaelis-Menten-Theorie ✓ | gesperrt |
| Michaelis constant | Michaelis-Konstante | | | WP→Michaelis-Menten-Theorie ✓ | gesperrt |
| turnover number | Wechselzahl | f. | nicht: Umsatzzahl (TON, andere Bedeutung) | WP ✓; KIT, LMU | gesperrt |
| specificity constant | Spezifitätskonstante | f. | einmal: „(katalytische Effizienz)" wie im Englischen | MZ; WP Katalytische Effizienz ✓ | gesperrt |
| catalytic proficiency | katalytische Leistungsfähigkeit | f. | beim ersten Mal erklären; die Form des Texts (11.2), mit „(engl. *catalytic proficiency*)" | kein deutscher Beleg; OS, 2026-11-24 | gesperrt (OS, 2026-11-24) |
| double-reciprocal plot | Lineweaver-Burk-Diagramm | n. | einmal: „(doppelt-reziproke Auftragung)" | WP→Enzymkinetik ✓ | gesperrt |
| competitive inhibition | kompetitive Hemmung | | | WP ✓ | gesperrt |
| inhibition constant | Inhibitorkonstante | f. | | LMU | gesperrt |
| oscillating reaction | oszillierende Reaktion | | | WP ✓ | gesperrt |
| far from equilibrium | fern vom Gleichgewicht | | | WP (Zusammenfassung) | gesperrt |
| autocatalysis; positive, negative feedback | Autokatalyse; positive, negative Rückkopplung | | | WP ✓ | gesperrt |
| Lotka–Volterra model | Lotka-Volterra-Modell | | | Halle | gesperrt |
| phase plane, phase portrait | Phasenebene, Phasenporträt | | | Halle | gesperrt |
| Brusselator, Oregonator | Brüsselator, Oregonator | | | WP ✓ | gesperrt |
| limit cycle | Grenzzyklus | | | WP ✓ | gesperrt |
| Belousov–Zhabotinsky reaction | Belousov-Zhabotinsky-Reaktion | | „BZ-Reaktion" | WP ✓ | gesperrt |
| FKN mechanism | FKN-Mechanismus | | einmal ausschreiben | kein Beleg | gesperrt |
| critical bromide concentration | kritische Bromidkonzentration | | | Std | gesperrt |
| target pattern, spiral wave | Zielscheibenmuster, Spiralwelle | | | Oldenburg; Würzburg | gesperrt |
| self-diffusion | Selbstdiffusion | | | TUC | gesperrt |
| flux (J) | Teilchenstromdichte (bei Stoffmengen: Stoffmengenstromdichte) | f. | „Fluss" allein vermeiden (= pro Zeit, nicht pro Fläche); heat flux: Wärmestromdichte | WP Teilchenstromdichte ✓ | gesperrt |
| diffusion coefficient | Diffusionskoeffizient | | | WP ✓ | gesperrt |
| Fick's first, second law | erstes, zweites Ficksches Gesetz | | | TUC 28 | gesperrt |
| gradient | Gradient; Konzentrationsgradient | | | TUC | gesperrt |
| viscosity, kinematic viscosity | Viskosität, kinematische Viskosität | | | WP ✓ | gesperrt |
| thermal conductivity | Wärmeleitfähigkeit | | | WP ✓ | gesperrt |
| transport properties | Transportkoeffizienten | m. | | WP Transportkoeffizient ✓ | gesperrt |
| random walk | Irrfahrt | f. | nicht: Irrflug | WP ✓ (Zufallsbewegung→) | gesperrt |
| mean square displacement | mittlere quadratische Verschiebung | | | WP-Titel ✓ (Mittleres Verschiebungsquadrat→) | gesperrt |
| Stokes–Einstein relation | Stokes-Einstein-Beziehung | | | WP→Einstein-Smoluchowski-Beziehung ✓ | gesperrt |
| hydrodynamic radius | hydrodynamischer Radius | | | WP ✓ | gesperrt |
| Maxwell–Boltzmann tail | Ausläufer der Verteilung | | „hochenergetischer Teil" erlaubt | Nutzungstest 0 (Bildwort, kein Begriff) | gesperrt |
| hydroxyl radical, methane | Hydroxylradikal, Methan | | | Std | gesperrt |
| nitric oxide, nitrogen dioxide | Stickstoffmonoxid, Stickstoffdioxid | | nicht: Stickoxid | Schülerlexikon | gesperrt |
| dinitrogen tetroxide, pentoxide; nitrate radical | Distickstofftetroxid, Distickstoffpentoxid; Nitratradikal | | | Std | gesperrt |
| ozone; troposphere, upper troposphere | Ozon; Troposphäre, obere Troposphäre | | | Std | gesperrt |
| parcel of air | Luftpaket | | | Meteorologie | gesperrt |
| air quality; ice bath; flame | Luftqualität; Eisbad; Flamme | | | Std | gesperrt |
| van 't Hoff equation | Van-’t-Hoff-Gleichung | | | Duden | gesperrt |
| general chemistry | allgemeine Chemie (Grundvorlesung) | | | Std | gesperrt |
| consistency check | Konsistenzprüfung | | | Std | gesperrt |
| nominal temperature | Solltemperatur | | nicht: nominelle Temperatur | Sprachprüfer L9 | gesperrt |
| paired points | die beiden Punkte eines Paares | | nicht: gepaarte Punkte | Sprachprüfer | gesperrt |
| (H atom) pulled off | (ein H-Atom) abstrahieren | | einmal möglich: „H-Abstraktion"; nicht: entreißen | Std | gesperrt |
| inverse variance | Kehrwert der Varianz | | | HU Berlin | gesperrt |
| inverse temperature | inverse Temperatur | | einmal: „(Kehrwert der Temperatur)" | Std | gesperrt |
| measurement; scatter; extrapolation | Messung; Streuung; Extrapolation | | | Std | gesperrt |
| instead of; over a common denominator | anstelle von; auf den gemeinsamen Nenner gebracht | | | Sprachprüfer | gesperrt |

## D. Kapitel 13–20 (Quantenmechanik)

Belege aus `research_p3.md`; dort ist etwa die Hälfte der Zeilen „(k)". Die tragenden Begriffe hat der Entscheider an der
Wikipedia nachgeprüft (✓). Die übrigen „(k)"-Zeilen sind Standardwörter der Physik, deren Form nicht strittig ist.

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| wavelength, amplitude, frequency | Wellenlänge, Amplitude, Frequenz | f. | | (k) | gesperrt |
| period | Periodendauer | f. | nicht „Periode" allein für die Zeit | (k) | gesperrt |
| angular wavenumber | Kreiswellenzahl | f. | nie „Wellenzahl" (das ist ν̃) | WP→Wellenvektor ✓ | gesperrt |
| angular frequency | Kreisfrequenz | f. | | (k) | gesperrt |
| traveling wave, standing wave, plane wave | laufende Welle, stehende Welle, ebene Welle | | | (k) | gesperrt |
| wavenumber | Wellenzahl | f. | | Clausthal | gesperrt |
| superposition, interference | Überlagerung (Superposition), Interferenz | | | (k) | gesperrt |
| path difference | Gangunterschied | m. | | (k) | gesperrt |
| node, nodes | Knoten | m., Pl. Knoten | | (k) | gesperrt |
| electromagnetic spectrum | elektromagnetisches Spektrum | | | (k) | gesperrt |
| blackbody, blackbody radiation | schwarzer Körper, Schwarzkörperstrahlung | | einmal: „(Hohlraumstrahlung)" | WP Schwarzer Körper | gesperrt |
| equipartition of energy; equipartition theorem | Gleichverteilungssatz | m. | einmal: „(Äquipartitionstheorem)" | WP ✓ | gesperrt |
| Rayleigh–Jeans law | Rayleigh-Jeans-Gesetz | | | WP | gesperrt |
| quantum, quantization | Quant, Quantisierung | n., Pl. Quanten | nicht: Quantelung (außer Richtungsquantelung) | (k) | gesperrt |
| Planck distribution | Plancksches Strahlungsgesetz | | „Planck-Verteilung" für die Verteilung selbst | WP Schwarzer Körper | gesperrt |
| Wien's displacement law | Wiensches Verschiebungsgesetz | | | WP | gesperrt |
| Stefan–Boltzmann law | Stefan-Boltzmann-Gesetz | n. | | WP (k) | neu v2.1 (2026-11-24, Standardform; Abschnitt 13.2) |
| Stefan–Boltzmann constant | Stefan-Boltzmann-Konstante | f. | | WP (k) | neu v2.1 (2026-11-24, Standardform; Abschnitt 13.2) |
| effective temperature | Effektivtemperatur | f. | | WP | gesperrt |
| cosmic microwave background | kosmische Hintergrundstrahlung | | | WP | gesperrt |
| photoelectric effect | photoelektrischer Effekt | | einmal: „(Photoeffekt)" | WP ✓ | gesperrt |
| threshold frequency | Grenzfrequenz | f. | | (k); WP ✓ (Artikel allgemein) | gesperrt |
| stopping potential | Gegenspannung | | | (k) | gesperrt |
| photon | Photon | n., Pl. Photonen | | (k) | gesperrt |
| reduced Planck constant | reduzierte Planck-Konstante | | „ħ, gelesen ‚h quer'" | (k) | gesperrt |
| work function | Austrittsarbeit | f. | | (k) | gesperrt |
| line, emission, absorption spectrum | Linien-, Emissions-, Absorptionsspektrum | n. | | (k) | gesperrt |
| series limit | Seriengrenze | | | (k) | gesperrt |
| energy level(s) | Energieniveau(s) | n. | nicht: Level | (k) | gesperrt |
| Dulong–Petit law | Dulong-Petit-Gesetz | | | WP | gesperrt |
| Einstein model, Einstein temperature, Einstein solid | Einstein-Modell, Einstein-Temperatur, Einstein-Festkörper | | | (k) | gesperrt |
| de Broglie relation, wavelength | De-Broglie-Beziehung, De-Broglie-Wellenlänge | | | WP | gesperrt |
| diffraction, electron diffraction | Beugung, Elektronenbeugung | | | (k) | gesperrt |
| double slit, fringes | Doppelspalt, Interferenzstreifen | | | (k) | gesperrt |
| wave–particle duality | Welle-Teilchen-Dualismus | m. | | (k) | gesperrt |
| complementarity | Komplementarität | | | (k) | gesperrt |
| potential energy | potentielle Energie | | | (k) | gesperrt |
| wavefunction | Wellenfunktion | f. | | WP | gesperrt |
| (time-independent, time-dependent) Schrödinger equation | (zeitunabhängige, zeitabhängige) Schrödinger-Gleichung | | | (k) | gesperrt |
| Hamiltonian | Hamilton-Operator | m. | nicht: Hamiltonian | WP-Titel Hamiltonoperator ✓ (Bindestrich nach stil_de §2) | gesperrt |
| imaginary unit, complex number, complex plane | imaginäre Einheit, komplexe Zahl, komplexe Ebene | | | (k) | gesperrt |
| real part, imaginary part | Realteil, Imaginärteil | m. | | (k) | gesperrt |
| complex conjugate | konjugiert komplexe Zahl | | Adjektiv „komplex konjugiert" | (k) | gesperrt |
| modulus | Betrag | m. | nicht: Modul | (k) | gesperrt |
| Euler's formula | Eulersche Formel | | | (k) | gesperrt |
| free particle; stationary state | freies Teilchen; stationärer Zustand | | | WP | gesperrt |
| Born interpretation | Bornsche Wahrscheinlichkeitsinterpretation | | | (k) | gesperrt |
| probability density | Wahrscheinlichkeitsdichte | | | WP | gesperrt |
| normalized; normalization constant | normiert; Normierungskonstante | | nicht: normalisiert | WP | gesperrt |
| square-integrable | quadratintegrabel | | | (k) | gesperrt |
| wave packet | Wellenpaket | n. | | WP | gesperrt |
| Copenhagen interpretation | Kopenhagener Deutung | | | WP | gesperrt |
| observable | Observable | f. | einmal: „(messbare Größe)" | (k) | gesperrt |
| operator; position, momentum operator; linear operator | Operator; Orts-, Impulsoperator; linearer Operator | m., Pl. Operatoren | | (k) | gesperrt |
| eigenvalue equation, eigenfunction, eigenvalue, eigenstate | Eigenwertgleichung, Eigenfunktion, Eigenwert, Eigenzustand | | | (k) | gesperrt |
| Hermitian | hermitesch | | | (k) | gesperrt |
| orthogonal, orthonormal | orthogonal, orthonormal | | | (k) | gesperrt |
| expectation value | Erwartungswert | m. | | WP | gesperrt |
| commutator, commute | Kommutator, kommutieren | | | (k) | gesperrt |
| spread (ΔA) | Unschärfe | f. | definiert als Standardabweichung; Orts-, Impulsunschärfe | WP Heisenbergsche Unschärferelation ✓ | gesperrt |
| Heisenberg uncertainty principle | Heisenbergsche Unschärferelation | | | WP ✓ | gesperrt |
| postulates | Postulate | n. | | (k) | gesperrt |
| Dirac notation; bra, ket, bracket | Dirac-Notation; Bra-Vektor, Ket-Vektor, Bra-Ket | m. (der Bra, der Ket) | Wortspiel „bracket" auf Deutsch erklären, nicht nachbilden | WP | gesperrt |
| Hilbert space | Hilbert-Raum | m. | | WP Hilbertraum (Bindestrich nach stil_de §2) | gesperrt |
| particle in a box | Teilchen im Kasten | | einmal: „(Potentialtopf)" | WP ✓; Lex; Clausthal | gesperrt |
| boundary condition; quantum number | Randbedingung; Quantenzahl | | | WP | gesperrt |
| zero-point energy | Nullpunktsenergie | f. | | WP ✓ | gesperrt |
| correspondence principle | Korrespondenzprinzip | | | (k) | gesperrt |
| free-electron model | Modell der freien Elektronen | n. | einmal: „(Elektronengasmodell, FEMO)" | kein fester Name gefunden | gesperrt (schwacher Beleg) |
| confinement energy | Einschlussenergie | | | (k) | gesperrt (schwacher Beleg) |
| HOMO, LUMO | HOMO, LUMO | n. | einmal ausschreiben: höchstes besetztes / niedrigstes unbesetztes Molekülorbital | Frankfurt, HU Berlin | gesperrt |
| HOMO–LUMO gap | HOMO-LUMO-Abstand | m. | nicht: Gap | (k) | gesperrt |
| separation of variables | Separation der Variablen | | „Trennung der Variablen" in Mathe-Kästen erlaubt | WP | gesperrt |
| degenerate, degeneracy | entartet, Entartung | | | WP | gesperrt |
| quantum dot | Quantenpunkt | m. | | WP ✓ | gesperrt |
| effective mass | effektive Masse | | | (k) | gesperrt |
| classically forbidden region | klassisch verbotener Bereich | | | (k) | gesperrt |
| tunneling | Tunneleffekt | m. | Verb „tunneln" | WP ✓ | gesperrt |
| scanning tunneling microscope | Rastertunnelmikroskop | n. | | WP ✓ | gesperrt |
| kinetic isotope effect | kinetischer Isotopeneffekt | | | WP→Isotopeneffekt ✓ | gesperrt |
| quantum corral | Quantum Corral | m. | beim ersten Mal erklären | kein deutscher Beleg | gesperrt (schwacher Beleg) |
| Hooke's law; force constant | Hookesches Gesetz; Kraftkonstante | | nicht: Federkonstante für Bindungen | (k) | gesperrt |
| turning point (classical) | (klassischer) Umkehrpunkt | m. | nicht: Wendepunkt | (k) | gesperrt |
| restoring force | Rückstellkraft | | | (k) | gesperrt |
| harmonic oscillator; reduced mass | harmonischer Oszillator; reduzierte Masse | | | WP ✓ | gesperrt |
| Hermite polynomials | Hermite-Polynome | | | (k) | gesperrt |
| bottom of the well; well depth | Boden der Potentialmulde; Potentialtiefe | | | Dortmund | gesperrt |
| angular velocity, angular momentum, torque | Winkelgeschwindigkeit, Drehimpuls, Drehmoment | | | (k) | gesperrt |
| moment of inertia | Trägheitsmoment | n. | | WP ✓ | gesperrt |
| particle on a ring, on a sphere | Teilchen auf einem Ring, auf einer Kugel | | | (k) | gesperrt |
| cyclic boundary condition | periodische Randbedingung | | | (k) | gesperrt |
| ring current | Ringstrom | | | (k) | gesperrt |
| vector; cross product; right-hand rule | Vektor; Kreuzprodukt; Rechte-Hand-Regel | | | (k) | gesperrt |
| dot product | Skalarprodukt | | nicht: Punktprodukt | Std | gesperrt |
| vector model; space quantization | Vektormodell; Richtungsquantelung | | | WP Richtungsquantelung | gesperrt |
| spherical polar coordinates; volume element | Kugelkoordinaten; Volumenelement | | | (k) | gesperrt |
| spherical harmonics | Kugelflächenfunktionen | f. | | WP ✓ | gesperrt |
| angular node, radial node | Winkelknoten, Radialknoten | m. | Knotenfläche, Knotenebene je nach Form | (k) | gesperrt |
| rigid rotor | starrer Rotor | m. | einmal: „(starrer Rotator)" | WP-Titel Starrer Rotator ✓, „Rotor" fehlt ✓; Chemie-Skripte (k) | gesperrt (OS 2026-11-22, Punkt 21) |
| rotational quantum number | Rotationsquantenzahl | | | WP | gesperrt |
| hydrogenic | wasserstoffähnlich | | | (k) | gesperrt |
| Coulomb potential; radial equation; effective potential | Coulomb-Potential; Radialgleichung; effektives Potential | | | (k) | gesperrt |
| Bohr radius; Rydberg constant; hartree | Bohrscher Radius; Rydberg-Konstante; Hartree | n. (das Hartree) | | WP ✓ | gesperrt |
| ionization energy | Ionisierungsenergie | f. | nicht: Ionisationspotential | (k) | gesperrt |
| Lyman, Balmer series | Lyman-, Balmer-Serie | | | (k) | gesperrt |
| radial distribution function; most probable radius | radiale Verteilungsfunktion; wahrscheinlichster Radius | | | (k) | gesperrt |
| atomic orbital | Atomorbital | n., Pl. Orbitale | | WP ✓ | gesperrt |
| principal, orbital angular momentum, magnetic quantum number | Haupt-, Bahndrehimpuls-, Magnetquantenzahl | | einmal: „(Nebenquantenzahl)" | WP Atomorbital | gesperrt |
| shell, subshell | Schale, Unterschale | | | WP | gesperrt |
| Rydberg atoms | Rydberg-Atome | | | (k) | gesperrt |
| core (ion left by the outer electron, e.g. the carbon core C⁺) | Ionenrumpf | m. | „der Ionenrumpf C⁺“; nicht: Kohlenstoffrumpf | OS, 2026-11-23 | gesperrt |
| real orbitals | reelle Orbitale | | nicht: reale | (k) | gesperrt |
| boundary surface | Isofläche | f. | | WP Isofläche ✓, Atomorbital | gesperrt (schwacher Beleg); bleibt (OS, 2026-11-24) |
| contour lines | Höhenlinien | | | Std | gesperrt |
| Stern–Gerlach experiment | Stern-Gerlach-Versuch | | | (k) | gesperrt |
| electron spin; spin quantum number; spin magnetic quantum number | Elektronenspin; Spinquantenzahl; magnetische Spinquantenzahl | | | WP | gesperrt |
| Bohr magneton; electron g-factor | Bohrsches Magneton; g-Faktor des Elektrons | | | WP ✓ | gesperrt |
| normal Zeeman effect | normaler Zeeman-Effekt | m. | | WP Zeeman-Effekt (k) | neu v2.1 (2026-11-24, Standardform; Abschnitt 17.3) |
| anomalous Zeeman effect | anomaler Zeeman-Effekt | m. | | WP Zeeman-Effekt (k) | neu v2.1 (2026-11-24, Standardform; Abschnitt 17.3) |
| spin–orbit coupling; spin–orbit constant | Spin-Bahn-Kopplung; Spin-Bahn-Konstante | | nicht: Spin-Orbit | WP ✓ | gesperrt |
| total angular momentum quantum number | Gesamtdrehimpulsquantenzahl | | | WP Termsymbol | gesperrt |
| term symbol; term; level | Termsymbol; Term; Niveau | | | WP ✓ | gesperrt |
| fine structure; fine-structure constant | Feinstruktur; Feinstrukturkonstante | | | (k) | gesperrt |
| parity; selection rule | Parität; Auswahlregel | | | (k) | gesperrt |
| trial function | Testfunktion | f. | einmal: „(auch Probefunktion)" (OS hat „Testfunktion" gelernt) | Bielefeld; HU Berlin: Testfunktion; WP fehlt ✓ | gesperrt (OS 2026-11-22, Punkt 23) |
| variation principle; upper bound; variational parameter | Variationsprinzip; obere Schranke; Variationsparameter | | | WP→Variationsrechnung ✓; Bielefeld | gesperrt |
| linear trial function | lineare Testfunktion | | folgt OS 23 | (k) | gesperrt (OS 2026-11-22, Punkt 23) |
| secular equations, secular determinant | Säkulargleichungen, Säkulardeterminante | | | Frankfurt | gesperrt |
| perturbation, perturbation theory; first-, second-order correction | Störung, Störungstheorie; Korrektur erster, zweiter Ordnung | | | (k) | gesperrt |
| orbital approximation | Orbitalnäherung | | | (k) | gesperrt |
| effective nuclear charge; shielding; penetration | effektive Kernladung; Abschirmung; Durchdringung | | | WP→Kernladung ✓ | gesperrt |
| indistinguishable particles | ununterscheidbare Teilchen | | | Bielefeld | gesperrt |
| antisymmetric wavefunction; spin functions; spin–orbital | antisymmetrische Wellenfunktion; Spinfunktionen; Spinorbital | | | Freiburg; Frankfurt | gesperrt |
| Slater determinant | Slater-Determinante | | | WP ✓ | gesperrt |
| Pauli exclusion principle | Pauli-Prinzip | n. | | WP ✓ | gesperrt |
| exchange | Austausch | m. | | Bielefeld | gesperrt |
| building-up principle | Aufbauprinzip | | | WP ✓ | gesperrt |
| electron configuration; valence electrons | Elektronenkonfiguration; Valenzelektronen | | | WP ✓ | gesperrt |
| relativistic effects | relativistische Effekte | | | (k) | gesperrt |
| Russell–Saunders coupling | Russell-Saunders-Kopplung | | einmal: „(LS-Kopplung)" | WP→Spin-Bahn-Kopplung#LS-Kopplung ✓ | gesperrt |
| total orbital angular momentum, total spin quantum number | Gesamtbahndrehimpulsquantenzahl, Gesamtspinquantenzahl | | | WP Termsymbol | gesperrt |
| multiplicity; singlet, triplet | Multiplizität; Singulett, Triplett | n. | | WP | gesperrt |
| Hund's rules | Hundsche Regeln | | | WP ✓ | gesperrt |
| interval rule | Landésche Intervallregel | | | WP-Titel | gesperrt |
| intercombination line | Interkombinationslinie | f. | | (k); WP fehlt ✓ | gesperrt (schwacher Beleg) |
| atomic emission, absorption spectrometry | Atomemissions-, Atomabsorptionsspektrometrie | | | (k) | gesperrt |
| potential-energy curve | Potentialkurve | | | WP Born-Oppenheimer-Näherung | gesperrt |
| Born–Oppenheimer approximation | Born-Oppenheimer-Näherung | | | WP ✓ | gesperrt |
| equilibrium bond length; bond length | Gleichgewichtsbindungslänge; Bindungslänge | | einmal: „(Gleichgewichtsabstand)" | (k) | gesperrt |
| dissociation energy | Dissoziationsenergie | | | WP | gesperrt |
| valence-bond theory | Valenzbindungstheorie (VB-Theorie) | | | WP ✓ | gesperrt |
| spin pairing | Spinpaarung | | | (k); WP: Spinkopplung | gesperrt |
| ionic structures | ionische Grenzstrukturen | | | WP | gesperrt |
| resonance (valence bond) | Resonanz | f. | einmal: „(in der organischen Chemie Mesomerie)" | WP Resonanz (Chemie)→Mesomerie ✓; Buch nur 3 Stellen | gesperrt |
| hybridization, hybrid orbitals | Hybridisierung, Hybridorbitale | | | WP | gesperrt |
| linear combination of atomic orbitals (LCAO) | Linearkombination von Atomorbitalen (LCAO) | | | HU Berlin | gesperrt |
| molecular orbital | Molekülorbital | n. | | WP→Molekülorbitaltheorie ✓ | gesperrt |
| overlap integral, Coulomb integral, resonance integral | Überlappungsintegral, Coulomb-Integral, Resonanzintegral | n. | | WP Überlappungsintegral ✓; Hückel-Näherung | gesperrt |
| bonding, antibonding orbital; nodal plane | bindendes, antibindendes Orbital; Knotenebene | | | WP | gesperrt |
| s–p mixing | s-p-Mischung | | nicht: Hybridisierung | (k) | gesperrt |
| bond order | Bindungsordnung | | | (k) | gesperrt |
| heteronuclear diatomic molecule | heteronukleares zweiatomiges Molekül | | | (k) | gesperrt |
| electron affinity; electronegativity; Mulliken electronegativity | Elektronenaffinität; Elektronegativität; Mulliken-Elektronegativität | | | (k) | gesperrt |
| dipole moment; partial charges; debye | Dipolmoment; Partialladungen; Debye | n. | | (k) | gesperrt |
| ionic limit; percent ionic character | ionischer Grenzfall; prozentualer Ionencharakter | | | (k) | gesperrt |
| delocalized, localized orbitals | delokalisierte, lokalisierte Orbitale | | | (k) | gesperrt |
| s character | s-Charakter | m. | | (k) | gesperrt |
| lone pair; unpaired electron; parallel spins | freies Elektronenpaar; ungepaartes Elektron; parallele Spins | | in knappen Bildbeschriftungen „freies Paar"; Alternativtexte und ausführliche Beschreibungen immer „freies Elektronenpaar" (OS, 2026-11-24) | Freiburg | gesperrt |
| Lewis structure | Lewis-Formel | | | Std | gesperrt |
| rabbit ears (lone pairs) | Hasenohren | | | kein Beleg | gesperrt (schwacher Beleg) |
| Walsh diagram | Walsh-Diagramm | | | (k) | gesperrt |
| Hückel method | Hückel-Methode | f. | einmal: „(HMO-Methode)" | WP-Titel Hückel-Näherung ✓ („Hückel-Molekülorbital-Methode") | gesperrt |
| matrix, eigenvector, characteristic equation | Matrix (Pl. Matrizen), Eigenvektor, charakteristische Gleichung | | | (k) | gesperrt |
| delocalization energy | Delokalisierungsenergie | f. | nicht: Delokalisationsenergie | Clausthal (andere Form) | gesperrt (schwacher Beleg) |
| 4n + 2 rule; aromatic, antiaromatic | Hückel-Regel; aromatisch, antiaromatisch | | | WP | gesperrt |
| Hartree–Fock method; mean field; orbital energy | Hartree-Fock-Methode; mittleres Feld; Orbitalenergie | | | WP ✓ | gesperrt |
| self-consistent field (SCF) | selbstkonsistentes Feld (SCF) | | | WP Hartree-Fock-Methode | gesperrt |
| basis functions, basis set; minimal basis set | Basisfunktionen, Basissatz; minimaler Basissatz | m. | | WP ✓ | gesperrt |
| Slater-type, Gaussian-type orbitals | Slater-Orbitale (STO), Gauß-Orbitale (GTO) | | | WP Basissatz | gesperrt |
| split-valence basis set; polarization, diffuse functions | Split-Valence-Basissatz; Polarisations-, diffuse Funktionen | | | WP Basissatz | gesperrt |
| Hartree–Fock limit | Hartree-Fock-Limit | n. | | WP | gesperrt |
| Koopmans' theorem | Koopmans-Theorem | | | WP ✓ | gesperrt |
| correlation energy | Korrelationsenergie | | | (k); WP fehlt ✓ | gesperrt |
| atomization energy | Atomisierungsenergie | | | (k) | gesperrt |
| Møller–Plesset perturbation theory; coupled cluster | Møller-Plesset-Störungstheorie; Coupled-Cluster-Methode | | | (k); WP fehlt ✓ | gesperrt |
| level of theory | Theorieniveau | n. | „auf CCSD(T)-Niveau" | kein Beleg; WP fehlt ✓ | gesperrt (OS 2026-11-22, Punkt 31) |
| electron density; density functional theory | Elektronendichte; Dichtefunktionaltheorie (DFT) | | | WP ✓ | gesperrt |
| exchange–correlation functional | Austausch-Korrelations-Funktional | n. | | WP DFT; HU Berlin | gesperrt |
| geometry optimization; harmonic frequency; scale factor | Geometrieoptimierung; harmonische Frequenz; Skalierungsfaktor | | | (k) | gesperrt |
| benchmark database | Referenzdatenbank | | | Std | gesperrt |

## E. Kapitel 21–27 (Spektroskopie, statistische Thermodynamik)

`research_p4-5.md` hat die Wikipedia-Titel aus dem Gedächtnis angegeben. Der Entscheider hat die tragenden Titel per API
geprüft (✓); dabei stellten sich mehrere als falsch heraus (Interkombination ist nur Weiterleitung auf „Intersystem
Crossing"; Absorbanz leitet auf „Extinktion (Optik)" weiter; „Zentrifugaldehnung", „Symmetrierasse", „Symmetriezahl",
„Rotationszustandssumme" haben keinen Artikel; Valenz-, Streck- und Deformationsschwingung leiten auf „Molekülschwingung").
Zeilen mit „Skript S…" stützen sich auf die freien Skripte der Recherche.

| Englisch | Deutsch (gesperrt) | Genus/Plural | Alternativen | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| symmetry operation, symmetry element | Symmetrieoperation, Symmetrieelement | | | Skript S2, S3 | gesperrt |
| identity | Identität | | | S3 | gesperrt |
| rotation axis, principal axis; n-fold axis | Drehachse, Hauptachse; n-zählige Achse | | nicht: n-fache Achse | S12 | gesperrt |
| mirror plane (horizontal, vertical) | (horizontale, vertikale) Spiegelebene | | | S13 | gesperrt |
| inversion, center of inversion | Inversion, Inversionszentrum | | einmal: „(Symmetriezentrum)" | S8 | gesperrt |
| improper rotation; improper axis | Drehspiegelung; Drehspiegelachse | | | S2, S12 | gesperrt |
| group, point group, order of a group | Gruppe, Punktgruppe, Ordnung der Gruppe | | | S1, S3 | gesperrt |
| chiral, enantiomers | chiral, Enantiomere | | | WP | gesperrt |
| matrix representative | Darstellungsmatrix | f. | | S3; WP→Abbildungsmatrix ✓ | gesperrt |
| basis, representation, character, class | Basis, Darstellung, Charakter, Klasse | | | S3 | gesperrt |
| (ir)reducible representation | (ir)reduzible Darstellung | | | S3 | gesperrt |
| symmetry species | Symmetrietyp | m. | einmal: „(auch Symmetrierasse)" (OS) | S1; WP fehlt ✓ | gesperrt (OS 2026-11-22, Punkt 30) |
| character table | Charaktertafel | | | S1; WP ✓ | gesperrt |
| totally symmetric | totalsymmetrisch | | | S1 | gesperrt |
| reduction formula; direct product | Reduktionsformel; direktes Produkt | | | S3 | gesperrt |
| symmetry-adapted linear combination (SALC) | symmetrieadaptierte Linearkombination (SALC) | | | S3 | gesperrt |
| normal mode | Normalschwingung | f. | | S1; WP Molekülschwingung ✓ | gesperrt |
| stretch (vibration); symmetric, antisymmetric stretch | Valenzschwingung; symmetrische, antisymmetrische Valenzschwingung | f. | einmal: „(Streckschwingung)"; nicht: asymmetrisch | WP Molekülschwingung ✓ (führt mit „Valenzschwingung", „antisymmetrisch") | gesperrt (OS 2026-11-22, Punkt 17) |
| bend (vibration) | Deformationsschwingung | f. | einmal: „(Knickschwingung)"; nicht: Biegeschwingung | WP Molekülschwingung ✓ | gesperrt (OS 2026-11-22, Punkt 17) |
| infrared active, Raman active; silent in the infrared | IR-aktiv, Raman-aktiv; IR-inaktiv | | | S1 | gesperrt |
| forbidden transition | verbotener Übergang | | | Std | gesperrt |
| absorption, stimulated, spontaneous emission | Absorption, stimulierte, spontane Emission | | nicht: induzierte | S20b | gesperrt |
| Rayleigh, Raman scattering | Rayleigh-, Raman-Streuung | | | S28 | gesperrt |
| Beer–Lambert law | Lambert-Beersches Gesetz | | Reihenfolge Lambert-Beer | WP ✓ | gesperrt |
| absorbance | Extinktion | f. | nicht: Absorbanz (OS: klingt seltsam); Symbol bleibt A; engl. einmal: *absorbance* | WP: Absorbanz→Extinktion (Optik) ✓; Praktika | gesperrt (OS 2026-11-22, Punkt 20) |
| molar absorption coefficient | molarer Extinktionskoeffizient | | auch richtig: molarer Absorptionskoeffizient (OS: beide gut); einmal nennen | Praktika | gesperrt (OS 2026-11-22, Punkt 20) |
| path length (cell) | Schichtdicke | f. | | Std | gesperrt |
| transition dipole moment | Übergangsdipolmoment | | | S5 | gesperrt |
| gross, specific selection rule | allgemeine, spezielle Auswahlregel | | | (k) | gesperrt (schwacher Beleg) |
| line width; full width at half maximum | Linienbreite; Halbwertsbreite | | | WP | gesperrt |
| Doppler broadening; lifetime broadening; natural line width | Doppler-Verbreiterung; Lebensdauerverbreiterung; natürliche Linienbreite | | | WP | gesperrt |
| rotational spectrum, rotational constant | Rotationsspektrum, Rotationskonstante | | | S4 | gesperrt |
| linear rotor | linearer Rotor | | folgt OS 21 | S4 („linearer Kreisel") | gesperrt (OS 2026-11-22, Punkt 21) |
| symmetric, spherical, asymmetric rotor | symmetrischer, sphärischer, asymmetrischer Kreisel | m. | | S4; WP Symmetrischer Kreisel ✓ | gesperrt (OS 2026-11-22, Punkt 21) |
| centrifugal distortion (constant) | Zentrifugaldehnung(skonstante) | f. | | S6 (KIT); WP fehlt ✓ | gesperrt |
| fundamental | Grundschwingung | f. | | S5 | gesperrt |
| anharmonicity, anharmonicity constant; Morse potential | Anharmonizität, Anharmonizitätskonstante; Morse-Potential | | | S5 | gesperrt |
| overtones | Oberschwingungen (Obertöne) | | | WP | gesperrt |
| hot band | heiße Bande | f. | engl. einmal: *hot band* (OS) | kein deutscher Beleg; WP fehlt ✓ | gesperrt (OS 2026-11-22, Punkt 32) |
| Birge–Sponer extrapolation | Birge-Sponer-Extrapolation | | | S5, S30 | gesperrt |
| band origin | Bandenursprung | m. | | kein Beleg | gesperrt (OS 2026-11-22, Punkt 33) |
| P, Q, R branch | P-, Q-, R-Zweig | m. | nie „Ast" | S6 | gesperrt |
| combination differences | Kombinationsdifferenzen | | | (k) | gesperrt |
| polarizability | Polarisierbarkeit | | | S28 | gesperrt |
| Stokes, anti-Stokes lines; Raman shift | Stokes-, Anti-Stokes-Linien; Raman-Verschiebung | | | S28 | gesperrt |
| rotational, vibrational Raman spectrum | Rotations-, Schwingungs-Raman-Spektrum | | | S27 | gesperrt |
| nuclear spin statistics | Kernspinstatistik | | | S27 | gesperrt |
| exclusion rule | Alternativverbot | n. | | WP ✓; Lex | gesperrt |
| group frequency | Gruppenfrequenz | | | (k) | gesperrt |
| greenhouse gas | Treibhausgas | | | WP | gesperrt |
| Laporte rule; vibronic coupling | Laporte-Regel; vibronische Kopplung | | | WP | gesperrt |
| vertical transition; Franck–Condon principle, factor | vertikaler Übergang; Franck-Condon-Prinzip, -Faktor | | | S17 | gesperrt |
| vibrational progression | Schwingungsprogression | | | S5 | gesperrt |
| chromophore; d–d transition | Chromophor; d-d-Übergang | m. | | WP | gesperrt |
| charge-transfer transition | Charge-Transfer-Übergang | | | WP Charge-Transfer-Komplex | gesperrt |
| complementary color | Komplementärfarbe | | | WP | gesperrt |
| Jablonski diagram | Jablonski-Diagramm | | | S7 | gesperrt |
| vibrational relaxation; internal conversion | Schwingungsrelaxation; innere Umwandlung (IC) | | | S7 (Lex) | gesperrt |
| fluorescence, phosphorescence | Fluoreszenz, Phosphoreszenz | | | S7 | gesperrt |
| intersystem crossing | Intersystem Crossing (ISC) | n. | einmal: „(Interkombination)" | WP-Titel ✓ („Im Deutschen auch Interkombination") | gesperrt |
| Kasha's rule; Stokes shift; mirror-image rule | Kasha-Regel; Stokes-Verschiebung; Spiegelbildregel | | | S17 | gesperrt |
| fluorescence lifetime; quantum yield; primary quantum yield | Fluoreszenzlebensdauer; Quantenausbeute; primäre Quantenausbeute | | | S16, S24 | gesperrt |
| radiative; nonradiative | strahlend (strahlende Geschwindigkeitskonstante) oder Strahlungs- (Strahlungsübergang, Strahlungsanteil); strahlungslos | | nicht: radiativ | OS, 2026-11-24 | gesperrt |
| rate equation (photophysics, lasers) | Ratengleichung | f. | Ausnahme von „nie Rate" (stil_de.md §3), nur in der Photophysik (Kap. 23) | OS, 2026-11-24 | gesperrt |
| quenching; quencher | Löschung (Fluoreszenzlöschung); Quencher | m. | einmal: „(englisch Quenching)" | WP Fluoreszenzlöschung ✓ („Quencher") | gesperrt |
| Stern–Volmer equation | Stern-Volmer-Gleichung | | | S16 | gesperrt |
| Förster resonance energy transfer; Förster distance | Förster-Resonanzenergietransfer (FRET); Förster-Radius | | | S16 | gesperrt |
| transfer efficiency (FRET) | Transfereffizienz, im Zusammenhang kurz „Effizienz" | f. | | Kap. 23, Abb. ch23_02_fret; OS, 2026-11-24 | gesperrt |
| population inversion; pumping; pump light | Besetzungsinversion; Pumpen; Pumplicht | | | S20 | gesperrt |
| three-, four-level laser; metastable level; upper, lower laser level | Drei-, Vierniveaulaser; metastabiles Niveau; oberes, unteres Laserniveau | | | S16, S20 | gesperrt |
| coherent, monochromatic light | kohärentes, monochromatisches Licht | | | S20b | gesperrt |
| population | Besetzung | f. | nicht: Population | S17 | gesperrt |
| photochemical reaction; photoisomerization | photochemische Reaktion; Photoisomerisierung | | | WP | gesperrt |
| chemical actinometer | chemisches Aktinometer | n. | | Lex-Hinweis | gesperrt (schwacher Beleg) |
| Chapman cycle | Chapman-Zyklus | | | WP Ozon-Sauerstoff-Zyklus | gesperrt |
| nuclear spin; nuclear spin quantum number; nuclear magneton; nuclear g-factor | Kernspin; Kernspinquantenzahl; Kernmagneton; Kern-g-Faktor | | | S10; WP | gesperrt |
| magnetogyric ratio | gyromagnetisches Verhältnis | | nicht: magnetogyrisch | WP ✓; S10 | gesperrt |
| resonance condition; precession; Larmor frequency | Resonanzbedingung; Präzession; Larmor-Frequenz | | | S10 | gesperrt |
| nuclear magnetic resonance (NMR) | Kernspinresonanz (NMR) | | | WP ✓ | gesperrt |
| shielding constant; chemical shift; deshielded | Abschirmungskonstante; chemische Verschiebung; entschirmt | | | S13; WP ✓ | gesperrt |
| spin–spin coupling; coupling constant; multiplet | Spin-Spin-Kopplung; Kopplungskonstante; Multiplett | n. | | WP ✓; S29 | gesperrt |
| chemically, magnetically equivalent | chemisch, magnetisch äquivalent | | | S29 | gesperrt |
| first-, second-order spectrum | Spektrum erster, zweiter Ordnung | | | S23 | gesperrt |
| chemical exchange; coalescence | chemischer Austausch; Koaleszenz | | | (k) | gesperrt |
| net magnetization | Nettomagnetisierung | | | S10 | gesperrt |
| radio-frequency pulse; 90°, 180° pulse | Radiofrequenzpuls (RF-Puls); 90°-, 180°-Puls | m. | nicht: Impuls (kollidiert mit Impuls p) | S10 | gesperrt |
| rotating frame | rotierendes Koordinatensystem | | | S10 | gesperrt |
| free-induction decay (FID) | freier Induktionszerfall (FID) | | | WP ✓ | gesperrt |
| Fourier transform | Fourier-Transformation | | | WP | gesperrt |
| longitudinal, transverse relaxation | longitudinale, transversale Relaxation | | einmal: „(Spin-Gitter-, Spin-Spin-Relaxation)" | WP ✓; S14 | gesperrt |
| relaxation rate (NMR) | Relaxationsrate | f. | Ausnahme von „nie Rate" (stil_de.md §3) und „nicht: Reaktionsrate", nur für Relaxationsraten (Kap. 24, Datensammlung) | in der NMR üblich; OS, 2026-11-24 | gesperrt |
| spin echo; inversion recovery | Spinecho; Inversion-Recovery | | | S10, S11 | gesperrt |
| magnetic resonance imaging; field gradient; contrast agent | Magnetresonanztomographie (MRT); Feldgradient; Kontrastmittel | | | WP | gesperrt |
| g-value; electron paramagnetic resonance | g-Wert; Elektronenspinresonanz (ESR) | | einmal: „(EPR)" | WP ✓; S19 | gesperrt |
| hyperfine coupling (constant); spin label | Hyperfeinkopplung(skonstante); Spinlabel | n. | | S19 | gesperrt |
| configuration (statistics); weight; most probable configuration | Konfiguration; Gewicht (statistisches Gewicht); wahrscheinlichste Konfiguration | | | S22 | gesperrt |
| Lagrange multipliers | Lagrange-Multiplikatoren | | | WP | gesperrt |
| Boltzmann distribution, Boltzmann factor | Boltzmann-Verteilung, Boltzmann-Faktor | | | S21, S22 | gesperrt |
| partition function (molecular, electronic, vibrational, translational, rotational) | (molekulare, elektronische, Schwingungs-, Translations-, Rotations-)Zustandssumme | f. | nicht: Partitionsfunktion | WP Zustandssumme ✓; S21 | gesperrt |
| characteristic vibrational, rotational temperature | charakteristische Schwingungs-, Rotationstemperatur | | | WP Zustandssumme | gesperrt |
| thermal wavelength | thermische Wellenlänge | | einmal: „(thermische De-Broglie-Wellenlänge)" | WP ✓ | gesperrt |
| symmetry number | Symmetriezahl | f. | | (k); WP fehlt ✓ | gesperrt |
| ortho-, para-hydrogen | Orthowasserstoff, Parawasserstoff | | | WP Ortho- und Parawasserstoff ✓ | gesperrt |
| mean energy | mittlere Energie | | | S22 | gesperrt |
| Schottky heat capacity | Schottky-Wärmekapazität | | einmal: „(Schottky-Anomalie)" | WP Schottky-Anomalie ✓ | gesperrt |
| ensemble; canonical ensemble; canonical partition function | Ensemble; kanonisches Ensemble; kanonische Zustandssumme | n. | einmal: „(Gesamtheit)" | WP ✓ (Kanonische Gesamtheit→) | gesperrt |
| statistical mechanics (name of the field) | statistische Thermodynamik | f. | nicht: statistische Mechanik | wie in deutschen Vorlesungstiteln; OS, 2026-11-24 | gesperrt |
| statistical entropy | statistische Entropie | | | WP | gesperrt |
| Sackur–Tetrode equation | Sackur-Tetrode-Gleichung | | | WP ✓ | gesperrt |
| standard molar partition function | molare Standardzustandssumme | | | kein Beleg | gesperrt (schwacher Beleg) |
| transition-state theory | Theorie des Übergangszustands | | einmal: „(TST)" | WP ✓ | gesperrt |
| transmission coefficient | Transmissionskoeffizient | | | Lex (S18) | gesperrt |
| primary, secondary isotope effect | primärer, sekundärer (kinetischer) Isotopeneffekt | | | WP→Isotopeneffekt ✓ | gesperrt |

## F. Einheiten in Worten (für Bildbeschreibungen; aus termbase_de.md, Teil C, ergänzt)

| Englisch | Deutsch | Status |
| --- | --- | --- |
| kelvin, kelvins | Kelvin (Plural ebenfalls Kelvin) | gesperrt |
| cubic centimeters per molecule per second | Kubikzentimeter pro Molekül und Sekunde | gesperrt |
| kilojoules per mole | Kilojoule pro Mol | gesperrt |
| percent | Prozent | gesperrt |
| reciprocal centimeters | reziproke Zentimeter | gesperrt |
| standard atmosphere (101 325 Pa) | physikalische Atmosphäre (atm) | gesperrt |
| per unit volume / area / time | pro Volumeneinheit / Flächeneinheit / Zeiteinheit | gesperrt |
| parts per million | ppm (Millionstel) | gesperrt |
| Dobson units | Dobson-Einheiten | gesperrt |
| metric ton | Tonne | gesperrt |
| arbitrary units | willkürliche Einheiten | gesperrt |

## G. Wiederkehrende Wendungen mit fester Wiedergabe

Ausgewählt aus `termwork/research_phrases.md` (494 Zeilen, davon 81 belegt): nur Wendungen, bei denen eine wörtliche
Übersetzung falsch, schief oder uneinheitlich würde. Gewöhnliche Wendungen (stays constant, square root, numerator and
denominator) bleiben dem Übersetzer überlassen. „Zahl" = Vorkommen im englischen Buch (`phrases.md`).

| Englisch | Zahl | Deutsch (gesperrt) | nicht | Beleg | Status |
| --- | --- | --- | --- | --- | --- |
| straight line (of slope …) | 158 | Gerade (mit der Steigung …) | gerade Linie, Gerade von Steigung | Std | gesperrt |
| plotted against | 23 | aufgetragen gegen | geplottet | Praktika | gesperrt |
| fitted line; fitted to measured data | 3–5 | Ausgleichsgerade; an Messdaten angepasst | gefittet | Gießen, Stuttgart | gesperrt |
| solid / dashed / dotted / dash-dot line | 26/44/26/3 | durchgezogene / gestrichelte / gepunktete / strichpunktierte Linie | feste Linie | Std | gesperrt |
| open / filled circles | 20/3 | offene / gefüllte Kreise | leere, volle | Std | gesperrt |
| scale bar | 6 | Maßstabsbalken | Skalenbalken | (k) | gesperrt |
| inflection point; turning point | 5 | Wendepunkt; Umkehrpunkt | (die beiden nie verwechseln) | Std | gesperrt |
| peak value | 8 | Maximalwert | Gipfelwert | Std | gesperrt |
| changes sign; opposite sign | 62/18 | wechselt das Vorzeichen; entgegengesetztes Vorzeichen | ändert Vorzeichen, gegenteilig | Bochum | gesperrt |
| powers of ten; factor of ten | 19/8 | Zehnerpotenzen; Faktor zehn | Potenzen von zehn, Faktor von zehn | Std | gesperrt |
| times larger / faster | 43/9 | -mal so groß / so schnell (Zahlwort: „vier Mal so") | mal größer | stil_de §3a | gesperrt |
| within a factor of | 7 | bis auf einen Faktor | innerhalb eines Faktors | Std | gesperrt |
| inversely proportional | 14 | umgekehrt proportional | invers proportional | Std | gesperrt |
| grows without limit | 32 | wächst über alle Grenzen | wächst ohne Grenze | Std | gesperrt |
| falls short | 25 | bleibt hinter … zurück | fällt kurz | Std | gesperrt |
| drops out; cancels | 15/13 | fällt heraus; kürzt sich weg | | Std | gesperrt |
| in the limit; classical / high-temperature limit | 8/6 | im Grenzfall; klassischer Grenzfall / Hochtemperaturgrenzfall | | Std | gesperrt |
| taking the logarithm (of both sides) | 16 | Logarithmieren (beider Seiten) | den Logarithmus nehmen | stil_de §3a | gesperrt |
| taking the exponential | 8 | Anwenden der Exponentialfunktion | | stil_de §3a (Test: 0 Quellen, aber Vorschläge „Potenzieren" sind mehrdeutig) | gesperrt |
| base-10 logarithm | 7 | dekadischer Logarithmus | Zehner-Logarithmus | Std | gesperrt |
| rules for exponents | 3 | Potenzgesetze | | Std | gesperrt |
| integration by parts; separating the variables | 5/6 | partielle Integration; Trennung der Variablen | | Bochum | gesperrt |
| completing the square | 3 | quadratische Ergänzung | | Std | gesperrt |
| quadratic formula | 7 | Lösungsformel für quadratische Gleichungen | quadratische Formel | Std | gesperrt |
| root (of an equation); root by bisection | 18/3 | Nullstelle; Nullstellensuche durch Intervallhalbierung | Wurzel | Bochum | gesperrt |
| cross term | 14 | gemischter Term | | (k) | gesperrt |
| term by term | 16 | gliedweise | | Std | gesperrt |
| absolute value | 5 | Betrag | absoluter Wert | Std | gesperrt |
| finite difference | 3 | Differenzenquotient | | Std | gesperrt |
| units check, dimensions check out | 11/7 | Einheitenprobe; die Einheiten stimmen | Einheiten checken | (k) | gesperrt |
| four / five figures | 15/8 | vier / fünf signifikante Stellen | Zahlen | Std | gesperrt |
| decimal point / places | 6/5 | Dezimalkomma / Nachkommastellen | | stil_de §1 | gesperrt |
| order of magnitude | 7 | Größenordnung | | Std | gesperrt |
| decades per day | 3 | Größenordnungen pro Tag | | kein Beleg | gesperrt |
| relative error / uncertainty | 11/6 | relative Abweichung / relative Unsicherheit | | Std | gesperrt |
| treated as ideal | 13 | als ideal behandelt | | Std | gesperrt |
| expands against a constant external pressure | 15 | expandiert gegen einen konstanten Außendruck | | Std | gesperrt |
| expansion into a vacuum | 7 | Expansion ins Vakuum | | Std | gesperrt |
| heat released; takes up heat | 30/10 | freigesetzte Wärme; nimmt Wärme auf | | Std | gesperrt |
| heat leaks | 3 | Wärme geht verloren | leckt | Std | gesperrt |
| runs by itself | 7 | läuft von selbst ab | freiwillig | Std | gesperrt |
| reaction as written | 5 | die Reaktion, wie sie formuliert ist | wie geschrieben | Std | gesperrt |
| attractions / repulsions dominate | 9/7 | die Anziehung / die Abstoßung überwiegt | Anziehungen dominieren | Std | gesperrt |
| room temperature; near room temperature | 197/22 | Raumtemperatur; bei etwa Raumtemperatur | | Std | gesperrt |
| sea level | 20 | Meereshöhe („auf Meereshöhe") | Meeresniveau | Std | gesperrt |
| water vapor; dry ice; heavy water | 67/14/3 | Wasserdampf; Trockeneis; schweres Wasser | | Std | gesperrt |
| hydrogen chloride, fluoride, sulfide | 14/11/5 | Chlorwasserstoff, Fluorwasserstoff, Schwefelwasserstoff | Wasserstoffchlorid | FH Münster | gesperrt |
| calcium carbonate; glucose; sucrose | 8/5/3 | Calciumcarbonat; Glucose; Saccharose | Kalzium-, Glukose, Sucrose | Std | gesperrt |
| lead–acid cell; lithium-ion cell | 3/5 | Bleiakkumulator; Lithium-Ionen-Zelle | Blei-Säure-Zelle | Std | gesperrt |
| hydrogen bond | 20 | Wasserstoffbrücke | Wasserstoffbindung | Std | gesperrt |
| bending vibration; C–H stretch | 3/12 | Deformationsschwingung; C-H-Valenzschwingung | Biegeschwingung | WP ✓ | gesperrt (OS 2026-11-22, Punkt 17) |
| ground state / ground level; lowest level | 118/77/79 | Grundzustand / Grundniveau; tiefstes Niveau | niedrigstes | Kiel | gesperrt |
| upper / lower level | 67/53 | oberes / unteres Niveau | höheres | Kiel | gesperrt |
| evenly spaced (levels) | 16 | äquidistant | | Std | gesperrt |
| levels crowd together | 9 | die Niveaus rücken zusammen | drängen sich | Std | gesperrt |
| zero of energy | 15 | Energienullpunkt | Null der Energie | Std | gesperrt |
| probability of finding | 33 | Wahrscheinlichkeit, (das Teilchen) anzutreffen | zu finden | Std | gesperrt |
| cannot be told apart; labeled molecules | 10/11 | nicht unterscheidbar; nummerierte Moleküle | beschriftete | Std | gesperrt |
| sharp value | 13 | scharfer Wert | | Std | gesperrt |
| fraction of molecules | 20 | Anteil der Moleküle | Bruchteil | Std | gesperrt |
| center of mass | 27 | Schwerpunkt | Massenzentrum | Std | gesperrt |
| twofold, threefold axis | 12/11 | zweizählige, dreizählige Achse | zweifache | Mainz | gesperrt |
| reflection in the plane | 3 | Spiegelung an der Ebene | | Mainz | gesperrt |
| oxygen couple | 11 | Sauerstoff-Redoxpaar | Paar | LMU | gesperrt |
| zero current | 9 | stromlos | | Std | gesperrt |
| cell runs | 11 | die Zelle arbeitet | läuft | Std | gesperrt |
| insulated / vacuum flask | 8/7 | wärmeisoliertes Gefäß / Dewar-Gefäß | Vakuumflasche | WP Dewargefäß ✓ | gesperrt (OS 2026-11-22, Punkt 7) |
| steel vessel / cylinder | 8/7 | Stahlbehälter / Stahlzylinder | | Std | gesperrt (OS 2026-11-22, Punkt 7) |
| evacuated flask | 3 | evakuierter Kolben | | Std | gesperrt (OS 2026-11-22, Punkt 7) |
| hot plate | 8 | Heizplatte | heiße Platte | Std | gesperrt |
| test tube, beaker | 3 | Reagenzglas, Becherglas | Becher | Darmstadt | gesperrt |
| sample cell | 3 | Probenküvette | Probenzelle | Std | gesperrt |
| tabulated / computed from measured | 13/20 | tabelliert / aus gemessenen … berechnet | | Std | gesperrt |
| tempting to think | 17 | man meint leicht, dass … | | Std | gesperrt |
| chosen for this item | 28 | für diese Aufgabe gewählt | | Std | gesperrt |
| free program | 5 | frei verfügbares Programm | (bei Open Source „freie Software") | Std | gesperrt |
| constants of nature | 5 | Naturkonstanten | | Std | gesperrt |
| named after | 5 | benannt nach | | Std | gesperrt |
| Nobel prize in Physics | 12 | Nobelpreis für Physik | | Std | gesperrt |
| possessive names (Millikan's, Pauling's) | – | Genitiv ohne Apostroph („Paulings Skala") oder Bindestrich-Kompositum | Pauling's | Duden | gesperrt |

## H. Geänderte Entscheidungen gegenüber termbase_de.md (v0.1)

| Nr. | Zeile | v0.1 | jetzt | Grund |
| --- | --- | --- | --- | --- |
| H1 | Gibbs energy, Helmholtz energy (und alle Zusammensetzungen) | Gibbs-Energie, Helmholtz-Energie; „danach nie freie Enthalpie" | freie Enthalpie, freie Energie (Vorschlag, OS 2) | In vier Hochschulskripten 55:0 und 35:0; Wikipedia führt „Freie Energie" als Titel für A und nennt „freie Enthalpie" ohne Wertung neben „Gibbs-Energie"; die Zusammensetzungen (freie Reaktions-, Bildungs-, Aktivierungsenthalpie) sind belegt, die Gibbs-Komposita nicht |
| H2 | standard reaction internal energy | innere Standardreaktionsenergie | Standardreaktionsenergie | „Reaktionsenergie" heißt im Deutschen schon Δ_rU (Lexikon „molare Reaktionsenergie Δ_RU"); die alte Form hatte im Nutzungstest keine Quelle |
| H3 | stoichiometric number | stöchiometrische Zahl | stöchiometrischer Koeffizient (Vorschlag, OS 11) | Skripte 34:0; Wikipedia nennt beide gleichwertig und definiert auch den Koeffizienten mit Vorzeichen |
| H4 | compression factor | Kompressionsfaktor (Realgasfaktor einmal) | Realgasfaktor (Kompressionsfaktor einmal) (Vorschlag, OS 19) | Wikipedia-Titel; Clausthal-Skript nennt ihn den besseren Namen; „Kompressionsfaktor" ist auf der Wikipedia nur eine Begriffsklärung |
| H5 | high-pressure limit | Hochdruckgrenzfall | Hochdruckgrenzfall für den Bereich, Hochdruckgrenzwert für den Wert k∞ | Ergänzung: deutsche Arbeiten sagen „Hochdruckgrenzwert" für k∞ |
| – | chemical potential (T2), rate constant (T3) | offen | gesperrt (Potential; Geschwindigkeitskonstante) | Belege eindeutig (Potential 170:0; Geschwindigkeitskoeffizient 0 in fünf Skripten) |
| – | energy profile, evaluated, reactants, flask/vessel | gesperrt | an OS (OS 29, 14, 3, 7) | dünne oder widersprüchliche Belege; bei „Reaktanten" nur zur Bestätigung |

Nicht geändert, aber neu belegt: „Reaktanten" (die Wikipedia nennt „Edukt" inzwischen ausdrücklich veraltet), „Arrhenius-Diagramm"
(die Wikipedia führt „Arrheniusgraph" als Titel, die Skripte „Arrhenius-Diagramm"), „Reaktionslaufzahl" (Wikipedia-Titel
„Umsatzvariable", Skripte „Reaktionslaufzahl"), „Formelumsatz" (eigener Wikipedia-Artikel).

Gesperrt geblieben trotz Flagge im Nutzungstest (die Gegenvorschläge waren falsche Physik oder Standardwörter, siehe
Tagebuch 10:43): Exponentialfaktor, lokale Aktivierungsenergie, Radikalrekombination, einzelner Schritt,
Drei-Parameter-Ausdruck, Strömungsrohr.

## I. Englisch einmal nennen (stil_de.md §3b)

Die 62 Begriffe, bei deren Definition der englische Ausdruck einmal kursiv mit „engl." steht, stehen mit Abschnitt
und Grund in `termwork/english_gloss_candidates.md` (Liste ohne die 13 dort gestrichenen Zeilen); dazu nach OS
*hot band* (Kap. 22) und *falloff* (Kap. 10, 27). Gibbs energy und Helmholtz energy gehören dazu, weil die deutsche
Ausgabe „freie Enthalpie" und „freie Energie" schreibt (Punkt 2).
