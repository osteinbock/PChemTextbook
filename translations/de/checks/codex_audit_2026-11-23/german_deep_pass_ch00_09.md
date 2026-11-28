# German deep language pass: chapters 00–09

## Scope and result

This is a current-source, new-findings-only audit of the German translation. I reviewed all 127 matching TeX files under <code>translations/de/src</code>: 39 main section files, 10 chapter openers, 39 practice files, and 39 solution files. I also reviewed the user-visible German values in all 39 chapter files under <code>translations/de/strings</code>. English lookup keys, comments, identifiers, and empty extraction scaffolds were not treated as German copy.

Every item already present in <code>OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md</code> was excluded. I also checked the current style guide, termbase, translation notes, fixes record, and current English source where meaning or attachment was unclear. This report contains 65 high-confidence findings and 24 medium-confidence suggestions. No source manuscript was changed.

Line numbers and quoted wording below were rechecked against the current files on 2026-11-23.

## High-confidence corrections

### Chapters 00–02

- **H01 — error — <code>src/ch00_02.tex:438–440</code> — confidence: high.** Current: “eine Kurve, die mit einer Konstante multipliziert ist, schließt das Produkt aus dieser Konstante und der Fläche ein.” Replace with: “Wird eine Kurve mit einer Konstante multipliziert, so wird auch die von ihr eingeschlossene Fläche mit dieser Konstante multipliziert.” The current relative clause attaches the multiplication to the curve and then makes the curve “enclose” a product; the replacement states the scaling relation directly.

- **H02 — should-fix — <code>src/ch00_03.tex:23–25</code> — confidence: high.** Current: “sie gelten, wenn die Teilchen des gelösten Stoffs so wenige sind, dass sie sich selten begegnen.” Replace with: “sie gelten, wenn die Konzentration des gelösten Stoffs so gering ist, dass sich seine Teilchen selten begegnen.” German normally grades a concentration as <i>gering</i>; “Teilchen … so wenige” is translationese.

- **H03 — error — <code>src/ch00_03.tex:73–75</code> — confidence: high.** Current: “Wir setzen den Teelöffel mit den … einer heutigen Nährwertangabe an”. Replace with: “Wir setzen für den Teelöffel die in heutigen Nährwertangaben üblichen … an”. The current use of <i>ansetzen</i> has the wrong complement structure.

- **H04 — error — <code>src/ch00_03_solutions.tex:78–81</code> — confidence: high.** Current: “dass Ihr Atemzug dasselbe Volumen hat wie der Caesars.” Replace with: “dass Ihr Atemzug dasselbe Volumen hat wie Caesars Atemzug.” “der Caesars” lacks a nominal antecedent and is not idiomatic German.

- **H05 — error — <code>src/ch01_01.tex:311–313</code> — confidence: high.** Current: “In einem Gemisch gleicher Massen Helium und Argon”. Replace with: “In einem Gemisch aus gleichen Massen Helium und Argon”. The construction requires <i>aus</i>.

- **H06 — error — <code>src/ch01_02.tex:91–93</code> — confidence: high.** Current: “hängt der Druck von zwei Größen ab: die Zahl … und ihr mittleres Geschwindigkeitsquadrat.” Replace with: “hängt der Druck von zwei Größen ab: von der Zahl … und von ihrem mittleren Geschwindigkeitsquadrat.” The two complements must retain the <i>von</i> required by <i>abhängen</i>.

- **H07 — error — <code>src/ch02_01.tex:60–62</code> — confidence: high.** Current: “Ist die Energie einmal im System, so verteilt sie sich, gleich aus welcher Übertragung, schließlich …”. Replace with: “Ist die Energie einmal im System, so verteilt sie sich schließlich auf die ungeordneten Bewegungen seiner Moleküle, unabhängig davon, auf welchem Weg sie übertragen wurde.” “gleich aus welcher Übertragung” is not a German independence construction.

- **H08 — error — <code>src/ch02_02.tex:119</code> — confidence: high.** Current: “Je enger der Außendruck dem Gasdruck folgt”. Replace with: “Je genauer der Außendruck dem Gasdruck folgt”. <i>Eng</i> does not express “closely follows” in this relation; <i>genau</i> does.

- **H09 — error — <code>src/ch02_02_solutions.tex:34–37</code> — confidence: high.** Current: “gleich wie groß das Anfangsvolumen ist.” Replace with: “unabhängig davon, wie groß das Anfangsvolumen ist.” The current wording is an English-pattern calque and ungrammatical in standard German.

- **H10 — error — <code>src/ch02_04.tex:131–132</code> — confidence: high.** Current: “gleich wie groß das Anfangsvolumen ist.” Replace with: “unabhängig davon, wie groß das Anfangsvolumen ist.” Same defective independence construction as H09.

- **H11 — error — <code>src/ch02_05.tex:412–415</code> — confidence: high.** Current: “Weil μJT … wächst (für Stickstoff … beträgt es …)”. Replace <i>es</i> with <i>er</i>: “(für Stickstoff … beträgt er …)”. The antecedent established at <code>src/ch02_05.tex:310–313</code> is <i>der Joule-Thomson-Koeffizient</i>.

### Chapter 03

- **H12 — error — <code>src/ch03_01.tex:235–238</code> — confidence: high.** Current: “Pro Mol gebildetes Wasser lautet die Verbrennung von Methan …”. Replace with: “Bezieht man die Verbrennung von Methan auf ein Mol gebildetes Wasser, so lautet die Gleichung …”. The initial prepositional phrase cannot serve as the subject of <i>lautet</i>.

- **H13 — error — <code>src/ch03_02.tex:133–137</code> — confidence: high.** Current: “bei einer einzigen Temperatur, für alle Spezies derselben”. Replace with: “bei ein und derselben Temperatur, die für alle Spezies gilt”. The current trailing phrase has no well-formed attachment.

- **H14 — error — <code>src/ch03_02_solutions.tex:100–102</code> — confidence: high.** Current: “seine Verbrennung bildet also dasselbe eine CO2 wie die des Methans”. Replace with: “seine Verbrennung bildet also pro Mol ebenso ein Mol CO2 wie die des Methans, setzt aber weniger Energie frei.” “dasselbe eine” is ungrammatical and obscures what is being compared.

- **H15 — error — <code>src/ch03_03.tex:48–51</code> — confidence: high.** Current: “Bei einer elektrischen Kalibrierung führt eine Heizung im Kalorimeter einen bekannten Strom …”. Replace with: “Bei einer elektrischen Kalibrierung fließt durch eine Heizung im Kalorimeter ein bekannter Strom …”. A heater does not idiomatically <i>einen Strom führen</i> in this active construction.

- **H16 — error — <code>src/ch03_03_practice.tex:9–11</code> — confidence: high.** Current: “Eine Heizung in einem Bombenkalorimeter führt … einen Strom von …”. Replace with: “Durch eine Heizung in einem Bombenkalorimeter fließt … ein Strom von …”. Same collocational error as H15.

- **H17 — error — <code>src/ch03_03_solutions.tex:128–130</code> — confidence: high.** Current: “auf …, bis auf … gleich dem tabellierten Wert …”. Replace with: “auf …; dieser Wert stimmt bis auf … mit dem tabellierten Wert … überein.” German comparison requires <i>mit … übereinstimmen</i>; the present “bis auf … gleich” sequence is malformed.

### Chapters 04–06

- **H18 — error — <code>src/ch04_01.tex:100–102</code> — confidence: high.** Current: “Bei N Molekülen, jedes in einer von zwei Hälften, gibt es …”. Replace with: “Bei N Molekülen, die sich jeweils in einer von zwei Hälften befinden können, gibt es …”. The current apposition has no finite relation and omits the intended possibility.

- **H19 — should-fix — <code>src/ch04_01.tex:316–318</code> — confidence: high.** Current: “jeder Mikrozustand …, die aufgeräumt aussehenden eingeschlossen, ist genau so wahrscheinlich”. Replace with: “jeder Mikrozustand …, einschließlich der aufgeräumt aussehenden, ist genauso wahrscheinlich”. The parenthesis is heavy and momentarily appears to conflict with the singular subject; <i>einschließlich</i> makes the inclusive relation immediate.

- **H20 — error — <code>src/ch04_02_solutions.tex:51–53</code> — confidence: high.** Current: “gleich woher die Wärme kommt.” Replace with: “unabhängig davon, woher die Wärme kommt.” The current construction is not standard German.

- **H21 — error — <code>src/ch04_03.tex:16–17</code> — confidence: high.** Current: “setzt dieselbe Überlegung Kältemaschinen und Wärmepumpen ihre Grenze.” Replace with: “setzt dieselbe Überlegung Kältemaschinen und Wärmepumpen Grenzen.” Alternatively: “setzt ihnen dieselbe Grenze.” The current combination of direct object and possessive object is ungrammatical.

- **H22 — error — <code>src/ch04_03.tex:252</code> — confidence: high.** Current: “gleich welchen Weg er nimmt.” Replace with: “unabhängig davon, welchen Weg er nimmt.” The current independence construction is an English calque.

- **H23 — error — <code>src/ch04_03.tex:397–399</code> — confidence: high.** Current: “Jede wird nach ihrer Leistungszahl … bewertet, der gewünschten Wärme geteilt durch die Arbeit, die wir bezahlen.” Replace with: “Jede wird anhand ihrer Leistungszahl bewertet, also des Verhältnisses der gewünschten Wärme zu der Arbeit, die wir aufwenden.” The definition is now attached as an ungoverned apposition, and <i>Arbeit bezahlen</i> is not the intended collocation.

- **H24 — should-fix — <code>src/ch04_04.tex:49–52</code> — confidence: high.** Current: “Jeder Stoff, Element oder Verbindung, hat …”. Replace with: “Jeder Stoff, ob Element oder Verbindung, hat …”. The elliptical parenthesis is abrupt; <i>ob … oder …</i> states the classification cleanly.

- **H25 — should-fix — <code>src/ch04_04.tex:443–446</code> — confidence: high.** Current: “die Entropie der Produkte abzüglich der der Reaktanten, jeder Stoff rein und in seinem Standardzustand, gewichtet …”. Replace with: “die Entropie der Produkte abzüglich der der Reaktanten, wobei jeder Stoff rein und in seinem Standardzustand vorliegt und mit den stöchiometrischen Koeffizienten gewichtet wird”. The compressed absolute phrase has no explicit syntactic anchor; the finite clause removes the ambiguity.

- **H26 — should-fix — <code>src/ch04_04.tex:523–526</code> — confidence: high.** Current: “das Gegenstück jenes Gesetzes”. Replace with: “das Gegenstück zu jenem Gesetz”. <i>Gegenstück zu</i> is the established and more natural collocation here.

- **H27 — should-fix — <code>src/ch05_01.tex:379–381</code> — confidence: high.** Current: “wenn sich ein Mol der Verbindung … aus ihren Elementen bildet, jedes in seinem Referenzzustand.” Replace with: “wenn sich ein Mol der Verbindung … aus ihren Elementen bildet, wobei jedes Element in seinem Referenzzustand vorliegt.” The trailing <i>jedes</i> can momentarily appear to refer to the compound or the mole; repeating <i>Element</i> secures the antecedent.

- **H28 — should-fix — <code>src/ch05_04.tex:345–347</code> — confidence: high.** Current: “das setzt sein chemisches Potential um … unter das eines idealen Gases”. Replace with: “dadurch liegt sein chemisches Potential um … unter dem eines idealen Gases”. <i>etwas um einen Betrag unter etwas setzen</i> is an English-pattern calque here.

- **H29 — should-fix — <code>src/ch06_04.tex:127–128</code> — confidence: high.** Current: “mit zwei Oberflächen, einer zur Luft innen und einer zur Luft außen.” Replace with: “mit zwei Oberflächen, einer zur Luft im Inneren und einer zur Außenluft.” This makes the two sides parallel and removes the abrupt adverb attachment.

- **H30 — should-fix — <code>src/ch06_01_practice.tex:54–57</code> — confidence: high.** Current: “und bestimmen Sie, das Wievielfache des Atmosphärendrucks er beträgt.” Replace with: “und bestimmen Sie, um welchen Faktor dieser Druck den Atmosphärendruck übersteigt.” The nominalized indirect question is stiff and easy to misparse; the standard factor wording is clearer.

### Chapter 07

- **H31 — error — <code>src/ch07_02.tex:156–158</code> — confidence: high.** Current: “kostet mindestens …, gleich mit welcher Maschine.” Replace with: “kostet mindestens …, unabhängig davon, welches Verfahren eingesetzt wird.” “gleich mit welcher Maschine” is not a German independence construction.

- **H32 — should-fix — <code>src/ch07_02.tex:160–162</code> — confidence: high.** Current: “als reinen Strom … abzugeben.” Replace with: “als reinen Stoffstrom … abzugeben.” English <code>book/src/ch07_02.tex:153</code> says “as a pure stream”; bare <i>Strom</i> strongly suggests electric current in German.

- **H33 — should-fix — <code>src/ch07_03.tex:11–13</code> — confidence: high.** Current: “wie viele Teilchen des gelösten Stoffs sich die Flüssigkeit mit dem Lösungsmittel teilen”. Replace with: “wie viele Teilchen des gelösten Stoffs sich gemeinsam mit den Lösungsmittelmolekülen in der Flüssigkeit befinden”. In the current syntax, the particles appear to “share the liquid with the solvent,” an unnatural and unclear attachment.

- **H34 — should-fix — <code>src/ch07_03.tex:29–31</code> — confidence: high.** Current: “wobei xB jedes gelöste Teilchen zählt.” Replace with: “wobei bei xB jedes gelöste Teilchen einzeln berücksichtigt wird.” A variable does not idiomatically “count” particles in this explanatory sense.

- **H35 — error — <code>src/ch07_03.tex:32–33</code> — confidence: high.** Current: “gleich welcher Art sie sind.” Replace with: “unabhängig davon, welcher Art sie sind.” The current independence phrase is nonstandard.

- **H36 — should-fix — <code>src/ch07_03.tex:73–77</code> — confidence: high.** Current: “ist sie der Siedepunkt der Lösung minus dem des reinen Lösungsmittels, beim Gefrieren der Gefrierpunkt des reinen Lösungsmittels minus dem der Lösung.” Replace with: “ist sie beim Sieden die Differenz zwischen dem Siedepunkt der Lösung und dem des reinen Lösungsmittels, beim Gefrieren die Differenz zwischen dem Gefrierpunkt des reinen Lösungsmittels und dem der Lösung.” The prose arithmetic is cumbersome and leaves the ellipses after <i>minus</i> hard to parse.

- **H37 — error — <code>src/ch07_03.tex:256–259</code> — confidence: high.** Current: “gleich aus welchen Ionen sie sich zusammensetzt.” Replace with: “unabhängig davon, aus welchen Ionen sie sich zusammensetzt.” The present wording is ungrammatical.

- **H38 — error — <code>src/ch07_03.tex:305–310</code> — confidence: high.** Current: “wässrige Glucose … unter reinem Wasser und wässrige Saccharose … darunter”. Replace with: “liegt der Gefrierpunkt wässriger Glucose um … und der wässriger Saccharose um … unter dem Gefrierpunkt reinen Wassers”. In the current attachment, <i>darunter</i> can mean below the glucose value rather than below pure water.

- **H39 — error — <code>src/ch07_03.tex:399–403</code> — confidence: high.** Current: “wenn ihr die gelösten Stoffe … denselben osmotischen Druck geben, den das Zellinnere hat”. Replace with: “wenn die gelösten Stoffe, die die Zellmembran nicht durchqueren können, in ihr denselben osmotischen Druck erzeugen wie im Zellinneren”. This removes the overloaded pronouns and supplies the idiomatic verb <i>erzeugen</i>.

- **H40 — should-fix — <code>src/ch07_03.tex:472–476</code> — confidence: high.** Current: “die wichtigsten kleinen Ionen des Bluts in nahezu ihren Konzentrationen im Blut”. Replace with: “die wichtigsten kleinen Ionen des Bluts in nahezu denselben Konzentrationen wie im Blut”. The comparison is clearer with <i>denselben … wie</i>; the possessive currently makes the relation unnecessarily opaque.

- **H41 — error — <code>src/ch07_03.tex:480–482</code> — confidence: high.** Current: “durch einen Druckunterschied …, der auf der Blutseite höher und größer als dieser kleine osmotische Druck ist und Wasser … filtriert.” Replace with: “indem auf der Blutseite ein höherer Druck angelegt wird. Der Druckunterschied über der Membran ist größer als dieser kleine osmotische Druck und filtriert Wasser durch dieselbe Membran.” A pressure <i>difference</i> cannot itself be “higher on the blood side”; the current relative clause conflates pressure and pressure difference.

- **H42 — should-fix — <code>src/ch07_04.tex:56–58</code> — confidence: high.** Current: “einen Dampf von nahezu der Zusammensetzung der Flüssigkeit selbst”. Replace with: “einen Dampf mit nahezu derselben Zusammensetzung wie die Flüssigkeit selbst”. This is the idiomatic German comparison.

- **H43 — should-fix — <code>src/ch07_04.tex:193–196</code> — confidence: high.** Current: “den Dampf …, den die siedende Flüssigkeit aufsteigen lässt”. Replace with: “den Dampf …, der aus der siedenden Flüssigkeit aufsteigt”. The present causative wording is an unnecessary personification/calque.

- **H44 — should-fix — <code>src/ch07_04.tex:208–211</code> — confidence: high.** Current: “weil die Linse dann schmaler wird und jede Stufe weniger gewinnt.” Replace with: “weil die Linse dann schmaler wird und jede Stufe eine geringere Anreicherung bewirkt.” A stage does not idiomatically “gain less”; the missing object also obscures what changes.

- **H45 — should-fix — <code>src/ch07_04.tex:342–345</code> — confidence: high.** Current: “chemischen Potentiale …, gemessen von denen der reinen Flüssigkeiten aus.” Replace with: “chemischen Potentiale … relativ zu denen der reinen Flüssigkeiten.” The replacement is the standard concise comparison; the current “von … aus gemessen” is translationese.

- **H46 — error — <code>src/ch07_05.tex:68–71</code> — confidence: high.** Current: “erreicht einen Wert von γC2H5OH um …”. Replace with: “weist für γC2H5OH einen Wert von etwa … auf”. The current word order makes the symbol appear to be the value rather than the quantity being reported.

- **H47 — error — <code>src/ch07_05.tex:89–93</code> — confidence: high.** Current: “sodass sich … Mol Wasser die Flüssigkeit mit … Mol Ionen teilen.” Replace with: “sodass sich … Mol Wasser und … Mol Ionen gemeinsam in der Flüssigkeit befinden.” The present reflexive <i>sich die Flüssigkeit teilen</i> is awkward and reverses the natural participant relation.

- **H48 — should-fix — <code>src/ch07_05.tex:100–104</code> — confidence: high.** Current: “Sie wird als relative Luftfeuchte … von Luft gemessen, die mit dem Lebensmittel eingeschlossen ist …”. Replace with: “Man bestimmt sie anhand der relativen Luftfeuchte der Luft, die zusammen mit dem Lebensmittel eingeschlossen ist …”. This removes the misleading reading that the humidity is measured “by air.”

- **H49 — error — <code>src/ch07_05.tex:225–229</code> — confidence: high.** Current: “gleich aus welchem Salz es stammt.” Replace with: “unabhängig davon, aus welchem Salz es stammt.” The current independence construction is ungrammatical.

- **H50 — should-fix — <code>src/ch07_05.tex:329–331</code> and <code>src/ch07_05.tex:345–346</code> — confidence: high.** Current in both places: “biegen die Messwerte nach oben von den Geraden ab.” Replace with: “weichen die Messwerte nach oben von den Geraden ab.” Curves may <i>abbiegen</i>, but data points/values <i>weichen von einer Geraden ab</i>.

- **H51 — should-fix — <code>src/ch07_05.tex:355–360</code> — confidence: high.** Current: “Bei gleicher Molalität entfernen ihr größeres |z+z−| und ihre größere Ionenstärke die Lösung beide weiter vom Grenzfall.” Replace with: “Bei gleicher Molalität entfernen sowohl ihr größeres |z+z−| als auch ihre größere Ionenstärke die Lösung weiter vom Grenzfall.” The late <i>beide</i> has an awkward attachment; the correlative construction makes the two subjects explicit.

- **H52 — should-fix — <code>src/ch07_05.tex:369–371</code> — confidence: high.** Current: “10 mit dem Ergebnis potenzieren.” Replace with: “die Zehnerpotenz des Ergebnisses bilden.” The current wording can mean raising 10 “with” the result and is not idiomatic calculation language.

### Chapters 08–09

- **H53 — error — <code>src/ch08_01_solutions.tex:69–72</code> — confidence: high.** Current: “Die Tabelle ergibt …, was im Rahmen der Rundung der Tabelle übereinstimmt.” Replace with: “Die Tabelle ergibt …; dieser Wert stimmt im Rahmen der Tabellenrundung mit dem zuvor berechneten Wert überein.” The relative <i>was</i> lacks the obligatory comparison complement. English <code>book/src/ch08_01_solutions.tex:65–67</code> says “in agreement within the rounding of the table.”

- **H54 — should-fix — <code>src/ch08_02.tex:396–397</code> — confidence: high.** Current: “biegen die Punkte leicht unter die Gerade ab”. Replace with: “weichen die Punkte leicht nach unten von der Geraden ab”. Points deviate from a line; they do not bend.

- **H55 — error — <code>src/ch08_04.tex:9–12</code> — confidence: high.** Current: “besteht … zu … % aus Ammoniak, wenn die Gase als ideal behandelt werden, und für die realen Gase zu etwas mehr.” Replace with: “besteht … zu … % aus Ammoniak, wenn die Gase als ideal behandelt werden; bei einer Behandlung als reales Gasgemisch ist der Anteil etwas größer.” The second coordinated phrase has no predicate. English <code>book/src/ch08_04.tex:9–11</code> says “and a little more for the real gases.”

- **H56 — error — <code>src/ch08_04.tex:366–368</code> — confidence: high.** Current: “können aber selbst von einem Startwert innerhalb des zulässigen Bereichs aus außerhalb davon konvergieren; ihr Ergebnis zählt daher nur …”. Replace with: “können jedoch auch bei einem Startwert innerhalb des zulässigen Bereichs zu einer Lösung außerhalb dieses Bereichs konvergieren; ihr Ergebnis ist daher nur gültig …”. This repairs both the missing destination of <i>konvergieren</i> and the calqued “result counts.” English <code>book/src/ch08_04.tex:340–341</code> confirms both meanings.

- **H57 — error — <code>src/ch09_01.tex:16–20</code> — confidence: high.** Current: “die Signale, die während der Versuche gesendet wurden, ein Kabel durch den Atlantik zu verlegen.” Replace with: “die Signale, die bei den Versuchen zur Verlegung eines Kabels durch den Atlantik gesendet wurden.” The infinitive currently appears to depend on <i>gesendet wurden</i>. English <code>book/src/ch09_01.tex:18</code> is “signals sent during the attempts to lay a cable across the Atlantic.”

- **H58 — error — <code>src/ch09_01.tex:294–299</code> — confidence: high.** Current after the displayed equation: “bis auf … gleich der tabellierten Standardzellspannung von …”. Replace with: “Der berechnete Wert stimmt bis auf … mit der tabellierten Standardzellspannung von … überein.” The current lower-case continuation is not the problem; the malformed comparison is.

- **H59 — should-fix — <code>src/ch09_03.tex:200–204</code> — confidence: high.** Current: “bei ihrer Spannung für Nennleistung von …”. Replace with: “bei ihrer Nennleistungsspannung von …”. English <code>book/src/ch09_03.tex:183–185</code> uses the fixed relation “rated-power voltage”; the German phrase now sounds like an ad hoc purpose phrase.

- **H60 — error — <code>src/ch09_03.tex:380–386</code> — confidence: high.** Current: “Der elektrische Anteil ist die Arbeit, die Ladung … durch die Potentialdifferenz … zu tragen, Ladung mal Potential …”. Replace with: “Der elektrische Anteil ist die Arbeit, die erforderlich ist, um die Ladung … durch die Potentialdifferenz … zu bewegen: Ladung mal Potential …”. The present infinitive has no grammatical controller and <i>Ladung tragen</i> is the wrong collocation.

### German string values

- **H61 — should-fix — <code>strings/ch05_04.py:66–68</code> — confidence: high.** Current value fragment: “bei Stickstoff fällt sie weiter langsam, während die Daten nach oben biegen”. Replace with: “bei Stickstoff fällt sie langsam weiter, während die Messwerte nach oben abweichen”. This corrects both adverb order and the data/curve calque.

- **H62 — error — <code>strings/ch06_03.py:38–41</code> — confidence: high.** Current value: “Die Kurve bleibt bis auf #16 Prozent bei null, solange …”. Replace with: “Der Betrag der Abweichung bleibt bei höchstens #16 Prozent, solange …”. “bis auf … bei null” does not express a bounded deviation in German.

- **H63 — should-fix — <code>strings/ch07_03.py:54</code> — confidence: high.** Current value fragment: “biegen mit wachsender Molalität beide über sie hinaus”. Replace with: “weichen mit wachsender Molalität beide nach oben von ihr ab”. Values/curves deviate from the reference line; “bend beyond it” has been carried over too literally.

- **H64 — should-fix — <code>strings/ch07_05.py:71</code> and <code>strings/ch07_05.py:86</code> — confidence: high.** Current value fragments: “biegen dann darüber ab”, “biegen … darüber ab”, and “biegen über ihre Gerade ab”. Replace respectively with: “weichen dann nach oben von ihnen ab”, “weichen … nach oben von der Geraden ab”, and “weichen nach oben von ihrer Geraden ab”. The referents are plotted reference lines; <i>abweichen von</i> is the idiomatic graph description.

- **H65 — should-fix — <code>strings/ch09_02.py:61–63</code> — confidence: high.** Current value: “Tangente und Kurve liegen … bis auf etwa ein Millivolt beieinander”. Replace with: “Tangente und Kurve liegen … höchstens etwa ein Millivolt auseinander”. <i>bis auf</i> does not idiomatically state their maximum separation.

## Medium-confidence suggestions

These are worthwhile fluency improvements, but the current wording remains recoverable and is less objectively defective than the items above.

- **M01 — suggestion — <code>src/ch00_02.tex:345–348</code> — confidence: medium.** Current: “solange T der einzige Weg ist, auf dem die Zeit in f eingeht.” Suggested: “solange f nur über T von der Zeit abhängt.” This removes a literal “route by which time enters” metaphor.

- **M02 — suggestion — <code>src/ch00_02.tex:554–557</code> — confidence: medium.** Current: “Jede Halbwertszeit ist im Diagramm dieselbe waagerechte Strecke und senkt die Gerade …”. Suggested: “Jede Halbwertszeit entspricht im Diagramm derselben waagerechten Strecke; über sie fällt der Wert auf der Geraden um …”. A time interval is not literally a line segment, nor does it lower the whole line.

- **M03 — suggestion — <code>src/ch00_03.tex:134–140</code> — confidence: medium.** Current: “liegt um den Faktor … von jeder Schranke entfernt”. Suggested: “unterscheidet sich von jeder Schranke um denselben Faktor …”. The replacement is a more idiomatic multiplicative comparison.

- **M04 — suggestion — <code>src/ch00_03_solutions.tex:90–94</code> — confidence: medium.** Current: “Jeder Atemzug, den Sie nehmen, enthält …”. Suggested: “Bei jedem Atemzug atmen Sie … ein.” This removes the calqued collocation <i>einen Atemzug nehmen</i>.

- **M05 — suggestion — <code>src/ch03_02.tex:41–44</code> — confidence: medium.** Current: “stehen hinter beiden Seiten jeder ausgeglichenen Gleichung dieselben Elemente …”. Suggested: “enthält jede ausgeglichene Gleichung auf beiden Seiten dieselben Elemente …”. The replacement is direct and idiomatic.

- **M06 — suggestion — <code>src/ch03_02.tex:357–360</code> — confidence: medium.** Current: “Ethen … behält für seine Doppelbindung …, wenn die vier C–H-Bindungen … abgezogen sind.” Suggested: “Nach Abzug der vier C–H-Bindungen … entfallen bei Ethen … auf die Doppelbindung.” This avoids making Ethen itself the agent that “retains” a value.

- **M07 — suggestion — <code>src/ch03_02.tex:436–439</code> — confidence: medium.** Current: “ergeben sich …, bis auf …, also … %, gleich dem Wert aus der Tabelle.” Suggested: “ergeben sich …; dieser Wert stimmt bis auf … (… %) mit dem Tabellenwert überein.” This matches normal German comparison syntax.

- **M08 — suggestion — <code>src/ch03_02_practice.tex:36–42</code> — confidence: medium.** Current: “Wievielmal so viel Kohlenstoffdioxid pro Megajoule wie Methan setzt Octan frei …?” Suggested: “Um welchen Faktor setzt Octan pro Megajoule mehr Kohlenstoffdioxid frei als Methan …?” The suggested task wording is easier to parse.

- **M09 — suggestion — <code>src/ch03_03_solutions.tex:83–86</code> — confidence: medium.** Current: “die Wärmekapazitäten … ändern sich fast gleich mit der Temperatur”. Suggested: “die Wärmekapazitäten … ändern sich in ähnlicher Weise mit der Temperatur”. <i>fast gleich mit</i> is a weak calque of “nearly alike.”

- **M10 — suggestion — <code>src/ch04_03.tex:142–145</code> — confidence: medium.** Current: “gäbe Wärme über den endlichen Unterschied … ab”. Suggested: “gäbe bei dem endlichen Temperaturunterschied … Wärme ab”. <i>bei</i> is the natural relation for the condition.

- **M11 — suggestion — <code>src/ch04_03.tex:371–376</code> — confidence: medium.** Current: “der Preis dieses Unterschieds sind … die … Prozentpunkte”. Suggested: “Dieser Temperaturunterschied kostet zusammen mit der Erwärmung des Kühlwassers die … Prozentpunkte …”. The recast avoids the awkward singular/plural copula and makes the causal relation immediate.

- **M12 — suggestion — <code>src/ch04_04.tex:361–363</code> — confidence: medium.** Current: “die Messungen der Wärmekapazität … durch Clayton und Giauque”. Suggested: “die von Clayton und Giauque durchgeführten Messungen der Wärmekapazität …”. The current <i>durch</i> phrase can momentarily attach to <i>Wärmekapazität</i>.

- **M13 — suggestion — <code>src/ch05_04.tex:215–220</code> — confidence: medium.** Current: “zählt die Fläche negativ/positiv”. Suggested: “liefert die Fläche einen negativen/positiven Beitrag”. <i>zählen</i> is possible informally but reads as an English “counts negative/positive” calque here.

- **M14 — suggestion — <code>src/ch06_01.tex:120–123</code> — confidence: medium.** Current: “Unter 1 atm heißt er Normalsiedepunkt … und unter 1 bar Standardsiedepunkt”. Suggested: “Bei einem Druck von 1 atm heißt er …, bei 1 bar …”. For a point defined at a pressure, <i>bei</i> is more exact than potentially directional <i>unter</i>.

- **M15 — suggestion — <code>src/ch06_04.tex:229–232</code> — confidence: medium.** Current: “muss dann groß sein gegen den hydrostatischen Druck”. Suggested: “muss dann gegenüber dem hydrostatischen Druck groß sein”. This is the more idiomatic comparison.

- **M16 — suggestion — <code>src/ch07_02.tex:204–208</code> — confidence: medium.** Current: “proportional zum Anteil der Moleküle an der Oberfläche, die A sind.” Suggested: “proportional zum Anteil der A-Moleküle an der Oberfläche.” This avoids the English-like predicative label “molecules that are A.”

- **M17 — suggestion — <code>src/ch07_02.tex:376–379</code> — confidence: medium.** Current: “Der Wert für Kohlenstoffdioxid zählt nur die gelösten Moleküle”. Suggested: “Der Wert für Kohlenstoffdioxid berücksichtigt nur die gelösten Moleküle”. <i>berücksichtigen</i> is the natural verb for what a tabulated value includes.

- **M18 — suggestion — <code>src/ch08_01.tex:120–121</code> — confidence: medium.** Current: “im Gemisch bei dessen momentaner Zusammensetzung”. Suggested: “bei der momentanen Zusammensetzung des Gemischs”. The replacement removes a heavy and potentially ambiguous pronoun chain.

- **M19 — suggestion — <code>src/ch08_01.tex:505–508</code> — confidence: medium.** Current: “Die Gleichgewichtskonstanten der allgemeinen Chemie sind dieses K unter zwei Näherungen.” Suggested: “Die Gleichgewichtskonstanten der allgemeinen Chemie entsprechen diesem K unter zwei Näherungen.” <i>entsprechen</i> states the relation more idiomatically.

- **M20 — suggestion — <code>src/ch09_02.tex:272–276</code> — confidence: medium.** Current: “Nur Paare, die dicht beieinanderliegen, lassen sich in beide Richtungen zur Reaktion bringen.” Suggested: “Nur Paare, die dicht beieinanderliegen, lassen sich je nach Konzentration in die eine oder die andere Reaktionsrichtung treiben.” The suggested wording removes the awkward <i>zur Reaktion bringen</i> and clarifies the distributive meaning.

- **M21 — suggestion — <code>src/ch09_03.tex:411–414</code> — confidence: medium.** Current: “Jedes Ion zählt in dem Maß, in dem die Membran es durchlässt”. Suggested: “Jedes Ion trägt in dem Maß bei, in dem die Membran es durchlässt”. This avoids literal transfer of English “each counts.”

- **M22 — suggestion — <code>strings/ch04_02.py:63–64</code> — confidence: medium.** Current value: “Die meisten Flüssigkeiten liegen bei einem Wert, solche mit Wasserstoffbrücken darüber, Säuren und leichte darunter.” Suggested: “Die meisten Flüssigkeiten liegen bei einem Wert; Flüssigkeiten mit Wasserstoffbrücken liegen darüber, Säuren und leichte Flüssigkeiten darunter.” Repeating the noun and verb prevents the verbless groups from reading as loose fragments.

- **M23 — suggestion — <code>strings/ch04_03.py:36–40</code> — confidence: medium.** Current value: “die Arbeit [ist] gleich dem Unterschied der beiden Wärmen.” Suggested: “die Arbeit [ist] gleich der Differenz der beiden Wärmemengen.” <i>Wärmemengen</i> avoids treating “heats” as countable objects in ordinary German prose.

- **M24 — suggestion — <code>strings/ch09_03.py:48–49</code> — confidence: medium.** Current value: “Ruhepotential nahe dem Wert des Kaliumions, Impulsmaximum nahe dem des Natriumions.” Suggested: “Ruhepotential nahe dem Gleichgewichtspotential des Kaliumions, Impulsmaximum nahe dem des Natriumions.” <i>Wert des Ions</i> has no explicit quantity; the surrounding section consistently names the intended quantity.

## Recurring patterns

- **English independence constructions:** <i>gleich wie groß</i>, <i>gleich aus welchem</i>, <i>gleich woher</i>, and <i>gleich mit welcher</i> recur where German needs <i>unabhängig davon …</i>.
- **Literal graph language:** English “bend” and “lie within” produced <i>biegen … ab</i> for data and <i>bis auf … beieinander</i>. German normally uses <i>von einer Geraden abweichen</i> and a stated maximum separation.
- **Literal “count” language:** <i>zählen</i> is correct where states or particles are literally counted, but several passages use it for “be included,” “contribute,” or “be valid”; those contexts need <i>berücksichtigen</i>, <i>beitragen</i>, or <i>gültig sein</i>.
- **Dangling appositions and compressed attachments:** Several definitions omit <i>wobei</i>, <i>ob</i>, a comparison complement, or a finite clause, leaving the referent uncertain.
- **Comparison formulas:** “bis auf X gleich Y” repeatedly replaces the idiomatic <i>bis auf X mit Y übereinstimmen</i>.
- **Task/calculation language:** A few instructions preserve English verb patterns such as “raise 10 to” or “how many times as much,” rather than established German calculation phrasing.

## Reviewed and accepted choices

- <code>src/ch05_04.tex:108–113</code> was explicitly checked. The sentence begins before the displayed equation and resumes with “ist der Fugazitätskoeffizient” afterward. This is normal German mathematical prose, remains immediately parseable, and does **not** merit even a fluency suggestion.
- The wording around the slope in <code>src/ch05_03.tex</code> is documented in the translation notes as a deliberate project choice; it is not reported here.
- Locked terminology and project choices such as <i>freie Enthalpie</i>, <i>Stoffmengenanteil</i>, <i>Reaktionslaufzahl</i>, <i>Fugazitätskoeffizient</i>, and <i>Effekt gleichioniger Zusätze</i> were accepted.
- English inside <code>\engl{...}</code>, historical quotations/labels, code identifiers, and comments are intentional, not residual untranslated prose.
- Lower-case continuation after a displayed equation is normal when the equation is syntactically part of the sentence. H58 concerns the comparison construction, not capitalization or display placement.
- Occurrences of <i>zählt</i> that literally describe combinatorial counting were retained; only clear semantic calques were flagged.

## Methodology and runtime metadata

- Deep-pass start timestamp: **not exposed by the runtime**.
- Deep-pass completion timestamp (America/New_York): **2026-11-23 21:39:55 -05:00**.
- Elapsed wall time: **not exposed/derivable because the start timestamp is unavailable; no estimate is provided**.
- Exact model identifier: **not exposed by the runtime**.
- Reasoning-effort setting: **not exposed by the runtime**.
- Token counts: **not exposed by the runtime**.

