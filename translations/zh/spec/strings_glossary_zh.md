# Fixed Chinese words of the build and of the figures (strings_glossary_zh.md)

Version 0.2 (2026-11-26), by ZH-D (the decider), revised by ZH-R: the Figure 1 scatter sentence and its phrase-kit
entry (review ZH-05); the settings of §1a, §1c and §1d marked where `strings_zh.py` now applies them. Companion to `spec/style_zh.md` (R n) and `spec/termbase_zh_pilot.md`.

**Rows changed for `style_zh.md` 0.3 (rerun 2, ZH-W2, 2026-12-01):** Your turn 练习 (was 练一练) and the step
word 分析 (was 思路) and item label （思考题） (was （概念题）), §9; the canisters 钢瓶 (was 气瓶), R42; the top of
the barrier 能垒的最高点 (was 能垒顶部), R39a item 8; §3 brought into line with the rewritten `strings/ch10_04.py`
(alt texts, long descriptions, two figure labels and three CSV heads, register R39a and §11); two phrase-kit
rows (§5: the coldest and warmest points, R39a item 2; the top scale). Old → new: `checks/rerun2/rewrite_notes_W2.md`.
It fills the TODO entries of the pipeline's string table `translations/zh/strings_zh.py` (written by ZH-P) and gives
the words for `strings/common.py` and `strings/ch10_04.py`, so that every word the build or a figure prints matches
the term base. Where this file and a term-base row disagree, the term base wins and this file is corrected. The
pipeline agent copies the values; this file is not read by code.

Status: **approved** = copies an approved term-base row or a decided rule; **provisional** = the decider's wording,
not checked against a source; **[native]** = on the native reader's list. Nothing here is decided by OS.

## 0. Mechanics (as in Spanish)

- Templates use `#0`, `#1`, … for the English numbers in order; each placeholder exactly once; no typed digit (R1).
  A count that the English writes as a word ("fourteen", "seven") becomes a Chinese numeral (十四, 七) with its measure
  word (R24); that is a word, not a typed number.
- Chinese text inside figures and CSV heads uses full-width punctuation (，：（）); math, units and numbers keep ASCII.
- Units in figure labels and CSV heads keep the English symbols, including "molecule" (R19); spoken in words only in
  alt texts and long descriptions (style R58c, term base §E).
- One ordinary space between Han characters and a Latin word, digit, placeholder or `$…$` (R32), none next to
  full-width punctuation.
- Chinese labels are shorter than English ones; check each PNG preview for size and position anyway (the German build
  found 16 label overlaps).

## 1. `strings_zh.py`: the build's own words

### 1a. Settings (confirming or changing ZH-P's proposals)

| Key | Value | Rule | Status |
| --- | --- | --- | --- |
| `LANG_PDF`, `LANG_HTML` | `zh-Hans` (ZH-P's value, confirmed) | R58e | approved; [native] screen-reader test |
| `NUMBERS["group_min"]` | `5` (confirmed) | R16 | approved; [native] |
| `NUMBERS["group_decimals"]` | `False` (confirmed; `sisetup()` writes `group-digits=integer`, checked in the smoke test with 8.314462618 and 12345.67890) | R16 | approved; [native] |
| `NUMBERS["unit_product"]` | **`"dot"`** (OS decided item 2, 2026-11-26; `"space"` in 0.2): one switch for siunitx, the units typed by hand in math and the figure and table texts (`strings_zh.tex_unit_products`, `text_unit_products`; ZH-F3) | R18 | approved (OS) |
| `NUMBERS["range_phrase"]` | `"～"` (U+FF5E, confirmed) | R22 | approved |
| `NUMBERS["range_units"]` | **`"single"`** (change from `"repeat"`): typed ranges carry the unit once at the end, a～b K | R22 | approved; [native]; applied 0.2 |
| `NUMBERS` for percent ranges | `\SIrange` with %: the sign on both ends (5%～8%); siunitx does this for `%` only with `range-units=repeat`, so the overlay sets it per unit if a percent range ever appears (none in the pilot) | R22 | approved |

### 1b. Feature names (`NAMES`)

| Key (English) | Chinese | Back-translation | Status |
| --- | --- | --- | --- |
| Derivation | 推导 | Derivation | provisional [native] |
| Example | 例题 | Example problem | approved |
| Quick example | 小算例 | Small numerical example | provisional [native] |
| Common misconception | 常见误区 | Common misconception | provisional [native] |
| In practice | 实际应用 | Practical application | provisional [native] |
| A look back | 历史回顾 | Historical review | provisional [native] |
| Math (run-in label) | 数学 | Mathematics | provisional [native] |
| Key idea | 要点 | Main point | provisional [native] |
| Why it matters | 本章导读 | Chapter guide (was 为何重要; changed 2026-12-01 after a native chemist's reading of pilot 2) | provisional [native] |
| Before you start | 预备知识 | Preparatory knowledge | provisional [native] |
| Sections (opener field) | 本章各节 | The sections of this chapter | provisional [native] |
| Chapter summary | 本章小结 | Brief summary of this chapter | provisional [native] |
| Practice and challenges | 练习与挑战 | Practice and challenges | provisional [native] |
| Your turn (the third `\step` word) | 练习 (0.3; was 练一练) | Exercise | provisional [native] |
| Try it in the web edition | 在线版中可动手试试 | In the online edition you can try it hands-on | provisional [native] |
| Try it | 动手试试 | Try it hands-on | provisional [native] |
| Solutions | 解答 | Solutions | provisional [native] |
| Run LaTeX again | 请重新运行 LaTeX | Please run LaTeX again | provisional (a build message, never in a finished PDF) |
| Figure; Table; Contents; Index | 图; 表; 目录; 索引 (ZH-P's, confirmed) | Figure; Table; Contents; Index | approved |
| Part | 部分, printed 第二部分 (see 1d) | Part | approved; [native] |
| Back matter | 书后部分 | The part after the text | provisional [native] (not 附录, which is "appendix") |
| Semester (if the book build needs it) | 学期, printed 第一学期 / 第二学期 | Semester | provisional |

The worked example's other two `\step` words are the translators': **分析** (Method; 0.3, was 思路) and **解** (Answer).
The bracketed answer of Your turn is written ［答案：……］ with full-width square brackets. The item labels of the
practice items are the translators' too: **（思考题）** (Concept; 0.3, was （概念题）) and **（数学技能）** (Math skill).

### 1c. Numbered forms (`NUMBERED`), with no-break spaces (U+00A0) where R32 puts a space

Chapter and Section applied in `strings_zh.py` 0.2 (written as `~` in TeX); Derivation and Example wait with the
feature names (OS item 1).

| Key | (prefix, suffix) | Prints | Status |
| --- | --- | --- | --- |
| Chapter | ("第 ", " 章") (change: ZH-P had no spaces) | 第 10 章 | approved |
| Section | ("", " 节") (change: ZH-P had 第10.4节) | 10.4 节 | approved; [native] (第 10.4 节 is also seen) |
| Derivation | ("推导 ", "") | 推导 10.1 | provisional [native] |
| Example | ("例题 ", "") | 例题 10.2 | approved |

A box title prints label, number, full-width colon, title: 例题 10.2：由两个温度求活化能 (R35), with no space after the
colon and a break penalty after it.

### 1d. Other entries

| Key | Value | Status |
| --- | --- | --- |
| `PRACTICE_LETTER`, `CHALLENGE_LETTER` | `"P"`, `"C"` (Latin letters kept; style §9) | provisional [native] |
| Part numerals (new, for "Part II" → 第二部分) | I 一, II 二, III 三, IV 四, V 五 (`PART_NUMERALS`, `part_label()`, applied 0.2; no part page in the pilot) | approved; [native] |
| `INDEX_SYMBOLS`, `INDEX_NUMBERS` | 符号, 数字 | provisional |
| `TITLE` | 物理化学 | approved |
| `BOOK_TITLE` | 物理化学：持续更新、可改编的教科书 | provisional [native] |
| `BUILD_TITLE_WORDS` | section 节, sections 节, pilot 试译版; the PDF title of a section build reads **物理化学：10.4 节（试译版）** (Chinese order: `build_title()` puts the number before 节, with full-width punctuation; for several sections 10.4、14.1 节; applied 0.2 with `TITLE`) | provisional (OS item 1) |
| `COVER_LINES` | title1 物理化学; title2 `""` (the Chinese title is one line; applied 0.2: an empty string, not `None`, which the gate counts as TODO); subtitle 持续更新、可改编的教科书; started 由 Oliver Steinbock 发起 | provisional [native] |
| `COVER_ALT` | 白色背景上的模拟化学波：金色条带渐变为红色，每条都有细细的深色边缘，在右下方卷成一个正在破裂的螺旋波，左下方还有一些较小的碎片。 (back-translation: Simulated chemical waves on a white background: gold bands shading to red, each with a thin dark edge, curl into a breaking spiral wave at the lower right, with some smaller fragments at the lower left.) | provisional |
| `COVER_WORDS` | Cover 封面; Cover verso 封面背面 | provisional |
| `PILOT_MARK` | `PILOT` (OS's word, decorative, unchanged) | approved |
| `PILOT_SENTENCE` | 这是一份试译稿：只翻译了书前部分和正文中的一节，由 Claude 智能体完成，尚未经母语为中文的读者审读。 | provisional; OS item 1 |
| `PILOT_SENTENCE_EN` (for OS, not printed) | This is a trial-translation draft: only the front matter and one section of the main text have been translated, done by Claude agents; it has not yet been read by a reader whose native language is Chinese. | – |
| Translation line on the small-print page (in `src/frontmatter_copyright.tex`, the translator's) | 本书为英文版第 \opchemversion{} 版的简体中文译本。 | provisional; OS item 1 |
| Version line of the title page | 第 \opchemversion{} 版，2026 年 11 月 (the year and month from `\opchemdate` through a month table, below) | provisional |
| Month table for dates (R26) | January 1 月 … November 11 月, December 12 月; a date reads 2026 年 11 月 (year first). `strings/common.py` `MONTHS` had 十一月 (Chinese numerals); since 0.2 it has the Arabic form 11 月 with no-break spaces in the date templates (2026 年 11 月 26 日), and the typed-number check skips these month words | approved; [native] |

### 1e. HTML interface words (`HTML_UI`, `HTML_UI_RE`, the binding's words)

ZH-P's proposals are confirmed except where a change is given.

| English (as written by the build) | Chinese | Status |
| --- | --- | --- |
| Book contents (aria-label, summary) | 全书目录 | approved |
| Previous and next (top) / (bottom) | 上一页和下一页（顶部） / （底部） | approved |
| Up: / Previous: / Next: | 上一级： / 上一页： / 下一页： | approved |
| Contents (aria-label) | 目录 | approved |
| Long description and data / Long description | 详细描述和数据 / 详细描述 | approved |
| Data plotted in the figure, file … | 图中数据，文件 … | approved |
| Data plotted in the figure (… download as CSV) | 图中数据（…下载 CSV 文件） | approved |
| title="Solution of P10.4" | **title="解答：P10.4"** (Chinese puts the item after the word; a prefix replacement cannot reorder) | provisional |
| , wide figure (scrolls sideways on a narrow screen) | ，宽图（在窄屏上可横向滚动） | approved |
| see also / see (index) | 另见 / 见 | approved |
| opener labels "Why it matters." "Sections." "Before you start." | 本章导读： / 本章各节： / 预备知识： (full-width colon for the English period, R35) | provisional |
| keyidea-label "Key idea" | 要点 | provisional |
| ">Derivation&nbsp;", ">Example&nbsp;" (box titles) | ">推导&nbsp;", ">例题&nbsp;" | provisional |
| title="In Derivation 10.1 …", title="In Example …", title="In …" (LaTeXML tooltips) | title="位于推导 10.1 …", title="位于例题 …", title="位于 …" | provisional |
| visually-hidden "Chapter 10: " | 第 10 章： | approved |
| Chapter 10 (page titles, breadcrumbs) | 第 10 章 (no-break spaces) | approved |
| Part II | 第二部分 (table 1d) | approved |
| Back matter | 书后部分 | provisional |
| PILOT start-page sentence | the `PILOT_SENTENCE` above, as a paragraph | provisional; OS item 1 |

## 2. `strings/common.py`: labels shared by many sections

Pattern for axis titles: quantity name, one space, symbol/unit, no comma (R58a) **[native]**.

| English (as matplotlib receives it) | Chinese | Status |
| --- | --- | --- |
| Temperature, $T$/K | 温度 $T$/K | approved |
| Temperature, $T$/K (logarithmic scale) | 温度 $T$/K（对数坐标） | provisional |
| Pressure, $p$/bar | 压力 $p$/bar | approved (标准压力, trap 17) |
| Volume, $V$/L | 体积 $V$/L | approved |
| Molar volume, $V_\mathrm{m}$/(L mol$^{-1}$) | 摩尔体积 $V_\mathrm{m}$/(L mol$^{-1}$) | approved |
| Compression factor, $Z$ | 压缩因子 $Z$ | provisional (no term-base row yet; memory) |
| Equilibrium constant, ln $K$ | 平衡常数 ln $K$ | approved |
| Time, $t$/s; Time, $t$/h | 时间 $t$/s; 时间 $t$/h | approved |

| CSV head (Unicode) | Chinese | Status |
| --- | --- | --- |
| Temperature/K | 温度/K | approved |
| Pressure/bar | 压力/bar | approved |
| Volume/L | 体积/L | approved |
| Time/s; Time/h | 时间/s; 时间/h | approved |

Number words (`NUMBER_WORDS`): ZH-P's table (零 … 二十) is right for counts; before a measure word or 倍, "two" is 两,
which the section module writes (R24).

## 3. `strings/ch10_04.py`: Section 10.4

### 3a. Figure texts (`FIG`)

| English | Chinese | Status |
| --- | --- | --- |
| least-squares line | 最小二乘拟合直线 | approved |
| circles: canister A\nsquares: canister B | 圆圈：钢瓶 A\n方块：钢瓶 B | provisional [native] (钢瓶, R42) |
| Inverse temperature, #0 K/$T$ | 温度倒数 #0 K/$T$ | provisional [native] |
| Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)] | 速率常数\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)] | approved |
| Temperature, $T$/K | 温度 $T$/K (common.py) | approved |
| measured, #0 K | 测量值，#0 K | approved |
| three-parameter\nexpression | 三参数\n表达式 | approved |
| Arrhenius line,\nextended | 阿伦尼乌斯直线\n及其延长线 (0.3; was （延长）) | provisional |
| range of\nthe line | 直线的\n温度范围 | provisional |

### 3b. CSV heads (`CSV`)

| English | Chinese | Status |
| --- | --- | --- |
| Temperature/K | 温度/K (common.py) | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended | ln[k/(cm³ molecule⁻¹ s⁻¹)]，三参数表达式（#0～#1 K），含延长部分 (0.3; was 延长) | provisional |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended | ln[k/(cm³ molecule⁻¹ s⁻¹)]，阿伦尼乌斯直线（#0～#1 K），含延长线 (0.3; was 延长) | provisional |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured | ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值 | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar | ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值，误差棒下端 | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar | ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值，误差棒上端 | approved |
| Local activation energy/(kJ mol⁻¹), three-parameter | 局部活化能/(kJ mol⁻¹)，三参数表达式 | provisional [native] |
| Canister | 钢瓶 (0.3, R42; was 气瓶) | provisional [native] |
| k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured | k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)，测量值 | approved |
| Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹) | k 的不确定度/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹) | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line | ln[k/(cm³ molecule⁻¹ s⁻¹)]，最小二乘拟合直线 | approved |

### 3c. Word values and alt texts (`VALUES`)

| Key | Chinese | Note | Status |
| --- | --- | --- | --- |
| s104-b-nT ("seven", 10.4 line 74) | 七 | the translator writes the measure word: 七个标称温度 | approved |
| s104-e4-ratio ("four", solutions line 74–75) | 四 | "about four times as steeply" → 约四倍 (R46: 是……的四倍) | approved |
| s104-fig1-alt | 羟自由基与甲烷反应 ln k 与 1/T 的关系图：十四个测得的数据点分布在一直线附近，由直线的斜率可求得活化能。 | 57 characters (0.3); back-translation: "Graph of ln k against 1/T for the hydroxyl radical + methane reaction: fourteen measured data points lie near a straight line; the activation energy is found from its slope." | provisional |
| s104-fig2-alt | 羟自由基与甲烷反应 ln k 与 1/T 的关系图（#0 到 #1 开尔文）：经评估的曲线向上弯曲，远高于直线的延长线。 | back-translation: "Graph of ln k against 1/T … (#0 to #1 K): the evaluated curve bends upward, far above the extension of the straight line." | provisional |
| s104-fig3-alt | 能量剖面示意图：能量由反应物升高，越过能垒后降至产物，产物的能量高于反应物。 | back-translation: "Schematic energy profile: the energy rises from the reactants, crosses the barrier, and falls to the products; the products lie higher in energy than the reactants." | provisional |

### 3d. Long descriptions (proposals; each placeholder once, checked by the decider by hand; the runner checks again)

**s104-fig1-long** (#0–#13):

> 横轴为温度倒数，即 #0 开尔文除以 T，范围从 #1 到 #2；顶部的刻度标出对应的温度，从 #3 到 #4 开尔文。纵轴为羟自由基与甲烷反应的速率常数 k（单位为立方厘米每分子每秒）的自然对数，范围从 #5 到 #6。图中有十四个测得的数据点，七个所用的甲烷取自钢瓶 A（空心大圆圈），七个取自钢瓶 B（空心小方块），分布在 #7 到 #8 开尔文之间的七个标称温度下，每个数据点都带有一条短的竖直误差棒。各数据点沿一条最小二乘拟合直线分布，该直线由温度最低的数据点（右侧）处的 #9 升高到温度最高的数据点（左侧）处的 #10，斜率为每单位横轴刻度 #11，即 #12 开尔文。换算为 k 值时，各测量值相对拟合值的偏差约为 #13%。

**s104-fig2-long** (#0–#21):

> 横轴为温度倒数，即 #0 开尔文除以 T，范围从 #1 到 #2；顶部的刻度标出 #3、#4、#5 和 #6 开尔文。纵轴为羟自由基与甲烷反应的速率常数 k（单位为立方厘米每分子每秒）的自然对数，范围从 #7 到 #8。阴影带标出 #9 到 #10 开尔文，即经评估的阿伦尼乌斯表达式的温度范围。该表达式对应的直线（虚线）由 #12 开尔文时的 #11 延伸到 #14 开尔文时的 #13。三参数表达式（实线）由 #15 到 #16 开尔文之间的测量值拟合得到，图中画到了这一范围之外；该曲线在阴影带内与直线基本重合，温度较高时向上弯曲，位于直线上方，在 #18 开尔文时达到 #17。#19 开尔文时有一个测得的数据点（空心方块，带误差棒），位于 #20，落在曲线上，其 k 值约为直线上对应值的 #21 倍。

Note: the English ends "about #21 times above the line"; on a logarithmic axis that is a ratio of k values, which the
Chinese states (as the Spanish did); "source wording?" listed in `checks/questions_zh.md` Part C.

**s104-fig3-long** (no numbers):

> 纵轴为能量，向上增大；横轴为反应进程；两者均无刻度。左侧的水平线表示反应物。曲线陡然上升到唯一的一个平滑最高点，标注为“能垒的最高点”，然后下降到右侧表示产物的水平线，该水平线的高度略超过一半。左侧的双向箭头从反应物水平线延伸到最高点，表示正反应活化能。右侧的第二个箭头从产物水平线延伸到最高点，表示逆反应活化能。最右侧的第三个箭头从反应物水平线（以点线延长）延伸到产物水平线，标注为两个活化能之差。

The level of a line in an energy profile is 水平线, never 能级 (a quantized energy level; term base §B).

### 3e. TikZ labels (`TIKZ["ch10_04_profile"]`)

| English | Chinese | Status |
| --- | --- | --- |
| {Energy} | {能量} | approved |
| {Progress of the reaction} | {反应进程} | approved (trap 1) |
| {reactants} | {反应物} | approved |
| {products} | {产物} | approved |
| {top of the barrier} | {能垒的最高点} (0.3, R39a item 8; was {能垒顶部}) | approved |
| {$E_\mathrm{a,f}$}, {$E_\mathrm{a,r}$}, {$E_\mathrm{a,f}-E_\mathrm{a,r}$} | unchanged (R50: f and r stay); identity entries, or list them in `TIKZ_KEEP` | approved |

## 4. The constants page (generated; the Chinese generator's words)

| English | Chinese | Status |
| --- | --- | --- |
| Physical constants (title, running head, contents line) | 物理常量 | provisional [native] (trap 2) |
| Each row reads as an equation: k_B/(10⁻²³ J K⁻¹)=1.381 means k_B = 1.381×10⁻²³ J K⁻¹. | 每一行都可以读作一个等式：k_B/(10⁻²³ J K⁻¹) = 1.381 表示 k_B = 1.381×10⁻²³ J K⁻¹。 (numbers from the generator, as in English) | provisional |
| The relative uncertainty is the estimated uncertainty divided by the value of the constant, using values recommended by CODATA. | 相对不确定度是估计的不确定度除以该常量的值；数值采用 CODATA 推荐值。 | provisional |
| Constants / Combinations at T = 298.15 K / Conversions (subheadings) | 常量 / T = 298.15 K 时的组合量 / 换算 | provisional |
| Column heads | 常量（组合量，换算） / 量/单位 / CODATA 2022 值（完整值） / 相对不确定度 / 本书取值 | provisional |
| exact | 准确值 | approved |
| Row names | term base §D, one row each | as there |
| Table note: The text uses the values in the last column and carries more digits only inside a calculation that needs them. An exact value has no uncertainty; an ellipsis means that its digits continue. | 正文使用最后一列的数值，只在需要更多位数的计算中才保留更多位。准确值没有不确定度；省略号表示其后还有数字。 | provisional |

## 5. Phrase kit for alt texts and long descriptions (R46, R58)

| English | Chinese |
| --- | --- |
| The horizontal axis is …; the vertical axis is … | 横轴为……；纵轴为…… |
| from a to b (one quantity) | 从 a 到 b; 范围从 a 到 b |
| a scale along the top gives / marks | 顶部的刻度标出 (the temperature itself: 对应的温度) |
| #0 kelvin divided by T | #0 开尔文除以 T |
| the natural logarithm of … in cubic centimeters per molecule per second | ……（单位为立方厘米每分子每秒）的自然对数 |
| large open circles; small open squares; open square | 空心大圆圈; 空心小方块; 空心方块 |
| error bar; with an error bar | 误差棒; 带误差棒 |
| solid curve; dashed line; dotted line; shaded band | 实线; 虚线; 点线; 阴影带 |
| two-headed arrow | 双向箭头 |
| rises from y₁ at the coldest point to y₂ at the warmest | 由温度最低的数据点处的 y₁ 升高到温度最高的数据点处的 y₂ (0.3, R39a item 2; was 从最冷的点处的 y₁ 升到最热的点处的 y₂) |
| runs from y₁ at T₁ kelvin to y₂ at T₂ kelvin | 由 T₁ 开尔文时的 y₁ 延伸到 T₂ 开尔文时的 y₂ (direction-neutral; 升到 or 降到 only where the English says rises or falls; R46) |
| reaching y at T kelvin | 在 T 开尔文时达到 y |
| per unit of the axis | 每单位横轴刻度 |
| scatter about the line by about x percent in k (ln k axis) | 换算为 k 值时，各测量值相对拟合值的偏差约为 x% (never 偏离直线约为 k 的 x%, which reads as a distance on the ln k axis) |
| labeled … | 标注为“……” |
| schematic, no scale | 示意图，无刻度 |
