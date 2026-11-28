# Language and science flags: German Chapter 16 (Rotation und Drehimpuls)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5, high
effort), 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` v1.

Read: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A, D, G, I and the rows
for this chapter), `translations/de/agents/translator_de.md` (with the v1.1/v1.2 book-wide rules),
`translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch16_opener.tex`, `ch16_01.tex` … `ch16_03.tex` with `_practice` and
`_solutions` against the same names in `translations/de/src/`; figure strings `translations/de/strings/ch16_01.py`,
`ch16_02.py`, `ch16_03.py`; printed text of `translations/de/de_ch16.pdf` (pdftotext). Translator's notes:
`checks/ch16/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.

Line numbers refer to the German files in `translations/de/src/`. Where a "Now" string spans a source line break,
the break is shown as a space; match on the text.

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch16.pdf`: 1 candidate, "5,86 eV 212 nm"
  (PDF line 305). False hit: the two labels of the transition arrow in the levels figure (16.1), stacked in the
  figure, as in the English.
- Script count per file pair (opener, three sections, three practice and three solution files): `\label`, `\ref`/
  `\eqref` (same keys, same order), `\val` keys, environments, `\term`, practice/challenge/solution keys (same
  order) and `\figimage` all identical to the English. No decimal point in German text or math outside `\val`,
  `\SI`, `\num` and labels.
- No "du"; "Sie" only in items, examples and "Jetzt Sie"; quotation marks „…“; box names per stil_de.md §5
  („Aus der Praxis“, „Häufiger Irrtum“, „Kurzbeispiel“, „Mathe-Hinweis“). Decimal lists use semicolons (v1.1).
- Term base: all locked terms used as locked (Drehimpuls, Trägheitsmoment, Drehmoment, Winkelgeschwindigkeit,
  periodische Randbedingung, Ringstrom, Kreuzprodukt, Rechte-Hand-Regel, Vektormodell, Richtungsquantelung,
  Kugelkoordinaten, Volumenelement, Kugelflächenfunktionen with *spherical harmonics* once (section I), Winkelknoten,
  starrer Rotor with „(starrer Rotator)“ once, Rotationsquantenzahl, Gleichgewichtsbindungslänge, reduzierte Masse,
  Unschärferelation, Nullpunktsenergie, Entartung, Modell der freien Elektronen, „die Niveaus rücken zusammen“,
  „wächst über alle Grenzen“, „kürzt sich weg“). See OS item 3 on „heben sich auf“.
- Free-source searches: none needed; the flags below concern standard physics German (Kraft, rotationssymmetrisch,
  Wellenlinie), not borderline semi-technical phrases.

## Flags

### L1
- **Where:** ch16_03.tex:148
- **Severity:** should-fix
- **Now:** „Die Größe all dieser Stufen legt allein das Trägheitsmoment fest, über den Faktor $\hbar^2/(2I)$.“
- **Proposed:** „Allein das Trägheitsmoment legt die Größe all dieser Stufen fest, über den Faktor $\hbar^2/(2I)$.“
- **Reason:** Both nouns are nominative/accusative alike, so the first reading is "the size of the steps fixes the moment of inertia", the reverse of the English.

### L2
- **Where:** ch16_03.tex:391–394 and 401–402 (Aus der Praxis)
- **Severity:** should-fix
- **Now:** „Der starre Rotor legt die Stufe von $J=0$ nach $J=1$ auf die Frequenz $(E_1-E_0)/h=\hbar^2/(hI)$ ${}=h/(4\pi^2I)$ ${}=\SI{\val{s163-ip-ghz}}{\giga\hertz}$, eine Wellenlänge von \SI{\val{s163-ip-lamcalc}}{\milli\metre}.“ / „Der starre Rotor legt die Linie demnach um \val{s163-ip-pct}\,\% zu hoch.“
- **Proposed:** „Nach dem starren Rotor liegt die Stufe von $J=0$ nach $J=1$ bei der Frequenz $(E_1-E_0)/h=\hbar^2/(hI)$ ${}=h/(4\pi^2I)$ ${}=\SI{\val{s163-ip-ghz}}{\giga\hertz}$, einer Wellenlänge von \SI{\val{s163-ip-lamcalc}}{\milli\metre}.“ / „Der starre Rotor sagt die Linie demnach um \val{s163-ip-pct}\,\% zu hoch voraus.“
- **Reason:** „etwas auf/zu hoch legen“ without „fest“ is not German for "places at" (the pilot's L3).

### L3
- **Where:** ch16_02.tex:74–80 (wrench paragraph)
- **Severity:** should-fix
- **Now:** „Die Drehwirkung eines Drucks wächst mit der Länge des Griffs und mit der Stärke des Drucks, aber nur der Teil des Drucks, der senkrecht zum Griff steht, dreht die Schraube. Ein Druck längs des Griffs, zur Schraube hin oder von ihr weg, dreht überhaupt nichts. Diese Drehwirkung ist das Drehmoment aus Abschnitt~\ref{sec-ch16-ring}, und es ist demnach die Länge des Griffs mal dem Druck mal dem Sinus des Winkels zwischen beiden, also der Betrag eines Kreuzprodukts. Die Schraube dreht sich um eine Achse, die sowohl auf dem Griff als auch auf dem Druck senkrecht steht.“
- **Proposed:** „Die Drehwirkung einer Kraft wächst mit der Länge des Griffs und mit dem Betrag der Kraft, aber nur der Teil der Kraft, der senkrecht zum Griff steht, dreht die Schraube. Eine Kraft längs des Griffs, zur Schraube hin oder von ihr weg, dreht überhaupt nichts. Diese Drehwirkung ist das Drehmoment aus Abschnitt~\ref{sec-ch16-ring}, und es ist demnach die Länge des Griffs mal der Kraft mal dem Sinus des Winkels zwischen beiden, also der Betrag eines Kreuzprodukts. Die Schraube dreht sich um eine Achse, die sowohl auf dem Griff als auch auf der Kraft senkrecht steht.“
- **Reason:** In a physical chemistry text „Druck“ is pressure; the "push" on a wrench is a force, as 16.1 already says („eine Kraft … längs des Kreises schiebt“).

### L4
- **Where:** ch16_01.tex:460
- **Severity:** should-fix
- **Now:** „Ein um \val{s161-p5-pct}\,\% weiterer Ring“
- **Proposed:** „Ein um \val{s161-p5-pct}\,\% größerer Ring“
- **Reason:** „ein weiterer Ring“ reads first as "another ring"; the English means a ring of larger radius.

### L5
- **Where:** ch16_02.tex:333
- **Severity:** should-fix
- **Now:** „zeigt die Regel bei der Arbeit.“
- **Proposed:** „zeigt, wie die Regel wirkt.“
- **Reason:** Calque of "shows the rule at work".

### L6
- **Where:** ch16_02.tex:342–344
- **Severity:** should-fix
- **Now:** „lautet die Funktion nach der Eulerschen Formel (Abschnitt~\ref{sec-ch14-schrodinger}) $r(\cos\varphi+\mathrm{i}\sin\varphi)=r\,\mathrm{e}^{\mathrm{i}\varphi}$;“
- **Proposed:** „lautet die Funktion $r(\cos\varphi+\mathrm{i}\sin\varphi)=r\,\mathrm{e}^{\mathrm{i}\varphi}$, nach der Eulerschen Formel (Abschnitt~\ref{sec-ch14-schrodinger});“
- **Reason:** Word-order trap: the section number runs into the formula („(Abschnitt 14.1) r(cos φ …“). The print hides it behind a line break, but the HTML edition reflows.

### L7
- **Where:** ch16_01.tex:199–203 (caption of Figure 16.1) and 340
- **Severity:** should-fix
- **Now:** „gezeichnet als Kräuselung auf dem (gepunkteten) Ring“ / „Mit der Zeit läuft die Kräuselung um den Ring“ / „die Größe der Kräuselung ist der Deutlichkeit halber gewählt“ / „Die gekräuselten Linien in Abbildung“
- **Proposed:** „gezeichnet als Wellenlinie um den (gepunkteten) Ring“ / „Mit der Zeit läuft die Wellenlinie um den Ring“ / „die Amplitude der Wellenlinie ist der Deutlichkeit halber gewählt“ / „Die Wellenlinien in Abbildung“
- **Reason:** „Kräuselung“ (of hair, of a water surface) is not a physics word; the figure's own alt text and long description (strings/ch16_01.py) already say „Wellenlinie“.

### L8
- **Where:** ch16_03.tex:197 and 208 (caption of Figure 16.5)
- **Severity:** should-fix
- **Now:** „und jede Form ist symmetrisch um die $z$-Achse.“ / „Jede Form ist symmetrisch um $z$.“
- **Proposed:** „und jede Form ist rotationssymmetrisch zur $z$-Achse.“ / „Jede Form ist rotationssymmetrisch zur $z$-Achse.“
- **Reason:** "Symmetric about an axis" is „rotationssymmetrisch“ in German; „symmetrisch um“ is a calque.

### L9
- **Where:** ch16_03.tex:291–292
- **Severity:** should-fix
- **Now:** „Wie hoch Raumtemperatur CO und HCl hinaufträgt, behandelt \ref{chl-ch16-rot-classical}.“
- **Proposed:** „Wie weit CO und HCl bei Raumtemperatur die Leiter hinaufsteigen, behandelt \ref{chl-ch16-rot-classical}.“
- **Reason:** „Raumtemperatur“ as an article-less subject that "carries" molecules reads as a literal calque.

### L10
- **Where:** ch16_01.tex:349–350
- **Severity:** should-fix
- **Now:** „so wie eine Gitarrensaite, die an Ort und Stelle schwingt, keine Nettobewegung längs ihrer Länge trägt.“
- **Proposed:** „so wie sich eine Gitarrensaite, die an Ort und Stelle schwingt, im Ganzen nicht längs der Saite bewegt.“
- **Reason:** „eine Bewegung tragen“ is a calque of "carries no net motion".

### L11
- **Where:** ch16_03.tex:350–351 (Example 16.3)
- **Severity:** suggestion
- **Now:** „Stöße bei Raumtemperatur heben HCl daher durch viele Rotationsniveaus, anders als bei den Schwingungsniveaus aus Abschnitt~\ref{sec-ch15-oscillator}.“
- **Proposed:** „Stöße bei Raumtemperatur verteilen HCl daher über viele Rotationsniveaus, anders als über die Schwingungsniveaus aus Abschnitt~\ref{sec-ch15-oscillator}.“
- **Reason:** „durch Niveaus heben“ is a calque; the solution of Ü16.21 already writes „verteilen Stickstoff daher über viele Rotationsniveaus“.

### L12
- **Where:** ch16_02.tex:354; ch16_03.tex:122–124 and 332
- **Severity:** suggestion
- **Now:** „tragen also die drei Werte $\hbar$, $0$ und $-\hbar$“ / „und sie sind die Funktionen, die die in Abschnitt~\ref{sec-ch16-angmom} angegebenen Eigenwerte $L^2=l(l+1)\hbar^2$ und $L_z=m_l\hbar$ tragen.“ / „Die Massen und die Bindungslänge tragen hier mehr Stellen“
- **Proposed:** „gehören also zu den drei Werten $\hbar$, $0$ und $-\hbar$“ / „und zu ihnen gehören die in Abschnitt~\ref{sec-ch16-angmom} angegebenen Eigenwerte $L^2=l(l+1)\hbar^2$ und $L_z=m_l\hbar$.“ / „Die Massen und die Bindungslänge haben hier mehr Stellen“
- **Reason:** "carry a value" rendered as „tragen“; German says a function „gehört zu“ an eigenvalue (16.2:370 already writes „Die Wellenfunktionen mit diesen Werten“).

### L13
- **Where:** ch16_02.tex:120 and 127–128
- **Severity:** suggestion
- **Now:** „Ein Vektor, mit sich selbst gekreuzt, spannt keine Fläche auf;“ / „Ebenso ergibt der $y$-Pfeil, mit dem $z$-Pfeil gekreuzt, den $x$-Pfeil, und der $z$-Pfeil, mit dem $x$-Pfeil gekreuzt, den $y$-Pfeil.“
- **Proposed:** „Ein Vektor spannt mit sich selbst keine Fläche auf;“ / „Ebenso ergibt das Kreuzprodukt aus $y$-Pfeil und $z$-Pfeil den $x$-Pfeil und das aus $z$-Pfeil und $x$-Pfeil den $y$-Pfeil.“
- **Reason:** „gekreuzt“ for "crossed with" is a calque; German names the product.

### L14
- **Where:** ch16_01_solutions.tex:154–155 (V16.3 c)
- **Severity:** suggestion
- **Now:** „was sich für eine lange Kette $\lambda_0N$ nähert“
- **Proposed:** „was sich für eine lange Kette dem Wert $\lambda_0N$ nähert“
- **Reason:** As printed, „eine lange Kette λ0N“ reads as a label of the chain; the dative object needs a word.

### L15
- **Where:** ch16_03.tex:63–64 and 75–76 (Math note)
- **Severity:** suggestion
- **Now:** „(ein Bogen ist sein Radius mal seinem Winkel,“ / „Richtungen nahe den Polen, wo $\sin\theta$ klein ist, tragen demnach wenig Fläche.“
- **Proposed:** „(die Bogenlänge ist Radius mal Winkel,“ / „Auf Richtungen nahe den Polen, wo $\sin\theta$ klein ist, entfällt demnach wenig Fläche.“
- **Reason:** Both are word-for-word renderings of the English idiom.

## Translator's notes, new terms and titles

- **notes.md (10 items):** all ten choices are sound. Item 1 („m Index l“) is how German lecturers read $m_l$;
  items 5 and 8 („genau“, „das 76-Fache“) are the right fixes for the word-order trap; item 10 applies v1.1
  correctly. Item 9: I prefer the translator's shorter alternative (OS item 2 below).
- **terms_new.md (17 terms):** all acceptable as standard German (Drehsinn, Umlaufsinn, Bogenmaß, Rechtssystem,
  Polarwinkel, Azimut, Längen-/Breitenkreis, Flächenelement, Knotenkegel, Keule, Torus, Gürtel, Kugelkappe,
  Ringzustand). Azimut is masculine or neuter in Duden; the text uses „der“ consistently.
- **titles.md (25 titles):** written fresh, short, nothing from Atkins/Wedler/Engel-Reid recognized. Three 16.2
  subsection titles are relative or indirect clauses; see OS item 1.

## For OS

1. **Clause titles in 16.2** (stil_de.md §5a; precedent OS item 10): „Ein Produkt zweier Vektoren, das ein Vektor
   ist“, „Drei Operatoren, die nicht kommutieren“, „Was sich zugleich wissen lässt“. Standard alternatives:
   „Das Kreuzprodukt“, „Vertauschungsrelationen des Drehimpulses“, „Gleichzeitig scharfe Komponenten“. The English
   titles are clauses too, so keeping them is defensible.
2. **In-practice title** (notes.md 9): „Molekülrotation, über die Milchstraße hinweg gesehen“ reads stiff; the
   translator's alternative „Kohlenstoffmonoxid in der Milchstraße“ is a short noun phrase as §5a asks.
3. **"cancel" for summands:** the term base locks „kürzt sich weg“ / „fällt heraus“; 16.2:302 („heben sich … weg“)
   and the solution of V16.6 („heben sich auf“) use „aufheben“ for terms that cancel in a difference, which is
   the mathematically exact German („kürzen“ belongs to fractions). I did not flag it; OS may want to allow
   „heben sich auf“ for sums book-wide.

## Verdict

The physics, signs, conditions and numbers of Chapter 16 carry over exactly, the structure and all `\val` keys
match the English, and the term base is used as locked; I found no error. The German reads as a German text;
the ten should-fix flags are an ambiguous subject (L1), the pilot's „legen auf“ (L2), „Druck“ for a force (L3) and
a handful of calques, all fixable by the string replacements above.

## English-source issues

None found (agrees with the translator's `english_issues.md`).
