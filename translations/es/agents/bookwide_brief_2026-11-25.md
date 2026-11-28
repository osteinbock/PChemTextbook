# Brief: book-wide consistency pass of the Spanish edition (2026-11-25, before the book build)

Editor role (`agents/editor.md`, `translations/es/agents/fixer_es.md`), Opus 5.5 high. All 28 chapters and the front
matter have been translated, checked and fixed one by one, in parallel. Rules changed during the night, so the chapters
finished first (0–9) predate some of them, and parallel translators could not see each other's choices. Read CLAUDE.md,
`translations/es/agents/translator_es.md` (version 2.1, all lessons), `spec/estilo_es.md`, `spec/termbase_es_book.md`.
Only the orchestrator commits. Never type a number; every `\val`, `\SI`, label, `\ref`, `\term` stays.

## Tasks (one script per task where possible, written with Write; every change listed)

1. **Named-once equivalents.** For every "[once: yes]" equivalent of the term base: find every "(también X)" naming
   in `src/ch*.tex` and the front matter; keep only the first in book order (Chapter 0 → 27) and only at a `\term`;
   remove later namings. Then find plain uses of each equivalent in the sense of its row (scope notes in the role
   file: valor absoluto, celda, rendimiento, disolución, émbolo, alrededores) and replace them with the preferred
   form. Known: *cambio de fase* (3.1, 4.4), *batería recargable* (2.1 practice, before the 9.3 `\term`).
   **Balanced equation:** the first use (3.1 near line 181) becomes "balanceada (también ajustada)"; no other
   naming. Decide by reading each sentence, not by blind replacement.
2. **Rules set during the night, applied to Chapters 0–9 and the front matter** (later chapters had them):
   Δ and K symbols masculine; gas and molecule names in words in alt texts and long descriptions (within the length
   limits); box names in running text in quotation marks (el recuadro “En la práctica”, “Ejemplo breve”, “Ahora
   usted”, la “Nota de matemáticas”); *rapidez* never names a rate; "en equilibrio" never for "poised".
3. **Back matter strings:** `backmatter/strings_data.py` line ~274 "densidad de cantidad de sustancia" → "densidad
   molar"; the subscripts table "Subíndices del inglés" and estilo_es R45 gain the subscript f (freezing), and any
   other English subscript the chapters explain (grep "del inglés" in src).
4. **Computed counts typed as words** (6.x "10^9"/"three", 7.4 "cuatro", 25.1 "cinco/siete/cuatro" in alt texts):
   look at how `translations/es/compute/run_es.py` fills `#n` placeholders; if a word placeholder can be added with a
   small, safe change (a Spanish number-word function for integers 0–20, used only where the English script computes
   the count), add it, use it in those strings, and run `python -I translations/es/compute/run_es.py <section>` for each
   touched section. If not safe, leave them and list them.
5. **Titles table for OS:** regenerate `translations/es/checks/titles_all.md` from the current sources (chapter,
   section, subsection and box titles: English | Spanish | literal back-translation), replacing the per-chapter
   `titles.md` that went stale after fixes.
6. **English 2.2 candidates:** collect every "source wording?" item from `checks/ch*/english_issues.md` and the
   checkers' lists into `translations/es/checks/english_22_candidates.md` (file:line, the English, why it misleads).

## Then

No build of your own: the orchestrator builds the whole book after you. Run `python -I translations/es/tools/numbers_es.py
ch frontmatter` and a structure-count check of every file you touched against the English. Record every change in
`translations/es/checks/bookwide_2026-11-25.md`. Commit nothing. Report in at most 12 lines.
