# Language and science flags: German Chapter 21 (Molekülsymmetrie)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read in full: `translations/de/spec/stil_de.md`; `translations/de/agents/translator_de.md`, including the book-wide
rules (v1.1, v1.2); `translations/de/checks/os_items_full.md`; `translations/de/checks/lang_flags.md` (the pilot);
CLAUDE.md rules 1–4. From `translations/de/spec/termbase_de_book.md` I read the header, sections E (Kap. 21–27),
G (fixed phrases) and I, and grepped the rest for the chapter's terms. I compared paragraph by paragraph
`book/src/ch21_opener.tex`, `ch21_01.tex`, `ch21_02.tex` and `ch21_03.tex`, each with `_practice` and `_solutions`,
against the German files of the same names in `translations/de/src/`. I also read `translations/de/strings/ch21_01.py`,
`ch21_02.py` and `ch21_03.py`, the translator's notes in `checks/ch21/`, and the printed text of
`translations/de/de_ch21_tr.pdf` (pdftotext, for word values, capitals and number lists).

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch21_tr.pdf`: 0 candidates. I also read
  every sentence with math and found no formula–formula, formula–number or equation-number–formula collision. The
  translator avoids them with „gleich", „beträgt" and „ergibt sich" (for example 21.2, „die für $C_{2\mathrm{v}}$
  gleich 4 … ist").
- A script count over all ten files gives the same multisets of `\label`, `\ref`/`\eqref`, `\val` keys,
  `\begin{…}`, practice, challenge and solution items, and figures, all in the English order. The counts of `\step`,
  `\SI` and `\term`+`\opchemterm` also match: notes.md item 6, two terms moved to `\opchemterm` with a base-form
  `\index`, leaves the total unchanged.
- Word values: case and grammar are correct in print („fünf Mal so viele", „Drei davon entfallen …", „und eines vom
  Symmetrietyp b1", „womit eine Schwingung … bleibt"). The number lists are integers (wavenumbers 1639, 3801, 3902),
  so the semicolon rule (OS item 7) does not apply.
- Register: „wir" in the text, „Sie" in the items and in „Jetzt Sie", no „du". Quotation marks are „…", and box
  names follow §5. The term base is used as locked throughout. „Symmetrietyp" is used everywhere, with „(auch
  Symmetrierasse; engl. *symmetry species*)" once at the definition. „Inversionszentrum (Symmetriezentrum)" is
  given once. Valenz- and Deformationsschwingung are used, never Biege- or asymmetrisch. The §3b glosses
  (*improper rotation*, *symmetry species*, *normal mode*) match `termwork/english_gloss_candidates.md`.
- §4a: „vib" is explained once at its first use in the book (21.3), as the table requires. The chapter has no other
  word subscripts to translate.

Line numbers refer to `translations/de/src/` unless another file is named.

## Flags

### L1
- **Where:** ch21_02.tex:259–261; ch21_02.tex:448; ch21_03_solutions.tex:44
- **Severity:** should-fix
- **Now:** (a) „beschreibt zum Beispiel alles, was unter $E$ und unter der Molekülebene sein Vorzeichen behält, es aber unter der halben Drehung und unter $\sigma_\mathrm{v}(xz)$ umkehrt." (b) „sofern jede unter der Spiegelebene durch ihr eigenes Atom unverändert bleibt." (c) „wechselt unter $C_2$ und unter der Ebene senkrecht zum Molekül das Vorzeichen."
- **Proposed:** (a) „beschreibt zum Beispiel alles, was unter $E$ und unter der Spiegelung an der Molekülebene sein Vorzeichen behält, es aber unter der halben Drehung und unter der Spiegelung an $\sigma_\mathrm{v}(xz)$ umkehrt." (b) „sofern jede bei der Spiegelung an der Ebene durch ihr eigenes Atom unverändert bleibt." (c) „wechselt unter $C_2$ und unter der Spiegelung an der Ebene senkrecht zum Molekül das Vorzeichen."
- **Reason:** „unter" works with an operation („unter der Inversion"), but with a plane it is first read as a place, "below the molecular plane"; naming the reflection removes the spatial reading.

### L2
- **Where:** ch21_02.tex:393–394
- **Severity:** should-fix
- **Now:** „Die Formel wird für Basen gebraucht, deren Funktionen die Operationen ineinander überführen, etwa die drei N--H-Bindungen des Ammoniaks."
- **Proposed:** „Die Formel wird für Basen gebraucht, deren Funktionen von den Operationen ineinander überführt werden, etwa die drei N--H-Bindungen des Ammoniaks."
- **Reason:** Both nouns are plural, so the reader takes „Funktionen" as the subject ("the functions carry the operations into one another"), which reverses the meaning.

### L3
- **Where:** ch21_03.tex:143 and 147
- **Severity:** suggestion
- **Now:** „Die $\mathrm{a}_1$-Kombination trifft daher auf 2s und $2\mathrm{p}_z$, und die drei Orbitale ergeben …" / „Die $\mathrm{b}_2$-Kombination trifft auf $2\mathrm{p}_y$ und ergibt …"
- **Proposed:** „Die $\mathrm{a}_1$-Kombination kann sich daher mit 2s und $2\mathrm{p}_z$ mischen, und die drei Orbitale ergeben …" / „Die $\mathrm{b}_2$-Kombination mischt sich mit $2\mathrm{p}_y$ und ergibt …"
- **Reason:** „trifft auf" is a calque of "meets"; the sentence before uses „mischen", the German MO word. The short alt text can keep „trifft auf".

### L4
- **Where:** ch21_01.tex:33–34
- **Severity:** suggestion
- **Now:** „Jede Operation bewegt das Molekül um ein geometrisches Gebilde, das an seinem Ort bleibt, eine Gerade, eine Ebene oder einen Punkt, und dieses Gebilde ist das \term{Symmetrieelement}."
- **Proposed:** „Zu jeder Operation gehört ein geometrisches Gebilde, das dabei an seinem Ort bleibt, eine Gerade, eine Ebene oder ein Punkt, und dieses Gebilde ist das \term{Symmetrieelement}."
- **Reason:** „um eine Ebene bewegen" is not German for a reflection (one mirrors „an einer Ebene"); the English "about" does not carry over.

### L5
- **Where:** ch21_03.tex:260–261
- **Severity:** suggestion
- **Now:** „wie das Feld des Lichts die Elektronenwolke verformt, und diese Antwort transformiert sich wie ein Produkt zweier Koordinaten."
- **Proposed:** „wie das Feld des Lichts die Elektronenwolke verformt, und diese Verformung transformiert sich wie ein Produkt zweier Koordinaten."
- **Reason:** „Antwort" for "response" is jargon from linear-response theory; in this sentence it reads like "answer".

### L6
- **Where:** ch21_02.tex:64
- **Severity:** suggestion
- **Now:** „in einer Form fest, die auch dann noch trägt, wenn eine Operation Orbitale mischt."
- **Proposed:** „in einer Form fest, die auch dann noch funktioniert, wenn eine Operation Orbitale mischt."
- **Reason:** „trägt" (carries, as a load) is a strained image for "still works".

### L7
- **Where:** ch21_02.tex:152 and 293–294
- **Severity:** suggestion
- **Now:** „Eine Drehung des Moleküls um eine Drittelumdrehung überführt …" / „Eine Drehung um eine Drittelumdrehung richtet ein p-Orbital …"
- **Proposed:** „Eine Drittelumdrehung des Moleküls überführt …" / „Eine Drittelumdrehung richtet ein p-Orbital …"
- **Reason:** „Drehung um eine Drittelumdrehung" says "turn" twice; 21.1 already writes „$C_3$ um eine Drittelumdrehung" correctly.

### L8
- **Where:** ch21_03.tex:121
- **Severity:** suggestion
- **Now:** „Eine Kombination äquivalenter Orbitale, die auf diese Weise so gebildet ist, dass sie zu einem einzigen Symmetrietyp gehört, …"
- **Proposed:** „Eine Kombination äquivalenter Orbitale, die so gebildet ist, dass sie zu einem einzigen Symmetrietyp gehört, …"
- **Reason:** „auf diese Weise so" doubles the "so".

## Translator's notes, new terms and titles

- **notes.md:** Items 1, 3–10 are agreed. On item 4, German Wikipedia „Molekülschwingung" lists „Wippschwingung
  (englisch: wagging)", „Scherschwingung", „Schaukelschwingung" and „Drehschwingung", and does not have
  „Kippschwingung", which is also the electronics term for a relaxation oscillation; „Wippschwingung" is right. On
  item 3, German Wikipedia „Schoenflies-Symbolik" writes „diagonale Symmetrieebene" for d, while scripts also use
  „diedrisch"; „diedrische Ebene" is acceptable (one search, weak evidence). Item 2 („Mitglied") goes to OS, below.
- **terms_new.md (18):** 17 are standard and fine: Zähligkeit, Gruppentafel, Abgeschlossenheit/Assoziativität/Inverses,
  Hauptdrehung, Spur, Einheitsmatrix, Keule, Grundschwingungsbande, Ringatmungsschwingung, gleich-/gegenphasig,
  Untergruppe, aufspannen, gestaffelt/ekliptisch, Schoenflies-Symbole, Dehnungsvektor, Wippschwingung and diedrische
  Ebene. „Dehnungsvektor" has no source, but it is clear and keeps the basis vector apart from the vibration.
  „Mitglied" goes to OS.
- **titles.md:** All titles are short noun phrases written fresh (§5a), with no literal renderings and nothing
  borrowed beyond standard terms. „Dipolmoment und Chiralität" (for "What the group forbids") and „IR- und
  Raman-Aktivität" (for "Which vibrations a spectrometer sees") lose the English twist but are what a German
  lecture script would write. I did not check them against the German Atkins or Wedler contents pages (no access;
  stil_de.md §6).

## Counts

| Severity | Count |
| --- | --- |
| error | 0 |
| should-fix | 2 |
| suggestion | 6 |
| **total** | **8** |

## Verdict

The physics carries over exactly: every group, character, product, sign and selection rule means what the English
means, and I found no weakened or changed claim. The German reads like a careful German lecture script on group
theory, the term base is followed throughout, and no word-order collision is left. The two should-fix items are
readings that attach to the wrong noun („unter der Molekülebene" read as a place; a plural subject read backwards).
The chapter is ready once they are fixed.

## For OS

1. **„member" of a group: „Mitglied" or „Element"** (Mathe-Hinweis 21.1, Klassen 21.2, V21 classes). German
   mathematics says „Element einer Gruppe", and „Mitglied" reads like a club. The translator chose „Mitglied" so
   that „Element" does not collide with „Symmetrieelement" (axis, plane, point) in the same section. German chemistry
   scripts usually say „Gruppenelemente sind die Symmetrieoperationen", but that adds a clarification the English
   does not have. My lean: keep „Mitglied" for classes and use „Element (hier: Operation)" once in the Mathe-Hinweis
   if OS accepts the addition; otherwise keep „Mitglied" throughout.
2. **Table heading „Linear, Rotationen"** (Tabellen 21.2, 21.3): a bare adjective as a column heading is unusual in
   German („Lineare Funktionen, Rotationen" would be clearer, if the column width allows). Layout question, so OS
   decides.

## English-source issues

None found. The English solution to the challenge `chl-ch21-chr-classes` (b) is loose: "lists … can hold at most
as many … members as they have entries". The German follows it faithfully. This is not an error.
