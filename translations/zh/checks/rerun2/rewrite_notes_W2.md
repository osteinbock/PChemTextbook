# Rewrite notes, ZH-W2 (rerun 2, step 3, 2026-12-01)

Scope: `src/frontmatter_preface.tex`, `src/frontmatter_instructors.tex`, `src/frontmatter_authors.tex`;
`strings/ch10_04.py` (word strings only); `strings_zh.py` (`NAMES["Your turn"]`); the rows of
`spec/strings_glossary_zh.md` and `spec/termbase_zh_pilot.md` that `style_zh.md` 0.3 requires. Rules:
`spec/style_zh.md` 0.3 (R37–R39a, R42, R43, R53, R54, §9, §11). No native reader; no build run (ZH-W1 owns
the build folder).

## Checks run

- `python -I checks\rerun2\macro_diff.py` on the three .tex files: "protected items identical" for all three
  (preface 0 items, instructors 3, authors 5). The preface has no item of the tool's list, so a second script
  compared every LaTeX command (`\opchemversion{}`, `\opchemdate{}`, `\opchemreviewerrors{}`, `\emph`, `\en`,
  `\mbox`, `\section*`, `\path`, `\url`, ...), every Latin word and every digit run against HEAD: nothing lost or
  added in the preface and instructors page; the authors page gains one "Claude Opus 5.5" (it replaces a
  sentence-initial 它, R39a item 3).
- The alt text of the author photo is inside `\includegraphics[alt=...]`, which `macro_diff.py` protects. I had
  changed 科学海报 → 学术海报 and 戴一块 → 戴着一块; the tool flagged it and I reverted it. Proposal for the
  fixer, if the protection is meant for markup only: 学术海报 is the usual collocation for a scientific poster.
- `strings/ch10_04.py`: compiles; keys of `FIG`, `CSV`, `VALUES` and the English halves of `TIKZ` unchanged;
  every value has the same `#n` set as at HEAD, each once; line breaks `\n` unchanged in number; no typed digit
  beyond the literal "1/T" and the unit superscripts that pilot 1 and the English also have. Alt texts 57, 60 and
  38 characters (limit 150). `compute/run_zh.py` not run (it writes to `build/`).
- `strings_zh.py` parses. R32 spacing script over the three .tex files: no Han–Latin contact without a space; one
  indented line start before （ in the authors page, as at HEAD.

## frontmatter_preface.tex

Rewritten paragraph by paragraph from the English; order of paragraphs and of ideas kept; numbers and macros
unchanged. Important phrases, old → new:

| Old (pilot 1) | New | Why |
| --- | --- | --- |
| 物理化学解释化学变化为什么会这样进行、以多快的速度到达终点，以及分子在这一过程中在做什么。 | 物理化学阐明化学变化为什么这样发生、以怎样的速率进行，以及变化过程中分子的行为。 | ChatGPT's and the second opinion's flag; 到达终点 ("gets there") and the spoken 在做什么 frame dropped; R39a test case 过程中分子的行为. ChatGPT's 发生的原因 would narrow "why it goes the way it does" to "why it happens", so 为什么这样发生 keeps the English sense |
| 第一次把微积分当作工具来使用……对其中一些人来说，这恰恰是更难的部分 | ……也是在这门课上第一次把微积分当作工具来使用……这反而是更难的一关 | 更难的一关 is the idiomatic "harder hurdle" |
| 第一学期讲热力学和化学动力学，在此之前有简短的一章基础知识 | 第一学期先用简短的一章介绍基础知识，然后讲授热力学和化学动力学 | Chinese order, no "preceded by" calque |
| 除了把这门学科教好 | 除了讲好物理化学本身 | |
| 第一，它可以免费阅读和打印 | 第一，本书可以免费阅读和打印 | no 它 as subject (R39a item 3; also 第二, 第三) |
| 它能按小屏幕的宽度重排 | 版面可以按小屏幕的宽度重排 | 它 removed |
| 颜色的选择兼顾了…… | 配色兼顾了…… | |
| 根据拟合大量实验数据得到的参考方程计算出的流体性质 | 用参考方程计算出的流体性质，这些参考方程由大量实验数据拟合得到 | the long 的-chain split (R39) |
| 模拟封面上化学波的那个脚本也是 | 模拟封面上化学波的脚本也不例外 | |
| 最常把学生挡在这门学科门外的是数学 | 学生学习这门课程时最常遇到的障碍是数学 | the "stands between" image as a plain statement (R39a item 5) |
| 这样就没有人需要在一段讲解的中途翻到附录去查 | 读者不必在阅读讲解的中途去翻查附录 | |
| \emph{例题}给出思路和解答，最后留一道类似的题目作为练习 | \emph{例题}给出分析和解答，最后附一道类似的题目留给读者练习 | §9 0.3: Method 分析, Your turn 练习; 练习题 avoided here because it is the end-of-chapter Practice item |
| \emph{常见误区}栏指出我们许多人在真正弄懂之前都曾有过的想法 | ……栏列出一些错误的想法，我们当中许多人在真正弄懂之前也曾这样想过 | the long modifier before 想法 split |
| \emph{实际应用}栏把物理与实验室…… | ……把书中的物理原理与实验室…… | "the physics": 物理 alone reads as the school subject |
| 每章最后是概念性和计算性的\emph{练习题} | 每章末尾有\emph{练习题}，包括思考题和计算题 | the course categories; 思考题 is now the Concept label (§9) |
| 而不是放在教师手册里 | 而不是放在教师用书中 | 教师用书 is the Chinese publishing word |
| 我们想弄清楚……能否在几周而不是几年内 | 我们想知道……能否用几周而不是几年的时间 | |
| 商业教科书很出色……也很难针对某一门具体课程加以改编 | 商业教科书质量很高……也难以按某一门具体课程的需要加以改编 | |
| 一本任何院系都能重新构建和维护的书将改变这一点 | 如果一本书任何院系都能自行重新构建和维护，这种情况就会改变 | conditional frame; no abstract noun as subject |
| 每一节的大纲及其范围和页数预算 | 每一节的大纲，规定该节的内容范围和页数 | ChatGPT's flag on 页数预算; see Doubts (term-base row) |
| 语言模型 Claude Opus 5.5 的多个实例按固定的顺序完成工作 | 每一节都由……的多个实例按固定的流程完成 | |
| 最后，章审读者通读整章 | 最后，另有智能体逐章通读全文 | ChatGPT's flag on 章审读者; the role is said with the verb 通读, the publishing word for reading a whole proof |
| Oliver Steinbock 审读了部分结果样本，裁定规则未作规定的问题，并在某个问题反复出现时修订规则 | Oliver Steinbock 抽查了部分结果，对规则没有涉及的问题作出决定，并在同一问题反复出现时修改规则 | ChatGPT's flag on 裁定规则未作规定的问题; 抽查 is the plain word for reading samples |
| 在追踪二氧化氮的衰减时没有考虑它的二聚 | 在描述二氧化氮的衰减时忽略了其二聚 | 追踪 is a calque of "followed" |
| 科学检查者标出了这个问题，编辑作了修正 | 科学检查者指出了这一问题，编辑随后作了修正 | |
| \opchemreviewerrors{} 个错误和 \opchemreviewproblems{} 个较小的问题 | ……处错误和……处较小的问题 | 处 is the measure word for errors in a text; the counts stay in the macros |
| 第~2~版回应了这两方面的审阅 | 第~2~版对这两方面的审阅意见都作了答复 | 答复 ties to the reply letter (答复信) of the next section |
| 书中仍难免有一些错误，每本教科书都是这样 | 书中仍会留有一些错误，每本教科书都是这样 | "will have reached these pages" |
| 本书的这一版是第~\opchemversion{}~版 | 读者现在看到的是本书第~\opchemversion{}~版 | "The book you are reading"; 读者 rather than 你, as Chinese prefaces address the reader |
| 它修正并扩充了第~1.0~版，存储库中的答复信列出了每一处修改 | 该版修正并扩充了第~1.0~版，每一处修改都列在存储库中的答复信里 | 它 removed |
| 把它扩展到它没有涉及的主题 | 补充书中没有涉及的主题 | double 它 removed |
| 我们希望你们当中有人会这样做。 | 我们很希望看到有读者这样做。 | flagged by the second opinion; keeps the warmth of "We hope that some of you will" |
| 审定的名词 | 公布的规范名词 | the committee publishes 规范名词 |

Kept: the headings (R53's front-matter row; see Doubts), 我们 for the two authors (R10), the PILOT sentence
译文尚未经母语为中文的读者审读 (still true), the 关于中文译本 claims (R54.3: nothing added).

## frontmatter_instructors.tex

| Old | New | Why |
| --- | --- | --- |
| 本书的一切都可以由任何人修改……包括文风 | 本书的所有内容都可以由任何人修改……文风也包括在内 | |
| 这一部分介绍本书是怎样组织起来的……以便你用自己选择的模型做同样的事 | 本部分介绍本书的结构……以便你用自己选择的模型完成同样的工作 | 你 kept: the reader acts (R11) |
| 其练习题和解答放在单独的文件中。正文中没有一个数字是手工输入的。 | 该节的练习题和解答另存为单独的文件。正文中没有任何数字是手工输入的。 | |
| 每个都附有来源 | 每个值都注明来源 | |
| 每一节都有一个位于 \path{book/compute/} 的 Python 脚本，它根据…… | 每一节在 \path{book/compute/} 中都有一个 Python 脚本，根据…… | 它 removed |
| 因此，修改……一个值并重新运行脚本，就会更新所有依赖于它的数字 | 所以，只要修改……某个值并重新运行脚本，所有依赖该值的数字都会随之更新 | 只要……就/都 frame; 因此 varied (R39a item 6) |
| 并用 veraPDF 按 PDF/UA-2 进行检查 | 并用 veraPDF 按 PDF/UA-2 标准检查 | 进行 chain (R39) |
| 包括在 320 像素宽的屏幕上的重排 | 其中包括版面在 320 像素宽的屏幕上的重排 | |
| 重新构建并不快 | 重新构建耗时较长 | |
| \path{CLAUDE.md} 是入口 | ……是入口文件 | |
| 涉及……；涉及……；涉及…… | 规定……；规定……；说明…… | three 涉及 in a row varied; "misconceptions" 错误观念 → 错误概念, the science-education word |
| 每一节的大纲及其范围和页数预算在 \path{outline/} 中 | 每一节的大纲，连同其规定的内容范围和页数，都在 \path{outline/} 中 | as in the preface |
| 编写本书的智能体各有一项任务，说明见 \path{agents/} | 编写本书的每个智能体只负责一项工作，各自的职责说明在 \path{agents/} 中 | |
| 编辑处理他们的发现；章审读者通读整章 | 编辑处理检查者发现的问题；最后另有智能体逐章通读全文 | as in the preface |
| 有几种做法起了决定性作用 | 起关键作用的是以下几条做法 | |
| 要给全文，不要给摘要 | 给全文而不是摘要 | |
| 让第二个独立的实例检查它 | 先让另一个独立的实例检查一遍 | |
| 只有编辑修改正文 | 只有编辑才修改正文 | |
| 模型会自信地犯错 | 模型犯错时往往显得很有把握 | "confident mistakes" as a plain statement |
| 要让一个人担任做决定的编辑，并对照来源核查…… | 作决定的编辑应当由人来担任；科学论断、历史事实、引文和图片许可都要对照来源核查 | |
| 最简单的起点是复刻：在 GitHub 上，同名按钮 \en{Fork} 会…… | 最简单的做法是从复刻开始：GitHub 上的 \en{Fork} 按钮会…… | |
| 你的复刻保留着与原存储库的关联，因此你以后可以引入我们的修正，也可以……提供回来 | 复刻与原存储库保持关联，因此以后你既可以把我们的修正合并进来，也可以……贡献回来 | |
| 都以永久 DOI 存档于 Zenodo（本版本：……），因此不用 GitHub 也可以工作 | 都在 Zenodo 存档并有永久 DOI（本版：……），因此不使用 GitHub 也可以开展这些工作 | |
| 按照 CC~BY~4.0 重复使用和改编；该许可要求署明本书 | 依据 CC~BY~4.0 许可协议重新使用和改编；该协议要求注明出自本书 | 署明 is not a word (署名 or 注明) |

## frontmatter_authors.tex

| Old | New | Why |
| --- | --- | --- |
| 在哥廷根大学学习物理 | 在哥廷根大学攻读物理学 | |
| 并在……完成研究生阶段的研究。他是…… | 研究生阶段的研究工作在……完成。现任…… | CV register |
| 他的研究探索化学和物理系统中的…… | 他的研究方向是化学和物理体系中的…… | 体系 is the chemistry word for a system |
| 如何产生复杂的斑图和结构 | 如何形成复杂的斑图和结构 | |
| 他的工作结合实验、数学建模和计算，应用范围从生物物理学到材料科学 | 其研究工作将实验、数学建模和计算相结合，应用涉及从生物物理学到材料科学的多个领域 | |
| 与同类模型一样，它先在大量文本上训练，再经过精调，以便…… | ……该模型先在大量文本上训练，再经过精调，使其能够…… | no 它 as subject |
| 它能读取文本和图像…… | Claude Opus 5.5 能读取文本和图像…… | as above |
| 能自行决定在回答之前推理多少，能撰写解释和计算机代码，并能使用软件工具完成多步骤的长任务 | 能自行决定回答之前推理的多少，能撰写解释性文字和计算机代码，还能借助软件工具完成耗时较长的多步骤任务 | |
| 参数量或训练所用的计算资源等细节 | 参数量、训练所用的计算资源等细节 | |

The photo alt text is unchanged (protected; see Checks).

## strings/ch10_04.py

Keys, `#n` placeholders and line breaks unchanged. Old → new:

| Key | Old | New | Why |
| --- | --- | --- | --- |
| circles: canister A\nsquares: canister B | 圆圈：气瓶 A\n方块：气瓶 B | 圆圈：钢瓶 A\n方块：钢瓶 B | R42 |
| Arrhenius line,\nextended | 阿伦尼乌斯直线\n（延长） | 阿伦尼乌斯直线\n及其延长线 | the dashed line is the line inside its range and its extension; 延长线 is the geometry word |
| CSV: three-parameter expression (#0–#1 K), extended | ……，延长 | ……，含延长部分 | 延长 alone reads as the verb |
| CSV: Arrhenius line (#0–#1 K), extended | ……，延长 | ……，含延长线 | as above |
| CSV: Canister | 气瓶 | 钢瓶 | R42 |
| s104-fig1-alt | 羟自由基与甲烷反应的 ln k 对 1/T 作图：十四个测量点落在一条直线附近，直线的斜率给出活化能。 | 羟自由基与甲烷反应 ln k 与 1/T 的关系图：十四个测得的数据点分布在一直线附近，由直线的斜率可求得活化能。 | 斜率 never the subject of 给出 (R39a item 1, CO F); 数据点 (item 2); 关系图 names the graph, 作图 is the operation |
| s104-fig1-long | 顶部的刻度给出温度本身; 十四个测量点中，七个使用气瓶 A 的甲烷…; 每个点都有; 各点沿…分布，该直线从最冷的点（右侧）处的 #9 升到最热的点（左侧）处的 #10；其斜率为…; 偏差约为百分之 #13 | 顶部的刻度标出对应的温度; 图中有十四个测得的数据点，七个所用的甲烷取自钢瓶 A…; 每个数据点都带有; 各数据点沿…分布，该直线由温度最低的数据点（右侧）处的 #9 升高到温度最高的数据点（左侧）处的 #10，斜率为…; 偏差约为 #13% | R39a item 2 (温度最低/最高的数据点, a test case); R42; R58c (percent as %, which the glossary also had) |
| s104-fig2-alt | 羟自由基与甲烷反应的 ln k 对 1/T 作图（…）：经评估的曲线向上弯曲，远高于延长的直线。 | 羟自由基与甲烷反应 ln k 与 1/T 的关系图（…）：经评估的曲线向上弯曲，远高于直线的延长线。 | 延长线 |
| s104-fig2-long | 一条阴影带标出; 该表达式的直线; 并画到这一范围之外；它在阴影带内沿着直线，在较高温度下弯向直线上方; #19 开尔文时的单个测量点（…）位于 #20，落在曲线上，其 k 约为直线给出值的 #21 倍 | 阴影带标出; 该表达式对应的直线; 图中画到了这一范围之外；该曲线在阴影带内与直线基本重合，温度较高时向上弯曲，位于直线上方; #19 开尔文时有一个测得的数据点（…），位于 #20，落在曲线上，其 k 值约为直线上对应值的 #21 倍 | 它 as subject removed; 直线给出值 (a line that "gives") → 直线上对应值; "follows the line" as 基本重合 (see Doubts) |
| s104-fig3-alt | 能量剖面示意图：能量从反应物升高，越过能垒，再降到比反应物高的产物。 | 能量剖面示意图：能量由反应物升高，越过能垒后降至产物，产物的能量高于反应物。 | "products higher" made a statement about their energy |
| s104-fig3-long | 能量沿纵轴向上增加，横轴为反应进程; 左侧的一条水平线; 曲线陡然升到一个平滑的最高点，标注为“能垒顶部”，然后降到右侧的一条水平线，即产物，其位置略高于一半高度; 跨到顶部 (twice) | 纵轴为能量，向上增大；横轴为反应进程; 左侧的水平线; 曲线陡然上升到唯一的一个平滑最高点，标注为“能垒的最高点”，然后下降到右侧表示产物的水平线，该水平线的高度略超过一半; 延伸到最高点 (twice) | R39a item 8 (能垒的最高点, matching the TikZ label); 一条 refrain dropped; "single" kept as 唯一的一个 |
| TIKZ {top of the barrier} | {能垒顶部} | {能垒的最高点} | R39a item 8 (the decision names the figure strings) |

Unchanged on purpose: 最小二乘拟合直线, 温度倒数 #0 K/$T$, the axis labels, 测量值，#0 K, 三参数\n表达式 (term base),
直线的\n温度范围, the CSV heads other than the three above, 横轴/纵轴 in the long descriptions (R47: they follow the
glossary), 七 and 四.

## NAMES, glossary and term base

- `strings_zh.py` `NAMES["Your turn"]`: 练一练 → **练习** (§9 0.3). `src/ch10_04.tex` still types `\step{练一练}`
  (ZH-W1's file); §9 requires both in the same commit, and `\step` compares with `\opchemzhYourTurnStep`.
  No other `NAMES` entry changes in §9 0.3 (分析 and 思考题 are typed in the sources).
- `strings_glossary_zh.md`: head note added; §1b Your turn 练一练 → 练习 (back-translation Exercise); the step-word
  note 思路 → 分析, and the item labels （概念题） → （思考题） recorded beside （数学技能）; §3a canister 气瓶 → 钢瓶,
  Arrhenius line （延长） → 及其延长线; §3b the two "extended" heads, Canister 气瓶 → 钢瓶; §3c the three alt texts
  and §3d the three long descriptions copied from the new strings (they contained 气瓶 and 能垒顶部); §3e
  {能垒顶部} → {能垒的最高点}, status approved (R39a item 8 is the decider's); §5 the coldest/warmest row →
  由温度最低的数据点处的 y₁ 升高到温度最高的数据点处的 y₂, and the top-scale row → 顶部的刻度标出（对应的温度）.
- `termbase_zh_pilot.md`: head note added; trap 12: the third form 范霍夫规则 → 范特霍夫近似规则, and its rule now
  says the misconception box names the rule (R43, OS 2026-12-01), superseding "the Chinese adds none" for that box;
  trap 14: 两个气瓶 → 两个钢瓶; B "top of the barrier": 能垒顶部 → 能垒的最高点, avoid 能垒顶部, context 马鞍点 and
  活化络合物 (not named in 10.4), status provisional (no source) → approved; not verified; B "the rule that rates
  double per 10 K": the English's description without a name → 范特霍夫近似规则, 增大到原来的 2～4 倍, the doubling
  as the lower end, avoid 增加 2～4 倍; B "gas canister": 气瓶 → 钢瓶 (气瓶 moved to context and avoid); G Method
  思路 → 分析, Your turn 练一练 → 练习, (Concept) （概念题） → （思考题）, with the CO L counts. Counts paragraph:
  approved but not verified 102 → 103, provisional 65 → 64, no source 13 → 12 (by hand, not by script).

## Doubts

1. **页数预算** (page budget) is an approved term-base row (F, "approved; not verified", no source). ChatGPT flagged
   it; I wrote 规定……的内容范围和页数 in the preface and instructors page and did not change the row, which is outside
   the rows I may change. R39a item 7 says a rewriter flags a term-base row rather than overriding it: the decider
   should either change the row to 页数 / 篇幅 or ask for 页数预算 back.
2. **章审读者** (chapter readers) has no term-base row; I removed the role noun and said it with a verb (另有智能体逐章
   通读全文). If the role name is wanted (it is one of the agent roles of `agents/`), 通读者 is my proposal.
3. **Headings of the preface** (本书是如何写成的 and the others) are R53's front-matter table and were not touched.
   本书是如何写成的 is a question-shaped heading; 本书的编写过程 would be the topic form of R53, if the decider wants
   it.
4. 为什么这样发生 for "why chemical change goes the way it does": the classic Chinese frame is 方向和限度, which would
   narrow the English; ChatGPT's 发生的原因 shifts it to "why it happens". Moderately sure of my choice.
5. s104-fig2-long "follows the line inside the band" → 与直线基本重合. 基本 is a hedge the English has only in the
   verb "follows" (the curve is not identical to the line: the IUPAC A lies 3% above the three-parameter recipe,
   English script note N6). The fidelity checker may want 沿直线走向 without 基本.
6. 读者现在看到的是 for "The book you are reading": 读者 instead of 你 in the preface, as in Chinese prefaces; the
   instructors page keeps 你 (R11).
7. The authors' photo alt text: 科学海报 → 学术海报 would be better but is protected by `macro_diff.py`.

## English-source issues (R48)

None found in these files. The fig2 long description's "about #21 times above the line" is already listed as
"source wording?" (`checks/questions_zh.md` Part C); the Chinese still states the ratio of k values.
