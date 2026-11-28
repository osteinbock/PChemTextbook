# Infrastructure A (build): report

2026-11-22, Claude Opus 5.5 (`claude-opus-5-5`), high effort. Source of the English book: `book/` at
976908b (read only; nothing in `book/`, `spec/`, `work/` was written). Commands for translators,
checkers and the final build: `translations/de/BUILD.md`.

## 1. What was built

| Piece | File | What it does |
| --- | --- | --- |
| Build command | `build_de.ps1` | `-Chapters 10` / `-Chapters 1,10` / `-Book`; figures (agent B's `compute/run_de.py`), German TikZ (content-hash rebuild), German number forms, back matter (book), wrappers; print: LuaLaTeX x3 with German index between, veraPDF PDF/UA-2; HTML: LaTeXML, English post-processor, German pass; list of English fallbacks; timings. `-NoPrint -NoHtml -NoFigures -Job -Aux -Draft` |
| Gate | `gate_de.ps1` | veraPDF + `/Lang de-DE`, axe-core (320/1000 px, details closed/open) over the static server, reflow 320 px, numbers check, English fallbacks; evidence in `build/gate/<job>/` |
| Wrappers | `tools/make_wrappers.py` | from `book_print.tex`, `book_html.tex`, `book_body.tex`, `chNN.tex`, `solutions.tex` into `build/gen/`: German first, English fallback, per-section `_de` overrides and `_devals`; German semester and part pages; chapter subsets with their solutions and index; references to other chapters from the English aux (P/C numbers as Ü/V) |
| Print overlay | `opchem-de.sty` | words, numbers, `\ref` (own label wins, else the English number), `\graphicspath` with English fallback, index letter headings; boxes synced with the v2 English definitions |
| HTML overlay | `opchem-html-de.tex` | the same for `book_html.tex` (part, contents, index names, data-card heads) |
| Macros | `macros/common.tex` | the pilot's German macros, one place for both builds; `macros/*.tex` all loaded |
| Number forms | `tools/de_values.py --all` | 101 sections, about 12,100 forms; now also math values `4.11\times10^{-21}` |
| Index | `tools/index_de.py`, `tools/index_de.ist` | sort keys so that ä = a, ö = o, ü = u, ß = ss, case ignored; letter headings, "Symbole", "Zahlen"; HTML: LaTeXML's Unicode collation already sorts umlauts as base letters, the German pass adds the letter headings |
| Back matter | `backmatter/make_back_de.py`, `strings_back.py`, `strings_data.py` | runs `make_constants.py`, `make_data.py`, `make_credits.py` unchanged in-process with `open()` redirected (a write into `book/` stops the run), then German string tables; every string checked; also the page "Indizes aus dem Englischen" from `stil_de.md` §4a and the registry CSV/JSON for the HTML |
| HTML pass | `postprocess_de.py` | whole book: interface words, Teil/Kapitel, data-card labels, wide-figure labels, decimals in MathML as one `<mn>` (also `\num{A.B}` and single-quoted alttext), data-table commas (also `1.5 ms`, `2.3e-04`), soft hyphens plus `overflow-wrap` on headings, index letter groups; English words counted as expected when the build has English fallback sources |
| Numbers check | `tools/numbers_de.py` | German vs English `\val` keys, typed numbers, decimal points |
| Strings | `strings_de.py` | interface words and book words only; the pilot's figure strings and `compute/ch10_04_de.py` removed (superseded by agent B's runner; see `infra_B_to_A.md`, `infra_A_to_B.md`) |

`strings_data.py` (155 names, 245 labels, 15 credits) was written by a helper agent (Opus) from the
extracted English strings; its uncertain terms are in §4.

## 2. Test results

All runs 2026-11-22 afternoon, on a machine shared with the English final build in `book/` and
several translator and figure agents (up to eight LuaLaTeX processes at once), so the times are
upper bounds.

| Build | Print | veraPDF PDF/UA-2 | `/Lang` | HTML (LaTeXML) | German pass | axe-core (320/1000 px, details closed/open) | Reflow 320 px | Numbers | English fallbacks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `-Chapters 10 -Draft` (first test, partial English aux: 12 refs ??) | 7.0 min | PASS | de-DE | 9.2 min, "No obvious problems" | 0 problems; 284 decimals joined, 506 data cells, 0 split | 52 runs, 0 violations | 1 page too wide: `Chx1.Sx1` (solutions), an inline formula with `k_rück` 349 px wide | 16 files ok | 11 (7 figures, 4 sections' figure texts) |
| `-Chapters 10 -Job de_ch10_A` (complete aux, no ??) | 17.3 min (load) | PASS | de-DE | | | | | | 11 |
| `-Chapters 1 -Draft` | 7.8 min | PASS | de-DE | 16 min | 0 problems; 279 decimals joined, 367 cells, 0 split | 48 runs, 0 violations, 0 too wide | 0 page overflow, 0 FAIL | 13 files ok | 12 (8 figures, 4 texts) |
| `-Book -Draft -NoFigures` | pass 1: 82 min (load); passes 2-3 still running at shutdown | pending (`build/gen/verapdf_de_book_print.txt`) | | 129.5 min in parallel (`-NoPrint -Reuse`), "Conversion complete: 69 warnings", 242 pages | 8,865 decimals joined, 13,014 data cells, 0 split; 2,572 English words on 100 pages, all in fallback files (front matter, untranslated sections, solutions) | started at shutdown (`build/gate/de_book/axe.json`) | queued after axe (`build/gate/de_book/reflow.txt`) | 336 German files: 1 flag (ch17_03 "19. Jahrhundert") | 213 (102 sources, 73 figures, 38 texts) |

Book index (print, pass 1): 910 entries, 118 with umlauts, 27 letter groups; "Übergangszustand" and
"überkritisches Fluid" sort under U before "Ultraviolettkatastrophe" (DIN 5007-1). The first book
attempt stopped on a half-written translator file (unbalanced braces); `-Draft` now swaps such a file
for the English one and lists it.

`gate_de.ps1 -Chapters 1`: GATE PASSED. `gate_de.ps1 -Chapters 10`: failed only on the reflow of
`Chx1.Sx1` (a translation matter: the German subscript makes one inline formula of the solutions wider
than a phone; for the Chapter 10 checker) and, in that run, on a PDF that the Chapter 10 translator was
rewriting at the same moment (hence the `-Job` option, below). The chapter index sorts as it should
(PDF Chapter 1: "Stoßquerschnitt, Stoßzahl" under S, letter headings A–W). The figure runner of
agent B ran in the first book attempt for every section with a string module; it stops on unfinished
modules (ch06_01 had TODOs) and once on a file locked by a concurrent run, so the book test then ran
with `-NoFigures`, and `-Draft` now lets the build go on when a section's figures fail.

## 2a. State at shutdown (OS's request, about 18:05 ET)

- The whole-book print draft (`build_de.ps1 -Book -Draft -NoFigures -NoHtml`, log
  `build/gen/run_book_draft.txt`) was in pass 2 and runs on unattended; it ends with veraPDF
  (`build/gen/verapdf_de_book_print.txt`) and `de_book_print.pdf`; a copy of the pass-2 PDF goes to
  `build/gen/de_book_pass2.pdf`. Nobody waits on it.
- The axe and reflow audit of the book HTML (`build/gate/de_book/`) runs on unattended; delete
  `build/html/axe.min.js` if it is still there afterward.
- Added after the first tests, on the orchestrator's requests: the snapshot of the last complete
  English aux (`tools/aux_snapshot.py`, `build/english_aux/`, 2009 labels from 16:41), so chapter
  builds no longer depend on a running English build; `-Job` for the whole build, and `-Reuse`;
  exemptions in `tools/numbers_de.py` (verbatim, lengths, versions, hashes, front matter); index base
  forms (`tools/index_forms.py`, `\opchemindexform`; 41 inflected `\term` entries mapped).

## Final build and gate (exact commands)

```powershell
cd translations\de
tasklist | findstr /i lualatex      # nothing may be writing book\
.\build_de.ps1 -Book                # figures (run_de.py), values, back matter, print + veraPDF, HTML
.\gate_de.ps1 -Book                 # veraPDF + /Lang de-DE, axe, reflow 320 px, numbers, no English fallback
```

On a loaded machine expect about 3 h for the print (one LuaLaTeX pass about 80 min) and 2 h for the
HTML; on a quiet machine roughly half. `-NoPrint -Reuse` builds the HTML beside a running print build.

## 3. Open items

0. **Index forms**: of 130 German `\term` entries that are not literally a term-base form, 41 are
   mapped automatically; the other 89 (list: `build/gen/index_forms_report.txt`) are mostly base
   forms the term base lacks, plus a few for the checkers (`\term[key]{...}`, or `\opchemterm` plus
   `\index`). Six files (ch00_02, ch21_02, ch21_03, ch24_01-03) have a `\term` count different from the
   English and are not paired. The HTML side of `\opchemindexform` is untested in LaTeXML.
0. **The whole-book gate** has not run end to end; the book print and audit results come from the
   unattended runs above.

1. **Front matter**: title, copyright, authors, preface and instructors pages are English until a
   translator writes `src/frontmatter_*.tex` (also `src/frontmatter_version.tex`: "November 2026").
   They are listed as fallbacks. Nobody is assigned to them yet.
2. **English-side bug** (for the English editor, not fixed here): `book/compute/make_data.py` exits 1 on
   the current registry (two NaCl entries, `lattice_constant_nbs1953` and `xrd_200_reflection_nbs1953`,
   have no label), and `book/build_print.ps1` ignores the exit code, so the English data card of NaCl
   prints the raw keys `lattice\_constant\_nbs1953` and `xrd\_200\_reflection\_nbs1953` (the English
   `book/src/data.tex` is modified in the working tree by that build). The German gives them labels
   (Gitterkonstante, Röntgenreflex (200)).
3. **Concurrent builds**: two agents building the same job overwrite each other's PDF, aux and HTML.
   `-Job <name>` now names the whole build; BUILD.md tells checkers to use their own job name.
4. **Long German words in HTML headings**: `strings_de.SOFT_HYPHENS` has the pilot's seven words;
   headings now also get `overflow-wrap: break-word`, so a missing entry breaks a word instead of
   widening the page. The reflow gate shows where a good break point is worth adding.
5. **HTML data tables**: e-notation cells now read `2,329e-04` (decimal comma, the exponent as in the
   CSV); the registry download (`registry.csv`, `registry.json`) stays English, as a data file (D2).
6. **LaTeXML index**: no letter headings of its own; the German pass adds them (h2 under the h1
   "Index"); umlauts already sort as base letters (Unicode collation). The print and HTML sort keys are
   made by two separate rules (makeindex key in `tools/index_de.py`, LaTeXML's collation), so a
   symbol-only entry may land in a slightly different place in the two editions.
7. **Not translated by the build**: the English source's own words inside fallback files, figure
   texts of sections without a `strings/` module (agent B and the translators), and the work titles in
   the image credits (kept as published).

## 4. Choices for OS

1. **Part names** (from the term base's section headings): Thermodynamik, Kinetik, Quantenmechanik,
   Spektroskopie, Statistische Thermodynamik (the term base uses "statistische Thermodynamik" for
   statistical mechanics). Semester pages: "Kapitel 0 Grundlagen" (the title the Chapter 0 translator
   gives in `ch00_opener.tex` replaces it automatically), "Teil I Thermodynamik (Kapitel 1–9)".
2. **Book title** (PDF title, HTML title): "Physikalische Chemie: Ein lebendiges, anpassbares Lehrbuch",
   as on the German cover. Cover page labels: "Umschlag", "Umschlag innen".
3. **Index letter headings** (A, B, …, "Symbole", "Zahlen") in both editions, as the task asked; the
   English index has none. Keep, or drop to match the English?
4. **"Indizes aus dem Englischen"** (front matter, after the constants): 20 rows from `stil_de.md` §4a
   (trs, vap, fus, sub, at, ads, des, cat, vib, abs, em, IC, ISC, ref, mem, ind, JT, r, f, c), each with
   the English word and its German meaning. §4a lists coll, corr, calc and meas among the kept English
   subscripts, but its own table translates them (A_Stoß, E_korr, λ_ber, λ_gem), so they are left off
   the page. Which is meant?
5. **Constants page names**: Elektrische Feldkonstante (vacuum permittivity), Photometrisches
   Strahlungsäquivalent (luminous efficacy), Atomare Massenkonstante, Physikalische Atmosphäre (term
   base), Zweite Strahlungskonstante; column heads "Wert nach CODATA 2022", "Voller Wert", "In diesem Buch".
6. **Data collections** (helper agent's doubts): Benzol (not Benzen); Bromwasserstoff,
   Chlorwasserstoff; Deuteriumhydrid for HD; "Übergangsrate" and "Relaxationsrate" although stil_de.md
   §3 says never "Rate" (they are rates in the physical sense, not reaction rates); "Fotografie" in the
   credits although the term base prefers Photo- (Photolyse); "Mittelwert eines Ringversuchs" for
   interlaboratory mean; "Tabelle, 5 Zeilen" for "table, 5 rows".
