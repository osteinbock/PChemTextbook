# Simplified-Chinese term base for the pilot (termbase_zh_pilot.md)

Version 0.2 (2026-11-26), by ZH-D (the decider, Claude Opus 5.5), revised by ZH-R after ChatGPT's two reviews
(`checks/review_rules_gpt_disposition.md`): the definition of "verified" with its routes and threshold; standards by
edition; 13 rows relabeled "not verified"; traps 18–20 and four rows for the binding distinctions; the scatter row;
section G with an evidence column. Scope: the cover, the front matter, the Chapter 10
opener, Section 10.4 with its practice items, solutions and figures, and the Chapter 10 vocabulary that 10.4 points
back to. Built from `termwork/research_terms.md` (ZH-T, 281 rows; "RT") and `termwork/research_norms.md` (ZH-N;
"RN"), with the decider's own count of eponyms in `book/src`. Rules are in `spec/style_zh.md` (cited as R n); figure
and interface words in `spec/strings_glossary_zh.md`. Written in English for OS; Chinese only for the forms.

**Rows changed for `style_zh.md` 0.3 (rerun 2, ZH-W2, 2026-12-01)**, only where the rule file's changes require it:
traps 12 (the 10 K rule named 范特霍夫近似规则, R43) and 14 (两个钢瓶); B: top of the barrier 能垒的最高点 (R39a item
8; status now approved; not verified), the 10 K rule (R43, adapted by OS), gas canister 钢瓶 (R42); G: Method 分析,
Your turn 练习, (Concept) （思考题） (§9). Old → new: `checks/rerun2/rewrite_notes_W2.md`.

## How to read the tables

Columns (the external review of the Spanish rules, point 1, applied from the start):

- **Preferred**: use exactly this form, in running text, figure labels, alt texts, long descriptions and CSV heads. A
  form may be inflected by context (with 的, a measure word, inside a longer compound) without counting as a departure.
- **True synonym [once]**: the same concept under another name. "[once: yes]" = named once in parentheses at the
  definition (`\term`) with 又称 (R13), never again; "[once: no]" = acceptable, not named, not used.
- **Context form (not a synonym)**: a related but different concept, sense or use, with the word that names it.
  Never inserted as a synonym.
- **Avoid / note**: forms not to use, and why; editorial notes.
- **Evidence**: "RT" or "RN" with the section; "GB 8-29" = item 8-29 of **GB/T 3102.8-1993** (physical chemistry);
  "GB 9-7" = item 9-7 of **GB/T 3102.9-1993** (atomic and nuclear physics), never the new GB/T 3102.9-2026, which is
  the physical-chemistry part and is not used in the pilot (`style_zh.md` §0a); "GB 3102.4", ".5", ".6" = the 1993
  parts; "CNTERM chem 2016" = the chemistry dictionary (化学名词, 2nd ed.), "CNTERM phys 2019" = 物理学名词; other
  CNTERM fields are named; "courses n (k inst.)" = occurrences in the 31 course files and the number of institutions
  (SCNU, CTBU and ZUST are one lineage); "WP" = zh.wikipedia title, a lead only; "memory" = no source.
- **Status** has two fields (review point 2):
  - **approved** = chosen for this edition by the decider (no row is decided by OS yet); **provisional (native)** = the
    decider's choice, on the native reader's list (`checks/questions_zh.md` Part B), used meanwhile; **provisional (no
    source)** = plausible standard wording that no opened source confirms.
  - **verified** = an inspected, retrievable source attests the preferred form for this concept by one of these
    routes, named in the Evidence cell:
    1. a national-standard entry (GB 3100-1993, GB/T 3102-1993, with part and item);
    2. a CNTERM entry from the chemistry or physics dictionary, or from another field whose entry names the same
       notion (the field is named);
    3. course use in **at least three institutions of at least two lineages** (SCNU, CTBU and ZUST count as one;
       the national school textbook PEP counts as one institution);
       a row with exactly three institutions whose lineages were not recorded does not qualify;
    4. for license, platform and accessibility words: the issuer's own documentation (the Creative Commons legal
       code and deed in zh-hans, GitHub Docs in Chinese, the W3C-authorized Chinese WCAG 2.1).
    A WP title or redirect, a CNTERM hit from an unrelated sense, a search summary, an uncounted course mention or a
    single page does not verify. A correct, ordinary editorial choice may be approved without being verified.
  - **Locked** for the pilot = "approved; verified". Every other row may change before the full book.

## T. Traps (read first)

| No. | The forms | What each means | Rule |
| --- | --- | --- | --- |
| 1 | 反应进程 / 反应进度 / 反应历程 | 反应进程 = the progress of the reaction, the horizontal axis of an energy profile (courses 9, 4 inst.); 反应进度 = the extent of reaction ξ (GB 8-29), a quantity in mol; 反应历程 = the reaction path or mechanism (courses 57, 7 inst., a synonym of 反应机理) | Figure 10.4's axis and the alt text say 反应进程; the opener's "extent of reaction" is 反应进度; the book's "mechanism" is 反应机理, and 反应历程 is not used at all, so that it never meets 反应进程 |
| 2 | 常数 / 常量 | GB uses both: GB 3102.8 (chemistry) 阿伏加德罗常数, 摩尔气体常数, 玻耳兹曼常数, 法拉第常数; GB 3102.9 (atomic physics) 普朗克常量, 里德伯常量, 原子质量常量, but 精细结构常数 (dimensionless); CNTERM phys 2019 物理常量, 普朗克常量; zh.wikipedia's zh-cn heading 物理常量, its lead calls 常数 the Taiwan word for dimensional constants (RT §2 item 3) | Each named constant takes its GB name (CNTERM where GB has none); the generic "physical constant" is 物理常量; chemistry's own constants are always 常数 (速率常数, 平衡常数, never 速率常量). The chemistry course files have 0 常量 but name only constants GB also calls 常数, so they do not contradict GB. On the constants page this prints 常数 and 常量 side by side, as the standard does **[native]** |
| 3 | 热力学能 / 内能 | the same quantity U; GB 3102.4 and GB 8-7.1 热力学能 ("也称为摩尔内能"); courses 33 (6 inst.) against 6 (SCNU, ZUST); WP title 内能 | 热力学能 everywhere; 内能 named once at the definition (Ch. 2, not in the pilot) |
| 4 | 速率 / 速度 | 速率 = rate (反应速率) and speed (分子的平均速率); 速度 = velocity (a vector) | reaction rate 反应速率 (速率 1,448 against 速度 59 in courses), never 反应速度; molecular speed 速率 |
| 5 | 蒸气 / 蒸汽 | 蒸气 = vapor; 蒸汽 = steam | vapor pressure 蒸气压 (ZUST has one 蒸汽压: a slip) |
| 6 | 分子 | molecule, and also the numerator of a fraction | in a sentence about molecules, "numerator" is 分式的分子 or rephrased (R46) |
| 7 | 增加 n 倍 / 增加到 n 倍 | by n times (to n + 1 times) / to n times | the 倍 table, R46; "doubles" is 翻一番 or 增大到原来的两倍, never 增加两倍 |
| 8 | 反应的能量变化 / 反应热 / 反应焓 | the English "energy of reaction" in 10.4 is deliberately general; Derivation 10.1 shows it is Δ_rU° for gas-phase rate constants in concentration units, not Δ_rH° | "energy of reaction" = 反应的能量变化; 反应焓 only where the English says enthalpy; 反应热 (heat of reaction) not in the pilot |
| 9 | 阿伦尼乌斯公式 / 阿伦尼乌斯表达式 | the general law k = A exp(−E_a/RT) / an evaluated k(T) of that form for one reaction over a stated range | the book draws this distinction ("the Arrhenius equation", "the evaluated Arrhenius expression"); keep both words apart |
| 10 | 稳态 / 定态 | steady state (kinetics) / stationary state (quantum mechanics) | 稳态近似; never 定态近似 (CNTERM chem. eng. 1995 has it) |
| 11 | 能垒 / 势垒 | the barrier of a reaction (energy profile) / a potential barrier in quantum mechanics (tunneling, Ch. 15) | 能垒 in Chapter 10 |
| 12 | 范特霍夫方程 / 范特霍夫等温方程 / 范特霍夫近似规则 | the book's van 't Hoff equation is d ln K/dT (Chinese 等压方程); 等温方程 is the reaction isotherm ΔG = ΔG° + RT ln Q, another equation; the 10 K rule of 10.4's misconception box is named in the course texts 范霍夫近似规律/规则, 范托夫经验规则, 经验范特霍夫规则 and stated there as a rise to 2–4 times, not a doubling (CO I: 9 mentions in 6 inst) | 范特霍夫方程 for the book's equation. 0.3 (R43, OS 2026-12-01): the misconception box names the rule as Chinese courses teach it, **范特霍夫近似规则** (the R49 spelling of 范特霍夫方程, so 范特霍夫 and 范霍夫 never meet), rising to 增大到原来的 2～4 倍; this supersedes "the English names no rule, so the Chinese adds none" for that box only |
| 13 | 极小值 / 最小值 | a local minimum (k(T) "passes through a minimum") / the smallest value overall | the minimum through which k of 2 NO + O₂ passes in 10.4 is a 极小值 |
| 14 | 两 / 二 | 两 before a measure word or 倍; 二 in ordinals, terms and compounds | 两个钢瓶, 两倍; 二级反应, 第二 (R24; 钢瓶 since 0.3, R42) |
| 15 | 指数 / 指数函数 / 指前因子 | exponent / the exponential function / the pre-exponential factor | "the exponent tends to zero" 指数趋于零; "the exponential tends to 1" 指数函数（的值）趋于 1; never 指数 for exp(x) itself |
| 16 | 不确定度 / 误差 | the stated uncertainty of a measurement (metrology) / an actual error | "stated uncertainty" 给出的不确定度; "each end point carries its own error in full" 误差 (there an actual error is meant) |
| 17 | 标准压力 / 标准压强 | p°, CNTERM chem 2016 and GB 8-21 标准压力; 压强 is the school-physics word for pressure | 标准压力; pressure in general 压力 |
| 18 | 活化能 / 能垒高度 (势垒高度) / 阈能 | 活化能 = the Arrhenius E_a, defined by the temperature dependence of k (RT² d ln k/dT, the English Eq. 10.x `eq-ch10-arr-ea`), which may vary with T and may be negative; 能垒高度 = the height of a barrier on an energy profile, never negative; 阈能 = the minimum collision energy of collision theory | 10.4 relates E_a to a barrier only with qualifiers ("roughly the height", "cannot be the height of a barrier" for a negative E_a): keep them (style R44.5). Never write 活化能 as 能垒高度 or 阈能, or the reverse; 势垒高度 only in quantum mechanics (trap 11) |
| 19 | 慢步骤 / 速控步 | 慢步骤 = a step the English calls slow; 速控步 = the rate-determining step, a defined term (Section 10.5) | 慢步骤 wherever the English says "slow step" (10.4); 速控步 only where the English names a rate-determining or rate-controlling step |
| 20 | 测量值 / 拟合值 / 推荐的 / 推荐使用 | measured (a datum); fitted (from a least-squares fit or a fitted expression); evaluated (by a data-evaluation panel); recommended (the panel's advice on where to use an expression) | kept apart in text, figures and CSV heads; evaluated = 推荐的 (推荐值, 推荐表达式; first use 经数据评估推荐的; 0.3.1, R2b, was 经评估的); "recommended only between a and b" = 仅在 a～b 之间推荐使用 |

## A. Kinetics vocabulary (Chapter 10 as 10.4 uses it)

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chemical kinetics (the field) | opener, preface | 化学动力学 | – | 反应动力学 = also "reaction dynamics" | 反应动力学 for the field | RT §3: CNTERM chem 2016; courses 205 (12 inst.) | approved; verified |
| reaction rate, rate of reaction | 10.4 | 反应速率 | – | 转化速率 = rate of conversion dξ/dt (GB 8), another quantity | 反应速度 (trap 4) | RT §3: courses 584 (15 inst.) | approved; verified |
| rate constant | 10.4 throughout | 速率常数 | 反应速率常数 [once: no]; 速率系数 [once: no] (IUPAC's "rate coefficient"; one lineage) | – | 速率常量 (trap 2) | RT §3: courses 245 (15 inst.); WP | approved; verified |
| rate law, rate equation | opener | 速率方程 | – | 动力学方程 (broader) | 速率定律 (0 in courses) | RT §3: courses 309 (13 inst.) | approved; verified |
| integrated rate law | Ch. 10 | 速率方程的积分形式 | 积分速率方程 [once: no] | – | – | RT §3: BUCT 4, ZUST 1; SCNU 6 for the synonym | approved; not verified |
| order of reaction | Ch. 10 | 反应级数 | – | – | – | RT §3: CNTERM chem. eng. 2019; courses 144 (13 inst.) | approved; verified |
| first-, second-, third-order reaction | 10.4 (third-order) | 一级反应, 二级反应, 三级反应 | – | – | 两级反应 (trap 14) | RT §3: courses 10, 11, 6 inst. | approved; verified |
| pseudo-first-order | Ch. 10 | 准一级反应 | 假一级反应 [once: no] | – | – | RT §3: courses 8 (3 inst., lineages not recorded) | approved; not verified |
| reactant(s); product(s) | 10.4, Fig. 3 | 反应物; 产物 | 生成物 [once: no] (for products) | – | – | standard; no count by ZH-T (memory) | approved; not verified |
| elementary reaction, elementary step | opener, 10.4 | 基元反应 | 元反应 [once: no] | "a single step" = 单一基元反应 (R44.6) | 基元步骤 (0 in courses) | RT §3: CNTERM metallurgy 2019; courses 281 (13 inst.) | approved; verified |
| molecularity | Ch. 10 | 反应分子数 | – | order of reaction 反应级数 (R44.5) | – | RT §3: CNTERM chem 2016 | approved; verified |
| unimolecular, bimolecular, termolecular | Ch. 10 | 单分子反应, 双分子反应, 三分子反应 | – | – | – | RT §3: CNTERM chem 2016 | approved; verified |
| reaction mechanism | 10.4 | 反应机理 | 反应机制 [once: no]; 反应历程 [once: no; not used, trap 1] | – | – | RT §3: courses 158 (10 inst.) | approved; verified |
| intermediate | Ch. 10 | 中间体 | 中间产物 [once: no] (57 of 77 hits in one lineage) | – | – | RT §3: CNTERM chem. eng. 2024; courses 9 (5 inst.) | approved; verified |
| rate-determining step | Ch. 10 (10.5) | 速控步 | 决速步 [once: yes]; 速率控制步骤 [once: no] | – | – | RT §3: courses 51 (4 inst.) | provisional (native); verified |
| the slow step (of a mechanism) | 10.4 | 慢步骤 | – | rate-determining step 速控步 (a defined term; 10.4 says only "slow"; trap 19) | – | memory | provisional (native); not verified |
| steady-state approximation | Ch. 10 | 稳态近似 | 稳态法 [once: no] | – | 定态近似 (trap 10) | RT §3: courses 81 (6 inst.) | approved; verified |
| fast (pre-)equilibrium | 10.4 ("a fast equilibrium ahead of the slow step") | 快速平衡 | 平衡态近似 [once: no] (the method's name) | – | 预平衡 (0 in courses) | RT §3: Nankai 11, SCNU 8 | approved; not verified |
| half-life | opener | 半衰期 | – | – | – | RT §3: CNTERM; courses 128 (10 inst.) | approved; verified |
| collision | 10.4 | 碰撞 | – | – | 对冲 (CNTERM neurology hit) | RT §3: courses 395 (10 inst.) | approved; verified |
| collision theory | Ch. 10 | 碰撞理论 | – | – | – | RT §3: courses 91 (9 inst.) | approved; verified |
| collision frequency | Ch. 10 | 碰撞频率 | – | – | – | RT §3: courses 28 (5 inst.) | approved; verified |
| collision cross-section | Ch. 10 | 碰撞截面 | – | – | – | RT §3: CNTERM chem 2016 | approved; verified |
| steric factor | Ch. 10 | 空间因子 | 方位因子 [once: yes]; 概率因子 [once: no] (one lineage) | – | – | RT §3: CNTERM chem 2016 空间因子; courses 4 inst. each for 方位因子 and 空间因子: no classroom form prevails, so the norm (R12) | approved; verified |
| threshold energy | Ch. 10 | 阈能 | 临界能 [once: no] | 活化能 (trap 18) | – | RT §3: courses 45 (5 inst.) | approved; verified |
| transition state | Ch. 10 | 过渡态 | – | – | 过渡状态 | RT §3: courses 98 (10 inst.) | approved; verified |
| transition-state theory | Ch. 10 | 过渡态理论 | 活化络合物理论 [once: no] | – | – | RT §3: courses 70 (10 inst.) | approved; verified |
| activated complex | Ch. 10 | 活化络合物 | 活化配合物 [once: no] | 配合物 is the current inorganic word; the fixed term keeps 络合物 | – | RT §3: CNTERM metallurgy 2019; courses 67 (5 inst.) | approved; verified |
| potential-energy surface | Ch. 10 | 势能面 | – | – | – | RT §3: courses 74 (6 inst.) | approved; verified |
| reaction coordinate | Ch. 10 | 反应坐标 | – | progress of the reaction 反应进程 (the profile's axis, a looser notion) | – | RT §3: CNTERM chem 2016 | approved; verified |
| progress of the reaction (axis, alt text) | 10.4, Fig. 3 | 反应进程 | – | 反应进度 (ξ), 反应历程 (mechanism) | trap 1 | RT §3: courses 9 in four institutions of two lineages (CTBU, SCNU, ZUST one lineage; PKU) | provisional (native); verified |
| barrier, energy barrier | 10.4 | 能垒 | 能峰 [once: no] | 势垒 (quantum tunneling; trap 11) | 能障 (biochemistry) | RT §3: courses 17 (4 inst.) | approved; verified |
| height of the barrier (above reactants or products) | 10.4, Fig. 3 | 能垒高度; 能垒的高度 | – | activation energy 活化能, which 10.4 links to it only "roughly" (trap 18); 势垒高度 (quantum mechanics) | – | plain phrase; added in 0.2 for trap 18 | approved; not verified |
| level (the height of the reactant or product line in an energy profile) | 10.4 long description | 反应物（产物）水平线; 所在高度 | – | 能级 = a quantized energy level (Part III, Ch. 25), another notion | 能级 here | decider (fidelity R44.5) | approved; not verified |
| top of the barrier | 10.4, Fig. 3 | 能垒的最高点 (0.3; was 能垒顶部); heights as differences: 能垒最高点与反应物的能量之差 | – | 马鞍点, 活化络合物 (transition-state theory; 10.4 names neither) | 能垒顶部 (顶部 0 in the course texts) | style_zh.md R39a item 8; CO B: 顶部 0, 之差/差值 31 / 6 inst; 势垒顶 1, 能峰 4 | approved; not verified |
| activation energy | 10.4 title, throughout | 活化能 | – | 能垒高度 (barrier height), 阈能 (threshold energy): trap 18 | 激活能 (materials science, where CNTERM gives 活化能 as 又称) | RT §3, RN §10: CNTERM chem 2016; courses 464 (15 inst.) | approved; verified |
| forward / reverse activation energy | 10.4, Fig. 3 | 正反应活化能 / 逆反应活化能 | – | – | – | RT §3: SCNU, DXHX | approved; not verified |
| apparent activation energy | Ch. 10 | 表观活化能 | 实验活化能 [once: no] | – | – | RT §3: CNTERM metallurgy 2019; courses 32 (6 inst.) | approved; verified |
| local activation energy (E_a at one temperature, Eq. 10.x) | 10.4, CSV head, C10.x | 局部活化能 | – | the phrase 该温度下的活化能 in running text where it reads better | 瞬时活化能 (wrong sense) | RT §3: 0 hits; courses give the IUPAC definition as "活化能的定义" (SCNU, Nankai) | provisional (native); not verified |
| negative activation energy | 10.4 | 负活化能 | – | – | – | memory | provisional (no source); not verified |
| Arrhenius (the name) | throughout | 阿伦尼乌斯, Latin once per chapter (R49) | – | – | 阿仑尼乌斯 (29, 7 inst.), 阿累尼乌斯 (7), 阿瑞尼斯 (WP person title, a Taiwan form): spelling split by institutions, so the norm (R12) | RT §2 item 1: CNTERM, WP; courses 36 (6 inst.) | provisional (native); verified |
| Arrhenius equation | 10.4 | 阿伦尼乌斯公式 | 阿伦尼乌斯方程 [once: yes] (CNTERM, WP title) | Arrhenius expression (trap 9) | – | RT §2 item 1: courses …公式 54 (9 inst.) against …方程 5 (4 inst.): the classroom form clearly prevails (R12) | provisional (native); verified |
| Arrhenius plot | 10.4 title, Fig. 1 | 阿伦尼乌斯图 | – | the action 以 ln k 对 1/T 作图 (courses 14, 3 inst.) in running text | – | RT §2 item 8: no course noun; page titles only (search summary) | provisional (native); not verified |
| Arrhenius expression (an evaluated k(T) of Arrhenius form) | 10.4, Fig. 2 | 阿伦尼乌斯表达式 | – | the Arrhenius equation (trap 9) | – | no source | provisional (no source); not verified |
| Arrhenius line (figure) | Fig. 2 | 阿伦尼乌斯直线 | – | – | – | no source | approved; not verified |
| pre-exponential factor | 10.4 | 指前因子 | – | – | 指数前因子 (0) | RT §3: CNTERM agronomy 2025; courses 54 (11 inst.) | approved; verified |
| frequency factor | 10.4 ("also called") | 频率因子 | – | – | named because the English names it (R13) | RT §3: courses 8 (5 inst.) "故又称为频率因子" | approved; verified |
| Boltzmann factor | (not named in 10.4) | 玻尔兹曼因子 | – | – | – | RT §3: CNTERM phys 2019 | approved; verified |
| Maxwell–Boltzmann distribution | 10.4 | 麦克斯韦-玻尔兹曼分布 | – | "the tail of the distribution" 分布的高能尾部 | – | RT §3: CNTERM phys 2019 | approved; verified |
| energy profile | 10.4, Fig. 3 | 能量剖面图 | – | 势能剖面图 = a cut through a potential-energy surface (one lineage, 4); the English says "energy", not potential energy | – | RT §2 item 8 | provisional (native); not verified |
| forward / reverse reaction | 10.4 | 正反应 / 逆反应 | 正向反应 / 逆向反应 [once: no] | – | – | RT §3: CNTERM chem 2016; courses 21, 76 | approved; verified |
| reversible (step) | 10.4 ("a single reversible step") | 可逆的基元反应 | – | opposing reactions 对峙反应 (the kinetic scheme A ⇌ B) | – | RT §3: 可逆反应 courses 21 (3 inst., lineages not recorded) | approved; not verified |
| opposing reactions | Ch. 10 | 对峙反应 | 对行反应 [once: no] | 可逆反应, the general word | – | RT §3: courses 71 (8 inst.) | approved; verified |
| parallel reactions; "two paths side by side" | 10.4 | 平行反应; 两条并行的反应路径 | – | – | – | RT §3: CNTERM metallurgy 2019; courses 77 (7 inst.) | approved; verified |
| consecutive reactions; "a sequence of steps" | 10.4 | 连串反应; 一系列连续的步骤 | 连续反应 [once: no] (SCNU 36 of 56) | – | – | RT §3: courses 连串 13 (6 inst.) | approved; verified |
| chain reaction | Ch. 10 | 链反应 | 连锁反应 [once: no] | 链式反应 = nuclear chain reaction | – | RT §3: courses 128 (9 inst.) | approved; verified |
| detailed balance | 10.4 derivation (not named) | 细致平衡 | – | 微观可逆性 = microscopic reversibility, a related principle | – | RT §3: CNTERM phys 2019 | approved; verified |
| flash photolysis | Ch. 10 | 闪光光解 | – | – | – | RT §3: CNTERM phys 2019 | approved; verified |
| relaxation method | Ch. 10 | 弛豫法 | – | – | – | RT §3: CNTERM chem 2016 | approved; verified |
| flow tube; flow-tube measurements | 10.4 | 流动管; 流动管测量 | – | 快速流动管 (fast-flow tube) | – | search summary only | provisional (no source); not verified |
| high-pressure limit | 10.4, practice | 高压极限 | – | k∞ = 高压极限速率常数 | – | memory | provisional (no source); not verified |
| third body | Ch. 10 | 第三体 | – | – | – | RT §3: PKU 2 | approved; not verified |
| Lindemann mechanism | Ch. 10 | 林德曼机理 | – | – | – | RT §3: CNTERM chem 2016 | approved; verified |
| recombination (of radicals) | 10.4 | 复合; 自由基复合 | – | – | 重组 (genetic recombination) | RT §3: courses 复合 8 inst., 自由基复合 3 inst. | approved; verified |
| association (reverse of dissociation) | P10.x | 缔合 | – | recombination of radicals 复合 (the practice item's context is NO₂ + NO₃ → N₂O₅, a radical association: Part B) | – | RT §3: CNTERM chem 2016 缔合反应 | approved; verified |
| dissociation | 10.4, practice | 解离 | 离解 [once: no] (WP title) | – | one form for one notion | RT §3: GB 8-47 解离度; courses 30 (6 inst.) | approved; verified |
| radical, free radical | 10.4 | 自由基 | 游离基 [once: no] (old) | – | – | RT §3: CNTERM; courses 103 (8 inst.) | approved; verified |
| catalyst | Ch. 10 | 催化剂 | – | – | – | RT §3: CNTERM; courses 204 (9 inst.) | approved; verified |
| temperature coefficient (of k) | 10.4 ("this forward temperature coefficient") | 温度系数 | – | – | – | RT §3: courses 7 (4 inst.) | approved; verified |
| the rule that rates double per 10 K | 10.4 misconception | 0.3 (R43, adapted; OS 2026-12-01): the rule as Chinese courses teach it, **范特霍夫近似规则**: 温度每升高 10 K（the 10 K from `\val`），反应速率增大到原来的 2～4 倍; the computed case stays the doubling, introduced as the lower end (以下限两倍为例). Was: the English's description, translated, no name | – | the course texts' names 范霍夫近似规律/规则, 范托夫经验规则, 经验范特霍夫规则 (not used: R49 spelling, trap 12) | 增加 2～4 倍 (the course texts' own form, read as 3–5 times by careful usage; R46); 加倍 as the statement of the rule | CO I: the rule named 9 times in 6 inst, 2～4 倍 5 / 3 inst; RT §2 item 7 | approved (adaptation decided by OS); not verified |
| amount concentration | 10.4 | 浓度 (物质的量浓度 in a definition) | – | – | – | RT §3: GB 8-13 | approved; verified |
| number concentration (molecule cm⁻³) | units | 分子浓度 | 数密度 [once: no] | – | – | RT §3: GB 3102.8; CNTERM chem 2016 数密度 | approved; verified |
| concentration units (rate constants in) | 10.4 derivation | 浓度单位 | – | pressure units 压力单位 | – | plain phrase | approved; not verified |
| endothermic / exothermic (step) | 10.4 | 吸热 / 放热 (吸热的基元反应) | – | – | 吸能, 放能 (nuclear physics) | RT §3: courses 4, 5 inst. | approved; verified |
| equilibrium constant in concentrations K_c | opener, 10.4 | 浓度平衡常数 K_c | 经验平衡常数 [once: no] | the thermodynamic K 标准平衡常数 (R44.5) | – | RT §3: ZJU, ZUST; DXHX | approved; not verified |
| integrated van 't Hoff equation | 10.4 | 范特霍夫方程的积分式 | – | – | – | RT §3: SCNU "定积分式" | approved; not verified |

## B. Section 10.4: data, fitting, graphs, chemistry, atmosphere

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| slope | 10.4 | 斜率 | – | – | 边坡 (CNTERM geology hit) | RT §4: courses 39 (8 inst.) | approved; verified |
| intercept | 10.4 | 截距 | – | – | – | RT §4: CNTERM; courses 9 (6 inst.) | approved; verified |
| straight line | 10.4 | 直线 | – | – | – | RT §4: courses 74 (10 inst.) | approved; verified |
| linearize; linearizing an equation | 10.4 Math note | 线性化 | 直线化 [once: no] | – | – | RT §4: SDU 1; Nankai 1 for the synonym; WP | approved; not verified |
| least-squares method | 10.4 | 最小二乘法 | – | – | – | RT §4: CNTERM surveying 2020 | approved; verified |
| least-squares line (fit) | 10.4, Fig. 1 | 最小二乘拟合直线 | – | – | – | no source | approved; not verified |
| fit (noun, verb) | 10.4 | 拟合 | – | – | – | RT §4: CNTERM metallurgy 2019 曲线拟合 | approved; verified |
| unweighted / weighted fit | 10.4 | 不加权拟合 / 加权拟合 | – | – | – | RT §4: CNTERM management science 2016 加权最小二乘法 | approved; not verified |
| variance | 10.4 | 方差 | – | – | – | RT §4: CNTERM | approved; verified |
| weighting by the inverse variance | 10.4 | 按方差的倒数加权 (逆方差加权) | – | – | – | RT §4: WP only | approved; not verified |
| uncertainty, stated uncertainty | 10.4 | 不确定度; 给出的不确定度 | – | error 误差 (trap 16) | 误差 for an uncertainty | RT §4: CNTERM agronomy 2025 测量不确定度 (metrology) | approved; verified |
| relative uncertainty | 10.4, constants page | 相对不确定度 | – | relative standard uncertainty 相对标准不确定度 (CODATA's full name; the English page says "relative uncertainty") | – | RT §4: CNTERM electric power 2020 | approved; verified |
| error bar | Figs. 1, 2 | 误差棒 | 误差线 [once: no] | – | – | RT §4: CNTERM astronomy 2024 | approved; verified |
| scatter (of the points about the line) | 10.4, long description | 相对拟合值的偏差 (换算为 k 值时，各测量值相对拟合值的偏差约为 #n%; style R46) | – | a distance on the ln k axis, which the English does not mean | 离散 (also "discrete"); 各点偏离直线约为 k 的 #n% (ambiguous) | RT §4 | approved; not verified |
| extrapolation | 10.4 | 外推 | – | "extended" (a line drawn beyond its range) 延长 | – | RT §4: CNTERM phys 2019 | approved; verified |
| measured value | 10.4, figures | 测量值 | 实验值 [once: no] | – | – | RT §4: courses 实验值 29 (4 inst.); 测量值 no count | approved; not verified |
| evaluated (data, expression, rate constant) | 10.4 | 推荐的 (推荐的阿伦尼乌斯表达式, 推荐值); first use 经数据评估推荐的 | – | – | 经评估的 (a native chemist did not know it; 0.3.1, R2b, 2026-12-01) | RT §4: 0 hits; CODATA 推荐值 | provisional (native); not verified |
| fitted (value, line, expression "fitted to measurements") | 10.4, Figs. 1, 2 | 拟合值; 拟合得到的 (由……拟合得到) | – | evaluated 推荐的; measured 测量值 (trap 20) | – | plain phrase (拟合 verified above); added in 0.2 | approved; not verified |
| recommended ("is recommended only between a and b") | 10.4 | 推荐 (仅在 a～b 之间推荐使用) | – | evaluated 推荐的 (trap 20; the verb 推荐使用 marks the range advice) | – | plain phrase; CODATA 推荐值 (§D) is the same word; added in 0.2, row revised in 0.3.1 | approved; not verified |
| three-parameter expression | 10.4, Fig. 2 | 三参数表达式 | – | 修正的阿伦尼乌斯公式 is an attested name of this form; the English deliberately says "three-parameter expression" | do not substitute | RT §4: WHXB-2017 改进Arrhenius 5 | approved; not verified |
| inverse temperature (axis) | Figs. 1, 2 | 温度倒数 | – | – | – | RT §4: 0 hits; courses write "1/T" (32, 9 inst.) | provisional (native); not verified |
| thermodynamic (absolute) temperature | 10.4 ("the absolute temperature rose by only …") | 热力学温度 | – | – | 绝对温度 (SCNU 9; GB says 热力学温度) | RT §4: GB 3102.4 4-1; CNTERM | approved; verified |
| mean speed (of molecules) | 10.4 | 平均速率 | – | velocity 速度 (trap 4) | – | GB 3102.8 速率 for speed (memory of the table) | approved; not verified |
| nominal temperature | 10.4 | 标称温度 | – | – | 名义温度 | memory | provisional (no source); not verified |
| consistency check | 10.4 | 一致性检验 | – | an independent test 独立检验 (the English contrasts the two) | – | RT §4: CNTERM computer science 2018 (another field) | approved; not verified |
| schematic, not to scale | Fig. 3 caption | 示意图，未按比例绘制 | – | – | – | RT §4: 示意图 courses 20 (5 inst.) | approved; verified |
| rule of thumb | 10.4 | 经验规则 | 经验法则 [once: no] | – | – | RT §4: courses 2 inst. | approved; not verified |
| fractional rise (of k) per kelvin | 10.4, P10.x | 每开尔文的相对增长率 | – | – | – | no source | approved; not verified |
| slope read off a graph: a fall of d over a run of r, per unit of the axis | 10.4, P10.x | 下降 d，横坐标变化 r；每单位横轴刻度 | – | – | – | plain phrase | approved; not verified |
| minimum (of k as a function of T) | 10.4 | 极小值 | – | 最小值 (trap 13) | – | memory (mathematics) | approved; not verified |
| room temperature | 10.4 | 室温 | 常温 [once: no] | – | – | RT §4: courses 14 (5 inst.) | approved; verified |
| ice bath | P10.x | 冰浴 | 冰水浴 [once: no] | – | – | RT §4: CNTERM cross-strait chem. eng. 2017 | approved; verified |
| flame | C10.x | 火焰 | – | – | – | RT §4: PKU 4 | approved; not verified |
| gas canister ("canister A", "canister B") | 10.4, figs., practice | 钢瓶 (钢瓶 A, 钢瓶 B; 0.3, was 气瓶) | – | 气瓶 = the word of the safety regulations | 罐, 气瓶 | R42 (0.3): the teaching-lab and lab-course word for a compressed-gas cylinder (气体钢瓶, 钢瓶减压阀; memory); course texts 0 and 0; the second opinion preferred 钢瓶; RT §4: WP 气瓶 | provisional (native); not verified |
| hydroxyl radical | 10.4 | 羟自由基 | 羟基自由基 [once: no] | OH 自由基 (atmospheric papers write the formula; the book writes OH in formulas) | 氢氧自由基 | RT §4: CNTERM biochemistry 2024; WP title | provisional (native); verified |
| methane | 10.4 | 甲烷 | – | – | – | RT §4: CNTERM; courses 12 (4 inst.) | approved; verified |
| methyl radical | 10.4 | 甲基自由基 | – | – | – | memory | approved; not verified |
| hydrogen-atom abstraction ("pulls a hydrogen atom off methane") | 10.4 | 从甲烷上夺取一个氢原子 (phrase) | – | the term 夺氢反应 / 氢提取反应 (WHXB-2017) | do not turn the English phrase into a term | RT §4 | approved; not verified |
| nitric oxide NO | 10.4, practice | 一氧化氮 | – | – | – | RT §4: CNTERM physiology 2020 | approved; verified |
| nitrogen dioxide | 10.4 | 二氧化氮 | – | – | – | RT §4: CNTERM atmospheric science 2009 | approved; verified |
| dinitrogen tetroxide | 10.4 | 四氧化二氮 | – | – | – | RT §4: WP; systematic name | approved; not verified |
| dinitrogen pentoxide | P10.x | 五氧化二氮 | – | – | – | RT §4: CNTERM cross-strait atmospheric 2020; courses 4 (3 inst.) | approved; verified |
| nitrate radical NO₃ | 10.4, practice (formula only) | 三氧化氮 | – | NO₃ 自由基 | 硝酸根 (the ion) | RT §4: WP | approved; not verified |
| ozone | 10.4 | 臭氧 | – | – | – | RT §4: CNTERM | approved; verified |
| oxidation of nitric oxide | P10.x | 一氧化氮的氧化 | – | – | – | RT §4: 氧化 60 (8 inst.); a plain phrase, the phrase itself not counted | approved; not verified |
| smog (practice item label only) | label | 光化学烟雾 | – | – | not printed | RT §4: CNTERM geology 2026 | approved; verified |
| nitric oxide from traffic | P10.x | 机动车排放的一氧化氮 | – | – | – | plain phrase | approved; not verified |
| troposphere; upper troposphere | 10.4 In practice | 对流层; 对流层上层 | 对流层上部 [once: no] | – | – | RT §4: CNTERM forestry 2016, cross-strait atmospheric 2020 | approved; verified |
| parcel of air | 10.4 In practice | 气块 | – | air mass 气团, another notion | – | RT §4: CNTERM atmospheric science 2009 | approved; verified |
| near the (warm) surface; at the ground | 10.4 In practice | 近地面; 地面 | – | – | 表面 (a surface in general) | plain phrase | approved; not verified |
| climate model | 10.4 In practice | 气候模式 | 气候模型 [once: no] (WP title) | – | – | RT §4: CNTERM grassland science 2022; meteorology says 模式 for numerical models (memory) | provisional (native); not verified |
| air-quality model | 10.4 In practice | 空气质量模式 | 空气质量模型 [once: no] | – | – | follows climate model | provisional (native); not verified |
| the reaction that removes methane from the air | opener | 去除大气中甲烷的反应 | – | – | – | plain phrase | approved; not verified |
| amoxicillin | opener | 阿莫西林 | – | – | – | RT §4: CNTERM infectious diseases 2019 | approved; verified |
| dose (of a drug) | opener | 剂量 | – | – | – | memory | approved; not verified |
| carbon-14 | opener | 碳-14 | – | ¹⁴C (formula) | – | RT §4: WP; courses 14C 3 inst. | approved; not verified |
| charcoal | opener | 木炭 | – | – | 活性炭 (activated carbon; CNTERM's hit) | RT §4: WP | approved; not verified |
| general chemistry (the course) | 10.4, preface | 普通化学 | – | Chinese first-year courses are often called 无机化学 or 大学化学 | – | RT §8: ZJU course name | provisional (native); not verified |

## C. Thermodynamics and mathematics that 10.4 and the opener refer back to

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ideal gas | opener, 10.4 | 理想气体 | – | – | 完美气体 | RT §5: CNTERM; courses 57 (8 inst.) | approved; verified |
| ideal gas law | opener | 理想气体状态方程 | 理想气体定律 [once: no] (GB 8-36, CNTERM phys 2019) | – | – | RT §5: courses 7 (3 inst., lineages not recorded) against 0; WP title; CNTERM phys 2019 and GB 8-36 name the synonym, not this form | approved; not verified |
| distribution of molecular speeds | opener | 分子速率分布 | – | 麦克斯韦速率分布 (the named form) | 速度分布 (trap 4) | RT §5: SDU 3 | approved; not verified |
| extent of reaction | opener | 反应进度 | – | progress of the reaction 反应进程 (trap 1) | – | RT §5: GB 8-29; courses 20 (6 inst.) | approved; verified |
| reaction enthalpy | opener | 反应焓 | – | heat of reaction 反应热 (general chemistry; trap 8) | – | RT §5: courses 13 (3 inst., lineages not recorded); WP | approved; not verified |
| standard reaction enthalpy Δ_rH° | 10.4 | 标准摩尔反应焓 | 标准反应焓 [once: no] | – | – | RT §5: ZUST 5, ZJU 1; GB 8-7.2 pattern | approved; not verified |
| internal energy U | opener | 热力学能 | 内能 [once: yes] (at the definition, Ch. 2) | – | trap 3 | RT §2 item 5: GB 3102.4, GB 8-7.1; CNTERM; courses 33 (6 inst.) against 6 | approved; verified |
| standard reaction internal energy Δ_rU° | 10.4 | 标准摩尔反应热力学能 | – | – | – | RT §5: built on the GB pattern; DXHX "反应的摩尔热力学能变" | approved; not verified |
| energy of reaction (10.4's general phrase) | 10.4, Fig. 3 caption, derivation title | 反应的能量变化 | – | Δ_rU° or Δ_rH° where the English names them | 反应能, 反应热 (trap 8) | decider (fidelity R44.5) | approved; not verified |
| enthalpy of formation | 10.4 | 生成焓 (标准摩尔生成焓 for Δ_fH°) | – | – | – | RT §5: WP; courses 26 (4 inst.) | approved; verified |
| enthalpy of vaporization Δ_vapH | 10.4 | 摩尔蒸发焓 | 汽化焓 [once: no]; 气化焓 [once: no] | – | – | RT §5: three spellings, no course count; CNTERM metallurgy 2019 气化焓 | provisional (native); not verified |
| vapor pressure | 10.4 | 蒸气压 | 饱和蒸气压 [once: no] | – | 蒸汽压 (trap 5) | RT §5: CNTERM anesthesiology 2024; courses 3 (2 inst.) | approved; verified |
| equilibrium constant | opener, 10.4 | 平衡常数 | – | – | 平衡常量 (trap 2) | RT §5: courses 113 (9 inst.) | approved; verified |
| thermodynamic equilibrium constant K | 10.4 derivation | 标准平衡常数 | 热力学平衡常数 [once: no] | K_c 浓度平衡常数 | – | RT §5: GB 8-30; courses 29 (4 inst.) | approved; verified |
| van 't Hoff equation | opener, 10.4 | 范特霍夫方程 | 范特霍夫等压方程 [once: yes] (at the definition, Ch. 8) | 范特霍夫等温方程 = the reaction isotherm (trap 12) | 范托夫, 范霍夫 | RT §5: WP title; ZJU 2, Nankai 1 | approved; not verified |
| ion product of water K_w | opener | 水的离子积 | – | – | – | memory | provisional (no source); not verified |
| activity | 10.4 | 活度 | – | – | 活性度 (Taiwan) | RT §5: GB 8-23; courses 27 (4 inst.) | approved; verified |
| standard concentration c° | 10.4 | 标准浓度 | – | – | – | RT §5: CNTERM chem 2016; GB 8-23 note | approved; verified |
| standard pressure p° | 10.4, constants | 标准压力 | – | – | 标准压强 (trap 17) | RT §5: CNTERM chem 2016; GB 8-21 | approved; verified |
| standard state | 10.4 | 标准态 | 标准状态 [once: no] | – | – | RT §5: courses 46 (6 inst.) | approved; verified |
| dilute solution | 10.4 | 稀溶液 | – | – | – | RT §5: courses 19 (5 inst.) | approved; verified |
| stoichiometric number; Δν_g | 10.4 | 化学计量数; 气态物质化学计量数之和 Δν_g | – | – | – | RT §5: GB 8-27 | approved; verified |
| natural logarithm | 10.4 | 自然对数 | – | – | – | RT §5: CNTERM math 1993 | approved; verified |
| logarithm of a product / of a ratio | 10.4 Math notes | 积的对数 / 比的对数 (商的对数) | – | – | – | plain phrase | approved; not verified |
| exponential (function); the exponential factor | 10.4 | 指数函数; 指数因子 | – | exponent 指数 (trap 15) | – | RT §5: CNTERM math 1993; courses 指数项 8 | approved; verified |
| exponent | 10.4 | 指数 | – | – | – | RT §5: courses 51 (institutions not counted) | approved; not verified |
| derivative | 10.4 | 导数 | – | – | 衍生物 (a chemical derivative; CNTERM's hit) | RT §5: courses 4 (2 inst.); WP | approved; not verified |
| differentiate with respect to T | 10.4 | 对 T 求导 | – | – | – | RT §5: PKU 2 | approved; not verified |
| chain rule | 10.4 Math note | 链式法则 | – | – | – | RT §5: CNTERM math 1993 | approved; verified |
| common denominator; write over a common denominator | P10.x | 公分母; 通分 | – | – | – | RT §5: CNTERM math 1993; courses 通分 3 (2 inst.) | approved; verified |
| separating variables | opener | 分离变量 | – | – | – | RT §5: WP (Taiwan-style title) | approved; not verified |
| pure number | 10.4 | 纯数 | 量纲一的量 [once: no] (GB's term); 无量纲量 [once: no] | – | – | RT §5: SCNU 1; GB 3102.8 intro | approved; not verified |
| calculus | preface | 微积分 | – | – | – | RT §5: CNTERM math 1993 | approved; verified |
| estimate; the art of the estimate | preface | 估算 | – | – | – | RT §5: courses 34 (7 inst.) | approved; verified |

## D. Constants page (generated; one row per printed name)

Rule (trap 2): each named constant in its GB 3102 form, CNTERM where GB has none; 玻尔 for Boltzmann (CNTERM phys 2019,
newer than GB's 玻耳). The column heads translate the English heads; "exact" is the standard's own word 准确值.

| English | Preferred | True synonym [once] | Context form | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Physical constants (page title); a physical constant | 物理常量 | 物理常数 [once: no] (WP article title) | 基本物理常量 = CODATA's fundamental constants | – | RT §6: CNTERM phys 2019; WP zh-cn heading | provisional (native); verified |
| Constant / Combination / Conversion (column heads) | 常量 / 组合量 / 换算 | – | – | GB tables say 换算因数, not 换算因子 | RT §6 | approved; not verified |
| Quantity/unit (column head) | 量/单位 | – | – | – | RT §6 | approved; not verified |
| CODATA 2022 value / Full value / In this book | CODATA 2022 值 / 完整值 / 本书取值 | – | – | – | RT §6 | approved; not verified |
| Relative uncertainty | 相对不确定度 | – | 相对标准不确定度 (CODATA's full name) | – | RT §6: CNTERM | approved; verified |
| exact | 准确值 | 精确值 [once: no] | – | – | RT §6: GB 3102 intro "准确值" | approved; verified |
| Cesium-133 hyperfine frequency | 铯-133 超精细跃迁频率 | – | – | 銫 (Traditional) | RT §6: search summaries only | provisional (no source); not verified |
| Speed of light in vacuum | 真空中的光速 | – | – | – | RT §6: GB 3102.5 prose | approved; verified |
| Planck constant | 普朗克常量 | 普朗克常数 [once: no] (WP title; common, memory) | – | – | RT §6: GB 9-7; CNTERM phys 2019 | provisional (native); verified |
| Elementary charge | 元电荷 | 基本电荷 [once: no] | – | – | RT §6: GB 8-43, 9-6; CNTERM phys 2019 | approved; verified |
| Boltzmann constant | 玻尔兹曼常数 | 玻耳兹曼常数 [once: no] (GB 1993 spelling); 玻尔兹曼常量 [once: no] | – | 波兹曼常数 (Taiwan) | RT §6: GB 8-37 (常数); CNTERM metallurgy 2019; courses 2 | approved; verified |
| Avogadro constant | 阿伏加德罗常数 | 阿伏伽德罗常量 [once: no] (WP title) | – | – | RT §6: GB 8-4; courses 2 (PKU, SCNU) | approved; verified |
| Luminous efficacy | 光视效能 | 发光效能 [once: no] | – | – | RT §6: GB 3102.6; CNTERM phys 2019 | approved; verified |
| Reduced Planck constant | 约化普朗克常量 | 约化普朗克常数 [once: no] | – | – | RT §6: GB 9-7 note (unnamed); follows Planck | provisional (native); not verified |
| Gas constant | 摩尔气体常数 | 气体常数 [once: no] | – | – | RT §6: GB 8-36; CNTERM chem 2016 | approved; verified |
| Faraday constant | 法拉第常数 | 法拉第常量 [once: no] | – | – | RT §6: GB 8-45; CNTERM chem. eng. 2023 | approved; verified |
| Electron mass | 电子质量 | 电子静质量 [once: no] | – | – | RT §6: GB 9-5.1 | approved; verified |
| Proton mass | 质子质量 | 质子静质量 [once: no] | – | – | RT §6: GB 9-5.2 | approved; verified |
| Atomic mass constant | 原子质量常量 | – | – | – | RT §6: GB 9-4.2; CNTERM chem 2016 | approved; verified |
| Vacuum permittivity | 真空电容率 | 真空介电常数 [once: no] (GB's first form) | – | – | RT §6: CNTERM phys 2019; GB 3102.5 parenthesis; WP title | approved; verified |
| Bohr radius | 玻尔半径 | – | – | – | RT §6: GB 9-8; CNTERM phys 2019 | approved; verified |
| Hartree energy | 哈特里能量 | – | – | – | RT §6: GB 9-10; CNTERM phys 2019 | approved; verified |
| Rydberg constant | 里德伯常量 | 里德伯常数 [once: no] | – | – | RT §6: GB 9-9; CNTERM phys 2019; WP title | approved; verified |
| Fine-structure constant | 精细结构常数 | – | – | – | RT §6: GB 9-26 (dimensionless: 常数) | approved; verified |
| Bohr magneton | 玻尔磁子 | – | – | – | RT §6: GB 9-11.2; CNTERM phys 2019 | approved; verified |
| Electron g-factor | 电子 g 因子 | – | – | GB 9-13.1 writes g 因数 | RT §6: CNTERM phys 2019 g 因子 | approved; verified |
| Combinations at T = 298.15 K | T = 298.15 K 时的组合量 | – | – | the number as in the source (R1) | RT §6 | approved; not verified |
| Molar thermal energy RT | 摩尔热能 | – | – | – | RT §6: coinage, as in English | provisional (no source); not verified |
| Thermal energy per molecule k_BT | 每个分子的热能 | – | – | – | RT §6 | approved; not verified |
| The same in electron volts | 以电子伏特表示 | – | – | – | RT §6: GB 3100 table 6 电子伏 | approved; verified |
| Thermal voltage RT/F | 热电压 | – | – | – | RT §6: WP redirect only | approved; not verified |
| Energy per tenfold change in K, RT ln 10 | K 每变化十倍所对应的能量 | – | – | 十倍 from the English word "tenfold" (R24) | RT §6 | approved; not verified |
| Thermal energy as a wavenumber | 以波数表示的热能 | – | – | – | RT §6: GB 3102.6 波数 | approved; verified |
| Ideal-gas molar volume, p° = 1 bar | 理想气体摩尔体积，p° = 1 bar | – | – | bar unchanged (questions A item 5) | RT §6: GB 8-6 摩尔体积 | approved; verified |
| Electron volt as a molar energy | 电子伏特对应的摩尔能量 | – | – | – | RT §6 | approved; not verified |
| Molar energy per wavenumber | 单位波数对应的摩尔能量 | – | – | – | RT §6 | approved; not verified |
| Photon energy times wavelength | 光子能量与波长之积 | – | – | – | RT §6 | approved; not verified |
| Second radiation constant | 第二辐射常量 | – | – | – | RT §6: GB 3102.6 | approved; verified |
| Hartree energy in electron volts / as a molar energy | 以电子伏特表示的哈特里能量 / 以摩尔能量表示的哈特里能量 | – | – | – | RT §6 | approved; not verified |
| Standard atmosphere | 标准大气压 | – | 标准大气 = the model atmosphere | – | RT §6: WP; not a legal unit (GB 3100) | approved; not verified |
| Note: "using values recommended by CODATA" | CODATA 推荐值 | – | – | CODATA stays Latin, not expanded (the English does not expand it) | RT §6 | approved; not verified |
| Note: "an ellipsis means that its digits continue" | 省略号表示其后还有数字 | – | – | – | RT §6 | approved; not verified |

## E. Units as words (alt texts, long descriptions, rare prose)

Symbols never change (R17). Spoken names: the GB name in full, without dropping the bracketed part where the short
form would mislead (开 alone reads as "open"). Source: GB 3100, GB 3102 (RT §7, opened).

| Unit | Spoken / written name | GB form | Note | Status |
| --- | --- | --- | --- | --- |
| K | 开尔文 | 开[尔文] | never the bare 开 | approved; verified |
| J, kJ | 焦耳, 千焦 | 焦[耳] | – | approved; verified |
| kJ mol⁻¹ | 千焦每摩尔 | 千焦[耳]每摩[尔] | – | approved; verified |
| J K⁻¹ mol⁻¹ | 焦耳每摩尔开尔文 | 焦[耳]每摩[尔]开[尔文] | – | approved; verified |
| mol | 摩尔 | 摩[尔] | – | approved; verified |
| s; min | 秒; 分钟 | 秒; 分 | 分钟 in prose and speech (分 alone is ambiguous); symbol min unchanged | approved; verified |
| L | 升 | 升 | – | approved; verified |
| bar | 巴 (symbol bar) | remarks column only, 1 bar = 10⁵ Pa | not a legal unit in China; the values stay in bar (questions A item 5) | approved; verified |
| atm | 标准大气压 | not listed | – | approved; not verified |
| eV | 电子伏特 | 电子伏 | 电子伏特 in speech, as CNTERM 电子伏[特] | approved; verified |
| Hz, C, V, T, F m⁻¹, lm W⁻¹ | 赫兹, 库仑, 伏特, 特斯拉, 法拉每米, 流明每瓦特 | 赫[兹], 库[仑], 伏[特], 特[斯拉], 法[拉]每米, 流[明]每瓦[特] | constants page only | approved; verified |
| m, cm, nm, μm; kg | 米, 厘米, 纳米, 微米; 千克 | as written | 公斤 colloquial | approved; verified |
| cm³ molecule⁻¹ s⁻¹ | 立方厘米每分子每秒 | – | symbol keeps Latin "molecule" (R19) | approved; not verified |
| cm⁶ molecule⁻² s⁻¹ | 六次方厘米每平方分子每秒 | – | a long-description form; rephrase if clumsy **[native]** | provisional (no source); not verified |
| % | % (spoken by the screen reader as 百分之…) | – | no space (R20) | approved; verified |

## F. Front matter and book apparatus

| English | Where | Preferred | True synonym [once] | Context form | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Physical Chemistry (title, the field) | title, cover | 物理化学 | 物化 [once: no] (slang) | – | – | RN §10, RT §8: CNTERM; every source | approved; verified |
| A living, adaptable textbook | subtitle | 持续更新、可改编的教科书 | – | – | back-translation in style_zh R53 | decider | provisional (native); not verified |
| thermodynamics | parts, preface | 热力学 | – | – | – | RT §8: CNTERM | approved; verified |
| kinetics (part title, course) | parts, preface | 化学动力学 | 动力学 [once: no] in running text after the first use | – | – | as chemical kinetics in §A: CNTERM chem 2016; courses 205 (12 inst.) | approved; verified |
| quantum mechanics | parts, preface | 量子力学 | – | 量子化学, 结构化学 = course names of other scope | – | RT §8: CNTERM phys 2019 | approved; verified |
| spectroscopy | parts, preface | 光谱学 | – | 波谱学 (leans to NMR) | – | RT §8: CNTERM astronomy 2024; WP | approved; verified |
| statistical mechanics | parts, preface | 统计力学 | – | 统计热力学 = statistical thermodynamics, a narrower scope | – | RT §8: CNTERM phys 2019 | approved; verified |
| undergraduate; two-semester course | preface | 本科; 两学期课程 | – | – | – | RT §8 | approved; not verified |
| introductory physics | preface | 大学物理 | – | – | – | memory | provisional (native); not verified |
| chemistry, biochemistry, chemical engineering | preface | 化学、生物化学、化学工程 | – | – | – | RT §8: CNTERM | approved; verified |
| copyright | small print | 版权 | – | – | – | RT §8 | approved; not verified |
| Creative Commons Attribution 4.0 International License (CC BY 4.0) | small print | 知识共享 署名 4.0 协议国际版（CC BY 4.0） | – | the deed's verbs: 共享 (share), 演绎 (adapt), 署名 (credit) | – | RT §8: CC deed zh-hans, page read | approved; verified |
| MIT License | small print | MIT 许可证 | – | – | – | RT §8: WP redirect | approved; not verified |
| repository | small print, instructors | 存储库 | 仓库 [once: no] | – | – | RT §8: GitHub Docs zh, page read | approved; verified |
| fork | instructors | 复刻 | 派生 [once: no] | – | – | RT §8: GitHub Docs zh | approved; verified |
| pull request | instructors | 拉取请求 | – | – | – | RT §8: GitHub Docs zh | approved; verified |
| issues (issue list) | small print, instructors | 议题 | – | – | 问题 (ambiguous in running text) | RT §8: GitHub Docs zh uses both | approved; verified |
| Corrections and suggestions | small print | 勘误与建议 | – | – | – | plain phrase | approved; not verified |
| Online edition (HTML); web edition | small print, Try it | 在线版（HTML）; 在线版 | – | – | 网页版 beside 在线版 | RT §8 | approved; not verified |
| Source files, data, and scripts | small print | 源文件、数据和脚本 | – | – | – | RT §8 | approved; not verified |
| Suggested citation | small print | 建议引用格式 | – | – | – | memory | provisional (no source); not verified |
| DOI; Zenodo | small print | DOI; Zenodo (Latin) | – | – | not expanded (the English does not expand them) | RT §8 | approved; not verified |
| accessibility | small print, preface | 无障碍 | – | – | 通达性 (economics) | RT §8: WCAG 2.1 Chinese translation (W3C authorized) | approved; verified |
| WCAG 2.1 level AA | small print | 《Web 内容无障碍指南》（WCAG）2.1 AA 级 | – | – | – | RT §8: W3C authorized translation, title and "AA 级" | approved; verified |
| screen reader | preface | 屏幕阅读器 | – | – | 萤幕阅读器 (Taiwan) | RT §8: WCAG zh | approved; verified |
| alt text; text description | preface | 替代文本; 文字描述 | – | – | – | RT §8: WCAG zh SC 1.1.1 | approved; verified |
| reflow (to a 320-pixel-wide screen) | small print, instructors | 重排 | – | – | – | RT §8: the WCAG zh rendering looked odd | provisional (native); not verified |
| tagged PDF; PDF/UA-2; MathML | small print, preface | 带标签的 PDF; PDF/UA-2; MathML | – | – | standards in Latin | RT §8 | provisional (native); not verified |
| color-vision deficiency | preface | 色觉缺陷 | 色觉异常 [once: no] | – | 色盲 (narrower) | RT §8: WP redirect | approved; not verified |
| language model; large language model | small print, instructors | 语言模型; 大语言模型 | 大型语言模型 [once: no] | – | 大模型 (colloquial) | RT §8: WP only | approved; not verified |
| AI agent(s) | preface, instructors, PILOT sentence | 智能体 | – | – | 代理 (also "proxy") | RT §8: CNTERM management science 2016 (multi-agent sense) | approved; verified |
| token (of a language model) | authors | 词元 | – | – | – | RT §8: CNTERM computer science 2026 | approved; verified |
| parameter count | authors | 参数量 | – | – | – | memory | provisional (no source); not verified |
| generative image model | small print | 生成式图像模型 | – | – | – | RT §8 | approved; not verified |
| script; source files; build | small print, instructors | 脚本; 源文件; 构建 | – | – | – | RT §8 | approved; not verified |
| typeset | small print | 排版 | – | – | – | RT §8: WP only | approved; not verified |
| specification; rule files | preface, instructors | 规范; 规则文件 | – | – | – | no source | approved; not verified |
| writer, checker, editor (agent roles) | preface, instructors | 撰写者, 检查者, 编辑 | – | editor-in-chief 主编 (not printed) | – | no source | provisional (native); not verified |
| registry (data registry) | preface, instructors | 数据登记库 | – | – | coinage | no source | provisional (native); not verified |
| page budget | preface | 页数预算 | – | – | – | no source | approved; not verified |
| reply letter | small print, preface | 答复信 | – | – | – | no source | provisional (no source); not verified |
| independent review (by ChatGPT) | small print, preface | 独立评审 | – | – | – | RT §8 | approved; not verified |
| chemical waves; spiral wave | small print (cover) | 化学波; 螺旋波 | – | – | – | RT §8: CNTERM | approved; verified |
| Krischer–Eiswirth–Ertl model | small print | Krischer–Eiswirth–Ertl 模型 | – | – | names in Latin (R49.2) | RT §8 | approved; not verified |
| oxidation of carbon monoxide on a platinum (110) surface | small print | 一氧化碳在铂 (110) 表面上的氧化 | – | – | – | RT §8 | approved; not verified |
| oxygen coverage | small print | 氧覆盖度 | – | – | – | RT §8: WP 覆盖度 | approved; not verified |
| numerical simulation | small print | 数值模拟 | – | – | – | RT §8: CNTERM phys 2019 | approved; verified |
| self-organization; complexity | authors | 自组织; 复杂性 | – | – | – | RT §8: CNTERM | approved; verified |
| reaction–diffusion; fluid flow; patterns | authors | 反应-扩散; 流体流动; 斑图 | – | – | – | memory (斑图 the nonlinear-science word) | provisional (native); not verified |
| mathematical modeling; computation | authors | 数学建模; 计算 | – | – | – | RT §8 | approved; not verified |
| biophysics; materials science | authors | 生物物理学; 材料科学 | – | – | – | RT §8: no source recorded | approved; not verified |
| University of Göttingen | authors | 哥廷根大学 | – | – | – | RT §8: WP | approved; not verified |
| Dr. rer. nat. | authors | 自然科学博士（Dr. rer. nat.） | – | – | – | memory | provisional (native); not verified |
| Max-Planck-Institut für Ernährungsphysiologie, Dortmund | authors | 多特蒙德马克斯·普朗克营养生理学研究所 | – | – | coinage from the parts | RT §8 | provisional (native); not verified |
| Florida State University | authors | 佛罗里达州立大学 | – | – | – | RT §8: WP | approved; not verified |
| Cottrell Family Professor of Chemistry | authors | Cottrell 家族化学讲席教授 | – | – | – | memory (讲席教授 = endowed chair) | provisional (native); not verified |
| Fellow of the AAAS | authors | 美国科学促进会会士 | – | – | – | memory for 会士 | provisional (native); not verified |
| Bessel Research Award | authors | 贝塞尔研究奖 | – | – | do not add the awarding foundation: the English does not name it (R37) | search summary | provisional (native); not verified |
| Anthropic, Claude Opus 5.5, ChatGPT, OpenAI | small print, authors | Latin | – | – | not tagged `\en` (names) | RT §8 | approved; not verified |
| NIST Chemistry WebBook | preface | NIST Chemistry WebBook (`\en{}`, an English title) | – | – | not expanded (the English does not expand NIST) | RT §8 | approved; not verified |
| IUPAC | 10.4 | IUPAC | 国际纯粹与应用化学联合会 [once: no] | – | the English uses only the acronym | RT §8 | approved; not verified |
| CODATA | constants | CODATA | – | – | – | RT §8 | approved; not verified |
| semester; chapter; section | preface | 学期; 章; 节 | – | – | – | RT §8: no source recorded (WP 学期) | approved; not verified |
| Tallahassee, Florida | preface | 佛罗里达州塔拉哈西 | – | – | – | memory | provisional (native); not verified |
| Started by Oliver Steinbock (cover) | cover | 由 Oliver Steinbock 发起 | – | – | – | decider | approved; not verified |
| Image credits | small print, back matter | 图片来源 | – | – | – | decider | approved; not verified |

## G. Box and feature names (the forms of style_zh.md §9, one row each, for the counts)

Since 0.2 this section has an evidence column, so that every status cell reads exactly as in A–F (the blind check
of 0.1 drew its frame by the exact status text and missed the five locked rows of G, whose status cells carried
their evidence in parentheses).

| English | Preferred | Evidence | Status |
| --- | --- | --- | --- |
| Why it matters | 本章导读 (was 为何重要, 2026-12-01) | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Before you start | 预备知识 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Sections (opener) | 本章各节 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Key idea | 要点 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Chapter summary | 本章小结 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Derivation | 推导 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Worked example | 例题 | RN §5: 例题 in USTC (23), PKU and PEP (7): three institutions, three lineages (Nankai writes 例) | approved; verified |
| Method | 分析 (0.3; was 思路) | style_zh.md §9 0.3; CO L: no course worked example has a step 思路 (解题思路 2 / 1 inst); 分析： 2 / 1 inst (SCNU) | provisional (native); not verified |
| Answer (step) | 解 | RN §5: 解 in PKU (3), ZUST (2), Nankai (2) and PEP: four institutions, four lineages | approved; verified |
| Your turn | 练习 (0.3; was 练一练) | style_zh.md §9 0.3; CO L: 练习 21 / 4 inst (BUCT, PKU, SCNU, ZUST), 练一练 0 | provisional (native); not verified |
| Answer: (in Your turn) | 答案： | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Quick example | 小算例 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Common misconception | 常见误区 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| In practice | 实际应用 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| A look back | 历史回顾 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| MATH; Math note | 数学; 数学注释 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Practice and challenges; practice item; challenge | 练习与挑战; 练习题; 挑战题 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| (Concept); (Math skill) | （思考题） (0.3; was （概念题））; （数学技能） | style_zh.md §9 0.3; CO L: 思考题 14 / 3 inst (BUCT, PKU, SCNU), 概念题 0; 数学技能 0, no rival | provisional (native); not verified |
| Try it; Try it in the web edition | 动手试试; 在线版中可动手试试 (no 请, R11) | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Show answer; Show solution | 显示答案; 显示解答 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Answers; Solutions (back matter) | 答案; 解答 | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Long description (and data) | 详细描述（和数据） | style_zh.md §9 (RN §11) | provisional (native); not verified |
| Contents; Index | 目录; 索引 | babel's zh-Hans locale; memory (universal) | approved; not verified |
| Figure; Table; Equation (in references) | 图; 表; 式 | RN §5: 图, 表 in Univ. Chem., D2L, PEP, USTC; 式 (n) in Univ. Chem. only (D2L writes 公式) | approved; not verified |
| Section; Chapter; Part | 节; 第 n 章; 第 n 部分 | RN §5: n.n 节 in D2L only; 第 9 章 with Arabic numerals in Nankai only; 第 n 部分 from babel's locale | approved; not verified |

## Counts

<!-- counted by ZH-R's script over the Status cells of sections A-G, 2026-11-26 (0.2) -->
- **316 rows** (A kinetics 76, B Section 10.4 58, C thermodynamics and mathematics 34, D constants page 42, E units 15,
  F front matter 66, G feature names 25), plus 20 trap entries in T.
- **Locked for the pilot (approved; verified): 149** (A 49, B 23, C 19, D 23, E 12, F 21, G 2). Approved but not
  verified (a principle applied, a plain phrase, or evidence that does not reach the verification bar): 102.
  **Provisional: 65**, of them 52 on the native reader's list (7 of these verified: the form is attested, its choice
  over a rival is the question) and 13 with no source.
- Change from 0.1 (162 locked, 86 approved but not verified, 313 rows): 13 rows relabeled "approved; not verified"
  because their evidence does not meet the 0.2 definition (WP only: language model, typeset; no source recorded:
  biophysics, semester/chapter/section; three institutions with unrecorded lineages: pseudo-first-order, reversible
  step, ideal gas law, reaction enthalpy; uncounted: exponent; a plain phrase: oxidation of nitric oxide; in G:
  Contents/Index, Figure/Table/Equation, Section/Chapter/Part); 3 rows added for traps 18 and 20 (barrier height,
  fitted, recommended), all "approved; not verified". No preferred form changed except the scatter wording (B).
- The blind check (`termwork/verify_result.md`) sampled 40 of the 157 locked rows of A–F in 0.1; G was outside its
  frame. Ten of those 157 are no longer locked; none of them was drawn.
- Nothing is decided by OS yet; `checks/questions_zh.md` Part A holds the five items that wait on him.
- Rerun 2 (2026-12-01, not recounted by script): the top-of-the-barrier row moved from "provisional (no source)" to
  "approved; not verified", so approved but not verified 103, provisional 64, with no source 12; rows 316 and locked
  149 unchanged. The 10 K rule row is the one row OS decided (its adaptation, R43).
