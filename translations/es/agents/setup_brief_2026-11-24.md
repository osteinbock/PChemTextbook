# Brief: prepare the Spanish full run of English 2.1 (2026-11-24, before 20:00 ET)

Role: editor (`agents/editor.md`), Opus 5.5 high. Read CLAUDE.md, `translations/es/spec/estilo_es.md`,
`termbase_es_book.md`, `strings_glossary_es.md`, `translations/es/checks/os_review_es.md`, `pilot_check.md`,
`pilot_fixes.md`, `review_rules_gpt.md`, `translations/es/BUILD.md`, and the German roles in `translations/de/agents/`
(translator, checker_lang, checker_fluency v0.2, checker_build, fixer). The full Spanish run starts at 20:00 from
English 2.1 (`book/src`, tag-to-be v2.1). The German book build is running: do not run any LaTeX or LaTeXML build
before 18:45 ET (check with `sh pilot/now_et.sh`), and never touch `translations/de/` except to read, and except the
gate script named in task 4.

## Tasks

1. **OS's decisions.** Apply to the term base and rules every decision recorded in `os_review_es.md` (items 1, 3, 4, 5
   of 2026-11-23; items 7, 9, 13 of 2026-11-24: energía libre de Gibbs; joule and watt with "julio", "vatio" named once
   at first use; semivida with "tiempo de vida media" named once at first use). OS said for the remaining open items
   (2, 6, 8, 10–12, 14–29): "I trust you": the recommendation (a) of each item becomes the rule, marked
   "recommendation adopted (OS: 'I trust you', 2026-11-24)". Items for the native reviewer (Part B) stay open but the
   preferred form is used. Regenerate the counts with `termwork/tools/make_tb.py`.
2. **Pilot lessons** (`pilot_check.md`): a short table in `estilo_es.md` of quantitative phrasings (factor, ratio, "only
   for", ranges such as "a #11 de #12 kelvin" in alt text read aloud), and term rows for linear momentum, "evaluated",
   "ratio".
3. **Spanish checker roles**, adapted from the German ones (copies; the German files stay untouched):
   `checker_es.md`, one combined chapter checker: fidelity English against Spanish (numbers, signs, conditions,
   distinctions), Spanish language and terms (term base, rules), and fluency (sentences built like English, as in
   `checker_fluency_de.md` v0.2, pronoun rule included). Its scope is the whole chapter: the opener, every section,
   practice, solutions, **and** the figure alt texts and long descriptions in `translations/es/strings/`, the data
   cards and any generated text; the German external audit found most errors in exactly these. Flags in the German
   format (Now/Proposed exact strings). `checker_build_es.md` and `fixer_es.md` likewise.
4. **Missed translation as a workflow step (OS, 2026-11-24).** In the pilot, the openers of Chapters 14 and 25 stayed
   English (chapter title and "Por qué importa" text); the build listed them as fallbacks, but a chapter gate does not
   fail on fallbacks (only `-Book` does). So:
   (a) `gate_es.ps1` fails on any English fallback in every build, chapters included;
   (b) a new scanner `translations/es/tools/english_left.py <pdf> <html_dir>` that finds English left in the output:
   PDF text per page, HTML text, `alt` attributes and long descriptions; a sentence or heading with three or more
   English function words (the, and, of, is, are, which, that, with, for, from, this, these, its, by, as, an …; not
   words that are also Spanish) is reported with page or file; text inside `lang="en"` spans (from `\en{}`) is
   skipped. The gate fails on any hit not on a short reviewed allowlist (`translations/es/checks/english_allow.txt`,
   each line with a reason). Test it on the pilot outputs (`es_fix14_01.pdf` must report the opener; `es_fix10_04.pdf`
   should be clean or nearly so) and report false-alarm counts.
   (c) Write the same scanner as `translations/de/tools/english_left.py` (German stop list) so the orchestrator can run
   it on the German book tonight; do not change `gate_de.ps1`.
5. **Run brief** `translations/es/agents/full_run_brief.md`: chapter by chapter, translator (whole chapter, opener
   first) → build and gate → checker → fixer → build and gate, modeled on how the German edition was run (see
   `translations/process_diary_translations.md`, 2026-11-22 entries). Include the term base freeze, the front matter
   and back matter (preface part on the translation, as German "Zur deutschen Übersetzung", saying it is translated
   from English version 2.1), and the book build with `-Book`.

Rules: never type a number; every `\val`, `\SI`, label, `\ref` unchanged; edit LaTeX and Markdown with the Edit tool or
scripts written with Write (Bash heredocs lose backslashes). Commit nothing. Record what you did in
`translations/es/checks/setup_2026-11-24.md`. Report in at most 12 lines, by 19:30 ET at the latest; if a task cannot be
finished, report what is left.

The orchestrator may send you ChatGPT's reading of the pilot (OS is running it); fold its patterns into the rules and
checker role when it arrives.
