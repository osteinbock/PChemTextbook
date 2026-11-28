# Building the simplified-Chinese pilot (BUILD.md)

All commands run in PowerShell from `translations\zh`:

```powershell
cd translations\zh
```

The build reads `book\` and never writes it. It is the Spanish pipeline (`translations\es\BUILD.md`) copied and
adapted by ZH-P on 2026-11-26. Everything it makes goes to `build\`, `cover\cover_zh.*` and `zh_*.pdf` here (not
tracked). What the pilot holds: the cover, the whole front matter, the Chapter 10 opener and Section 10.4 with its
practice items and solutions, and the index.

## Fonts (OS approved the download, 2026-11-26)

`<tools>/fonts\noto-cjk\` holds fonts and their licenses only: the four OTFs below, and
since 2026-11-26 the TrueType Noto Sans SC for figures (next table). Downloaded
2026-11-26 from the official notofonts/noto-cjk GitHub releases (region-specific subset OTFs, "SC"):

| File | Release | Archive (URL) | SHA-256 of the file |
| --- | --- | --- | --- |
| NotoSerifSC-Regular.otf | Serif 2.003 (2024-07-30) | https://github.com/notofonts/noto-cjk/releases/download/Serif2.003/14_NotoSerifSC.zip | e8f396decc1f0963a016a989c3d8852e863d1350996f573860a80767c83a1cd3 |
| NotoSerifSC-Bold.otf | Serif 2.003 | same | 24693d48bdb9152f0a06b02af625638a1097abd6de4010ebba027f6e82710527 |
| NotoSansSC-Regular.otf | Sans 2.004 (2022-01-27) | https://github.com/notofonts/noto-cjk/releases/download/Sans2.004/18_NotoSansSC.zip | faa6c9df652116dde789d351359f3d7e5d2285a2b2a1f04a2d7244df706d5ea9 |
| NotoSansSC-Bold.otf | Sans 2.004 | same | c6cb5a93abaa9edc8ee7463b7ebb7f42d618d40e6ed2f7a5371c97b0b64767c0 |
| LICENSE_NotoSerifSC.txt, LICENSE_NotoSansSC.txt | SIL Open Font License 1.1 (identical texts; the Serif one equals the LICENSE inside the zip) | https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/LICENSE, .../Sans/LICENSE | 6a73f9541c2de74158c0e7cf6b0a58ef774f5a780bf191f2d7ec9cc53efe2bf2 |

Archive SHA-256: 14_NotoSerifSC.zip c58cd035ab2adb003510846db9ec80c35b1b97755d329486c3a1e88edfe6e98e,
18_NotoSansSC.zip 4d107c09ada479d3e48b6e78c83835773cbd9214bf6e12cdb7b60f8e068292ec (the zips are not kept).
Only Regular and Bold were taken from the zips (the other weights are not used). `registry/` records no fonts
(`registry/images.json` holds images only), so nothing was added there.

**TrueType Noto Sans SC for the Matplotlib figures** (ZH-F, 2026-11-26, build check B1). Matplotlib embeds a
font as `CIDFontType2` with `FontFile2`, the TrueType slot; the OTFs above have CFF outlines, which Poppler draws
with a warning and MuPDF (SumatraPDF, many Android readers) does not draw at all. Downloaded 2026-11-26 from the
official google/fonts GitHub repository (OS's approval of Chinese font downloads, 2026-11-26), into the same folder:

| File | Source | SHA-256 |
| --- | --- | --- |
| `NotoSansSC[wght].ttf` (17,772,300 bytes; variable, TrueType outlines, axis wght 100–900, default instance Thin) | https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf ; last change google/fonts commit 2894aab31764f10f29c421bdfd2340d3b382d384 (2022-12-09, "Noto Sans SC hotfix2 (#5533)"); Noto CJK Sans **2.004**, upstream notofonts/noto-cjk commit 523d033d6cb47f4a80c58a35753646f5c3608a78, `Sans/Variable/TTF/Subset/NotoSansSC-VF.ttf` (its `METADATA.pb` and `upstream_info.md`) | a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da |
| `OFL_google-fonts_NotoSansSC.txt` | https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/OFL.txt (SIL OFL 1.1, the same license as above, with the copyright line) | 1c05c68c34f9708415aada51f17e1b0092d2cea709bf4a94cd38114f9e73d7d9 |
| `NotoSansSC-Regular.ttf` (static, wght 400) | made from the variable file with `tools/instance_noto_ttf.py` (fontTools 4.61.1 `varLib.instancer`; names set to Noto Sans SC Regular/Bold, OS/2 weight 400/700); OFL allows modified versions under the same license | 6ddff30b4cfeddfedd47a9440cd1498cd288c5f91a743b34e1dc063324ec8421 |
| `NotoSansSC-Bold.ttf` (static, wght 700) | the same | cfd8399d8901e2340bda3d52eaf08b0da1a704246773b58a1789e906dbbe9665 |

The instances are needed because Matplotlib would draw the variable file's default instance, which is Thin.
Reproduce: `python -I tools\instance_noto_ttf.py "<tools>/fonts\noto-cjk\NotoSansSC[wght].ttf" <outdir>`
(the SHA-256 above are of the files made on 2026-11-26). `strings_zh.FONTS["sans_ttf"]` and `["sansbold_ttf"]` name
them; LuaLaTeX (text, TikZ labels, cover) keeps the OTFs.

How they are used:
- **Print**: the book's fonts stay (TeX Gyre Termes, Heros, Termes Math). Noto Serif SC and Noto Sans SC are
  luaotfload *fallbacks* of Termes and Heros (`opchem-zh.sty`): every Chinese character comes from Noto, every Latin
  letter, digit and formula from the English fonts. Italic Chinese does not exist: Chinese text in `\textit` or
  `\emph` (the misconception box) comes from Noto Sans SC. The marks that Chinese and English share (“ ” ‘ ’ — … ·)
  are taken from Noto in Chinese text and from Termes in `\en{...}` (`zh_punct.lua`). PDFs embed subsets.
- **Figures**: Matplotlib labels with Chinese use the TrueType Noto Sans SC above (`compute\zh_harness.py`; PDF
  embeds a subset); their SVG names Noto Sans SC with the system fallback stack 'Noto Sans CJK SC', 'Source Han
  Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif (B6). TikZ labels get the Noto Sans SC (OTF) fallback
  (`compute\run_zh.py`), and their SVG is drawn from the LuaLaTeX PDF (`tools\pdf2svg_zh.py`).
- **HTML**: no Chinese web font. The CSS font stack names the book's Latin fonts first, then system Chinese fonts
  (Noto Serif SC / Source Han Serif SC / Songti SC / SimSun; sans: Noto Sans SC / PingFang SC / Microsoft YaHei).
  Every current Windows, macOS, iOS and Android system has a simplified-Chinese font (from memory, not verified on
  each system); a subset web font would be several MB per weight.

## Translators: build your files

```powershell
.\build_zh.ps1 -Sections 10.4                  # the pilot: zh_10_04.pdf, build\html_zh_10_04\
.\build_zh.ps1 -Sections 10.4 -NoHtml          # print only
.\build_zh.ps1 -Sections 10.4 -NoFront         # without cover and front matter (a quick test)
.\build_zh.ps1 -Sections 10.4 -Smoke -Job zh_10_04_smoke   # pipeline test: adds smoke\smoke_paragraph.tex
```

- **Time** (2026-11-26): print 3.2 min (four LuaLaTeX passes; the CJK fonts make each pass slower than Spanish),
  HTML about 2 min, gate about 2 min. Run builds in the background and read the log.
- **Where your files go**: `src\` with the English names: `frontmatter_title.tex`, `frontmatter_version.tex`,
  `frontmatter_copyright.tex`, `frontmatter_authors.tex`, `frontmatter_preface.tex`, `frontmatter_instructors.tex`,
  `ch10_opener.tex`, `ch10_04.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`. A file not written yet is
  taken from the English book and listed as an **English fallback** (`build\gen\fallbacks_<job>.txt`). The constants
  page is generated; until its Chinese generator exists the English page is a fallback.
- **Figure texts**: `strings\ch10_04.py` (skeleton written, every string `TODO`); mechanism and rules as in Spanish
  (`translations\es\strings\README.md`): Chinese words only, `#0`, `#1` for the English numbers, never a typed
  number. `python -I compute\run_zh.py ch10_04 --look` writes previews to `build\look\`.
- **Words that are not yours**: box and feature names come from `strings_zh.py` (`NAMES`, `NUMBERED`; TODO until the
  decider fills them; meanwhile the English word prints, tagged English, and counts as a fallback). Write only a
  box's own title: `\begin{example}{两点法求活化能}`. The steps of a worked example are yours: `\step{...}` with the
  decider's three words; the third must equal `NAMES["Your turn"]` exactly.

### Markup rules for Chinese sources

1. **Line breaks inside Chinese text are harmless**: a source line break (or a space) between two Chinese characters
   is removed (`zh_spaces.lua` in print, `postprocess_zh.py` in HTML). A space between a Chinese character and a
   Latin word, a digit or `$...$` stays and prints as a normal interword space (about 1/4 em): type one there, or
   none, as the decider rules (ZH-N research_norms.md §6b).
2. **Punctuation**: full-width Chinese marks as Unicode characters: ，。、；：？！（）《》 and “ ” ‘ ’, —— (two
   U+2014), …… (two U+2026). Never `` ` `` or `''`, `--`, `---` in Chinese text (they print Latin forms). Line breaking
   follows the Chinese rules by itself (babel zh-Hans, `linebreaking = c`): no line starts with 。，、；：？！）》” and
   none ends with （《“; the build counts violations (`ZH line check`).
3. **English inside Chinese text**: `\en{...}` (English hyphenation, `/Lang en-US` in the PDF, `lang="en"` in HTML).
   Use it for an English term named once and for English titles. Symbols, units and formulas need none.
4. **No italic Chinese**: `\emph`/`\textit` on Chinese prints in the sans face (Noto Sans SC). Prefer `\textbf` or
   no emphasis where the decider says so.
5. **Numbers**: keep every `\val{...}` and every typed number exactly as in the English, with its decimal point;
   never type a comma between digit groups. The settings in `strings_zh.NUMBERS` (thin-space groups from five
   digits; units with a half-high dot, kJ·mol⁻¹, OS 2026-11-26; ranges 195～420 K) act on siunitx (`\SI`, `\qty`,
   `\SIrange`) and on `\val`; the unit switch also reaches units typed in math (type `\mathrm{kJ\,mol^{-1}}`; the
   build prints the dot, R18) and the figure texts. A range typed by hand uses ～ (U+FF5E), the unit on both ends.
6. **Index**: a Chinese `\term` needs its pinyin as sort key: `\term[huohuaneng]{活化能}`. Without it the entry sorts by
   code point; `make_wrappers.py` lists every such term.
7. **No hyphenation** in Chinese text, including Latin words inside it (babel `hyphenrules=+`: a language with empty patterns), and
   none inside `\en{...}` either (every `\en` is a short gloss or name, and R33 never splits names; ZH-F,
   2026-11-26). Do not protect Latin words with `\mbox`. Keep abbreviations together with ties: `Dr.~rer.~nat.`.
8. **Layout set by the overlay** (ZH-F, 2026-11-26): box titles and captions with the full-width colon
   (`strings_zh.LABEL_SEP`, R35); a 2 em first-line indent in every paragraph, also after a heading (R57; HTML
   `text-indent: 2em`); a space between Chinese and Latin, a digit or a formula stretches no more than the glue
   between two Chinese characters (0.1 em each), so the Chinese characters take most of the justification and
   the spaces around numbers stay narrow (`zh_spaces.lua`, B3 and ZH-06, reversed by ZH-F3 on 2026-11-26; measure
   with `python -I tools\loose_lines_zh.py <pdf> --list`, which also counts the wide boundary spaces); in HTML a formula and the mark next to it sit in one
   inline block, so 。，、；：？！）》” stays on the line of the formula before it and （《“ on the line of the
   formula after it (`postprocess_zh.py` math_nobr, R33; check: `node tools\html_linestart_zh.mjs <url of the
   HTML folder> <page> ...`).

## Checkers: the gate

```powershell
.\build_zh.ps1 -Sections 10.4
.\gate_zh.ps1  -Sections 10.4                  # with -Job zh_10_04_smoke for the smoke build
```

`gate_zh.ps1` writes its evidence to `build\gate\<job>\` and ends with `GATE PASSED` or `GATE FAILED: <checks>`:

1. **PDF/UA-2** (veraPDF) and `/Lang` = `zh-Hans`.
   1b. **PILOT mark**: on the small-print page, every text run of the mark inside `/Artifact` marked content
   (`tools\artifact_zh.py`, color #E8E8E8); on the cover too (#808080), and the cover PDF passes PDF/UA-2; the
   contrast of the book's text colors on the mark (`tools\contrast_zh.py`, at least 4.5:1).
   1c. **Line breaking**: `ZH line check: N lines, 0 bad` in the log (`zh_lines.lua`).
2. **axe-core**, 0 violations, every HTML page at 320 and 1000 px (static server on port 8770).
3. **Reflow at 320 px** (`..\..\tools\v2_reflow_check.py`).
4. **Numbers** (`tools\numbers_zh.py`; `tools\digit_groups_zh.py`: no 15,000 on any page).
5. **Numbering** (`tools\labels_zh.py`): every label prints the English book's number.
6. **English fallbacks**: sources, figures, figure texts, cover, and every TODO entry of `strings_zh.py`: any fails.
7. **English left** (`tools\english_left.py`, allowlist `checks\english_allow.txt`, empty).

## Settings in one place

`strings_zh.py`: PDF and HTML language (`zh-Hans`), font folder, number switches (`NUMBERS`), feature names
(`NAMES`, `NUMBERED`, TODO), practice and challenge letters, cover lines, the pilot sentence (TODO), HTML interface
words. Changing a name there and rebuilding changes every place it prints. The cover: `cover\make_cover_zh.py`
writes `cover\cover_zh.tex` from `book\cover\cover_inter.tex` (Inter with a Noto Sans SC Bold fallback, PILOT mark).

## Files

| File | Role |
| --- | --- |
| `build_zh.ps1`, `gate_zh.ps1` | build and gate |
| `strings_zh.py` | every Chinese word and setting of the build |
| `opchem-zh.sty` | print overlay (babel zh-Hans, fonts, words, numbers, PILOT mark) |
| `zh_spaces.lua`, `zh_punct.lua`, `zh_lines.lua` | spaces between Chinese characters; shared marks from Noto; line check |
| `opchem-html-zh.tex`, `opchemhtml-zh.sty.ltxml` | HTML overlay, `\en` binding |
| `postprocess_zh.py`, `tools\run_postprocess_html.py` | Chinese HTML pass; the English post-processor with Chinese table words |
| `tools\make_wrappers.py`, `tools\zh_values.py`, `tools\aux_snapshot.py` | wrappers, number forms, English aux snapshot |
| `compute\run_zh.py`, `compute\zh_harness.py`, `strings\` | figure runner and strings |
| `tools\artifact_zh.py`, `tools\contrast_zh.py`, `tools\pdf2svg_zh.py` | PILOT checks, TikZ SVG |
| `cover\make_cover_zh.py` | cover |
| `smoke\` | the smoke test (`smoke_zh.tex`, `smoke_zh_html.tex`, `check_smoke.py`) and the test paragraph |
