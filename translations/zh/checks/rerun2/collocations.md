# Collocations for the 10.4 rewrite: pilot 1 against Chinese course texts (rerun 2, step 1, ZH-M, 2026-12-01)

What this is: the fixed collocations, sentence frames and heading forms that Chinese university course texts use
for the things Section 10.4 says, set beside the wording of pilot 1. Corpus phrases are quoted only as short
collocations (sentence frames and standard collocations are free under R6; no passage is reproduced). The longer
passages behind this table are in the internal file `register_model.md` (not committed).

## Method

- Corpus: the 31 course texts in `termwork/corpus_local/` other than the two Wikipedia leads (sources and
  institutions: `termwork/research_terms.md` §9). 149,235 Chinese characters in all. The two Wikipedia leads
  (`wp_*`) are counted separately and only mentioned where they matter.
- Every count is from a regular-expression search (Python `re`) over the text with all whitespace removed (the
  PDF/PPT extraction inserts spaces and line breaks inside words), run on 2026-12-01. "n / k inst" = n
  occurrences in k institutions. Institutions: SCNU, CTBU, ZUST, Nankai, BUCT, XJU, CQMU, PKU, DXHX (*大学化学*
  2020 article, Shanxi University authors), SDU (*大学化学* 2017 national teaching recommendations), ZJU, HSTC,
  XuetangX, Kaoyan.
- **(L)** marks a count of which all or nearly all hits come from one shared text: scnu_k1–k5, scnu_11, scnu_11b,
  scnu_12, ctbu12, zust10 and zust11 are copies of the same 电子教案 (identical sentences recur across them), so
  their hits count as one source, not three institutions.
- Pilot 1 = `translations/zh/src/` and `strings/ch10_04.py` as of 2026-11-26; file:line refers to those files
  (comment lines skipped). Pilot counts in the rate rows (K) cover the four 10.4 files (6,090 Chinese
  characters).
- The corpus is mostly slide and lecture-note text, much of it interleaved with formula debris, so its
  function-word rates are lower than in continuous prose: 的 occurs 426.8 per 10,000 characters in the corpus
  and 582.9 in pilot 1 (ratio 1.37). A pilot/corpus ratio well above 1.4 or below 0.7 is a difference of style.
  Ratios near 1.4 are not.
- A zero means the search found nothing in 149,235 characters of course text; with this corpus size a zero is
  evidence only for common phrases.

## A. Collision and reaction picture

| English idea (as in 10.4) | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| encounters between OH and CH4 | 相遇 (ch10_04:16 "羟自由基与甲烷分子的相遇") | 碰撞; 分子间的相互碰撞 | 碰撞 395 / 10 inst; 相遇 0; 相互碰撞/互相碰撞/分子间碰撞 33 / 5 inst | 遭遇 12 / 4 inst occurs only in solution kinetics (遭遇对, 一次遭遇: the cage encounter). The faculty readers' point, confirmed. |
| most encounters end with the two flying apart unchanged | "大多以两者原样飞离告终" (ch10_04:16) | 只有极少数碰撞是有效的; 绝大部分的碰撞是无效的 | these two: 3 / 2 inst (SCNU, ZUST); 原样 0; 飞离 0 | 相互远离 4 / 3 inst (L) describes one collision event in collision theory, not the outcome "no reaction". |
| a collision that leads to reaction | (no term) | 有效碰撞 | 53 / 6 inst | Pilot 1 never uses 有效碰撞 (0). |
| only the more energetic collisions can supply that energy | "只有能量足够高的碰撞才能提供" (ch10_04:16) | 只有具有足够能量的…分子的碰撞才…发生反应; 只有能量高于 Ec 的分子才能… | 具有足够(高)能量 5 / 2 inst; 能量足够 0 | The corpus puts the energy on the molecules (活化分子), not on the collision. |
| molecules energetic enough to react | "速率足够大的分子所占的比例" (ch10_04:16) | 活化分子; 活化分子百分数; 有效碰撞分数 | 活化分子 45 / 6 inst; 活化分子(的)百分数 4 / 2 inst; 有效碰撞分数 17 / 3 inst (L) | Pilot 1 has 活化分子 0 times. |
| the more energetic molecules (in the distribution) | "高能尾部" (ch10_04:17) | 能量分布曲线; 能量高于 Ec 的分子 | 能量分布曲线 1 / 1 inst; 尾部 0 | Weak evidence (one hit), but no "tail" in any course text. |
| react, form products | "产物生成之前" (ch10_04:16) | 发生反应; 起反应; 生成产物 | 发生反应 42 / 8 inst; 起反应 4 / 3 inst | Pilot 1: 发生反应 0. |
| reactant molecules | 反应物 (ch10_04:12), 分子 | 反应物分子 | 57 / 6 inst | Pilot 1: 反应物分子 0. |
| bonds stretch and rearrange | "化学键必须伸长并重新排列" (ch10_04:16) | 原子间的距离变长; 内部结构的连续性变化 (ZJU, under 过渡态) | 伸长/变长/重排 10 / 7 inst (mixed contexts) | Courses describe this only inside transition-state theory (过渡态 98 / 10 inst; 活化络合物 75 / 6 inst); 10.4 names neither, so no term is missing. |
| the energy a collision must supply | "碰撞必须提供的能量" (ch10_04:17) | 普通分子变为活化分子所需的最小能量; 所需最小能量 | 所需(的)最小能量 / 所需能量 3 / 2 inst (Nankai, ZJU) | |

## B. Energy barrier

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| a barrier between reactants and products | 能垒 (ch10_04:12, 16 lines in all) | 能垒; 势能垒; 能峰; 势垒 | 能垒 15 / 3 inst (L); 势能垒 9 (L); 能峰 4 (L); 势垒 2 (L) | All hits are in the transition-state chapter of the shared text. General courses say 活化能 and never 能垒. |
| cross / go over the barrier | 越过同一个能垒 (ch10_04:202); 需要越过的能垒 (ch10_04:292) | 越过一个能垒; 越过势能垒; 翻越…势能垒; 克服能垒 | 越过/翻越/克服 + 能垒/势垒 12 / 3 inst (L) | Pilot 1 matches. |
| height of the barrier | 能垒的高度 (ch10_04:12, 359) | …与反应物最低势能之差; 势能垒高度 | 之差 frame (最低势能之差) 4 / 3 inst (L); 势能垒高度 1 | Heights are named as differences (之差, 差值: 31 / 6 inst). |
| top of the barrier | 能垒顶部 (ch10_04:203–205, 291; strings ch10_04.py:111) | 马鞍点; 活化络合物所处的位置; 最高点 | 顶部 0 | No course text names a "top"; the saddle point or the activated complex is named. |
| energy profile (diagram) | 能量剖面图 (ch10_04:203, 212) | 势能面剖面图; 势能剖面图 | 7 / 3 inst (L); 能量剖面图 0 | 剖面图 17 / 3 inst (L). |
| energy plotted against progress of reaction | "以反应分子的能量对反应进程所作的图" (ch10_04:203) | 以势能作纵坐标，反应坐标为横坐标 | 纵坐标/横坐标 18 / 3 inst (L); 反应坐标 26 / 5 inst; 反应进程 9 / 4 inst | Both 反应坐标 (axis) and 反应进程 occur; 反应坐标 is the axis name. |
| the reverse reaction crosses the same barrier | "逆反应从另一侧越过同一个能垒" (ch10_04:202) | 逆反应也一定是基元反应; …经过同一活化中间体; 微观可逆性原理 | 微观可逆性 7 / 6 inst | Pilot 1: 微观可逆性 0. |

## C. Activation energy

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| activation energy | 活化能 (ch10_04:24) | 活化能 | 447 / 14 inst | |
| Ea from the slope of the plot (experimental) | 活化能 | 实验活化能; 表观活化能; 阿仑尼乌斯活化能 | 实验活化能 48 / 8 inst; 表观活化能 32 / 6 inst; 阿伦/阿仑/阿累尼乌斯 or Arrhenius + 活化能 11 / 4 inst | Pilot 1: 0 for all three. |
| local activation energy (IUPAC slope definition) | 局部活化能 (ch10_04:104, 7 lines) | 微分活化能; 活化能与温度有关 | 微分活化能 1 (Nankai); 局部活化能 0; 活化能与温度(的关系/有关/无关) 13 / 3 inst | Nankai labels RT² dlnk/dT as 微分活化能, Arrhenius活化能, 活化能 together. |
| physical meaning of Ea | (not said) | 活化能的物理意义; 物理意义: 普通分子变为活化分子所需的最小能量 | 活化能(有…)物理意义 3 / 2 inst; 物理意义 37 / 10 inst | Seed row; heading form 定义及其物理意义 (Nankai). |
| Tolman definition | (not said) | 活化分子的平均能量与…平均能量之差值 | 活化分子的平均能量与 6 / 3 inst | 10.4 does not give it; listed because courses define Ea this way. |
| larger Ea, stronger temperature response | "活化能小的反应，其速率常数几乎不随温度变化" (ch10_04:32) | 活化能越大…; Ea 大的反应，k 增大的倍数大; 活化能高的反应…对温度变化敏感 | 活化能越/较 + 大小高低 21 / 5 inst | 越…越… and 对温度变化敏感 are the frames. |
| both constant over a limited range of temperature | "在有限的温度范围内，两者都是常数" (ch10_04:25) | 当温度变化范围不大时，可认为…与温度无关; 在一定温度范围内均为定值 | 与温度无关 24 / 5 inst; 一定(的)温度范围 3 / 3 inst | |
| forward / reverse activation energy | 正反应活化能, 逆反应活化能 (ch10_04:203–204) | 正、逆反应的活化能 | 13 / 3 inst | Matches. |
| difference of the two Ea = energy of reaction | "两个活化能之差就是…反应的能量变化" (ch10_04:206) | 正、逆反应活化能之差等于等容反应热; Ea − Ea' = ΔrUm = Qv | 能量变化 3 / 3 inst; 反应热/热效应 74 / 9 inst; 等容/等压反应热 5 / 2 inst | 能量变化 is not the corpus term for ΔrU or ΔrH. |
| negative activation energy | 负活化能 (ch10_04:359) | 活化能出现负值 | 3 / 2 inst (L) | |
| radical recombination has no barrier | "没有任何需要越过的能垒" (ch10_04:292) | 自由基复合反应不必吸取能量; Ea = 0 | 不必吸取能量 3 / 2 inst (L); 自由基复合 4 / 3 inst | |

## D. The Arrhenius equation and its parameters

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| Arrhenius equation (name) | 阿伦尼乌斯公式 (又称阿伦尼乌斯方程) (ch10_04:19) | …公式; …经验式 / 经验公式 | 公式 54 / 10 inst; 经验式/经验公式 17 / 4 inst; 方程 4 / 4 inst (WP 9); 定律/定理 4 / 2 inst | Transliteration: 阿仑 29 / 7 inst, 阿伦 23 / 5 inst (WP 13), 阿累 7 / 3 inst, Arrhenius 68 / 10 inst. |
| Arrhenius plot | 阿伦尼乌斯图 (ch10_04:4, 56; 11 lines) | 以 lnk 对 1/T 作图; lnk～1/T 图 | 阿伦尼乌斯图/Arrhenius图 0 | No course text or WP lead names the plot. |
| pre-exponential factor | 指前因子 (ch10_04:25) | 指前因子 | 52 / 10 inst | |
| frequency factor | 频率因子 (ch10_04:25) | 频率因子 | 8 / 5 inst | |
| the exponential factor | 指数因子 (ch10_04:298) | 指数项 | 8 / 3 inst (L); 指数因子 0 | |
| the four forms of the equation | 线性形式 (ch10_04:52); 两温度形式的式 (ch10_04:176) | 指数式, 对数式, 定积分式, 微分式, 不定积分式 | 8 / 4, 5 / 4, 45 / 4, 51 / 6, 10 / 2 inst | The two-temperature equation is the 定积分式 in every course text. Pilot 1: 0 for all five names. |
| three-parameter expression | 三参数表达式 (ch10_04:315, 11 lines) | 三参量公式 | 三参量 5 / 2 inst (L); 三参数 0 | |
| evaluated (recommended) expression | 经评估的阿伦尼乌斯表达式 (ch10_04:307, 19 lines) | (none) | 评估/推荐 0 | No course text discusses evaluated data; there is no corpus norm to follow. |

## E. Rate constant and temperature

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| rate constant | 速率常数 | 速率常数; 速率系数 | 速率常数 242 / 14 inst; 速率系数 142 / 3 inst (L: 124 of 142) | Both standard; 速率系数 is the shared text's choice. |
| temperature dependence | "温度依赖关系" (ch10_04:19) | 温度对反应速率的影响; 温度对速率常数的影响; 反应速率与温度的定量关系 | 温度对(化学)反应速率的影响 21 / 7 inst; 温度对速率常数的影响 13 / 2 inst; 依赖关系/温度依赖 2 / 1 inst | The heading form for this topic in 7 institutions. |
| rate constant rises with temperature | 随温度升高的速率常数 (ch10_04:14, heading) | 随温度的升高而加快; 温度升高，k 增大 | 随温度(的)升高/变化/而变 29 / 5 inst | |
| responds far more steeply | "远比…陡峭" (ch10_04:12) | k 随 T 的变化…较敏感; 变化率 | 对温度(变化)敏感/较敏感 4 / 3 inst; 变化率 8 / 3 inst; 远比 0 | 陡 9 / 3 inst (L): 陡峭的势能峰 and 势能变化的陡度, and once for the Arrhenius line, 直线越陡，活化能越大 (scnu_11b). |
| a function of temperature | 作为温度的函数 (ch10_04:369) | 温度的函数 | 8 / 4 inst | Matches. |
| absolute temperature | 热力学温度 (ch10_04:10) | 热力学温度; 绝对温度 | 热力学温度 2 / 2 inst; 绝对温度 9 / 1 inst (SCNU) | GB 3102 has 热力学温度; keep. |
| exponential relation | (not said) | 呈指数关系 | 4 / 2 inst (L) | |
| mean speed of molecules | 分子的平均速率 (ch10_04:11) | 平均速率 | 10 / 3 inst | |

## F. Plotting, slope and intercept

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| plot ln k against 1/T | 以 ln k 对 1/T 作图 (ch10_04:56, 92, 93) | 以 lnk 对 1/T 作图 | 以lnk对1/T作图 14 / 3 inst (13 in L); 以…对…作图 18 / 6 inst | Matches. |
| …is a straight line | 作图得到一条直线 (ch10_04:6); 变成一条直线 (ch10_04:12) | 作图得一直线; 呈直线关系; 线性关系 | 一直线 15 / 6 inst against 一条直线 2 / 2 inst; 直线关系/线性关系 41 / 7 inst | Pilot 1: 一直线 0, 一条直线 6 lines. |
| slope gives Ea | "其斜率…给出活化能" (ch10_04:6); "由直线的斜率可得这一高度" (ch10_04:12) | 从直线斜率求出活化能; 从直线斜率算出; 由斜率求 | 斜率 + 求/算出/得 13 / 4 inst; (由/从)(直线)斜率 13 / 3 inst; 斜率…给出 0 | 给出 with 斜率 as subject: 0 in the corpus, 3 lines in pilot 1. |
| intercept | 截距 ln A 位于 1/T = 0 处 (ch10_04:62) | 直线的截距为 lnA | 截距 8 / 5 inst | |
| least-squares fit | 不加权最小二乘拟合 (ch10_04:59) | (none) | 拟合 2 / 1 inst (PKU); 最小二乘 0 | Courses only say 作图的过程是计算平均值的过程，比较准确 (4, L). No norm to follow. |
| extrapolate | 外推 (ch10_04:164) | (none) | 0 | |
| plots that bend | 弯曲的阿伦尼乌斯图 (ch10_04:302, heading) | 直线会发生弯折; 不是一条很好的直线 | 弯折/弯曲 12 / 4 inst | 弯折 is the shared text's verb for this. |
| take logarithms of both sides | 两边取自然对数 (ch10_04:37) | 取对数; 两边取对数 | 8 / 5 inst | Matches. |
| linearization | 方程的线性化 (ch10_04:53) | 线性化方法 | 1 / 1 inst (SDU) | |
| axes | 横轴 (ch10_04:74, 77, 80) | 横坐标, 纵坐标 | 横坐标/纵坐标 18 / 3 inst (L); 横轴/纵轴 0 | Pilot 1 uses both 横轴 and 横坐标 (ch10_04:75). |
| read off the graph | 从图上读出 (ch10_04:62) | 从图上可看出; 由图可知 | 图上 17 / 3 inst (L); 从图上可看出/如图 15 / 4 inst | |

## G. Data and measurement

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| measurements made at several temperatures | "流动管测量也在几个温度下进行过" (ch10_04:9) | 实验测得…在…K 时的…数据为; 不同温度下测定的 k 值 | 实验测得 15 / 7 inst; 不同温度下(测定)的 k 6 / 4 inst; 测定 116 / 11 inst | Seed row 实验测得: pilot 1 has it 0 times. |
| measured values | 测量值 (ch10_04:57, 19 lines) | 实验值; 实验数据; 测定值 | 实验值 29 / 4 inst; 实验数据 31 / 8 inst; 测定值 1; 测量值 0 | |
| data points | 点 ("这些点落在一条直线上", ch10_04:58) | (none) | 数据点 0 | Seed row: 0 hits in the corpus and 0 in pilot 1. |
| uncertainty | 不确定度 (ch10_04:70, 8 lines) | 误差 | 误差 10 / 4 inst; 不确定度 0 | Courses do not treat measurement uncertainty; 不确定度 is the metrology term and has no rival here. |
| agree well | 吻合得很好 (ch10_04:70) | 与实验值相符; 一致 | 相符 14 / 4 inst; 一致 31 / 6 inst; 吻合 4 / 2 inst (L) | |
| given…, find… | 求 Ea 和 A (ch10_04:137) | 已知…，试求…; 试估算; 求算 | 已知 89 / 9 inst; 试求/试估算/试计算 23 / 6 inst; 求算 29 / 8 inst | Pilot 1: 已知 0, 试求 0, 求算 0. |
| solving gives | 故, 得 (ch10_04:154) | 解得; 代入数据得 | 解得 19 / 6 inst; 代入 63 / 8 inst | Pilot 1: 解得 0. |
| evidence before the claim | (law stated first, ch10_04:12) | 根据大量的实验数据总结出; 根据实验事实，X 提出 | 大量(的)实验 7 / 5 inst; 实验事实 14 / 4 inst | |

## H. Temperature change statements

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| raising T from T1 to T2 | 从 T1 升温到 T2 (ch10_04:180) | 温度从 288 K 升高到 298 K; 当温度由 298 K 升高到 308 K 时 | 温度(由/从)…升高/至/到 5 / 3 inst; (由/从) + number + 升… 8 / 4 inst | Seed row 温度由…升至…时: found in the form 由…升高到/升到…时 (DXHX, ZJU, ZUST). |
| a warming of 10 K | 同样升温 10 K 时 (ch10_04:185) | 温度每升高 10 K; 升高相同温度 | 温度升高 26 / 6 inst; 升高温度 21 / 4 inst; 升温 5 / 3 inst | Pilot 1: 升温 9 lines, 升高温度 0. |
| k rises n-fold | 增大到原来的 n 倍 (ch10_04:188) | 增大到原来速率的 2.9 倍 (ZJU); k 为原来的 5 倍 (Nankai); 增加 n 倍 | 增大/增加到原来…倍, 为原来的…倍 4 / 3 inst; 增加…倍 18 / 4 inst; 增大…倍 7 / 3 inst | Both forms occur; the R46 form is attested (4 / 3 inst). |
| doubles | 加倍 (ch10_04:179, 182; 9 lines) | 增加一倍; 增加1倍 | 增加一倍/增加1倍/增一倍 10 / 2 inst; 加倍 0 | |
| speeds the reaction up n-fold | 加快到原来的…倍 (ch10_opener:5) | 加快; 增大到原来的…倍 | 加快 21 / 5 inst; 加快到 0 | |

## I. The van 't Hoff rule

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| name of the rule | "普通化学中的一条规则" (ch10_04:179); "一条经验规则" (ch10_04:176) | 范霍夫近似规律 (SCNU/ZUST, L); 范霍夫近似规则 (XJU); 范托夫经验规则 (SDU); 经验范特霍夫规则 (XuetangX); Van't Hoff 规则 (Nankai); Vant'Hoff 近似规则 (ZUST gen. chem.) | 9 mentions of the rule by name in 6 inst (tallied by hand from the searches for 范霍夫, 范托夫, 范特霍夫, van't Hoff); 范特霍夫近似规则 0 | 范特霍夫 alone (8 / 4 inst) names the equation (范特霍夫等压方程, 等温方程) except in XuetangX. 经验规则/经验规律 9 / 4 inst. |
| how the rule is stated | "温度每升高 10 K，每个反应的速率都加倍" (ch10_04:179, the wrong idea) | 温度每升高 10 K，反应速率近似增加 2~4 倍; 一般反应温度升高 10℃，反应速率增加 2~4 倍 | 2~4 倍 5 / 3 inst (+ 2-10 倍 1, SCNU); 每升高 10 5 / 2 inst | Six statements: 增加 2~4 倍 3 (scnu_k3, zust10, zust_gen3), 增大 2~4 倍 1 (XuetangX), k 值增大 2-4 倍 1 (scnu_ch4), k 将增大 2-10 倍 1 (scnu_ch4). None uses 增大到原来的 2～4 倍. The plan's 以下限两倍为例 matches the corpus frame 取…速率增加的下限为 2 倍 (L). |
| the rule as an estimate | — | 这个经验规律可以用来估计… | 估计 6 / 3 inst; 估算 34 / 7 inst | |

## J. Approximations and limits

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| roughly, approximately | 大致 (ch10_04:195, 196, 204, 291) | 近似; 基本(上); 约 | 近似 203 / 11 inst; 基本为一直线/基本上 8 / 2 inst; 大致 0 | Pilot 1: 近似 0. |
| can be treated as | (not used) | 可认为; 看作; 可看成; 视为 | 30 / 7 inst | Pilot 1: 0. |
| assume | 假设 (ch10_04:218) | 设…; 假设; 假定 | 135 / 8 inst | |
| holds only over a limited range | "只有当…时，这条规则才大致适用" (ch10_04:195) | 只有在 T 不太大时，…基本为一直线; 这在一定的温度范围内与实验结果是相符的 | 只有在/只有当 10 / 3 inst; 相符 14 / 4 inst | |
| nothing guarantees a straight line | "没有什么能保证…严格呈线性关系" (ch10_04:97) | 并非所有的反应都符合阿累尼乌斯公式; 就不是一条很好的直线 | 并非所有 1 / 1 inst | |
| applies to / not to | 适用于…而不适用于 (ch10_04:233) | 只适用于; 不适用 | 只适用于/仅适用于 14 / 3 inst; 不适用 3 / 2 inst | Matches. |
| empirical | 经验规则 | 经验式; 经验规律; 半经验 | 经验 56 / 10 inst | |

## K. Discourse connectives and reference (rates per 10,000 Chinese characters; baseline 的: ratio 1.37)

| Item | Pilot 1 (10.4, four files) | Corpus | Ratio pilot/corpus | Note |
| --- | --- | --- | --- | --- |
| 因此 | 37 (60.8) | 69 (4.6) | 13 | Pilot 1's one result connective. |
| 所以 | 1 (1.6) | 105 (7.0) | 0.23 | The corpus's most frequent result connective. |
| ，则 | 0 | 161 (10.8) | 0 | 若…，则… and 当…时，则… are standard in the corpus. |
| 故 | 2 (3.3) | 27 (1.8) | 1.8 | |
| 从而 | 0 | 43 (2.9) | 0 | |
| 显然 / 可见 / 由此可见, 可以看出 | 0 / 0 / 0 | 15 / 14 / 17 | 0 | |
| 这说明 / 这表明 | 0 | 6 / 3 inst | 0 | |
| 它 (all) | 26 (42.7) | 198 (13.3) | 3.2 | Corpus 它 mostly follows a comma in the same sentence (，它的…, ，它只是…: 76); sentence-initial 。它: corpus 1.3, pilot 8.2 per 10k. |
| 这一 | 15 (24.6) | 11 (0.7) | 35 | Pilot 1's 这一 + noun (这一高度, 这一定义…) has no counterpart in the corpus. |
| 同样 | 11 (18.1) | 14 (0.9) | 20 | |
| 一条 (一条直线, 一条规律…) | 11 (18.1) | 16 (1.1) | 17 | See 一直线 in F. |
| 一个 | 25 (41.1) | 188 (12.6) | 3.3 | |
| ，而 | 23 (37.8) | 97 (6.5) | 5.8 | |
| 而不是 | 4 (6.6) | 3 (0.2) | 33 | "not X but Y" contrast frame. |
| 称为 / 叫(做) | 2 (3.3) / 0 | 290 (19.4) / 25 | 0.17 / 0 | The corpus defines by "…称为 X" (term last). |
| 又称 / 也称 | 2 | 55 / 7 inst | | Matches in kind. |
| 式中 | 6 lines | 82 / 11 inst | | Matches. |
| 根据/按/由/利用 + 式 | 由式 15 lines | (由/按/根据/利用/代入)式 14 / 3 inst | | 根据式(…)…可得, 按式(…)可得 are the ZJU frames. |

## L. Box titles and heading forms

Box and step names (search counts over the corpus):

| Pilot 1 name | Corpus names (count / institutions) | Note |
| --- | --- | --- |
| 例题 (example box), 例题~n | 例题 51 / 5 inst (often as 【例题】); 例 + number 31 / 4 inst (例2.9, 例1) | Matches. |
| 思路 (ch10_04:139, step) | 解题思路 (思路 7 / 2 inst, PKU and SDU only); no step called 思路 in any worked example | |
| 解 (ch10_04:143, step) | 解： 94 / 8 inst | Matches. |
| 练一练 (ch10_04:168, step; box word YourTurn) | 练一练 0; 练习 21 / 4 inst; 课堂练习 5 / 1 inst (PKU); 思考题 14 / 3 inst | |
| 练习与挑战; items labeled （概念题）, （数学技能） (practice:4, 25) | 思考题 14 / 3 inst; 习题 36 / 5 inst; 作业 57 / 3 inst; 问题： 10 / 3 inst | 概念题, 数学技能, 挑战(题) 0 (挑战 1, PKU, not as a label). |
| 常见误区 (misconception box) | 误区 0; 注意： 21 / 7 inst | No course text has a misconception box; 注意： is how cautions are labeled. |
| 要点 (key idea) | 要点 7 / 1 inst (SCNU: 理论要点, 基本要点 of a theory); 重点/难点 50 / 4 inst (in syllabi and plans) | |
| 实际应用 (in practice) | 实际应用 2 / 2 inst (Nankai: 本章实际应用); …的应用 32 / 8 inst | |
| 推导 (derivation) | 推导 68 / 9 inst | Matches. |
| 本章小结 | 小结 13 / 4 inst (【小结】); 本章小结 4 / 1 inst (ZJU) | Matches. |
| (none) | 讨论： 4 / 2 inst (XJU 3); 结论： 1 (XJU); 【点评】 5 / 1 inst (SCNU exercise key) | |

Section headings. Pilot 1: 随温度升高的速率常数 (ch10_04:14), 与温度倒数的线性关系 (ch10_04:35),
小幅升温对速率常数的影响 (ch10_04:174), 从两侧看同一个能垒 (ch10_04:200), 弯曲的阿伦尼乌斯图 (ch10_04:302).
Corpus headings on the same topics are noun phrases of a few fixed shapes (counts are of the shape, from search):

| Shape | Corpus examples | Count of the shape |
| --- | --- | --- |
| X 对 Y 的影响 | 温度对反应速率的影响; 活化能对反应速率的影响; 活化能对速率系数随温度变化的影响 | 的影响 148 / 12 inst |
| X 与 Y 的关系 | 活化能与温度的关系 | 活化能与温度的关系 (in 13 hits of row C) |
| X 的求算 / 估算 / 计算 | 活化能的求算; 活化能的估算 | 活化能的(求算/计算/估算/测定) 30 / 8 inst |
| X 的特点 / 类型 / 应用 | 温度对反应速率影响的类型; 阿仑尼乌斯公式的应用 | 的特点 79 / 9; 的类型 11 / 3; 的应用 32 / 8 inst |
| 关于 X; X 简介; X 的优缺点 | 关于活化能; 碰撞理论简介; 碰撞理论的优缺点 | 关于 18 / 4; 简介 11 / 5; 优缺点/优点/缺点 31 / 7 inst |
| term + 公式 / 原理 | 阿仑尼乌斯公式; 基元反应的活化能与微观可逆性原理 | |

None of the corpus headings on these topics found by the searches above has a viewpoint verb (从…看), a clause
modifying the head noun (随温度升高的…), or an adjective-led image (弯曲的…, 小幅…).

## M. Reader address

| Item | Pilot 1 | Corpus | Note |
| --- | --- | --- | --- |
| 我们 | ch10_04:176 "还告诉我们"; ch10_04:202 "我们在图…中把这一点画成"; ch10_04:341 "只能告诉我们" | 23 / 7 inst: 我们把…称为/叫… (6), (为)我们描述/提供/希望 (7), 我们只考虑/主要研究 (4); 告诉我们 2 / 2 inst, both with a fact as subject (这些实验事实告诉我们) | No corpus 我们 is the agent who draws or shows a figure. |
| 你, 读者 | 0 in 10.4 (front matter only) | 你 4 / 2 inst; 读者 0; 同学 3 / 2 inst | Body text is impersonal. |
| task prompts | 求…; 比较…; 解释… | 试求/试估算… 23 / 6 inst; 多少 (as in 问…多少, 需时多少) 26 / 5 inst; 请用…解释 1 | |

## N. States and species

| English idea | Pilot 1 wording | Corpus norm | Count (search) | Note |
| --- | --- | --- | --- | --- |
| initial and final states (reactants and products as states) | "反应两端的状态" (ch10_04:95) | 始态, 终态 | 始态 24 / 4 inst; 终态 32 / 4 inst | Seed row; pilot 1: 0. Corpus frame for the contrast: 从热力学角度…，而…从动力学角度… (xju11). |
| products | 产物 | 产物; 生成物 | 产物 219 / 9 inst; 生成物 92 / 7 inst | Both standard. |
| a single elementary reaction | 单一基元反应 (ch10_04:202, 7 lines) | 基元反应 | 基元反应 279 / 12 inst; 单一(的) + 基元反应 0 | |
| endothermic / exothermic elementary reaction | 吸热的基元反应 (ch10_04:291) | 吸热反应; 放热反应 | 21 / 4; 26 / 5 inst | |

## Where pilot 1 departs most

Fifteen pilot-1 sentences or headings whose wording departs most clearly from the corpus norm, with the corpus
phrasing that would replace the departing part. Facts only; the counts are in the tables above.

1. ch10_04:16 "羟自由基与甲烷分子的相遇，大多以两者原样飞离告终。" Departing: 相遇; 原样飞离告终. Corpus: 碰撞 (395 / 10
   inst; 相遇 0); 只有极少数碰撞是有效的 / 绝大部分的碰撞是无效的; 有效碰撞.
2. ch10_04:16 "…这需要能量，而只有能量足够高的碰撞才能提供。" Departing: 能量足够高的碰撞…提供. Corpus: 只有具有足够能量的
   (反应物)分子的碰撞才有可能发生反应; 活化分子.
3. ch10_04:16–17 "速率足够大的分子所占的比例…正如图…中麦克斯韦-玻尔兹曼…分布的高能尾部所示". Departing: 所占的比例; 高能尾部.
   Corpus: 活化分子百分数; 能量分布曲线; 只有能量高于 Ec 的分子才能…
4. ch10_04:12 "大多数反应的这种变化都遵循同一条规律，它把速率常数与单一的能量…联系起来。同一条规律还能把…变成一条直线，由直线的斜率可得
   这一高度。" Departing: 同一条规律 + 它 as subject; 变成一条直线; 这一高度. Corpus: 阿仑尼乌斯公式描述了…关系; 以 lnk 对
   1/T 作图得一直线; 从直线斜率求出活化能.
5. ch10_04:14 heading "随温度升高的速率常数". Departing: the whole heading shape (adjectival clause + noun). Corpus: 温度对
   反应速率的影响 / 温度对速率常数的影响.
6. ch10_04:200 heading "从两侧看同一个能垒". Departing: 从…看 (viewpoint image). Corpus: 正、逆反应的活化能; 基元反应的
   活化能与微观可逆性原理.
7. ch10_04:302 heading "弯曲的阿伦尼乌斯图" (also 174 "小幅升温对速率常数的影响", 35 "与温度倒数的线性关系"). Departing:
   阿伦尼乌斯图 (0 in corpus); adjective-led heading. Corpus: 活化能与温度的关系; 活化能对速率系数随温度变化的影响; 对数式.
8. ch10_04:202–203 "我们在图…中把这一点画成能量剖面图（…），即以反应分子的能量对反应进程所作的图。" Departing: 我们…画成; 能量剖面图.
   Corpus: 势能面剖面图 / 势能剖面图; 以势能作纵坐标，反应坐标为横坐标.
9. ch10_04:203–205 "…大致等于能垒顶部高出反应物的高度…则是能垒顶部高出产物的高度". Departing: 能垒顶部; 高出…的高度; 大致.
   Corpus: 活化络合物与反应物最低势能之差; 活化分子的平均能量与…平均能量之差值.
10. ch10_04:206 "两个活化能之差就是产物比反应物高出的能量，即反应的能量变化。" Departing: 反应的能量变化. Corpus: 正、逆反应
    活化能之差等于等容反应热 (Ea − Ea' = ΔrUm = Qv); 反应热.
11. ch10_04:9 "…流动管测量也在几个温度下进行过" and ch10_04:57 "图中的 n 个测量值是在…测得的". Departing: 测量…进行过;
    测量值. Corpus: 实验测得…在…K 时的…数据为; 不同温度下测定的 k 值; 实验值 / 实验数据.
12. ch10_04:95 "E_a 这个能量属于反应的速率，而不属于反应两端的状态。" Departing: 反应两端的状态; 这个能量属于. Corpus: 始态,
    终态; …从热力学角度说明…，而…从动力学的角度说明….
13. ch10_04:97 "没有什么能保证测得的 ln k 与 1/T 严格呈线性关系". Departing: 没有什么能保证. Corpus: 这在一定的温度范围内与
    实验结果是相符的; 并非所有的反应都符合阿累尼乌斯公式; 直线会发生弯折，这说明….
14. ch10_04:176 "两温度形式的式…还告诉我们，一定幅度的升温能使反应加快多少…普通化学常把它压缩成一条经验规则。" Departing:
    两温度形式的式; 告诉我们; 压缩成一条经验规则. Corpus: 定积分式; 范霍夫近似规律 (规则); 这个经验规律可以用来估计….
15. ch10_04:139 \step{思路}, ch10_04:168 \step{练一练}, ch10_04_practice:4 （概念题）, :25 （数学技能）. Departing:
    练一练, 概念题, 数学技能 (0 in corpus). Corpus: 解：; 练习 / 课堂练习; 思考题; 习题.
