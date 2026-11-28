# Chinese pilot: build and accessibility check by eye (ZH-B, 2026-11-26)

Checker: ZH-B, build and accessibility checker (Claude Opus 5.5, `claude-opus-5-5`). Role model:
`translations/es/agents/checker_build_es.md`. Rules: `translations/zh/spec/style_zh.md` 0.2, `spec/figures_and_accessibility.md`.
I flag only; I edited nothing and did not rebuild.

**What was checked.** The build that passed the gate (`build/zh_10_04_w_gate.txt`, GATE PASSED, 12:05): `zh_10_04.pdf`
(12:01, 18 pages), `build/html_zh_10_04/` (12:04, 22 pages) and `cover/cover_zh.pdf` (11:51). I copied them to my
scratchpad at 12:06, because ZH-T2 had taken `build.lock` for a front-matter build (`zh_fm`). I rendered every PDF page
at 150 dpi with MuPDF (PyMuPDF 1.28.2). I rendered pages 2 and 4 and both plotted figures with Poppler as well
(MiKTeX `pdftoppm`, 150 and 300 dpi). The HTML was served locally and viewed in the app's browser pane at 320, 375 and
1000 px. The page images are in `checks/build_check_pages/`.

## What is fine

- **Line breaking in print:** no line starts with 。，、；：？！）》” and none ends with （《“ (gate: 792 lines, 0 bad;
  confirmed on every page). The log has 0 overfull boxes and 0 undefined references.
- **Han–Latin spacing (R32):** a script over `src/*.tex` found no Han next to a Latin letter, a digit or `$` without
  a space. In the HTML, no space sits next to full-width punctuation.
- **PILOT mark, small-print page (p. ii):**
  - Legible, light (#E8E8E8) and behind the text.
  - Every text run of the mark is in `/Artifact` (gate `artifact.txt`).
  - The text over it stays at or above 6.07:1 (slateB), with body text at 11.66:1 (`contrast.txt`).
  - The pilot sentence prints under the text as real text (R54.2).
- **PILOT mark, cover:**
  - #808080 at 25% opacity (effective #DFDFDF on white), over the art and behind no text.
  - It reads as "PILOT"; the "P" over white paper is faint but readable.
  - In the book PDF the whole cover page is an artifact. The English and Spanish books do the same (no MCID on page 1).
- **PDF structure:**
  - Catalog `/Lang (zh-Hans)`.
  - The 10 `\en{}` spans of the sources each give one `Span` with `/Lang en-US` in the structure tree.
  - All 4 `Figure` elements carry a Chinese `/Alt`: the alt sentence followed by the long description.
  - MathML is intact: 857 `Formula` elements, each with a `math` child (`mi`, `mo`, `mn`, `mfrac` ...; mathml-SE).
  - Page labels 封面 and 封面背面 are valid UTF-16 strings.
- **HTML:**
  - Language: `<html lang="zh-Hans">` on all 22 pages.
  - Alt texts: Chinese and within 150 code points.
  - Data tables: their heads, `aria-label` ("图中数据，文件 …") and summaries (详细描述, 详细描述和数据) are Chinese.
  - The only Latin words outside `lang="en"` are names, products and units (molecule, R19).
  - Han upright (R55): in `Ch10.S4.html`, 401 Han text nodes, none with a computed italic style; 8 `.zh-up` runs.
  - PILOT mark: `div.pilot-mark aria-hidden="true"` with `svg focusable="false"`, and the pilot sentence in a `<p>`.
  - Reflow: `scrollWidth` is 320 at 320 px.
- **Run-in labels:** the print opener (为何重要, 本章各节, 预备知识), 要点, 数学 and the steps (思路, 解, 练一练) carry
  no colon, as the English print has none (`book/book_print.pdf` p. 199: "Why it matters Half of a dose…"). The HTML
  opener has 为何重要： where the English HTML has a period. Both follow R35.
- **Type sizes:**
  - Body Han in Noto Serif SC at 9.96 pt, captions 8.97 pt, small print 8.97 pt.
  - Figure labels in Noto Sans SC at 8.41 pt (within the 8–9 pt of spec §3).
  - At 150 dpi Han at all these sizes is legible, and the Termes/Noto Serif and Heros/Noto Sans pairs look matched in
    size.

## Flags

### B1. Chinese figure labels are embedded as an invalid font; MuPDF-based readers show garbage

- **Where:** `zh_10_04.pdf` pp. 2 and 4, Figures 10.7 and 10.9 (the Matplotlib figures, `build/figures/ch10_04_plot.pdf`
  and `ch10_04_curved.pdf`).
- **Severity:** High.
- **What:**
  - Noto Sans SC is a CFF-flavored OpenType font: the file starts with `OTTO`. Matplotlib (`pdf.fonttype = 42`) embeds
    it as `/CIDFontType2` with `/FontFile2`, which is the TrueType slot. Font object 5242 → descriptor 5253 → stream
    5262 starts with `b'OTTO'`. Poppler warns "Mismatch between font type and embedded font file".
  - Poppler draws the labels anyway (`p002_poppler_fig10_7_ok.png`).
  - MuPDF does not (`p002_mupdf_fig10_7_broken.png`, `p004_mupdf_fig10_9_broken.png`). Every Chinese label vanishes
    or turns into stray glyphs: the axes read "T", the y label reads "k ) 3 )0 −1 / −1 (", and "最小二乘拟合直线"
    becomes "1".
  - MuPDF is the engine of SumatraPDF and of many Android and e-reader apps.
  - veraPDF does not catch this. The TikZ figure (10.8) is fine, because LuaLaTeX embeds the font correctly as
    CIDFontType0.
- **Proposed fix:** use a TrueType-outline build of Noto Sans SC for the Matplotlib labels. The static
  `NotoSansSC-Regular.ttf` of the Google Fonts release is OFL; OS has already approved Chinese font downloads. Record
  it in BUILD.md. Then re-render the figures in MuPDF and Poppler.
  - Alternative: convert the figure PDFs through LuaLaTeX, as is already done for TikZ.
- **Owner:** `compute/zh_harness.py` (pipeline), fonts folder.

### B2. ASCII colon after box labels and figure numbers (R35, R28)

- **Where:**
  - PDF: 例题 10.4: (p. 2), 推导 10.1: (p. 3), 实际应用: (p. 4).
  - Captions 图 10.7:, 图 10.8: and 图 10.9:.
  - The same strings in HTML (`Ch10.S4.html`, including `title="例题 10.4: …"` and `title="推导 10.1: …"`).
- **Severity:** Medium.
- **What:** R35 wants label, number, full-width colon and title with no space: 例题 10.4：由两个温度求活化能. The colon
  comes from the English separator, not from `strings_zh.py`. In captions the ASCII colon breaks R28 (full-width
  punctuation in Chinese text).
- **Proposed fix:** set a separator string in `strings_zh.py` (for example `LABEL_SEP = "："`) and use it in the print
  overlay for the box titles and `\fnum@figure`/caption. In HTML, replace `: ` after these labels in `postprocess_zh.py`.
  For captions, OS or the native reader chooses ： or the Chinese style 图 10.7 (space, no colon).
- **Owner:** `opchem-zh.sty`, `postprocess_zh.py`, `strings_zh.py`.

### B3. Loose lines: wide gaps between every Han character in narrow measures

- **Where:**
  - p. v (`p_v_loose_lines.png`): "这 一 部 分 介 绍…", "按 PDF/UA-2 进 行 检 查".
  - p. 2, left column: "阿 伦 尼 乌 斯 图 是 本 书 中…"; Example 10.4: "由 较 冷 的 点…".
  - p. 4 P10.24; p. 5 P10.25 and P10.30; p. 6 P10.23 and C10.11.
- **Severity:** Medium (the most visible typographic fault of the pilot).
- **What:**
  - In 15 of 672 lines with Han text, the median gap between Han characters exceeds 0.2 em; 57 lines exceed 0.1 em
    (`loose_lines_0.2em.txt`). The log has 32 underfull boxes.
  - The cause is an unbreakable item in a short line, where justification spreads the stretch over every Han pair.
    The items are long inline formulas (`ln[k/(cm³ molecule⁻¹ s⁻¹)] = −31.905`, `Ea = R × 1721 K = 14.3 kJ mol⁻¹`),
    monospaced paths (`book/build_print.ps1`), the hanging indent of the practice and solution items, and the narrow
    two-column measure.
  - English has some loose lines in the same places, but its stretch sits only at word spaces.
- **Proposed fix (pipeline, for OS):** give the Han–Latin/math boundary glue more stretch than the inter-Han glue, so
  that a loose line opens at the boundaries first. Allow breaks after `/`, `_` and `.` in `\texttt` paths. Lower
  `\relpenalty`/`\binoppenalty` inside the practice and solution lists. Show OS a before/after of pp. v and 5.
  Where a line stays loose, the translator may move a long formula to display.
- **Owner:** `opchem-zh.sty`; the sources for single cases.

### B4. Paragraph indent is 1 em in print and 0 in HTML; R57 wants 2 em

- **Where:**
  - Print: every continued paragraph is indented 1 em (p. iv: 每章以… at x = 56.76 pt against 46.80 pt, i.e. 9.96 pt),
    and the first paragraph after a heading is not indented.
  - HTML: `text-indent: 0px` on all 52 `p.ltx_p` of `Ch10.S4.html`.
- **Severity:** Medium.
- **What:** R57 asks for a first-line indent of two Han characters (2 em) in every paragraph, including the first
  after a heading, and `text-indent: 2em` in HTML. It is not implemented.
- **Proposed fix:** set `\parindent=2em` for Chinese paragraphs and indent after headings in the print overlay. In HTML,
  add `.ltx_para > .ltx_p { text-indent: 2em }` for `lang="zh-Hans"` body text, excluding boxes, captions, lists and
  the opener.
- **Owner:** `opchem-zh.sty`, `postprocess_zh.py` (CSS).

### B5. HTML: a full-width comma or full stop can start a line after a formula (R33)

- **Where:**
  - `Ch10.S4.html`: 6 of 99 places at 320 px, 1 at 1000 px.
  - `Chx5.Sx1.html`: 3 of 81 at 320 px.
  - Screenshot `html_320_Ch10S4_misconception_linestart.jpg`: "。在 288 K 与 298 K 之间" starts a line in the
    misconception box.
- **Severity:** Medium.
- **What:**
  - The browser treats `<math>` as an atomic inline and allows a break between `</math>` and the punctuation that
    follows. There are 241 such places in the HTML.
  - The gate's line check covers print only.
- **Proposed fix:** in `postprocess_zh.py`, insert U+2060 WORD JOINER between `</math>` and a following closing mark
  (。，、；：？！）》”). Alternatively, wrap the formula and the mark in `<span class="nobr">` with `white-space: nowrap`.
  Then add the measurement above (a Range check of the mark's line against the formula's) to the gate at 320 and
  1000 px.
- **Owner:** `postprocess_zh.py`, `gate_zh.ps1`.

### B6. HTML figure SVGs name only "Noto Sans SC", with no fallback

- **Where:** `build/figures/ch10_04_plot.svg` and `ch10_04_curved.svg`: 38 `<text>` elements with
  `font-family: 'Noto Sans SC'` alone.
- **Severity:** Medium.
- **What:**
  - On a system without Noto Sans SC (most Windows and macOS machines), the browser falls back to its default
    serif.
  - On this machine "温度 T/K" and "ln[k/(cm³ molecule⁻¹ s⁻¹)]" show Latin in a serif face, beside the Arial tick labels
    (`html_320_fig10_7_svg_serif_fallback.png`).
  - BUILD.md promises the system CJK stack for HTML.
- **Proposed fix:** write `font-family: 'Noto Sans SC', 'Source Han Sans SC', 'PingFang SC', 'Microsoft YaHei',
  sans-serif` for those texts. Do it in the harness's SVG output, or by a replace in the post-processor.
- **Owner:** `compute/zh_harness.py` (or `postprocess_zh.py`).

### B7. HTML: 350 English tooltips "In …" and one English string left

- **Where:**
  - `title="In 物理化学：10.4 节（试译版）"` and the like: 350 in 22 pages.
  - `strings_zh.py` line 80: `"Run LaTeX again": "Run LaTeX again"`.
  - Also an inconsistency in the tooltips: some read 第 10 章 反应速率与基元反应 and others 第 10 章反应速率与基元反应.
- **Severity:** Low (a tooltip, not read by default).
- **What:** glossary 1e has 位于 … and 请重新运行 LaTeX; the gate does not count either.
- **Proposed fix:** add `('title="In ', 'title="位于')` to `HTML_UI` and copy 请重新运行 LaTeX into `NAMES`. Add both to
  `english_left.py`'s attribute scan.
- **Owner:** `strings_zh.py`, `tools/english_left.py`.

### B8. English gloss and abbreviation split across lines (R33)

- **Where:**
  - p. 1: （Ar-/rhenius plot）, where `\en{}` hyphenates the name.
  - p. iii: （Dr. rer./nat.）.
  - p. 1: A = (2.0 ±/0.2) × 10⁻¹² … The source has `\pm` without `\nobreak` inside the parenthesis, unlike the
    `E_a/R` line above it; the English has the same.
- **Severity:** Low.
- **What:** R33 says names and abbreviations are never split and a number stays together.
- **Proposed fix:**
  - Short glosses: `\en{}` with `\hyphenpenalty=10000` in the overlay (or for glosses of up to three words).
  - Abbreviation: `Dr.~rer.~nat.` in `src/frontmatter_authors.tex`.
  - Number: `\pm\nobreak` in `src/ch10_04.tex` line 69.
- **Owner:** `opchem-zh.sty`; translator files.

### B9. Small typographic items for the native reader

- **Where and what:**
  - No compression of adjacent full-width marks: “Steinbock，《物理化学…》，第 2.1.1 版（2026 年 11 月），与” (p. ii)
    shows a full em of white at ，《 and ），.
  - Last lines of a single Han character plus a mark: 是。, 天。 and 读。 on p. iv.
  - Index entries with an ASCII comma: 阿伦尼乌斯公式, 1 (p. 8).
  - The solutions end with one line alone on p. 7.
  - The print `/Alt` of the author photo has a stray space: “海报前， 面带微笑”. A source line break after ， survives in
    `\figphoto`; the HTML alt is clean.
  - The HTML start page carries the pilot sentence twice: once as `p.pilot-note` under the title, and once from the
    small-print page.
- **Severity:** Low.
- **Proposed fix:**
  - Punctuation compression (clreq) and the single-character last line: ask the native reader; the compression needs
    pipeline work.
  - Index separator: a full-width comma or a space in the index style.
  - Alt text: let `zh_spaces` also drop a space after full-width punctuation in alt text.
  - HTML start page: drop the duplicate `p.pilot-note`, or the small-print copy in HTML.
- **Owner:** `opchem-zh.sty` and the index style; `postprocess_zh.py`; native reader.

### B10. Leading for Chinese at print size (R57a, proposal for OS)

- **Where:**
  - Body 10/12 (measured baseline pitch 11.96 pt for 9.96 pt Han), so 2 pt between lines of full-em Han.
  - Captions and small print 9/11 (10.96 pt).
  - HTML uses 1.7.
- **Severity:** Low (legible; a decision, not an error).
- **What:**
  - The text is legible at 100%, but dense, above all in the two-column preface (p. iv) and the solutions (p. 6).
  - Chinese print books usually set body text at about 1.5–1.8 times the size (from memory, not verified); 10/12 is
    the English Latin setting.
- **Proposed fix:** a test build at 10/14 or 10/15 for Chinese only. Compare pp. iv and 6 side by side for OS and the
  native reader; it lengthens the text by about 15–25 percent.
- **Owner:** `opchem-zh.sty`; decision OS and native reader.

## Verdict

The structure passes:
- `/Lang zh-Hans` with `en-US` spans.
- Alt text on every figure.
- MathML intact.
- Both PILOT marks are artifacts, and the text over the small-print mark stays at or above 6.07:1.
- No Han starts or ends a line wrongly in print.

**Not ready to show native readers until B1 is fixed.** In any MuPDF-based reader the two plotted figures lose every
Chinese label.

B2–B6 are the next round. B2 (colons), B4 (indent) and B5 (HTML line starts) break written rules. B3 (loose lines) and
B6 (SVG font fallback) are what a reader notices first.

B7–B10 can wait for the native reader, apart from the two string entries of B7, which are one line each.
