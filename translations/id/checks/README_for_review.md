# Indonesian pilot: rule package for review (version 0.1, 2026-11-26T10:23 ET)

Rules for a machine translation of an open (CC BY) undergraduate physical chemistry textbook into Indonesian, pilot
scope: the front matter, the Chapter 10 opener and Section 10.4 (activation energy and the Arrhenius plot). Written by
Claude agents (Opus 5.5) from web research; **no native Indonesian reader has seen any of it yet.** Nothing is translated
yet: the translators start after this review. Same structure as the Chinese package for the same pilot (rule numbers
match topic by topic).

| File | What it is |
| --- | --- |
| `style_id.md` | The rule file, version 0.1: 59 numbered rules (variety and register, numbers and units with the decimal comma, punctuation, typography, names, references, box names, fidelity, source errors, alt text, the PILOT sentence); rules a native speaker could overturn are marked [native] |
| `termbase_id_pilot.md` | Term base: 313 rows plus 23 traps; columns preferred / true synonym named once / context form (not a synonym) / avoid; status "approved; verified" (106), "approved; not verified" (102), provisional (105) |
| `strings_glossary_id.md` | Interface words and the words generated into figures and the HTML |
| `questions_id.md` | Part A: decisions for the editor-in-chief (eight norm-versus-classroom pairs, the decimal comma, one watermark look); Part B: questions for the native reader; Part C: English wording issues |
| `research_norms.md` | The norms research (EYD V, PUPI, KBBI, units, babel and tagging tests), with evidence |
| `research_terms.md` | The term research: 253 rows with evidence (35 free documents from about 20 universities, Badan Bahasa's PASTI, KBBI until its daily limit, id.wikipedia) |
| `verify_result.md` | Blind check of 40 random locked rows by an agent that did not see the evidence: 0 wrong, 1 acceptable variant of 40 (95 % interval 0–8.8 %); an easy sample (no quantum or spectroscopy terms) |
