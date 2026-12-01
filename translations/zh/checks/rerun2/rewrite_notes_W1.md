# Rewrite notes, ZH-W1 (rerun 2, step 3, 2026-12-01)

Files: `src/ch10_04.tex`, `src/ch10_opener.tex`, `src/ch10_04_practice.tex`, `src/ch10_04_solutions.tex`, rewritten
in place from the English meaning, with pilot 1 as the base for terms and markup. Rules: `spec/style_zh.md` 0.3.
`checks/rerun2/macro_diff.py` against HEAD prints "protected items identical" for all four files (621, 16, 170 and
396 items). No protected item had to change. The first comment line of each file records the rewrite.

## 1. Headings (R53) with back-translations, for OS

| Where | English | Pilot 1 | Rerun 2 | Literal back-translation | Change of emphasis |
| --- | --- | --- | --- | --- | --- |
| Section | Activation energy and the Arrhenius plot | 活化能与阿伦尼乌斯图 | 活化能与阿伦尼乌斯图 (kept) | Activation energy and the Arrhenius diagram | none |
| Subsection 1 | Rate constants that climb with temperature | 随温度升高的速率常数 | 温度对速率常数的影响 | The effect of temperature on the rate constant | "climb" dropped; the topic is named (X 对 Y 的影响) |
| Subsection 2 | A straight line in the inverse temperature | 与温度倒数的线性关系 | 对数式与阿伦尼乌斯图 | The logarithmic form and the Arrhenius plot | names the two things the subsection introduces |
| Subsection 3 | What a small warming does to a rate constant | 小幅升温对速率常数的影响 | 速率常数随温度变化的估算 | Estimating the change of the rate constant with temperature | the question becomes the task; "small" left to the text |
| Subsection 4 | One barrier seen from both sides | 从两侧看同一个能垒 | 正、逆反应的活化能 | The activation energies of the forward and reverse reactions | the image becomes what is seen |
| Subsection 5 | Plots that bend | 弯曲的阿伦尼乌斯图 | 阿伦尼乌斯图的弯曲 | The bending of Arrhenius plots | noun-headed; the alternative 活化能与温度的关系 was not taken (the subsection is about the observation and its causes) |
| Example | The activation energy from two temperatures | 由两个温度求活化能 | kept | Finding the activation energy from two temperatures | adds "finding" |
| Derivation | The two activation energies and the energy of reaction | 正、逆反应活化能与反应的能量变化 | kept | Forward and reverse activation energies and the energy change of the reaction | as R53 table |
| In practice | Methane in cold air | 冷空气中的甲烷 | 低温大气中的甲烷 | Methane in the cold atmosphere | "air" becomes "atmosphere" (R53 table) |
| Chapter 10 | Reaction rates and the steps behind them | 反应速率与基元反应 | kept | Reaction rates and elementary reactions | as R53 table |

All five subsection headings are the R53 table's candidates. They differ in shape and head noun (影响, 对数式/图, 估算,
活化能, 弯曲).

Box step and label words (§9): `\step{思路}` → `\step{分析}`; `\step{练一练}` → `\step{练习}` (ZH-W2 changes
`NAMES["Your turn"]` in `strings_zh.py` to 练习; the two must land together, see §6); （概念题） → （思考题）.
气瓶 → 钢瓶 everywhere in the four files (R42).

## 2. ch10_04.tex, paragraph by paragraph

- **Key idea.** 得到一条直线，其斜率……给出活化能 → 作图得一直线，由直线的斜率……可求得活化能; 常按 k=… 随温度升高而增大.
- **Opening paragraph.** 流动管测量也在几个温度下进行过 → 流动管实验也在若干温度下测定了速率常数; the ratio now in the
  frame 温度由 T₁ 升高到 T₂ 时，速率常数增大到原来的 n 倍 (both `\SI` moved, same items); 只升高了 → 仅升高; 远比……陡峭 →
  远比……剧烈; 同一条规律，它把…… → 该规律把速率常数与单一的能量相联系，这个能量就是……能垒的高度 (no 它; "single" kept);
  变成一条直线 → 将……测得的速率常数作图可得一直线，由直线的斜率即可求得能垒的高度.
- **Subsection 1, collision paragraph.** 相遇，大多以两者原样飞离告终 → 碰撞，大多数并不引起反应，碰撞后两者原样分开; 重新排列 →
  重排; 才能提供 → 才能提供这部分能量 (object given); 正如……高能尾部所示 moved first as 由图……分布曲线的高速部分可以看出 (evidence
  first; no 尾部); 比例 → 分数; 有多大，决定了……有多陡 → 增大的快慢取决于碰撞所须提供能量的大小. 有效碰撞 and 活化分子 were not
  used: the English names neither, and "most do not lead to reaction" says the fact without adding a definition.
- **Arrhenius equation paragraph.** 温度依赖关系……概括 → 速率常数随温度的变化可用……描述 (R47; equations are not
  "summaries"); parameters defined term-last: $E_\mathrm{a}$ 称为活化能……常用单位为……；$A$ 称为指前因子……又称频率因子; 它是每摩尔
  反应的能量 → 是每摩尔反应的能量 (no 它); E_a/R 是一个温度 → 具有温度的量纲，单位为开尔文.
- **Positive E_a paragraph.** Small changes: 这个数 → 该数; 因此 → 所以; 反应所具有的 → 反应应有的.
- **Subsection 2, log form.** 就得到 → 即得; otherwise kept (math prose was judged fine).
- **Math note 1.** 取对数抵消了取指数 → 对数函数是指数函数的反函数 (plain statement for "undoes"); 这一线性形式 → 对数式
  (the course name of this form, CO D); 称为方程的线性化 kept with the term last.
- **Arrhenius-plot paragraph.** Definition term-last kept; 测量值 (count) → 数据点 for the plotted points; 配对的两个点 →
  每对数据点; 落在一条直线上 kept (natural here); 远在图外 → 远在图的范围之外; 而不是从图上读出的 → 而非从图上读取;
  取指数（这抵消了取对数） → 对其取指数（指数运算是对数运算的逆运算）; the two fit sentences joined; "weights each point" →
  为权重作加权拟合.
- **Ruler paragraph.** 底部横轴 → 图下方的横坐标 (one axis pair, R47); 横轴刻度 → 横坐标; 得到直线的代价是横轴上的温度方向
  是反的，最热的点在左侧 → 这样作图虽然得到了直线，但横坐标上的温度自右向左升高，温度最高的数据点位于最左侧 (the "price"
  image recast; content kept).
- **Figure 1 caption.** 图为……作图 → 以……作图; 底部/顶部刻度 → 下方/上方刻度; 气瓶 → 钢瓶; 点 → 数据点; 测得的值 → 测得的数据.
- **Third-graph paragraph.** E_a 这个能量属于反应的速率，而不属于反应两端的状态 → E_a 表征的是反应的速率，而非反应始态和终态的
  性质 (verb + 始态/终态). I avoided 与始态和终态无关, which would claim more than the English.
- **IUPAC paragraph.** 没有什么能保证……严格呈线性关系 → 实验测得的 ln k 与 1/T 未必严格呈线性关系; 它定义的是局部活化能，局部活化能
  随温度而变 → 此式定义的是局部活化能，其值随温度而变.
- **Math note 2.** 它等于 → 其值为; 它就是 → 该导数就是; 也是如此 → 也随之而变.
- **Two-point derivation paragraph.** 就足以 → 即可; 再用前者减去后者，就消去了 → 以前式减去后式，即消去; 比的对数 → 比值的对数;
  它与范特霍夫方程的积分式……形式相同 → 该式与…….
- **Worked example.** Task in the course frame: 用钢瓶 A 中的甲烷，测得……试仅由这两个数据点求……; 最冷和最热的两个点 → 温度最低和最高的
  两个数据点; 分析 step: 代入其中任意一个点 → 代入任一数据点即可; 解 step: 由较冷的点 → 由温度较低的数据点; 截距的情况比斜率更差 →
  截距的不确定度比斜率大 (the reason, the extrapolation, kept); 在那里斜率的微小变化就会使截距移动很远 → 外推距离很长，斜率的
  微小变化就会引起截距的较大变化; 练习 step: 最冷和最热 → 温度最低和最高.
- **Subsection 3 lead-in.** 两温度形式的式……还告诉我们，一定幅度的升温能使反应加快多少 → 由定积分式 (…) 还可以算出温度升高一定
  数值时反应加快的倍数; 普通化学常把它压缩成一条经验规则 → 普通化学常把这一关系概括为一条经验规则，即范特霍夫近似规则 (the
  rule named here, as the R39a test case directs, so the box can refer to it).
- **Misconception box.** See §3. Also: 就吸收了式中的负号 → 即可消去式中的负号; 两边取指数（这抵消了取对数） → （指数运算是对数
  运算的逆运算）; 从 T₁ 升温到 T₂ 使 k 乘以 → 温度由 T₁ 升高到 T₂ 时，k 乘以因子……; 大致与 1/T² 成正比 → 近似与 1/T² 成正比;
  才大致适用 → 才近似适用; 一条类似的规则 → 类似的规则.
- **Subsection 4, profile paragraph.** 我们在图……中把这一点画成能量剖面图 → 图……示意地表示了这一点; definition with the term
  last in the R39a frame: 图中以反应分子的能量为纵坐标、反应进程为横坐标，这样所作的图称为能量剖面图; 越过能垒顶部 → 经过能垒
  的最高点; 大致等于能垒顶部高出反应物的高度 → 约等于能垒最高点与反应物的能量之差 ("roughly" kept as 约, R44.5); 产物比反应物
  高出的能量 → 产物与反应物的能量之差; 推导……将说明它确切是什么 → 其确切含义见推导…….
- **Figure 3 caption.** 从两侧看同一个能垒得到的高度 → 分别为同一能垒相对于反应物和产物的高度.
- **Derivation.** 假设 → 设 (the course frame); 最后一行 → 最后一步; 积和幂的对数法则 → 积和幂的对数运算法则; otherwise kept.
- **ΔrU° paragraph.** Split into two sentences with 所以; 一致 → 相等; 就充当活度 → 即为活度.
- **N₂O₄ check.** 都已测得 → 均已测定; 检验……的一致性 → 对式……作一致性检验 (term base 一致性检验); 预测 → 可预测; 比这一预测值 →
  比此预测值; "well inside" kept as 远在……范围之内; 这种吻合检验的是一致性，而不是…… → 检验的只是一致性，并非…….
- **Barrier-top paragraph.** 能垒顶部 → 能垒的最高点; 至少大致与其反应的能量变化一样大 → 至少近似等于其反应的能量变化; 没有任何需要
  越过的能垒 → 无须越过任何能垒; 因此它们的速率常数 → 故其速率常数.
- **NO + O₃ paragraph.** 对应于图……的另一种情形 → 相当于图……中反应的逆方向 (see §5, doubts); 因此 → 所以.
- **Subsection 5, first paragraph.** 把它延长到 → 将其外推到 (外推 is the field term; the English "extended" means
  extrapolated here).
- **Three-parameter paragraph.** 它由……拟合得到 → 该式由……范围内的测量值拟合得到 (no 它); 沿着直线 → 与直线一致.
- **Figure 2 caption.** 图为……作图 → 以……作图; 画到了这一范围之外 / 延长到 → 外推到.
- **Single-step paragraph.** 它的图 → 该反应的阿伦尼乌斯图; 弯曲的阿伦尼乌斯图只能告诉我们 → 阿伦尼乌斯图弯曲只说明 (no 我们, the
  plot is the subject in the English too); 一系列连续的步骤 → 多个连续步骤 (R44.6).
- **NO + O₃ bend.** 表现出较缓和的弯曲 → 弯曲程度较小; 测量值的阿伦尼乌斯图是弯曲的 → 以更宽温度范围内的测量值作图得到的是曲线;
  仅在 a～b 之间推荐使用 kept (trap 20).
- **Negative E_a paragraph.** 随温度升高而减小的速率常数是一个更明显的信号 → 若速率常数随温度升高而减小，则给出的信息更为明确
  (see §5); 在那里 → 在该温度附近; 它通常表明 → 出现负活化能，通常表明.
- **In practice.** 几千米高空的空气比地面冷得多 → 距地面几千米高处的空气远比地面冷; 对流层上层 → 对流层上部; 每个甲烷分子被去除
  的速率是这种高空空气中的 n 倍 → 近地面温暖空气中甲烷分子的去除速率是该高度处的 n 倍 (R46: larger quantity as subject);
  它们把 k 作为温度的函数……并在每个气块的温度下使用它 → 而是把 k 作为温度的函数……并按每个气块的温度取值 (no 它们); 若一个
  模式……它从……去除甲烷的速率 → 若模式……则从…….

## 3. Misconception box: the localization (the one content change of this pass)

Implemented as R43 (OS, 2026-12-01):

- The wrong idea, in the misconception face (`\textit`, Hei): 人们很容易把普通化学中的范特霍夫近似规则照搬过来，以为对每个反应
  都成立：温度每升高 \SI{\val{s104-m-step}}{\kelvin}，反应速率增大到原来的 2～4 倍. Back-translation: "It is easy to carry over
  van 't Hoff's approximate rule from general chemistry and think it holds for every reaction: for each 10 K rise in
  temperature, the reaction rate rises to 2–4 times its value." The 10 K is the English `\val`; 2～4 is the rule's own
  statement, typed as text; R46 phrasing 增大到原来的; the rule named 范特霍夫近似规则.
- The computed case stays the doubling, introduced as the lower end: 以规则的下限两倍为例：……所以要使速率常数增大到原来的
  两倍，需要 E_a = … = \SI{\val{s104-m-Ea}}… ("Take the rule's lower end, twice, as the example: … so for the rate constant
  to rise to twice its value requires …"). Equations and every `\val` unchanged.
- One sentence in words on the upper end, joined to the result by a semicolon: 要达到上限 4 倍，则需要两倍于此的活化能，因为 4 的
  对数恰为 2 的对数的两倍. ("To reach the upper end, 4 times, requires twice this activation energy, because the
  logarithm of 4 is exactly twice that of 2.") No number other than the rule's 2～4 and 4; no value computed; no math
  added (that would also have broken macro_diff). For the fidelity checker.
- The rest of the box is the English argument unchanged. With the values of this build (NO + O₃ 1.17, OH + CH₄ 1.22,
  N₂O₅ 3.65, the warmer interval 1.52) the box still refutes the Chinese form: two reactions fall below even the lower
  end, and the rate of rise also depends on the starting temperature. N₂O₅ lands inside 2～4; the English presents it as
  a reaction that speeds up more than a doubling, and the Chinese says the same (加快到原来的 n 倍), so nothing changes.
- The lead-in paragraph before the box names the rule (……概括为一条经验规则，即范特霍夫近似规则), so the box's 范特霍夫近似规则
  refers back to it. This naming is part of the localization.

## 4. ch10_opener.tex, practice and solutions

- **Opener, Why it matters.** 有一半在……内离开人体 → 经……即有一半从体内消除 (消除, the pharmacology word for elimination);
  才减少一半 → 才衰变掉一半; 升温 → 温度升高; 去除大气中甲烷的反应 → 大气中去除甲烷的反应; 速率方程把这样的数字变成预测 → 有了
  速率方程，就可以由这类数据作出预测 (the image recast); 构成一个反应的各个基元反应则说明了它的速率方程从何而来 → 反应所经历的
  各个基元反应，则说明了其速率方程的由来.
- **Opener, Before you start.** 分离变量 → 分离变量法; 对数对 1/T 作图 → 以对数对 1/T 作图. Otherwise kept.
- **Practice.** P10.x concept: （概念题） → （思考题）; 两者都升温 → 两个反应的温度都升高; 哪个速率常数 → 哪个反应的速率常数.
  Slope item: recast with 已知 and the two points stated as "经过以下两点"; 气瓶 → 钢瓶. Ozone: 与臭氧反应 → 与臭氧发生反应.
  Pentoxide: 已知……试求……. Double: 恰好加倍 → 恰好增大到原来两倍; 使 k 加倍 → 使 k 增加一倍. Percent: 加倍所需的升温幅度 →
  增加一倍所需升高的温度. Balance: 已知 added. Smog: 从 → 由. Challenge pairs: 使用气瓶 A……时 → 用钢瓶 A 中的甲烷，测得……;
  每个值 → 各值; 点 → 数据点; 相邻温度对 → 相邻温度.
- **Solutions.** Math prose mostly kept (it was judged fine). Changes: 因此 varied with 所以/故; 加倍 → 增加一倍 or 增大到原来的
  两倍 (prc-double, prc-percent, both cases); 一致 → 相符; 重现了经评估的表达式 → 与经评估的表达式一致; 由……时的点 → 由……时的
  数据; 取 R…… → 代入 R……解得 (CO G); 积的对数为 → 对乘积取对数，得; 气瓶 A → 钢瓶 A; 从最冷的一对到最热的一对 → 按温度由低到
  高的顺序; 范围从……到 → 在……与……之间; 七个点 → 七个数据点; 正文中四氧化二氮的情形也是如此 → 与正文中四氧化二氮的情形相同;
  spaces added around `\val` before 倍 in prc-percent (R32). The `\enlargethispage` lines of ZH-F2 kept.

## 5. Doubts

1. **"The rule is a fair guide only for activation energies near 50 kJ/mol"** (box, last paragraph). Kept as in the
   English (只有当活化能接近 \SI{\val{s104-m-Ea}}…、温度接近室温时，这条规则才近似适用). With the localized rule (2～4 times),
   the matching activation energies run from that value to about twice it, which the upper-end sentence just said. I did
   not add a qualifier, since R43 allows only one sentence on the upper end. The fidelity checker may want to look at
   whether the two sentences read as consistent.
2. **"An exothermic step shows the other side of Figure 10.x."** Rendered 放热的基元反应相当于图……中反应的逆方向 ("corresponds
   to the reverse direction of the reaction in the figure"), the meaning the section supports: the figure shows a step
   that takes up energy, so read the other way it is exothermic. Pilot 1's 另一种情形 was vaguer. Flag "source wording?"
   (R48): the English image is ambiguous between "the other side of the barrier" and "the mirror case".
3. **"A rate constant that falls as the temperature rises is a clearer signal."** The English does not say what it
   signals until two sentences later (several steps). Rendered 若速率常数随温度升高而减小，则给出的信息更为明确 ("gives
   clearer information"), adding no object. Flag "source wording?" (R48), minor.
4. **对数式 for "the linear form"** (math note 1) and in the subsection heading. It is the course name for exactly this
   equation (CO D), but literally it is "the logarithmic form". The note still says it has the form of a straight line,
   so the point survives.
5. **定积分式** for "the two-temperature form" (subsection 3), as the R39a test case directs. Earlier the section calls the
   van 't Hoff counterpart 范特霍夫方程的积分式 (term base); the two names now sit close together.
6. **指数因子 kept** (exponential factor, NO + O₃ paragraph) because the term base fixes it (approved, verified), although
   the course texts say 指数项 (CO D). R39a.7: not reopened.
7. **消除** in the opener (amoxicillin "leaves the body"): the pharmacology word (消除半衰期). I am fairly but not fully sure
   a chemistry reader takes it as intended; 排出体外 would be narrower (excretion only).
8. **有效碰撞 / 活化分子 not used.** The English never names them; "most encounters end with the two flying apart
   unchanged" became "most collisions do not lead to reaction; after the collision the two separate unchanged". R39a.1
   permits 有效碰撞 where the English means exactly that; I judged the plain statement closer.
9. **能垒顶部 → 能垒的最高点** (R39a.8). The figure strings (`strings/ch10_04.py`, ZH-W2's file) should use the same form; I
   did not touch them.
10. **"Measured ... at several temperatures"** in the opening paragraph: 流动管实验也在若干温度下测定了速率常数 makes "rate
    constant" the object, which the English implies (the next clause is about rate constants).

## 6. Coordination with ZH-W2

- `\step{练习}` in `src/ch10_04.tex` matches `\opchemzhYourTurnStep` only after ZH-W2 sets `NAMES["Your turn"] = "练习"`
  in `strings_zh.py`. `\step{分析}` is a plain step word (Method) and needs no string change.
- The term-base row "gas canister" still reads 气瓶 (`spec/termbase_zh_pilot.md` line 190); R42 0.3 says 钢瓶. The figure
  and CSV strings (ZH-W2) should say 钢瓶 too.

## 7. English-source issues (R48)

No error found in the four English files. Two "source wording?" items for the English candidate list, neither a
change of meaning: `book/src/ch10_04.tex` l. 364 ("An exothermic step shows the other side of Figure …", ambiguous
image) and l. 437 ("… is a clearer signal", the object of the signal left implicit).

## 8. Build

`.\build_zh.ps1 -Sections 10.4 -NoHtml -NoFront` first failed in the figure step, before LaTeX: `run_zh.py`
rejected `s104-fig1-long` in `strings/ch10_04.py` (ZH-W2's file, in progress) for a TeX special character (`#13%`;
HEAD has 百分之 #13). The error message says "in the Spanish", a leftover of the Spanish build. That item is for ZH-W2
to fix, and I left the file alone. Rerun with `-NoFigures`, which uses the existing figures: values and wrappers OK
(0 English fallbacks, 0 index entries without pinyin), three LuaLaTeX passes with no error, `ZH line check: 517 lines,
0 bad`, veraPDF PDF/UA-2 PASS, `zh_10_04.pdf` written. None of my edits caused a LaTeX error. Not checked: the HTML
build, the full gate, the figures with ZH-W2's new strings, and whether the solutions page still fits after ZH-F2's
`\enlargethispage` tuning.
