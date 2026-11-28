# Hinweise für OS, Kapitel 2

Übersetzer Kapitel 2 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **Kolben (flask) neben Kolben (piston).** Die Termbank setzt „flask“ = „Kolben“; in Kapitel 2 ist „Kolben“ aber auf
   fast jeder Seite der Kolben im Zylinder. Wo ein Laborkolben gemeint ist, steht deshalb „Glaskolben“ (2.1: Lösung in
   einem Glaskolben, Reaktion in einem verschlossenen Glaskolben; 2.3: offene Glaskolben), wo nur ein Behältnis gemeint
   ist, nach der Termbank „Gefäß“ (evacuated flask → „evakuiertes Gefäß“ im Irrtumskasten 2.2 und in den Übungen zu 2.2 und 2.4; sealed rigid flask →
   „verschlossenes, starres Gefäß“ in 2.3). Insulated / vacuum flask stehen wie in Termbank G („wärmeisoliertes Gefäß“,
   „Dewar-Gefäß“). Vorschlag: Termbankzeile „flask“ um den Hinweis „in Kapiteln mit Kolben (piston): Glaskolben“ ergänzen.
2. **Gasflasche.** „The valve of a cylinder“ (Ü in 2.5, CO₂) heißt „das Ventil einer Gasflasche“, wie Kapitel 1 (dort
   Punkt 1). „Steel cylinder“ bleibt nach Termbank G „Stahlzylinder“, „steel tank/vessel/bottle“ „Stahlbehälter“.
3. **Englisch einmal nennen (§3b).** Drei Stellen, wie `english_gloss_candidates.md` vorsieht: abgeschlossenes System
   (2.1), Adiabatenexponent (2.4, zusammen mit „Isentropenexponent“: „(Isentropenexponent; engl. *heat-capacity
   ratio*)“, wie Kapitel 1 beim Realgasfaktor), Binnendruck (2.5). Die isochore und isobare Wärmekapazität steht nach
   Termbank einmal in Klammern (2.3).
4. **Index JT.** Erste Verwendung im Buch ist 2.5; dort steht beim \term „(Index JT nach Joule und Thomson)“. Die
   Indizes i, f, ex, rev, m sind entweder schon in Kapitel 0–1 verwendet oder nach §4a nicht zu erklären.
5. **\term in der Grundform.** Wie Kapitel 1 (dort Punkt 4) so gebaut, dass der Begriff im Nominativ steht: „heißt
   \term{diatherm}“, „heißt \term{adiabatisch}“, „das \term{Adiabatenexponent} heißt“, „der \term{Joule-Thomson-Koeffizient}
   heißt“. Dafür ist in 2.1 der Satz über die Wände umgestellt (Definition zuerst, Name am Ende).
6. **Zwei Wortwerte.** `s23-p1-mid-dir` (englisch „below“/„above“) braucht im Deutschen „unter“/„über“ (Satz „nur … %
   unter dem Wert aus (a)“), `s24-fg-kword` (Zahlwort) erscheint als „auf ein drei Mal so großes Volumen“ (stil_de §3a:
   Zahlwort frei stehend). Beide gehören in die Zeichenkettenmodule `strings/ch02_03.py` und `strings/ch02_04.py`.
7. **„Specific heat“ (2.3, allgemeine Chemie)** heißt „spezifische Wärmekapazität“; die Termbank verbietet „spezifische
   Wärme“ nur als Wiedergabe von „molar heat capacity“, das Englische meint hier die massenbezogene Größe.
8. **„Liter-bar“** steht als „L bar“ („die Arbeit in der Einheit L bar, und ein L bar entspricht … J“); ein deutsches
   Wort „Literbar“ ist nicht üblich.
9. **Titel 2.5** frei: „How internal energy and enthalpy depend on conditions“ → „Innere Energie und Enthalpie realer
   Stoffe“ (der Abschnitt handelt von der Abhängigkeit von V und p, die beim idealen Gas verschwindet). Alternative:
   „Abhängigkeit von Volumen und Druck“.
10. **„Gives up“ (verlorene Arbeit, 2.2)** heißt „verschenkt“ („die Arbeit, die es verschenkt“); „verliert“ klänge nach
    Energieverlust, den der erste Hauptsatz verbietet.

## Tools

- The first text pass ran before the infrastructure was ready. In the fix step `strings/README.md` was READY,
  `BUILD.md` existed, and I filled `strings/ch02_01.py` to `ch02_05.py`.
- Skeleton pitfall: `figure_skeleton.py` proposes `("{piston}", …, 3)` and `("{water}", …, 3)`. Each count includes
  the TikZ color name (`\definecolor{piston}`, `\definecolor{water}`), so replacing it breaks the TikZ build
  ("I do not know the key /tikz/piston"). I widened the replacements to the node labels. Infrastructure could exclude
  `\definecolor` names from the skeleton's counts.
- A third word value turned up: `s25-co2-n2-times` ("five"). The text now reads „fünf Mal so stark“ (stil_de §3a).
