# German fluency pass: flags for OS (not applied; the current text stays unless OS decides)

## ch00

None. Every proposal was checked against `book/src/ch00_*.tex` after judging the German; each keeps all statements,
conditions, signs and numbers. Five rewrites make explicit what the English leaves to word order, and OS may want to
see them: F81 adds the comparison "wie sein Ölfilm" (the English "7 times as thick" compares the soap films with
Rayleigh's film); F97 replaces "darunter" by "unter dem der Exponentialfunktion" (the English "below it"); F2 renders
"with" as "sie arbeitet mit"; F73 adds "einige" before "Gewohnheiten" to front the list; F42 moves the proportionality
of activity and number of nuclei into its own sentence after the question's condition.

## ch01

None. Every proposed rewrite was checked against `book/src/ch01_*.tex` and keeps all statements, conditions, signs
and numbers. Three rewrites add a word for clarity that the English carries by context: "im Rohr" (F17), "zugleich"
(F89) and "der anderen Moleküle" for "of them" (F49); F19 drops "Quecksilbersäule" from the unit name after
"Höhe einer Quecksilbersäule", where it repeats.

## ch02

Not for the fixer; each needs OS's decision.

**OS1** · Where: ch02_01_solutions.tex:45 · Severity: suggestion · Pattern: C
Now:
```tex
an ein Wasserbad, das seine Temperatur konstant hält.}
```
Proposed:
```tex
an ein Wasserbad, das die Temperatur des Gases konstant hält.}
```
Reason: "seine" can be the bath's own temperature or the gas's. The English ("a water bath that holds its
temperature constant") is ambiguous in the same way; the argument (ΔU = 0 because T is constant) needs the gas's
temperature, so I read it so, but could not confirm it from the English.

**OS2** · Where: ch02_04.tex:257–258 · Severity: suggestion · Pattern: D
Now:
```tex
Durchgezogene Kurve, Adiabate ($pV^\gamma$ konstant); gestrichelte
  Kurve, Isotherme ($pV$ konstant).
```
Proposed:
```tex
Durchgezogene Kurve: Adiabate ($pV^\gamma$ konstant); gestrichelte
  Kurve: Isotherme ($pV$ konstant).
```
Reason: the legend form "Durchgezogene Kurve, Adiabate" copies the English caption convention ("Solid curve,
adiabat"); German captions use a colon. The same form recurs book-wide (for example ch04_03.tex:156), so this is a
convention question for OS rather than a Chapter 2 fix.

## ch03

None. Every proposed rewrite was checked against `book/src/ch03_*.tex`; each keeps all statements, conditions, signs
and numbers. Two value keys were checked in `work/ch03/03-02/final/compute/ch03_02.py`, because the German apposition
misattributes them: `s32-bz-3` is three times the cyclohexene value (F62), and `s32-p2-3qe` is three times the
quick-example error (F110).

Note for English 2.1 (not a German flag): the English has the same misleading apposition in both places
(`book/src/ch03_02.tex`, "three times the value for cyclohexene, \SI{\val{s32-bz-3}}…"; `ch03_02_solutions.tex`,
"close to three times the error …, \SI{\val{s32-p2-3qe}}…").

## ch04

1. F79 (ch04_03.tex:440, "Beide Grenzen wachsen unbegrenzt"): the locked phrase for "grow without bound" is "wachsen
   über alle Grenzen" (termbase G), which here would read "Beide Grenzen wachsen über alle Grenzen". I propose "Beide
   Obergrenzen werden beliebig groß"; the alternative within the term base is "Beide Schranken wachsen über alle
   Grenzen". Meaning is not in doubt, only which wording you prefer.

## ch05

1. Legend-style captions, ch05_02.tex:458–463 (Joule–Thomson figure): "offene Kreise, Messwerte, wie sie eine an die
   Messungen angepasste Referenz-Zustandsgleichung wiedergibt; gestrichelte Linie, die Van-der-Waals-Abschätzung …"
   copies the English "open circles, measured; dashed line, …" convention and reads stiffly in German ("Offene
   Kreise: Messwerte …; gestrichelte Linie: …" or full sentences would be usual). Not flagged, because the same
   convention runs through the captions of the whole book; a book-wide decision.

Every proposed rewrite was checked against `book/src/ch05_*.tex`; each keeps all statements, conditions, signs and
numbers. A few rewrites add a connective or a noun that the English carries by word order or context: "Damit" (F15,
F94), "Der Grund:" (F83), "wegen" (F12), "und zwar" (F59, F68), "dabei" (F51), "dort" (F101), "Teil" (F74) and the
explicit product "$TS_\mathrm{m}$" (F58, the English "adds $S_\mathrm{m}$ through the first factor" of that product).

## ch06

1. 6.4, "Aus der Praxis: Siedesteine und Siedeverzug" (ch06_04.tex:427–430): "wächst, sobald der Dampfdruck
   höchstens \SI{\val{s64-ip-pb}}{\bar} erreicht (die eingeschlossene Luft hilft dabei)". The German follows the English ("reaches at
   most …"), and "sobald … höchstens … erreicht" is odd in both languages: a threshold is reached, not reached "at
   most". No rewrite proposed; if the intended statement is "the threshold is at most this value, because the air
   helps", the English should say so first (English 2.1).

Every proposal above was checked against `book/src/ch06_*.tex` and keeps all statements, conditions, signs and
numbers. Some add a connective that the English carries by word order or punctuation: "dagegen" (F1, F2, F6, F51, F57),
"also" (F32, F40, F86, F110, F127) and "dann" (F21, F37, F38, F113).

## ch07

None. Every proposed rewrite was checked against `book/src/ch07*.tex`; each keeps all statements, conditions,
signs and numbers. A few rewrites add a connective that the English carries by word order or punctuation:
"zuerst" (F124), "daher" (F78, in place of "sodass"), "ganz" (F39, for "any"), "aber" (F41), "dagegen" (F40, for
"against"), "zudem" (F168), "Alternativ" (F129, for "or"), "also" (F55, F119) and "und zwar" (F128, F160).

## ch08

None. Every proposed rewrite was checked against `book/src/ch08_*.tex`; each keeps all statements, conditions,
signs and numbers. Small connectives added where the English carries the link by word order: "zudem" (F117),
"dann" (F6), "also" (F43), "dabei" (F72, F87), "so" (F40). In F112 "sinkt" states the direction that the English
"pulls the reforming forward" implies (checked against the stored values). F128 repeats the symbol $Q$.

## ch09

Every proposed rewrite was checked against `book/src/ch09_*.tex`; each keeps all statements, conditions, signs and
numbers. Four points for OS:

1. F84: the English says "its potential is the signal that the nerve carries"; "its" may be the cell's or the
   "reaction's". The proposal reads "das Potential der Zelle"; "das Membranpotential" would anticipate a term that
   9.3 defines later.
2. F104: the English apposition "the Nernst slope of Section 9.2" follows both values (for $z=1$ and for
   $z=2$), although 9.2 defines the Nernst slope as $RT\ln10/F$. The proposal keeps that reading; an English 2.1 fix
   ("the Nernst slope divided by $z$") would be a content change, not a fluency one.
3. Connectives added where the English carries the link by word order or comma: "so" (F4), "eigenen" (F24), "dabei"
   (F28), "also" (F16, F95), "und zwar" (F65), "damit" (F89), "erwartungsgemäß" for "as they should" (F81).
4. Outside this role: `ch09_02_solutions.tex` lines 29 and 58 contain hand-typed precision figures ("0{,}01 kJ mol⁻¹",
   "0,1 mV", "1 mV"), taken over from `book/src/ch09_02_solutions.tex` lines 28–29 and 56. Not flagged here; a
   question for rule 1 in English 2.1.

## ch10

None. Every proposed rewrite was checked against `book/src/ch10_*.tex`; each keeps all statements, conditions,
signs and numbers. Two rewrites add a single connective for clarity that the English carries by word order:
"zuerst" (F113) and "aber" (F86); "jedoch" in F4 takes the place of the original "aber".

## ch11

No fluency flag needs OS for its meaning. Every proposal was checked against `book/src/ch11_*.tex`; each keeps all
statements, conditions, signs and numbers. Some rewrites add a single connective that the English carries by word
order or punctuation: "also" (F13, F15, F59, F67, F93, F136, F166, F178), "und damit" (F7, F19, F77, F84, F91, F104,
F127, F176, F177), "dagegen" (F106), "allerdings" (F150, for "obwohl"), "auch" (F52), "jeweils"
(F170), "dann" (F106), "der Quelle" (F70, for "its authors").

One item outside the fluency checker's remit, for OS or the term-base owner:

1. Term base vs. text, 11.2: the term base locks "katalytische Proficiency" for *catalytic proficiency* (Section C,
   marked weak evidence), but `ch11_02.tex` and F99 use "katalytische Leistungsfähigkeit" with the English gloss.
   The text reads better; if it stands, the term-base row should change. Not flagged as a fluency error, and F99
   keeps the text's term.

## ch12

1. **F31** (`ch12_01_practice.tex`, Ü12.4): the English says "(b) at … bar, both at … K, as in a high-pressure
   cell", which leaves open whether the cell refers to (b) or to both parts. I attached it to (b), the high-pressure
   case; if the English means both, leave the German as it is.
2. **F83** (`ch12_02.tex`, H⁺ + OH⁻): "Erstens … Zweitens" is not in the English, which joins the two parts with
   "and" after "The accepted explanation has two parts". The words only mark the announced two parts.

## ch13

Every proposal was checked against `book/src/ch13_*.tex`; each keeps all statements, conditions, signs and
numbers. Three rewrites shift a word of meaning slightly and need your eye:

1. F85 (13.2, closing paragraph): "in der Größe, in die es gehört" for "the quantity that needs it". The present
   "die es braucht" is ambiguous (either pronoun can be the subject); if "gehört" is too weak, the alternative is
   "in der Größe, die auf das $2\pi$ angewiesen ist" or leaving the sentence.
2. F132 (13.3, Einstein model): "die nach der Überlegung … zu erwarten ist" for "that the reasoning … predicts",
   chosen to remove "die die Überlegung" (both feminine). "Vorhersagen" is lost; the claim is the same.
3. F106 (13.3, Kirchhoff box): "muss man … nur die Stoffe finden" adds "finden". The English says "needs only the
   substances", which has the same oddity; if you prefer, this goes to English 2.1 as well.

## ch14

1. **F38, a meaning point the flag cannot fix.** The English says the plane wave is best regarded as "the idealization
   of a wave packet". The German "als idealisiertes \term{Wellenpaket}" says it is a wave packet, only idealized.
   Matching the English would need "als Idealisierung eines \term{Wellenpakets}", which changes the `\term`
   argument; the role forbids that, so the flag fixes only the ambiguous "die". Decide whether to change the term
   form.
2. **F109 comes from the English.** `book/src/ch14_04_solutions.tex` line 130 has "far below $m_\mathrm{e}$ times its
   square", where "its" also points first to the energies. The German fix names the speed of light; the same words
   would help in English 2.1.

Every other rewrite was checked against `book/src/ch14_*.tex`; each keeps all statements, conditions, signs and
numbers. Seven add a connective that the English carries by word order or punctuation: "dennoch" (F1), "also" (F86,
F102, F105, F108), "dann" (F99), "damit" (F77).

## ch15

The meaning of every flag was checked against `book/src/ch15*.tex`; none is unconfirmed. Two proposals shift a
nuance and deserve a look:

1. **F96** (solution to `prc-ch15-tun-rect`, part c, rectangle with sides 1:2): the English "an arithmetic coincidence of the side ratio, an accidental
   degeneracy" says "Zufall" twice. The proposal ("folgt allein aus der Arithmetik des Seitenverhältnisses; sie ist
   eine zufällige Entartung") keeps "accidental" only once; if OS prefers to keep "Zufall", the alternative is
   "Die Gleichheit ist ein Zufall der Arithmetik; man nennt sie eine zufällige Entartung".
2. **F61** (15.2, linear combinations): the English "each multiplied by a constant" becomes "wobei jede Lösung vorher
   mit einer Konstante multipliziert sein darf". The statement is the same, but "darf" makes the constant an
   allowance rather than part of the description.

## ch16

None whose meaning I could not confirm: every proposal was checked against `book/src/ch16_*.tex` and keeps all
statements, conditions, signs and numbers. Four rewrites add a connective that the English carries by word order:
"und zwar" (F1, F81), "dabei" (F44) and "diese Näherung" (F92, for the box approximation the English calls exact
in the limit). F70 rewords "a real one multiplies it by" as "ist das Produkt von $x+\mathrm{i}y$ mit"; same
statement, no pronoun.

## ch17

Every proposal was checked against `book/src/ch17_*.tex` for statements, conditions, signs and numbers. Two rewrites
resolve an ambiguity that the English shares; OS may want to confirm the reading chosen:

1. **F55** (Ü17.6, He⁺): "for which μ/mₑ = …" can point to the ion or to the alpha particle. The rewrite assigns
   μ/mₑ to the ion, which is the physical meaning (the reduced mass of electron and nucleus).
2. **F128** (17.3, spin–orbit coupling): "Its size is small …, but it is the source of the doublets." The rewrite
   reads "its" as the spin–orbit energy and "it" as the coupling.

## ch18

None. Every proposed rewrite was checked against `book/src/ch18_*.tex`; each keeps all statements, conditions,
signs and numbers. A few rewrites add a word the English carries by word order or punctuation: "damit" (F41, F49),
"Dabei" (F58), "der Fall" (F32), "aber" (F55), "auch" (F71), "dort" (F102), "besprochenen" (F74, for "of
Section 18.2"), "mithilfe" (F84, for "using"). F33 keeps the German perspective of the original ("mit $x$ anstelle von
$x^3$"), where the English says "with $x^3$ in place of $x$"; the meaning is unchanged.

## ch19

Every proposed rewrite was checked against `book/src/ch19_*.tex`; each keeps all statements, conditions, signs and
numbers. Two rewrites rest on my reading of an English pronoun:

1. F30 (19.1, helium): the English "has none to offer" has no noun; I read it as "no unpaired electron" (the
   electron pair needs one from each atom). If OS reads "none" as "no pair", the proposal should say
   "kein Elektron für ein Paar anzubieten".
2. F29 (19.1, swapped term): the English "and it has no counterpart in classical physics" can refer to the rest of
   the bond or to the swapped term; I chose the rest of the bond ("dieser Teil der Bindung"), the subject of the
   English sentence. Both readings are physically true.

Connectives added for clarity that the English carries by word order: "daher" (F46), "zudem" (F130), "allerdings"
(F38, F72), "dadurch" (F31), "damit" (F17, F108), "also" (F154), "so" (F161).

## ch20

None. Every proposed rewrite was checked against `book/src/ch20_*.tex`; each keeps all statements, conditions,
signs and numbers. Connectives added for clarity that the English carries by word order: "auch" (F2, F161), "also"
(F5, F22, F60, F64, F120, F138, F143, F153), "dagegen" (F6, F31), "dazu" (F71, F161), "Anschließend" (F149).
F54 calls the C2–C3 "link" "Bindung"; the English "middle link, between carbons 2 and 3" means that bond.

## ch21

Every proposed rewrite was checked against `book/src/ch21_*.tex`; each keeps all statements, conditions, signs and
numbers. Four choices of wording deserve OS's eye:

1. **F63** (21.1 solutions, C3v challenge): the English "The rotations combine as turns" is itself terse. The
   proposal "Die Drehungen setzen sich wie Bruchteile einer Umdrehung zusammen" states what the line of products
   shows; OS may prefer a plainer "Für die Drehungen addieren sich die Drehwinkel".
2. **F9** (21.1, identity): "scheint leer" (English "seems empty") becomes "scheint nichts zu bewirken", a slight
   shift from the image to its meaning.
3. **F52** (21.1, allene and D2h): the English "holds no hydrogen atom there" is rendered "hat in dieser Ebene kein
   Wasserstoffatom", reading "there" as the plane into which the reflected hydrogen atom would come.
4. **F87, F89, F91, F95** (21.2, ammonia reflection): "die Ebene durch die x-Achse" replaces "die Ebene, die die
   x-Achse enthält" in four places. A plane through an axis contains it, so the meaning is unchanged;
   "die Ebene, in der die x-Achse liegt" is the longer alternative if OS prefers it.

Rewrites that add a connective the English carries by word order: "dagegen" (F11, F43), "nämlich" (F26, F55, F62),
"und zwar" (F18, F60, F81, F117), "also" (F17, F31), "dann" (F102), "daher" (F60, F118).

## ch22

1. **F83** (22.3, "Abschätzung der Steifigkeit der Bindung, die Abschnitt … umgerechnet hat"). The English relative
   ("the stiffness of the bond, which Section 15 turned into a force constant") is itself open between "estimate" and
   "stiffness". The proposal takes "stiffness" (the force constant is the stiffness); please confirm.

The other proposals change structure only; each was compared with the German original, and every one that moves a
condition, a reference or a value, or replaces a word, was also checked against `book/src/ch22_*.tex`. All keep every
statement, condition, sign and number.
Words added for clarity only: "also" (F82, F169), "auch" (F42, F81), "damit" (F56, F60, F98),
"dagegen" (F99, F105), "der Reihe nach" (F117), "die Größen" (F70, so that a reference number and a formula
do not stand side by side, stil_de §3a). F30 replaces "Streuung" (scattering, in a section on light scattering) with
the locked term "Unschärfe" for "spread"; F132 names "dieser Frequenzfaktor" because "er" would point to the laser.

## ch23

1. F120 (`ch23_03_practice.tex:17–18`): the English is itself ambiguous ("delivers … of light at [the ruby wavelength]
   in each pulse, a value chosen for this item"). The proposal reads the chosen value as the pulse energy, because the ruby
   wavelength is a physical constant of the laser. Please confirm.

Every other proposal was checked against `book/src/ch23_*.tex` and keeps all statements, conditions, signs and
numbers. A few rewrites add a single connective that the English carries by word order: "außerdem" (F10), "damit"
(F58, F90), "also" (F111), "hier" (F94), "dabei" (F129); "Der Chromophor" (F28) and "das Photon" (F97) repeat a noun
instead of a pronoun.

## ch24

None. Every proposed rewrite was checked against `book/src/ch24_*.tex`; each keeps all statements, conditions,
signs and numbers. Small word choices a fixer may want to see: "zuvor" in F15 renders the English pluperfect ("had
sent"); F14 has "deren Ausschlag vergrößern" for "build up its motion"; F64 uses "man", where the English has an
impersonal passive (stil_de §3 allows it); F96 names "die Wasserprotonen" so that number shows subject and object.
The English source was read at its current state (English 2.1), not at the commit the translation was made from.

## ch25

- F69 (ch25_02.tex:226): "Elektronenvolt über dem Grundzustand" renders "electronvolts above"; the proposal adds
  "einige", which the English implies by the plural but does not state.

Every other proposed rewrite was checked against `book/src/ch25_*.tex`; each keeps all statements, conditions, signs
and numbers. Three rewrites add a connective that the English carries by word order: "also" (F130), "daher" (F146)
and "Dadurch" (F132).

## ch26

Every proposed rewrite was checked against `book/src/ch26_*.tex`; each keeps all statements, conditions, signs
and numbers. Three judgment calls for OS:

1. F3: "ein reales Gas" for the English "a real gas" (an actual gas, as opposed to one molecule in a bath). In this
   book "reales Gas" is the term for a non-ideal gas, so I propose "ein wirkliches Gas"; "ein tatsächliches Gas"
   would do as well.
2. F39: the English leaves open whether "$B^*$ depends on the temperature only through $T^*$" is given or is part
   of what the student shows. The rewrite keeps the present German reading (given). If OS wants it as a task:
   "…, und zeigen Sie, dass $B^*$ … nur über $T^*$ von der Temperatur abhängt."
3. F67: the figure legends use "Name, Beschreibung" book-wide. The rewrite drops the article only where "die"
   after the comma reads as a relative pronoun; switching legends to a colon would be a book-wide decision.

Connectives added for clarity, none of which changes content: "also" (F13, F47, F54), "das heißt" (F85),
"nämlich" (F76), "dort" (F7, F95), "damit" (F15, F18, F40), "zusätzlich" (F42, for the English "added").

## ch27

Every rewrite was checked against `book/src/ch27_*.tex`; each keeps all statements, conditions, signs and numbers.
Two proposals change a word as well as the structure, and OS may prefer to decide them:

1. F19: "durch die Barriere hindurchsickert" → "durch die Barriere tunnelt". The English says "leaks through"; the
   German term is named one sentence later, so "tunnelt" anticipates it slightly.
2. F79 and F92: "die Reaktanten bleiben unter ihren eigenen Zuständen im thermischen Gleichgewicht" → "die
   Besetzung der Zustände der Reaktanten bleibt im thermischen Gleichgewicht". Same physics, stated through the
   locked term "Besetzung"; both places should change together.

Connectives added where the English carries the link by word order: "Zudem" (F11), "Dann" (F74), "dann" (F80),
"Damit" (F33), "Dabei" (F29, F58, F63), "so bei" (F41).

