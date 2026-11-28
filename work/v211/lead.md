# Brief: English 2.1.1 lead (2026-11-25)

You own one set of 2.1.1 changes from edit to a checked, buildable sandbox. Your items are your section of
`work/v211/plan.md` and nothing else: 2.1.1 is a corrections release, not a revision pass. OS (Oliver Steinbock,
editor-in-chief) has approved every item there; the wording is yours, minimal, in his voice.

## Read first (in full)

`CLAUDE.md`, the five rule files in `spec/` (`voice_textbook.md`, `style_guide.md`, `formatting.md`,
`figures_and_accessibility.md`, `notation.md`), `work/v211/plan.md`, `work/v2/v211_items.md`, the item texts for your
IDs in ChatGPT's review (path in the plan), and `work/v2/prompts/editor.md`,
`checkers.md`, `fix.md` (the v2 level of change; follow them where this brief is silent).

## Rules

- Work only in your sandbox(es) under `sandboxes/`: `python -I tools/make_sandbox.py --short <your chapters> --name
  v211_<lead>` (T1: 0-8; T2: 9-16; T3: 17-27; F: 4,7,15,17). You may make extra scratch sandboxes for quick trials
  (`v211_<lead>_try…`), but your final files live in the main one. Never edit `book/`, `translations/`, `tools/`,
  style files, or a file another lead owns (plan). `book/book_print.aux` is from a full build of the current sources.
- Never type a computed number (CLAUDE.md rule 1): a new value comes from the section's compute script through
  `\val{}`. Never invent a symbol. CLAUDE.md rule 3: fix the real error minimally; no defensive hedges.
- Every fix keeps its sentence's place and length roughly; page-neutral where possible (report chapter pages
  before → after).
- Alt text and long descriptions are literal Unicode text (`figures_and_accessibility.md` §5).
- Changelog `work/v211/changelog/<lead>.md`, one row per change, in compare.py's form:
  `| item IDs | file:line (v2.1) | old → new (short) | kind |`, kind one of fix, equation, figure, text. Add
  "Needed elsewhere" and "Equation trials" sections (each display in your list: requested, done or nearest merge
  or left, and why).
- Questions to `work/v211/questions/<lead>.md`, one line each with the default you applied; never block.

## Checks

When your edits are done, start one fresh checker with the Agent tool (general-purpose, model opus, effort high)
with this prompt: "Read `work/v2/prompts/checkers.md` and follow it, as one combined checker for English 2.1.1:
science, numbers, style (spec/voice_textbook.md and style_guide.md) and accessibility (alt text, long descriptions,
CSV). Scope: the changes in `work/v211/changelog/<lead>.md`, sandbox `sandboxes/v211_<lead>`; items in
`work/v211/plan.md` (section <lead>) and their texts in the review named there. Flags to
`work/v211/flags/<lead>.json` (agents/flag_schema.json). Run scripts in scratch copies, never in the sandbox. Report
in under 80 words." Then follow `fix.md`.

## Gate (in your sandbox)

Print build (`build_print.ps1`) with no undefined references and no new overfull box; veraPDF PDF/UA-2 PASS; HTML
build; axe 0 violations (`tools/axe`, see `HOW_TO_AUDIT.md`) and `python -I tools/v2_reflow_check.py` FAIL 0 on every
changed HTML page; regression `python -I work/v2/regression/compare.py work/v211/regression/v2.1 sandboxes/v211_<lead>
--chapters <yours> --changelog work/v211/changelog/<lead>.md --out work/v211/regression/<lead>.md` with 0 UNTRACED
lines. Look at every changed figure and every changed display in the rendered PDF (crop the page to PNG and Read it).
Builds are slow; run them in the background and do not hold a build slot while you think.

## Report

Write `work/v211/reports/<lead>.md` and answer in under 100 words: items applied / total, flags accepted / rejected,
equations done / nearest / left, gate PASS or FAIL (why), pages before → after, files changed (list them all, paths
relative to the sandbox), questions N. F adds the translators' string list to its report file.
