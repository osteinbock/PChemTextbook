# Chinese pilot, second pass (rerun 2): report

2026-12-01. Plan: `../rerun2_plan.md`. Source unchanged: English 2.1.1 (`v2.1.1`); the English book was not touched.
All roles were Claude Opus 5.5 agents. The only other models were the blind judges (Sonnet 5.5, Haiku 5.5,
Fable 5.2). No native reader took part.

## What was done

| Step | Who | Output |
| --- | --- | --- |
| 1 Register model and collocations | ZH-M | `collocations.md` (about 120 rows, counts from 31 course texts); `register_model.md` and `blind_native_reserve.md` (internal, gitignored) |
| 2 Rule file 0.3 | ZH-R | `../../spec/style_zh.md` 0.3. New: R39a (register), R44a (narrow fidelity check). Changed: R6, R37, R38 (paragraph level), R43 (misconception box localized), R53 (topic headings), §9 box names |
| 3 Rewrite | ZH-W1, ZH-W2 | the ten files below; `rewrite_notes_W1.md`, `rewrite_notes_W2.md` |
| 4 Fidelity check | ZH-K2 | `fidelity_check.md`: 1 must-fix, 4 should-fix, none in signs, numbers or references; all applied |
| 5 Build and gate | main session | `zh_10_04.pdf` (18 pages), HTML; **GATE PASSED**: PDF/UA-2 (book and cover), line check 0 bad, axe 0 violations, reflow OK, 0 English fallbacks |
| 6 Blind test | main session, 8 judge runs | `blind_test.md`, `blind_scores.txt` |

**Files rewritten:**

- `src/ch10_04.tex`, `ch10_opener.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`;
- `src/frontmatter_preface.tex`, `frontmatter_instructors.tex`, `frontmatter_authors.tex`;
- the word strings of `strings/ch10_04.py`;
- `strings_zh.py` NAMES["Your turn"];
- matching rows in `spec/termbase_zh_pilot.md` and `spec/strings_glossary_zh.md`.

**Protected markup:** every `\val`, `\ref`, `\label`, `\SI`, `\term`, formula and environment is byte-identical to
pilot 1 (`macro_diff.py`, all seven .tex files).

## What changed in the Chinese

- **Collision vocabulary:**
  - 相遇 → 碰撞;
  - "most encounters end with the two flying apart unchanged" → 碰撞大多数并不引起反应.
  - The corpus has 0 hits for 相遇, 原样 and 飞离, and 395 for 碰撞.
- **Data and states:**
  - 最冷和最热的两个点 → 温度最低/最高的数据点;
  - 反应两端的状态 → 始态、终态.
- **Metaphors and frames:**
  - 变成一条直线 → 作图得一直线;
  - X 时的速率常数是 Y 时的…倍 → 温度由…升至…时，速率常数增大到原来的…倍;
  - 它 as a sentence subject removed.
- **Headings as Chinese topic headings:**
  - 温度对速率常数的影响; 对数式与阿伦尼乌斯图; 速率常数随温度变化的估算; 正、逆反应的活化能; 阿伦尼乌斯图的弯曲;
  - In practice: 低温大气中的甲烷.
- **Box steps and labels:** 思路 → 分析, 练一练 → 练习, 概念题 → 思考题.
- **Gas cylinders:** 气瓶 → 钢瓶.
- **The one content change (OS, 2026-12-01):** the misconception box now states the van 't Hoff rule as Chinese
  students learn it.
  - The rule is named 范特霍夫近似规则: 增大到原来的 2～4 倍 per 10 K.
  - The doubling is computed as the lower end.
  - One sentence adds that four times needs twice that activation energy (ln 4 = 2 ln 2); the fidelity checker
    confirmed it.
  - The box's closing sentence now says the rule holds for activation energies between that value and twice it,
    near room temperature (fidelity must-fix). Without this change the box contradicted itself.
- **Preface:**
  - opening sentence → 物理化学研究化学变化发生的原因、进行的速率以及这一过程中的分子行为 (in substance);
  - 页数预算 and 章审读者 rephrased.
  - The PILOT sentence (not read by a native speaker) stays.

## Result of the blind test

- **Detection did not change.**
  - Opus, Sonnet and Fable called all twelve book passages translated, old and new alike.
  - Haiku called 4 of 6 of each version translated.
  - Pooled: old 92%, new 92%.
  - Mean confidence: +3.4 old, +3.1 new.
  - Chinese course passages were called translated 2% of the time.
- **What gave the book passages away:** the judges cited discourse more than vocabulary:
  - one running example;
  - an English order of argument;
  - 我们;
  - glosses of English terms;
  - prose without the slips of real course notes.
- **What this means:**
  - The rewrite removed the vocabulary the faculty readers named, and it follows the corpus collocations.
  - It did not change what these models take as the mark of a translation, which sits in the structure the book
    keeps by design: example first, the reader addressed, an argument built on one measurement.
  - The second opinion of 2026-12-01 predicted this: "unusual" will partly survive any rewrite that stays
    faithful to the English.
- **Limit:** the measure is four models from one vendor, against course texts of a different genre. Whether
  Chinese chemists would now rate the text higher is unknown; no one was asked.

## For OS to decide

1. **Misconception box, closing sentence.** It now mentions the factor two a second time ("between this value and
   twice it"). R43 allowed at most one sentence on the upper end; this is a replacement, not an extra sentence.
   Keep it, or keep the old wording and accept the contradiction with N₂O₅.
2. **页数预算** was rephrased in the preface. Its approved term-base row was left as it was.
3. **钢瓶 and 阿伦尼乌斯图** rest partly on memory. 钢瓶 is "moderately sure". For 阿伦尼乌斯图 (kept, defined at
   first use) ZH-R was about 60% sure.

## A native chemist's reading of pilot 2, and the fixes (2026-12-01, later the same day)

A Chinese chemistry faculty member read pilot 2 (via OS). Her verdict: the main text looks OK; the opening box is
odd. She also raised three questions:

1. Why is OH not written as a radical?
2. She did not know the circled words 气候模式, 空气质量模式, 这类经评估的表达式 and 气块.
3. Had she ever seen "molecule" in Chinese units?

On the main text, her reading and the blind test point different ways. The blind test measures what Claude models
take to be translation; she is the reader the book is for.

Fixes applied (OS, "apply all"; rules 0.3.1):

- **Opener:** the label 为何重要 → 本章导读 (`strings_zh.py`, glossary, term base, preface). The paragraph is
  rewritten as a plain introduction: rates of different processes differ widely; the three examples; what the
  chapter covers. Numbers unchanged.
- **Radical dot (R2a):** OH· and CH₃· in all 15 formulas of 10.4 and its practice items, with the macro `\zhrad`.
  This is the second notation localization of the pilot; the English writes no dot.
- **Words of other fields (R2b):**
  - 模式 → 模型;
  - 气块 → 模型中各处空气;
  - 经评估的 → 推荐的, defined at first use as 经数据评估推荐的 (preface and 10.4), in the sources and two figure
    texts.
- **Unchanged:** "molecule" in cm³·molecule⁻¹·s⁻¹ (R19). Chinese physical chemistry courses use molar units, but
  this is the international unit for gas-phase rate data; the full book introduces it in Section 10.1.
- **Unchanged:** the preface's PILOT sentence (not read by a native-speaking reader). Her reading was informal.

Fidelity check of these edits: `fidelity_check_2.md`.

## Records

- **Working repository:** one commit holding everything above. The gitignored files are those that quote
  third-party course passages.
- **Public snapshot:** the same `translations/zh/` changes as one commit after `v2.1.1`.
- **Paper repository:** `pilot_translations/OpenPChem_zh_pilot2_*_2026-12-01.pdf`.

Nothing is pushed without OS's word.
