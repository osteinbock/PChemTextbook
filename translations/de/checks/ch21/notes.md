# Notizen für OS, Kapitel 21

Übersetzer Kapitel 21 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Stellen, an denen ich unsicher war; jeweils
meine Wahl und ein Satz Begründung.

1. **„species" durchgehend „Symmetrietyp"** (Termbank, OS 30), bei der Definition in 21.2 „(auch Symmetrierasse;
   engl. *symmetry species*)". Das Wort kommt in 21.2 und 21.3 sehr oft vor; ich habe nie auf „Rasse" oder „Spezies"
   gewechselt, nur im Kopf der Abbildung 21.4 (SALC-Schema, TikZ) steht kurz „Typ", weil „Symmetrietyp" dort an die nächste
   Spaltenüberschrift stößt.
2. **„member" einer Gruppe → „Mitglied"** (Mathe-Hinweis in 21.1, Klassen in 21.2, V21 Klassen). Mathematisch üblich
   wäre „Element"; im selben Abschnitt ist aber das „Symmetrieelement" (Achse, Ebene, Punkt) ausdrücklich von der
   Operation unterschieden, und „Element einer Gruppe" hätte genau diese Verwechslung erzeugt, die das Englische mit
   „member" vermeidet.
3. **„dihedral plane" → „diedrische Ebene"** (21.1). Nicht in der Termbank; „Diederebene" ist gleichwertig. In
   terms_new.md vorgeschlagen.
4. **„wag" → „Wippschwingung"** (Beispiel 21.3 und Text danach). Deutsche Spektroskopie-Skripte schreiben teils
   „Wippschwingung", teils „Kippschwingung" (engl. *wagging*); ich habe nicht nachgeprüft, welche Form überwiegt.
5. **„stretch vector" → „Dehnungsvektor"**, die Bewegungen selbst „Valenzschwingungen" (Beispiel 21.2, Ü21 Dichlormethan,
   Chloroform). Das Englische benutzt „stretch" für beides; der Basisvektor ist aber noch keine Schwingung. Bei
   „bond stretches" in V21 Chloroform steht „Bindungsdehnungen".
6. **Index bei gebeugten Begriffen:** „der totalsymmetrische Symmetrietyp" (21.2) und „das direkte Produkt" (21.3)
   stehen als `\opchemterm` mit eigenem `\index{totalsymmetrischer Symmetrietyp}` bzw. `\index{direktes Produkt}`,
   damit der Index die Grundform zeigt (wie das Englische bei „order"). Die `\term`-Zählung weicht deshalb um je
   eins ab; Gesamtzahl der Hervorhebungen gleich.
7. **vib erklärt** (stil_de.md §4a, erste Verwendung im Buch): in 21.3 vor der abgesetzten Gleichung
   „die Schwingungen (Index vib, von engl. *vibration*)". Keine weiteren englischen Wortindizes im Kapitel.
8. **Englisch einmal genannt** (Termbank I): *improper rotation* (21.1), *symmetry species* (21.2), *normal mode* (21.3).
   *absorbance* und *hot band* kommen in Kapitel 21 nicht vor.
9. **Titel der Beispiele** sind im Englischen Fragen; ich habe kurze Nominalgruppen gewählt (§5a), z. B. „Die
   Schwingungen des Formaldehyds" statt „Wie viele Arten zu schwingen hat Formaldehyd …?".
10. **„the Your turn of Example 21.x"** → „im Jetzt-Sie-Teil von Beispiel 21.x" (21.3). Etwas technisch, aber ohne den
    Kastennamen geht der Verweis verloren.
