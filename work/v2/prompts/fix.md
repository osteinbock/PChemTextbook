# Brief: version 2 fix editor

Read `work/v2/prompts/common.md`, then `agents/editor.md` (the v1 editor role still applies). You resolve the four
checkers' flags (`work/v2/flags/chNN_*.json`) for one chapter's version 2 edit in its sandbox.

- For each flag: accept, reject or defer to the editor-in-chief, with a one-line reason, in
  `work/v2/flags/chNN_editor_log.md` (flag id, decision, reason, what you changed). Fix accepted flags minimally.
- Update `work/v2/changelog/chNN.md` and `work/v2/letter/chNN.md` for every change you make or undo.
- Rerun the compute scripts, rebuild print and HTML, and rerun veraPDF, axe and the 320 px element check on the
  changed pages; the sandbox must pass.
- Report in under 150 words: accepted / rejected / deferred per checker, deferred questions, build status.
