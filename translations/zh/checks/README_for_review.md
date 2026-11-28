# Chinese (simplified) pilot: rule package for review (version 0.1, 2026-11-26T10:03 ET)

Rules for a machine translation of an open (CC BY) undergraduate physical chemistry textbook into simplified Chinese,
pilot scope: the front matter, the Chapter 10 opener and Section 10.4 (activation energy and the Arrhenius plot).
Written by Claude agents (Opus 5.5) from web research; **no native Chinese reader has seen any of it yet.** Nothing is
translated yet: the translators start after this review. Same method as the Spanish edition, whose rule package an
earlier external review improved.

| File | What it is |
| --- | --- |
| `style_zh.md` | The rule file, version 0.1: 59 numbered rules (variety, register, numbers and units, punctuation, typography, names of scientists, references, box names, fidelity, source errors, alt text, the PILOT sentence); rules a native speaker could overturn are marked [native] |
| `termbase_zh_pilot.md` | Term base: 313 rows plus 17 traps; columns preferred / true synonym named once / context form (not a synonym) / avoid; status "approved; verified" (162), "approved; not verified" (86), provisional (65) |
| `strings_glossary_zh.md` | Interface words and the words generated into figures and the HTML |
| `questions_zh.md` | Part A: five decisions for the editor-in-chief; Part B: 20 questions for the native reader; Part C: one English wording |
| `research_norms.md` | The norms research (standards GB 3100–3102, GB/T 15834, GB/T 15835, CNTERM, typography, LaTeX tagging tests), with evidence |
| `research_terms.md` | The term research: 281 rows with evidence (31 free course files of 14 sources, GB scans, CNTERM lookups, zh.wikipedia titles) |
| `verify_result.md` | Blind check of 40 random locked rows by an agent that did not see the evidence: 0 wrong of 40 (95 % interval 0–8.8 %); an easy sample (no quantum or spectroscopy terms) |
