# Chinese pilot: disposition of ChatGPT's review of the built pilot (ZH-F2, 2026-11-26)

Fixer: ZH-F2 (Claude Opus 5.5, `claude-opus-5-5`), role `translations/es/agents/fixer_es.md`, on OS's brief for this
pass. Input: `checks/review_pilot_gpt.md` (review of `releases/pilots/OpenPChem_zh_pilot_10.4_2026-11-26.pdf`, SHA-256
53e90c26…). Every claim was checked before acting; the review is suggestions only. Nothing was committed; nothing
outside `translations/zh/` was changed. `build.lock` was held from 13:53 to the end of the gate run.

## One row per review item

| Item | Verdict | What changed, where | Reason |
| --- | --- | --- | --- |
| ZH-01 relative uncertainty, absolute value | to the English 2.2 list (orchestrator); not changed in Chinese | none | Confirmed: the sentence is generated from the English `book/compute/make_constants.py` prose; the numbers already use `abs(q)`. A shared-source fix, then regenerate |
| ZH-02 grouping of numerical temperatures in denominators (1/286.0 K, (T/300 K)^n) | to the English 2.2 list; not changed in Chinese | none | Confirmed in `src/ch10_04_solutions.tex` (C10.11, P10.26) and `src/ch10_04_practice.tex` (P10.29); the notation is the English source's |
| ZH-03 decimals split in the PDF MathML | **fixed** | new `zh_mathml_decimal.lua`, loaded by `opchem-zh.sty`; new checker `tools/mathml_decimals_zh.py` | Cause found (below): luamml, not siunitx or the Chinese decimal setting. **Chinese pilot: 224 split before, 0 after** (224 now one `<mn>`). English 2.1.1 release: 16,188 split; Spanish 2.1.1 (decimal point): 16,186 split (read-only; not changed) |
| ZH-04 P10.25(b) intermediate rounding (9.07 against 9.08) | to the English 2.2 list; not changed in Chinese | none | The rounding is in `book/compute/ch10/ch10_04.py`; the Chinese prints the English value |
| ZH-05 two lines spill onto PDF p. 17 | **fixed** | `src/ch10_04_solutions.tex`: `\enlargethispage{\baselineskip}` at the start of the P10.23 solution (first column) and of the C10.10 solution (second column), with a comment line | Each column of the solutions page takes one more line, so the two lines come back and the columns end level; the PDF has 17 pages, not 18. `\looseness=-1` was tried first on P10.26, P10.28 and P10.29: only P10.26 shortened, and only by squeezing the math spaces of one line to nothing (1/T₁−1/T₂=3.073×10⁻⁴), so it was taken out |
| ZH-06 loose formula lines | **partly fixed** (local means only) | `src/ch10_04_practice.tex`: P10.25 reaction NO + O₃ → NO₂ + O₂ as a display; P10.30 reaction as a display and its rate constant as a two-line `align*` display (k = 3.3×10⁻³⁹ … / × exp(+530 K/T)); `\hangafter=0` after each display so the rest of the item keeps the hanging indent | P10.25 and P10.30, the loosest lines of the book (up to 0.41 em between characters), are gone. Not fixed, each for a reason: **P10.23 and P10.25 solutions (p. 6)**: the formula that cannot fit (−E_a/R; the k value with its unit) would need a display, two lines more on the full solutions page (against ZH-05); **author page, first line**: （Dr. rer. nat.） is tied by R33 and cannot fit; **p. 4, "56 K"**: the wide spaces around numbers come from the boundary stretch (`BOUNDARY` in `zh_spaces.lua`), a global setting OS excluded from this pass. What remains (16 lines above 0.2 em, was 21) needs punctuation compression or the native reader's rewording (pilot_fixes.md, B3 options) |
| ZH-07 compare 10/14 leading | not done in this pass; for OS | none | Already proposed as B10 (`checks/pilot_fixes.md`); a design decision for OS and the native reader at actual size |
| ZH-08 "验。" alone on a line at the top of the right column (PDF p. 6) | **fixed** | `src/frontmatter_preface.tex`: 经得起`\mbox{检验}`。 | The last line now reads 起检验。, and 检验 is not split. Tried and dropped: `\looseness=-1` (Chinese spacing has no shrink, so the paragraph cannot lose a line) and `\mbox{经得起检验}` (it reflowed the paragraph and stretched its first line, 始于 2026 年 11 月 10 日, into wide gaps around the digits). The break inside 经得起 is an ordinary Chinese character break, which the reviewer says should stay allowed |
| ZH-09 preface opening | for the native reader | `checks/questions_zh.md` Part B item 21 | Wording suggestion; current and suggested forms recorded |
| ZH-10 变化陡峭 | for the native reader | Part B item 22 | Wording suggestion |
| ZH-11 key idea and summary copy | for the native reader | Part B item 23 | Wording suggestion |
| ZH-12 两温度形式的式 (10.21) | for the native reader | Part B item 24 (with the reviewer's one source for 定积分式) | Wording suggestion; also "for OS" 3 of the language check |
| ZH-13 并在每个气块的温度下使用它 | for the native reader | Part B item 25 | Wording suggestion |
| ZH-14 要让一个人担任做决定的编辑 | for the native reader | Part B item 26 | Wording suggestion |
| Parallel-pathway paragraph, split into two sentences | for the native reader | Part B item 27 | Wording suggestion; the conditions to keep are named there |
| NO + O₂ minimum, "更宽温度范围的测量表明……" | for the native reader and the English 2.2 list | Part B item 28 | The English says the same as the Chinese (`book/src/ch10_04.tex`, line 445): a source-level clarification |
| ZH-15 index: 见 references (R58g) | listed, not fixed | none | Not small: it needs `\index{…\|see{…}}` entries in the source, a Chinese `\seename` in both overlays, sort keys for English headwords and a pass of the HTML index through the English-left check. For the full-book pipeline |
| ZH-15 index: ASCII comma between headword and page | **fixed** (provisional, native reader) | `tools/make_wrappers.py` writes `delim_0/1/2 "\quad "` into `build/gen/index_zh.ist` | Print now matches the HTML index, which already separates headword and page numbers by a space: 活化能  1. The separator between several page numbers (`delim_n`) stays ", " (no entry in the pilot has two pages) |
| ZH-16 constants-table exception to R16 | **fixed** (rule text) | `spec/style_zh.md` R16: one sentence naming the constants page as the exception (CODATA values grouped in threes on both sides of the point, as in the English page, `\opchemconstantstable`) | The output was right; the rule did not say so |
| ZH-17 "不到 1.2 kJ mol⁻¹" | to the English 2.2 list; not changed in Chinese | none | Confirmed: the English says "agree within" (`book/src/ch10_04_solutions.tex`, lines 87–89); the fix is the shared wording |
| Slope apposition (−E_a/R called an energy in the English) | to the English 2.2 list | none | The reviewer confirms the Chinese is right; the English sentence (`book/src/ch10_04.tex`, around lines 118–119) needs the clarification |
| Metadata: empty author field | listed for OS | none | The English build leaves it empty too; a book-wide choice |
| Suggested citation: Chinese title with the English DOI | listed for OS | none | Whether readers cite the English edition or the translation is an editorial decision |
| Cover PDF document title (from OS's brief, not the review) | **fixed** | `strings_zh.py`: new `cover_title()`; `cover/make_cover_zh.py` uses it | Now 物理化学：封面（试译版） in the Info dictionary and in XMP dc:title (x-default and zh-Hans); was "物理化学: cover" |
| Mandarin listening test | open, native reader | already Part B item 6 | No Mandarin voice on this machine |
| HTML not rerun by the reviewer | rerun here | gate (below) | — |

## ZH-03: cause and fix

- **Cause.** luamml 0.9.3 (`luamml-convert.lua`) lists "." among the characters that are always an operator
  (`always_mo`), and that list is checked before its own rule that joins a "." or "," between digits into the number
  (`maybe_to_mn`). The rule is therefore reached only by the comma: the decimal-comma builds (Indonesian, Spanish
  comma) get one `<mn>` per decimal, and every decimal-point build splits them. It is not the Chinese
  `output-decimal-marker` setting: a typed `$1.381$` splits the same way as a siunitx number. The Indonesian PDF the
  reviewer compared was the comma build; the Indonesian point build has 225 split decimals in its MathML file.
- **Fix.** `zh_mathml_decimal.lua` wraps luamml-convert's `process()` before luamml.sty loads (at
  `\begin{document}`), and after each formula joins every sibling run `mn`, `mo["."]`, `mn` (the second may be the base
  of an msub/msup/msubsup, 1.5²) into one `mn` with the glyph nodes of all three, so the structure element writer puts
  them in one marked-content sequence. A "." that is not between two digit tokens is untouched (a full stop after a
  formula, .888, a.b). The page does not change. The log prints `ZH MathML decimals: 224 joined into one mn`. Tested
  first on a small document: 286.0, 6.455 K, 1.5², 0.50. (full stop kept as mo), .888 (kept), 12 345.678,
  1.381e−23, 2.07×10⁻¹².
- **Checker.** `python -I tools/mathml_decimals_zh.py <pdf> [--list N]` walks the structure tree (pypdf), reads the
  text of each MCID (pdfplumber) and counts sibling runs mn, mo["." or ","], mn whose ends are digits, and `mn` holding
  digit.digit. Read-only.

| PDF | split decimal points | whole decimals (one mn) |
| --- | --- | --- |
| Chinese pilot as reviewed (`releases/pilots/…zh_pilot_10.4…pdf`) | 224 | 0 |
| Chinese pilot after this pass (`zh_10_04.pdf`) | 0 | 224 |
| Indonesian pilot release (comma build) | 0 | 0 (its decimals are commas, already one mn) |
| English 2.1.1 release (`releases/OpenPChem_v2.1.1_2026-11-25.pdf`) | 16,188 | 0 |
| Spanish 2.1.1 release (`releases/OpenPChem_es_v2.1.1_2026-11-25.pdf`) | 16,186 | 0 |

The English and Spanish releases also show 230 "split commas", which are not decimals (coordinate pairs and lists
such as (0,0) and (1,1)). The same Lua file would fix the English and Spanish builds if loaded there; that is for the
orchestrator (English 2.2). Related, not raised by the reviewer and not changed: a thin-space digit group prints as two
numbers with an `mspace` between them (12 400 → `<mn>12</mn><mspace/><mn>400</mn>`; 107 in the Chinese MathML file,
104 in the English book's).

## Also fixed: the build's Lua files were not tracked

`translations/zh/.gitignore` ignores `/zh_*.*` (the build outputs), which also caught the four Lua sources
`zh_spaces.lua`, `zh_punct.lua`, `zh_lines.lua` and the new `zh_mathml_decimal.lua`: the committed pipeline (c46b6f7e)
lacks the first three. One line `!/zh_*.lua` makes them visible to git; they are untracked now and need adding at
the next commit. (No other pipeline has Lua files.)

## Build and gate

Test builds under the job name `zh_f2t` (print only; deleted afterwards), then `.\build_zh.ps1 -Sections 10.4` and
`.\gate_zh.ps1 -Sections 10.4`: **GATE PASSED (zh_10_04)**. Logs `build/zh_10_04_f2_build2.txt`,
`build/zh_10_04_f2_gate2.txt`; the first final run (`…_f2_build.txt`, `…_f2_gate.txt`) also passed, before the
preface was changed from `\mbox{经得起检验}` to `\mbox{检验}`.

| Check | Result |
| --- | --- |
| veraPDF PDF/UA-2, `/Lang` | PASS, zh-Hans; cover PDF PASS |
| PILOT mark | artifact on p. ii (#E8E8E8) and on the cover (#808080) |
| Line check (print) | 795 lines, 0 bad |
| axe, reflow at 320 px | 88 runs, 0 violations; 22 pages, FAIL 0, OVERHANG 0 (OK-SCROLL 5, as before) |
| Numbers, digit groups, labels | 0 problems; 0 comma groups; 21 labels, 0 differ |
| English fallbacks, English left | 0, 0 |
| Log | 0 overfull; 16 underfull (21 in the reviewed build); `ZH MathML decimals: 224 joined into one mn` |
| MathML decimals (`tools/mathml_decimals_zh.py zh_10_04.pdf`) | 0 split, 224 whole |
| Loose lines (`tools/loose_lines_zh.py`) | 16 lines above 0.2 em (21 in the reviewed build) |
| Pages | 17 (was 18); `zh_10_04.pdf` SHA-256 1b02c192b6ddb63aa35295ee79fe0271d8295ebff62fa53139b0c6c7960c7f21 |

**Looked at by eye**, MuPDF (PyMuPDF 1.28.2) and Poppler (MiKTeX `pdftoppm`), 100 dpi: p. iv (preface: 起检验。 as the
last line, first line of the paragraph normal), p. 2 and p. 4 (Figures 10.7 and 10.9: every Chinese label drawn in
both engines), p. 5 (P10.25 and P10.30 with their displays, the hanging indent kept after each display, no loose
line), p. 6 (solutions: both columns one line longer and level, the last line of C10.11 on the page, the folio
clear), p. 7 (the index, 活化能  1, directly after the solutions). Cover PDF title read back: 物理化学：封面（试译版）.

## Files changed

`opchem-zh.sty`, `src/ch10_04_practice.tex`, `src/ch10_04_solutions.tex`, `src/frontmatter_preface.tex`,
`strings_zh.py`, `cover/make_cover_zh.py`, `tools/make_wrappers.py`, `spec/style_zh.md` (R16), `checks/questions_zh.md`
(Part B items 21–28), `.gitignore`. New: `zh_mathml_decimal.lua`, `tools/mathml_decimals_zh.py`, this file.
`build.lock` released at the end.

## For the orchestrator (English 2.2 list)

ZH-01, ZH-02, ZH-04, ZH-17, the slope apposition, the NO + O₂ minimum wording, and ZH-03 itself: the English and
Spanish releases split 16,188 and 16,186 decimals; `zh_mathml_decimal.lua` is language-neutral and could be loaded by
`book/opchem-print.sty` (and the Spanish and German overlays) unchanged.
