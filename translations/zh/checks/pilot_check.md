# Chinese pilot: language and fidelity check of the Chapter 10 opener, Section 10.4 and the front matter

Checker: ZH-K, a fresh agent (Claude Opus 5.5, `claude-opus-5-5`); did not translate. 2026-11-26, 12:17 ET. Role
model `translations/es/agents/checker_es.md` (scope, classes, severities, format), applied with the Chinese files. I
flag; I do not edit. Not native: every judgment of Chinese usage below is from memory, not verified, unless it cites
a rule file.

**Read in full:** `translations/pilots/BRIEF.md`; `translations/zh/spec/style_zh.md` 0.2, `termbase_zh_pilot.md` 0.2,
`strings_glossary_zh.md` 0.2; `checks/review_rules_gpt.md`, `checks/review_research_gpt.md` and
`checks/review_rules_gpt_disposition.md`; the translators' notes in `checks/ch10_04/` (notes, english_issues,
terms_new, titles) and `checks/frontmatter/` (the same four); `spec/voice_textbook.md`;
`translations/es/agents/checker_es.md`; `translations/id/checks/pilot_check.md` for the comparison.

**Compared sentence by sentence, against English 2.1.1:** `translations/zh/src/ch10_opener.tex`, `ch10_04.tex`,
`ch10_04_practice.tex`, `ch10_04_solutions.tex` against `book/src/` of the same names; `translations/zh/strings/ch10_04.py`
(figure labels, CSV heads, TikZ labels, alt texts, long descriptions, word values) against `book/compute/ch10/ch10_04.py`
and `book/compute/out/ch10_04.tex`; the filled Chinese texts in `build/compute/out/ch10_04_zh.tex`;
`src/frontmatter_title.tex`, `_version.tex`, `_copyright.tex`, `_authors.tex`, `_preface.tex`, `_instructors.tex` and
`backmatter/strings_constants_zh.py` against `book/src/frontmatter_*.tex`; `COVER_LINES`, `COVER_ALT`,
`PILOT_SENTENCE`, `NAMES`, `NUMBERED`, `HTML_UI` and `HTML_UI_RE` in `strings_zh.py` against `book/cover/cover_inter.tex`,
the glossary and the English interface words.

**Build read:** `translations/zh/zh_10_04.pdf` and `zh_fm.pdf` (12:01 and 12:08), their HTML in `build/html_zh_*`, and
the gate log `build/zh_10_04_w_gate.txt`. `pdftotext` does not extract the Han text of these PDFs (font mapping), so
the PDF was not read as text; the HTML and the generated `.tex` were.

## Mechanical results

| Check | Result |
| --- | --- |
| `\val`, `\label`, `\ref`, `\begin`, `\step`, item and solution keys, `\url`, nine source files (my script, comment lines excluded) | identical in every file |
| `\term` | same five terms; the Chinese adds the pinyin index key (`\term[huohuaneng]{…}`, R58g) |
| `\SI` | one fewer in `ch10_04.tex`: the NO + O₃ range "between 200 K and 300 K" became `\val{…}～\SI{\val{…}}{\kelvin}` (unit once, R22); `\val` keys unchanged |
| `\path` | six more in `frontmatter_instructors.tex`: the added sentence on the Chinese paths (OS decision 4) |
| `\emph` | one fewer in `frontmatter_copyright.tex`: the book title of the citation is in 《》 (R28) |
| Typed digits (R1) | only the English's own literals (0 and 1, dates, 630, 80 s, 610 µm, standard and version identifiers, 四天 as a word) |
| Gate (`zh_10_04_w_gate.txt`, 12:05) | PASSED: veraPDF PDF/UA-2, PILOT mark as artifact, line check 792 lines 0 bad, axe 88 runs 0 violations, reflow 0 FAIL, numbers 0 problems, labels 0 of 21 differ, **English fallbacks 0, English left 0** |
| The `_es.tex`/`_zh.tex` defect ZH-T1 reported | fixed: `run_zh.py:374` writes `ch10_04_zh.tex`; the filled alt texts, long descriptions and word values (七, 四) reach the build |
| Placeholders | fig1-long #0–#13, fig2-long #0–#21, each once; fig3-long none |

**Checked and found right** (not flagged): every number, sign and direction; every 倍 sentence against R46 (增大到原来的 n
倍, 加快到原来的 n 倍, 是……的 n 倍, the larger quantity as subject in In practice, the pentoxide solution and the
"by the factor 1.16" solution, 变为原来的多少倍, 相差不到 x%, 比拟合值高 x%, 降低约 x%, 是实际速率的 n 倍); 只有……才 for
"only for" in the misconception box and the concept solution, and 只能 for "tells us only" (R44.1); the scope of 不是……，
而是…… for "does not bend because … but rather because"; the qualifiers 大致, 至少大致, 约 and 单一基元反应 kept exactly
where the English has them, and none added where the English has none ("a single energy, the height of a barrier";
the caption "are the heights"); 活化能 never 能垒高度 or 阈能 (trap 18); 慢步骤, never 速控步 (trap 19); 反应进程 on the
axis and in the long description, 反应进度 in the opener, no 反应历程 (trap 1); 测量值, 拟合, 经评估的 and 推荐使用 kept
apart (trap 20); 速率 against 速率常数; Δ_rU° against Δ_rH° and 反应的能量变化 (trap 8); 标准平衡常数 against 浓度平衡常数;
水平线, never 能级, in the long description; 极小值 (trap 13); 我们 only where the English reasons with the reader (three
times), none added; bare imperatives in every item and in 练一练; the misconception opener 人们很容易…… (R43); R14 and
R49 at first use (阿伦尼乌斯公式（又称阿伦尼乌斯方程，\en{Arrhenius equation}）, 麦克斯韦-玻尔兹曼（Maxwell–Boltzmann）分布,
范特霍夫（van 't Hoff）方程); the R50 sentence on f and r; full-width （） around English glosses (R31); the three long
descriptions, which avoid the apposition the Indonesian check found (表示正反应活化能). In the front matter: 我们 for
the authors, 你 only where the English addresses the reader, the five checkers without 分别, the cover alt text, the
constants-page names of term base D, the PILOT sentence (accurate: front matter and one section, Claude agents, no
native reader), and the added 关于中文译本, which claims nothing the pilot has not done. The interface words in
`HTML_UI_RE` carry no-break spaces (checked byte by byte).

The translator's added "both canisters at every temperature" reading (分别用两个气瓶) agrees with the Figure 1 long
description (seven points per canister at seven temperatures) and stays.

## Flags

### Chapter 10 opener and Section 10.4

**E1.** Where: `src/ch10_04.tex:176`. Class: C (fluency, with a misreading). Severity: should-fix.
Now: `式~(\ref{eq-ch10-arr-two}) 这一两温度形式还告诉我们`
Proposed: `两温度形式的式~(\ref{eq-ch10-arr-two}) 还告诉我们`
Why: 这一两温度形式 is first read 这 + 一两 ("one or two") + 温度形式; putting 两温度形式 before the equation removes the
collision. Whether 两温度形式 itself is the right name is ZH-T1's open term (for OS, item 3).

**E2.** Where: `src/ch10_04.tex:342`. Class: C (calque). Severity: should-fix.
Now: `升温时却增长得更快`
Proposed: `升温时其速率常数却增长得更快`
Why: the path itself does not "grow"; "gains faster on heating" means its rate constant does (the Indonesian E6 is
the same calque). With 其 the referent is the path just named; no comma clause can attach to the barrier.

**E3.** Where: `src/ch10_04.tex:196` (Common misconception). Class: C. Severity: suggestion.
Now: `这条规则才是一个尚可的参考`
Proposed: `这条规则才大致适用`
Why: answers ZH-T1's doubt (terms_new, "a fair guide"): 一个尚可的参考 is the article calque of R39 and an unusual
collocation; 只有……才 and its scope are unchanged.

**E4.** Where: `src/ch10_04.tex:203`. Class: C. Severity: suggestion.
Now: `即反应分子的能量对反应进程作图`
Proposed: `即以反应分子的能量对反应进程所作的图`
Why: the apposition after 能量剖面图 must name a figure; 作图 is the verb "to plot".

**E5.** Where: `src/ch10_04.tex:204–206`. Class: A (referent). Severity: suggestion.
Now (two replacements in the same paragraph): (a) `则是它高出产物的高度` and (b) `。两者之差就是产物比反应物高出的能量`
Proposed: (a) `则是能垒顶部高出产物的高度` and (b) `。两个活化能之差就是产物比反应物高出的能量`
Why: (a) 它 can point to 正反应活化能, the subject of the clause before; (b) after the added R50 sentence the nearest
pair is 正反应和逆反应 (forward 和 reverse), so 两者之差 first reads as "the difference of the two reactions".

**E6.** Where: `src/ch10_04.tex:343`. Class: C (an ambiguity). Severity: suggestion.
Now: `于是局部活化能随温度升高，图同样向上弯曲`
Proposed: `于是局部活化能随温度升高而增大，图同样向上弯曲`
Why: 随温度升高 is the set adverbial "as the temperature rises", so 局部活化能 is first read without a verb; 而增大 says
that E_a rises.

**E7.** Where: `src/ch10_04.tex:12`. Class: C. Severity: suggestion.
Now: `速率常数随温度的变化远比分子速率陡峭`
Proposed: `速率常数随温度的变化远比分子速率的变化陡峭`
Why: the sentence compares a change with a speed; a speed is not "steep".

**E8.** Where: `src/ch10_04.tex:162` (Worked example). Class: C. Severity: suggestion.
Now: `可使 $\ln(k_2/k_1)$ 改变其值的约`
Proposed: `可使 $\ln(k_2/k_1)$ 的值改变约`
Why: 约 between 的 and the number (改变其值的约 x%) reads awkwardly; 的值改变约 x% is the relative change by x%, the
English "by about x% of its value".

**E9.** Where: `src/ch10_04.tex:346`. Class: C. Severity: suggestion.
Now: `测量值呈曲线`
Proposed: `测量值的阿伦尼乌斯图是弯曲的`
Why: "measurements over a wider range curve" means their Arrhenius plot bends (the subsection's subject); 测量值呈曲线
("the measured values form a curve") does not say on which plot.

**E10.** Where: `src/ch10_04.tex:365` (In practice). Class: A (number and definiteness, R44.6). Severity: should-fix.
Now: `近地面温暖处甲烷分子的去除速率`
Proposed: `近地面温暖处每个甲烷分子被去除的速率`
Why: the English compares how fast **a** methane molecule is removed (k[OH] at equal [OH]); 甲烷分子的去除速率 also
reads as the total removal rate, which depends on the methane concentration too and is lower aloft for that reason
as well, so the factor would no longer be 5.3. The sentence keeps the larger quantity as subject (R46).

**E11.** Where: `src/ch10_04.tex:286`. Class: C (attachment). Severity: suggestion.
Now: `远在 $E_\mathrm{a}/R$ 给出的不确定度`
Proposed: `远在为 $E_\mathrm{a}/R$ 给出的不确定度`
Why: E_a/R 给出的不确定度 can read "the uncertainty that E_a/R gives"; 为 makes it "the uncertainty stated for E_a/R"
and keeps 给出的 (stated, trap 16).

**E12.** Where: `src/ch10_opener.tex:8–9` (Before you start). Class: C (list structure, R30). Severity: suggestion.
Now (two replacements): (a) `反应进度以及气体的反应焓` and (b) `分离变量以及对数对`
Proposed: (a) `反应进度和气体的反应焓` and (b) `分离变量和对数对`
Why: three 以及 in one list of seven items blur where an item ends; 和 inside the two paired items and 以及 only before
the last item show the English grouping (one reference per pair).

**E13.** Where: `strings/ch10_04.py:79` (`s104-fig2-alt`; the same string in `spec/strings_glossary_zh.md` §3c).
Class: B (rule R46, last rows; R58b). Severity: should-fix.
Now: `（#0～#1 K）：经评估的曲线`
Proposed: `（#0 到 #1 开尔文）：经评估的曲线`
Why: R46 gives the alt-text range as 从 a 到 b 开尔文, and R58b–c want units a screen reader speaks; ～ and the letter K
are read as symbols (the long descriptions already say 开尔文). Length stays well under 150 characters; each
placeholder once.

### Front matter, cover and PILOT sentence

**E14.** Where: `src/frontmatter_preface.tex:13`. Class: C (attributive chain, a mismatched verb). Severity:
should-fix.
Now: `对许多化学专业的学生来说，这也是他们第一次把微积分当作工作工具、而不是当作一门独立课程来使用的课程；`
Proposed: `也正是在这门课上，许多化学专业的学生第一次把微积分当作工具来使用，而不是当作一门独立的学科来学习；`
Why: about 30 characters stand before the final 课程, 课程 occurs twice, and "use calculus as an independent course"
pairs one verb with both halves; the English contrasts using calculus as a tool with meeting it as a subject. The
next clause (这恰恰是更难的部分) still points to using it as a tool.

**E15.** Where: `src/frontmatter_preface.tex:20`. Class: A (sense of "free"). Severity: suggestion.
Now: `它可以免费阅读、打印和改编`
Proposed: `它可以免费阅读和打印，也可以自由改编`
Why: 免费 is "free of charge" only; "free to adapt" is the CC BY permission, and 免费改编 reads oddly.

**E16.** Where: `src/frontmatter_authors.tex:40–41`. Class: A (a shade added). Severity: suggestion.
Now: `尚未公开该模型的参数量`
Proposed: `没有公开该模型的参数量`
Why: 尚未 is "not yet" and implies a later disclosure; the English says only "has not disclosed".

**E17.** Where: HTML start page, `build/html_zh_fm/index.html:52` and `:113` (written by `postprocess_zh.py:213` and by
the small-print text of `tools/make_wrappers.py:292`). Class: D. Severity: suggestion.
Now: the PILOT sentence 这是一份试译稿：…… twice on one page (under the title and at the end of the small print).
Proposed: one of the two (ZH-T2's pipeline item 2: make `\opchemzhPilotSentence` empty in `opchem-html-zh.tex`).
Why: a screen-reader user hears the same sentence twice; the brief asks for the sentence once in the text.

Not flagged: `NAMES["Run LaTeX again"]` is still English (glossary §1b: 请重新运行 LaTeX), but it prints only in a
broken build. The 百分之 #13 in fig1-long instead of #13% (R58c) is forced by the runner, which rejects `%`
(ZH-T1's note); it reads correctly.

## Counts

Word basis as in the Indonesian check: English 2.1.1, `wc -w` with comment lines removed (markup counted). 10.4: the
four source files 4,620 words plus 483 words of alt texts and long descriptions = 5,103. Front matter: six files 3,004
words (the generated constants page 514 included) plus cover lines and cover alt text, about 55 = about 3,060.

| Part | A | B | C | D | Total | error / should-fix / suggestion | Flags per 1,000 English words |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Opener + 10.4 (with figure texts) | 2 | 1 | 10 | 0 | 13 | 0 / 4 / 9 | 2.5 (A 0.4, B 0.2, C 2.0; should-fix 0.8) |
| Front matter, cover, PILOT sentence | 2 | 0 | 1 | 1 | 4 | 0 / 1 / 3 | 1.3 (A 0.7, C 0.3, D 0.3; should-fix 0.3) |
| **All** | **4** | **1** | **11** | **1** | **17** | **0 / 5 / 12** | 2.1 |

Paragraphs (including items, solutions, figure texts) with at least one should-fix: 10.4 about 4 of 67 (6%); front
matter 1 of about 35 (3%).

Comparison for 10.4 on the Spanish basis (4,748 words, `wc` with comments; different checkers, so indicative only):
German 10.0 per 1,000 (46 flags, two checkers); Spanish 3.4 (16 flags: 0 error, 3 should-fix, 13 minor); Indonesian
1.9 (9 flags: 0 / 6 / 3); **Chinese 2.7 (13 flags: 0 / 4 / 9)**. As in Indonesian, the R46 table applied before
translating removed the 倍 class that a Chinese translation risks most: none of the twelve factor sentences is wrong.
The Chinese flags are mostly suggestions on sentence shape (C), with two of meaning (E10 should-fix, E5).

## Verdict

Read against the English, the Chinese keeps the meaning: no number, sign, direction, condition, factor, quantity held
fixed or distinction of the book was changed, every 倍 sentence says "to n times", not "by n times", and 只有……才 and
the scope of each negation are right. As far as a non-native checker can judge, it reads as plain written Chinese of a
university text; what remains are a few sentences shaped by the English (E1, E2, E14), a per-molecule comparison
that can be read as a total rate (E10), one alt text that a screen reader would speak as symbols (E13), and some
referents and set phrases (E5, E6). None blocks the pilot; the native reader's continuous read remains the test of
fluency.

## For OS (at most 5)

1. **The preface's title-check sentence** is left out (ZH-T2's doubt 1), as in German and Spanish (OS decision 3,
   2026-11-24); ZH-T2 notes it would also read as a claim about Chinese titles, which were not checked against Chinese
   textbooks (R53). Confirm, or restore the translated sentence in `checks/frontmatter/notes.md`.
2. **"The fonts have their own licenses, stored beside the font files"** (small print) is translated but untrue for
   this edition: the Noto CJK fonts and their OFL text are outside the repository (ZH-T2's note 2). Before release,
   either add the OFL text to the repository or change the sentence in all editions that use outside fonts.
3. **两温度形式** for "the two-temperature form" (after E1) is a coinage; 两点式 or 定积分式 (the term base's
   范特霍夫方程的积分式) may be what Chinese courses say (ZH-T1, memory). For the native reader.
4. **E10, per molecule or total:** I read the English "a methane molecule in that air is hence removed 5.3 times more
   slowly" as a per-molecule rate (k[OH]); if the authors meant the removal rate of methane in general, the factor
   5.3 would be wrong for it, and the English needs the per-molecule wording kept in every edition.
5. **10.4, "Here the slope is −E_a/R, an energy …"** (`src/ch10_04.tex:94–95`): the Chinese says E_a is the energy
   (E_a 这个能量), a deliberate departure that ZH-T1 did not list in `english_issues.md`; the Indonesian made the same
   one. Confirm the departure (source wording 1 below).

## Source wording? (English 2.1.1, for the 2.2 candidate list)

1. `book/src/ch10_04.tex:118–119`: "Here the slope is −E_a/R, an energy that belongs to the rate …": the apposition
   makes the slope, a temperature in kelvins, "an energy" (also the Indonesian check's item 1).
2. `book/compute/ch10/ch10_04.py`, `s104-fig2-long`: "about 9.1 times above the line" (already in
   `checks/questions_zh.md` Part C; the Chinese states the ratio of k values).
3. `book/src/ch10_04.tex:444–446`: "Near 600 K, the rate constant passes through a minimum" follows an evaluated
   expression valid to 600 K that falls monotonically (`s104-t-Thi` and `s104-t-Tmin` are both 600).
4. `book/src/ch10_04.tex:449`: "how a fast equilibrium ahead of the slow step produces it": "it" can point to the
   measured rate constant; the Chinese names 负活化能.
5. ZH-T1's items 2, 3 and 5 (`checks/ch10_04/english_issues.md`: the opener's "reaction enthalpy and internal energy",
   "each of two gas canisters", "the other side of Figure 10.x") and ZH-T2's items 1 and 3
   (`checks/frontmatter/english_issues.md`: "version 1.0" against "version 1"; the review counts read as the
   reviewer's raw count). I checked each against the Chinese: each resolution states the meaning the section supports.
