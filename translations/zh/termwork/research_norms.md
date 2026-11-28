# Simplified-Chinese pilot: language and typesetting norms (research_norms.md)

Research agent ZH-N (norms; Opus 5.5), 2026-11-26. Briefs: `translations/pilots/BRIEF.md`,
`translations/es/termwork/BRIEF.md`. Model: `translations/es/termwork/research_norms.md`. About 45 web requests,
5 opened standards or standard texts, 7 opened course or textbook documents (text extracted and counted by script),
the CNTERM database read through the built-in browser, and three test builds (LuaLaTeX with PDF/UA-2 tagging,
veraPDF; LaTeXML).

**How to read the evidence.** "Opened" means I fetched the page or file and read it (PDFs: text extracted with
`pdftotext` or PyMuPDF, counts made by a script over the text). "Search summary" means only the search tool's summary
of top hits, which is weaker; a count of 0–1 there is weak evidence of absence. "Tested" means I built a file here
and looked at the output. "From memory, not verified" is labeled as such. All Chinese text below is evidence or a
candidate form; nothing here is a decision.

**What the counts are and are not.** The university sources I could open are lecture slides, a problem-class deck, a
teaching plan and one teaching-journal article, not full textbooks; the only full textbook I opened is the national
high-school chemistry textbook (PEP, see §2), which is state-published and sets the typographic norm students grow
up with, but is not university level. Chinese commercial university textbooks (Tianjin University *物理化学*, Fu
Xiancai *物理化学*, Chinese editions of Atkins and Levine) could not be opened and are not quoted. Counts from slides
are small and partly artifacts of slide layout.

Sources opened (short names used below):

| Short name | What it is | How opened |
| --- | --- | --- |
| GB/T 15835 | GB/T 15835—2011 *出版物上数字用法* (numbers in publications), full text | PDF from journal.ecjtu.edu.cn, pdftotext |
| GB/T 15834 | GB/T 15834—2011 *标点符号用法* (punctuation), full text | .docx from rdswxb.hainanu.edu.cn, text extracted |
| GB 3101 | GB 3101—93 *有关量、单位和符号的一般原则* (general principles) | zh.wikisource.org page |
| GB 3100 | GB 3100—93 *国际单位制及其应用* (SI and its use) | zh.wikisource.org page |
| GB 3102.8 | GB 3102.8—93 *物理化学和分子物理学的量和单位* | PDF from jdxbzkb.ujn.edu.cn, pdftotext (symbols lost, names kept) |
| GB 3102.4 | GB 3102.4—93 *热学的量和单位* | zh.wikisource.org page |
| clreq | W3C *Requirements for Chinese Text Layout* (中文排版需求), Group Note Draft 2026-11-04 | w3.org/TR/clreq, read in two parts |
| W3C 15834-5 | W3C's English translation of GB/T 15834 Part 5 (positioning) | w3.org/zh-hans/news/2013/… |
| CNTERM | 术语在线 termonline.cn (全国科学技术名词审定委员会) | built-in browser (the site is a JavaScript app; WebFetch returns an empty shell) |
| PEP | 人民教育出版社 *普通高中教科书 化学 选择性必修1 化学反应原理* (2019 curriculum), 15 MB PDF | litongjava.github.io mirror; PyMuPDF text and font analysis |
| Univ. Chem. | 孙翠红 et al., "过渡态理论对Arrhenius公式的诠释", *大学化学* 2024, 39(1) (teaching journal, PKU) | cjournal.hep.com.cn PDF |
| Nankai ch. 9 | Nankai University, *物理化学* lecture slides, 第 9 章 化学动力学 | struchem.nankai.edu.cn PDF |
| ZUST ch. 10 | Zhejiang University of Science and Technology, *物理化学教案* 第十章 化学动力学 | zlq.zust.edu.cn PDF |
| PKU class | Peking University, *物理化学B 习题课（一）* (problem class, 2024) | chem.pku.edu.cn PDF |
| USTC class | USTC *化学原理A* problem-class deck (LaTeX beamer) | icourse.club PDF |
| D2L | *动手学深度学习* (Dive into Deep Learning, Chinese edition), §3.1, an open university textbook (not chemistry) | zh.d2l.ai page |
| WCAG zh | W3C authorized Chinese translation of WCAG 2.1 (Zhejiang University, 2019-03-11) | w3.org/Translations/WCAG21-zh |

---

## 1. Variety and the standards that govern it

**Findings**

- **Simplified Chinese, mainland usage** is decided (OS, BRIEF). The governing texts are mainland national standards:
  the GB 3100–3102 series for quantities and units (GB 3102.8 for physical chemistry; "等效采用国际标准 ISO 31-8",
  opened), GB/T 15834 for punctuation, GB/T 15835 for numbers, and CNTERM (全国科学技术名词审定委员会) for terms.
  All three GB 31xx texts I opened are the 1993 editions. The GB 3100–3102 series is described as mandatory and basic
  ("强制性、基础性的国家标准", search summary of a journal editing paper). Whether a newer GB/T 3102 revision aligned
  with ISO 80000 has been published since: not checked (from memory, the 1993 series is still the one cited by
  journals).
- **Traditional usage is different and must not leak in**: Taiwan puts single corner brackets first「」, the mainland
  double curly quotes first (clreq §5.2, opened: mainland "will apply double quotation marks first"). A popular GitHub
  style guide written in Traditional Chinese (sparanoid/chinese-copywriting-guidelines, 15.9k stars, opened) recommends
  「」 even for simplified text and lists it under "爭議" (disputed); it contradicts GB/T 15834 4.8 and should not be
  followed on this point.

Evidence strength: **strong** (standards opened).

## 2. Register and voice

**Findings** (counts from the opened sources)

| Source | 我们 ("we") in text | Address to the reader | Instruction forms in exercises |
| --- | --- | --- | --- |
| PEP (high school, full book) | 38 ("我们已经学习过…", "下面，我们以…为例") | 你 17, 您 0, 请 44 ("请按照下列步骤…") | questions and 请 + verb; 计算 49 |
| D2L §3.1 (open university text) | about 40 ("我们需要收集一个真实的数据集") | none seen | bare imperatives: 计算, 找到, 写出, 推导出, "请试着…" |
| Nankai ch. 9 slides | 3 | none | 求 12, 试 2 |
| ZUST ch. 10 teaching plan | 2 ("我们只考虑最简单的…") | none | 求 20, 计算 7, 试 3 |
| PKU problem class | 0 | none | 计算 15, 求 18 |
| Univ. Chem. article | 0 (journal register: "本文") | none | n/a |

- **Running text**: first-person plural 我们 is normal in expository textbooks (PEP, D2L); slides and articles use it
  less because they are terse or formal. This matches the English "we".
- **Exercises**: Chinese has no tú/usted verb forms; instructions are bare verbs (计算…, 求…, 试比较…, 证明…), often
  preceded by 请 in school texts. Pronouns are mostly avoided; when the reader is addressed, school texts use 你, never
  您 in PEP (0). So the German "Sie" / Spanish "usted" decision has no Chinese counterpart: the choice is between bare
  imperatives (university style) and 请 + verb (school style, politer).
- **书面语** (written register): all opened university sources are in neutral written style; no source uses
  colloquial particles (吧, 呢) in exposition. PEP's preface uses one exhortative "让我们…开始一起努力吧" (opened), a
  school-book tone the English book does not have.

**Options**

- A. Running text with 我们 for shared reasoning; exercises and "Your turn" as bare imperatives (计算…, 估算…, 解释…),
  no pronoun; 请 only where the English has "please" or a gentle prompt. (D2L and the university slides.)
- B. As A, but 请 + verb in all exercises (PEP style); reads like a school book.

Evidence strength: **medium** (two full texts, four short ones; no full university chemistry textbook could be opened).

## 3. Numbers, units and symbols

### 3a. Decimal marker and digit grouping

**Norms (opened)**

- **GB 3101 §3.3.2**: "小数记号是位于底线上的圆点" (the decimal sign is a point on the line); a zero precedes the
  point for numbers below 1. **GB/T 15835 §5.1.2**: "0.46 不写为 .46 或 0。46" and the point is "齐阿拉伯数字底线的实心点".
  Every Chinese source I opened uses the point. **No decimal-comma question exists for Chinese.**
- **GB 3101 §3.3.1**: digits may be grouped in threes from the decimal point, left and right, "组间留一空隙，但不得用
  逗号、圆点或其他方式" (a space, never a comma or point).
- **GB/T 15835 §5.1.1** allows two methods for general publications: the comma ("千分撇", integer part only) or the
  space ("千分空", a quarter of a Han character, i.e. half a digit, on both sides of the point); "四位以内的整数可以
  不分节" (up to four digits need not be grouped); and a note: sci-tech fields follow GB 3101 (space only).
- **GB 3102.4** on wikisource (opened) prints "1 055.056 J" and "4.185 5 J": spaces, and grouping after the point.

**Practice (opened, counted)**

| Source | Grouping | Examples |
| --- | --- | --- |
| PEP | thin space, **from four digits**, and in decimals; comma 0 | "6 398 kJ", "1 557 kJ", "0.008 0 mol·L⁻¹", "0.103 2 mol/L" (83 matches of digit–space–three digits, 49 grouped decimals) |
| GB 3102.4 | space, also after the point | "4.185 5 J" |
| Univ. Chem. | none needed in the sample | "15.77、7.98和25.88 kJ∙mol−1" |
| PKU class | four digits ungrouped | "2255 J·g-1" |

**Options**

- A. Keep the English rule, with a thin space instead of the comma: ungrouped up to four digits (1721), thin space from
  five (12 400), decimals ungrouped (0.0080). Allowed by GB/T 15835 ("四位以内…可以不分节") and GB 3101 (grouping
  optional); identical to the German and Spanish builds, so the `\val` layer needs only the regrouping switch.
  **Tested**: siunitx `group-separator={\,}, group-minimum-digits=5` prints "12 400" and "0.0080" in the Chinese build.
- B. PEP practice: group from four digits and in decimals (6 398; 0.008 0). Closer to what Chinese students saw in
  school; needs a second `\val` setting and makes table columns differ from the English.

Evidence strength: **strong** (two standards, one textbook, one standard table).

### 3b. Ranges

- **GB/T 15835 §5.1.3** (opened): a range uses "浪纹式连接号 '~'" or the 一字线 "—"; units and signs may be dropped on
  the first number only if nothing becomes ambiguous; explicit examples: "15%~30%（不写为 15~30%）" and
  "4.3×10⁶~5.7×10⁶（不写为 4.3~5.7×10⁶）". **GB/T 15834 §4.13.3.2 b)**: numeric ranges "25～30g" (wave dash), 一字线
  for other start–end pairs (years, places). The 2011 revision dropped the 二字线 (preface, opened).
- **PEP**: wave dash 57 numeric ranges ("25~30 g", "10%~20%", "2~4倍"), 一字线 rarely; en dash 0.
- **Consequence for the book**: the English en-dash range "10–15 K" has no place in Chinese; the Chinese form is
  "10～15 K" (or "10 K～15 K"). Character: GB/T 15834 prints the full-width ～ (U+FF5E); PEP's PDF has the ASCII
  tilde glyph set in Times (66) and no U+FF5E. clreq names U+301C WAVE DASH; mainland fonts and input methods map
  "～" to U+FF5E (from memory, not verified). Recommend U+FF5E in the source and a check that the chosen font draws
  it as a wave dash, not a raised tilde.
- **Ranges of percentages and powers of ten keep the sign on both ends** (15%～30%), which the `\val` range macro, if
  any, must support.

Evidence strength: **strong**.

### 3c. Multiplication, products of units, quantity calculus

- **GB 3101 §3.3.3**: the multiplication sign between numbers is "×" or a centered dot, with a note that China uses
  "×" (via wikisource, opened). The book already writes 6.022×10²³: no change.
- **GB 3100 §6.2.2–6.2.3** (opened): a product of units is written "N·m" or "N m"; the Chinese symbol form uses the
  dot ("牛·米"); at most one solidus ("斜线 (/) 不得超过一条"); "不应在组合单位中同时使用单位符号和中文符号" (never
  mix symbols and Chinese unit symbols, e.g. not "km/小时").
- **Practice**: half-high dot in products: Univ. Chem. "kJ∙mol−1" (5 of 5), PEP "mol·L⁻¹" (38) next to "mol/L"
  (135) and "kJ/mol" (80; kJ·mol⁻¹ 2), PKU "J·g-1", Nankai "mol·dm-3". The space form "kJ mol⁻¹" (the English book's)
  appears in none of the opened Chinese sources.
- **Options**: (a) keep the English space form (allowed by GB 3100, identical source; reads as foreign to Chinese
  students); (b) the dot form kJ·mol⁻¹ (Chinese practice; one siunitx setting, `inter-unit-product = \ensuremath{{}\cdot{}}`;
  the MathML then carries "⋅", which screen readers speak; check NVDA/MathCAT in Chinese, §9). Quantity calculus in
  axis titles and table heads (*p*/bar) is the same in GB 3101 and needs no change.

Evidence strength: **strong** for the norm, **medium** for practice.

### 3d. Unit symbols, names and spacing

- **GB 3101 §3.2.1**: unit symbols upright; Chinese standard text recommends only the international symbols, Chinese
  symbols only where Chinese text is required. **GB 3100 §6.1.2**: "中文符号只在小学、初中教科书和普通书刊中在有必要时
  使用" (Chinese symbols like 千克, 米 only in primary and lower-secondary books and general publications). So a
  university book writes J, K, mol, L, never 焦, 开, 摩, 升 as symbols.
- **Unit names in words**: the standard names carry optional brackets, "焦[耳]", "开[尔文]"; "方括号中的字，在不致引起
  混淆、误解的情况下，可以省略" (GB 3100 table notes, opened). Compound names read the solidus as 每, once:
  "焦耳每千克开尔文" (GB 3100 §5.2). Relevant only where the English writes a unit name in words.
- **Space between number and unit**: GB 3101 §3.4 "数值与单位符号间留一空隙", except plane-angle °, ′, ″; a space
  also before ℃ (opened). PEP: "25 ℃", "25~30 g". Same as English.
- **Percent**: no space in GB/T 15835 examples ("34.05%", "63%~68%") and in PEP ("83%"). Same as English (5%).
- **℃ versus °C**: PEP uses the single character ℃ (U+2103) 66 times and °C 0 times; GB/T 15835 examples use ℃.
  In CJK fonts ℃ is a full-width glyph. U+2103 is a compatibility character that decomposes to °C (from memory, not
  verified). Options: keep °C (two characters, as the English source and siunitx output; correct by the standards,
  which print the symbol, not a code point) or convert to ℃ in the Chinese build (looks native; one more conversion
  that could break `\val` strings). Recommend keeping °C, to be checked by the native reader.
- **Number written with a numeral, never broken across lines**: GB/T 15835 §5.1.7.2 "一个用阿拉伯数字书写的数值应在
  同一行中"; clreq §6.1.2.2 the same, with %, ‰ and ° kept with their numerals. Same as the English build's ties.

Evidence strength: **strong**.

### 3e. Italic quantity symbols, upright labels

- **GB 3101 §3.1.1**: "无论正文的其他字体如何，量的符号都必须用斜体印刷"; §3.1.2: subscripts that are quantity symbols
  italic, "其他下标用正体印刷"; **GB 3102.8** closing note: quantity symbols italic, pH the exception (upright);
  appendix: element symbols in roman type with no period. This is the English book's rule (spec/formatting.md §6).
- Upright d, e, i for differential, Euler's number and the imaginary unit: GB 3102.11 (from memory, not verified;
  GB 3101 §3.6 only points there).
- Practice: PEP sets quantity symbols in Times Italic (font analysis: TimesNewRomanPS-ItalicMT on every chapter page);
  Univ. Chem. uses Times Italic and Cambria Math. **No change** for the Chinese edition.

Evidence strength: **strong**.

### 3f. Numerals: Arabic or Chinese

- GB/T 15835 §4.1.1: Arabic numerals for measurement, "特别是当计量单位以字母表达时"; §4.2.2 Chinese numerals for
  approximate numbers made of adjacent digits (三四个月) and in fixed words; §4.3 both allowed for counts like "3 倍
  (三倍)", "第 5 个工作日(第五个工作日)", with the rule "同类别同形式" (the same kind of number in the same form).
  §5.3: no mixing within one number except 万/亿 ("10 亿零 817 万 5288 人"); "4 千" is wrong.
- **Consequence**: every `\val` stays an Arabic numeral (the English values print unchanged); English number words
  ("two", "a factor of ten") become Chinese numerals in the prose (两, 十倍) only where they are words in the English
  too. A computed "one" or "two" printed from `\val` as a word needs a Chinese strings table (二 versus 两 is a grammar
  choice: 两倍, 两个, but 二级反应 "second-order reaction"; from memory, certain; for the phrases agent).
- **Large numbers**: Chinese counts in 万 (10⁴) and 亿 (10⁸). English "billion" (10⁹) is 十亿; "million" is 百万.
  The book uses powers of ten in science, so this matters only for prose like "a billion collisions" (from memory;
  certain).

Evidence strength: **strong** for the standard; the 二/两 point is memory.

## 4. Punctuation and quotation marks

**Findings (GB/T 15834, opened; W3C 15834-5 and clreq, opened)**

- **Full width.** Period 。, comma ，, enumeration comma 、, semicolon ；, colon ：, question and exclamation marks,
  quotation marks, brackets and title marks《》 each occupy one Han-character cell (GB/T 15834 §5.1.1–5.1.3). The
  em dash ——(破折号) and the ellipsis ……(省略号) occupy **two** cells and must not be split across lines (§5.1.4–5.1.5).
  A full-width mark at line end may be set half width (§5.1.10). Every opened Chinese text uses full-width marks (full-width
  commas: ZUST 213, Nankai 114, PKU 94, USTC 44); the few half-width commas after Han characters in slides (Nankai 7,
  ZUST 6) are probably typing slips or extraction artifacts.
- **Quotation marks (mainland)**: "引号的形式有双引号'“”'和单引号'‘’'两种" (4.8.2); "外面一层用双引号，里面一层用
  单引号" (4.8.3.4). PEP: “ 87, 「 0. clreq §5.2 confirms (horizontal text: curly quotes; vertical text: corner
  brackets). **Decision is clear: “ ” outside, ‘ ’ inside.**
- **Period inside or outside the quote**: GB/T 15834 B.2.1 (opened): end punctuation stays inside only if the quotation
  is a complete, independently used sentence (or ends in ? or !); otherwise the period goes outside.
- **Enumeration**: items in a series are joined by the enumeration comma 、, and the last pair by 和/与/及 with no
  comma: there is no serial-comma question in Chinese (GB/T 15834 §4.5, opened in part; "表n、表m" example "参见下页
  表2-8、表2-9"). Quoted or title-marked items in a series take no 、 between them (4.5.3.5).
- **Emphasis**: GB/T 15834 §4.12 and A.10: the emphasis mark is a dot under each character (着重号); "不应使用文字下加
  直线或波浪线等形式表示着重" (no underlining for emphasis). See §6c for how textbooks actually emphasize.
- **Line-start and line-end prohibitions (禁则)**: must not start a line: 。，、；：？！, closing quotes and brackets,
  connector marks, interpuncts (GB/T 15834 §5.1.1–5.1.7; clreq §6.1.1 adds solidus and, at the strict level, the dash
  and ellipsis); must not end a line: opening quotes, brackets and title marks. "most Chinese publications do not use
  hanging punctuation" (clreq §6.1.3).
- **Adjacent punctuation compression** (标点挤压): two adjacent full-width marks "should be reduced to 1.5 em";
  mainland publications usually compress, many Taiwan publications do not (clreq §6.3.2, opened).
- **Brackets**: full-width （） in Chinese text; nesting avoided except "科技书刊中的数学、逻辑公式" (4.9.3.6), so
  equation numbers and math keep ASCII parentheses.
- **Section numbers**: "阿拉伯数字与下脚点结合表示章节关系的序次语末尾不用任何点号" (B.3.5): "10.4 活化能…", no
  final period, as in the English.
- **Ordinal labels in lists**: (1), (2) or 1. as in the English; GB/T 15834 B.3.3 shows "1.传递信息；2.…" with
  semicolons between items run into a sentence.

**Technical note (tested).** With a Latin main font and a CJK fallback (the setup recommended in §8), the shared code
points “ ” ‘ ’ — … are taken from the Latin font, so “引号” prints with narrow Latin quotes (seen in the test
render). The preamble must route these characters to the CJK font (for example by a luaotfload "combo" font or a
character-class mapping); this is an open technical item, not a style question.

Evidence strength: **strong**.

## 5. Cross-references, numbering, labels

**Findings**

| Item | Univ. Chem. (journal) | D2L (open textbook) | PEP (school) | Slides (Nankai, ZUST, PKU, USTC) |
| --- | --- | --- | --- | --- |
| Equation | "对式(1)取对数" (式 + number in half-width parentheses) | "在 (3.1.3)中", "公式 (3.1.10)中的" | none numbered | "Arrhenius公式(1)", "阿仑尼乌斯公式 (1) 指数式" |
| Figure | "如图1所示", "图1" | "如图3.1.1所示" | "如图2-3所示" (图n-n 140, 图n.n 0) | USTC "图 1:" (beamer caption) |
| Table | "表1所示" | n/a | "表2-8" (12) | n/a |
| Section | n/a | "2.1.3节中有详细介绍" (number + 节) | 第一节, 第二节 (Chinese numerals) | "10.1 化学动力学的任务" (ZUST headings) |
| Chapter | n/a | "下一章" | 第一章…第四章 (87) | Nankai "第 9 章" (Arabic), ZUST "第十章", USTC "第六章" (Chinese numerals) |
| Worked example | n/a | n/a | "【例题1】" … "答：" (7 examples) | Nankai "例1：", USTC "例题 1" (23), PKU "例题练习" |
| Solution | n/a | n/a | "【解】" (set in Hei) | "解：" (PKU 3, ZUST 2, Nankai 2) |

- **GB/T 15835 §4.3 example 3**: chapter numbers may be Chinese numerals and the next level Arabic ("第二章的下一级标题
  可以用阿拉伯数字编号：2.1，2.2，……"), but within one level the form must be consistent ("第二章……第十二章（不写为
  '第一章 第二章……第 12 章'）").
- **Captions**: babel's Chinese ini (installed, opened: `babel-zh-Hans.ini` 1.17, 2026-08-21) gives figure = 图,
  table = 表, contents = 目录, index = 索引, appendix = 附录, proof = 证明, and a chapter template 第 [n] 章, part
  第 [n] 部分. LaTeXML ignores these (§8c).
- **Box label punctuation**: the English pattern "Example 10.2: title" becomes "例题 10.2：title" with the full-width
  colon, which already carries its own space; the English "no-break space after the colon" has no Chinese equivalent
  (the label must still not end a line alone, which the line-end rules allow after "："; a penalty is still needed).

**Options**

- References: **式 (10.4)** (Univ. Chem. "式(1)", the equation tag as printed); **图 10.4**, **表 10.1**; **10.4 节**
  (D2L "2.1.3节"); **第 10 章**; **例题 10.2**; **推导 10.1**. The PEP hyphen form "图2-3" is a school-book convention
  and would clash with the book's numbering; not recommended. Chinese numerals for chapters (第十章) are equally
  correct but cannot be produced from `\ref` without a number-to-Chinese macro (zhnumber, which the tagging project
  rates "compatible", 2026-04-20) and would mix with "10.4 节"; recommend Arabic.
- Space between Han and the number ("图 10.4" or "图10.4"): see §6b; the opened sources print both, depending on
  typesetting system.
- A sentence may start with a reference in Chinese ("式 (10.4) 表明…"); the English rule "never start a sentence with
  a cross-reference" exists to avoid "Eq." at sentence start and need not carry over (from memory of Chinese usage;
  for the native reader).

Evidence strength: **medium** (journal, open textbook and school book agree on the pattern; the exact spacing and
whether to write 式 or 公式 varies).

## 6. Typography

### 6a. Typefaces

- **clreq §3.1.1** (opened): Song (宋体/明体) "commonly used in text, headings and annotations", bold Song in headings;
  Hei (黑体) "commonly used in headlines"; Kai (楷体) "commonly used in official documents and textbooks"; faces can be
  used alone or mixed.
- **PEP fonts** (PyMuPDF analysis of pages 30–50, opened): body text 方正书宋 (FZSSJW, Song) at 12 pt, 5,057 characters;
  section headings in Hei/round sans (方正兰亭中黑 FZLTZHK, 方正准圆 FZZHUNYSK); defined key terms (有效碰撞, 活化分子,
  活化能) in 方正黑体 (FZHTJW, Hei); experiment and activity texts in 方正楷体 (FZKTJW, Kai, 990 characters);
  "【例题1】" and "【解】" in Hei (兰亭准黑); Latin letters and digits in Times New Roman, quantity symbols in Times
  Italic; Helvetica also present. **No Han character set in italic** (0 italic spans with Han characters).
- **Univ. Chem.**: SimSun (Song) body, Times New Roman, FangSong for some notes. **USTC deck** (beamer): Microsoft
  YaHei (Hei) and KaiTi.
- So: **Songti body, Heiti headings and labels, Times-like serif for Latin and math** is the textbook norm. The
  approved fonts fit: Noto Serif SC (Song style) for body, Noto Sans SC (Hei) for headings, box labels and figure
  text, TeX Gyre Termes (the English body font) for Latin, TeX Gyre Termes Math for math. Noto Serif CJK latest is
  2.003 (asset `09_NotoSerifCJKsc.zip`, 132 MB, "Language Specific OTFs Simplified Chinese", github.com/notofonts/
  noto-cjk/releases, opened); Noto Sans CJK 2.004. License: SIL OFL (BRIEF; the releases page does not restate it).
- **Missing face: Kai.** Noto CJK has no Kai style. See §6c.

### 6b. Spacing between Han characters and Latin letters or digits

- **clreq §6.3.3** (opened): "In principle" spacing of up to 1/4 em between Han characters and Western letters or
  digits, none at line start or end; authors may type a normal space (U+0020), "but its width depends on the font".
  GB/T 15835 §5.1.7.1: Arabic numerals are half-width ("占半个汉字位置").
- **Practice**: CJK typesetting systems add the space automatically (xeCJK/ctex "CJKecglue", from memory); the opened
  PDFs show both: PEP prints "25 ℃" and "如图2-3所示" (no space between 图 and the number); Univ. Chem. "Arrhenius公式"
  (no space); D2L "使用Python的for循环" (no space), but "图3.1.1 用线性模型" in captions. The GitHub guide (opened)
  prescribes typed spaces between Chinese and Latin text and digits ("中英文之間需要增加空格").
- **Tested here**: in the babel build (§8), a typed space between Han and Latin or a digit prints as a normal
  interword space of the Latin font (about 1/4 em with Termes), which matches clreq; babel's Chinese locale removes
  spaces only between two Han characters (babel 25.6 notes, opened: `input.nospaces` keeps spaces "between a Latin …
  character and a CJK one"; the installed ini has this transform). No space typed gives no space.
- **Recommendation for the decider**: translators type one ordinary space between Han characters and a Latin word,
  a digit, an inline formula or a `\val`, and **no** space next to full-width punctuation ("…为 52.3 kJ mol⁻¹，温度…").
  This is deterministic, needs no engine feature, and the same source then gives the same spacing in the LaTeXML HTML,
  where no engine adds space (CSS `text-autospace` is new and not relied on; from memory, not verified). A checker
  rule can test it mechanically.

### 6c. Emphasis, bold and italic

- GB/T 15834 §4.12: the standard emphasis mark is a dot under each character; underlining is forbidden for emphasis.
- clreq §5.3.1 (opened): emphasis dots under characters in horizontal text; "characters in Hei style with thicker
  strokes typically indicate emphasis".
- PEP (opened): defined terms in Hei, activity texts in Kai, no italics, no emphasis dots seen in the sampled pages.
- D2L (opened): marks terms with italic markup ("_预测_这个词"), which browsers render as slanted Han characters or
  ignore; not a model.
- **The book's needs**: `\term` is bold garnet (opchem-print.sty line 366): bold Song (Noto Serif SC Bold) or Hei both
  work, as in PEP. **`\textit` is used about once per section for the wrong idea in the Common misconception box**
  (spec/formatting.md §5; ch10_04.tex line 218), plus a few `\emph`. Han characters must not be slanted (no source
  does it; fontspec would fake a slant or fall back to upright). Options: (a) Kai (楷体), the Chinese textbook
  convention for quoted or "voiced" text, which needs a Kai font that OS has not approved (LXGW WenKai GB, SIL OFL 1.1,
  "符合 G 源字形规范", github.com/lxgw/LxgwWenKai, opened); (b) Noto Sans SC (Hei), with the box's label and rule
  carrying the meaning; (c) the wrong idea in quotation marks “…” in the body face. Recommend (a) if OS approves one
  more OFL font, else (b). In HTML, the CSS must not slant Han text either (`:lang(zh) em, :lang(zh) i { font-style:
  normal; … }`).

### 6d. Line breaking and hyphenation

- Chinese breaks between any two Han characters, subject to the prohibitions in §4; Latin words in Chinese text "must
  not be broken across two lines, unless they're hyphenated" (clreq §6.1.4, opened). Chinese has no hyphenation.
- **Tested**: babel's Chinese locale under LuaLaTeX (`linebreaking = c` in the ini) broke a long paragraph without
  any line starting with 。，、 or a closing quote (render inspected). Latin words inside Chinese get no hyphenation
  patterns (the ini's `hyphenrules` is empty), so long English or chemical words can overfill a line; a Latin
  `\babelprovide`/`\foreignlanguage` span or a hyphenation list may be needed (untested).

Evidence strength: **strong** for the norms; **medium** for PEP-based practice (one book).

## 7. Math typography

- Quantity symbols italic, units and labels upright (§3e): no change from the English book.
- Function names: Chinese mathematics writes sin, cos, tan, ln, lg, exp in roman, as ISO (from memory, not verified;
  no Chinese tg/sen analogue known to me). The opened Chinese sources write "ln" (Univ. Chem.: "ln", Nankai). One
  difference: Chinese school mathematics writes lg for log₁₀ (from memory, not verified); the book's "log" should be
  checked against the native reader's expectation.
- Decimal point in math: unchanged (point). No `{,}` handling needed, unlike German.
- Chinese words inside math (labels such as a subscript written in words) must be set with `\text{}`; the English book
  uses upright Latin subscripts (`E_\mathrm{a}`, `T_\mathrm{c}`), which stay Latin in Chinese practice (Univ. Chem.:
  "kJ∙mol−1", E with subscript a). Word subscripts in Chinese characters are not used in the opened sources.

## 8. LaTeX: LuaLaTeX with tagging, and LaTeXML

### 8a. What is installed (checked locally)

- MiKTeX per-user, LuaHBTeX 1.25.7 (MiKTeX 26.5). **Not installed**: ctex, xeCJK, luatexja, zhnumber (each searched for
  by file name, not found). **Installed**: babel's Chinese locale files `babel-zh-Hans.ini` (version 1.17,
  2026-08-21; `tag.bcp47 = zh-Hans`, `linebreaking = c`, `intraspace = 0 .1 0`, `delimiters.quotes = “”‘’`, numbers
  `decimal = .`, `group = ,`, `minimumGroupingDigits = 1`, a prehyphenation transform that removes spaces between two
  Han characters), `babel-zh.ini`, `babel-chinese-simplified.tex`.
- The ini's `group = ,` is CLDR's general-purpose separator; it contradicts GB 3101 for science. Because siunitx
  3.6.7 reads the babel ini at `\begin{document}` (Spanish research §6), the Chinese overlay must set
  `group-separator` explicitly, as the German and Spanish overlays do. (siunitx only switches the decimal marker from
  the ini; whether it also takes the group separator was not checked.)

### 8b. Tagging status (latex-project tagging-status list, opened 2026-11-26)

| Package | Status | Last updated | Comment (quoted) |
| --- | --- | --- | --- |
| ctex (and ctexart, ctexbook, ctexrep) | currently-incompatible | 2026-01-25 | "Option `heading=true` breaks section heading tagging." |
| luatexja | compatible | 2026-05-18 | "Some extension packages may not be compatible, e.g. luatexja-ruby." |
| luatexja-fontspec, luatexja-preset, luatexja-zhfonts | compatible | 2026-08-29 | none |
| xeCJK | no-support | 2026-01-28 | "Requires the incompatible xetex engine." |
| CJK (classic) | unchecked | 2026-06-10 | "Only works with pdftex." |
| babel | unchecked | 2024-09-01 | "Most likely compatible for many languages, but this needs tests for each language" |
| babel-japanese | unchecked | 2025-04-07 | none; there is no babel-chinese entry |
| zhnumber | compatible | 2026-04-20 | "Tests excluded because the results are font-dependent." |
| unicode-math | compatible | 2025-05-26 | none |

ctex under LuaLaTeX builds on LuaTeX-ja (from memory, not verified); ctex's document classes default to
`heading=true` (from memory), so `ctexbook` is ruled out, and the package `ctex` with `heading=false` might work but
is untested and would also have to be installed (a download needing OS's approval).

### 8c. What I tested (scratch builds, not in the repository)

Three one-page documents, each with `\DocumentMetadata{lang=zh-Hans, pdfversion=2.0, pdfstandard=ua-2, tagging=on}`,
a section heading, a numbered equation, a cross-reference, siunitx values and a long Chinese paragraph. Fonts were the
Windows system fonts SimSun and Microsoft YaHei, standing in for Noto (not yet downloaded).

| Variant | Preamble (essentials) | Result |
| --- | --- | --- |
| A | `\usepackage[provide=*,chinese-simplified]{babel}` + `\babelfont{rm}[Renderer=HarfBuzz]{SimSun}` | compiles; **veraPDF PDF/UA-2 PASS**; catalog `/Lang (zh-Hans)`; line breaking correct; but every Latin letter, digit and unit is in SimSun's Latin glyphs, and SimSun has no bold (heading falls back) |
| B | English main + `\babelprovide[import, onchar=ids fonts]{chinese-simplified}`, Termes for rm, SimSun for Chinese | compiles, UA-2 PASS, but Latin text and digits inside Chinese runs still come out in SimSun: `onchar` does not switch back for neutral characters. Not usable |
| **C** | `\usepackage[provide=*,chinese-simplified]{babel}`; `\directlua{luaotfload.add_fallback("zhfb", {"SimSun:mode=harf;"})}`; `\babelfont{rm}[RawFeature={fallback=zhfb}]{TeX Gyre Termes}`; `unicode-math` with `texgyretermes-math.otf`; siunitx `group-separator={\,}, group-minimum-digits=5` | compiles (two runs, no errors); **veraPDF PDF/UA-2 PASS**; `/Lang (zh-Hans)`; Latin, digits, units and math in Termes, Han in SimSun, text extraction correct (pdftotext gives the Chinese text in order); line breaking correct. Open issues: “ ” and other shared punctuation come from Termes (narrow, see §4); headings need a separate Hei family for Han |

The variant C test file is kept as `translations/zh/termwork/test_babel_zh_fallback.tex` (SimSun stand-in font).

**Recommendation**: variant C (babel ini locale, Chinese main language, Latin main font with a CJK fallback), with
Noto Serif SC as the fallback for rm and Noto Sans SC for sf and headings, plus a mapping of “ ” ‘ ’ — … ： etc. to
the CJK font. No package download is needed. The alternative, luatexja (rated compatible) or ctex, needs downloads,
OS's approval and its own test; luatexja is designed for Japanese and supports Chinese through ctex's configuration
(from memory, not verified).

### 8d. LaTeXML (tested)

- LaTeXML 0.8.8 has no binding for ctex, xeCJK, CJK or luatexja, and its babel language map has no Chinese entry
  (`babel_support.sty.ltxml`, checked locally).
- **Tested**: a plain `article` with Chinese UTF-8 text, a numbered equation, a reference and a figure converts
  without errors; Chinese text, “” and math pass through, but the output says `<html lang="en">`, the caption label is
  "Figure 1:" and the reference tooltip "In 1 活化能…". As in the Spanish edition, the Chinese HTML must not load
  babel in LaTeXML; captions and labels come from an overlay (`opchem-html-zh.tex`) and the post-processor, which also
  sets `lang`.

## 9. HTML language tag, screen readers, MathML speech

**Findings**

- **BCP 47 and W3C**: the IANA tag for Chinese in simplified script is `zh-Hans`; region-only `zh-CN` says "Chinese
  as used in Mainland China" (W3C "Choosing a language tag", opened; the page itself does not discuss Hans). Script
  subtags "should only be used … when the script adds some useful distinguishing information" (same page): for Chinese
  it does (Hans versus Hant).
- **What sites use** (html element fetched today): `zh-Hans`: W3C clreq (1,027 spans `lang="zh-hans"`), Shanghai Jiao
  Tong University; `zh-Hans-CN`: zh.wikipedia (mainland variant); `zh-CN`/`zh-cn`: MDN, Microsoft Learn, Zhejiang
  University, Nanjing University, termonline.cn; no `lang` at all: gov.cn, moe.gov.cn, PKU, Tsinghua, USTC, Fudan,
  Baidu.
- **Screen readers** (WebAIM "Document and Content Language", updated 2021-08-24, opened): "The script identifier is
  often ignored", the reader then applies the primary language; "region subtags are typically ignored"; "Two-character
  `lang` attribute values are usually adequate". PowerMapper's subtag test (updated 2025-12-14, opened; German, not
  Chinese): JAWS and VoiceOver (macOS, iOS) voice region subtags correctly; NVDA 2022.2–2025.3 voices `de-AT` as
  English. No test of `zh-Hans` against `zh-CN` in NVDA, JAWS or VoiceOver was found (weak evidence of absence). For a
  page that is entirely Chinese read by a user whose screen reader is set to Chinese, the risk is a failed automatic
  switch; the default voice is already Chinese (reasoning, not verified).
- **PDF**: `\DocumentMetadata{lang=zh-Hans}` writes `/Lang (zh-Hans)` into the catalog (tested, variant C).
- **MathML speech**: MathCAT (built into NVDA from 2026.1, per daisy.github.io/MathCAT, search summary) has a
  `Rules/Languages/zh` folder with `cn` and `tw` subfolders; `zh/cn` holds ClearSpeak, SimpleSpeak, unicode,
  definitions, navigate and overview rule files (github.com/NSoiffer/MathCAT, opened). Whether the NVDA-bundled
  MathCAT ships `zh-cn` and how it picks the language (its own setting or the voice language) is not verified. No
  information found on JAWS or VoiceOver math speech in Chinese.

**Options**

- A. `lang="zh-Hans"` in HTML and `/Lang zh-Hans` in PDF: the standards-correct tag for the script; babel's own tag;
  W3C usage; may fall back to `zh` in some readers, which is harmless for a Chinese page.
- B. `lang="zh-CN"`: the common web form (MDN, Microsoft, two of the opened universities); matches Windows voice
  locales (zh-CN, from memory); says nothing about script.
- C. `lang="zh"`: what WebAIM calls usually adequate; loses the simplified/traditional distinction.

Recommend A, with a test by the native reader (or OS) in NVDA with a Chinese OneCore voice and in VoiceOver, including
one equation, before the full run. Evidence strength: **medium** for tags, **weak** for screen-reader behavior.

## 10. The field's name and the term authority

- **物理化学** is the standard name: CNTERM lists 物理化学 = "physical chemistry" (材料科学技术名词, 2011, opened in the
  database) and files all physical-chemistry terms of 化学名词 (2016) under the discipline path "化学_物理化学_…"
  (e.g. 活化能 "化学_物理化学_化学动力学", opened). Nankai (118 occurrences), ZUST (16), PKU ("物理化学B"), the
  Univ. Chem. abstract ("大学物理化学教学中") all use it. The short form 物化 appears only in compounds (CNTERM 物化等电点)
  and student slang (from memory). zh.wikipedia article title "物理化学" (API, opened).
- **CNTERM (术语在线) works and is the term authority**: entries carry the normative term (规范用词), alternatives
  (又称), the English, the discipline and the publication with its year. Examples read today: 活化能 (化学名词 2016,
  "化学_物理化学_化学动力学"; 2025 and 2024 entries in other fields); 阿伦尼乌斯方程 (化学名词 2016; its definition names
  指前因子 for A); 表观活化能 (化学名词 2016); 激活能 is the materials-science term with 活化能 as "又称" (材料科学技术名词
  2011). **Pipeline note**: termonline.cn is a JavaScript application: WebFetch returns only the title "术语在线"; the
  built-in browser renders it, and `document.body.innerText` returns the entries. The term collectors need the
  browser, not WebFetch.
- **Norm versus classroom, a first example** (for the term collectors): CNTERM and zh.wikipedia write 阿伦尼乌斯
  (zh.wikipedia: "阿伦尼乌斯方程", with "阿伦尼乌斯公式" a redirect; "阿累尼乌斯公式" and "阿仑尼乌斯公式" have no page);
  ZUST writes 阿仑尼乌斯 (5); Nankai 阿伦尼乌斯 (2) but "Arrhenius" in Latin script 10 times; Univ. Chem. keeps
  "Arrhenius公式" in Latin throughout; PKU writes "Maxwell（麦克斯韦）关系式". So Chinese university practice often keeps
  Western scientists' names in Latin script, while school books (PEP: 勒夏特列原理) and CNTERM transliterate. This is a
  principle the decider must set (CNTERM transliteration, with the Latin name once in parentheses at first use, is
  the standards choice; Latin script is common in university slides and articles).
- **GB 3102.8 names** (opened; for the term base): 摩尔分数 (with "物质的量分数" as alternative name), 物质的量浓度,
  质量摩尔浓度, 化学势, 活度因子 ("此量也称为…活度系数"), 标准平衡常数, 反应进度, 摩尔热力学能 ("也称为摩尔内能"),
  摩尔吉布斯函数 / 摩尔吉布斯自由能, 玻耳兹曼常数 (玻耳, not 玻尔), 阿伏加德罗常数, 摩尔气体常数, 转化速率. zh.wikipedia
  redirects 吉布斯自由能 to **吉布斯能** (API, opened): the same norm-versus-classroom question the German round met.

Evidence strength: **strong** for the field name and CNTERM; the name-script question is **medium**.

## 11. Interface words (box names and labels): candidates

None of these is decided. "Evidence" says where I saw the word used for this function; "none found" means I did not
find a source in this session (weak evidence of absence: search summaries could not show textbook feature lists).
PEP's own feature names (思考与讨论, 资料卡片, 科学史话, 练习与应用, 方法导引, 整理与提升, 研究与实践, all opened in PEP's
text) are a state textbook's branded rubrics and should not be reused, following CLAUDE.md rule 4 in spirit.

| English | Candidate | Alternatives | Evidence of use (opened unless marked) |
| --- | --- | --- | --- |
| Key idea | **要点** | 核心概念; 本节要点 | none found for a run-in label; 要点 is the ordinary word for "main point" (from memory) |
| Why it matters | **为什么学这一章** | 本章意义; 学习意义 | none found |
| Before you start | **预备知识** | 学前准备; 先修内容 | search summary only (预备知识 in course descriptions); from memory, common in textbook prefaces |
| Sections (opener list) | **本章内容** | 本章各节 | ZUST opens its chapter with "主要内容" and a list of numbered sections |
| Derivation | **推导** | 公式推导 | D2L exercise verb "推导出"; as a box name none found |
| Worked example | **例题** | 例 | PEP "【例题1】" (7), USTC "例题 1" (23), PKU "例题练习"; Nankai "例1：" |
| – Method | **思路** | 解题思路; 分析 | PKU "解题思路就只有那些" |
| – Answer (the worked solution) | **解** | 解答 | PEP "【解】", "解：" in PKU (3), ZUST (2), Nankai (2) |
| – Your turn | **试一试** | 练一练; 随堂练习 | none found in the opened sources (from memory, common in school books) |
| – Answer in brackets (Your turn) | **答案：** | 结果： | PEP closes examples with "答：…" (7) |
| Quick example | **小例** | 简例; 算一算 | none found |
| Common misconception | **常见误区** | 易错点; 常见错误认识 | search summaries only: 误区 and 迷思概念 in chemistry-education articles; 易错点 is school exam vocabulary (from memory) |
| In practice | **实际应用** | 应用实例; 学以致用 | none found as a box name (ordinary words) |
| A look back | **历史回顾** | 回顾 | none found; avoid PEP's 科学史话 |
| Math note, label "MATH" | **数学注释**, label **数学** | 数学提示 | none found |
| Practice and challenges | **练习与挑战** | 习题与挑战题 | D2L ends each section with "练习"; avoid PEP's 练习与应用; 习题 is the generic word for exercises |
| P / C item labels | keep **P10.4**, **C10.2** | 练 10.4 / 挑 10.2 | none; Latin labels avoid a new symbol set and match the English cross-references |
| (Concept), (Math skill) | **（概念）**, **（数学技能）** | （思考题） for Concept | 思考题 is the usual Chinese name for conceptual questions (search summary of a textbook description: "例题、练习题和思考题") |
| Chapter summary | **本章小结** | 小结 | D2L "小结" at the end of each section (opened); 本章小结 from memory, common |
| Solutions / Answers (back matter) | **习题解答** / **答案** | 解答 | USTC "第六章习题解答" (opened) |
| Try it (HTML) | **动手试试** | 试一试 (collides with Your turn) | none found |
| Long description (and data) | **长描述（及数据）** | 详细描述 | WCAG zh (W3C authorized translation) uses "长描述" ("视频的长描述", §5.2.2); "替代文本" for alt text |
| Contents | **目录** | | babel ini `contents = 目录`; universal |
| Figure, Table, Equation, Section, Chapter, Part | 图, 表, 式, 节, 第…章, 第…部分 | 公式 for 式 | babel ini (图, 表, 第 n 章, 第 n 部分); §5 sources |
| Index; Appendix | 索引; 附录 | | babel ini |
| Show answer / Show solution (HTML) | 显示答案 / 显示解答 | | none found (UI wording) |

Evidence strength: **weak–medium** (a few labels are well attested: 例题, 解, 目录, 长描述, 小结; most are plain
Chinese words proposed without a source).

## 12. What a native editor will expect that an English model gets wrong

- No italics on Han characters; emphasis by Hei or bold, not slant (§6c).
- No en dash for ranges: ～ (§3b); units and % repeated on both ends where the standard requires (15%～30%).
- Full-width punctuation throughout Chinese text, ASCII only inside math, numbers and Latin passages; no space before
  or after full-width marks (§4, §6b).
- No comma grouping in numbers (1,000 is wrong in science; GB 3101), and none of the English edition's thousands
  commas may survive a regrouping slip (§3a).
- “ ” outside, ‘ ’ inside; never 「」 (§4).
- Enumerations with 、 and 和, never an English serial comma (§4).
- 二 versus 两 for computed small numbers, 十亿 for billion, 万-based large numbers in prose (§3f; memory).
- Unit symbols, never Chinese unit symbols (千克, 摩) in a university text; never mixed ("km/小时") (§3d).
- Names of scientists: one consistent form per name, CNTERM transliteration or Latin, decided as a principle (§10).
- Long Latin words inside Chinese lines cannot hyphenate in the current setup (§6d): watch for overfull lines.
- Things the German and Spanish rounds found that apply here too (from their rule files): never two formulas or
  numbers side by side without a word between them; name operations, not their results (对式 (10.4) 两边取对数,
  Univ. Chem. "对式(1)取对数"); a word that is a value carries grammar (a classifier: 两个, 三种; from memory).

---

## Decisions for the decider (with recommendations)

| No. | Decision | Recommendation |
| --- | --- | --- |
| Z1 | Register | 我们 in running text; exercises, Your turn and Try it as bare imperatives (计算…, 解释…), no 你/您; 请 only for a gentle prompt |
| Z2 | Decimal marker | Point (GB 3101, GB/T 15835, every source; nothing to decide) |
| Z3 | Digit grouping | Thin space from five digits, decimals ungrouped (12 400, 0.0080), as the German and Spanish builds; PEP's four-digit and decimal grouping listed for the native reader. siunitx `group-separator` set explicitly (the babel ini says comma) |
| Z4 | Ranges | ～ (U+FF5E) instead of the en dash, with sign or unit repeated where GB/T 15835 §5.1.3 requires; check the glyph |
| Z5 | Product of units | Half-high dot, kJ·mol⁻¹ (Chinese practice, allowed by GB 3100), unless OS prefers the English space form for identical sources; test MathML speech of "⋅" |
| Z6 | °C | Keep °C (two characters) with a space; ℃ listed for the native reader |
| Z7 | Quotation marks and punctuation | “ ” / ‘ ’; full-width punctuation; 、 for enumerations; 。 as the period |
| Z8 | Cross-references | 式 (10.4), 图 10.4, 表 10.1, 10.4 节, 第 10 章 (Arabic), 例题 10.2, 推导 10.1; full-width colon after box labels |
| Z9 | Han–Latin spacing | Typed ordinary space between Han and Latin, digits, formulas and `\val`; none next to full-width punctuation; a checker rule enforces it |
| Z10 | Fonts | Noto Serif SC body, Noto Sans SC headings, labels and figure text, TeX Gyre Termes for Latin, TeX Gyre Termes Math for math |
| Z11 | Italic in Chinese | Never slant Han text. Misconception wording in Kai if OS approves LXGW WenKai GB (OFL); otherwise Noto Sans SC. HTML CSS likewise |
| Z12 | LaTeX setup | babel `provide=*` Chinese (installed ini, no download), Termes main font with a Noto Serif SC fallback, punctuation routed to the CJK font; tested PDF/UA-2 PASS with stand-in fonts. Not ctex (tagging: currently-incompatible) and not xeCJK (no XeTeX) |
| Z13 | LaTeXML | No babel in the HTML build; overlay `opchem-html-zh.tex` for captions and labels; post-processor sets `lang` |
| Z14 | Language tag | `zh-Hans` in PDF and HTML; NVDA, JAWS and VoiceOver test with one equation before the full run |
| Z15 | Field name and title | 物理化学 (CNTERM, all sources) |
| Z16 | Scientists' names | CNTERM transliteration with the Latin name once in parentheses at first use (阿伦尼乌斯（Arrhenius）), unless the native reader prefers Latin script as in university slides |
| Z17 | Term authority | CNTERM (化学名词 2016 first), read through the built-in browser; GB 3102.8 names as the standard; counted teaching usage decides conflicts, as in German and Spanish |
| Z18 | Box names | As in §11: 要点, 为什么学这一章, 预备知识, 本章内容, 推导, 例题 (思路 / 解 / 试一试 / 答案), 小例, 常见误区, 实际应用, 历史回顾, 数学注释 (数学), 练习与挑战 (P/C), （概念）, 本章小结, 长描述, 目录; all provisional, for the native reader |

**Pipeline items that are not style choices**: (1) shared punctuation (“ ” — … ：) prints in the Latin font under the
recommended font setup and needs a mapping in the preamble; (2) the misconception italics need a Chinese treatment
(Z11) before any section with a misconception box is built; (3) LaTeXML needs the overlay and `lang` post-processing
(Z13); (4) the term collectors must use the built-in browser for termonline.cn; (5) the Noto fonts are not downloaded
yet, and all tests here used SimSun and Microsoft YaHei as stand-ins.
