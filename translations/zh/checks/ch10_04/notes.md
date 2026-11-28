# Notes for OS: Chapter 10 opener and Section 10.4, simplified Chinese (ZH-T1, 2026-11-26)

Files: `translations/zh/src/ch10_opener.tex`, `ch10_04.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`;
`translations/zh/strings/ch10_04.py`. Source: English 2.1.1 (`book/src`, commit 8ae61457), 4,748 words by `wc -w`
(about 4,740 prose words without markup and math); Chinese 6,073 Han characters, 1.28 per English word (R38
guessed 1.5–1.8; the pilot measures it). Rules: `style_zh.md` 0.2, `termbase_zh_pilot.md` 0.2,
`strings_glossary_zh.md` 0.2. Every title is the R53 title; every figure string is the glossary §3 string.

## Build and gate (`build_zh.ps1 -Sections 10.4`, then `gate_zh.ps1`; second run 11:39–11:44)

- Print 1.7 min, 19 pages; HTML and gate about 3 min more. **GATE FAILED** on two checks only, neither from these
  sources: veraPDF PDF/UA-2 pass, PILOT mark pass, line check 783 lines 0 bad, axe 88 runs 0 violations, reflow 0
  fails, numbers 0 problems, digit groups 0, labels 0 of 21 differ.
- **English fallbacks 26** = 25 TODO entries of `strings_zh.py` (`NAMES`, `NUMBERED`, P/C letters, index words, one
  HTML word: the decider's or pipeline's) + **1 figure-text set**, caused by a **pipeline defect**:
  `compute/run_zh.py` (line 374) writes `build/compute/out/ch10_04_es.tex`, but `tools/make_wrappers.py` (lines
  188–192) reads `ch10_04_zh.tex`. So the Chinese alt texts, long descriptions and the two word values never reach
  the build: the PDF prints "在seven个标称温度" and "约为……的four倍", and the HTML keeps the English alt texts and
  long descriptions. **English left: 20 hits**, all those English long descriptions on `Ch10.S4.html`. One-word fix
  for the pipeline owner (rename to `_zh.tex` in run_zh.py, or read `_es.tex` in make_wrappers); not touched here
  (outside my files). The Chinese strings themselves pass `run_zh.py` (all placeholders used once, alt texts 34–54
  characters, 9 figure files, the TikZ profile).
- Fixed after the first run (my files): two hand ranges broke after the first number (195 / ～308 K, R33), now in
  `\mbox`; the C10.x list of six activation energies ran 66 pt into the margin (no break after 、 before a
  number), now `、\allowbreak`. Glossary deviation: the runner rejects `%` in long descriptions (a TeX special), so
  the Figure 1 scatter reads 百分之 #13 instead of #13% (R58c says %).
- **Pages looked at by eye** (110 dpi, pp. 11–16): no punctuation at line starts or ends that breaks R33; figure
  labels clean (Chinese axis titles, 气瓶 legend, 能垒顶部, no overlaps). Remaining typography for R57a: lines before
  a long unbreakable formula are stretched with visible letter-spacing (P10.24, P10.25, P10.30, the "第三种这类图"
  paragraph, the NO + O₃ line in "the other side"); several solutions are dense. The key idea and the misconception
  sentence print in Noto Sans SC as designed.

## Choices and doubts, most important first

1. **Box and feature names are not in the build yet.** `strings_zh.py` `NAMES` (例题, 推导, 常见误区, 实际应用, 要点,
   练一练 …) is still all TODO, so the build prints those labels in English and the gate counts them as fallbacks.
   They are not the translator's to fill (BUILD.md). The sources already use the glossary's step words
   `\step{思路}`, `\step{解}`, `\step{练一练}`; the third only gets its extra space once `NAMES["Your turn"]` is
   练一练.
2. **倍 sentences (R46), the native reader's first check.** Every "n times", "by a factor of", "n-fold" and
   "n times too fast" is written "是……的 n 倍" or "增大/加快到原来的 n 倍"; "a factor of 5.3 below" and "removed 5.3
   times more slowly" make the warm-air value the subject (In practice box); "changes 1/T less, by the factor
   1.16" became "室温附近的变化是较高温度下的 1.16 倍" (P10.x solution). Please have the native reader read these
   sentences first (grep 倍 in the four files).
3. **Activation energy against barrier height (trap 18).** The qualifiers are kept: "大致等于能垒顶部高出反应物的高度",
   "至少大致与其反应的能量变化一样大", "负活化能不可能是……能垒的高度". The first paragraph's "a single energy, the height of
   a barrier" has no qualifier in the English either, and none was added.
4. **Subscripts f and r** stay Latin (R50), explained once where E_a,f first appears: "下标 f 和 r 分别表示正反应和逆反应
   （取自英文 forward 和 reverse）". This is the one sentence the Chinese adds.
5. **Terms named once**: 阿伦尼乌斯公式（又称阿伦尼乌斯方程，Arrhenius equation）at the `\term`; 频率因子 is named because
   the English names it. Latin names once per chapter (R49): 范特霍夫（van 't Hoff） in the opener,
   麦克斯韦-玻尔兹曼（Maxwell–Boltzmann） in 10.4. Index keys are toneless pinyin without spaces
   (`\term[alunniwusigongshi]{阿伦尼乌斯公式}`), as style R58g writes them; make_wrappers' comment shows a spaced key
   ("huohua neng"), so the convention should be fixed once for the book.
6. **Ranges.** English "200–300 K" became 200～300 K with the unit once (R22), so one `\SI{\val{…}}{\kelvin}`
   became `\val{…}` (the NO + O₃ "recommended only between" range); the percent range keeps % on both ends.
   "Between a K and b K" in prose stays "在 a K 到 b K 之间" with both units, as R22 allows.
7. **"Answer without a calculation"** is 不经计算作答; "(Concept)" and "(Math skill)" are typed in the source as
   （概念题）and（数学技能）, as in English.
8. **One Chinese word inside math**: the P10.x solution's `\text{constant}` became `\text{常数}` (the English has
   the word in math; R52 says the book needs none). Check that it prints and is read correctly in HTML.
9. **Opener**, "We use …" became 本章用到…… (no 我们); 分离变量 kept as the term base writes it (a textbook may say
   分离变量法). English wording points that the Chinese resolved are in `english_issues.md` (5 items, none an
   error).
10. **Typography to look at** (R57a): see the build section above.
