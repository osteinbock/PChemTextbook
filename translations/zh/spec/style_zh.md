# Style and format rules for the simplified-Chinese pilot (style_zh.md)

Version 0.2 (2026-11-26), for the pilot: cover, front matter, Chapter 10 opener and Section 10.4. Written by ZH-D, the
decider (Claude Opus 5.5), revised by ZH-R (Claude Opus 5.5), in English so that OS can read it without reading
Chinese; Chinese appears only for the Chinese forms. Models: the Spanish rule file `translations/es/spec/estilo_es.md`
0.4 and the external review that revised it (`translations/es/checks/review_rules_gpt.md`, applied here from the
start: separate synonym, context and avoid columns; approved separate from verified; a fidelity rule; a source-error
policy; a table of quantitative phrasings; titles with back-translations).

**Changes in 0.2 (2026-11-26, ZH-R)**, after ChatGPT's two reviews (`checks/review_research_gpt.md`, triaged in
`checks/review_research_gpt_triage.md`; `checks/review_rules_gpt.md`, items ZH-01 to ZH-10). Item by item, with the
rejected and narrowed points: `checks/review_rules_gpt_disposition.md`.

- §0a new: the authorities by full identifier, edition, status and date checked. GB 3101 and GB 3102 are recommended
  standards (GB/T); the published successor GB/T 3102.9-2026 (physical chemistry, in force 2028-01-01) is recorded
  but not used; CY/T 154—2017 (Chinese publications with embedded English) added; clreq is guidance (ZH-01).
- R31: full-width （） around anything that belongs to the Chinese sentence, including an embedded English term
  (CY/T 154 §5.9.2.1); half-width () only in math, equation numbers, item labels and English passages. This
  removes the contradiction with R14 (ZH-02).
- R12 and the term base: what "verified" means, with the independence threshold (three institutions in at least
  two lineages) and the routes; ten rows of A–F and three of G relabeled "not verified" (ZH-03, research point 7).
- R44.5 and new traps 18–20 in the term base: 活化能 against 能垒高度 and 阈能; the slow step against the
  rate-controlling step; measured, fitted, evaluated and recommended (research point 3).
- R16 documents `group-digits=integer`; the smoke test checks 8.314462618 and 12345.67890 (research point 4).
- R28a new: protected strings (code, URLs, DOIs, file names, software versions such as 1.11, reference identifiers);
  R33 keeps references and quantities together across lines; R57a new: typography at reading size, a build-checker
  item (research point 8).
- R58e: Chinese math speech is untested and an automatic fallback is not harmless (NVDA 2026.1's MathCAT offers
  Chinese only as zh-TW and falls back to English); the test goes to the native reader (research point 6).
- R46 "runs from … to …" is direction-neutral (ZH-06); R49 no longer claims that Koopmans or Davisson lack a Chinese
  form (ZH-07); R55 is an output contract for upright Han and italic Latin (ZH-08); cross-references in R2, R14, R19
  and the unit wording of R17 repaired (ZH-09); R11 no longer forbids the reader address the English front matter
  already has (ZH-10).
- Pipeline settings now follow the rules (`strings_zh.py`): unit products with a space (R18, provisional on OS A2;
  the dot since OS decided A2 on 2026-11-26),
  ranges with the unit once, 第 10 章 and 10.4 节 with no-break spaces, the section-build title in Chinese order,
  part numerals, a one-line cover title, months in Arabic numerals.

**Evidence.** "RN §n" = `translations/zh/termwork/research_norms.md` section n (ZH-N; sources opened unless marked);
"RT §n" = `translations/zh/termwork/research_terms.md` section n (ZH-T; 281 rows, counts in 31 course files from 13
institutions). "Memory" = not verified, and never the sole basis of a decided rule. No native input was available
today (BRIEF); every rule below that a native speaker could overturn is marked **[native]** and listed in
`checks/questions_zh.md` Part B. Rules marked **[OS]** wait on Part A there; the recommendation is used meanwhile.

Companions: vocabulary in `spec/termbase_zh_pilot.md`; fixed words of the build and of figures in
`spec/strings_glossary_zh.md`; decisions in `checks/questions_zh.md`. Rules are numbered R0–R58 (some in parts; R28a and
R57a added in 0.2) so that checkers can cite them in flags.

## 0a. Authorities, by edition (checked 2026-11-26)

A standard is cited by its full identifier and year. A newer edition changes no preferred term, symbol or English
quantity by its number alone: its text is compared first, and a deliberate change is recorded here.

| Identifier | Subject | Status as checked | How checked | Use in this edition |
| --- | --- | --- | --- | --- |
| GB 3100-1993 国际单位制及其应用 | SI and its use; unit names, legal units | not checked; prefix GB as printed | 1993 text opened (RN, RT §7); registry not reached | unit names and symbols (R17, term base §E) |
| GB/T 3101-1993 有关量、单位和符号的一般原则 | general principles | current, recommended (GB/T); a revision project is listed | the reviewer's SAMR registry entry; the registry could not be reached by ZH-R (expired TLS certificate) | number and unit typography (R15–R23) |
| GB/T 3102.4-1993, .5, .6 | heat; electricity and magnetism; light | not checked one by one; the 2026 news report calls the series GB/T 3102 | 1993 texts opened (RT §6) | names of quantities and constants |
| GB/T 3102.8-1993 物理化学和分子物理学的量和单位 | physical chemistry and molecular physics | current, recommended (converted to GB/T after its 2016 review) | the reviewer's SAMR registry entry; Chinanews 2026-11-14 (a nine-part revision of the GB/T 3102 series, in force 2028-01-01) | **the baseline**: "item 8-29" in the term base means this edition |
| GB/T 3102.9-1993 原子物理学和核物理学的量和单位 | **atomic and nuclear physics** | not checked one by one (as the row above); merged into a new part by the 2026 revision | 1993 text opened (RT §6); Sina 2026-11-14 on the merger | constants page: "item 9-7" means this edition |
| GB/T 3102.9-2026 量和单位 第9部分：物理化学和分子物理学 | **physical chemistry** (identical to ISO 80000-9:2019) | published 2026-10-30, in force 2028-01-01, replaces GB/T 3102.8-1993 | the reviewer's SAMR registry entry; the nine-part release and its date confirmed by Chinanews and Sina (2026-11-14); full text not obtained | **not used** in the pilot; to be compared before the full book. Never cite "GB 3102.9" without year and title |
| GB/T 15834—2011 标点符号用法 | punctuation | in force | text opened (RN §4) | R28–R31, R36 |
| GB/T 15835—2011 出版物上数字用法 | numbers in publications | in force | text opened (RN §3) | R16, R20, R22, R24, R26 |
| CY/T 154—2017 中文出版物夹用英文的编辑规范 | Chinese publications with embedded English (press and publication industry standard, recommended) | issued and implemented 2017-04-17 (its cover); later status not checked | text opened (nppa.gov.cn PDF, pages read as images) | R14, R28, R28a, R31–R33, R56 |
| CNTERM (术语在线) | approved scientific terms by discipline | – | single-entry lookups (RT §1); dictionary and year per row | term base |
| W3C clreq (Requirements for Chinese Text Layout) | layout | a W3C note: guidance, not a standard | opened (RN) | R33, R55, R57 |

The research files (RN §1, RT §1) describe the GB 3100–3102 series as mandatory; for GB 3101 and GB 3102 that is
outdated and this table supersedes them. GB 3100 is cited without a status claim until the registry is reached.

## 0. Source and what carries over unchanged

- **R0. Source revision.** The pilot translates English version 2.1.1: tag `v2.1.1`, commit `8ae61457`; the last
  commit that changed `book/src` before it is `8d38a3d3` (2026-11-25). Every translated file records the tag and
  commit in its first comment line. A later English change reaches the Chinese only as a diff against that commit.
- **R1. Numbers never by hand** (CLAUDE.md rule 1). Every number comes through `\val{…}` or the `#n` placeholders of
  the figure strings. The Chinese edition computes nothing, rounds nothing and adds no number. The few numbers the
  English types literally (dates, "630 pages", "four days" in the preface) are copied, not recomputed; their order
  may change (2026 年 11 月 10 日), their digits never.
- **R2. Symbols** follow `spec/notation.md` unchanged, including the upright Latin subscripts (R50).
- **R3. Structure** (anatomy, boxes, numbering, equations, tables, figures, accessibility) follows `spec/formatting.md`
  and `spec/figures_and_accessibility.md`. Every equation is the English equation.
- **R4. Voice** follows `spec/voice_textbook.md` in sense (§5 below): picture before equation, numbers carry the
  claims, "we" for shared reasoning, no rhetorical questions, honest limits.
- **R5. No citations** in the chapters (style_guide.md §10).
- **R6. No wording, problems, titles or feature names from commercial textbooks** (CLAUDE.md rule 4), including the
  Chinese editions of Atkins, Levine, Castellan, McQuarrie and Chang and the Chinese university textbooks (Tianjin
  University, Fu Xiancai). None of their feature lists could be opened (RN, RT §1), so the names in §9 are checked only
  against what was opened. Also not reused: the national school textbook's own rubric names (PEP: 思考与讨论, 资料卡片,
  科学史话, 练习与应用, 方法导引, 整理与提升, 研究与实践; RN §11), a state book's branded features.
- **R7. Checkers flag; only editors (fixers) edit.** No defensive hedges added in translation.

What does **not** carry over: the US spelling and punctuation of style_guide.md §7 and §7a (serial comma, US
quotation marks and their punctuation, the thousands comma, the en-dash range, the date form). §3–4 replace them.
Everything written in English for OS stays US English.

## 1. Variety and register

- **R8. Simplified Chinese, mainland usage** (OS, BRIEF 2026-11-26). Governing texts (§0a): GB 3100-1993 and the
  recommended standards GB/T 3101-1993 and GB/T 3102-1993 (quantities and units; GB/T 3102.8-1993 for physical
  chemistry), GB/T 15834—2011 (punctuation), GB/T 15835—2011 (numbers), CY/T 154—2017 (English inside Chinese text),
  and CNTERM (术语在线, 全国科学技术名词审定委员会) for terms (RN §1, strong). A recommended national standard is still
  the first authority for names and symbols. No Traditional characters, no Taiwan
  forms: 「」 quotation marks, 波兹曼, 萤幕, 莫耳, 活性度 are all wrong here, even where a zh.wikipedia title shows them
  in the zh-cn view (RT §1 item 4).
- **R9. Written register (书面语).** Neutral expository prose as in university texts; no colloquial particles (吧, 呢,
  啊), no school-book exhortation ("让我们…吧"), no 您.
- **R10. "We" (我们) for shared reasoning**, as the English uses it (about 3–4 per 1,000 English words). Chinese often
  drops a subject the English needs: drop 我们 where the sentence reads naturally without it, never add it where the
  English has none.
- **R11. Exercises, Your turn and Try it: bare imperatives, no pronoun** (计算……，求……，估算……，解释……，比较……，证明……),
  as university problem sets do (RN §2: PKU 计算 15, 求 18; ZUST 求 20). No 你 or 您; 请 only where the English says
  "please" (it never does in the book). Chapter prose adds no second-person address. Where the English front matter
  or an instruction addresses the reader (the preface's invitation to improve the book; the instructors' page, where
  the reader makes a fork in their own account), the Chinese keeps who acts and who owns what; drop the pronoun where
  Chinese reads naturally without it, never shift the action to the authors.
- **R12. Norm against classroom.** Where the national norm (GB, CNTERM) and teaching usage differ, the classroom form
  when it clearly prevails, counted by independent institutions and lineages, not by occurrences (SCNU, CTBU and ZUST
  share slide text and count as one lineage, RT §1); unless the norm calls it wrong or outdated, or it would collide
  with another quantity or term the book needs. "Clearly prevails" means: used in at least three institutions of at
  least two lineages, and in more institutions than the rival form. A zh.wikipedia title or redirect is a lead, not a
  norm. Ordinary polysemy is resolved by context. The term base applies this row by row and states the counts; its
  head defines "verified" with the same threshold.

## 2. Synonyms and English terms named once

- **R13. A true synonym is named once**, in full-width parentheses after the preferred form at the definition
  (`\term`), with 又称 ("also called"): 热力学能（又称内能）. Only the "True synonym [once: yes]" column of the term base
  may be named; the "Context form" and "Avoid" columns never enter the text as synonyms. Where the English itself
  names an alternative ("also called the frequency factor"), the Chinese translates that sentence and adds nothing.
- **R14. The English term once, at each `\term`**, in full-width parentheses and tagged `\en{…}`:
  活化能（\en{activation energy}）, as CY/T 154 §5.9.2.1 sets an explanatory English word inside a Chinese sentence
  (its example: “高峰论坛”（summit forum）). Chinese university texts give the English at a key term's first
  appearance, and students read the English literature (memory, not verified **[native]**). If a synonym is also
  named, the English comes last: 热力学能（又称内能，\en{internal energy}）. When the English term contains a
  scientist's name, R49's Latin name is not given separately: 阿伦尼乌斯公式（\en{Arrhenius equation}）. Inside the
  parentheses the English keeps its own conventions (lower case, an English comma between a full name and its
  abbreviation: CY/T 154 §5.4.2.2, §7.1).

## 3. Numbers, units, decimal marker, grouping

- **R15. Decimal point** (GB/T 3101-1993 §3.3.2, GB/T 15835 §5.1.2, every source opened; RN §3a, strong). No comma build.
- **R16. Digit groups: thin no-break space, from five digits; four digits ungrouped; decimals ungrouped**: 12 400,
  1721, 0.0080, 2625.4996394792 (the English rule with a space for the comma). Allowed by GB/T 3101-1993 §3.3.1 (space, never
  a comma or point) and GB/T 15835 §5.1.1 ("四位以内的整数可以不分节"). Never a comma between digit groups. The school
  textbook groups from four digits and in decimals (6 398, 0.008 0; RN §3a): **[native]**. Settings: siunitx
  `group-separator={\,}, group-minimum-digits=5, group-digits=integer`; `group-digits=integer` is what keeps the
  decimals ungrouped (siunitx groups both parts by default), and `strings_zh.sisetup()` writes it from
  `NUMBERS["group_decimals"] = False`. The value layer (`tools/zh_values.py`) never groups decimals. The smoke test
  prints 8.314462618 and 12345.67890 and must show 8.314462618 and 12 345.67890.
  **Exception: the constants page** groups the digits of the CODATA values in threes on both sides of the point
  (8.314 462 618…, 6.626 070 15), as the English constants page does (`\opchemconstantstable`, siunitx
  `group-digits=decimal`) and as CODATA prints them; everywhere else decimals stay ungrouped (ZH-F2, 2026-11-26,
  review ZH-16).
- **R17. Unit symbols as in English**: the SI units (K, kJ, mol) and the non-SI units the English uses (bar, L, eV,
  atm), unchanged; never Chinese unit symbols (千克, 摩, 焦, 开) and never a mix of the two ("km/小时"; GB 3100-1993
  §6.1.2, §6.2.3). A space between number and unit (GB/T 3101-1993 §3.4; CY/T 154 §12.2.2): 52.3 kJ·mol⁻¹, 25 °C.
  Unit symbols take no plural and no period.
- **R18. Products of units: the half-high dot, kJ·mol⁻¹, cm³·molecule⁻¹·s⁻¹** (decided by OS, 2026-11-26, Part A
  item 2, option b; until then the English thin space, provisionally). GB 3100-1993 §6.2.2 allows the space and the
  half-high dot; Chinese practice prints the dot (kJ·mol⁻¹; RN §3c). The dot is set in every place a unit prints, by
  one build switch, `strings_zh.NUMBERS["unit_product"] = "dot"`: siunitx (`inter-unit-product`), the units typed by
  hand in math, `\mathrm{cm^3\,molecule^{-1}\,s^{-1}}` (54 in Section 10.4; translators keep typing `\,`, and
  `tools/make_wrappers.py` builds from a copy with `\cdot`, `strings_zh.tex_unit_products`), and the figure and table
  texts (`compute/run_zh.py`, `strings_zh.text_unit_products`). The dot is set close, with no space on either side
  (`strings_zh.UNIT_DOT`; in HTML `html_unit_dots`, `postprocess_zh.py`): siunitx's binary spacing made one unit
  too wide for a 320 px screen. Never the dot in one place and the space in another.
  Never type a text dot · in a unit: in Chinese text it comes from the Chinese font (`zh_punct.lua`).
- **R19. "molecule" in units stays Latin**: cm³·molecule⁻¹·s⁻¹, cm⁶·molecule⁻²·s⁻¹. GB 3100-1993 forbids Chinese words
  inside a compound unit, and Chinese kinetics papers write the unit in Latin (RT §7, search summaries). In alt texts
  and long descriptions the unit is spoken in words: 立方厘米每分子每秒 (R58c, term base §E). No `\kcm` macro is
  needed.
- **R20. Percent without a space**: 5%, 2.8% (GB/T 15835 examples; PEP 83%). Same as English.
- **R21. °C as two characters**, with a space before it (25 °C); not the single character ℃, which PEP uses (66) but
  which would mean one more conversion in the value layer **[native]**. Rare in the pilot.
- **R22. Ranges: the wave dash ～ (U+FF5E) without spaces, unit once at the end**: a～b K (GB/T 15834
  §4.13.3.2; GB/T 15835 §5.1.3; PEP 57 ranges with the wave dash, 0 with the en dash; RN §3b). Percent signs and powers
  of ten are repeated on both ends: 5%～8% (GB/T 15835: "15%～30%（不写为 15～30%）"). In prose also 在 200 K 到 300 K 之间
  or 从 200 K 到 300 K. Never the English en dash between numbers. siunitx ranges: `range-phrase={～}`,
  `range-units=single`, so that typed and generated ranges look alike (set in the pipeline since 0.2; 10.4 has no
  siunitx range; a percent range would need `repeat` for that unit, strings glossary §1a). The `#0–#1` of an English CSV head becomes `#0～#1`.
- **R23. Negative numbers** with the true minus sign (−); scientific notation with ×: 6.022×10²³ (GB/T 3101-1993 §3.3.3:
  China uses ×).
- **R24. Arabic numerals for measured and computed values** (GB/T 15835 §4.1.1). Where the English writes a count as
  a word (one to nine without a unit: "seven temperatures", "two canisters"), the Chinese writes a Chinese numeral
  with its measure word: 七个标称温度, 两个气瓶. 两, not 二, before a measure word and before 倍 (两个, 两倍); 二 in ordinals,
  fixed terms and compound numerals (第二, 二级反应, 十二). A count from `\val` printed as a word (`s104-b-nT` "seven")
  comes as 七 from the strings table; the translator writes the measure word after it in the source.
- **R25. Large numbers in words**: English million = 百万, billion = 十亿 (never 亿, which is 10⁸) (memory; certain).
  The book uses powers of ten; this concerns prose only.
- **R26. Dates**: 2026 年 11 月 26 日, month and year as 2026 年 11 月 (GB/T 15835: Arabic numerals for calendar dates;
  memory, not verified). The version line's month comes from a month table (November → 11 月), as Spanish does.
- **R27. Section, figure and equation numbers keep the point** (10.4, 式 (10.12)); they are not decimals.

## 4. Punctuation, quotation marks, spacing, cross-references

- **R28. Full-width punctuation in Chinese text**: 。，、；：？！（）《》 “ ” ‘ ’, the dash —— (two U+2014) and the
  ellipsis …… (two U+2026), each never split across lines (GB/T 15834 §5.1). ASCII punctuation only inside math,
  numbers, English passages (CY/T 154 §4.2: inside embedded English, the English conventions), URLs and file names.
  Typed as Unicode, never as TeX ligatures (`` ` ``, `''`, `--`, `---`). An English book or journal title is set in
  italic Latin, not in 《》 (CY/T 154 §10.1); an English article title in Chinese quotation marks, upright (§10.2).
- **R28a. Protected strings.** No punctuation, spacing, digit-grouping or number-form rule of this file applies inside
  code, commands and identifiers, URLs, DOIs, file and path names, software and version numbers (Psi4 1.11 stays
  1.11, never 1,11 or 1.1 1), standard identifiers (GB/T 3102.8-1993, ISO 80000-9:2019, PDF/UA-2, WCAG 2.1),
  reference labels (`\ref`, `\label`, P10.4, C10.2) and equation or section numbers. They are copied character for
  character; a build pass or a checker that rewrites punctuation or spaces must skip them. (The German and Spanish
  2.1.1 editions printed the Psi4 version as "1,11".)
- **R29. Quotation marks**: “ ” outside, ‘ ’ inside (GB/T 15834 §4.8; RN §4, strong). Never 「」. A sentence-final
  period stays inside only when the quotation is a complete sentence used on its own; otherwise it goes outside
  (GB/T 15834 B.2.1). The English coinage in quotation marks on first use (voice §1.11) keeps its marks: “范德华环”.
- **R30. Lists**: the enumeration comma 、 between items of a series and 和/与/及 before the last, with no comma there
  (no serial-comma question; GB/T 15834 §4.5): 压力、体积和温度; c°、R 和 p°.
- **R31. Dashes and parentheses.** The English paired em dashes become commas or full-width parentheses （）; the
  Chinese dash —— only for an explanatory insertion the English sets off the same way, in pairs. The parentheses
  follow the sentence they belong to, not the script inside them (CY/T 154 §5.9.2): full-width （） for every
  parenthesis of a Chinese sentence, including an embedded English term, name or abbreviation: 活化能（\en{activation
  energy}）, 阿伦尼乌斯（Arrhenius）, （概念题）. Half-width () only inside math, around equation numbers in
  references (式 (10.4), R34), in item labels (a), (b), and inside an English passage whose own parentheses they are
  (§5.9.2.2). Parentheses inside protected strings stay as they are (R28a).
- **R32. Spacing between Han and Latin** (RN §6b; pipeline tested): type **one ordinary space** between a Han character
  and a Latin word, a digit, an inline formula, `\val` or `\ref`; type **no space** next to full-width punctuation;
  never two spaces. "当温度为 298 K 时，速率常数 k 约为……". Spaces between two Han characters are removed by the
  build. A checker tests this mechanically. CY/T 154 §8.1–8.2 leaves the space to the publisher if used consistently,
  and forbids it next to Chinese punctuation, which is this rule.
- **R33. Line breaking** follows the Chinese prohibitions (no line starts with 。，、；：？！）》” and none ends with
  （《“), which babel's zh-Hans locale applies; the build's line check must report 0 bad lines. A number stays on the
  line of its unit, and a short reference on the line of its label (CY/T 154 §9.4): type `~` there (`图~\ref{…}`,
  `式~(\ref{…})`, `\ref{…}~节`; siunitx and `\val` with a unit do it themselves). English words in Chinese text are
  not hyphenated by hand; names and abbreviations are never split (§9.1, §9.4).
- **R34. Cross-references** (RN §5; journal, open textbook and school book agree on the pattern):

  | English | Chinese | LaTeX |
  | --- | --- | --- |
  | Figure 10.4 | 图 10.4 | `图~\ref{fig-…}` |
  | Table 3.1 | 表 3.1 | `表~\ref{tab-…}` |
  | Eq. 10.4 | 式 (10.4) | `式~(\ref{eq-…})` (the tag as printed; half-width parentheses) |
  | Section 10.4 | 10.4 节 | `\ref{sec-…}~节` |
  | Chapter 10 | 第 10 章 | `第~\ref{…}~章` (Arabic numerals: they come from `\ref`) |
  | Part II | 第二部分 | from a five-entry table in the strings |
  | Example 10.2, Derivation 10.1 | 例题 10.2, 推导 10.1 | `例题~\ref{ex-…}`, `推导~\ref{der-…}` |
  | P10.4, C10.2 | P10.4, C10.2 | `\ref{prc-…}`, `\ref{chl-…}` (Latin letters kept; §9) |
  | the Math note of Section 8.3 | 8.3 节的数学注释 | |

  The PEP hyphen form 图2-3 is a school-book convention and clashes with the book's numbering. A sentence may begin
  with a reference in Chinese (式 (10.12) 表明……): the English rule against it exists because of the abbreviation
  "Eq." **[native]**. Do not write 公式 (10.4): 公式 is kept for named formulas (term base).
- **R35. Box labels**: label, number, full-width colon, title, with no space after the colon (the full-width colon
  carries its own space): 例题 10.2：由两个温度求活化能; 实际应用：冷空气中的甲烷. The label must not end a line alone (a
  break penalty after the colon, pipeline). Run-in labels (要点, 数学, the opener fields) end with a full-width colon
  where the English has a period or colon, and with nothing where the English has nothing.
- **R36. Headings**: no final punctuation (GB/T 15834 B.3.5): "10.4 活化能与阿伦尼乌斯图".

## 5. Voice and fluency: modern written Chinese, not translated English

- **R37. Translate the sense, not the sentence.** Sentence boundaries may move; content, numbers, the order of
  arguments and paragraphs stay. Nothing added, nothing dropped (§5a).
- **R38. Sentence length.** About 1.5–1.8 Chinese characters per English word (memory; the pilot measures it). One
  Chinese sentence per English sentence where natural; split a comma chain that runs past about 80 characters
  ("一逗到底") with 。 or ；. Short sentences only to close or turn a thought, as in English (voice §6.1).
- **R39. Translationese to avoid** (memory, not verified; the native reader extends the list), flagged as style (class
  c) unless the meaning changes:
  - the passive 被 for English passives: 速率常数在几个温度下测得, not 速率常数被测量;
  - nominal chains with 进行/作出: 计算, not 进行计算; 比较, not 作出比较;
  - more than two or three 的 in one noun phrase; restructure;
  - 一个/一种 as a calque of the English article where Chinese needs none ("一个速率常数" for generic "a rate constant");
  - 它/它们 for "it/they" where the noun or nothing reads better;
  - 当……的时候 → ……时; 对于……来说, 通过……, 基于…… as calques of "for", "by", "based on";
  - 我们 in every sentence (R10).
- **R40. Connectives of the English voice**: Accordingly → 因此, 于是, 由此可见 (vary); Hence, mid-sentence → 因而, 所以;
  Note that / Notice that (guarding against a misreading) → 注意, 需要注意的是 (sparingly); Not X but rather Y → 不是……，
  而是……; While X, Y (concession) → 虽然……，但……; in good agreement with → 与……吻合得很好; surprisingly → 出人意料的是. No
  rhetorical questions.
- **R41. Name operations, not their results** (German lesson L2): 对式 (10.11) 两边取自然对数, 取指数; never two formulas,
  numbers or equation numbers side by side without a word between them (German lesson L1).
- **R42. Objects named by function**: the gas canister is 气瓶 (气瓶 A, 气瓶 B); a flask 烧瓶; an ice bath 冰浴. The
  checker asks of every everyday or laboratory object: would a lecturer in Beijing or Shanghai say exactly this word?
- **R43. Misconception box.** The wrong idea is set in the misconception face (R55), worded so it is recognizable at
  a glance as the wrong idea: 有些学生以为……; 人们很容易以为……; 一种常见的理解是……; never 许多学生 ("many students");
  vary the opener within a chapter (style_guide §9).

## 5a. Scientific fidelity: meaning beyond the numbers

R1 protects the numbers; these rules protect what the sentences claim. A fluent Chinese sentence that states a
different condition, direction or relation is a translation error, however well it reads.

- **R44. What must survive translation unchanged.** A scientific-fidelity checker compares each English sentence with
  its Chinese version for:
  1. **Conditions and qualifiers**: negation and its scope (并非所有……都 "not every" against 所有……都不 "none"); only if
     (只有……才, a necessary condition) against 只要……就 (a sufficient condition, which reverses the logic); unless
     (除非……否则); approximately, about, at most, at least (约, 至多, 至少); in the limit, for small x, at low pressure;
     usually against always; the scope of 只 ("only").
  2. **Sign and direction**: increase against decrease; forward against reverse (正反应, 逆反应); from A to B; heat
     taken up against given off (吸热, 放热); which side of the barrier.
  3. **Quantitative relations**: twice, half, n times, proportional, inversely proportional, scales as; numerator and
     denominator; per mole, per mole of reaction, per molecule. The table in R46 fixes the phrasings.
  4. **Conditions held fixed**: constant pressure against constant volume, in concentration units against in
     pressure units, at equilibrium.
  5. **Distinctions the book draws**: rate against rate constant (速率, 速率常数); activation energy against the energy
     of reaction; Δ_rU° against Δ_rH° (the point of Derivation 10.1: "the energy of reaction" is 反应的能量变化, never
     反应热 or 反应焓, which name Δ_rH); extent of reaction against progress of the reaction (反应进度, 反应进程); a single
     step against several steps; order against molecularity; equilibrium against steady state (平衡, 稳态); the
     thermodynamic K (标准平衡常数) against K_c (浓度平衡常数). The term base's "Context form" column lists the pairs it
     knows. These pairs are binding (term base traps 1, 18–20):
     - **活化能** is the Arrhenius quantity the section defines through the temperature dependence of k (E_a =
       RT² d ln k/dT); it may depend on temperature and may be negative. Never replace it with 阈能 (threshold
       energy, collision theory) or with 能垒高度 / 势垒高度 (the height of a barrier, which cannot be negative).
       Where the English relates the two with a qualifier ("roughly the height of that top", "a single energy, the
       height of a barrier", "cannot be the height of a barrier"), the Chinese keeps the qualifier and the one-step
       scope (约, 大致, 单一基元反应).
     - **the slow step** is 慢步骤; **速控步** (rate-determining step) only where the English names a rate-determining
       or rate-controlling step. 10.4 says only "slow".
     - **反应进度** (extent of reaction ξ, a quantity) against **反应进程** (the progress axis of an energy profile)
       against 反应历程 (not used; trap 1).
     - **measured** 测量值 / 测得, **fitted** 拟合得到的 / 拟合值, **evaluated** 经评估的, **recommended** 推荐的: four
       provenances, never interchanged; "recommended only between a and b" is 仅在 a～b 之间推荐使用, and an
       evaluated expression is not called 推荐表达式.
  6. **Number and definiteness the English marks and Chinese does not**: where singular or plural carries the
     argument ("a single step", "two paths side by side", "several steps", "each point", "every reaction"), the
     Chinese makes it explicit (单一基元反应, 两条反应路径, 多个步骤, 每个点, 每个反应); where "was" reports one measurement
     and "is" a general law, the Chinese keeps that difference (测得, 曾测得 against 是).
- **R45. Symbols and words agree.** An axis label, a subscript and the running text name the same thing (Spanish
  R43b).
- **R46. Quantitative phrasings.** The commonest Chinese errors are 倍 sentences: in careful Chinese, 增加了 n 倍
  means "increased by n times", that is, to n + 1 times, and 减少 n 倍 is held to be illogical (Chinese editorial
  usage; memory, not verified, but well known **[native]**). Use the middle column.

  | English | Use | Avoid (why) |
  | --- | --- | --- |
  | A is n times B; the rate constant at T₂ is n times that at T₁ | A 是 B 的 n 倍: T₂ 时的速率常数是 T₁ 时的 n 倍 | A 比 B 大 n 倍, A 比 B 多 n 倍 (read as n + 1 times) |
  | k rises by a factor of n; speeds up n-fold; n times faster | k 增大到原来的 n 倍; 加快到原来的 n 倍; 是原来的 n 倍 | 增加了 n 倍, 加快了 n 倍, 快 n 倍 (by, not to) |
  | doubles; a doubling | 翻一番; 增大到原来的两倍; 加倍 | 增加两倍, 增加了两倍 (= triples) |
  | a factor of n below; n times more slowly (n > 1) | make the larger quantity the subject: 室温下的值是该温度下的 n 倍; 近地面甲烷的去除速率是该处的 n 倍 | 低 n 倍, 小 n 倍, 慢 n 倍, 减少 n 倍; never a typed "1/" before a `\val` (R1) |
  | n times too fast | 是实际速率的 n 倍; 比实际快, 达到实际的 n 倍 | 快了 n 倍 |
  | falls by the factor f (f < 1); multiplies k by f | 减小, 即乘以因子 f; 使 k 乘以 f | 减小 f 倍 |
  | by what factor does k change | k 变为原来的多少倍 | k 变化了多少倍 (by or to?) |
  | find the factor by which A exceeds B (a ratio) | 求 A 是 B 的多少倍 | A 比 B 多多少倍, A 超过 B 多少倍 (reads as the excess) |
  | rises by x% (an amount) | 升高 x%; 升高了 x% | 升高到 x% (= to x%) |
  | rises to x; reaches x | 升高到 x; 升至 x; 达到 x | 升高 x (= by x) |
  | increase / decrease by d (an amount) | 增加 d; 减小 d; 下降 d | 增加到 d |
  | is only x% of A | 只有 A 的 x% | |
  | lies x% above the fit | 比拟合值高 x% | 高于拟合值 x 倍 |
  | (on a ln k plot) the points scatter about the line by about x% in k | 换算为 k 值时，各测量值相对拟合值的偏差约为 x% (running text: k 值的相对偏差约为 x%) | 各点偏离直线约为 k 的 x% (reads as a distance on the ln k axis) |
  | differ by less than U | 相差小于 U; 相差不到 U | |
  | the ratio of a to b | a 与 b 之比 (a/b) | b 与 a 之比 (reversed); 比率 beside 之比 in one section |
  | proportional to; inversely proportional; roughly as 1/T² | 与……成正比; 与……成反比; 大致与 1/T² 成正比 | |
  | numerator, denominator | 分子, 分母; in a sentence about molecules: 分式的分子, or rephrase | 分子 alone where molecules are in play (分子 = molecule) |
  | half; twice | 一半; 两倍 | 二倍 in prose |
  | about x; roughly | 约 x; 大约 x | 约 x 左右 (redundant) |
  | at most; at least | 至多 (最多); 至少 | |
  | only if; unless | 只有……才……; 除非……否则…… | 只要……就…… for "only if" (reverses the condition) |
  | (alt text, long description) runs from y₁ at T₁ to y₂ at T₂ | 由 T₁ 开尔文时的 y₁ 延伸到 T₂ 开尔文时的 y₂ (the temperature before its value, bound by 时的; direction-neutral) | y₁ 到 T₁ … (two numbers side by side, spoken as a range); 升到 or 降到 unless the English says rises or falls |
  | (alt text) reaches y at T | 在 T 开尔文时达到 y | |
  | (alt text) a range of one quantity from a to b | 从 a 到 b 开尔文; 在 a 到 b 开尔文之间 | a range whose two ends are different quantities |

- **R47. Precise terms over general words** (Spanish R43g): 能量足够高的碰撞 (collisions above the needed energy) for
  "the more energetic collisions", not 高能碰撞 alone; 局部活化能 where the English says local activation energy; 斜率,
  截距, 外推 where the English uses the terms; the quantity that depends is named: k 对温度的依赖关系.
- **R48. Errors in the English source** are reported, never fixed only in Chinese. A translator or checker who
  suspects an error (a wrong sign, a mislabeled figure, a claim that contradicts a number) writes a flag "source
  error?" with the English file and line; OS's team decides; if the English changes, every edition changes from the
  same fix (R0). Until then the Chinese translates what the English says. Where the English is only ambiguous, the
  Chinese states the meaning the section supports, in plain words, and the flag "source wording?" goes to the English
  candidate list; a reading that would change what the English says is not taken.

## 6. Names, subscripts, chemical names

- **R49. Scientists' names** (**[OS]** Part A item 3; **[native]**). Counts: Arrhenius is written in Latin 72 times in
  11 institutions and in Chinese 72 times in 4 spellings (阿伦尼乌斯 36 in 6 institutions, 阿仑尼乌斯 29 in 7, 阿累尼乌斯 7
  in 3; RT §2 item 1); PKU writes "Maxwell（麦克斯韦）关系式"; CNTERM, GB and the school book transliterate; the English
  book has about 80 eponyms with about 2,700 occurrences (Gibbs 358, Boltzmann 122, Arrhenius 39; decider's count over
  `book/src`). Most were not researched to a decision in this pilot; some that look obscure have published mainland
  forms (库普曼斯定理 in a 2021 university journal; 戴维孙, "formerly 戴维逊", in a Tsinghua University Press physics
  text), so a name not found is "not researched", never "no Chinese form". Three questions are kept apart: an
  established eponymous term, a person's name, and the choice of one spelling among variants. Rule:
  1. **A name inside a CNTERM or GB term** (a law, equation, constant, distribution, unit of the book's term base) is
     written in the term base's Chinese form: 阿伦尼乌斯公式, 玻尔兹曼常数, 麦克斯韦-玻尔兹曼分布, 范特霍夫方程. At its first
     occurrence in each chapter the Latin name follows once in full-width parentheses, 阿伦尼乌斯（Arrhenius）, unless R14
     already gives the English term.
  2. **A person named as a person** (history, A look back) with a documented mainland form (CNTERM, a national
     standard, or a mainland university text or publisher): the same pattern. Where none has been documented yet:
     **Latin script only**, provisionally, as Chinese university slides and articles write it; never a coined
     transliteration. Chapters beyond the pilot research their names before translation.
  3. Several transliterated names joined: half-width hyphen, 麦克斯韦-玻尔兹曼 (CNTERM form); Latin compounds keep the
     English en dash: Krischer–Eiswirth–Ertl. Names of people are not tagged `\en{}` (they are not English).
  4. The authors keep their own Latin names (Oliver Steinbock, Claude Opus 5.5) on the cover, title page and authors
     page **[native]**.
- **R50. Subscripts** (provisional **[native]**): IUPAC and book subscripts stay as in English, upright Latin
  (E_a, K_c, K_w, Δ_r, Δ_f, Δ_vap, Δν_g, c°, p°, T_1, T_2); Chinese sources use no Chinese characters in subscripts
  (RN §7). The forward and reverse subscripts f and r of E_a,f, E_a,r, k_f, k_r stay, explained once at their first
  use in the section: 下标 f 和 r 分别表示正反应和逆反应（取自英文 \en{forward} 和 \en{reverse}）. The English accepts the
  same r in Δ_r and k_r, so the Chinese does too. No `\Eadir`-type macros.
- **R51. Chemical names** in the CNTERM and current teaching form (term base): 甲烷, 羟自由基, 一氧化氮, 二氧化氮,
  四氧化二氮, 五氧化二氮, 三氧化氮 (NO₃), 臭氧, 甲基自由基. Formulas as in English (upright), phase labels (g), (l), (s), (aq)
  unchanged. Element names as CNTERM (铯, not the Taiwan form 銫).
- **R52. Math**: sin, cos, ln, exp, log as in English (Chinese mathematics writes them in roman type; RN §7, memory);
  whether readers expect lg for log₁₀ is **[native]** (no log₁₀ in the pilot). Chinese words never appear inside math
  except through `\text{}`, and the book needs none.

## 7. Titles are written fresh, with back-translations

- **R53. Titles** of chapters, sections, subsections and boxes are short noun phrases in the way Chinese lecture notes
  title their topics, rewritten from what the section does, not word for word. Standard names of the field may be
  titles (CLAUDE.md rule 4). Every title goes to OS with a literal back-translation and its change of emphasis (table
  below); the native reader reads them once. Titles were not checked against the contents pages of Chinese commercial
  textbooks (none could be opened; R6).

| What it is | English | Chinese | Literal back-translation | Change of emphasis |
| --- | --- | --- | --- | --- |
| Book title | Physical Chemistry | 物理化学 | Physical chemistry | none (CNTERM, every source; RN §10) |
| Subtitle | A living, adaptable textbook | 持续更新、可改编的教科书 | A continuously updated, adaptable textbook | "living" made explicit as "continuously updated", which is what the preface means by it; a literal 鲜活的 ("fresh, lively") does not describe a book |
| Part I | Thermodynamics | 热力学 | Thermodynamics | none |
| Part II | Kinetics | 化学动力学 | Chemical kinetics | adds "chemical"; bare 动力学 is also mechanics' "dynamics" |
| Part III | Quantum mechanics | 量子力学 | Quantum mechanics | none (Chinese courses name this semester 量子化学 or 结构化学, which would change the scope; memory) |
| Part IV | Spectroscopy | 光谱学 | Spectroscopy | none (波谱学 leans to NMR; RT §8) |
| Part V | Statistical mechanics | 统计力学 | Statistical mechanics | none; 统计热力学, the usual course name, would narrow the part to thermodynamics, but Chapter 27 is about rates (as in Spanish) |
| Chapter 0 | Foundations | 基础 | Foundations | none |
| Chapter 10 | Reaction rates and the steps behind them | 反应速率与基元反应 | Reaction rates and elementary reactions | names the steps by the standard term (基元反应, RT §3); "behind them" (the steps explain the rates) is left to the opener |
| Section 10.4 | Activation energy and the Arrhenius plot | 活化能与阿伦尼乌斯图 | Activation energy and the Arrhenius diagram | none (图 = plot, diagram, figure) |
| Subsection | Rate constants that climb with temperature | 随温度升高的速率常数 | Rate constants that rise with temperature | "climb" becomes "rise" |
| Subsection | A straight line in the inverse temperature | 与温度倒数的线性关系 | The linear relation with the inverse temperature | "straight line" becomes "linear relation" |
| Subsection | What a small warming does to a rate constant | 小幅升温对速率常数的影响 | The effect of a small warming on a rate constant | none |
| Subsection | One barrier seen from both sides | 从两侧看同一个能垒 | The same barrier seen from both sides | none |
| Subsection | Plots that bend | 弯曲的阿伦尼乌斯图 | Arrhenius plots that bend | names the plot (the English heading relies on the section title) |
| Example 10.x | The activation energy from two temperatures | 由两个温度求活化能 | Finding the activation energy from two temperatures | adds "finding" (Chinese example titles name the task) |
| Derivation 10.x | The two activation energies and the energy of reaction | 正、逆反应活化能与反应的能量变化 | Forward and reverse activation energies and the energy change of the reaction | "two" made explicit as forward and reverse |
| In practice | Methane in cold air | 冷空气中的甲烷 | Methane in cold air | none |
| Front matter | Preface; Goals; Who the book is for; How this book was made; A living textbook | 前言; 目标; 本书的读者; 本书是如何写成的; 持续更新的教科书 | Preface; Goals; Readers of this book; How this book was written; A continuously updated textbook | "made" becomes "written" |
| Front matter | Changing this book; What the book is made of; The rule files; Working with a language model; Making and sharing your version | 修改本书; 本书的组成; 规则文件; 与语言模型合作; 制作并分享你的版本 | Changing this book; What this book consists of; Rule files; Cooperating with a language model; Make and share your version | the last heading keeps the English "your" (你的), the one place the English addresses the reader in a heading |
| Front matter | About the authors; Physical constants; Constants; Combinations at T = 298.15 K; Conversions | 关于作者; 物理常量; 常量; T = 298.15 K 时的组合量; 换算 | About the authors; Physical constants; Constants; Combined quantities at T = 298.15 K; Conversions | none (常量 for the generic "physical constant", each named constant in its GB form: term base trap 2) |
| Back matter | Image credits; Index; Answers; Solutions | 图片来源; 索引; 答案; 解答 | Image sources; Index; Answers; Solutions | "credits" becomes "sources" |

## 8. Front matter of the pilot

- **R54. What a translation adds** (the Spanish model: one line on the small-print page, a short preface section,
  nothing else):
  1. Small-print page, after the suggested citation: 本书为英文版第 \opchemversion{} 版的简体中文译本。 (This book is the
     simplified-Chinese translation of version 2.1.1 of the English edition.) The version comes from the macro.
  2. The **PILOT sentence**, on the small-print page under the text (real text, not part of the watermark) and on the
     HTML start page as a paragraph (the decorative "PILOT" mark stays the Latin word, OS's choice, `aria-hidden`):

     > 这是一份试译稿：只翻译了书前部分和正文中的一节，由 Claude 智能体完成，尚未经母语为中文的读者审读。

     Back-translation: "This is a trial-translation draft: only the front matter and one section of the main text have
     been translated, done by Claude agents; it has not yet been read by a reader whose native language is Chinese."
     It contains no number (R1), so it needs no `\val`; 试译 is the ordinary word for a trial translation, 书前部分 the
     plain word for the pages before the text (the publishing term 前辅文 is jargon), 智能体 the CNTERM word for an AI
     agent (RT §8).
  3. Preface, a short section at the end, 关于中文译本 ("About the Chinese translation"), saying only what this pilot did:
     translated from English 2.1.1 by Claude Opus 5.5 agents under these rules; terms from GB 3100 and GB/T 3101–3102, CNTERM and
     counted university course materials; not yet read by a native speaker. No claim the pilot has not earned.

## 9. Box and feature names

Chosen by what each feature does (`spec/formatting.md` §3–5a), not by avoiding a literal rendering. Evidence is weak
for most (RN §11: plain Chinese words, few attested as labels); all are approved by the decider and provisional for
the native reader **[native]**. `strings_glossary_zh.md` §1 holds the exact strings of the build.

| What it does | English | Chinese | Literal back-translation | Change of emphasis, evidence |
| --- | --- | --- | --- | --- |
| Opener: why the chapter is worth learning | Why it matters | 为何重要 | Why (it is) important | none; written register of 为什么重要 |
| Opener: list of prerequisite sections | Before you start | 预备知识 | Preparatory knowledge | names the list's content, not the moment (like Spanish "Conocimientos previos"); 预备知识 is the usual word (search summary) |
| Opener: the chapter's sections | Sections | 本章各节 | The sections of this chapter | none |
| One sentence under each section heading | Key idea | 要点 | Main point | none |
| End of chapter, one bullet per section | Chapter summary | 本章小结 | Brief summary of this chapter | none; 小结 used by D2L (opened) |
| Box: full derivation | Derivation | 推导 | Derivation | none ("推导 10.1：…") |
| Box: problem solved step by step | Worked example | 例题 | Example problem | none; 例题 in PEP (7), USTC (23) |
| Step: how to attack it | Method | 思路 | Line of thought | stresses the reasoning; PKU "解题思路" |
| Step: the working and the result | Answer | 解 | Solution (the working) | the Chinese worked-example word (PEP 【解】, PKU, ZUST, Nankai "解：") |
| Step: a similar problem for the student | Your turn | 练一练 | Practice a little | stresses practice rather than "you"; avoids 你 (R11) and 试一试, which collides with Try it (memory: a school-book label) |
| The bracketed answer in Your turn | Answer: | 答案： | Answer: | none; full-width brackets ［答案：…］ |
| Box: 2–5 lines plugging numbers into one equation | Quick example | 小算例 | Small numerical example | 算例 (numerical example) says what the box does; avoids a 简例/简要说明 form that might be a Chinese rendering of Atkins's "Brief illustration" (not checked) |
| Box: a wrong idea, then why it is wrong | Common misconception | 常见误区 | Common misconception (lit. common mistaken zone) | none; 误区 in chemistry-education writing (search summaries) |
| Box: a real application with a number | In practice | 实际应用 | Practical application | "in practice" becomes "application"; title "实际应用：…" |
| Box: history | A look back | 历史回顾 | Historical review | names history explicitly; avoids PEP's 科学史话 |
| Run-in label in the flow | MATH (Math note) | 数学 (数学注释) | Mathematics (Mathematics note) | none |
| End of chapter | Practice and challenges | 练习与挑战 | Practice and challenges | none; avoids PEP's 练习与应用; items 练习题, 挑战题 |
| Item labels | P10.4, C10.2 | P10.4, C10.2 | (unchanged) | Latin letters kept: they match every cross-reference and the English edition; no new symbol set |
| Label on conceptual items | (Concept) | （概念题） | (Concept question) | adds "question"; not 思考题 or 讨论题 (avoids "Discussion questions") |
| Label on math items | (Math skill) | （数学技能） | (Mathematical skill) | none |
| HTML: interactive figure | Try it | 动手试试 | Try it hands-on | none |
| HTML: under each item | Show answer / Show solution | 显示答案 / 显示解答 | Show answer / Show solution | none |
| Back matter | Answers / Solutions | 答案 / 解答 | Answers / Solutions | none |
| Under each figure (HTML) | Long description (and data) | 详细描述（和数据） | Detailed description (and data) | the WCAG term 长描述 is technical; the plain word as Spanish chose |
| Front and back matter | Contents / Index | 目录 / 索引 | Contents / Index | none (babel ini, universal) |
| Captions, references | Figure, Table, Equation, Section, Chapter, Part | 图, 表, 式, 节, 第 n 章, 第 n 部分 | Figure, Table, Formula, Section, Chapter n, Part n | 式 is "formula" (the Chinese word for a numbered equation) |

## 10. Typography

- **R55. No Chinese italic.** Han characters are never slanted, in print or HTML (no source does it; RN §6c). What the
  English sets in italic:
  - the wrong idea in the Common misconception box: **Noto Sans SC (Hei)**, upright, the face Chinese textbooks use
    for marked text (PEP sets defined terms in Hei; clreq: Hei "typically indicate[s] emphasis"); the box's label and
    rule carry the rest. Implemented: `\textit` and `\emph` on Chinese print in Noto Sans SC (pipeline). A Kai face
    would be closer to Chinese textbook practice for quoted views, but needs one more font download (**[OS]** Part A
    item 4; recommendation: not for the pilot);
  - `\emph` for emphasis (rare): the same Hei face; Latin words inside stay italic Latin;
  - **output contract** (print and HTML alike): every Han character upright, never slanted or synthesized oblique;
    marked Han in Hei; Latin prose inside a marked span stays italic; math keeps its own styles; text in `\en{}` keeps
    the English style. In HTML this covers every place LaTeXML writes italic, not only `em` and `i`: at least
    `.ltx_font_italic`, `.ltx_emph` and the key-idea container (`.keyidea`, whose base CSS is italic). A blanket
    `:lang(zh) em { font-style: normal }` is not enough, because nested Latin inherits it; Han runs need upright
    style (or `font-synthesis: none` with a sans CJK face) while `[lang|="en"]` spans and Latin-only runs keep
    `font-style: italic`. The current `postprocess_zh.py` changes only the family; the CSS change is a pipeline item,
    checked by the build checker on a mixed Han/Latin emphasized sentence, a misconception sentence, a key idea, and
    math inside each, in PDF and HTML.
- **R56. Faces** (OS approved the download, BRIEF): body Noto Serif SC (Song style) as fallback of TeX Gyre Termes;
  headings, box labels and figure text Noto Sans SC (Hei) as fallback of TeX Gyre Heros; Latin, digits and math in
  the English book's fonts. `\term` in bold garnet: Noto Serif SC Bold. No underlining for emphasis (GB/T 15834 §4.12).
  The pairing is CY/T 154 §11.1's (Song with a serif Latin face, Hei with a sans Latin face); Latin and Chinese sizes
  must look matched (§11.2), which R57a checks.
- **R57. Paragraphs**: first-line indent of two Han characters (2 em), the Chinese book convention (memory, certain
  for print books **[native]**), keeping the English vertical paragraph spacing; HTML the same with `text-indent: 2em`
  in Chinese paragraphs only. The first paragraph after a heading is indented too (Chinese practice; memory).
- **R57a. Typography at reading size** (build-checker item; no setting is changed by this rule). The English layout
  (body size, 10/12 leading, caption size) was made for Latin text; the build checker judges it for Chinese on the
  printed pilot at 100% and in HTML at 320 and 1000 px: body and caption legibility of Han at the set size, leading
  (Han lines often need more than Latin), the visual match of Noto Serif SC with Termes and of Noto Sans SC with
  Heros in mixed lines, punctuation at line ends (R33), references and quantities not split (R33), labels that
  overlap in figures, and the PILOT mark's contrast. Pages to look at: cover and title page, constants page, a dense
  page with inline math, a long English gloss, a figure with its caption, a box split across pages, practice and
  solutions. Findings go to OS as proposals with a picture; CY/T 154's size pairs (小五号 with 9 pt, 五号 with 10.5 pt)
  are a reference, not a minimum.

## 11. Figures, alt texts, long descriptions, HTML

- **R58. Figures** come from the English compute scripts; the Chinese layer replaces only words
  (`translations/zh/strings/`). No number, curve or axis range changes. Fixed words in `strings_glossary_zh.md`.
  - **a. Axis titles**: quantity name, a space, symbol/unit, no comma: 温度 $T$/K; 速率常数 ln[$k$/(cm³ molecule⁻¹ s⁻¹)]
    (the English "Temperature, $T$/K"; a full-width comma inside a figure label is heavy) **[native]**.
  - **b. Alt texts**: one or two Chinese sentences saying what the figure shows; **at most 150 characters**, the
    Spanish limit and the gate's check, counted as code points; aim at 50–90 characters, because one Han character
    carries more than one Latin letter. Shorten the wording, not the content. Formulas are spoken as names
    (羟自由基与甲烷的反应, not "OH + CH4") where a screen reader would spell letters.
  - **c. Long descriptions**: full Chinese sentences, every placeholder `#n` exactly once, no typed digit. Units in
    words as spoken: 开尔文 (never the bare 开, which reads as "open"), 立方厘米每分子每秒, 千焦每摩尔; percent as %.
    Values at temperatures by R46's last rows (由 #12 开尔文时的 #11 ……). Line styles: 实线, 虚线, 点线; markers: 空心圆,
    空心方块; 误差棒; 阴影带; 双向箭头.
  - **d. CSV display heads** are translated (they become HTML table heads); values keep the point; full-width
    punctuation in the Chinese words of a head (it is not a CSV delimiter).
  - **e. Language**: PDF `/Lang (zh-Hans)` and HTML `lang="zh-Hans"` (RN §9: the script subtag is the standards-correct
    tag and babel's own; `zh-CN` is the common web form). Tag validity is settled; speech is not. Chinese math speech
    is untested, and a fallback is not harmless: NVDA 2026.1's MathCAT offers Chinese only as Traditional Chinese
    (zh-TW), and its Automatic setting falls back to English when the voice's language has no speech rules (NVDA
    2026.1 User Guide, Math settings, opened 2026-11-26), so a zh-Hans formula may be read in English or with
    Taiwan wording. No claim of usable Chinese math speech until the native reader's test (questions Part B) is
    recorded: NVDA and MathCAT versions, Windows version, browser and PDF reader, Mandarin voice, language settings,
    and what was spoken for a fraction, a negative exponent, a chemical formula and a compound unit
    (cm³ molecule⁻¹ s⁻¹); VoiceOver separately.
  - **f. English spans** (WCAG 3.1.2): every English term named once (R14), English title, English acronym expansion
    and English quotation is in `\en{…}` (`/Lang en-US` in the PDF structure, `lang="en"` in HTML; pipeline tested).
    Not tagged: names of people, product names (Claude, ChatGPT, Zenodo), units, symbols, formulas, URLs, file names.
  - **g. Index**: Chinese headwords sorted by Hanyu Pinyin without tones, written by the translator as the sort key
    (`\term[huohuaneng]{活化能}`); letter groups A–Z, then 符号 and 数字; "见" references from the English term named
    once (R14) and from synonyms named once (R13) to the headword.

## 12. Limits of this draft

- No native speaker has read anything (BRIEF). About half of the term rows rest on counts in slides and teaching
  plans, not on full university textbooks, none of which could be opened (RT §1, RN head).
- Box names and titles are plain Chinese words chosen by function; none was checked against the Chinese editions of
  commercial textbooks.
- The fluency rules (R38, R39) and the 倍 rule (R46) rest partly on memory of Chinese editorial usage; the pilot
  check and the native reader test them.
- Screen-reader behavior with `zh-Hans` and Chinese MathML speech is untested (RN §9, R58e); this machine has no
  Mandarin voice, so the test is the native reader's.
- GB/T 3102.9-2026 (the new physical-chemistry part) was not compared; the SAMR registry could not be opened from
  this machine (expired TLS certificate), so standard status rests on the reviewer's registry entries and news
  reports (§0a).
- R55's HTML contract and R57a's typography check are not yet implemented or run.

## Decisions taken here (decider, provisional)

| Rule | Decision | Waits on |
| --- | --- | --- |
| R8–R11 | simplified Chinese, 书面语, 我们 in text, bare imperatives in exercises | – |
| R15, R16 | decimal point; thin-space groups from five digits; decimals ungrouped | native (PEP groups from four) |
| R18 | unit products with the half-high dot (OS decided item 2, 2026-11-26) | native |
| R22 | ranges with ～, unit once at the end | native |
| R34 | 图 10.4, 式 (10.4), 10.4 节, 第 10 章, 例题 10.2 | native |
| R49 | names: CNTERM form with Latin once per chapter inside terms; Latin only without an established form | OS item 3, native |
| R50 | f, r and all subscripts stay Latin, explained once | native |
| R53, §9 | titles and feature names as in the tables | OS item 1 (approval by back-translation), native |
| R54 | PILOT sentence and the translation line | OS item 1 |
| R55 | misconception wording in Noto Sans SC, no new font | OS item 4 |
| R57 | 2-em paragraph indent | native |
