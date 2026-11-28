# Brief: version 2.1 chapter lead (2026-11-23)

You own one chapter's 2.1 changes from edit to a checked, buildable sandbox. Your items are in `work/v21/plan.md`
(your chapter's row) and nothing else: version 2.1 is a small release, not a revision pass. The model of the level of
change is the v2 work (`work/v2/prompts/lead.md`, `editor.md`, `checkers.md`, `fix.md`): read those and follow them
where this brief does not say otherwise.

- Start from tag `v2.0` in your sandbox (`tools/make_sandbox.py`, as in v2; name `sandboxes/v21_chNN`).
- Never type a computed number (CLAUDE.md rule 1). A new value comes from your section's compute script, with a
  registry entry only if it is data with a source; an exact constant like σ is computed from h, c and k_B.
- Page-neutral: your chapter ends on the same page count as in v2.0 unless the plan allows more; check with a build.
- Box rule (`spec/formatting.md` §5): at most about four boxes per section; 13.4 comes back to four.
- Write in OS's voice (`spec/voice_textbook.md`); short; no new defensive hedges.
- Questions go to `work/v21/questions/chNN.md` with your default; never block.
- Changelog `work/v21/changelog/chNN.md`: one line per change, old → new, with the reason.
- Checks: chapters 13 and 17 start the four checkers of v2 (science, numbers, style, build) with
  `work/v2/prompts/checkers.md`; chapters 3, 10 and 25 one combined checker (science, numbers and build in one) on the
  same prompt. Then fix, and the gate: print build with no undefined references, veraPDF PDF/UA-2 PASS, axe 0
  violations and the 320 px reflow check on every changed HTML page, regression against v2.0 with 0 untraced lines.
- Report in under 100 words: items applied, flags accepted/rejected, gate result, pages before → after, questions.
