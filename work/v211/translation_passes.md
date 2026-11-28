# Brief: 2.1.1 translation passes that do not depend on the English edits (2026-11-25)

The English 2.1.1 edits run at the same time in `sandboxes/v211_*`; they reach `book/` only later and are carried into
German and Spanish in a second step. **Do not carry any English change now**, and do not touch `book/`. Your work is
the Spanish- or German-only part of 2.1.1. OS (Oliver Steinbock, editor-in-chief) left the Spanish details to Claude
("no opinion on the Spanish"; "i trust you") and approved the caption pass (12:40 entry in `process_diary_v2.md`).
Authoritative scope: `work/v2/v211_items.md` and `work/v2/v211_run_plan.md` step 3.

## Read first (in full)

`CLAUDE.md`; for Spanish `translations/es/spec/estilo_es.md`, `translations/es/agents/translator_es.md`,
`fixer_es.md`, `translations/es/BUILD.md`, the term base `translations/es/spec/termbase_es_book.md`; for German
`translations/de/spec/stil_de.md`, `translations/de/agents/translator_de.md`, `fixer_de.md`, `translations/de/BUILD.md`;
`work/v2/v211_items.md`. Spanish items: ChatGPT's review,
`<paper-folder>/OpenPChem_Spanish_v2_1_Review_for_Claude_2026-11-25.md`.

## Agents and files (no two agents on one file)

- **ES-A**, Spanish Chapters 0–13 (`translations/es/src/ch00_*`–`ch13_*`, `translations/es/strings/ch00_*`–`ch13_*`,
  `macros/ch00`–`ch13`).
- **ES-B**, Spanish Chapters 14–27 (the same kinds of files for 14–27).
- **ES-X**, Spanish and German back matter and gates (`translations/es/backmatter/`, `translations/de/backmatter/`,
  the gate scripts and `tools/english_left.py`-style checkers under `translations/`, `translations/es/spec/estilo_es.md`,
  the Spanish term base, `translations/es/src/frontmatter_*`).
- **DE-C**, German captions, all chapters (`translations/de/src/ch*`, `translations/de/strings/ch*` for caption
  strings only).

## Items

**ES-A and ES-B, each in its own chapters:**
1. T01–T10 and the related T10 sites in 12.2 and the P12.10 solution; L01–L18 (L01: *desplegamiento* consistently
   in prose, items, solutions, strings and the term base row (ES-X owns the term base: list the row in your report));
   N05, N12, N14 (Spanish-only readings); the regional neutralizations (gasóleo → combustible diésel, encimera →
   superficie de la cocina, barandilla → baranda); the clearer Hund pronunciation (18.4). Do not touch the S items or
   the other N items: they are English errors and come with the English carry-over.
2. Perplexity items (OS, 12:40): "defendibles" → "bien justificados"; "se desvía en una cantidad que puede estimarse"
   → "el error que introduce puede estimarse"; "semilogarítmica decimal" → "semilogarítmica de base 10"; "tomarla por
   −k" → "confundirla con −k". Not the impersonal recasting, not "constituye un resultado útil".
3. Code comments in 20.2 (ch20_02:203, 205): "# carbons" → "# carbonos", "# bonds" → "# enlaces" (ES-B).
4. **Calque pass**, grep-led, not a full read (`v211_items.md`, 13:00 entry): literal renderings of English metaphors
   and idioms, e.g. "se une consigo misma de forma trivial" (→ cumple trivialmente la condición de periodicidad),
   "no paga energía cinética", "no tiene una fracción que merezca contarse" (→ su población es despreciable), "dónde
   debe empezar la temperatura" (→ dónde está el cero de la temperatura), "está … más arriba". Keep metaphors that
   are natural in Spanish ("curvarse cuesta energía cinética"). Grep for the verbs and nouns of such idioms (pagar,
   costar, merecer, ganar, perder, comprar, quedarse con, …) and read each hit in context. Change only what reads as
   improvised in a Spanish textbook; keep the voice (nosotros, the warmth); never the impersonal recasting.
5. **Caption pass** (OS, 12:40), every `\caption` and caption string in your chapters: the first, finding sentence
   unchanged; the details as short full sentences; semicolons only between full clauses, never in parameter lists
   (use commas there); no sentence over about 25 words; values, labels, symbols and alt text unchanged. The English
   captions keep their form. Legend fragments ("Durchgezogene Kurve: Adiabate; gestrichelte Kurve: Isotherme") become
   short sentences ("Die durchgezogene Kurve ist die Adiabate, die gestrichelte die Isotherme.").

**DE-C:** item 5 for German (`stil_de.md` §7 has the legend-colon rule from 2026-11-24; the caption pass supersedes
it where they conflict: write it into stil_de.md §7 with today's date and OS's 12:40 approval).

**ES-X:**
- E01: deduplicate identical rendered tuples in the regional-variants table (`make_back_es.py`:315).
- The English data-reference prose on Spanish pp. 599–602 (review "English that remains"): translate the editorial
  connecting prose at its generation source (`make_back_es.py` and its string tables), keeping authors, original
  titles, identifiers, quotations and URLs. Then close the gate hole: `\en{}` around whole entries (line 440) and the
  dropped `\datasource` lines (474–475) before `check_left`; narrow the `\en{}` spans to the original titles and
  quotations, and check the connecting prose. Check German (`translations/de/backmatter/`) for the same hole: German
  2.1 keeps English data-source notes by a stated decision (the book says so); keep that decision unless the German
  book's own statement does not cover what is printed, and report what you found.
- L17 (credits, `strings_data.py`:678–679).
- R38 in `translations/es/spec/estilo_es.md`: softened from a ban to "prefer the alternative" for asumir, aplicar,
  rango, tasa, en base a, as the review's policy table suggests (OS left it to Claude; record it in the file's
  changelog line with today's date).
- The term base rows the chapter agents report (desplegamiento and any other), at the end.

## Rules

- Change only what an item names; keep every `\val{}`, number, label and symbol; no new hedges.
- Record every change: `work/v211/changelog/<agent>.md`, one row per change (file:line, old → new, item ID).
- Gate: after your edits, build and gate each changed chapter (`build_es.ps1 -Chapters N` + `gate_es.ps1 -Chapters N`,
  German `build_de.ps1` / `gate_de.ps1` the same way; see BUILD.md); ES-X a two-chapter book test with the back
  matter (`build_es.ps1 -Book -Sections …` + `gate_es.ps1 -Book -Sections …`, as in BUILD.md) and the German back
  matter's equivalent. Builds share the CPU with four English sandbox builds: run one build at a time per agent,
  in the background, and keep going while it runs. Every gate must pass; a failure you cannot fix goes in the report.
- No checker now: one independent checker per language reads every changed passage after the English carry-over.
- Report `work/v211/reports/<agent>.md` and answer in under 100 words: items done, chapters gated (PASS/FAIL),
  pages before → after, files changed (all paths), anything for OS.
