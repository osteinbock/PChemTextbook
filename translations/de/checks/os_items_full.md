# Items for OS from the full German translation (collected by the orchestrator)

Each item: chapter, question, the provisional choice applied (so the book is not blocked), source file.
OS decides; a change of choice is then applied book-wide.

| # | Ch. | Question | Provisional choice | Source |
| --- | --- | --- | --- | --- |
| 1 | 1 | "steel cylinder": term base locks Stahlzylinder; German says Stahlflasche/Gasflasche (WP "Gasflasche") | Gasflasche (Stahlflasche where the steel matters) | checks/ch01/lang_flags.md, notes.md |
| 2 | 1 | "excluded volume" locked as Eigenvolumen; WP: Eigenvolumen = the molecules' own volume, Kovolumen = b (about 4×) | ausgeschlossenes Volumen, with "(Kovolumen)" once | checks/ch01/lang_flags.md |
| 3 | 1 | explain subscript c at T_c ("c von engl. critical") and add c to stil_de.md §4a | yes | checks/ch01/notes.md |
| 4 | 1 | English gloss: *kinetic model* (the book's word) or *kinetic theory of gases* | translator's choice kept | checks/ch01/lang_flags.md |
| 5 | 1 | "(im Englischen nach Charles benannt)" next to Gay-Lussac: keep or drop (adds to the English) | keep | checks/ch01/notes.md |
| 6 | 10 | "energized" molecule A* (Lindemann): term base forbids "angeregt"; German WP's Lindemann article writes "angeregtes Molekül" | term base kept (aktiviert), since "angeregt" suggests electronic excitation | checks/ch10/lang_flags.md |
| 7 | all | lists of decimal numbers: "bei 1,02, 2,04 und 3,07 h" is ambiguous with decimal commas | semicolons between numbers in such lists: "bei 1,02; 2,04 und 3,07 h" | checks/ch10/lang_flags.md |
| 8 | 10 | subscript "init": keep or German "anf" | keep (like i, f: D16) | checks/ch10/lang_flags.md |
| 9 | 10 | "elimination" (pharmacokinetics): Elimination / Abbau / Ausscheidung | Elimination as the term; Abbau for liver metabolism; Ausscheidung only for excretion | checks/ch10/lang_flags.md |
| 10 | 10 | three 10.2 titles written as clauses: rename to standard ones ("Reaktionen zweiter Ordnung") | standard titles (stil_de.md §5a, CLAUDE.md rule 4) | checks/ch10/lang_flags.md |
| 11 | 12 | stick/slip boundary conditions: "mit Haftbedingung / mit Gleitbedingung" (Haftbedingung attested, Gleitbedingung not found) | as proposed | checks/ch12/lang_flags.md |
| 12 | 12 | "random walker": "Irrfahrer" (no German source found) | reworded ("das Teilchen der Irrfahrt") | checks/ch12/lang_flags.md |
| 13 | all | "rate" for a change per kelvin or per bar ((∂p/∂T)_V): never "Geschwindigkeit" | book-wide rule: "Änderung pro Kelvin", "Anstieg mit T"; Geschwindigkeit only per unit time | checks/ch02/lang_flags.md |
| 14 | all | energy "crossing" the boundary: "überqueren" (20× in Ch. 2) is a calque | "über die Systemgrenze gehen/treten" | checks/ch02/lang_flags.md |
| 15 | all | flask where "Kolben" is the piston | "Glaskolben" or "Gefäß"; Kolben only for the piston | checks/ch02/notes.md |
| 16 | 2 | title 2.5 "Innere Energie und Enthalpie realer Stoffe" or "Abhängigkeit von Volumen und Druck" | translator's title kept | checks/ch02/lang_flags.md |
| 17 | 0 | name "Stammfunktion" once in 0.2: the English uses "antiderivative" from Ch. 2 on without introducing it (adds to the English) | yes, once in 0.2; also reported as an English issue | checks/ch00/lang_flags.md |
| 18 | 0 | locked phrase "über alle Grenzen" next to the "obere Grenze" of an integral | reworded locally ("unbegrenzt") | checks/ch00/lang_flags.md |
| 19 | all | add subscripts s (surface), rms, i, f, c (critical) to the explained list of stil_de.md §4a | yes; the generated subscript page includes them | checks/ch00, ch01 |
| 20 | 11 | subscript "app" (apparent, K_M,app): add to the explained list of §4a | yes, explained once | checks/ch11/lang_flags.md |
| 21 | 11 | "catalytic proficiency": "katalytische Proficiency" or "katalytische Leistungsfähigkeit" | Leistungsfähigkeit, with *catalytic proficiency* once | checks/ch11/lang_flags.md |
| 22 | 3 | DSC curve: "Maximum" (a point) or "Peak"/"Peakfläche" (German DSC sources) | Peak, Peakfläche | checks/ch03/lang_flags.md |
| 23 | 3 | "auch in Kilokalorien" (adds "auch", keeps the sentence true for EU food labels) | keep | checks/ch03/lang_flags.md |
| 24 | 3 | excess heat capacity: Exzesswärmekapazität or Überschusswärmekapazität (no German source for either) | Exzesswärmekapazität | checks/ch03/lang_flags.md |
| 25 | 7 | capitalized German substance subscripts ($x_\mathrm{Ethanol}$) book-wide | keep (German nouns) | checks/ch07/lang_flags.md |
| 26 | 7 | "Fluchttendenz" for escaping tendency (no source found for the noun; Ch. 5 uses it too) | keep | checks/ch07/lang_flags.md |
| 27 | all | "least work": Mindestarbeit throughout | yes | checks/ch07/lang_flags.md |
| 28 | 9 | pH probe: "pH-Sonde" or "pH-Elektrode"/"Einstabmesskette" | pH-Elektrode (Einstabmesskette once) | checks/ch09/lang_flags.md |
| 29 | 9 | numbers up to twelve written out, but a digit comes from \val ("3 solchen Zellen") | keep the \val digit (rule 1 wins) | checks/ch09/lang_flags.md |
| 30 | all | "cancel" (terms in an equation): "sich herausheben" is Austrian for factoring out | "kürzt sich weg" / "fällt heraus", book-wide | checks/ch08, ch09 lang_flags.md |
| 31 | 8 | K_B (base constant) named besides D19's K_S, K_W, K_L | keep | checks/ch08/lang_flags.md |
| 32 | 8 | K′: "scheinbare" or "apparente Gleichgewichtskonstante" | scheinbare | checks/ch08/lang_flags.md |
| 33 | 4 | water subscript T_W next to T_w (warm): a collision | subscript H₂O for water | checks/ch04/lang_flags.md |
| 34 | 4 | W_gleich (reads "W gleich") | W_max where the English means the maximum work; otherwise the translator's choice | checks/ch04/lang_flags.md |
| 35 | 4 | add "(Jahresarbeitszahl)" once in the heat-pump box; name "Kreisprozess" once in 4.3 | yes | checks/ch04/lang_flags.md |
| 36 | 6, 7 | areas of a phase diagram: "Fläche" or "Bereich"/"Stabilitätsbereich" | Bereich (Stabilitätsbereich at the definition) | checks/ch06/lang_flags.md |
| 37 | 6 | "map" (of a phase diagram): "Karte" | rephrased ("das Diagramm zeigt …"), no "Karte" | checks/ch06/lang_flags.md |
| 38 | 6 | Coffein or Koffein (box "Kaffee ohne Coffein") | Koffein (Duden; everyday word in a food box) | checks/ch06/lang_flags.md |
| 39 | 5 | "crossover temperature": "Umschlagtemperatur" (no source found) or "Grenztemperatur" | Umschlagtemperatur kept | checks/ch05/lang_flags.md |
| 40 | 5 | name the "Satz von Schwarz" once in the 5.2 Math note (adds to the English) | yes, once in parentheses | checks/ch05/lang_flags.md |
| 41 | all | generic persons ("eine Geologin … ein Chemiker") | follow the English: same gender as the English noun or pronoun | checks/ch05/lang_flags.md |
| 42 | 17 | spin: "innerer Drehimpuls" or "Eigendrehimpuls" | Eigendrehimpuls | checks/ch17/lang_flags.md |
| 43 | 13 | packet of light: "Portion" (Energieportion) book-wide | keep | checks/ch13/lang_flags.md |
| 44 | 21 | member of a group: "Element" or "Mitglied" | Element | checks/ch21/lang_flags.md |
| 45 | 11, 27 | activated complex: Ch. 27 writes "aktivierter Komplex" (the English uses only "activated complex" there), Ch. 11 and the term base "Übergangszustand" ("ältere Bezeichnung") | keep "aktivierter Komplex" in Ch. 27 with "(den Übergangszustand)" at its first mention | checks/ch27/lang_flags.md |
| 46 | all | "statistical mechanics": the German mixes "statistische Mechanik" and "statistische Thermodynamik" (part title: Statistische Thermodynamik) | one book-wide form, to be chosen by OS; left mixed for now | checks/ch27/lang_flags.md |
| 47 | 26, back matter | Gibbs-energy function (JANAF): "freie Enthalpiefunktion" | as proposed, also in the data collections | checks/ch26/lang_flags.md |
| 48 | 25 | integer tuples from \val print "(7, 3)" in the text, the figure shows "(7; 3)" | leave: integers with a comma are not ambiguous; unify later if OS wants | checks/ch25/fixes.md |
| 49 | back matter | the "Quellen" page carries English source notes beyond the citations (keep English, translate, or drop the notes) | left as is | checks/book_build_flags.md B21 |
| 50 | term base | two term-base rows need their scope stated | open | checks/book_build_flags.md B23 |
