# Spanish edition 2.1: report to OS (2026-11-25, 06:00 ET)

**Done.** *Fisicoquímica: Un libro de texto vivo y adaptable*, the Spanish translation of English 2.1 (book/src at 0130b9a0),
710 pages: `releases/OpenPChem_es_v2.1_2026-11-25.pdf` (not tracked; HTML in `translations/es/build/html`). Front matter
reads "Versión 2.1, noviembre de 2026", "Traducción al español de la versión 2.1 de la edición en inglés", the same
Zenodo DOI as the German, and a preface part "Sobre la traducción al español" that mentions no native review.

**Whole-book gate passed (05:55):** PDF/UA-2 PASS with /Lang es; axe 0 violations in 976 runs; reflow FAIL 0 (6
overhangs, 5 the same equations as in German); numbers 0 problems in 337 files; no "15,000"-style digit groups (new
check); 2,010 labels, 0 differ from the English; English fallbacks 0; English left 0. Two overfull lines under 1 pt in
data cards (as in German).

**How it ran (20:05–05:55):** 28 chapter translators (opener first), 28 combined checkers (meaning, Spanish, fluency,
alt texts and data cards included), 28 fixers, each chapter gated; then the front matter, a book-wide consistency pass,
a first book build, a whole-book build-and-accessibility read (22 flags, incl. one real error: five computed values
printed "15,000", which comma readers take as fifteen; fixed in the tool and now checked), and the final build.
1,173 chapter flags (21 errors, none changing a number; mostly a reversed or misattached phrase), nearly all applied.

**Cost:** 94 agent runs, about $795 API-equivalent, 48 agent-hours (translators $470, checkers $211, fixers $61,
infrastructure $30); weekly usage 16 % → 48 %. Ledger run es-full; diary in `translations/process_diary_translations.md`.

**Decisions I made for you (all reversible, all in the term base or role file, marked OPEN for the native reviewer):**
balanceada (ajustada named once), densidad molar, concentración molar, tendencia a escapar, ecuación diferencial de
velocidad vs ley de velocidad, raíz cuadrática media for rms, punto de silla, CLAS "adaptada a la simetría", celda de
combustible (pila named once), volt and ampere as SI names, masculine Δ and K, box names in quotation marks, no semester
counts (your German P2), equivalents named only at a `\term`.

**For you:**
1. **Tag.** `v2.1` (pushed) points at the German commit b8488677; the Spanish sources are later (latest commit on main).
   Move nothing: add a tag such as `v2.1-es` on the current commit, or leave tags as they are? Push only on your word.
2. **Cover text** (`translations/es/cover/`) and the page labels "Cubierta" / "Apéndices" (infra report).
3. **One figure** (4.3, cycle): the two "adiabática" labels share one key; one sits on its curve. Needs a change in the
   English figure script; left as is.
4. **Lists to read when convenient:** `checks/titles_all.md` (858 titles with literal back-translations),
   `checks/english_22_candidates.md` (141 English wording items for 2.2), `checks/ch*/notes.md` (about 320 items),
   691 proposed term rows in `checks/ch*/terms_new.md` (not folded in).
5. **Native reviewer:** still needed before the edition is "accepted" (estilo_es R63.4): term base Part B, the 59 rows
   marked OPEN (native), and a read of whole sections.
6. **Not built:** the decimal-comma variant (`build_es.ps1 -Book -Comma`, about 2 h); say if you want it for Zenodo.
