# Brief: carry the English 2.1.1 changes into German or Spanish (2026-11-25)

The English 2.1.1 edits are merged into `book/` and committed. Your job is to carry every one of them, in your
chapters, into your language, as the German translator did for English 2.1 (`translations/de/checks/v21_changes.md`,
and the translations diary of 2026-11-24 from line 735: "rewritten as German where the German sentence was built
differently"). OS (Oliver Steinbock, editor-in-chief) approved every English change; you translate, you do not
re-decide.

## Read first (in full)

`CLAUDE.md`; your language's style file and translator role (`translations/de/spec/stil_de.md` +
`agents/translator_de.md`, or `translations/es/spec/estilo_es.md` + `agents/translator_es.md`), its `BUILD.md`, its
term base; `work/v211/translation_passes.md` (the caption rule of OS's 12:40 approval, which every new or changed
caption follows from the start; for German it is now `stil_de.md` §7).

## What changed

- The diff: `git diff e070eff5 HEAD -- book/src book/compute` (e070eff5 is the last commit before the 2.1.1 run;
  `book/src/frontmatter_version.tex` needs nothing: both editions read it). Reasons, item by item:
  `work/v211/changelog/T1.md`, `T2.md`, `T3.md`, `F.md`; item texts in `work/v211/plan.md`.
- New and changed figure strings: the "translators' string list" in `work/v211/reports/F.md`, `T3.md` (and `T1.md`,
  `T2.md` if they list any); find the matching keys in your `strings/chNN_SS.py`.
- Equation layouts: where the English display changed only its line breaks (eqchain, `\eqbreak`, aligned lines),
  copy the new English layout into your file; the math is shared. Check that your display still fits (German and
  Spanish words inside `\text{}` can be longer).
- Already done in your language, do not redo: the Spanish-only items and caption pass (ES-A, ES-B), the German
  caption pass (DE-C); `work/v211/changelog/ES-A.md`, `ES-B.md`, `DE-C.md`. Two English fixes land in captions
  those passes just rewrote (Fig. 7.12 S03, Fig. 9.4 "pits" → grooves; Fig. 17.6 is new): apply them to the new
  wording.

## Rules

- Only the changed passages; every `\val`, `\SI`, label, `\ref`, `\term` follows the English (count them per file).
  Never type a number. Write the new sentences as natural German or Spanish, not a word-for-word mirror; no
  calques (the Spanish calque pass of today found literal metaphors).
- Record `translations/<lang>/checks/v211_changes.md` in the form of `v21_changes.md` (file, English change,
  old → new), and add your rows to `work/v211/changelog/<agent>.md`.
- Gate: build and gate every changed chapter, grouped as you like (`build_de.ps1 -Chapters 9,10,11` +
  `gate_de.ps1`, or `build_es.ps1` + `gate_es.ps1`); one build at a time per agent, in the background; all checks
  must pass; pages per chapter before → after.
- Do not touch `book/`, the other language, or files outside your chapters.
- Report `work/v211/reports/<agent>.md` and answer in under 100 words: English changes carried / total, chapters
  gated (PASS/FAIL), pages before → after, files changed (all paths), anything for OS.
