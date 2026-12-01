# Indonesian pilot, second pass: register rewrite (plan and record)

Started 2026-12-01 on OS's word, after the Chinese second pass (`translations/zh/checks/rerun2/report.md`) and a
native chemist's reading of the Chinese pilot 2 that found the main text acceptable. Source unchanged: English 2.1.1
(tag `v2.1.1`). The English book is not touched. Nothing is pushed without OS's word.

## Why

A native Indonesian chemist read pilot 1 (2026-11-26) and found it **stiff and uncommon**. OS has limited access to
Indonesian chemists. ChatGPT's review (`review_pilot_gpt.md`) rated the register "generally suits an undergraduate
chemistry text" and listed localized rewrites (headings, the preface's opening sentence, heavy embedded modifiers).

Likely causes, from the rule files:

1. **The rules were built on the norms, not on usage.** KBBI (the national dictionary) and EYD (the spelling
   standard) are cited about 270 times across `spec/` and `termwork/`. R8–R9 ask for formal standard Indonesian
   (*bahasa baku*), with *dapat* over *bisa*. Official coinages may have won over the words chemists use (for
   example *tetapan laju* against *konstanta laju*; to be counted, not assumed).
2. **No sample of Indonesian course prose served as a model.** The same gap as in Chinese, with the opposite
   effect: there the text came out too everyday, here too formal.
3. **Sentence mapping** (one sentence per English sentence) and literal headings, as in Chinese.

## Steps

The Chinese recipe, without the blind test: it showed no change in Chinese, and a native reader's look is the
measure.

| # | Step | Who | Output |
| --- | --- | --- | --- |
| 1 | Corpus: open Indonesian university kinetics texts (diktat, bahan ajar, modul), Indonesian Wikipedia apart | ID-C | `termwork/corpus_local/` (gitignored), `termwork/corpus_sources.md` |
| 2 | Register model; collocation table; term-use check of every 10.4 term in the term base against the corpus (KBBI form against usage) | ID-M | `checks/rerun2/register_model.md` (gitignored), `collocations.md`, `term_use.md` |
| 3 | Rule file 0.3: register rule from usage (formal, but as lecturers write); R38 at paragraph level; topic headings; terms by usage where KBBI and usage differ | ID-R | `spec/style_id.md` 0.3 |
| 4 | Rewrite: 10.4, opener, practice, solutions, preface, instructors, authors, figure strings; protected markup byte-identical | ID-W1, ID-W2 | `src/`, `strings/`, rewrite notes |
| 5 | Narrow fidelity check (meaning only), fixes | ID-K2 | `checks/rerun2/fidelity_check.md` |
| 6 | Build and gate (decimal comma, the pilot's form; the point build as well) | main session | `id_pilot.pdf`, gate logs |
| 7 | Report; commits in the working repo, the public snapshot and the paper repository (pilot 2 PDF) | main session | `checks/rerun2/report.md` |

## Measure

One reading by a native Indonesian chemist after the pass, if OS can arrange it. Until then the result is
unverified.
