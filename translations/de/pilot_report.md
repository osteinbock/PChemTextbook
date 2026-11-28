# German translation pilot: Section 10.4 (report)

2026-11-22, 09:02–09:59 ET. Source: commit da30ab0 (version 2). Orchestrator and both checkers: Claude Opus 5.5
(`claude-opus-5-5`), high effort. Diary: `translations/process_diary_translations.md`; ledger:
`ledger/translations.jsonl` (run `de-pilot`).

**In one line:** a German 10.4 that a fresh native-level checker calls textbook prose by a chemist, in a tagged
PDF that passes PDF/UA-2 and an HTML edition with zero axe violations. It took about one hour and $23
API-equivalent, including the one-time infrastructure. The English source and tools stayed untouched.

## 1. What was made

| Piece | Where |
| --- | --- |
| German rule file (14 open choices, D1–D14) | `translations/de/spec/stil_de.md` |
| Term base (T1–T4 open; T5 decided by OS: Reaktanten) | `translations/de/spec/termbase_de.md` |
| Translation: 10.4, practice items, solutions, Chapter 10 opener | `translations/de/src/` |
| String table (figure labels, alt-text and long-description templates, CSV headings, TikZ labels, HTML words, soft hyphens) | `translations/de/strings_de.py` |
| German figures without forking the English script | `translations/de/compute/ch10_04_de.py` |
| Print overlay over the unchanged English style | `translations/de/opchem-de.sty` |
| Wrappers derived from the English ones at build time | `translations/de/tools/make_wrappers.py` |
| German number forms for `\val` | `translations/de/tools/de_values.py` |
| References to the rest of the book, matching counters | `translations/de/tools/extlabels.py` |
| German HTML pass after the English post-processor | `translations/de/postprocess_de.py` |
| One build command (figures, print and veraPDF, HTML) | `translations/de/build_de.ps1` |
| Checker reports | `translations/de/checks/lang_flags.md`, `build_flags.md` |
| Outputs (not tracked) | `translations/de/de_print.pdf` (8 pages), `translations/de/build/html/` |

## 2. What worked

- **Numbers stayed the English script's.** The German figure script runs `book/compute/ch10/ch10_04.py`
  unchanged, in the same process. `registry.ROOT` points at `translations/de/build`, and matplotlib's
  `Text.set_text` goes through the string table, so labels and decimal-comma ticks change but no curve or
  number does. The run checks that its values equal `book/compute/out/ch10_04.tex`. Alt texts and long
  descriptions are German templates filled with the numbers of the English text, in order, and the counts
  are checked. In the PDF, every `d.d` is a section, equation or figure number; there are no decimal points.
- **Locale-aware `\val` without touching the English source.** Each numeric value gets a German text form and
  a math form (`\mathord{,}`, thin-space groups from five digits). `\SI`, `\num` and `\qty` are wrapped so that
  siunitx receives the English value and prints the comma itself. This closes the known risk of `\val` keeping
  its decimal point outside `\SI` and `\num`.
- **Same numbering as the English book:** Gl. 10.18–10.22, Abbildung 10.7–10.9, Beispiel 10.4, Herleitung 10.1,
  Ü10.23–Ü10.30, V10.10–V10.11. All 21 labels were checked against the English aux.
- **Accessibility at the first build.** PDF/UA-2 PASS with `lang=de-DE` and German /Alt on all three figures.
  axe-core reported 0 violations in 32 runs (8 pages × 320 and 1000 px × details closed and open). The reflow
  failures (German headings, B3) are fixed.
- **The checkers earned their cost.**
  - Language: 46 flags. The recurring defect is specific to German: verb-second word order puts a formula next
    to a value ("Gl. 10.19 −Ea/R" reads as a subtraction). There were also calques and two lapses from my own
    term base. Its verdict: competent textbook prose by a chemist, with the physics carried over.
  - Build: 8 flags, each with tool evidence. The HTML MathML split "340, 7" into two numbers, my data-table
    regex never fired, long compounds widened the page at 320 px, and two German figure labels touched lines.
  - All but two flags are fixed: L46 and B8 go to OS (§6).
- **OS's two corrections** ("Edukte" is old-fashioned; "Flasche" is odd for the methane canisters) became a
  general rule (stil_de.md §3a): current university German over textbook-tradition vocabulary, and objects
  named by function. It applies to the script-generated text too.

## 3. What the English source and tools would need for translation (a list; nothing done)

1. **English words hard-coded in the four build files.**
   - Files: `opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `postprocess_html.py`.
   - Words: box names, opener labels, Key idea, Practice and challenges, Section/Chapter, the P/C labels, Long
     description, Data plotted, download as CSV, navigation words, `lang="en-US"`.
   - The German overlay re-declares eleven environments and commands for this alone. Fix: one `\opchemname{…}`
     string file per language, and a string dict in `postprocess_html.py`.
2. **`postprocess_html.py` matches English text.** It looks for `Chapter (\d+)` and `Before you start.`, so the
   German build has to keep those words until it has run. Match by class instead.
3. **"Your turn" is detected by its string** in `\step` (the extra space above it). Use a separate command.
4. **Unit words written raw in math.** `\mathrm{cm^3\,molecule^{-1}\,s^{-1}}` appears 116 times in 23 files.
   A siunitx unit `\molecule` declared once would make the translation a single line; German needed new macros
   and an edit at every occurrence.
5. **Prose in compute scripts.**
   - 89 scripts write alt texts and long descriptions as f-strings; figure labels and CSV headings are inline.
   - The template-with-numbers method works without touching the English scripts, but every script needs its
     entries in a string table.
   - Two values are words ("seven", "four"), and words carry grammar ("vier Mal", not "vier-mal").
   - As `work/v2/README.md` already says: one string function in the scripts, and no word values.
6. **`\val` could be locale-aware at the source.** Let `\val` wrap numerics in `\num` (print), and let the
   LaTeXML binding emit one `<mn>`. Then the language is a siunitx setting. LaTeXML's siunitx writes the comma
   as `<mo>`, which the German pass now repairs.
7. **TikZ labels sit at fixed coordinates sized for English words.** "Reaktanten" ran into the axis; the German
   version had to move a node and an arrow (`strings_de.TIKZ`). Anchor labels to features, or leave room.
   Every translated schematic needs a visual check (37 TikZ sources).
8. **HTML headings:** `.chaptitle` needs `min-width: 0` (harmless in English). German compounds need soft hyphens
   or a hyphenation dictionary, because headless Chrome did not hyphenate German headings.
9. **Generated back matter is English**: data collections (`make_data.py`, quantity labels), constants page,
   image credits. Each needs a string table.
10. **Index:** 875 `\term` entries. German sorting (umlauts) needs a makeindex or xindy style. Not tested: the
    pilot has no index.
11. **Hyphenation patterns:** the print build fell back to legacy German patterns. Fixed with OS's approval:
    `miktex packages install dehyph-exptl`, then `initexmf --mklangs`; both are needed on any build machine.

## 4. Measured time and cost

| Step | Wall time | API-equivalent |
| --- | --- | --- |
| 1 Rule file and term base | 5 min | $2.55 |
| 2–3 Infrastructure and translation (orchestrator) | 25 min | $10.93 |
| 4a Language checker (fresh agent) | 9 min | $2.47 |
| 4b Build and accessibility checker (fresh agent) | 12 min | $3.48 |
| 4c Language fixes (orchestrator, 09:33–09:49) | 16 min | $3.48 |
| 5 Build-check fixes, rebuilds, report (orchestrator) | 10 min | $1.35 |
| **Total** | **56 min** | **$23.28** (orchestrator $17.33 for the whole run, checkers $5.95) |

The checkers ran in parallel with other work, so the wall times overlap. The section is 4,603 words
(text 3,184, practice 526, solutions 893; wc, LaTeX included). Translating it took me about 25 minutes of
the 25-minute step 2; the rest was infrastructure that is now built.

## 5. Estimate for the whole book

- **Size.** About 540,000 words of source: sections 373k, solutions 93k, practice 66k, openers and front
  matter 8k. That is about 117 times this section, in 101 sections and 27 openers. Add 186 figures (37 TikZ)
  and the generated back matter.
- **German, per section once the infrastructure exists.**
  - About $9–12 API-equivalent: a translator agent about $3–4, the two checkers about $6, fixes about $1–2.
  - Whole book: roughly **$1,000–1,300**.
  - Plus a one-off of perhaps $100–200 for items 1–9 of §3 (string tables for the build files and the
    generated back matter, German index sorting) and a book-wide terminology pass.
  - Wall time: about a day with ten agents in parallel, plus a full German build. With one agent at a time,
    about 50 hours.
  - A native-speaking chemist should read a sample of every chapter: the pilot shows that OS caught at a glance
    what I had chosen with care ("Edukte").
- **Simplified Chinese, roughly 1.3–1.5 times the German cost.**
  - Numbers are easier: Chinese keeps the decimal point, so `\val` needs nothing.
  - Typesetting is harder: CJK fonts in LuaLaTeX (luatexja) under tagging, line breaking without hyphenation,
    CJK fonts embedded in matplotlib and TikZ, a larger term base (Chinese chemistry terms are standardized but
    not cognate).
  - Needed first: a one-section typesetting pilot (PDF/UA-2 with CJK is untested here) and a native reviewer.

## 6. Open choices for OS

- **Rule file** (`stil_de.md`, end), each with a proposal:
  - D1: keep the subscripts f and r.
  - D2: CSV files keep the decimal point; the HTML table shows a comma.
  - D3: no Swiss spelling.
  - D4: write "Abbildung" in full in running text.
  - D5: how to render "Notice that".
  - D6: Kohlenstoffdioxid.
  - D7: Caesium.
  - D8: "Jetzt Sie" for Your turn.
  - D9: label "Mathe" (box "Mathe-Hinweis").
  - D10: "Warum es zählt".
  - D11: "Übungen und Vertiefungsaufgaben" with labels Ü/V, or keep P/C so labels match across editions.
  - D12: "Molekül⁻¹" in units.
  - D13: "20 %" with a thin space.
  - D14 (from the language checker): name the 10 K rule "RGT-Regel" once in the misconception box, as German
    students know it. This adds to the English, hence your call.
- **Term base** (T1–T4):
  - T1: Stoffmengenanteil, with Molenbruch once.
  - T2: Potential.
  - T3: no "Geschwindigkeitskoeffizient".
  - T4: "Gipfel" of the barrier.
- **B8:** done (OS approved the download; see §3, item 11).
- **Scope:** go on to the whole of Chapter 10 (and then the book), or wait for the English v2 builds to settle
  first? The pilot's references came partly from a sandbox aux, because a full English build was rewriting
  `book/book_print.aux` during the run.

## 7. Summary for OS

The German 10.4 is done and builds cleanly: PDF/UA-2 PASS, zero axe violations, the English book's numbering,
and decimal commas everywhere a reader looks. The English source, compute scripts and style files are
untouched. The checkers found 54 real issues; 53 are fixed, and one (the RGT-Regel, D14) is yours. One hour and $23 for this section suggests
about $1,000–1,300 for the whole book in German. Most of the friction comes from English words hard-coded in
four build files and in the compute scripts; the §3 list says what to change before a full translation.
