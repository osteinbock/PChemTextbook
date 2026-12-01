# Fidelity check, rerun 2, step 4 (ZH-K2, 2026-12-01)

Scope: `spec/style_zh.md` 0.3, R44, R44a, R46, R47, R1. Only claims, conditions, signs and directions,
quantitative relations, numbers and references, and the term traps are covered. Wording, register and naturalness
are not.

## Method

- Read each English file next to its Chinese counterpart, paragraph by paragraph, including boxes, captions,
  `\step` blocks, the alt texts and long descriptions in `strings/ch10_04.py` (compared with the English values in
  `book/compute/out/ch10_04.tex`), the FIG, CSV and TIKZ strings, and the three front-matter pages.
- Read the meaning of every `\val` used in a 倍, percent, "by"/"to" or comparison sentence from
  `book/compute/out/ch10_04.tex`, and checked the direction of each comparison against those values.
- Checked pilot 1 (`git show HEAD:translations/zh/src/...`) wherever a sentence looked doubtful, to tell new
  changes from wording that already passed the first fidelity check. Pilot-1 wording is flagged only where it is
  checkably wrong.
- Checked the term traps of `spec/termbase_zh_pilot.md` T (1, 3, 8, 9, 12, 13, 15, 16, 18, 19, 20) wherever they
  occur.
- Read both rewriters' notes (`rewrite_notes_W1.md`, `rewrite_notes_W2.md`) and gave a verdict on each doubt that
  touches meaning (below the findings).

## Mechanical check

From `translations/zh`, `python -I checks\rerun2\macro_diff.py src\<file>`:

| File | Result |
| --- | --- |
| `ch10_04.tex` | protected items identical (621 items) |
| `ch10_opener.tex` | protected items identical (16 items) |
| `ch10_04_practice.tex` | protected items identical (170 items) |
| `ch10_04_solutions.tex` | protected items identical (396 items) |
| `frontmatter_preface.tex` | protected items identical (0 items) |
| `frontmatter_instructors.tex` | protected items identical (3 items) |
| `frontmatter_authors.tex` | protected items identical (5 items) |

All seven pass. No typed number was found in the Chinese that the English lacks, apart from the approved 2～4 and
4 in the misconception box (R43) and the approved front-matter additions (the 关于中文译本 section, R54.3, and the
paths of the Chinese edition, OS decision 4). Every fix proposed below keeps the protected items unchanged.

## Findings

1. **`src/ch10_04.tex`:195–196.** Misconception box, last paragraph.
   - English: "The rule is a fair guide only for activation energies near \SI{\val{s104-m-Ea}}{...} and
     temperatures near room temperature."
   - Chinese: "只有当活化能接近 \SI{\val{s104-m-Ea}}{\kilo\joule\per\mole}、温度接近室温时，这条规则才近似适用。"
   - Problem: the box now states the rule in its localized form (2～4 times), and its own new sentence (l. 184) says
     that the upper end needs twice that activation energy. The localized rule therefore holds near room temperature
     for activation energies from about 49.5 to about 99 kJ/mol, not only near 49.5. The box's own N₂O₅ example
     (E_a = 92.4 kJ/mol, 3.65 times) falls inside the rule as stated in Chinese, so this sentence contradicts the box.
     The English sentence is correct for the English rule (doubling). It was carried over unchanged into the
     localized box. This is the issue the rewriter raised (W1 §5 doubt 1).
   - Class: claim. Severity: **must fix**.
   - Minimal fix (keeps the `\SI` item): 只有当活化能在 \SI{\val{s104-m-Ea}}{\kilo\joule\per\mole}
     到其两倍之间、温度接近室温时，这条规则才近似适用。 This mentions the factor two a second time. R43.4 allows "at
     most one sentence" on the upper end, so OS should confirm the second mention. It adds no number or value.

2. **`src/ch10_04.tex`:163.** Worked example, last paragraph.
   - English: "The intercept fares worse than the slope because it is an extrapolation …"
   - Chinese: "截距的不确定度比斜率大，因为截距是……外推……得到的"
   - Problem: the English compares the actual deviations of this two-point result (A 52% above the fit, E_a 7%), and
     the paragraph has just said that "each end point carries its own error". Trap 16 keeps 不确定度 (stated
     uncertainty) and 误差 (actual error) apart. As written, the Chinese says the intercept has the larger stated
     uncertainty, which is a different claim.
   - Class: term. Severity: should fix.
   - Minimal fix: 截距受到的影响比斜率更大，因为…… (or 截距的误差比斜率大，因为……).

3. **`src/ch10_04.tex`:264.** Paragraph after Derivation 10.x.
   - English: "For a reaction in dilute solution, where $c_\mathrm{B}/c^\circ$ serves as the activity …"
   - Chinese: "对稀溶液中的反应，$c_\mathrm{B}/c^\circ$ 即为活度，……"
   - Problem: "serves as" (is taken as, an approximation for the dilute solution) has become "is" (即为), which states
     an identity. Pilot 1 had 就充当活度; this rewrite strengthened the claim.
   - Class: claim. Severity: should fix.
   - Minimal fix: 对稀溶液中的反应，可用 $c_\mathrm{B}/c^\circ$ 代替活度，因子……根本不出现 (or ……$c_\mathrm{B}/c^\circ$
     可作为活度).

4. **`src/ch10_04_solutions.tex`:72–73.** Solution prc-ch10-arr-balance (b). The wording comes from pilot 1 but is
   checkably wrong.
   - English: "The two agree within \SI{\val{s104-n5-res}}{...}, about \val{s104-n5-respct}\% of the reaction
     enthalpy"
   - Chinese: "两者相差不到 \SI{\val{s104-n5-res}}{\kilo\joule\per\mole}，约为反应焓的 ……%"
   - Problem: 相差不到 x means "differ by less than x". The displayed values are 93.1 and 91.9 kJ/mol, a difference
     of exactly 1.2 = n5-res. Recomputed from the shown inputs, the difference is about 1.25 kJ/mol, so "less than
     1.2" is false. "Agree within" means "differ by at most".
   - Class: quantity. Severity: should fix.
   - Minimal fix: 两者相差约 \SI{\val{s104-n5-res}}{\kilo\joule\per\mole}，约为反应焓的 \val{s104-n5-respct}\%，……
     (or 两者之差在 \SI{…}{…} 以内). The same 相差不到 for "within" appears in solutions l. 88 (k298pct) and practice
     l. 61 (p1-agree). Those are not checkable from the shown numbers, so they are left as they are. 在……以内 would be
     the exact form if the fixer wants consistency.

5. **`src/frontmatter_instructors.tex`:52.**
   - English: "Models make confident mistakes."
   - Chinese: "模型犯错时往往显得很有把握。"
   - Problem: 往往 ("often") is a hedge the English does not have. The English is a plain general statement.
   - Class: claim. Severity: should fix.
   - Minimal fix: 模型犯错时也会显得很有把握。

### Count

| Class | Must fix | Should fix |
| --- | --- | --- |
| claim | 1 | 2 |
| condition | 0 | 0 |
| sign | 0 | 0 |
| quantity | 0 | 1 |
| number-reference | 0 | 0 |
| term | 0 | 1 |
| **Total** | **1** | **4** |

## Misconception box: verdict on the localization

- The wrong idea (l. 179) matches R43: the rule is named 范特霍夫近似规则 (and named the same way in the lead-in,
  l. 176), it is applied to every reaction, the 10 K comes from `\val`, and the phrasing is R46's 增大到原来的 2～4 倍
  (not 增加 2～4 倍).
- The computed case stays the doubling, introduced as the lower end (以规则的下限两倍为例). The equations and every
  `\val` are unchanged (macro_diff passes).
- **The upper-end sentence is correct.** "要达到上限 4 倍，则需要两倍于此的活化能，因为 4 的对数恰为 2 的对数的两倍".
  At a fixed temperature interval, E_a = R ln(k₂/k₁)/(1/T₁ − 1/T₂) is proportional to ln(k₂/k₁), and ln 4 = 2 ln 2
  exactly, so four times needs exactly twice the 49.5 kJ/mol. The interval (288 to 298 K) is clear from the
  sentence before it. The sentence uses R46's "to" sense (达到上限 4 倍), adds no value, and computes nothing.
- The rest of the argument still refutes the localized idea. NO + O₃ (1.17) and OH + CH₄ (1.22) fall below even the
  lower end, and the warmer interval (1.52) shows the dependence on the starting temperature. "恰好具有这一活化能的
  反应很少" stays faithful to the English and is still true. N₂O₅ (3.65) now falls inside the rule rather than
  beyond a doubling, which the box does not contradict.
- **One must-fix remains (finding 1).** The closing applicability sentence still describes the doubling rule. With
  that sentence fixed, the box is consistent and faithful to R43.

## Rewriters' doubts that touch meaning

- W2 doubt 5, s104-fig2-long 与直线基本重合 for "follows the line inside the band". This is faithful. 基本 matches the
  English "follows" (close to the line, not identical). No change needed.
- W1 doubt 2, 放热的基元反应相当于图……中反应的逆方向 for "shows the other side of Figure …". This is a fair reading.
  The figure shows an endothermic step, and its reverse is exothermic. It adds no claim the section does not
  support. No change needed, and the R48 "source wording?" flag can stand.
- W1 doubt 3, 给出的信息更为明确 for "is a clearer signal". This is faithful. No change needed.
- W2 doubt 1, 页数预算 → 规定该节的内容范围和页数. This is faithful: 规定 carries the sense of an allotted budget.
  Whether to change the term-base row is a term-base decision, not a fidelity issue.
- W1 doubt 1 is finding 1.

## Not checked

This check does not cover wording, style or register (R44a); the build, the PDF/HTML rendering and the figures as
drawn; the numeric content of the CSV files; `strings_zh.py` beyond its effect on `\step{练习}`; the glossary and
term-base edits; the title, copyright and version front-matter files; and the correctness of the English source
itself, except where it bore on a Chinese sentence. Values were recomputed only for finding 4 and for the ln 4 = 2 ln 2
sentence.
