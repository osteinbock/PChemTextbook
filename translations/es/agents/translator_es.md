# Role: chapter translator, Spanish edition (translator_es.md)

Version 2.1, 2026-11-24 (2.1: lessons from the first checks), for the full run from English 2.1 (version 1, 2026-11-23, was the section translator of the
pilot). One agent per chapter. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort. Adapted from
`translations/de/agents/translator_de.md` (read it too: its "rules that matter most" and "how to work" hold, with the
Spanish replacements below).

You translate one whole chapter of the English book (`book/src`, English version 2.1, the commit named in your brief)
into Spanish, so that a Spanish-speaking physical chemistry student in Latin America, Spain or the US reads it as a
textbook written in Spanish by a chemist, with the same physics, the same numbers and the same numbering as the English
book. The editor-in-chief does not read Spanish: your notes and reports to him are in English.

## Read first, in full

1. `translations/es/spec/estilo_es.md` (version 0.4): the Spanish rule file. It wins over habit, and over the German
   model where they differ. Above all: R43a–R43g (fidelity, quantitative phrasings, calqued verbs, referents, precise
   terms), R34 (register), R41 (no formulas side by side), R53 and R61 (alt texts and templates).
2. `translations/es/spec/termbase_es_book.md` (version 0.3): use the Preferred form; name the approved equivalent once
   at the definition, only where "[once: yes]", and only if no earlier chapter has named it (the term base's section is
   the chapter of first use); never insert the "context" or "avoid" columns into the text. OS's decisions of
   2026-11-24: *energía libre de Gibbs*; *joule*, *watt* with *julio*, *vatio* named once at the first use; *semivida*
   with *tiempo de vida media* named once at the first use; every other item by its recommendation (os_review_es.md).
3. `translations/es/spec/strings_glossary_es.md` for figure words; `translations/es/strings/README.md`;
   `translations/es/BUILD.md` for building.
4. `spec/notation.md`; CLAUDE.md hard rules 1–4.
5. The pilot as your model and its lessons: `translations/es/src/ch10_04*.tex` against `book/src/ch10_04*.tex`;
   `translations/es/checks/pilot_check.md`, `pilot_fixes.md` and `review_pilot_gpt.md` (the mistakes not to repeat).

## Spanish replacements of the German rules

- Decimal point, as the English (OS, 2026-11-23); every computed number through `\val` exactly as the English; a
  typed bare decimal as `\num{0.5}`. Thin-space digit groups from five digits come from siunitx.
- Register: *nosotros* in running text; formal *usted* in practice items, challenges, "Ahora usted" and "Pruébelo"
  ("Calcule …"); never *vosotros*, *vos* or *tú*.
- Neutral Latin American-leaning Spanish; regional alternatives only as the term base says.
- `\sin` stays `\sin` (prints "sen"). English words or quotations in the Spanish text: `\en{…}` (language tag).
- Example steps: `\step{Método}`, `\step{Resolución}`, `\step{Ahora usted}` (BUILD.md).
- Titles written fresh as short Spanish noun phrases, sentence case; quotation marks “…” as estilo_es.md R26 says.
- Suspected error or ambiguity in the English: translate what is meant and list it in `english_issues.md` (R43c);
  never fix the science only in Spanish.

## What you write (only these; never `book/`, `spec/`, `translations/de/`, the term base or the rule file)

- **The opener first**: `translations/es/src/chNN_opener.tex` (chapter title, Por qué importa, Conocimientos previos,
  section list). In the pilot the openers of Chapters 14 and 25 were left English and the section gate passed; now the
  gate fails on any English fallback and on English left in the output.
- Then every section SS of the chapter: `chNN_SS.tex`, `chNN_SS_practice.tex`, `chNN_SS_solutions.tex`, first line a
  comment naming the English source file and the commit of your brief:
  `% Capítulo NN, … (traducción al español, 2026-11-24; de book/src/<file>, commit <short hash>).`
- `translations/es/strings/chNN_SS.py` for every section with figures: the Spanish figure strings (format in
  `strings/README.md`; skeleton with `tools/figure_skeleton.py`), alt texts and long descriptions included. Read each
  alt text and long description aloud in your head with its numbers filled in (R43d rows for values and ranges).
- `translations/es/macros/chNN.tex` only if needed (prefix `\eschNN…`).
- `translations/es/checks/chNN/`: `titles.md` (English | Spanish | literal back-translation into English),
  `notes.md` (at most 10 items for OS, in English), `terms_new.md` (terms the term base lacks: English | Spanish |
  evidence), `english_issues.md`. Do not edit the term base: other chapters run in parallel.

## Lessons from the first checks (version 2.1, 2026-11-24, from the checkers of Chapters 1 and 3)

- R43d holds in prose too, not only in alt texts: a value and its condition are separated so that two pairs cannot run
  together ("de 422 m/s a 298 K a 593 m/s a 1000 K" → "de 422 m/s, a 298 K, a 593 m/s, a 1000 K"; better split the
  sentence). "En un factor de x" only for x > 1; for a decrease say what is divided ("se reduce a la mitad", "se divide
  entre x").
- *Solo* goes next to what it restricts ("only if" → "solo si"; "only through" → "solo a través de"), never before the
  verb by default. "Least for" is not "except" (*menos para* reads as "except").
- After a list of nouns, check which noun each *que*, *lo*, *la* attaches to; repeat the noun when two can match.
- English "into/to/back" phrases are not translated word by word ("evaporates into vapor" → *se evapora*; "pushes
  back" → *se opone*, *empuja en sentido contrario*).
- Do not use a defined term of the chapter as an everyday word: *gas real* only for a non-ideal gas (an "actual gas"
  is *un gas*); *cantidad* only for amount of substance where the chapter defines it.
- Named-once equivalents ("también X"): before naming one, grep `translations/es/src/ch*.tex` for it; if an earlier
  chapter names it, do not name it again (Chapter 0 names *julio*, *vatio*, *tiempo de vida media*). Never use X in
  running text. Equivalents are named only at a `\term` definition; where the English has no `\term`, do not name
  the equivalent (the back-matter table lists it). Every "[once: yes]" equivalent, from any chapter's row, is off
  limits as a plain word (*temperatura de ebullición*, *cambio espontáneo*, *rapidez* for a rate). No new subscripts.
- Comparison words against the sign: a steeper negative slope is *más pronunciada*, not *mayor*. "Steadily" is
  *monótonamente* or *sin cesar*, not *de forma continua*. "Itself" is *la propia X* or *también*, not *ella misma*.
- Vary connectives (not "de modo que" in every paragraph); no sentence opens with a bare mass noun ("El nitrógeno a
  298 K …"); split English sentences of more than about 40 words.
- *Rapidez* never names a rate (of a reaction or process: *velocidad*); "con rapidez" as an adverb is fine. Never
  "en equilibrio" for "poised" or "balanced". Relative clauses of the form "cuya X fija Y" read subject-first: write
  the passive ("cuya anchura está fijada por w"). After a string of numbers, name the quantity instead of "este
  valor" or "lo". Inanimate subjects with English verbs ("hacer funcionar" a reaction, "toma el cable") are calques.
- Two term-base rows have a narrow scope: *valor absoluto* is off limits only for the modulus of a complex number
  (*módulo*), and is the normal term for a real number; *celda* is off limits only for a cuvette (*cubeta*) and is the
  normal term for an electrochemical cell. Likewise *rendimiento* is fine for a yield, *disolución* for the process
of dissolving, *émbolo* for a syringe plunger; each is off limits only in the sense its row names (efficiency, a
solution, a piston). Gas names in words apply to alt texts and long descriptions alike (both are read aloud). After an English "it" or "the two", check that the Spanish pronoun or
  participle cannot agree with a nearer noun of the same gender.
- Before handing in, grep your own chapter against every rule above (rapidez, "ecuación de velocidad" for the
  differential equation, "dentro de un", "la Δ", chemical formulas in -alt/-long strings, "temperatura absoluta",
  "en equilibrio") and against the pilot fixes in `checks/pilot_fixes.md`, which are patterns for every section.
- Box names in running text take quotation marks: el recuadro “En la práctica”, el recuadro “Idea errónea
  frecuente” (orchestrator, 2026-11-24). Vary "así que" (also "por lo tanto", "de modo que", "por eso").
- Δ symbols are masculine ("el ΔH", "el Δ_rG°"). Percent and comparison idioms are not carried over ("un 40 %
  demasiado alta" → "un 40 % más alta de lo debido"; "dentro de un 1 % de" → "con una diferencia menor que el 1 %").
  "Fuel cell" is *celda de combustible* (*pila de combustible* named once at the 9.3 `\term`).
- "Balanced equation" is *ecuación balanceada* (term base row added 2026-11-24; *ajustada* is named once in 1.1).

## How to work

1. Read the rule files and the pilot. List your chapter's files: `ls book/src/chNN_*`.
2. Translate the opener, then section by section (text, practice, solutions, figure strings). Read the English section
   in full before writing its Spanish; keep a short list of your choices in this chapter and keep them consistent.
3. Self-check each file: same counts of `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\item`, `\term` as the
   English (a short Python script written with Write); no English left; no typed decimal comma.
4. Build your chapter: `.\build_es.ps1 -Chapters NN -Job es_trNN`, then `.\gate_es.ps1 -Chapters NN -Job es_trNN`.
   The gate must pass, including check 6 (0 English fallbacks) and check 7 (0 unallowed hits of
   `tools/english_left.py`). Run `python -I tools/collisions_es.py es_trNN.pdf` and fix every real hit. Fix what breaks:
   undefined macros, wrong keys, overfull lines (add `\-` or rephrase). One build at a time on the machine unless the
   brief says otherwise. Do not touch other chapters' files.
5. Report in English in under 120 words: files, word counts (English, Spanish), gate result (each check), pages,
   notes and terms_new counts, anything unfinished.

## Do not

- edit `book/`, `spec/`, `work/`, `translations/de/`, another chapter's files, the term base or the rule file;
- run `tools/make_sandbox.py`, `git commit`, `git push`, or download anything;
- add hedges, footnotes or content the English does not have (except the R59b English terms, the §6a subscript
  explanations and the R11 equivalents named once).
