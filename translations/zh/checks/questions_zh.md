# Questions on the simplified-Chinese pilot (questions_zh.md)

2026-11-26, from ZH-D, the decider (Claude Opus 5.5), after `termwork/research_norms.md` (ZH-N) and
`termwork/research_terms.md` (ZH-T, 281 rows) and a count of eponyms in `book/src`; updated the same day by ZH-R for
the 0.2 revision after ChatGPT's two reviews (`checks/review_rules_gpt_disposition.md`). Belongs to
`spec/style_zh.md` (rules, cited R n), `spec/termbase_zh_pilot.md` (terms) and `spec/strings_glossary_zh.md` (build
and figure words). Part A is for OS: only what a non-speaker can decide from evidence, each with options, one line of
evidence, a recommendation and how sure I am; the recommendation is in use until he decides. Part B is for the native
reader next week. Part C lists English wording that the translation had to interpret (R48).

## Summary

- **Rule file** (`style_zh.md` 0.2): 61 numbered rules, R0–R58 with R28a (protected strings) and R57a (typography at
  reading size) new in 0.2 (R44 in six parts, R58 in seven), and §0a, the authorities by edition. Every rule a native
  speaker could overturn is marked [native]; five wait on Part A below.
- **Term base 0.2**: 316 rows plus 20 traps. **Locked (approved; verified) 149** (162 in 0.1: 13 rows relabeled "not
  verified" under the 0.2 definition of "verified"); approved but not verified 102; **provisional 65** (52 for the
  native reader, 13 with no source). Item 2 decided by OS on 2026-11-26 (the half-high dot); the others are open.
- **Strings glossary 0.2**: every TODO of `strings_zh.py` filled (feature names, numbered forms, title, cover, PILOT
  sentence, HTML words), the shared and 10.4 figure strings, the constants page. Applied to `strings_zh.py` in 0.2:
  unit products `"space"` (provisional, item 2; `"dot"` since OS decided item 2 on 2026-11-26), ranges `"single"`, 第 10 章 and 10.4 节 with no-break spaces, the
  section-build title in Chinese order, part numerals, the one-line cover title, months as 11 月. The feature names,
  cover lines and PILOT sentence stay TODO in `strings_zh.py` until the translators' step (item 1).

## Part A. Decisions for OS (5)

**1. Approve the Chinese wording by its back-translation?** (PILOT sentence, translation line, title, subtitle, part
titles, chapter and section titles, feature names)
The tables with literal back-translations and the change of emphasis of each are in `style_zh.md` §7 (titles) and §9
(feature names); the PILOT sentence is R54. The PILOT sentence, which both the small-print page and the HTML start page
print:

> 这是一份试译稿：只翻译了书前部分和正文中的一节，由 Claude 智能体完成，尚未经母语为中文的读者审读。
>
> "This is a trial-translation draft: only the front matter and one section of the main text have been translated,
> done by Claude agents; it has not yet been read by a reader whose native language is Chinese."

The changes of emphasis worth your eye: the subtitle says "continuously updated, adaptable" for "living, adaptable";
Part II is "Chemical kinetics"; Chapter 10 is "Reaction rates and elementary reactions" (for "the steps behind them");
Your turn is "Practice a little" (练一练, which avoids the pronoun you); Quick example is "Small numerical example"
(小算例, chosen partly to stay clear of a possible Chinese rendering of Atkins's "Brief illustration", which I could
not check). Recommendation: approve; the native reader reads them for tone. Sure: medium (most names are plain Chinese
words with no source showing them as labels).

**2. Products of units: kJ mol⁻¹ (the English thin space) or kJ·mol⁻¹ (half-high dot)?** (every unit in the book; 54
hand-written unit expressions in Section 10.4 alone)
Options: (a) the English space everywhere; (b) the dot everywhere, which needs a build pass over the hand-written
units in math as well as the siunitx setting; (c) the dot only where siunitx prints (the pipeline's setting in 0.1).
Evidence: the Chinese standard GB 3100-1993 allows both; every Chinese source opened prints the dot (PEP mol·L⁻¹,
*大学化学* kJ·mol⁻¹), none the space; (c) prints both forms side by side in one paragraph of 10.4.
Recommendation: (a) for the pilot, and (b) for the full book if the native reader finds the space foreign; never (c).
Since 0.2 the pipeline is set to (a), provisionally. Sure: high that (c) is wrong; medium between (a) and (b).
**Decided by OS, 2026-11-26: (b), the half-high dot everywhere.** `strings_zh.NUMBERS["unit_product"] = "dot"`; one
switch reaches siunitx, the units typed by hand in math (the build inputs a copy of each source with `\cdot`) and the
figure and table texts (ZH-F3, `checks/pilot_fixes3.md`). Part B item 15 now asks only whether the dot reads well.

**3. Names of scientists: Chinese transliteration or Latin script?** (about 80 names, about 2,700 occurrences in the
book; in the pilot Arrhenius, Maxwell, Boltzmann, van 't Hoff)
Options: (a) the CNTERM transliteration inside established terms and for persons with a documented mainland form,
with the Latin name once per chapter in parentheses (阿伦尼乌斯（Arrhenius）公式); Latin script, provisionally, for
names whose Chinese form has not been researched yet; (b) Latin script for every name (阿伦尼乌斯 never appears:
"Arrhenius 公式"); (c) a transliteration for every name, coining where none is found.
Evidence: university slides write Arrhenius in Latin 72 times in 11 institutions, and in Chinese 72 times in four
spellings; CNTERM, the national standards, zh.wikipedia and the school textbook transliterate; a Peking University
deck writes "Maxwell（麦克斯韦）关系式". Most of the book's names were not researched in this pilot; even names that
look obscure can have a published mainland form (库普曼斯定理 in a 2021 university journal; 戴维孙 for Davisson in a
Tsinghua University Press text), so (a) means researching each chapter's names before it is translated.
Recommendation: (a), the rule R49. Sure: medium; the native reader may prefer (b), which is the simpler rule.

**4. The italic wrong idea in the Common misconception box: Hei (sans) face, or download a Kai face?** (one sentence
per misconception box, about one per section)
Options: (a) Noto Sans SC (Hei), already installed and working (Chinese has no italic, and Chinese textbooks mark text
with Hei); (b) download LXGW WenKai GB (SIL OFL 1.1, from its GitHub releases) for the Kai style that Chinese textbooks
use for quoted views.
Evidence: no Chinese source slants Han characters; the school textbook sets defined terms in Hei and activity texts in
Kai (font analysis by ZH-N); Kai would be the more native look but is one more font, untested with tagging.
Recommendation: (a) for the pilot; revisit if the native reader finds the Hei sentence too loud. Sure: medium.
(Either way, R55 0.2 requires that no Han character is slanted in HTML; the CSS for that is a pipeline item.)

**5. bar on the constants page and in the data** (the constants page in the pilot; every pressure in the book)
Options: (a) keep bar unchanged everywhere, add nothing; (b) keep bar and add one generated line on the constants page,
1 bar = 100 kPa, from the registry through the value layer (never typed, rule 1); (c) convert pressures to kPa (every
pressure value changes: excluded by rule 1).
Evidence: bar is not a legal unit in China (GB 3100-1993 lists it only in a remarks column with 1 bar = 10⁵ Pa), and
the standard pressure there is "usually chosen as 100 kPa" (GB/T 3102.8-1993 item 8-21); IUPAC accepts bar, and
students meet it in the literature. ChatGPT's research review prefers keeping bar with 1 bar = 100 kPa explained at
first use, which is (b) in substance.
Recommendation: (a) for the pilot; (b) for the full book if the native reader says students would stumble. Sure:
high on not converting; low on whether the note is needed.

## Part B. For the native reader (next week)

Ideally a physical chemist who teaches in mainland China; about two hours, with the English beside the Chinese. An
unprompted reading of whole passages (item 1) is worth more than agreeing to a list. Give them the term base with a
filter on "provisional (native)" (52 rows) and "provisional (no source)" (13), the style rules marked [native], and
these questions, in this order.

1. **A read of Section 10.4 and the preface as whole texts, at normal reading size**, for anything that sounds
   translated, old-fashioned, Taiwanese, school-like or misleading; then a comparison with the English for the
   scientific caveats (negative activation energy, Δ_rU° against Δ_rH°, the high-pressure-limit practice item, the
   qualifiers that relate E_a to a barrier). The German pilot's "Gipfel" was caught only by a native reader; term lists
   do not catch that kind of error.
2. **The section title 活化能与阿伦尼乌斯图**: is 阿伦尼乌斯图 a noun you would put in a title? 阿伦尼乌斯 (CNTERM) or
   阿仑尼乌斯 (as many courses write it)? And 阿伦尼乌斯**公式** (courses, 54 against 5) or **方程** (CNTERM,
   zh.wikipedia)?
3. **常数 or 常量** on the constants page: the term base follows GB per constant, so 阿伏加德罗常数, 玻尔兹曼常数 and
   摩尔气体常数 stand beside 普朗克常量, 里德伯常量 and 原子质量常量, under the title 物理常量. Natural, or would a chemistry
   student expect one word (and which)? Is 玻尔兹曼 (current) right against the GB's 玻耳兹曼?
4. **实际应用 for the box "In practice"**, and the other feature names (`style_zh.md` §9): do 为何重要, 预备知识, 本章各节,
   要点, 推导, 例题 with 思路 / 解 / 练一练, 小算例, 常见误区, 历史回顾, 数学 (数学注释), 练习与挑战 with P and C, （概念题）,
   （数学技能） read naturally in a university book? Does any of them match a known commercial textbook's feature name?
5. **Typography of the printed pilot and the HTML at reading size** (R57a): body and caption sizes, leading, the match
   of the Chinese and Latin faces in mixed lines, punctuation at line ends, the 2-em paragraph indent, the space
   between Chinese and Latin letters, digits and formulas; the misconception sentence in Hei (Part A item 4): does it
   read as the wrong idea, or too loud?
6. **Chinese speech of the math and the alt texts** (R58e; this machine has no Mandarin voice). Record: NVDA version,
   MathCAT version and its Language setting (NVDA 2026.1 offers Chinese only as zh-TW, and Automatic falls back to
   English), Windows version, browser and PDF reader, the Mandarin voice, whether the page language switched the
   voice. Then what was spoken for: a fraction (Eq. 10.x, E_a = RT² d ln k/dT), a negative exponent (s⁻¹), a chemical
   formula (OH + CH₄), the compound units cm³ molecule⁻¹ s⁻¹ and cm⁶ molecule⁻² s⁻¹ (is 六次方厘米每平方分子每秒
   understood?), a percentage, an English gloss in `\en{}`, and one complete long description. VoiceOver separately.
   Also: does `zh-Hans` behave differently from `zh-CN`?
7. **Energy profile and its axis**: 能量剖面图 (chosen; the English says "energy", not potential energy), 势能剖面图, or
   another name? Is the axis 反应进程 right, and is 能垒顶部 the natural label for the top of the barrier?
8. **热力学能 or 内能** in an undergraduate physical chemistry book today (热力学能 chosen, 内能 named once)?
9. **Local activation energy** (E_a = RT² d ln k/dT at one temperature): is 局部活化能 understandable, or is there a
   usual name?
10. **The Chapter 10 title** 反应速率与基元反应 ("Reaction rates and elementary reactions" for "Reaction rates and the
    steps behind them"): right scope?
11. **Radicals in context**: 羟自由基 (CNTERM, chosen), 羟基自由基, or OH 自由基 in running text? For NO₃, 三氧化氮 or
    NO₃ 自由基 (used by a PKU atmospheric group, which also writes 硝酸根自由基; never 硝酸根 alone, the ion)? In the
    practice item on N₂O₅ ⇌ NO₂ + NO₃, is the reverse step 缔合 (chosen) or 复合 (radical recombination)?
12. **The slow step and the rate-determining step**: 慢步骤 for 10.4's "slow step"; 速控步 (chosen) or 决速步 for the
    rate-determining step?
13. **Climate and air-quality models**: 气候模式 (chosen, meteorology usage) or 气候模型?
14. **Numbers**: groups from five digits with decimals ungrouped (12 400; 1721; 0.0080), or the school form from four
    digits and in decimals (6 398; 0.008 0)? °C or ℃? Ranges 200～300 K with the unit once?
15. **Units**: kJ·mol⁻¹ with the half-high dot (OS decided Part A item 2 for the dot, 2026-11-26): does it read well
    in the text and the figures? "molecule" kept in Latin inside units (cm³·molecule⁻¹·s⁻¹)?
16. **Cross-references**: 式 (10.4), 图 10.4, 10.4 节 (or 第 10.4 节?), 第 10 章 with Arabic numerals, 第二部分 for parts;
    may a sentence begin with 式 (10.4)?
17. **Names** (Part A item 3): transliteration with the Latin name once, or Latin only? And the English term once in
    parentheses at every defined term (活化能（activation energy）): helpful or cluttered?
18. **Subscripts**: f and r kept for forward and reverse (E_a,f, k_r), explained once; would students expect k₊/k₋ or
    k₁/k₋₁?
19. **Terms with no source** that are real terms (not ordinary phrases): 流动管 (flow tube), 高压极限, 标称温度, 经评估的
    (evaluated data or expressions), 温度倒数 (axis), 摩尔蒸发焓 (or 汽化焓), 普通化学 for the first-year course, 斑图
    (patterns, the authors page), 重排 (WCAG reflow), 数据登记库 (the data registry), 气瓶 for the gas canister.
20. **倍 sentences and the scatter sentence**: the rules avoid 增加了 n 倍 and 减少 n 倍 and turn "a factor of n below"
    into "B 是 A 的 n 倍" (R46). Is that how a careful Chinese editor would want it, or is 增加了 n 倍 now read as "to n
    times"? Does 换算为 k 值时，各测量值相对拟合值的偏差约为 x% (Figure 1's long description) read clearly?

Items 21–28 are wording suggestions from ChatGPT's review of the built pilot (`checks/review_pilot_gpt.md`, ZH-09 to
ZH-14 and two notes), added by ZH-F2 on 2026-11-26 and not applied: the native reader chooses. Each gives the current
form and the suggested one; keep or replace, or write a third.

21. **Preface, first sentence** (ZH-09; `src/frontmatter_preface.tex`). Now: 以多快的速度到达终点 … 分子在这一过程中在做什么.
    Suggested: 多快能达到最终状态 … 分子在这一过程中如何变化 (the reviewer warns against 平衡态, which narrows the claim).
    Does the current form keep too much of the English journey picture?
22. **Opening of 10.4** (ZH-10; `src/ch10_04.tex`, line 12). Now: 速率常数随温度的变化远比分子速率的变化陡峭. Suggested:
    温度升高时，速率常数的相对增幅远大于分子平均速率的相对增幅。 The comparison must stay relative and about molecular
    speed, not reaction rate. Is 变化陡峭 a graph word moved onto a quantity?
23. **Key idea and its copy in the summary** (ZH-11; `src/ch10_04.tex`, line 5). Now: 速率常数常随温度按
    k = A exp(−E_a/(RT)) 升高，因此…… Suggested: 速率常数通常随温度升高而增大，其温度依赖关系可用 k = … 表示。因此，……
    (keep 通常 and the equation; apply to both copies). Is the current sentence smooth enough with the formula inside?
24. **两温度形式的式 (10.21)** (ZH-12; `src/ch10_04.tex`, line 176; also "for OS" 3 of the language check). Now: 两温度形式的式
    (10.21) 还告诉我们，一定幅度的升温能使反应加快多少. Suggested: 式 (10.21) 给出了两个温度下速率常数之间的关系，也说明了一定幅度的
    升温能使反应加快多少。 The reviewer found 定积分式 for this relation in one university's course notes (South China
    Normal University), one source only. Coined label, descriptive sentence, or 定积分式?
25. **Application box** (ZH-13; `src/ch10_04.tex`, line 369). Now: ……并在每个气块的温度下使用它. Suggested:
    ……并根据每个气块的温度求取相应的 k 值. Does 使用它 dangle?
26. **Note to instructors** (ZH-14; `src/frontmatter_instructors.tex`, line 50). Now: 要让一个人担任做决定的编辑.
    Suggested: 应由人类编辑作出最终决定. The point to keep: a human makes the editorial decisions.
27. **Parallel pathways** (review, "Language" section; `src/ch10_04.tex`, lines 342–343). Now one long sentence:
    这时它们的速率常数相加，能垒较高的路径在低温下可以忽略，升温时其速率常数却增长得更快，如果它的 A 更大，最终会占主导地位。
    The reviewer suggests two sentences; the larger-A condition and "its rate constant grows", not "the pathway grows",
    must survive. Split it?
28. **NO + O₂ minimum** (review, "Scientific cross-checks"; `src/ch10_04.tex`, line 359). Now: 在 600 K 附近，速率常数经过一个
    极小值后又重新增大. The evaluated expression holds only to 600 K; the minimum comes from wider-range measurements. The
    reviewer suggests opening with 更宽温度范围的测量表明……. The English says the same as the Chinese, so a change here
    is also a candidate for the English 2.2 list (orchestrator); the native reader says whether the Chinese needs it
    anyway.

Items 29–35 come from a reading of the built pilot by Perplexity that OS pasted on 2026-11-26, added by ZH-F3 the
same day and not applied: the native reader chooses. Two of its claims were checked and are false, so they have no
entry: there is no raw LaTeX in the PDF's text layer (the extracted text holds no $ and no \text), and "(P10.28)" is
the English book's own reference to a practice item.

29. **温度依赖关系 or 温度依赖性** (`src/ch10_04.tex`, line 19: 由此得到的温度依赖关系可以用……). Which is the usual
    physical chemistry noun for "temperature dependence"? Item 23's suggested key idea uses 温度依赖关系 too.
30. **不加权 or 未加权** least-squares fit (`src/ch10_04.tex`, lines 59 and 87: 不加权最小二乘拟合). Which is the
    usual form in Chinese data-analysis texts?
31. **The T → ∞ sentence** (`src/ch10_04.tex`, line 32): 当 T→∞ 时，指数趋于零，指数函数的值趋于 1，k 趋于 A. It is
    correct (指数 is the exponent −E_a/(RT), 指数函数 the value of exp), but the two words sit side by side and are easy
    to misread. Would 指数项中的 −E_a/(RT) 趋于零 or another wording read more safely?
32. **两者合起来可使 ln(k₂/k₁) 的值改变约 x%** (`src/ch10_04.tex`, line 162; the wording of E8 of the language
    check) reads stiffly. A smoother form that keeps "the two uncertainties together can shift ln(k₂/k₁) by about x%"?
33. **章审读者 or 全章审读者** for the chapter reviewer (`src/frontmatter_preface.tex`, line 48;
    `src/frontmatter_instructors.tex`, line 41). Is 章审读者 understood as one who reads a whole chapter?
34. **The long preface sentences**: the 目标 paragraph (`src/frontmatter_preface.tex`, lines 20–26: three goals, each
    with long sentences) and the workflow paragraph (lines 45–49: 首先 … 然后 … 随后 … 最后). Split any of them?
35. **Register of the people and agents**: 智能体 (agent), 撰写者 (writer), 检查者 (checker), 编辑 (editor) and
    章审读者 in the preface and the note to instructors mix a technical word, plain role words and a profession.
    Is the mix acceptable, or should the roles read as one set (for example all 智能体 roles named alike)?

## Part C. English wording the translation interprets (R48; for the English candidate list, not fixed in Chinese)

1. **"about #21 times above the line"** (long description of the figure `fig-ch10-arr-curved`, `s104-fig2-long` in
   `book/compute/ch10/ch10_04.py`): on a logarithmic axis, "times above" can be read as a distance in ln k. The
   Chinese states the meaning the section supports, that the measured k is about #21 times the k of the line (as the
   Spanish edition did). Flag: "source wording?".

No suspected source error was found while writing the rules; the translator and the fidelity checker report any under
R48.
