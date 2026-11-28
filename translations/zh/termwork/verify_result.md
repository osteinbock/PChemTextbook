# Blind verification of 40 locked rows of the Chinese term base: result (2026-11-26)

Verifier: ZH-V, an independent agent (Claude Opus 5.5) judging blind. I read only `translations/pilots/BRIEF.md`,
`translations/es/termwork/verify_result.md` (as the model for the method) and `verify_sample.md`. I did not open
`translations/zh/spec/`, the research files or anything else from the decider. The shared scratchpad already held
two files named `gb3102_8.*` and `gbt15835.*` from another agent; I did not open them, and fetched the standards
myself instead.

## Method and what "evidence" means here

- **GB** (`GB:`): the full texts of GB 3100-1993, GB 3102.6-1993, GB 3102.8-1993 and GB 3102.9-1993 on zh.wikisource,
  fetched raw and searched for each term. "GB 3102.8 8-37" means item 8-37 of that part, quoted with its English
  gloss as printed in the standard.
- **Course PDFs** (`C:`): mainland university PDFs I downloaded, converted to text and searched (counts are
  occurrences in that file):
  Nankai Univ. Ch. 9 Chemical Kinetics (struchem.nankai.edu.cn/phychem/pdf/第九章.pdf, "NK9");
  Nankai Univ., Zhu Zhiang, Eyring equation with different standard states (struchem.nankai.edu.cn/phychem/10/10-6.pdf, "NK10");
  Zhejiang Univ. of Science and Technology, physical chemistry lecture notes Ch. 10 kinetics and Ch. 8 statistical
  thermodynamics (zlq.zust.edu.cn, "ZUST10", "ZUST8");
  Xi'an Jiaotong Univ., Ch. 4 kinetics of gas-solid catalysis (jpkc.xjtu.edu.cn, "XJTU");
  USTC Chemical Principles A tutorial slides, with a collision-model supplement (icourse.club, "USTC");
  Xiamen Univ., Xin Lu, Statistical Mechanics lecture 1 (pcoss.xmu.edu.cn/xlv/courses/apc/st1.pdf, "XMU");
  South China Normal Univ., physical chemistry chapter requirements on rate theory (moodle.scnu.edu.cn, id=106758, "SCNU");
  Pei et al., "New definitions of the SI base units", 红外与激光工程 54(5), 2025 (files.sciengine.com, "IRLE 2025").
- **zh.wikipedia** (`W:`): MediaWiki API with redirects and `variant=zh-cn`. "W: OK" means an article exists under
  that title; "A -> B" means a redirect; "display" is the zh-cn display title. `n=` is the exact-phrase full-text hit
  count (all subjects; small numbers are weak evidence).
- **Creative Commons** (`CC:`): the zh-hans legal code and deed pages of CC BY 4.0 on creativecommons.org.
- **CNTERM (termonline.cn): not used.** The site is a JavaScript application whose search page returns no text to a
  fetch, and the session's permission system blocked calls to its JSON search interface. No row below rests on
  CNTERM. A native reader with a browser can check the rows marked for them in a few minutes.
- "From memory, not verified" marks what is only my own knowledge.
- Requests: 3 zh.wiki title batches, 22 phrase counts, 6 display-title lookups, 5 GB texts, 10 course or article
  PDFs, 2 CC pages, 13 web searches.

## Table

| # | English | chosen | verdict | my form if different | evidence |
| --: | --- | --- | --- | --- | --- |
| 1 | J, kJ | 焦耳, 千焦 | CORRECT | | GB 3100: unit name "焦［耳］ (joule)"; the bracketed 耳 may be dropped, so 千焦 is the short form of 千焦［耳］. W: 焦耳 OK; n(千焦)=93 |
| 2 | Fine-structure constant | 精细结构常数 | CORRECT | | GB 3102.9: "精细结构常数 fine-structure constant"; W: OK |
| 3 | molecularity | 反应分子数 | CORRECT | | C: NK9 (3 hits, section "反应分子数 (i) 定义"), ZUST10; W: OK |
| 4 | transition state | 过渡态 | CORRECT | | C: all six kinetics PDFs (XMU 7, NK10 3); W: OK |
| 5 | amoxicillin | 阿莫西林 | CORRECT | | W: OK |
| 6 | thermodynamic equilibrium constant K | 标准平衡常数 | CORRECT | | Assumed: the dimensionless K defined from standard Gibbs energy. GB 3102.8 8-30: "标准平衡常数 standard equilibrium constant"; the GB has no 热力学平衡常数, W n=0 for it. The Green Book treats "thermodynamic" and "standard" equilibrium constant as one quantity (from memory, not verified) |
| 7 | uncertainty, stated uncertainty | 不确定度; 给出的不确定度 | CORRECT | | W: 不确定度 -> 测量不确定度; JJF 1059.1-2012 is titled 测量不确定度评定与表示 (search summary). "Stated uncertainty" is a plain phrase, not a term; 给出的 (or 所给的) fits most sentences |
| 8 | ideal gas | 理想气体 | CORRECT | | W: 理想气体 -> 理想氣體 (zh-cn display 理想气体) |
| 9 | activation energy | 活化能 | CORRECT | | W: OK; C: all kinetics PDFs; SCNU "活化能与阈能之间的关系" |
| 10 | Gas constant | 摩尔气体常数 | CORRECT | | GB 3102.8 8-36: "摩尔气体常数 molar gas constant"; W: article 气体常数, 摩尔气体常数 redirects to it. Courses also say plain 气体常数 (from memory, not verified) |
| 11 | dilute solution | 稀溶液 | CORRECT | | W n=95; no own article (W: 依数性 OK). Standard in 稀溶液的依数性 (from memory, not verified) |
| 12 | room temperature | 室温 | CORRECT | | W: 室温 -> 常温 (one article for both), n=1068 |
| 13 | Creative Commons Attribution 4.0 International License (CC BY 4.0) | 知识共享 署名 4.0 协议国际版（CC BY 4.0） | CORRECT | | CC: the zh-hans legal code and deed are both headed "署名 4.0 协议国际版"; the legal code's first sentence names 知识共享(Creative Commons). The chosen form is the official heading with the organization name |
| 14 | forward / reverse reaction | 正反应 / 逆反应 | CORRECT | | W: 正反应 -> 可逆反应 (display 可逆反应); C: 逆反应 in ZUST10, XJTU |
| 15 | statistical mechanics | 统计力学 | CORRECT | | W: OK; C: XMU "Statistical Mechanics" course uses 统计力学 14 times and calls its equilibrium part 统计热力学; ZUST8 uses both |
| 16 | Luminous efficacy | 光视效能 | CORRECT | | GB 3102.6 6-36.1: "光视效能 luminous efficacy" (光视效率 is luminous efficiency, 6-37.1); W: 发光效率 -> 光視效能 (display 光视效能); IRLE 2025 uses 光视效能 for K_cd |
| 17 | Elementary charge | 元电荷 | CORRECT | | GB 3102.8 8-43 and GB 3102.9: "元电荷 elementary charge"; W: article title is 基本电荷, 元电荷 redirects to it; n=14 |
| 18 | common denominator; write over a common denominator | 公分母; 通分 | CORRECT | | W: 最小公分母 OK; n(公分母)=26, n(通分)=38; school-math words (from memory, not verified) |
| 19 | calculus | 微积分 | CORRECT | | W: 微积分 -> 微积分学 |
| 20 | intercept | 截距 | CORRECT | | W: OK; C: NK9, NK10, XJTU |
| 21 | L | 升 | CORRECT | | GB 3100: "L,(l) （升）"; W: OK |
| 22 | threshold energy | 阈能 | CORRECT | | C: SCNU chapter requirement "掌握活化能与阈能之间的关系"; W: 阈能 -> 活化能, n=3 |
| 23 | extrapolation | 外推 | CORRECT | | W: OK |
| 24 | apparent activation energy | 表观活化能 | CORRECT | | C: NK9 (4), XJTU (8), ZUST10 (1) |
| 25 | natural logarithm | 自然对数 | CORRECT | | W: 自然对数 -> 自然對數 |
| 26 | Boltzmann constant | 玻尔兹曼常数 | CORRECT | | W: article 波茲曼常數 has zh-cn display "玻尔兹曼常数"; n=71 vs 玻耳兹曼常数 n=3; IRLE 2025 uses 玻尔兹曼常数 (6 hits). Note: GB 3102.8 8-37 spells it 玻耳兹曼常数, and some older chemistry texts follow the GB (from memory, not verified). For the native reader |
| 27 | methane | 甲烷 | CORRECT | | W: OK |
| 28 | chain rule | 链式法则 | CORRECT | | W: OK |
| 29 | nitric oxide NO | 一氧化氮 | CORRECT | | W: OK |
| 30 | unimolecular, bimolecular, termolecular | 单分子反应, 双分子反应, 三分子反应 | CORRECT | | C: NK9 and ZUST10 have all three; XJTU, USTC 双分子反应 |
| 31 | straight line | 直线 | CORRECT | | W: OK |
| 32 | chain reaction | 链反应 | CORRECT | | W: OK; C: NK9 (22) |
| 33 | rate law, rate equation | 速率方程 | CORRECT | | W: OK; C: NK9 (46), XJTU (32), NK10, ZUST10, USTC |
| 34 | activated complex | 活化络合物 | CORRECT | | C: NK10 (3), USTC (5); 活化配合物 0 in all PDFs and W n=0 vs 2. The 1980s switch from 络合物 to 配合物 for coordination compounds did not reach this kinetics term |
| 35 | relative uncertainty | 相对不确定度 | CORRECT | | W n=3; JJF 1059.1-2012 lists 相对标准不确定度 as entry 3.17 (search summary); the shorter form is the plain general term |
| 36 | association (reverse of dissociation) | 缔合 | CORRECT | | Assumed: molecules or ions joining (ion association, association constant). W n=45; no own article; IUPAC defines dissociation as the reverse of association (Gold Book, search summary). For two atoms or radicals joining in the gas phase, kinetics texts often say 复合 (recombination) (from memory, not verified). For the native reader |
| 37 | potential-energy surface | 势能面 | CORRECT | | W: OK, display 势能面 |
| 38 | collision cross-section | 碰撞截面 | CORRECT | | C: USTC collision-model supplement (5 hits: "碰撞截面 σ 表示两..."); W n=2 |
| 39 | Second radiation constant | 第二辐射常量 | CORRECT | | GB 3102.6 6-20: "第二辐射常量 second radiation constant" (6-19 第一辐射常量). Note: GB 3102.6 writes 常量 where GB 3102.8 and 3102.9 write 常数 (rows 2, 10, 26), so the term base inherits that mix |
| 40 | thermodynamics | 热力学 | CORRECT | | W: OK |

## Counts

| Verdict | Rows | Count |
| --- | --- | --: |
| CORRECT | all | 40 |
| ACCEPTABLE | none | 0 |
| WRONG | none | 0 |
| For the native reader (correct, but a second form exists) | 26 (玻尔兹曼 vs GB 玻耳兹曼), 36 (缔合 vs 复合 for radicals), 39 (常量 vs 常数) | 3 |

## Error rate

- **WRONG / 40 = 0%.** Exact 95% interval (Clopper–Pearson): 0% to 8.8%. Across the 157 rows marked "approved;
  verified" that means at most about 14 wrong terms at 95% confidence.
- Frame (added by ZH-R, 2026-11-26; the result is unchanged): the 157 rows are the locked rows of sections A–F of
  term base 0.1. The term base counts 162 locked rows; the five of section G (feature names and reference words),
  whose status cells carried their evidence in parentheses, were not in the frame, so the figures above say nothing
  about G.
- Counting the three native-reader notes as soft misses: 3/40 = 7.5%, 95% interval 1.6% to 20%.

## Pattern

The sample is easy: a third of it is school mathematics, units, compound names or the license line, and the rest is
basic kinetics from the pilot section (10.4) and the constants page. No quantum, spectroscopy or statistical
mechanics term beyond the field names was drawn, so the 0% says little about the harder parts of the term base. Where
the sample touches the constants page, the chosen forms follow the GB 3102 name part by part (标准平衡常数, 摩尔气体常数,
元电荷, 光视效能, 第二辐射常量). That fidelity gives a mixed 常数/常量 because the GB parts themselves differ, with one
departure from the GB (玻尔兹曼, the dominant current spelling, instead of the GB's 玻耳兹曼). Both are defensible;
the native reader should decide whether the constants page should look uniform. The one row that needed a guessed
sense (36, association) is right for molecules and ions; if the book uses "association" for radical recombination,
复合 may read better there.
