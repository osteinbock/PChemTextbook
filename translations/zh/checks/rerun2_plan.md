# Chinese pilot, second pass: register rewrite (plan)

Prepared 2026-12-01; to be run in one sitting of about 4 hours. Source unchanged: English 2.1.1 (tag `v2.1.1`, R0).
The English book is not touched. Nothing is pushed without OS's word.

## Why

The first pilot (2026-11-26; PDFs `OpenPChem_zh_pilot_*_2026-11-26.pdf`) was read by two Chinese chemistry faculty
members. Both found it understandable but said it reads like a translation and is not textbook language; one noted
everyday words where the context needs technical terms (molecules 相遇 "meet" instead of 碰撞 "collide"). ChatGPT rated
it "good, light editing needed" but listed the same kind of rewrites. A second opinion (Claude Fable 5.2, not native)
agreed with the faculty: the math prose is normal textbook Chinese; the narrative sentences and headings are not.

Causes found in this folder:

1. The English voice (vivid, everyday images: "most encounters … end with the two flying apart unchanged") was
   carried over faithfully (R4, R37), so the Chinese landed in the wrong register.
2. R39 lists grammatical calques only (被, 进行, 的 chains, 一个, 它), not register or fixed technical collocations.
3. R38 (one Chinese sentence per English sentence, a character ratio) and R53 (titles with literal back-translations)
   pushed toward sentence mapping.
4. No sample of Chinese textbook prose served as a model (R6 barred commercial textbooks; nothing replaced them), and
   no native reader or native checker was available. No native reader is available for this pass either.

## Decisions for this pass

- Model: Claude Opus 5.5 for every role, as in the rest of the book. Other models only as blind judges (step 6).
- No Chinese-developed model is used (OS's standing rule).
- Misconception box ("doubles for each 10 K"): **adapted** (OS, 2026-12-01). Chinese courses state the van 't Hoff
  rule as a rise to 2–4 times per 10 K; confirmed in the course texts on 2026-12-01: scnu_k3 l.77 (范霍夫近似规律,
  "温度每升高10 K，反应速率近似增加2~4倍"), scnu_ch4 l.1600, zust_gen3 l.553, xju11 l.259 (范霍夫近似规则), xtcloud
  l.73 (经验范特霍夫规则). The wrong idea is worded as Chinese students hold it (the rule applied to every reaction,
  2–4 times per 10 K, named 范特霍夫近似规则); the box's argument, equations and `\val` numbers stay. No new number
  (R1): the computed case stays the doubling, introduced as the lower end of the rule (以下限两倍为例); at most one
  sentence in words may add that the upper end, four times, needs twice that activation energy (ln 4 = 2 ln 2), and
  the fidelity checker checks that sentence. The new wording
  must keep R46 (增大到原来的 2～4 倍, not 增加 2～4 倍). Recorded in `rewrite_notes.md` as a localization, the one
  content change of this pass; reported to the English candidate list as no change for English.
- The first pilot's PDFs stay in the paper repository; the new ones are added as pilot 2.
- The diaries stay closed. This file and the step outputs below are the record of the pass.

## Steps

| # | Step | Who | Output | Time |
| --- | --- | --- | --- | --- |
| 1 | Register model: from `termwork/corpus_local/` (31 course texts, kept locally, not committed) pick 8–12 passages of continuous kinetics prose (teaching plans and lecture notes: xju11, zust10, zust11, nankai9, scnu_k1–k5, pku_pc; not slide fragments), each 150–400 characters. Plus a table of fixed collocations they use for what 10.4 says (有效碰撞, 越过能垒, 以 ln k 对 1/T 作图得一直线, 由斜率求得, 温度由…升至…时, 实验测得, 数据点, 始态/终态, …) with counts by institution. Passages are a register reference only: quoted in the working file, never copied into the book (R6). | ZH-M (fresh agent) | `checks/rerun2/register_model.md` (passages excerpted for internal use; not committed), `checks/rerun2/collocations.md` | 40 min |
| 2 | Rule file 0.3: new **R39a Register** (standard technical collocation over the English image; data and states named as the field names them; no 它 as sentence subject; evidence before claim where Chinese orders it so; English metaphors in math explanations, figure captions, alt texts
and box headings recast, since ChatGPT's review of Spanish 10.4 on 2026-12-01 found the Spanish calques clustered there); R38 relaxed to paragraph level (sentence boundaries free inside a paragraph; content and paragraph order fixed); R53 titles: topic headings in Chinese lecture-note form, back-translation kept for OS but no longer a constraint on form; §9 box names reviewed (练一练 → a university form); R6 clarified: sentence frames and collocations are not protected wording. Examples from the faculty feedback, ChatGPT's list and the second opinion go in as test cases. | ZH-R | `spec/style_zh.md` 0.3 | 25 min |
| 3 | Rewrite, paragraph by paragraph from the meaning, with the register model and collocation table open: `ch10_04.tex`, `ch10_opener.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`, `frontmatter_preface.tex`, `frontmatter_instructors.tex`, `frontmatter_authors.tex`, and the word strings of `strings/ch10_04.py` (titles, alt texts, long descriptions). `\val`, `\ref`, `\label`, `\term`, `\SI`, equations and structure stay byte-identical. Two agents in parallel: section files / front matter and strings. | ZH-W1, ZH-W2 (fresh) | rewritten `src/`, `strings/`; `checks/rerun2/rewrite_notes.md` | 60 min |
| 4 | Fidelity check, narrow: claims, conditions, signs, quantitative relations (R44, R46), numbers, references, the term traps. **No comments on wording or style.** Mechanical diff of macros as in the first check. | ZH-K2 (fresh, did not write) | `checks/rerun2/fidelity_check.md` | 30 min |
| 5 | Fixes from step 4 only; rebuild PDF and HTML; gate (PDF/UA-2, line check, axe, reflow, numbers, labels, English left) | ZH-W1, ZH-P | `zh_10_04.pdf`, `zh_fm.pdf`, gate log | 30 min |
| 6 | Blind translation-detection test, before and after (design below) | ZH-B (sets), four judge agents | `checks/rerun2/blind_test.md` | 40 min |
| 7 | Records and repos: short report `checks/rerun2/report.md`; commit in the working repo; copy `translations/zh/` changes into the public snapshot as one commit after `v2.1.1` (redaction check: no names of the faculty readers, no money, usage or schedule); new PDFs `OpenPChem_zh_pilot2_*` into the paper repo's `pilot_translations/` and its README row; rebuild the paper's Zenodo zip. Push only on OS's word. | main session | commits, zip | 25 min |

About 4 hours including the build.

## Blind translation-detection test (step 6)

- **Passages:** six paragraphs of 10.4 prose (no boxes, no derivations), each in the old and the new version; six
  paragraphs of Chinese course prose from the corpus, not used in step 1 and on kinetics where possible. LaTeX turned
  into plain text the same way for all (formulas as Unicode, macros filled with their values).
- **Two sets**, so no judge sees both versions of one paragraph: set A = old 1–3, new 4–6, six native; set B = new
  1–3, old 4–6, the same six native. Order shuffled per judge.
- **Judges:** fresh agents on Claude Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2, each given set A and, separately,
  set B. Question per passage: written originally in Chinese, or translated from English? Confidence 1–5, and the one
  phrase that decided it. Judges are not told that two versions exist.
- **Report:** share of old, new and native passages called "translated", per judge and pooled; the deciding phrases.
  Limits stated: four models from one vendor; content differs between book and course passages (the book's topic
  may give it away), so the before/after difference is the measure, not the absolute rate.
- **Optional, by OS:** the same two sets as plain files (`checks/rerun2/blind_set_A.txt`, `_B.txt`) for ChatGPT.

## What the paper can then say

The faculty verdict describes pilot 1. Pilot 2 is the process's answer, measured by the blind test, and not reread by
native speakers; the PILOT sentence in the pilot itself keeps saying so.
