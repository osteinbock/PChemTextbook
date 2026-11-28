# Brief: the full Spanish run from English 2.1 (prompt version 1, 2026-11-24)

For the orchestrator of the Spanish edition. Start: 2026-11-24, 20:00 ET (time from `sh pilot/now_et.sh`). Written by the
setup editor (Opus 5.5 high) on the model of the German run (`translations/process_diary_translations.md`, entries of
2026-11-22 14:11 to 2026-11-23 00:17) and of the Spanish pilot (`translations/es/checks/pilot_*.md`,
`review_pilot_gpt.md`). Reports to OS in English; OS does not read Spanish.

## 0. Before the first agent starts

1. **Source.** English version 2.1: `book/src` at tag `v2.1` (set by the English release session; if the tag does not
   exist at 20:00, use the last commit that changed `book/src`, `0130b9a0` at the time of writing, and check with
   `git log -1 --format=%h -- book/src`). Record the full hash here and in the diary: `0130b9a03e0a6437b3a9f581de8ba169395a1605` (`0130b9a0`; `book/src`
   is identical at tag `v2.1` = `b8488677`). Term base 0.3, rules 0.4 and glossary 0.3 frozen at commit `6a96b512`
   (regenerated 2026-11-24 20:08, no change). Every translated file
   names it in its first comment line (estilo_es R0). `book/` is read only for the whole run.
2. **Term base freeze.** `spec/termbase_es_book.md` 0.3, `spec/estilo_es.md` 0.4 and `spec/strings_glossary_es.md` 0.3
   are frozen at the start: regenerate once with `python -I termwork/tools/make_tb.py <repo root>` and record the commit.
   Translators never edit them; they write `checks/chNN/terms_new.md`. Between waves only the orchestrator folds new
   terms in (overrides.py `ADD_CORE`, regenerate, a line in the diary with the rows added) and tells the running
   translators of any row that changes a form they use. A form OS or the native reviewer changes later is replaced
   book-wide by script, every inflected form checked (the German "-rateen" lesson).
3. **Builds.** No LaTeX or LaTeXML build while the German book build is running (`tasklist | findstr /i lualatex`), and
   none in `book/`. Each agent builds under its own `-Job` name (BUILD.md). The machine is shared: at most two chapter
   builds at a time, plus the infrastructure agent's tests.
4. **Ledger and diary.** One ledger line per agent (`ledger/`: role, model ID, prompt version, spec version, tokens,
   time); diary entries in `translations/process_diary_translations.md` as things happen (decisions, detours, costs).
   Only the orchestrator commits: after each chapter's final gate, never a `work/` folder before its editor step,
   never planted errors. Push only when OS asks.
5. **Usage.** Read weekly usage at the start and after every wave. Background agents can stall silently: check the files and processes of every quiet agent at least
   hourly, and never hold later stages for one slow chapter.

## 1. Roles (all Opus 5.5, high effort; `model: opus`)

| Step | Role file | Output |
| --- | --- | --- |
| translate (whole chapter, opener first) | `agents/translator_es.md` v2 | `src/chNN_*.tex`, `strings/chNN_*.py`, `checks/chNN/{titles,notes,terms_new,english_issues}.md` |
| build and gate | the translator, then the fixer | `es_trNN.pdf`, `build/gate/es_trNN/` |
| check (fidelity, Spanish, fluency; the whole chapter incl. alt texts, long descriptions, generated text) | `agents/checker_es.md` v1 | `checks/chNN/check_flags.md` |
| fix | `agents/fixer_es.md` v1 | `checks/chNN/fixes.md`; rebuild `es_fixNN` |
| build and gate | the fixer | `build/gate/es_fixNN/`: GATE PASSED |
| book-wide build-and-accessibility read | `agents/checker_build_es.md` v1 | `checks/build_flags.md` |

The gate (`gate_es.ps1`) now fails on any English fallback (check 6) and on any English left in the PDF, HTML, alt
texts or long descriptions not on `checks/english_allow.txt` (check 7, `tools/english_left.py`), chapters included.
Only the orchestrator or the editor adds an allowlist line, each with its reason.

## 2. Infrastructure (one Opus agent, starts at 20:00 in parallel with wave 1; writes no chapter files)

The Spanish build has chapters and sections only. Before the book build it needs, on the German model
(`translations/de/build_de.ps1 -Book`, `gate_de.ps1 -Book`, `de/backmatter/`, `de/BUILD.md` "The final book build"):

1. `build_es.ps1 -Book` and `gate_es.ps1 -Book` (whole book, print and HTML; the gate's checks 1–7 over every page).
2. Back matter (`translations/es/backmatter/`, from `de/backmatter/make_back_de.py`, `strings_back.py`,
   `strings_data.py`): constants page; the page "Subíndices del inglés" (estilo_es R45, §6a); the table "Variantes
   regionales" generated from the term base's "[once: yes]" equivalents (R12; about 246 pairs); data collections
   (data cards) in Spanish; image credits; answers; the HTML registry download.
3. Index: Spanish base forms for inflected `\term` entries (German `tools/index_forms.py`) and Spanish sorting
   (`tools/index_es.py`, R62), "véase" entries from equivalents, English terms and acronyms.
4. `tools/collisions_es.py` with Spanish reference words checked on the pilot PDFs (it is the German copy).
5. Its own test: a two-chapter `-Book` draft with the pilot files, through the gate. Report `checks/infra_report.md`.

## 3. Chapters

All 28 chapters (0–27). The pilot sections 10.4, 14.1 and 25.1 are translated again from 2.1 by their chapter's
translator, with the pilot files and `pilot_fixes.md` as a model (the pilot translated v2.0; `review_pilot_gpt.md`'s
findings are patterns, not edits to apply).

- **Wave 1 (20:00):** Chapters 0, 1, 10 (the pilot chapter; shows whether the 2.1 chain works end to end) and 2, 3.
  Measure the first two: time, tokens, flags per chapter, gate result. If Chapter 10's chain (translate → gate → check
  → fix → gate) is clean, go on; if the checker finds a pattern in more than a few places, add it to the translator
  role (v2.1) before wave 2 and tell the running translators, as the German run did (v1.1, v1.2).
- **Wave 2:** Chapters 4–9, 11, 12. **Wave 3:** 13–20. **Wave 4:** 21–27 and the front matter.
- Start a chapter's checker when its translator has passed the gate; its fixer when the checker is done; the next
  chapter's translator as soon as a slot is free (about 15–18 agents at once was the German limit on this machine).
- German measurements for planning: translators 0.36–0.79 M tokens and 40–95 min per chapter (builds included);
  checkers 0.27–0.52 M; fresh fixers 0.08–0.10 M; whole German run about 35 points of weekly usage. The Spanish
  checker is one agent doing the German language and fluency checks together: expect about 0.5 M per chapter.

## 4. Front matter (wave 4, one translator, then checker and fixer like a chapter)

`src/frontmatter_title.tex`, `_copyright.tex`, `_authors.tex`, `_preface.tex`, `_instructors.tex`, `_version.tex`
from `book/src/frontmatter_*.tex` (the German files `translations/de/src/frontmatter_*.tex` show what changes).

- Title *Fisicoquímica*; subtitle *Un libro de texto vivo y adaptable* (estilo_es R50a; the cover text goes to OS).
- Copyright page: one added line, the Spanish counterpart of the German "Deutsche Übersetzung von Version
  \opchemversion{} der englischen Ausgabe": *Traducción al español de la versión \opchemversion{} de la edición en
  inglés*, where `\opchemversion` prints 2.1.
- Preface: an added part *Sobre la traducción al español* modeled on the German "Zur deutschen Übersetzung"
  (`translations/de/src/frontmatter_preface.tex`, from line 92), adapted, not translated from the German: translated
  under supervision by instances of Claude Opus 5.5 from English version 2.1 (through `\opchemversion`); one neutral
  edition leaning to Latin American usage, with the regional form named once and listed in *Variantes regionales*;
  *química física*, Spain's name of the course, named once here (R50a); the term base built from free Spanish-language
  sources (university lecture notes, es.wikipedia, OpenStax es, the national standards); every chapter through an
  independent check of fidelity, Spanish and fluency and through the build checks of accessibility, numbers and
  typesetting; Oliver Steinbock decided the open questions of terms and style; all numbers from the same computations as
  the English edition, decimal point by default, a decimal-comma build available. Say nothing the run has not done (if
  the native reviewer has not read it yet, do not mention a native review). Signed as the German: Oliver Steinbock y
  Claude Opus 5.5, Tallahassee, Florida, `\opchemdate`.
- Constants page and the units words: *joule (también julio)* if the page names joule in words (R18).

## 5. The book build

When every chapter and the front matter have passed their gate (and the infrastructure agent's `-Book` exists):

1. `tasklist | findstr /i lualatex`: no other build running in `book/` or `translations/de/`.
2. `.\build_es.ps1 -Book` (German: about 2 h 40 min print with four passes, 1 h HTML in parallel), then
   `.\gate_es.ps1 -Book`: PDF/UA-2 PASS with /Lang es, axe 0 at 320 and 1000 px (details closed and open), reflow 0,
   numbers 0, labels 0, English fallbacks 0, English left 0 unallowed.
3. The book-wide build-and-accessibility checker (`checker_build_es.md`) reads the built book: every figure (label
   overlaps from longer Spanish words), index, back matter, running heads. A fresh fixer applies its flags; rebuild and
   gate again.
4. The orchestrator runs `python -I translations/es/tools/english_left.py es_book_print.pdf build/html` once more and
   writes the result to the diary.

## 6. What goes to OS at the end (in English, at most one page)

Pages, gate lines, cost (usage points, tokens by role), flags per chapter (error / should-fix / suggestion), the
items for OS from `checks/chNN/notes.md` and the checkers' "for OS" lists (with provisional choices applied), the
"source wording?" list for the English 2.2 candidates, `terms_new.md` rows folded in, and what remains for the native
reviewer (`os_review_es.md` Part B; R63.4 needs a native read of whole sections before the edition is accepted).
