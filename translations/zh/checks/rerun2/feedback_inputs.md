# Inputs for rerun 2: the feedback on pilot 1

Collected 2026-12-01 by the main session from OS's messages. No names of the faculty readers appear here.

## 1. Two Chinese chemistry faculty members (one junior, one senior), as relayed by OS

- One called it not textbook language, and unusual.
- The other said the text uses daily, human terms where the context demands technical terms: molecules "meet"
  (相遇, "like people") rather than "collide" (碰撞).
- Both said it reads like a translation. It can be understood but is not good.

## 2. ChatGPT on the Chinese pilot (pasted by OS; verbatim)

OpenPChem_zh_pilot_10.4_2026-11-26.pdf
PDF
evaluate whether the chinese language is authentic and natural for a college textbook
Overall assessment
The Chinese translation is quite good and entirely usable at the undergraduate level, but it does not consistently read as though it were originally written by a Chinese physical chemistry professor.

The scientific terminology is convincing, the grammar is generally sound, and the explanations are readily understandable. The principal weakness is that some sentences retain English rhetorical structures, metaphors, and patterns of expression.

My qualitative assessment of Section 10.4, targeting mainland Chinese university students:

Criterion

Assessment

Grammatical correctness

Excellent

Scientific terminology

Very good

Comprehensibility

Very good

Naturalness of Chinese prose

Good

Authenticity as a Chinese university textbook

Good to very good

Readiness for publication

Requires light linguistic editing

Importantly, this does not feel like conventional machine translation. The problems are predominantly subtle matters of idiom and register rather than basic language errors.

1. Where the translation sounds authentic
The technical vocabulary is largely excellent:

活化能 — activation energy

指前因子 — pre-exponential factor

基元反应 — elementary reaction

能垒 — energy barrier

不加权最小二乘拟合 — unweighted least-squares fit

阿伦尼乌斯公式 — Arrhenius equation

I cross-checked several of these against Chinese university teaching materials and the journal 大学化学 (University Chemistry). They are consistent with established mainland Chinese usage. 

dxhx.pku.edu.cn
+2

The mathematical derivations, worked solutions, and exercise instructions are particularly convincing. For instance:

指数函数的值是纯数，因此 A 的单位与 k 相同。

This is concise, natural scientific Chinese. Similarly, 常见误区 (common misconceptions) and 实际应用 (practical applications) are excellent choices for the instructional boxes.

2. Where the English origin becomes apparent
The following are representative examples from the printed pages 1–4.

Current Chinese

More natural Chinese

羟自由基与甲烷分子的相遇，大多以两者原样飞离告终。

羟自由基与甲烷分子之间的大多数碰撞并不导致化学反应。

碰撞必须提供的能量有多大，决定了这种增长有多陡。

反应所需的碰撞能量决定了速率常数随温度增大的快慢。

这是该气瓶最冷和最热的两个点。

这两个数据点分别对应最低和最高实验温度。

普通化学常把它压缩成一条经验规则。

普通化学教材通常用一条经验规则来描述这一关系。

就吸收了式中的负号

即可消去式中的负号

在那里斜率的微小变化就会使截距移动很远。

因而斜率的微小变化就会引起截距的显著变化。

随温度升高而减小的速率常数是一个更明显的信号。

速率常数随温度升高而减小，则是更明显的偏离阿伦尼乌斯关系的表现。

These examples illustrate the dominant problem: English expressions translated faithfully but not idiomatically.

3. Headings and pedagogical language
Some headings could be better adapted to Chinese university textbook conventions.

Current

Suggested

为何重要

本章导读

随温度升高的速率常数

速率常数随温度的变化

从两侧看同一个能垒

正、逆反应的能垒

弯曲的阿伦尼乌斯图

阿伦尼乌斯图的非线性

练一练

练习

实际应用：冷空气中的甲烷

实际应用：低温大气中的甲烷

These are stylistic preferences rather than necessary corrections. I would not systematically eliminate the book's more conversational teaching voice merely to imitate traditional Chinese textbooks.

4. The preface
The preface reveals the English origin somewhat more strongly than the scientific content.

For example, its opening sentence:

物理化学解释化学变化为什么会这样进行、以多快的速度到达终点，以及分子在这一过程中在做什么。

A Chinese textbook author would more naturally write:

物理化学研究化学变化发生的原因、进行的速率以及这一过程中的分子行为。

Similarly, phrases such as 页数预算, 章审读者 and 裁定规则未作规定的问题 sound somewhat mechanically translated.

5. Recommendation for the full translation
I would add one specific instruction to the Chinese translation rules:

Do not translate English sentence structures, metaphors, or rhetorical devices literally. Write idiomatic simplified Chinese appropriate for a modern undergraduate chemistry textbook in mainland China, while retaining the accessible, explanatory voice of the original. Prefer established Chinese scientific collocations over literal equivalents. Do not unnecessarily formalize or lengthen the prose.
I would proceed with the full Chinese translation. The pilot is sufficiently strong. I would add an independent linguistic editing agent whose sole responsibility is to eliminate translationese (翻译腔), rather than check scientific accuracy.

My assessment is based on the complete pilot, with selective external terminology checks. I did not compare every sentence against the English original, conduct a quantitative textbook comparison, or obtain independent native-speaker validation.

## 3. Second opinion, Claude Fable 5.2 (not native; 2026-12-01; verbatim report)

Note: its suggestion to include a Chinese-developed model among the blind judges is overruled by OS's standing rule
(no Chinese-developed model); the misconception point was verified against the course texts and adopted (see
`../rerun2_plan.md`).

## Second opinion on the Chinese pilot (Section 10.4, opener, preface)

Read in full: the Chinese `ch10_04.tex`, `ch10_opener.tex` and `frontmatter_preface.tex`; the English 10.4 lines 1–60; `style_zh.md` R1–R12, R37–R43, R47. I only grepped `pilot_check.md`. No files were changed.

**Caveat on my own judgment:** I am not a native reader either. I am fairly confident about collocations and which phrasings are calques, and less confident about fine stylistic choices (for example 须 versus 必须).

### 1. My judgment: closer to the colleagues than to ChatGPT

The grammar is clean, the terminology is mostly right, and the mathematical prose is already normal textbook Chinese (对式…两边取自然对数，得…；由式…解出…). The register fails in the narrative sentences and the headings, which are the parts a reader sees first. "Light editing" understates that. I would not call it unusable; I would call it readable, but obviously translated.

My own examples (line numbers in the Chinese `ch10_04.tex`):

- **Headings are English relative clauses.** 随温度升高的速率常数 (l.14), 从两侧看同一个能垒 (l.200), 弯曲的阿伦尼乌斯图 (l.302). A Chinese text would use topic headings such as 温度对速率常数的影响 or 正、逆反应活化能与反应热力学能变.
- **Metaphor calque.** 把…测得的速率常数变成一条直线 (l.12). Chinese says 以 ln k 对 1/T 作图得一直线.
- **"Nothing guarantees" calque.** 没有什么能保证… (l.97). Natural: 实测的 ln k 与 1/T 未必严格呈线性关系.
- **"Belongs to" calque, with a non-term.** 这个能量属于反应的速率，而不属于反应两端的状态 (l.95). 反应两端的状态 is not a term; 始态、终态 is.
- **Everyday words for data.** 最冷和最热的两个点 (l.136), 最热的点在左侧 (l.80), 截距的情况比斜率更差 (l.163), 是一个更明显的信号 (l.351). Textbook: 温度最低/最高的数据点.
- **Smaller items.**
  - 练一练 is school-book register.
  - 气瓶 is the regulatory word; I believe lab and lecture usage is 钢瓶 (moderately sure).
  - 它 as subject persists (l.12, 24, 340) despite R39.
  - In the preface, 分子在这一过程中在做什么 and 我们希望你们当中有人会这样做 are calques. The rest of the preface is acceptable.

### 2. Diagnosis: right, but four things are missing

- **Two layers are mixed.** Sentence register is fixable. The genre is not: opening a section with one flow-tube measurement and two gas cylinders is unlike the definition–formula–discussion pattern of Chinese texts. "Unusual" will partly survive any rewrite, and the editor should decide to accept that as the book's identity.
- **The rules pushed toward sentence mapping.** R38 asks for one Chinese sentence per English sentence and a character ratio. §7 requires back-translatable titles. R6 barred Chinese textbooks even as a register model, and nothing replaced them.
- **The checker shares the translator's blind spot.** Its report says the text reads as plain written Chinese "as far as a non-native checker can judge".
- **ChatGPT's "good" is not in conflict with the humans.** LLM graders reward grammaticality; its rewrite list is the real signal.

One content point for the editor: Chinese students learn the 10 K rule as 范特霍夫近似规则, usually stated as 2–4 times, not doubling. The misconception box may therefore miss its target as worded. I am fairly confident of this from memory of the standard texts; it is not verified.

### 3. The fix will help, but cannot be certified

It should move the text from "obviously translated" to "acceptable". Changes I would make:

- **Register model.** 大学化学 is article register. Use the open lecture notes already counted for terminology (PKU, ZUST), specifically their kinetics passages. Clarify in R6 that collocations and sentence frames are not protected wording.
- **Collocation table.** Give the agent a table (有效碰撞, 越过能垒, 以…对…作图得一直线, 由斜率求得…), not only a rule.
- **Paragraph-level rewrite.** Suspend R38's one-to-one sentence rule and the back-translation constraint on titles.
- **Narrow fidelity check.** Limit it to claims, numbers and references, and forbid wording comments, or it will pull the text back toward English.
- **Blind detection test in place of the native reader.** Mix old passages, new passages and real textbook passages. Ask several models, including a Chinese-developed one, which are translations. Report the detection rate before and after; this avoids the lenient-grading problem.
- **Keep the preface sentence** 译文尚未经母语为中文的读者审读.

### 4. A different model: not worth it

The main lever is the instructions, not the model. I have no evidence that I write better Chinese than Opus 5.5, and nobody available could verify a gain. Keep Opus 5.5 and use other models only as blind judges, which matches how the paper already uses ChatGPT.

### 5. Sample rewrite (first two prose paragraphs of 10.4)

**Paragraph 1, current**

> \ref{sec-ch10-rates}~节介绍的 $\mathrm{OH}+\mathrm{CH_4}\rightarrow\mathrm{H_2O}+\mathrm{CH_3}$ 流动管测量也在几个温度下进行过：\SI{\val{s104-b-Thi}}{\kelvin} 时的速率常数是 \SI{\val{s104-b-Tlo}}{\kelvin} 时的 \val{s104-b-ratio} 倍，而热力学温度只升高了 \val{s104-b-Tpct}\%，分子的平均速率也只增大了 \val{s104-b-vpct}\%（\ref{sec-ch01-speeds}~节）。速率常数随温度的变化远比分子速率的变化陡峭。大多数反应的这种变化都遵循同一条规律，它把速率常数与单一的能量，即反应物与产物之间能垒的高度，联系起来。同一条规律还能把在少数几个温度下测得的速率常数变成一条直线，由直线的斜率可得这一高度。

**Paragraph 1, mine**

> \ref{sec-ch10-rates}~节所述反应 $\mathrm{OH}+\mathrm{CH_4}\rightarrow\mathrm{H_2O}+\mathrm{CH_3}$ 的流动管实验还在若干温度下进行过。温度由 \SI{\val{s104-b-Tlo}}{\kelvin} 升至 \SI{\val{s104-b-Thi}}{\kelvin} 时，速率常数增大到原来的 \val{s104-b-ratio} 倍，而热力学温度仅升高 \val{s104-b-Tpct}\%，分子的平均速率仅增大 \val{s104-b-vpct}\%（\ref{sec-ch01-speeds}~节）。可见，速率常数随温度的变化远比分子速率剧烈。对大多数反应，这种变化服从同一规律，该规律将速率常数与一个能量参数相关联，即反应物与产物之间的能垒高度。根据这一规律，以少数几个温度下测得的速率常数作图可得一直线，由直线的斜率即可求出能垒高度。

Notes:
- 流动管测量…进行过：→ 所述反应…的流动管实验…进行过。 The reaction becomes the head noun and the colon splice is removed.
- "X 时的速率常数是 Y 时的…倍" → 温度由…升至…时，速率常数增大到原来的…倍. This is the standard frame, with the same ratio and both macros.
- 只…了 → 仅. Written register.
- 陡峭 → 剧烈, plus 可见. 陡峭 describes curves, not changes; the connective is one Chinese exposition expects. It is a small addition.
- 它把…与单一的能量，即…，联系起来 → 该规律将…与一个能量参数相关联，即…. Removes 它 and the comma-embedded apposition.
- 变成一条直线 → 作图可得一直线. Removes the metaphor. 作图 is a slight explicitation of what the key idea already states.

**Paragraph 2, current**

> 羟自由基与甲烷分子的相遇，大多以两者原样飞离告终。产物生成之前，化学键必须伸长并重新排列，这需要能量，而只有能量足够高的碰撞才能提供。速率足够大的分子所占的比例随温度升高而急剧增大，正如图~\ref{fig-ch01-spd-mb} 中麦克斯韦-玻尔兹曼（Maxwell–Boltzmann）分布的高能尾部所示，速率常数也随之增大。碰撞必须提供的能量有多大，决定了这种增长有多陡。

**Paragraph 2, mine**

> 羟自由基与甲烷分子的碰撞大多数并不引起反应，碰撞后两者原样分开。生成产物之前，化学键须先伸长并重排，这需要能量，而只有能量足够高的碰撞才能提供这一能量。由图~\ref{fig-ch01-spd-mb} 中麦克斯韦-玻尔兹曼（Maxwell–Boltzmann）分布曲线的尾部可以看出，速率足够大的分子所占的分数随温度升高而急剧增大，速率常数也随之增大。这一增长的陡峭程度取决于碰撞所须提供的能量的大小。

Notes:
- 相遇…飞离告终 → 碰撞大多数并不引起反应，…原样分开. This is the colleagues' point. "并不引起反应" makes explicit what "unchanged" implies.
- 重新排列 → 重排; 才能提供 gets its object. The original left the verb dangling.
- 正如…所示 moved to the front as 由图…可以看出. Evidence before claim is the Chinese order.
- 高能尾部 → 尾部. The English says only "tail"; I did not open the figure to see whether it is a speed distribution, so I kept it neutral.
- 比例 → 分数. This is the textbook word for "fraction" of molecules.
- 有多大，决定了…有多陡 → …的陡峭程度取决于…的大小. Removes the colloquial 有多…有多… frame; the meaning is the same.

## 4. ChatGPT on Spanish Section 10.4 (pasted by OS; verbatim), for its lesson on calques

## **Overall assessment**

The Spanish translation is **very good and largely authentic as a modern university-level physical chemistry textbook**. It reads fluently, uses appropriate scientific vocabulary, and preserves the original book’s approachable teaching style.

Nevertheless, there are occasional English calques and somewhat unnatural expressions that a professional Spanish-language science editor would probably revise.

I evaluated the six pages (217–222), primarily Section 10.4, from the perspective of a Latin American undergraduate readership.

| Criterion                             | Assessment                 |
| ------------------------------------- | -------------------------- |
| Grammatical correctness               | Excellent                  |
| Scientific terminology                | Very good                  |
| Comprehensibility                     | Excellent                  |
| Naturalness of Spanish prose          | Very good                  |
| Authenticity as a university textbook | Very good                  |
| Consistency of register               | Good                       |
| Readiness for publication             | Minor linguistic revisions |

My impression is that the Spanish version is somewhat more idiomatically successful than the Chinese pilot.

## **1. Scientific terminology**

The following terms are well chosen and consistent with materials used at universities in Mexico and Argentina:

- *Constante de velocidad, ley de velocidad*
- *Energía de activación, factor preexponencial*
- *Ordenada en el origen*
- *Ajuste por mínimos cuadrados*
- *Reacción directa, reacción inversa*
- *Preequilibrio, molecularidad*

Selective comparisons with teaching materials from UNAM and the Universidad Nacional de Quilmes confirm that the terminology is appropriate.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://tuaulavirtual.educatic.unam.mx\&sz=32)

TAV+2



I see no need for a substantial revision of the terminology database.

## **2. Expressions that reveal the English origin**

These are the most conspicuous examples I would revise.

| Page | Current Spanish                                                          | Suggested Spanish                                                                              |
| ---- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| 218  | Temperatura inversa                                                      | Inverso de la temperatura                                                                      |
| 218  | Los círculos y los cuadrados se midieron con metano de dos recipientes   | Los círculos y los cuadrados corresponden a mediciones con metano de dos recipientes distintos |
| 218  | El precio de la recta es un eje en el que la temperatura avanza al revés | Al linealizar la gráfica se invierte el sentido de la escala de temperatura                    |
| 219  | Ahora usted                                                              | Para practicar                                                                                 |
| 219  | Las temperaturas inversas son…                                           | Los inversos de las temperaturas son…                                                          |
| 219  | temperaturas cercanas a la ambiente                                      | temperaturas cercanas a la temperatura ambiente                                                |
| 220  | donde cB/c° hace de actividad                                            | donde cB/c° representa la actividad                                                            |
| 221  | Gráficas de Arrhenius curvadas                                           | Gráficas de Arrhenius no lineales                                                              |
| 221  | En los 56 K de la figura 10.7                                            | En el intervalo de 56 K de la figura 10.7                                                      |
| 221  | las mediciones en un intervalo más amplio se curvan                      | los datos obtenidos en un intervalo más amplio muestran una curvatura                          |
| 221  | la cara cinética de una constante de equilibrio igualmente grande        | el reflejo cinético de una constante de equilibrio igualmente grande                           |

The two recurring weaknesses are literal translation of English metaphors and insufficient attention to established scientific collocations.

## **3. Where the translation is particularly successful**

Consider this passage on page 217:

> En la mayoría de los encuentros entre un radical hidroxilo y una molécula de metano, ambos se separan de nuevo sin cambios. Antes de que puedan formarse los productos, los enlaces tienen que estirarse y reorganizarse, y eso cuesta energía, que solo pueden aportar las colisiones de mayor energía.

This is fluent, accessible Spanish. It does not sound mechanically translated. The expression *eso cuesta energía* is particularly effective for the intended teaching style.

Similarly, on page 221:

> Una energía de activación negativa no puede ser la altura de una barrera que los reactivos deban superar.

Clear, economical and pedagogically effective.

I would resist an editor's temptation to make such passages more formal.

## **4. Pedagogical voice**

| Expression                          | Assessment             |
| ----------------------------------- | ---------------------- |
| Idea clave                          | Excellent              |
| Idea errónea frecuente              | Good                   |
| Método                              | Good                   |
| Resolución                          | Excellent              |
| Ahora usted                         | Unnatural as a heading |
| En la práctica                      | Excellent              |
| Una barrera vista desde ambos lados | Engaging and natural   |

The overall tone is modern and accessible rather than the somewhat impersonal academic prose characteristic of many traditional Spanish-language textbooks. That is a strength.

## **5. Suitability for Latin America**

The language is reasonably neutral across Latin America. Choices such as *computadora*, *gráfica* and *solución* are entirely appropriate. There are no conspicuous Peninsular Spanish expressions that would alienate readers in Mexico, Colombia or Argentina.

The decimal-point convention is appropriate for the corresponding regional edition.

## **6. Recommended addition to the translation rules**

I would introduce the following instruction:

> Avoid English calques, particularly in metaphors, mathematical explanations, figure captions and instructional headings. Prefer idiomatic Latin American scientific Spanish. Preserve the conversational teaching voice, conciseness and level of formality of the original. Do not turn accessible explanations into bureaucratic academic prose.

## **Verdict**

**I would be comfortable giving this section to Spanish-speaking undergraduate chemistry students.** It needs light copyediting, not retranslation.

The remaining linguistic problems are sufficiently localized that an independent AI editing agent should be able to address most of them.

This is a qualitative linguistic assessment, not a blinded native-speaker evaluation or a sentence-by-sentence comparison with the English original.
