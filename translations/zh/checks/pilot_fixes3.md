# Chinese pilot: third fix pass (ZH-F3, 2026-11-26)

Fixer: ZH-F3 (Claude Opus 5.5, `claude-opus-5-5`), role model `translations/es/agents/fixer_es.md`. Scope: exactly the
five items OS approved on 2026-11-26 (unit dot, line stretch, `src/ch10_04.tex:320`, native-reader questions, rebuild
and gate). Nothing outside `translations/zh/` was written; nothing was committed. `build.lock` was held from 14:33 to
the end of the last gate run (about 15:20) and then deleted.

## 1. Unit products: the half-high dot (OS decided Part A item 2)

`strings_zh.NUMBERS["unit_product"] = "dot"`. **R18 did not hold as written**: the switch reached only siunitx, so the
54 units typed by hand in `\mathrm{cm^3\,molecule^{-1}\,s^{-1}}` would still have printed with the thin space. The one
switch now reaches every place a unit prints:

| Where | How (all in `translations/zh/`) |
| --- | --- |
| siunitx (print and HTML) | `strings_zh.sisetup()`: `inter-unit-product={\ensuremath{{\cdot}}}` |
| units typed by hand in math | `strings_zh.tex_unit_products()`: a `\mathrm{...}` made only of unit symbols and `\,` gets `{\cdot}` in place of `\,`. `tools/make_wrappers.py` writes the result to `build/gen/src/<name>.tex` and the build inputs that copy; `src/` is never changed, translators keep typing `\,` |
| figure labels and figure-data tables | `compute/run_zh.py` passes every translated figure text and CSV cell through `strings_zh.text_unit_products()`: cm³·molecule⁻¹·s⁻¹; in Matplotlib math text with Chinese the dot is `$\mathrm{·}$` (Noto Sans SC's own · is a full-width mark and printed as a wide ・ on the axis of Figures 10.7 and 10.9 in the first try) |
| HTML MathML | `postprocess_zh.py` calls `strings_zh.html_unit_dots()`: a ⋅ before a unit symbol (siunitx's `class="ltx_unit"`, or a known unit name) gets `lspace="0em" rspace="0em"` (182 of 182 dots in the pilot) |

The dot is **set close** (kJ·mol⁻¹, no space either side), not with siunitx's binary spacing `{}\cdot{}`. Reason: with
binary spacing, LaTeXML writes 0.222 em on each side, and the inline formula A = (2.0 ± 0.2) × 10⁻¹² cm³·molecule⁻¹·s⁻¹
(Section 10.4, the published fit) became 331 px wide: the gate failed axe/reflow (page wider than 320 px). Close
setting is also how Chinese books print the dot (from memory, not verified). That formula is also split before its
equals sign, `$A$ ${}=(…)\ \mathrm{…}$` (`src/ch10_04.tex` line 69), the idiom the same paragraph already uses two
lines earlier; number and unit stay together (R33).

**Check** (text layer of `zh_10_04.pdf`, every page; a script counted unit pairs joined by a dot and by a space):
dot forms 17 (constants page, siunitx), 8, 13, 19, 13, 14 and 47 (pp. vii, 1–6); **space forms 0** on every page.
By eye, MuPDF and Poppler: p. 4 (the three-parameter k = 1.85 × 10⁻²⁰ cm³·molecule⁻¹·s⁻¹ × (T/K)^2.82 exp(−987 K/T)
display; the (4.3 ± 0.9) × 10⁻¹² cm³·molecule⁻¹·s⁻¹ line; the figure 10.9 axis), p. 6 (solutions, 47 units, hand and
siunitx side by side: 8.3145 J·K⁻¹·mol⁻¹, 14.3 kJ·mol⁻¹, cm³·molecule⁻¹·s⁻¹ look alike), p. vii (constants).

Rule files updated: `spec/style_zh.md` R18 (decided, how the switch works, the close dot), R17 and R19 examples,
the "decisions taken here" table and the 0.2 change note; `checks/questions_zh.md` A2 (decided by OS, 2026-11-26),
Part B item 15 and the summary line; `spec/strings_glossary_zh.md` row `unit_product`; `BUILD.md` markup rule 5.

## 2. Line stretch (rest of ZH-06 and B3)

`zh_spaces.lua`: the space between Chinese and Latin, a digit or a formula had 1.6 times its width as stretch (0.4 em
in Termes, four times the 0.1 em of a pair of Chinese characters), so a loose line opened at the numbers, the gaps OS
saw. Now it has 0.4 times its width (0.1 em), never more, the same as one pair of characters; babel's intraspace
(0 .1 0) is unchanged, and with about 30 pairs and 3 boundaries in a line the Chinese glue takes about nine tenths of
the justification. No font, size or leading change.

Measured with `tools/loose_lines_zh.py` (same method as before for the first number; the tool now also prints a
second line, the width of every Chinese–Latin boundary space):

| Build | Han–Han median > 0.2 em (lines) | > 0.1 em | boundary spaces > 0.4 em | > 0.5 em | underfull | pages |
| --- | --- | --- | --- | --- | --- | --- |
| before (BOUNDARY 1.6) | **16** | 78 | 393 of 1058 | 246 | 16 | 17 |
| trial 0.2 | 27 | 84 | 51 | 18 | 31 | 17 |
| trial 0.4, binary dot | 21 | 81 | 124 | 41 | 22 | 17 |
| trial 0.6 with intraspace 0 .15 0 | 40 | 111 | 187 | 76 | 15 | 17 |
| **final (0.4, close dot)** | **32** | 99 | **166 of 1072** | **52** | 31 | 17 |

Read the two counts together: the Han–Han count is the old "loose line" measure, and by design it now rises, because
the justification that used to open the gaps around numbers is now spread over the characters (even spacing of about
0.2 em, the usual Chinese way of justifying). The wide boundary gaps fell from 246 to 52 above 0.5 em. The worst lines
are the same places as before: lines before a long unbreakable formula in the narrow hanging measure of practice
items and solutions (P10.23 solution 0.46 em, P10.26 0.35 em) and the authors page's first line (0.31 em). 0.2 makes
the boundaries tighter still but letter-spaces lines with few characters (P10.23 solution 0.56 em); scaling both
stretches up (trial 0.6/0.15) let TeX accept looser lines. The close dot changed the line breaks of a few paragraphs
(32 against 21 for the same stretch), not the method. One constant, `BOUNDARY` in `zh_spaces.lua`.

By eye (p. 4, before and after, 200 dpi): the 弯曲的阿伦尼乌斯图 paragraph no longer has wide gaps around 56 K, 200 K
and 1234 K; its lines before the long Arrhenius expression are evenly spaced between the characters instead.

## 3. `src/ch10_04.tex:320` and the caption near line 334

Line 320: 它是由 \SI{Tlo}{\kelvin} 到 \SI{Thi}{\kelvin} 之间的测量值拟合得到的。 → 它由
`\SIrange{\val{s104-c-3p-Tlo}}{\val{s104-c-3p-Thi}}{\kelvin}` 的测量值拟合得到。 The caption of Figure 10.9 (lines
333–334) had the same shape (该表达式由 a K 到 b K 之间的测量值拟合得到) and now reads 该表达式由
`\SIrange{…}{…}{\kelvin}` 的测量值拟合得到. `\val` keys unchanged; siunitx prints 195～420 K (range-phrase ～, unit
once, R22), the same as the typed ranges 200～300 K and 195～308 K next to it, in print and in HTML (LaTeXML's
`\SIrange` follows the same settings). The long description of the figure (strings, 由 195 到 420 开尔文之间) is
spoken text and was not touched.

## 4. Native-reader questions

`checks/questions_zh.md` Part B items 29–35 (not applied): 温度依赖关系 or 温度依赖性; 不加权 or 未加权; the T → ∞
sentence (指数 … 指数函数); 两者合起来可使…; 章审读者 or 全章审读者; the long preface sentences (目标 paragraph, the
workflow paragraph); the register mix 智能体 / 撰写者 / 检查者 / 编辑. Perplexity's two false claims have no entry,
with the reason: the PDF's text layer holds no raw LaTeX (checked again on the final PDF: no $, no \text, no \cmd{ on
any page), and "(P10.28)" is the English book's own reference.

## 5. Build and gate

Final `.\build_zh.ps1 -Sections 10.4` then `.\gate_zh.ps1 -Sections 10.4`: **GATE PASSED (zh_10_04)**. Logs:
`build/zh_10_04_f3_build.txt`, `_gate.txt`, `_mathml.txt`, `_loose.txt`; evidence in `build/gate/zh_10_04/`.

| Check | Result |
| --- | --- |
| veraPDF PDF/UA-2, `/Lang` | PASS, zh-Hans; cover PDF PASS |
| PILOT mark, contrast | artifact on p. ii and the cover; passes |
| Line check | 794 lines, 0 bad |
| axe, reflow at 320 px | 88 runs, 0 violations; 0 pages wider than 320 px (failed once with the binary dot, see 1) |
| Numbers, digit groups, labels | 0 problems; 0 comma groups; 21 labels, 0 differ |
| English fallbacks, English left | 0, 0 |
| MathML decimals (`tools/mathml_decimals_zh.py`) | 0 split, 224 whole |
| Log | 0 overfull, 31 underfull (16 before: less boundary stretch); 17 pages, as before |

**Cover**: unchanged (page 1 renders pixel-identical to the build before this pass).

## Files changed

`strings_zh.py` (switch, `UNIT_DOT`, `tex_unit_products`, `text_unit_products`, `html_unit_dots`),
`tools/make_wrappers.py`, `compute/run_zh.py`, `postprocess_zh.py`, `zh_spaces.lua`, `tools/loose_lines_zh.py`
(boundary line), `src/ch10_04.tex` (lines 69, 320, 333–334), `spec/style_zh.md`, `spec/strings_glossary_zh.md`,
`checks/questions_zh.md`, `BUILD.md`, this file.

## Open

1. The close dot (rather than siunitx's spaced dot) is my choice to keep the HTML within 320 px and from memory of
   Chinese practice; the native reader can say whether kJ·mol⁻¹ reads right (Part B item 15).
2. The loose lines left are the B3 cases (punctuation compression, ragged-right practice items, or rewording by the
   native reader; `pilot_fixes.md`, B3 options).
