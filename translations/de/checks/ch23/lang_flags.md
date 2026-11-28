# Language and science flags: German Chapter 23 (Elektronenspektroskopie)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5, high
effort), 2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.
Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md` (including the v1.1/v1.2 book-wide rules), `translations/de/checks/os_items_full.md`,
the pilot flags `translations/de/checks/lang_flags.md` (format and defect types), CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch23_opener.tex`, `ch23_01.tex` … `ch23_03.tex` with `_practice` and
`_solutions` against the same names in `translations/de/src/`; figure strings `translations/de/strings/ch23_01.py` …
`ch23_03.py`; printed text of `translations/de/de_ch23_tr.pdf` (pdftotext). Translator's notes in
`translations/de/checks/ch23/` (notes.md, terms_new.md, titles.md, english_issues.md).

## Mechanical results

- `collisions_de.py` on `de_ch23_tr.pdf`: 2 candidates, both false hits (a figure label pair "λmax = 451,0 nm" next to
  "476 nm" in Abbildung 23.1; the box heading "Lösung" followed by "In 10,0 s"). Reading every sentence with math
  found no further collision; the translation puts a word between formulas and values throughout ("gleich", "den
  Wert", "beträgt").
- Script count over all ten files: `\label`, `\ref`/`\eqref`, `\val` keys, environments, `\term`/`\opchemterm`,
  practice and challenge items, solutions, `\step` and `\figimage` match the English exactly. `\val` keys change
  position only where German word order moves them (opener 2, 23.2 4, 23.3 7, Ü 23.3 4); all correct.
- No decimal point in German text or math outside `\SI`, `\num`, `\val`, labels and the table format spec. No "du",
  no "Sie" in running text, „…" quotes, percent with thin space (`\,\%`) everywhere.
- Term base used as locked: Extinktion, molarer Extinktionskoeffizient, Intersystem Crossing (ISC, once „auch
  Interkombination"), innere Umwandlung (engl. *internal conversion*, IC), Schwingungsrelaxation, Kasha-Regel,
  Stokes-Verschiebung, Spiegelbildregel, Quantenausbeute, primäre Quantenausbeute, Löschung (Fluoreszenzlöschung,
  englisch *quenching*), Quencher, Stern-Volmer-Gleichung, Förster-Resonanzenergietransfer (FRET), Förster-Radius,
  Besetzungsinversion, Pumpen, Drei-/Vierniveaulaser, metastabiles Niveau, Besetzung, Laporte-Regel, vibronische
  Kopplung, vertikaler Übergang, Franck-Condon-Prinzip/-Faktor, Schwingungsprogression, Chromophor,
  Charge-Transfer-Übergang, Komplementärfarbe, Lambert-Beersches Gesetz, Schichtdicke, Chapman-Zyklus, Stoßpartner,
  chemisches Aktinometer, Photoisomerisierung, freie Enthalpie, Quasistationaritätsprinzip, pseudo-erster Ordnung,
  Euler-Verfahren, k_eff. Subscripts abs, em, IC, ISC are explained at first use (§4a). Box names per §5.
- "Geschwindigkeitskonstante der spontanen Emission" (Ch. 17, 17.3, for the English "rates of spontaneous emission")
  and Chapter 23's "radiative Geschwindigkeitskonstante" (for "radiative rate constant") translate different English
  phrases and both use the locked Geschwindigkeitskonstante, never "Rate"; no inconsistency. Ch. 23's own use of
  "spontane Emission" (23.3) matches Ch. 22's \term.

## Flags

### L1
- **Where:** ch23_02.tex:150–152
- **Severity:** should-fix
- **Now:** während ihre Zahl sinkt.
- **Proposed:** während die Zahl der angeregten Moleküle sinkt.
- **Reason:** "ihre" can refer to the feminine "Fluoreszenz" just before it; the English means the number of excited molecules.

### L2
- **Where:** ch23_03.tex:187–188 (Häufiger Irrtum)
- **Severity:** should-fix
- **Now:** mehr Energie als Licht ab, als er erhält.
- **Proposed:** mehr Energie in Form von Licht ab, als er erhält.
- **Reason:** The double "als … als" reads as a comparison with light ("more energy than light"); the sentence becomes hard to parse.

### L3
- **Where:** ch23_03.tex:265
- **Severity:** should-fix
- **Now:** Eine Ausbeute unter eins muss allerdings nicht verschwendete Photonen bedeuten,
- **Proposed:** Eine Ausbeute unter eins bedeutet allerdings nicht unbedingt, dass Photonen verschwendet werden,
- **Reason:** "nicht verschwendete Photonen" reads first as "non-wasted photons", the opposite of the meaning.

### L4
- **Where:** ch23_03.tex:37
- **Severity:** should-fix
- **Now:** Befinden sich mehr Moleküle im oberen Niveau, eine \term{Besetzungsinversion}, so läuft
- **Proposed:** Befinden sich mehr Moleküle im oberen Niveau als im unteren, liegt also eine \term{Besetzungsinversion} vor, so läuft
- **Reason:** A noun in apposition to a whole conditional clause is not German; the comparison also lacks its second term.

### L5
- **Where:** ch23_opener.tex:7
- **Severity:** should-fix
- **Now:** bestrahlt, im Mittel \SI{\val{s232-gfp-tau}}{\nano\second}
- **Proposed:** bestrahlt, und zwar im Mittel \SI{\val{s232-gfp-tau}}{\nano\second}
- **Reason:** After the wenn-clause, "im Mittel 2,9 ns später" attaches to "bestrahlt" (irradiated later); the delay belongs to "leuchtet".

### L6
- **Where:** five places (the English "one half" as a value)
- **Severity:** should-fix
- **Reason:** "einhalb" standing alone as a number is not current German; a German text writes 1/2 (or „die Hälfte"). The English types the fraction in words, so a typed ½ is allowed (translator_de.md, small exact numbers).
- (a) ch23_02.tex:349 — **Now:** Bei $r=R_0$ beträgt die Effizienz einhalb. — **Proposed:** Bei $r=R_0$ beträgt die Effizienz $1/2$.
- (b) ch23_02_solutions.tex:77 — **Now:** Effizienz liegt unter einhalb; — **Proposed:** Effizienz liegt unter $1/2$;
- (c) ch23_03_practice.tex:88 — **Now:** bis $x$ unter einhalb fällt. — **Proposed:** bis $x$ unter $1/2$ fällt.
- (d) ch23_03_solutions.tex:21 — **Now:** Für ein Verhältnis von einhalb ist — **Proposed:** Für ein Verhältnis von $1/2$ ist
- (e) ch23_03_solutions.tex:185 — **Now:** Punkten schneidet einhalb bei — **Proposed:** Punkten schneidet den Wert $1/2$ bei

### L7
- **Where:** ch23_01_practice.tex:79 (V23.3 c)
- **Severity:** should-fix
- **Now:** und schlagen Sie vor, warum die Morse-Kurven es verschieben.
- **Proposed:** und überlegen Sie, warum die Morse-Kurven es verschieben.
- **Reason:** "vorschlagen, warum" is a calque of "suggest why"; German proposes a thing, not a why-clause.

### L8
- **Where:** ch23_01.tex:140
- **Severity:** suggestion
- **Now:** Ein Elektron ordnet sich in etwa einer Periodendauer der Lichtwelle um, die es antreibt;
- **Proposed:** Ein Elektron wechselt sein Orbital in etwa einer Periodendauer der Lichtwelle, die es antreibt;
- **Reason:** A single electron does not "sich umordnen" in German; the English "rearranges" means the change of orbital.

### L9
- **Where:** ch23_03.tex:115
- **Severity:** suggestion
- **Now:** vermeidet diesen Preis, indem sein Übergang
- **Proposed:** zahlt diesen Preis nicht, weil sein Übergang
- **Reason:** "einen Preis vermeiden" is a calque of "avoids that price"; the previous paragraph sets up "Der Preis dafür ist", which "zahlt … nicht" completes.

### L10
- **Where:** ch23_02.tex:216 (Beispiel 23.2, Lösung)
- **Severity:** suggestion
- **Now:** und die strahlungslose Summe
- **Proposed:** und die Summe der strahlungslosen Geschwindigkeitskonstanten
- **Reason:** A sum is not "strahlungslos"; the English shorthand "nonradiative sum" needs its noun in German.

## The translator's notes, new terms and titles

- **notes.md (9 items):** all sound. (1) subscript explanations as §4a asks; k_q and k_T need none. (2) "radiative
  Geschwindigkeitskonstante" / "strahlungslos": acceptable (see "for OS" 1). (3) Förster-Radius as locked. (4)
  Transfereffizienz is the usual German FRET word; the Ch. 4 lock on "Effizienz" concerns heat engines. (5) "Höcker":
  fits a band with two humps; "Nebenmaximum" would not cover the main maximum. (6) the LASER gloss: justified, without it
  "gibt dem Laser seinen Namen" cannot be followed. (7) "Ringversuch", "Richtigkeit … Präzision": correct DIN/ISO 5725
  terms. (8) VR kept as label, explained in the caption: fine. (9) two-line TikZ label: a layout choice, no language issue.
- **terms_new.md (11 rows):** all acceptable as written (radiativ/strahlungslos, Transfereffizienz, Absorptionsquerschnitt,
  Höcker, Löschung durch Stöße, Ringversuch/Blindtest, Richtigkeit/Präzision, Pumpband/Drei-/Vierniveauschema, Lineal,
  Stäbchenzellen/Netzhaut, Leistungsmessgerät). Candidates for the term base: Transfereffizienz, Absorptionsquerschnitt,
  Ringversuch.
- **titles.md (23 titles):** all short German noun phrases in the style of §5a; none is a literal calque, none is taken
  from a German commercial textbook as far as I can tell. "Löschung als zusätzlicher Weg", "Termsymbole von Molekülen",
  "Ein Lineal im Ringversuch" read well.

## Verdict

The chapter is an accurate and fluent translation: every statement, sign, inequality, limit and number reference
carries over, the term base is applied as locked, and the word-order trap is avoided throughout. The flags are local:
five misattachments or ambiguous constructions (L1–L5), the uncommon "einhalb" in five places (L6), one calque in a
challenge (L7), and three optional wording improvements. No errors in physics or math.

## For OS

1. **"radiativ" or "strahlend".** The chapter writes "radiative Geschwindigkeitskonstante" and "radiativer Anteil" but
   "strahlungslos" for nonradiative and "Strahlungsübergänge" in the Jablonski caption. Both "radiativ" (German
   dissertations, "radiative Lebensdauer") and "strahlend" (lecture notes: "strahlende Desaktivierung") are in use; a
   web search gave no clear majority (weak evidence). Keep, unless OS prefers the pair "strahlend / strahlungslos".
2. **Laser "rate equations".** The translation writes "Geschwindigkeitsgleichungen" (stil_de §3: never "Rate");
   German laser physics says "Ratengleichungen". Keep the rule, or name "Ratengleichungen" once in 23.3?

## English-source issues

None found (agreeing with the translator's `english_issues.md`).
