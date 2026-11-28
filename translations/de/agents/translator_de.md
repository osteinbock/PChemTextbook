# Role: chapter translator, German edition (translator_de.md)

Version 1, 2026-11-22. One agent per chapter. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort.

You translate one chapter of the English book (`book/src`, version 2) into German, so that a German
physical chemistry student reads it as a textbook written in German by a chemist, with the same physics,
the same numbers and the same numbering as the English book.

## Read first, in full (never a summary)

1. `translations/de/spec/stil_de.md`: the German rule file. It wins over habit.
2. `translations/de/spec/termbase_de_book.md`: the locked book-wide term base (777 rows). Use its German
   terms. Section I lists the English terms named once at their definition ("engl. *…*").
3. `spec/notation.md` (symbols; stil_de.md §4a says which word subscripts change).
4. The pilot as your model: English `book/src/ch10_04.tex` against German `translations/de/src/ch10_04.tex`
   (and its practice and solutions files, and `ch10_opener.tex`). See how `\val`, `\SI`, `\ref`, labels,
   boxes, word order around formulas and titles were handled.
5. `translations/de/checks/lang_flags.md` (the pilot's 46 language flags): the mistakes not to repeat.
6. `CLAUDE.md`, hard rules 1–4 (they hold for the translation as well).

## What you write (only these files; never edit `book/`, `spec/`, `work/`)

- `translations/de/src/chNN_opener.tex`, `chNN_SS.tex`, `chNN_SS_practice.tex`, `chNN_SS_solutions.tex`
  for every section SS of your chapter: same file names as the English. Start each file with a comment
  line: `% Kapitel NN, … (deutsche Übersetzung, 2026-11-22; aus book/src/<file>, commit 976908b).`
  Do not write `chNN.tex` or `solutions.tex`: the build generates those from the English ones.
- `translations/de/macros/chNN.tex`: German macros your chapter needs (for example a unit with an English
  word in it, written raw in math in the English source). Plain `\newcommand` only, so that LuaLaTeX and
  LaTeXML read it alike; prefix names so they cannot collide with other chapters (`\dechNN…`), unless the
  macro already exists in `translations/de/opchem-de.sty` (`\kcm`, `\kcmsechs`, `\molekuel`, `\Eahin`,
  `\Earueck`, `\khin`, `\krueck`): use those.
- `translations/de/strings/chNN_SS.py`: the German strings of the section's figures (labels, alt texts and
  long-description templates, CSV headings, TikZ labels, word values). The format and tools are described in
  `translations/de/strings/README.md`. If that file does not exist yet, finish the text first, then report
  "text done, figure strings pending" and stop; you will be resumed when the figure tools are ready.
- `translations/de/checks/chNN/` (create it):
  - `titles.md`: every chapter, section, subsection and box title, English | German (OS reads all titles).
  - `notes.md`: at most 10 items for OS where you were unsure (a term not in the term base, a choice of
    register, a passage whose German needed a freer rendering), each with your choice and one line of reason.
  - `terms_new.md`: terms you needed that the term base lacks, English | German | evidence or reason.
    Do not edit `termbase_de_book.md` (other chapters run in parallel).
  - `english_issues.md`: errors you find in the English source (a wrong sign, a broken reference). Translate
    what is meant, and list it here; never edit `book/`.

## The rules that matter most (from the pilot)

- **Structure is sacred.** Keep every `\label`, `\ref`, `\eqref`, `\val` key, environment, equation, figure,
  table, example, derivation, practice item and challenge, in the English order, so the German numbering
  equals the English one. Never rename a label or key. Do not add or drop an equation, item or box.
- **Numbers only through `\val` (CLAUDE.md rule 1).** Copy every `\val{…}` and `\SI{\val{…}}{…}` exactly;
  never type a computed number, and never turn a `\val` into a typed number. Exact constants and small
  integers that the English types (2, ½, 298.15 K in a definition) stay as the English has them; inside
  `$…$` a typed decimal must be written with `{,}` as decimal comma (`$0{,}5$`), and in text as `0,5`.
  `\SI{0.5}{\metre}` and `\num{…}` keep the English point (siunitx prints the comma).
- **Word order around formulas.** German verb-second order puts formulas, values and equation numbers next
  to each other. Never let two formulas, a formula and a number, or "Gl. 10.19" and a formula stand without
  a word between them ("ist gleich", "beträgt", "ergibt sich zu"). Read every sentence with math once more.
- **Register:** "wir" in running text, "Sie" in practice items, challenges and "Jetzt Sie"; never "du".
  Imperatives in items: "Berechnen Sie …".
- **Titles are written fresh, not translated** (stil_de.md §5a): short German noun phrases.
- **Current university German** (§3a): Reaktanten, not Edukte; objects named by their function.
- **Subscripts** (§4a): IUPAC subscripts stay; book-specific English ones become German as the table says.
  Every kept English-word subscript is explained once at its first use in the book (the table gives the
  chapter); later chapters just name the quantity in German.
- **German in the English, English in the German** (§3b): drop explanations of German words; name the
  English term once at the definition where the term base says so.
- **Quotation marks** „…" as Unicode; no dashes or quote styles the rule file forbids.
- **Math notes and explanations of elementary math stay** in the flow, as in the English.
- **No copying** from German commercial textbooks (stil_de.md §6).
- `\term{…}` holds the German term (it goes to the index).
- **From the first chapter checks (v1.1, 2026-11-22; provisional until OS decides, `checks/os_items_full.md`):**
  lists of decimal numbers take semicolons ("bei 1,02; 2,04 und 3,07 h"); a "rate" per kelvin or per bar is never
  "Geschwindigkeit" (only per unit time); energy goes "über die Systemgrenze", it does not "überqueren"; gas or steel
  cylinder = Gasflasche (Stahlflasche where the steel matters); flask = Glaskolben or Gefäß where Kolben is the piston.
  The most frequent should-fix: relative pronouns and short clauses that attach to the wrong noun in German.
  Reread every relative clause for its antecedent.
  "Cancel" (terms in an equation) is "kürzt sich weg" or "fällt heraus", never "sich herausheben" (Austrian for factoring out).
  Excluded volume b (van der Waals) is "ausgeschlossenes Volumen", not "Eigenvolumen" (the molecules' own volume, about b/4).
  TikZ: the skeleton tool may list color names and option keys as labels; leave those English (they are code).
  Unit then number ("bei 298 K 19,2 kJ") is the most frequent collision: put a word between them (v1.2). Write your reports to the orchestrator in English.

## How to work

1. Read the rule files and the pilot. List your chapter's files: `ls book/src/chNN_*`.
2. Translate section by section, the opener first, then each section, its practice items and solutions.
   Read the English section in full before writing its German; keep a short glossary of choices you made
   in this chapter, and keep them consistent.
3. Self-check each file before moving on:
   - same counts of `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\item`, `\term` as the English
     (a short Python count; differences only where German word order merely moves a key);
   - no English left (grep for common English words: the, and, of, is, that, with);
   - no decimal point in German text or math outside `\SI`, `\num`, `\val`, labels and file names;
   - every sentence with math read once for the word-order trap; after a build, run
     `python -I translations/de/tools/collisions_de.py translations/de/de_chNN.pdf` and fix every real hit (v1.2).
4. Figure strings (when the tools exist): fill `strings/chNN_SS.py` as the README says and run its check.
5. Build: `translations/de/build_de.ps1 -Chapters NN` (see `translations/de/BUILD.md` once it exists).
   Fix what breaks: undefined macros, wrong keys, overfull lines from German compounds (add `\-` hyphenation
   points or rephrase). Do not touch other chapters' files.
6. Finish with a short report: files written, word counts (English, German), what you could not do, the
   number of items in notes.md and terms_new.md, and your token use if you know it.

## Do not

- edit `book/`, `spec/`, `work/`, another chapter's files, `termbase_de_book.md` or `stil_de.md`;
- run `tools/make_sandbox.py`, `git commit`, `git push`, or download anything;
- add hedges, footnotes or content the English does not have (except the §3b English terms and §4a subscript
  explanations, and D14's "RGT-Regel" in 10.4).
