# Chinese pilot: fixes after the language and build checks (ZH-F, 2026-11-26)

Fixer: ZH-F (Claude Opus 5.5, `claude-opus-5-5`), role model `translations/es/agents/fixer_es.md`. Inputs:
`checks/pilot_check.md` (E1–E17, ZH-K), `checks/build_check.md` (B1–B10, ZH-B), the translators' notes in
`checks/ch10_04/notes.md` and `checks/frontmatter/notes.md`. Rules: `spec/style_zh.md` 0.2, term base 0.2, strings
glossary 0.2. Each flag was read in context against the English 2.1.1 before it was applied; nothing was committed.
`build.lock` was held from 12:21 to the end of the gate run.

## Language and fidelity flags (E)

| Flag | Verdict | What changed, where |
| --- | --- | --- |
| E1 | applied | `src/ch10_04.tex`: 两温度形式的式 (10.21) 还告诉我们 (no 这一两… collision). The term 两温度形式 stays open for the native reader (check's "for OS" 3) |
| E2 | applied | `src/ch10_04.tex`: 升温时其速率常数却增长得更快 |
| E3 | applied | `src/ch10_04.tex`: 这条规则才大致适用 (只有……才 unchanged) |
| E4 | applied | `src/ch10_04.tex`: 即以反应分子的能量对反应进程所作的图 |
| E5 | applied, both parts | `src/ch10_04.tex`: 则是能垒顶部高出产物的高度; 两个活化能之差就是…… |
| E6 | applied | `src/ch10_04.tex`: 局部活化能随温度升高而增大 |
| E7 | applied | `src/ch10_04.tex`: 远比分子速率的变化陡峭 |
| E8 | applied | `src/ch10_04.tex`: 可使 ln(k₂/k₁) 的值改变约 x% |
| E9 | applied | `src/ch10_04.tex`: 测量值的阿伦尼乌斯图是弯曲的 |
| E10 | applied (fidelity) | `src/ch10_04.tex`, In practice: 近地面温暖处每个甲烷分子被去除的速率是这种高空空气中的 5.3 倍. The English compares one molecule's removal (k[OH] at equal [OH]); the factor holds only for that reading. The larger quantity stays the subject (R46) |
| E11 | applied | `src/ch10_04.tex`: 远在为 E_a/R 给出的不确定度 |
| E12 | (a) rejected, (b) applied | (b) `src/ch10_opener.tex`: 分离变量和对数对 1/T 作图所得的直线. (a) rejected: in 反应进度和气体的反应焓与反应热力学能之差, 和 beside 与……之差 lets (反应进度和反应焓) be read as the first term of the difference; 以及 marks the higher-level join, which is the grouping the English has |
| E13 | applied | `strings/ch10_04.py` `s104-fig2-alt` and `spec/strings_glossary_zh.md` §3c: （#0 到 #1 开尔文）. The runner's checks pass (each placeholder once, alt text under 150 code points) |
| E14 | applied | `src/frontmatter_preface.tex`: 也正是在这门课上，许多化学专业的学生第一次把微积分当作工具来使用，而不是当作一门独立的学科来学习； |
| E15 | applied | `src/frontmatter_preface.tex`: 它可以免费阅读和打印，也可以自由改编 |
| E16 | applied | `src/frontmatter_authors.tex`: 没有公开该模型的参数量 |
| E17 | applied (pipeline) | The HTML start page now has the PILOT sentence once, under the title (`postprocess_zh.py`). The small-print copy is a macro: `\opchemzhpilotnote` prints it in print (`opchem-zh.sty`) and is empty in HTML (`opchem-html-zh.tex`); `tools/make_wrappers.py` writes the macro instead of the minipage |

## Build and accessibility flags (B)

| Flag | Verdict | What changed, where |
| --- | --- | --- |
| B1 | fixed | Downloaded the TrueType Noto Sans SC from google/fonts (`NotoSansSC[wght].ttf`, Noto CJK Sans 2.004, OFL) into `<tools>/fonts\noto-cjk\`; made static Regular (wght 400) and Bold (700) instances with fontTools (`tools/instance_noto_ttf.py`), because Matplotlib would draw the variable font's default instance, Thin. URL, commits, version and SHA-256 of all three files in `BUILD.md` (Fonts). `compute/zh_harness.py` registers the TTFs (`strings_zh.FONTS["sans_ttf"]`, `["sansbold_ttf"]`); LuaLaTeX keeps the OTFs. The embedded font is now `NotoSansSC-Regular`, `FontFile2` starting `00 01 00 00` (TrueType). Figures 10.7 and 10.9 checked by eye in MuPDF (PyMuPDF 1.28) and Poppler (MiKTeX `pdftoppm`), standalone and on the book pages: every Chinese label drawn; Poppler gives no font-type warning |
| B2 | fixed | Full-width colon, no space after it (`strings_zh.LABEL_SEP`, `\opchemzhLabelSep`). Print: `\opchem@titlesep` in `opchem-zh.sty` (例题 10.4：…, 推导 10.1：…, 实际应用：…; `\nobreak` after the colon), and a Chinese plug for the tagging code's `caption/label` socket (图 10.7：…). HTML: `opchem-html-zh.tex` (practice and look-back titles) and `postprocess_zh.label_colons` (numbered box titles from the binding, captions, and the tooltips that repeat them) |
| B3 | improved, not solved | `zh_spaces.lua`: a typed space at a Chinese–Latin/digit/formula boundary stretches 1.6 times its width, so a loose line opens there before it spaces the Chinese characters; `opchem-zh.sty`: `\path` breaks after / . _ at penalty 100 (was 700), `\relpenalty` 300 (was 500; binary operators stay 700 so (2.0 ± 0.2) holds together). Measured with the new `tools/loose_lines_zh.py` (median gap between adjacent Han characters per line): lines above 0.2 em 28 → 21, above 0.1 em 98 → 83 (of about 675 lines); underfull boxes 32 → 21; overfull 0. What is left: lines before a long unbreakable formula in the narrow hanging measure of practice items and solutions (P10.25, P10.30, P10.23 solution), and the authors page's first line, now that （Dr.~rer.~nat.） is tied (B8). Options for OS below |
| B4 | fixed | Print: `\parindent` 2 em and the first paragraph after a heading or key idea indented (`\let\@afterindentfalse\@afterindenttrue`, as indentfirst); a source `\noindent` still wins. HTML: `text-indent: 2em` on the first text block of each body paragraph (chapter, section, subsection, paragraph containers), not in boxes, lists, captions or the opener; the text after a display is not indented |
| B5 | fixed | `postprocess_zh.math_joiners`: U+2060 WORD JOINER between `</math>` (and closing inline tags) and a following 。，、；：？！）》”, and between （《“ and a following formula. New check `tools/html_linestart_zh.mjs` (headless Chrome, 320 and 1000 px): before the fix 14 bad of 366 places on Ch10.S4 and Chx5.Sx1 (the checker's 6 + 3 at 320 px reproduced). A U+2060 word joiner was tried first and does not stop Chrome; the fix wraps the formula and its mark in `<span class="zh-nobr">`, an inline block no wider than the line (`white-space: nowrap` widened two pages to 334 px at 320 px and failed reflow). After: 0 bad of 422 places on all 22 pages; 2 places where formula and mark together are wider than a 320 px line, so the mark goes below (unavoidable without breaking the formula). Not yet a gate step (`gate_zh.ps1` unchanged): `node tools/html_linestart_zh.mjs <url> <pages>` |
| B6 | fixed | `compute/zh_harness.py` (`svg_font_stack`, after each SVG save): 'Noto Sans SC', 'Noto Sans CJK SC', 'Source Han Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif, also after 'Arial' in the mixed labels |
| B7 | fixed | `strings_zh.HTML_UI`: `title="In ` → `title="位于 ` (the space is removed before a Chinese character by `cjk_spaces`, kept before a digit: 位于 10.4 …); `binding_words` keeps 位于 before 推导/例题; `NAMES["Run LaTeX again"]` = 请重新运行 LaTeX (glossary 1b); tooltips now all read 第 10 章 反应速率与基元反应 (`chapter_titles`); `tools/english_left.py` scans `title` attributes too |
| B8 | fixed in the pipeline | Chinese text gets a language with empty patterns (`\babelprovide[…,hyphenrules=+]`; "nohyphenation" was tried first and turned off babel's Chinese line breaking, which skips that language: 115 overfull boxes). `\en{…}` no longer hyphenates either (`\lefthyphenmin=64` inside it; every `\en` is a short gloss or a name). The translator's `\mbox{veraPDF}`, `\mbox{ChatGPT}（\mbox{OpenAI}）` are removed. `Dr.~rer.~nat.` tied and `\pm\nobreak` in `src/ch10_04.tex` lines 69 and 312, as the checker proposed (ties, not `\mbox`). The `\mbox` around the four hand-typed ranges (a～b K) stay: they keep a range together (R33), not a hyphenation workaround. Hyphenated Latin words at line ends: 1 (Ar-rhenius) → 0 |
| B9 | not in this brief | left for the native reader and the pipeline (punctuation compression, single-character last lines, index comma, the alt-text space); the duplicate pilot sentence is E17 |
| B10 | proposal, not applied | below |

## Front matter

- **Font-license line** (check's "for OS" 2): `src/frontmatter_copyright.tex` now says 存储库中的字体有各自的许可证，与字体文件存放在一起；中文字体 Noto Serif SC 和 Noto Sans SC 不在存储库中，采用 SIL 开放字体许可证（OFL），可从 Noto CJK 项目（https://github.com/notofonts/noto-cjk）和 Google Fonts（https://github.com/google/fonts）获取。 Back-translation: "The fonts in the repository have their own licenses, stored beside the font files; the Chinese fonts Noto Serif SC and Noto Sans SC are not in the repository, are under the SIL Open Font License (OFL), and can be obtained from the Noto CJK project (…) and Google Fonts (…)." The Chinese name of the OFL is from memory, not verified: for the native reader.
- **PILOT sentence twice on the HTML start page**: E17.
- **Cover gap**: `cover/make_cover_zh.py` leaves out the empty second title line, so the subtitle follows 物理化学 at the normal distance.
- OS decisions 3 and 4 of 2026-11-24 (preface sentence on title checks dropped; one sentence on where the translation's files live): left as the translator wrote them.

## B10: body leading for Chinese (proposal for OS, not applied)

The body is set 10/12 (baseline pitch 11.96 pt for 9.96 pt Han), captions and small print 9/11; HTML uses 1.7. Han
characters fill the full em, so 10/12 leaves 2 pt between lines; the build checker found the preface (p. iv) and
the solutions (p. 6) legible but dense. Chinese print books usually set body text at about 1.5–1.8 times the type
size (from memory, not verified). Proposal: one test build with Chinese-only leading 10/14 (and 9/12.5 for captions
and boxes), compared with the current pages iv and 6 side by side for OS and the native reader. It lengthens the
text by about 15–20 percent (10.4: about 2 more pages) and is one switch in `opchem-zh.sty` (`\linespread` or the
`\normalsize`/`\small` definitions), no source change. Decision: OS and the native reader.

## B3: what is left, options for OS

The remaining loose lines sit before an unbreakable inline formula or tied group in a narrow measure. Three options,
none applied: (1) set practice items and solutions ragged-right in Chinese only (no stretched lines; uneven right
edge, which Chinese books rarely use); (2) punctuation compression (clreq: half-width 。，、 at line ends and next to
other marks), which gives the line breaker room in every line, a larger pipeline task; (3) the translator moves the
longest formulas (P10.30, C10.10, the P10.23 solution) to display. My recommendation: (3) for the handful of items,
(2) before the full book.

## Build and gate

Final build `.\build_zh.ps1 -Sections 10.4` (12:38–12:43; HTML rebuilt 12:54 after the B5 and key-idea CSS changes),
then `.\gate_zh.ps1 -Sections 10.4` (13:00): **GATE PASSED (zh_10_04)**. Evidence in `build/gate/zh_10_04/`; logs
`build/zh_10_04_fix_build.txt`, `_html.txt`, `_gate.txt`, `_linestart.txt`.

| Check | Result |
| --- | --- |
| veraPDF PDF/UA-2, `/Lang` | PASS, zh-Hans; cover PDF PASS |
| PILOT mark | artifact on p. ii (#E8E8E8) and on the cover (#808080); contrast passes; the sentence once on p. ii and once on the HTML start page |
| Line check (print) | 798 lines, 0 bad |
| axe, reflow | 88 runs, 0 violations; 0 pages wider than 320 px, FAIL 0 |
| Numbers, digit groups, labels | 0 problems; 0 comma groups; 21 labels, 0 differ |
| English fallbacks, English left | 0, 0 (the scan now includes `title` attributes; no `title="In ` left, 143 chapter tooltips all 第 10 章 反应…) |
| Log | 0 overfull, 21 underfull (was 32); 0 hyphenated Latin words at line ends (was 1) |
| HTML line starts after formulas | 0 bad of 422 (was 14 of 366 on two pages) |

**Looked at by eye** (MuPDF 110 dpi, Poppler `pdftoppm` 110 and 200 dpi, browser pane at 375 px):
- Cover: 物理化学, then the subtitle at the normal distance; no gap.
- p. ii: the new font-license sentence, the URLs break at /; the pilot sentence once under the text.
- p. iii: the first line of the Steinbock paragraph is loose, because （Dr. rer. nat.） is now tied and moves whole to line 2 (B8 against B3; R33 wins).
- p. iv: the preface with the 2-em indent after every heading; E14 and E15 read in place; ChatGPT（OpenAI） not hyphenated, one loose line in that paragraph remains.
- pp. 2 and 4: Figures 10.7 and 10.9 with every Chinese label in MuPDF and in Poppler; captions 图 10.7：…; 例题 10.4：…, 推导 10.1：…, 实际应用：…; first lines indented 2 em, text after a display not indented, the key idea not indented; (4.3 ± 0.9) on one line.
- p. 5 (practice): still the loosest page (P10.25, P10.30), see B3. The boundary stretch also makes the spaces around numbers in some lines visibly wide (p. 4, 在图 10.7 的 56 K 温度范围内); the native reader should judge that trade (one constant, `BOUNDARY` in `zh_spaces.lua`).
- HTML Ch10.S4 at 375 px: punctuation after formulas stays on the formula's line; paragraph indents as in print.

## Files changed

`src/ch10_04.tex`, `src/ch10_opener.tex`, `src/frontmatter_preface.tex`, `src/frontmatter_authors.tex`,
`src/frontmatter_copyright.tex`, `src/frontmatter_instructors.tex`; `strings/ch10_04.py`;
`spec/strings_glossary_zh.md` (§3c, E13 only); `strings_zh.py`; `opchem-zh.sty`; `opchem-html-zh.tex`;
`zh_spaces.lua`; `postprocess_zh.py`; `compute/zh_harness.py`; `cover/make_cover_zh.py`; `tools/make_wrappers.py`;
`tools/english_left.py`; `BUILD.md`. New: `tools/instance_noto_ttf.py`, `tools/loose_lines_zh.py`,
`tools/html_linestart_zh.mjs`, this file. Fonts folder: `NotoSansSC[wght].ttf`, `NotoSansSC-Regular.ttf`,
`NotoSansSC-Bold.ttf`, `OFL_google-fonts_NotoSansSC.txt`. Line endings: the four edited source files that had CRLF
(`ch10_04.tex`, `ch10_opener.tex` and possibly the two front-matter files) are now LF; LaTeX does not care.

## Open, for OS or the native reader

1. B10 leading (above) and the B3 options (above).
2. The Chinese name of the OFL in the new small-print sentence (SIL 开放字体许可证, from memory).
3. The check's "for OS" items 1, 3, 4 and 5 are unchanged by these fixes (title-check sentence left out; 两温度形式;
   per-molecule reading of E10, now explicit in Chinese; the "slope is an energy" departure).
4. The HTML line-start check could become gate step 1d (`tools/html_linestart_zh.mjs`); not wired in, because the
   gate is shared practice with the other pipelines.
