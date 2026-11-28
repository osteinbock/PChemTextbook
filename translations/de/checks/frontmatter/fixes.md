# Fixes, front matter (German edition)

Fixer: `translations/de/agents/fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort,
2026-11-22. Flags: `lang_flags.md` (22). Applied by a script (string replacement, each Now text found exactly once),
then the diff checked by hand: 22 lines changed in `frontmatter_copyright.tex`, `frontmatter_preface.tex` and
`frontmatter_instructors.tex`, nothing else. `frontmatter_title`, `_authors` and `_version` unchanged.

## Applied (22 of 22)

L1, L3–L22 exactly as proposed.

L2 with the coordinator's provisional choice for "Für OS" item 1: the translation line stays, and it names the
English version the way the English names it (`version \opchemversion` in the citation, "Version~2" in the prose)
instead of the commit hash:
`Deutsche Übersetzung von Version~\opchemversion{} der englischen Ausgabe.` The commit 976908b remains in the
source comment on line 1.

## Not applied / skipped

None. No proposal touched a `\val`, `\label`, `\ref` or `\eqref` key or typed a number.

## "Für OS" items (provisional, per the coordinator's brief)

1. Translation line: kept, version named instead of commit (see L2).
2. Citation with the English DOI: kept as the English has it.
3. Title check sentence in the preface: unchanged.
4. English paths in "Das Buch anpassen": left as they are.

## Checks (no build; the whole-book build follows)

- Braces balanced in all six files (comments and escaped braces excluded): title 22/22, copyright 32/32, authors
  40/40, preface 19/19, instructors 34/34, version 1/1.
- `python -I tools/numbers_de.py` on the six front-matter stems: 6 files, 0 with problems (front matter: `\val` keys
  only; none used).
- Collision check not run (needs a PDF).
