# Fidelity check 2: edits after the native chemist's reading of pilot 2 (ZH-K3, 2026-12-01)

Scope: the uncommitted working-tree changes under `translations/zh` (git diff of 2026-12-01): the Chapter 10 opener,
the radical dot `\zhrad`, and the atmospheric-science words (模式, 气块, 经评估的) in `src/ch10_04*.tex`,
`src/frontmatter_preface.tex` and `strings/ch10_04.py`. Compared for meaning only (R44, R44a, R46) against
`book/src/` (same file names) and the English values in `book/compute/out/ch10_04.tex` and `ch10_02.tex`.
No wording or style comments. Nothing was edited.

Result: 3 findings in the translation (0 must, 3 should), 1 rule conflict in the spec (should). No number, `\val`,
`\ref`, `\SI` or equation changed in the diff.

## Findings

### 1. `src/ch10_opener.tex:5`: 反应速率 for "the reaction ... times faster" (should)

- English (`book/src/ch10_opener.tex:6-8`): "a warming of 56 K makes the reaction that removes methane from the air
  2.8 times faster."
- Chinese: 对于大气中去除甲烷的反应，温度升高 56 K，反应速率即增大到原来的 2.8 倍。
- Class: distinction the book draws (rate against rate constant, R44.5); claim made more specific. The English says
  the reaction gets faster; the Chinese now names 反应速率, the defined quantity that depends on concentrations,
  while the number 2.8 (`s104-b-ratio`) is the ratio of rate constants (Section 10.4, line 10: 速率常数增大到原来的
  2.8 倍). The ratio holds for the rate only at fixed concentrations, which the opener does not say. The 倍 form
  itself is correct (R46: 增大到原来的 n 倍 = "to n times").
- Minimal fix: 温度升高 \SI{\val{s104-b-dT}}{\kelvin}，该反应即加快到原来的 \val{s104-b-ratio} 倍
  (R46 row "n times faster"; the earlier wording). If the editor prefers a quantity, 速率常数即增大到原来的
  \val{s104-b-ratio} 倍 is exact, but it says more than the English.

### 2. `src/ch10_opener.tex:4-5`: the added lead clause governs the methane example (should)

- English (`book/src/ch10_opener.tex:5-8`): three facts in parallel; the first two contrast two processes
  ("Half of a dose of amoxicillin leaves the body in 61.3 min, while the carbon-14 ... takes 5700 years to halve"),
  the third is the temperature sensitivity of one reaction.
- Chinese: 不同过程进行的快慢可以相差悬殊：阿莫西林……；对于大气中去除甲烷的反应，温度升高……
- Class: claim added. The clause itself only states what the English "while" contrast implies (different processes
  can differ greatly in speed), so for the first two examples it adds no new claim. But the colon makes all three
  items instances of it, and the third is not: it is one reaction at two temperatures, not two processes. The
  Chinese thereby presents the methane example as a difference between processes.
- Minimal fix: end the colon's list after the carbon-14 item: ……木炭中碳-14 的半衰期则为 \val{s102-c-th}~年。对于大气中
  去除甲烷的反应，温度升高…… (full stop for the semicolon; combine with finding 1).

### 3. `src/ch10_04.tex:315`: 该评估 lost its antecedent (should)

- English (`book/src/ch10_04.tex:381, 390`): "The evaluated Arrhenius expression for 200-300 K ... The evaluation also
  gives a three-parameter expression", that is, the evaluation behind the OH + CH4 expression just named.
- Chinese: line 307 now reads 的推荐阿伦尼乌斯表达式 (no 评估), and line 315 (unchanged) reads 该评估还给出了一个三参数
  表达式. The nearest preceding 评估 is now line 289 (因为评估时已将这一正反应的温度系数……), the evaluation of the
  N2O4 rate constants, before the subsection heading. 该评估 can be read as that evaluation, which is a wrong source
  for the OH·+CH4 expression.
- Class: reference changed (side effect of the 经评估的 → 推荐的 replacement at line 307).
- Minimal fix (line 315): 给出这一推荐表达式的数据评估还给出了一个三参数表达式：

## Rule conflict (spec, not the translation)

### 4. `spec/style_zh.md:476-478` and `spec/termbase_zh_pilot.md:75, 178, 180` contradict R2b (should)

- R2b (0.3.1, `style_zh.md:112-116`) makes "evaluated" 经数据评估推荐的 at first use and 推荐的 after it, and gives
  推荐的阿伦尼乌斯表达式 as the form. R44.5 (`style_zh.md:476-478`) still binds "evaluated 经评估的 ... never
  interchanged ... an evaluated expression is not called 推荐表达式", and term-base trap 20 and rows 178, 180 still
  list 经评估的 as the preferred form and 推荐表达式 / 推荐的 for "evaluated" as forms to avoid. The edited text
  (ch10_04.tex:307, 335, 369; ch10_04_solutions.tex:43; strings/ch10_04.py:82) uses 推荐表达式, so any later checker
  applying R44.5 or the term base will flag every changed place.
- Minimal fix: in R44.5 and term-base trap 20 / rows 178, 180, replace 经评估的 by "经数据评估推荐的 at first use, then
  推荐的 (R2b)", drop "an evaluated expression is not called 推荐表达式" and the 推荐表达式 avoid entry, and keep
  "recommended only between a and b" = 仅在 a～b 之间推荐使用.

## Checked, no finding

- **Radical dot.** 15 occurrences of `\zhrad`, matching the English one for one (ch10_04.tex: the 11 English lines with
  OH + CH4, incl. line 8 where both OH· and CH3· carry the dot; ch10_04_practice.tex: 4). Every dot sits on OH or on
  CH3 in the reaction OH + CH4 → H2O + CH3; none on H2O, CH4, NO, NO2, NO3 or anything else. The solutions and strings
  write no formula of these radicals (the strings use 羟自由基), so nothing is missing there.
- **推荐的 for "evaluated".** First use in Section 10.4 is the long form (ch10_04.tex:269, 经数据评估推荐的正反应速率常数,
  English line 332), before every short use; the preface (frontmatter_preface.tex:27) uses the long form for
  "evaluated reference data" and still states that values called measured include them. In each changed place the
  Chinese still says the expression or value comes from a data evaluation: 285 推荐值 (the evaluated E_a,f), 307 and
  335 the 200-300 K Arrhenius expression, 332 the three-parameter expression, 345 NO + O3 (with 仅在……之间推荐使用 for
  "is recommended only between", condition kept), 353 2 NO + O2, 363 and 369 (methane practice, "which combine other
  sets of measurements" kept), practice 14, 34, 46, 54, solutions 32, 43, 87 ("combines several other, older sets of
  measurements" kept, so the evaluated/fitted contrast survives), strings 82, 89.
- **模型, 气块.** ch10_04.tex:368-369: "Models of the climate and of air quality ... apply it at the temperature of each
  parcel of air. A model that used the room-temperature value everywhere would remove methane ... about
  `s104-i-ratio` times too fast" → 气候模型和空气质量模型……按模型中各处空气的温度取值。若模型处处采用室温下的值……约为实际速率的 n 倍. Condition
  (everywhere), direction (too fast) and the R46 form are kept; "each parcel" → 模型中各处空气 keeps the point that k is
  taken at the local temperature.
- **Opener, other parts.** 阿莫西林在体内的消除半衰期为 61.3 min for "half of a dose ... leaves the body in 61.3 min":
  Section 10.2 treats this as a first-order half-life (book/src/ch10_02.tex:9-10), so 半衰期 adds nothing. The carbon-14
  half-life, 56 K, 2.8, and the second sentence (rate laws turn such numbers into predictions; elementary steps explain
  where the rate law comes from) are kept.
- **Label 本章导读** (strings_zh.py, preface line 36): an editor's decision recorded in style_zh.md §9 (0.3.1); not a
  claim of the text, not flagged.
