# Chinese pilot: build pipeline report (ZH-P, 2026-11-26)

ZH-P is the build-pipeline agent (Opus 5.5). It built `translations/zh/`, a copy of the Spanish pipeline adapted to
simplified Chinese. The pilot holds the cover, the whole front matter, the Chapter 10 opener and Section 10.4.
How to build and gate: `translations/zh/BUILD.md`. Nothing was committed. Nothing in `book/`, `translations/es/`,
`translations/de/`, `spec/`, `registry/` or the ledger was edited.

## 1. Smoke test (step 2): passed; it does not block the pilot

`smoke/smoke_zh.tex` is a minimal document. It uses the book's `\DocumentMetadata` (PDF 2.0, UA-2, tagging,
`math/setup=mathml-SE`), the book's fonts and babel `\babelprovide[import=zh-Hans,main]{chinese}`. Its Chinese
paragraph mixes Latin letters, inline and display math, bold, sans and emphasized Chinese, `\en{Arrhenius plot}`,
quotation marks, —— and ……. The paragraph is set at the column width and in five narrower minipages (0.47 to
0.83 of the column).

- **veraPDF PDF/UA-2: PASS.** Catalog `/Lang` = `zh-Hans`. Six `Span` elements carry `/Lang en-US` (one `\en` per
  copy of the paragraph). The MathML tagging is kept: 61 `Formula`/`math` elements with MathML children (`mi`, `mo`,
  `mfrac`, ...) in the structure tree (`smoke/check_smoke.py`).
- **Line breaking:** `zh_lines.lua` checked every typed line of Chinese paragraphs after line breaking. The result
  was 134 lines, 0 starting with 。，、；：？！）》”’… and 0 ending with （《“‘. In the pilot build the count was
  44 lines, 0 bad. babel's own CJK breaking (`linebreaking = c` in `babel-zh-Hans.ini`, babel 26.15) does this;
  ctex and luatexja were not needed and are not installed.
- **Text extraction:** PyMuPDF extracts the Chinese text correctly, with 0 replacement or private-use characters.
  LuaTeX warns "charset data possibly broken (too many glyphs)" for each Noto CFF font. That warning has no visible
  effect: rendering, extraction and veraPDF are all fine.
- **LaTeXML:** `smoke/smoke_zh_html.tex` ran with "Conversion complete: No obvious problems". `\en` became
  `<span lang="en">` without splitting the paragraph, and the formulas became MathML.
- **/Lang choice: `zh-Hans`.** It is the script subtag: simplified characters, whatever the region. That is the
  BCP 47 / W3C usage for text in simplified Chinese (from memory, not verified). `zh-CN` names the mainland region
  rather than the script. Both are valid tags. `zh-Hans` is also the ini's own `tag.bcp47` and matches ZH-N's
  test. Whether a given screen reader picks its Mandarin voice equally well for both is not tested; that is a
  question for the native reader with NVDA or JAWS. Switching is one line: `strings_zh.LANG_PDF` and `LANG_HTML`.

## 2. What works

- **Fonts:** Noto Serif SC 2.003 and Noto Sans SC 2.004, Regular and Bold only, are in
  `<tools>/fonts\noto-cjk\` with the OFL text. URLs and SHA-256 are in BUILD.md. They are used as
  luaotfload **fallbacks** of TeX Gyre Termes and Heros, so Latin letters, digits and math are unchanged from
  English.
- **Shared marks:** this covers ZH-N's point (2). The marks “ ” ‘ ’ — … · come from Noto in Chinese text and from
  Termes inside `\en{}`. `zh_punct.lua` decides by babel's locale attribute; the `\language` number cannot be used,
  because Chinese and English text both carry 0. In the pilot 15 marks were switched (54 in the smoke test).
- **Italic:** this covers ZH-N's point (3). Chinese in `\textit`/`\emph` (the misconception box) prints in Noto Sans
  SC. In HTML, `em` and `.ltx_font_italic` fall back to the sans CJK stack. No Kai face was downloaded.
- **Spaces:** a source line break or space between two Chinese characters is removed, in print by `zh_spaces.lua`
  (babel's hyphenate stage, before babel inserts its break glue) and in HTML by `postprocess_zh.py`. The ini's own
  space-removing transform is not active with `\babelprovide[import]`; the smoke test showed the stray space before
  the fix.
- **Numbers:** this covers ZH-N's point (4), set as switches in `strings_zh.NUMBERS`:
  - decimal point;
  - thin-space groups from 5 digits (switchable to 4), decimals ungrouped (switchable);
  - unit products with a half-high dot, kJ·mol⁻¹ (switchable to a space). This works in print and HTML: the MathML
    reads "kJ ⋅ mol⁻¹";
  - siunitx ranges with ～ and the unit on both ends.

  They act on siunitx and on `\val` (`tools/zh_values.py`). There is no decimal-comma build.
- **Strings:** `strings_zh.py` holds every word the build writes. Box and feature names, the cover, the title and
  the pilot sentence are `None` (TODO) for the decider. While an entry is TODO, the English word prints inside
  `\en{}` and is listed as a fallback.
- **Proposed Chinese interface words:** I proposed common interface words (图, 表, 目录, 索引, 第N章, 第N.N节, HTML
  navigation). They are from memory, not verified, and the decider should confirm them.
- **Figures:** the runner works with Chinese. I tested it with dummy Chinese strings from a scratch module; the
  repository's `strings/ch10_04.py` is an all-TODO skeleton.
  - Matplotlib: a label with `$...$` takes Noto Sans SC as a whole, because mathtext has no per-glyph fallback.
    Other labels use [Arial, Noto Sans SC].
  - TikZ (`ch10_04_profile`): the Noto Sans SC fallback is added to the source, and the SVG is drawn from the
    LuaLaTeX PDF with PyMuPDF (text as outlines). XeLaTeX cannot fall back without xeCJK, which is not installed.
- **PILOT mark:**
  - Print, small-print page: "PILOT" at #E8E8E8 in the page background. On #E8E8E8 the contrast is 11.66:1 for
    body text, 7.52:1 for garnet links and 6.07:1 for slateB (`tools/contrast_zh.py`). `tools/artifact_zh.py`
    reads the content stream and confirms that every text run of the mark sits inside `/Artifact` (page ii).
  - The pilot sentence prints under the small-print text as real text. It is the English placeholder in `\en{}`
    until the decider writes it.
  - Cover: "PILOT" over the art, below all title lines, so it is behind no text; it is also an artifact. The cover
    PDF passes PDF/UA-2.
  - HTML start page: an inline SVG `aria-hidden="true"` behind the text, plus the sentence as a paragraph.
- **The English post-processor:** `tools/run_postprocess_html.py` runs `book/postprocess_html.py` with Chinese
  entries added to its tables in memory; the file on disk is not changed. The page language is set to `zh-Hans`
  first, so its language-keyed words now apply (目录：…). See defect 1.

## 3. Gate results

Build: `.\build_zh.ps1 -Sections 10.4 -Smoke -Job zh_10_04_smoke`. It used English sources as fallbacks plus the
smoke paragraph after the opener. Print took 2.8 min and HTML 3.0 min; there were 19 PDF pages and 22 HTML pages.
Then `.\gate_zh.ps1 -Sections 10.4 -Job zh_10_04_smoke`. The evidence is in `build\gate\zh_10_04_smoke\`.

| Check | Result |
| --- | --- |
| veraPDF PDF/UA-2, /Lang | PASS, `zh-Hans` |
| PILOT mark artifact (book p. ii; cover), cover PDF/UA-2, contrast | PASS; PASS; all colors ≥ 6.07:1 |
| Line check | 44 lines, 0 bad |
| axe-core, 320 and 1000 px, details closed and open | 88 runs, 0 violations, 0 pages wider than 320 px |
| Reflow 320 px | 22 pages, FAIL 0, OVERHANG 0 (5 tables scroll in focusable regions, as in English) |
| Numbers; digit groups | 0 Chinese files yet (nothing to compare); 0 comma groups on 20 pages |
| Numbering | 21 labels, 0 differ from the English book |
| English fallbacks | **54** (10 sources, 3 figures, 1 figure-text set, 1 constants page, 39 TODO strings): FAIL, as expected |
| English left | **FAIL**, as expected: 869 hits, all English fallback text |

The gate's only failures are the expected ones: the English sources and the TODO strings. It passes once the
translations, the figure strings and the decider's strings are in.

## 4. Defects found

1. **Shared defect in the German and Spanish HTML (not mine to fix; proposed diff below).**
   - `book/postprocess_html.py` picks TOCWORD and SUBWORD by `<html lang>`. The translation passes set the page
     language only *after* it has run, so the Spanish and German pages get the English words.
   - Evidence: `translations/es/build/html/index.html` has `aria-label="Contents: Fisicoquímica: Un libro de texto vivo y
     adaptable"`.
   - Table headers in Ch16.S1 read "m sub l" in both `es/build/html` and `de/build/html`; they should read
     "subíndice" and "Index".
   - Fix: run each language pass's lang step before `postprocess_html.py`, as `build_zh.ps1` now does.
2. **Proposed diff for `book/postprocess_html.py`** (Chinese words; the runner then adds nothing):
   ```diff
   -TOCWORD = {"en": "Contents", "de": "Inhalt", "es": "Contenido"}
   +TOCWORD = {"en": "Contents", "de": "Inhalt", "es": "Contenido", "zh": "目录"}
   -SUBWORD = {"en": "sub", "de": "Index", "es": "subíndice"}
   +SUBWORD = {"en": "sub", "de": "Index", "es": "subíndice", "zh": "下标"}
   ```
   - The page language is read as `[a-z]+`, so `zh-Hans` gives `zh`.
   - 下标 ("subscript") and 目录 are ZH-P proposals, from memory, not verified.
   - Note: with `lang="zh-Hans"` already set, `common()` leaves it alone (it only rewrites `lang="en"`). That is
     correct.
3. In LaTeXML the dot unit product writes an odd alttext, `\text{${}\cdot{}$}`. The MathML itself is right
   (`kJ ⋅ mol⁻¹`), and axe and reflow pass. This is cosmetic.
4. The PILOT mark on page ii sits right of center (lower right of the text block); it uses `rotatebox` with
   `origin=c`. It is legible and behind the text, but if OS wants it exactly centered the `\put` offset needs one
   more trial.

## 5. What the translators must know about the markup

The full list is in BUILD.md, "Markup rules for Chinese sources".

- They may break source lines anywhere in Chinese text.
- Type full-width Chinese punctuation as Unicode, with —— and …… as two characters each. Never use the TeX
  ligatures `` ` `` or `--`.
- Put English in `\en{}`.
- Avoid `\emph` on Chinese: it prints sans, not italic.
- Keep every `\val` and typed number as in English, with no digit-group commas. Hand-typed ranges use ～.
- Give every Chinese `\term` a pinyin sort key, `\term[huohuaneng]{活化能}`.
- Write box titles only; the box names come from `strings_zh.py`.
- The third `\step{}` word must equal `NAMES["Your turn"]`.

## 6. Open technical choices (decider, OS, native reader)

1. `zh-Hans` or `zh-CN` (section 1).
2. Number switches: groups from 5 or 4 digits, grouped decimals, unit dot or space, range form
   (`strings_zh.NUMBERS`).
3. Emphasis face: Noto Sans SC now. A Kai face (for example LXGW WenKai) would need OS's download approval.
4. Space between Chinese and Latin/digits: typed spaces print as about 1/4 em. Automatic spacing (as xeCJK's
   CJKecglue) is not built.
5. Index order: pinyin sort keys written by translators (proposed). The alternative is a pinyin library, which would
   be a download. LaTeXML's HTML index sorts on its own; it has not been checked with Chinese headwords.
6. Paragraph indent (Chinese books indent 2 em) and HTML line height (set to 1.7): not decided.
7. Cover title: Noto Sans SC Bold works (tested in a scratch copy with 物理化学). A heavier Chinese title would need
   Noto Sans SC Black from the same approved archive.
8. TikZ SVG with text as outlines, versus XeLaTeX with xeCJK (not installed; tagging status "no-support").
9. HTML: system CJK fonts, no web font. If the native readers report missing or poor glyphs on some device, a
   subset Noto web font can be added.

## 7. Files left behind

- `smoke/`: test sources, the smoke PDF and logs.
- `zh_10_04_smoke.*` and `build/`: untracked build outputs.
- `strings/ch10_04.py`: an all-TODO skeleton for the translator.
- `src/`: empty.
- Dummy figure strings were used only from the session scratchpad; their previews were deleted.
