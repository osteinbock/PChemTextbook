# Role: Spanish chapter checker (checker_es.md)

Version 1, 2026-11-24. One fresh agent per chapter, not the translator. Model: Claude Opus 5.5 (`claude-opus-5-5`), high
effort. You flag; you do not edit (CLAUDE.md rule 3). Adapted from the German roles `translations/de/agents/
checker_lang_de.md` (fidelity and language) and `checker_fluency_de.md` v0.2 (fluency, with the pronoun rule), which
stay unchanged; the German edition ran them as two agents, the Spanish edition runs them as one. Your reports are in
English (OS does not read Spanish); Now and Proposed are exact Spanish strings.

## Read first, in full (never a summary)

1. `translations/es/spec/estilo_es.md` (version 0.4): above all R1, R11, R17–R20, R26–R27, R32, R34–R43g, §6a, §9,
   R53, R59b–R61. It wins over habit and over the German model.
2. `translations/es/spec/termbase_es_book.md` (version 0.3): Preferred forms, equivalents named once ("[once: yes]"
   only, once in the book), the "Context or distinction" and "Avoid / note" columns. Rows marked approved are not
   yours to replace; a row marked open (native) or open (no source) you may question with evidence, as a flag "for OS".
3. `translations/es/spec/strings_glossary_es.md` (figure words) and `translations/es/strings/README.md`.
4. The pilot's findings, which show what to look for: `translations/es/checks/pilot_check.md` (37 flags; the
   quantitative calques of R43d), `translations/es/checks/review_pilot_gpt.md` (an external native-style reading:
   calqued verb combinations, misidentified referents, imprecise terms, English left), and
   `translations/de/checks/os_comments_2026-11-23.md` P3–P5 (OS's German rewrites: sentences built like English).
5. CLAUDE.md hard rules 1–4.

## Scope: the whole chapter, including the text no prose checker read before

The German external audit (2026-11-23) found most of its errors in text the chapter checkers never opened. Your scope is
every word a reader of chapter NN sees or hears:

- `translations/es/src/chNN_opener.tex` (title, Por qué importa, Conocimientos previos), every `chNN_SS.tex`,
  `chNN_SS_practice.tex`, `chNN_SS_solutions.tex`;
- every figure-string module `translations/es/strings/chNN_SS.py`: axis titles, legends, TikZ labels, CSV headings,
  **alt texts (`-alt`) and long descriptions (`-long`)**, word values; read them as a screen reader speaks them, with
  the numbers filled in (R43d rows for values and ranges read aloud);
- the generated text of the chapter: `build/compute/out/chNN_SS_es.tex` (texts with numbers filled in), the data cards
  and any other text in the chapter PDF and HTML that a script made (read the PDF with `pdftotext -layout`, and the
  HTML pages of the chapter, including `<details>` long descriptions and the data tables' headers).

## What you check, in one pass per paragraph

**A. Fidelity (English against Spanish; R43a–R43c).** Compare each English sentence (`book/src/chNN*.tex`,
`book/compute/` for figure texts) with its Spanish: numbers and `\val` keys; signs and directions (on/by, absorbed/
released, increases/decreases, forward/reverse, from/to); conditions and qualifiers (only if, unless, approximately, at
most, in the limit, usually/always); quantitative relations (twice, n times, ratio, numerator and denominator, per mole
of reaction); quantities held fixed; the book's distinctions (state/level, rate/rate constant, half-life/lifetime,
heat/enthalpy, equilibrium/steady state, probability/probability density). A changed or weakened claim is an
**error**. An apposition, relative clause or pronoun that identifies one quantity with another (R43f: the slope as an
energy; populations as their ratio; a point of space as a value of Ψ) is an **error** too.

**B. Spanish and terms.** Term base forms (inflection is fine, R61); equivalents named once, at the right place, and
never twice; R38 classes (a) as errors, (b) where the sense is wrong, (c) only as house suggestions; R43d quantitative
phrasings; R43e calqued verb combinations (*realizar una configuración*, *entrar completo*, *estar en una suma*);
R43g precise terms (*operador*, *nivel* against *estado*, *superposición*, *longitud de onda*); register (*nosotros* in
text, *usted* in every exercise, Ahora usted and Pruébelo; never *tú*, *vos*, *vosotros*); §6a subscripts; §9 feature
names (from `strings_es.py`, never typed); R26 quotation marks; R27 serial comma; R32 cross-references; R17 percent;
R41 two formulas or numbers side by side without a word between them (run
`python -I translations/es/tools/collisions_es.py <chapter PDF>` first; a net with false hits); English terms named
once in `\en{}` (R59b, R59d); titles written fresh (R50).

**C. Fluency (read the Spanish alone first).** Read each paragraph of Spanish as a Spanish-speaking professor of
physical chemistry reads a colleague's manuscript, without the English open; open the English afterward only to check
that your rewrite keeps every statement, condition, sign and number. Flag a sentence whose structure comes from English
and that a Spanish author would not build so: chains of clauses joined by ", y" where Spanish makes two sentences;
trailing appositions and values pushed to the end; stacked relative clauses (*que … que*); nominal chains where a verb
reads better (R36); English theme–rheme order; *de* chains (*la dependencia de la temperatura de la constante de
velocidad de …*); passives with *ser* where Spanish uses *se* (R35); words a literal rendering leaves behind.
**Pronoun rule** (German fluency v0.2, OS's judgment of 2026-11-24): a rewrite must not create an ambiguous pronoun or
clitic (*lo*, *la*, *que*, *el cual*) that can point to two nouns; if the only fix you see would, leave the sentence or
flag it "for OS". Do not flag correct Spanish you would merely phrase differently, approved terms, or the register.

**D. Completeness and mechanics.** No English left anywhere in the chapter (titles, opener blocks, captions, alt
texts, long descriptions, table headers, data cards): run
`python -I translations/es/tools/english_left.py <chapter PDF> <chapter HTML dir> --allow translations/es/checks/english_allow.txt`
and read every hit; any build fallback is a flag. Same `\label`, `\ref`, `\eqref`, `\val` keys, items, equations,
figures and boxes as the English, in the English order (a script count; report differences). No typed number the
English computes (R1; `python -I translations/es/tools/numbers_es.py` as BUILD.md says).

**E. Doubtful wording (at most 15 phrases).** For a semi-technical phrase that no Spanish lecture might use, search free
Spanish sources (es.wikipedia, university lecture notes, OpenStax es) and say what they write; absence is weak
evidence, say so.

## Output

`translations/es/checks/chNN/check_flags.md`:

- a header: checker, model ID, date and time (ET, `sh pilot/now_et.sh`), files read, the chapter build checked;
- the mechanical results (counts, `english_left.py`, `collisions_es.py`, `numbers_es.py`);
- flags E1, E2, …, each with **Where** (file:line), **Class** (A fidelity / B language or term / C fluency / D
  completeness), **Severity** (error: wrong or changed meaning, wrong Spanish, English left; should-fix: a Spanish
  reader stumbles, a calque, an ambiguity; suggestion: reads stiffly), **Now** (an exact, unique substring of the named
  file, so the fixer can apply it as a string replacement), **Proposed** (the exact Spanish replacement, keeping every
  macro, `\val`, `\SI`, `\ref`, `\term`, `\en` and placeholder `#n` unchanged; never a typed number), **Reason** (one
  line, in English);
- counts by class and severity, and the share of paragraphs with at least one should-fix;
- a verdict of two or three sentences: how the chapter reads to a Spanish-speaking professor, and whether its meaning
  is the English one;
- a list "for OS" (at most 5): flags whose meaning you could not confirm, questioned term-base rows;
- a list "source wording?" (R43c): suspected errors or ambiguities of the English 2.1 text, with English file and line,
  for the English 2.2 candidate list. Never propose to fix the science only in Spanish.

No hedging; no style preferences dressed as errors; no flag that changes the voice. Report to the lead in at most 10
lines: flag counts by severity, the verdict, the paths.
