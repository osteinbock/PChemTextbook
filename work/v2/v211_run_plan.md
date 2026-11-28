# Version 2.1.1: run plan (written 2026-11-25, about 10:36 ET, for a fresh orchestrator session)

OS = Oliver Steinbock, editor-in-chief. He wants short answers, the plain message first, no hedging, US English, and
clock times from `sh pilot/now_et.sh`. Start only when OS says go (he approved a fresh session at 10:35; the go for the
run itself is his word in that session).

## Read first, in this order

1. `CLAUDE.md` and the five rule files in `spec/` (in full).
2. `work/v2/v211_items.md`: **the authoritative list of what 2.1.1 contains** and what was decided against.
3. `process_diary_v2.md`, entries of 2026-11-25 (08:05 onward).
4. ChatGPT's Spanish review: `<paper-folder>/OpenPChem_Spanish_v2_1_Review_for_Claude_2026-11-25.md`
   (items T01–T10 Spanish translation, S01–S22 errors inherited from the English, L01–L18 Spanish wording, E01, the
   English leftovers on es pp. 599–602, R38).
5. `translations/es/checks/report_to_os_2026-11-25.md` and `translations/process_diary_translations.md` (last entries):
   how the Spanish and German runs were built and gated; line 735 onward shows how English 2.1 edits were carried
   into German.
6. `work/v2/HANDOFF_release.md`: how the English release was built and checked (print, HTML, veraPDF, axe, reflow).

## Budget and stop rules

- Weekly usage 48% at 10:36 (resets 2026-11-28, 20:00 ET). Estimate for this run: 25–35 points.
- Check usage (`get_usage`) after each step. The Spanish comma edition
  is built last and only if usage is below about 85% when everything else has passed.
- Content agents: Opus 5.5, high effort (memory: agents-opus-high). Scripted, checked steps may use Sonnet.
- Background agents can stall silently: check quiet agents' files and processes about hourly.

## What OS asked for (his own list, 2026-11-25; page numbers refer to `releases/OpenPChem_v2.1_2026-11-24.pdf`)

Equation layout. Try each; keep a change only if the line fits the column in print **and** the HTML still reflows at
320 px (OS: "be mindful with tighter eqs in html"). The book has `eqchain` (one line in print, aligned in HTML) and
`\eqbreak`; see `spec/formatting.md`. Not every request will fit; then do the nearest smaller merge, or leave it.

| Where | Request |
| --- | --- |
| p. 53, after "and the enthalpy change of the reaction, as in" | the reaction on one line |
| p. 62, after "…heat capacity of whatever is warmed. Equating the two routes gives" | ΔH sits alone, then a column break, then "+ integral": join |
| p. 82, after "…the molar entropy of the liquid at temperature T is" | one line; if not, lines 2 and 3 on one line |
| p. 99, after "Integrating Eq. 5.30 from T1 to T2 gives" | 4 → 3 lines (last two terms on one line); the paragraph before reads dense (rewrite lightly) |
| p. 114, after "of slope −Sm (Eq. 6.2), and for melting" | 4 → 2 lines |
| p. 132, after "give the third," | move "−N_B ln N_B" up, saving a line |
| p. 178, after "The enthalpy follows from Eq. 9.8 in the same way," | fewer lines: no breaks before the two × factors |
| p. 180, after "…lead(IV) oxide is reduced," | each half-reaction on two lines; same for the reaction below |
| Eq. 11.2 | two lines instead of three; same for p. 225 after "The rate equations are then" |
| p. 11.14 (Section 11.x), after "after n steps reads" | 6 → 4 lines |
| p. 298, after "The next two wavefunctions are" | 4 → 2 lines |
| Eq. 17.3 | two lines |
| Eq. 18.5, Eq. 18.6 | two lines each |
| p. 370, after "The mean of the two like bonds is 293.3 kJ mol−1, so that" | three lines: bring the negative term up to line 1 |
| p. 382, after "For butadiene only the first two entries of the first row are nonzero, so" | first two lines on one |
| p. 420, "Taking out the common factor" | the sentence reads dense (rewrite lightly) |
| p. 468, last equation after "Applied to every factorial, as in the mixing count of Section 7.2, it gives" | one line |
| p. 478, after "sum carrying its spin weight," | fewer lines (exponents up) |
| Eq. 26.11 | one line |
| p. 498, after "two HD lie higher than one H2 and one D2 by" | two lines |
| Eq. 27.4 | rethink the line breaks |
| p. 507, after "from the thermal energies of the molecules," | rethink the line break |

Figures and other items are in `v211_items.md` (Fig. 17.6 six panels from `work/v2/samples/fig17_6_test/`, version
3 = `six_tail_c.py` angles; Figs. 7.6 and 7.9 a little brighter, 7.9 gently, credits say "brightened"; Fig. 15.5
λ/arrow features up a little, aligned minimum to minimum; Fig. 4.3 own key entries for the two adiabat labels; Fig.
9.4 "pits" → grooves; Eyring in 11.1 with "degree of freedom" plus S21 in 27.1; 25.2 level vs. state; 16.1 sentence
split; the 4f/3p sentence at Fig. 17.6).

## S-items (English errors found through the Spanish review; fix all except S15, Claude's judgment approved by OS)

S01 Maxwell exponent (ch01_02:232, 283, 293) · S02 ch02_04:61 · S03 Fig. 7.12 Debye–Hückel slope · S04 P9.4 Cu²⁺
electrons · S05 R9.8 · S06 ch10_01:81 · S07 ch11_01:174 minus sign · S08 flow vs. flux, ch12_02 · S09 ch13_02:75–84
Rayleigh–Jeans · S10 operator definition ch14_01:101 · S11 baseball minimum spread ch14_04 · S12 hc, ch17_01:327–331 ·
S13 effective charge P18.13 · S14 ch18_04:368 · S16 principal axes ch22_02:84 · S17 "In every laser" ch23_03:166–180 ·
S18 magnetic equivalence ch24_02 · S19 OCH₃ neighbor ch24_02:269–281 · S20 stationary point ch25_01:236 · S21 K‡/A_col
dimensions ch27_01:331–334, 452 · S22 same-phase points ch13_01:23. Line numbers are from the review (Spanish files)
or from a spot check of `book/src`; find each by content. Each fix minimal (CLAUDE.md rule 3); a number changes only
through the section's compute script (rule 1).

## Steps

1. **English edits** (parallel Opus agents, each on its own files; no two agents on one file): (a) S-items, Eyring,
   25.2, 16.1, 9.4, the two dense passages, the 17.6 sentence; (b) the equation table above; (c) figures (17.6 into
   `book/compute/ch17/ch17_02.py` with alt text, long description, CSV rows, caption; 7.6, 7.9, 15.5, 4.3; registry and
   credits). Each batch gets one independent checker (science, numbers, style, accessibility), then the fix.
   Version line: `\opchemversion` 2.1 → 2.1.1 in `book/src/frontmatter_version.tex` and the date; check the version
   notes and `CITATION.cff` for the version.
2. **English build and gate:** `book/build_figures.ps1`, `book/build_print.ps1`, `book/build_html.ps1`; veraPDF ua2
   PASS, no undefined references, axe 0 violations, 320 px reflow 0 FAIL; page count against 2.1; spot-check every
   item of the table. Save `releases/OpenPChem_v2.1.1_<date>.pdf` (releases/ is not tracked).
3. **Carry into German and Spanish** (translator agents, Opus high, as for 2.1): every English change, the new
   figure strings, the version line. Plus German and Spanish **caption pass** (rules in `v211_items.md`, 10:30);
   plus Spanish only: T01–T10, L01–L18, E01 (`translations/es/backmatter/make_back_es.py`:315), the English data-reference
   prose on pp. 599–602 and the gate hole that let it through (`make_back_es.py`:440 and 474–475: `\en{}` exemptions
   and dropped `\datasource` lines before `check_left`; check German for the same hole), code comments "# carbons" /
   "# bonds" (ch20_02:203, 205), R38 in `translations/es/spec/estilo_es.md` softened to a preference, the Perplexity items, and the
   grep-led calque pass. Translators fix; an independent checker per language reads every changed passage.
4. **Translation builds and gates:** `translations/de/build_de.ps1` + `gate_de.ps1`; `translations/es/build_es.ps1 -Book`
   + `gate_es.ps1` (point edition). Then, only if usage allows, `build_es.ps1 -Book -Comma` (writes `build_comma\`; add
   the HTML cross-link between the two Spanish editions in the Spanish postprocessing first). Save the release PDFs
   with 2.1.1 names. A changed-pages read per edition (the pages touched by 2.1.1), not a whole-book read.
5. **Close:** commit after each step, own files by path (CLAUDE.md: commit a run's `work/` folder after its editor
   step). Annotated tag `v2.1.1` on the final commit, **local only**; `v2.1` stays where it is. Known-issues drafts
   `work/v2/known_issues_en.md`, `_de.md`, `_es.md` to OS (English labels in third-party photos 7.6 and 9.3 for the
   translations; translations are agent-checked machine translations, no native review promised). Ledger lines,
   run `v211`, in `ledger/v2.jsonl` and `ledger/translations.jsonl` (`ledger/README.md`, `pilot/ledger_line.py`).
   Diary entries in `process_diary_v2.md` and `translations/process_diary_translations.md` as things happen.

## Never

Push or push tags. Rewrite past diary entries.
Type a number by hand. Change `spec/` without OS's approval (R38 lives in `translations/es/spec/estilo_es.md`,
which OS left to Claude's judgment; record it in the translations diary).
