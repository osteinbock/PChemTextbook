# Chinese (simplified) and Indonesian pilots: shared brief (2026-11-26)

Every agent of these two pilots reads this file first, then its own prompt, which says which part is its own.

## Situation

- The book: an open (CC BY 4.0), accessible (WCAG 2.1 AA, PDF/UA-2) undergraduate physical chemistry textbook in
  LaTeX, written by supervised Claude agents. Read `CLAUDE.md` and the rule files it lists before anything else.
  The English source is version 2.1.1 (tag `v2.1.1`, `book/src/`, values from `book/compute/`).
- German and Spanish editions were made the same way and are complete. Their files are your models; copy and adapt,
  never edit them: `translations/es/` (newest pipeline, decimal-point and decimal-comma builds, section builds with
  `-Sections`), `translations/de/`, and the story in `translations/process_diary_translations.md` (German pilot
  2026-11-22 09:02 to 12:11; Spanish norms, terms and pilot 2026-11-22 21:57 to 2026-11-23 09:09).
  Spanish files worth reading: `translations/es/termwork/BRIEF.md` (research method and the lessons of the German
  round), `translations/es/spec/estilo_es.md` (rule file), `translations/es/spec/termbase_es_book.md`,
  `translations/es/spec/strings_glossary_es.md`, `translations/es/agents/*.md` (translator, checker, build checker,
  fixer briefs), `translations/es/pilot_plan.md`, `translations/es/BUILD.md`, `translations/de/pilot_report.md`.
- The editor-in-chief, Oliver Steinbock (OS), reads **neither Chinese nor Indonesian**. He will show both pilots to
  native speakers next week; **no native input is available today**. So: every claim about usage carries its evidence
  (a URL you actually opened, a count, a quotation of at most 15 words); write "from memory, not verified" where that
  is all you have; never present memory as a fetched source. Where a choice needs a native speaker, make a
  provisional choice, mark it, and list it for the native reader. Write everything for OS in US English; Chinese or
  Indonesian only for the terms, the translation and short quotations.

## What the pilots contain

For each language, one build that holds:

1. The **cover** and the whole **front matter** (`book/src/frontmatter_*.tex`: title, copyright/small print, version,
   authors, preface, note to instructors, constants page), adapted the way the Spanish edition adapted it
   (`translations/es/src/frontmatter_*.tex` shows which lines a translation adds: who translated, from which version,
   that no native reviewer has read it yet).
2. The **Chapter 10 opener** (`ch10_opener.tex`) and **Section 10.4**, Activation energy and the Arrhenius plot
   (`ch10_04.tex`, `_practice`, `_solutions`, its figures through `book/compute/ch10/ch10_04.py`). 10.4 was also the
   German and the Spanish pilot section, so the three pilots can be compared (time, cost, flags per 1,000 words).

**PILOT mark (OS, 2026-11-26): "PILOT" as a watermark on the cover and on the small-print front-matter page.** In
print: large, light, behind the content, marked as an artifact so a screen reader does not read it, and the
small-print page also says in words that this is a pilot translation of one section, not yet read by a native
speaker. In HTML: the same word as a decorative mark on the start page (`aria-hidden`), plus the same sentence in the
text. The watermark must not lower the contrast of any text it sits behind below 4.5:1.

## Language decisions already made (OS, today)

- Chinese: **simplified Chinese** (mainland usage). OS approved downloading open CJK fonts ("you have my ok to download
  chn fonts"): use Noto Serif SC / Noto Sans SC (SIL OFL), from the official notofonts GitHub releases or Google Fonts,
  into `<tools>/fonts\noto-cjk\` (its own new folder; fonts only, nothing executed), and record the
  source URL, version and license in the pipeline's BUILD.md and in `registry/` if fonts are recorded there.
- Indonesian: standard Indonesian (Bahasa Indonesia baku) as taught at universities.
- Anything else (decimal marker, units, register, box names, title of the field) is decided by the language's decider
  from the research, provisionally, and listed for OS and the native reader.

## Rules for every agent

- Write only in your own area: `translations/zh/` or `translations/id/` (and the fonts folder for the Chinese
  pipeline). Never edit `book/`, `translations/de/`, `translations/es/`, `spec/`, `registry/` or the ledger. Copying a
  file from `translations/es/` into your area to adapt it is the intended way to start.
- Never type a number by hand into a translation: values come from the English compute outputs through the
  pipeline's value layer, as in Spanish.
- Checkers flag, only editors (fixers) edit. Fix real errors minimally; no defensive hedges.
- No copying from commercial textbooks (including Chinese or Indonesian editions of Atkins, Levine, Castellan,
  McQuarrie, Chang); a commercial book may be named as evidence that a term is used, not quoted.
- Do not commit, do not push. Do not start long builds in the foreground: anything over two minutes runs in the
  background and you check its log.
- At the end, write your report to the file your prompt names (English, short, with what you did, what is open, and
  what OS or the native reader must decide), then answer in a few lines.
