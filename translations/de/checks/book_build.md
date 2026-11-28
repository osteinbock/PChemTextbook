# German edition: whole-book build and gate (book_build.md)

2026-11-22, Claude Opus 5.5 (`claude-opus-5-5`), high effort. Commands from `translations/de/BUILD.md`,
gate from `translations/de/agents/checker_build_de.md`. Nothing in `book/`, `spec/`, `work/` written.
Chapter 25 fixes (`checks/ch25/fixes.md`, 18:43) were in before the build started. An English build
(`book_print.tex`, LaTeXML) ran in `book/` the whole time; the German build took its references from
the aux snapshot `build/english_aux/book_print.aux` (16:42), so it did not depend on it.

## Result

**GATE PASSED (de_book)** (`build/gen/run_gate_book.txt`, evidence in `build/gate/de_book/`).

| Check | Result | Evidence |
| --- | --- | --- |
| veraPDF PDF/UA-2 | PASS | `build/gate/de_book/verapdf.txt` |
| PDF `/Lang` | de-DE | gate output |
| Print | `de_book_print.pdf`, **732 pages**, 0 undefined references, no `??` in the text | `de_book_print.log` |
| Overfull boxes | 3, all under 5 pt: 3.97 pt `src/ch08_04.tex` paragraph at lines 320–333; 0.73 pt and 0.62 pt in `build/gen/data.tex` lines 664 and 800 (data cards) | log |
| English fallbacks | **0** | `build/gate/de_book/fallbacks.txt` (empty) |
| German pass of the HTML | 242 pages, 0 problems; 8,865 decimals joined, 13,014 data cells, 0 split | `build/gen/run_book_final_html2.txt` |
| axe-core 4.14 | 242 pages × (320, 1000 px) × (details closed, open) = 968 runs, **0 violations** on every page, 0 pages wider than 320 px | `build/gate/de_book/axe.json` |
| Reflow 320 px | 242 pages, **0 page overflow, 0 FAIL**; 7 OVERHANG within the viewport (display equations in Ch5.S1, Ch11.S1, Ch14.S1, Ch15.S2 (15.6), Ch18.S1, Ch21.S2, Ch27.S1); 151 tables scroll in their focusable box | `build/gate/de_book/reflow.txt` |
| Numbers | 331 chapter files, 0 problems (the gate's `ch` set); front matter, run separately: 6 files, 0 problems | `build/gate/de_book/numbers.txt` |

Every page has `lang="de"` and no `lang="en"` attribute left.

## Times (machine shared with the English build)

| Step | Time |
| --- | --- |
| Figure runner, all 101 sections (`run_de.py`) and German TikZ | 5.4 min |
| Values, back matter, wrappers | under 0.1 min |
| LuaLaTeX pass 1 / 2 / 3 (with German index between) | 41.7 / 43.0 / 39.2 min (128.1 min with veraPDF) |
| Pass 4 (index, LuaLaTeX, veraPDF): pass 3 still said "Label(s) may have changed" | 28.7 min; aux identical afterward, no warning |
| HTML (LaTeXML, English post-processor, German pass), in parallel with the print | 70.9 min (first), 62.4 min (rebuild with the fixes below) |
| Gate | about 15 min (axe 968 runs, reflow 32 s) |

Print in all: about 2 h 40 min; HTML in parallel (`-NoPrint -Reuse`, as BUILD.md describes).

## Index

- Print: 910 entries; umlauts sort as their base letters (DIN 5007-1): under U, "Übergangsbereich,
  Übergangsdipolmoment, Übergangszustand, überkritisches Fluid, Überlagerung, …" come before
  "Ultraviolettkatastrophe". Letter headings: Symbole, A–W, Y, Z (no X). Cross-references read "siehe".
- HTML (`idx.html`): the same order; 27 headings (Symbole, Zahlen, A–W, Y, Z).
- The two editions file symbol entries differently, as `infra_A_report.md` §3.6 expected: print puts
  "180°-Puls, 90°-Puls" under "Symbole" (makeindex counts only pure numbers as numbers) and "$g$-Faktor"
  under G; HTML puts the pulses under "Zahlen" and $g$-Faktor, π-Bindung, $T_1$ … under "Symbole".
- Base forms: `\opchemindexform` works in both editions (erster/zweiter/dritter Hauptsatz, Kirchhoffsches
  Gesetz, Virialkoeffizient). **Entries still not in base form** (the term base has no entry, so the
  pairing found none; a translator fix with `\term[key]{...}` or an addition to the term base):

| File:line | Index shows | Base form |
| --- | --- | --- |
| `src/ch03_01.tex:193` | stöchiometrischen Koeffizienten | stöchiometrischer Koeffizient |
| `src/ch10_05.tex:25` | unimolekularen | unimolekular (or "unimolekularer Schritt") |
| `src/ch12_01.tex:41` | erste Ficksche Gesetz | erstes Ficksches Gesetz |
| `src/ch12_02.tex:54` | zweite Ficksche Gesetz | zweites Ficksches Gesetz |
| `src/ch19_02.tex:232` | bindende Orbital | bindendes Orbital |
| `src/ch22_01.tex:62` | stimulierten Emission | stimulierte Emission |
| `src/ch22_02.tex:118` | sphärischen Kreisel | sphärischer Kreisel |
| `src/ch22_05.tex:67` | symmetrischen Valenzschwingung | symmetrische Valenzschwingung |

(I scanned the print index for adjective–noun entries; inflected single nouns would need a term-base pass.)

## Fixed in the infrastructure

1. `tools/numbers_de.py`: the version exemption removed the English `x=2.9` but not the German `x=2{,}9`
   (`src/ch25_04_solutions.tex:48`). New `same_assignments()`: a German assignment is exempt only when
   the English has the same name and value at that place; a German `x=3{,}1` against an English `x=2.9`
   is still counted. 331 + 6 files, 0 problems.
2. `build_de.ps1 -TrustEnglishOut` (new): passes the runner's documented `--trust-english-out`. The
   English `ch01_04.py` stops when `book/compute/out/ch01_03.tex` (08:25) is older than
   `book/registry/data.json` (13:24); the check that the run's values equal `book/compute/out` still
   applies. **For the English editor**: rerun `compute/ch01/ch01_03.py` so the time stamps agree.
3. `backmatter/strings_data.py`: German labels for the two NaCl rows that the English now labels
   (37e64875): "Gitterkonstante, Kante der kubischen Zelle (s, Steinsalzstruktur, …)" and
   "Röntgenreflex (200): Netzebenenabstand, relative Intensität und Wellenlänge der Cu-K$\alpha_1$-Linie
   (s, …)". Without them `make_back_de.py` stopped the build.
4. `build_de.ps1`: a fourth pass (index, LuaLaTeX) when pass 3 says "Label(s) may have changed", as the
   English `book_print.ps1` does since 37e64875. This build ran that pass by hand, with the same commands.
5. `postprocess_de.py`: (a) the English-word check skips the citations on the page "Quellen" (18 hits
   such as "Table 5 …" in registry citations, which stay as published, `make_back_de.py`); (b)
   `<meta name="keywords" lang="en">` holding German keywords becomes `lang="de"` (102 pages); (c)
   `.ltx_toclist, .ltx_ref_title { overflow-wrap: break-word; hyphens: auto }`: long compounds in the
   contents lists ("Standardreaktionsentropien", "Gleichgewichtszusammensetzungen") widened Chx3.Sx4
   (to 390 px), Ch8 and Ch8.S4.
6. `strings_de.py`: the index cross-references in the HTML read "see" (LaTeXML's word); now "siehe" /
   "siehe auch". This came up after the HTML rebuild, so the 13 places in `build/html/idx.html` were
   replaced with that same string; the next build does it in the German pass.

The stale, truncated `de_book_print.aux` of the stopped afternoon draft broke pass 1 ("File ended while
scanning use of \@newl@bel"); it was moved to `build/gen/de_book_print_truncated_draft.aux`.

## Text fixes (mechanical, formula line breaks for the 320 px reflow)

- `src/ch03_02.tex:369-374`, Eq. 3.7 (`eqchain`): alignment point moved to the left and a break after
  ≈, so the HTML lines read "ΔrH° ≈ / Σ(gebrochene Bindungen) / −Σ(neue Bindungen)"; print unchanged (one
  line). The page was 335 px wide.
- `src/ch06_01_solutions.tex:72`: inline formula split at the second equals sign,
  `$Z=\Vm/\Vm^\mathrm{id}$ ${}=(p/(RT))/(\text{Stoffmengendichte})$`, as the next two lines already
  do. Page Chx7.Sx7 was 344 px wide.

## Left for others

- The eight index entries above (translators of Chapters 3, 10, 12, 19, 22).
- The four alt texts over 150 characters (warnings, under the 160 limit): `s223-fig1-alt` (151),
  `s224-fig1-alt` (151), `s225-fig2-alt` (156), `s242-f2-alt` (152).
- The English `book/compute/out/ch01_03.tex` time stamp (item 2 above).
