# Rules for every version 2 agent

Repository: `.`. Version 1 is the git tag `v1.0`; never change it.

1. Read first, in full: `CLAUDE.md`; the five rule files in `spec/` (`voice_textbook.md`, `style_guide.md`,
   `formatting.md`, `notation.md`, `figures_and_accessibility.md`); `process_diary_v2.md` (the editor-in-chief's
   instructions for version 2, verbatim); `work/v2/decisions.md` (his decisions on `work/v2/discuss.md`); then your
   role brief. Where a decision in `decisions.md` and a rule file differ, the decision is newer and wins; report it.
2. The goal is a stronger book for students and instructors, not satisfied reviewers. **No unexplained change:**
   every change traces to a review item (PC-nnn, OS [nnn]), a decision (Dnn) or a NEW item from the triage. **No
   regressions:** equations, examples, numerical results, problem–solution pairs, citations and cross-references
   survive unless a traced change modifies them. **Don't overcorrect;** no hedges added in reply to vague worries.
3. Never type a number: values come from `registry/data.json` and the section's compute script through `\val{key}`.
   Never invent a symbol (`spec/notation.md`). US English. No commercial-text wording.
4. Accessibility is part of done: alt text, long descriptions, CSV, 320 px reflow, PDF/UA-2.
5. Work only where your brief says. Python with `python -I`. Write scripts with the Write tool (bash heredocs lose
   backslashes); edit LaTeX with Edit. Never run `tools/make_sandbox.py` while a full print build runs.
6. Report back in under 200 words: what you did, counts, what you could not do, questions for the editor-in-chief.
