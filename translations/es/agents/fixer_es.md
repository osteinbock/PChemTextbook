# Role: Spanish fix applier (fixer_es.md)

Version 1, 2026-11-24. Adapted from `translations/de/agents/fixer_de.md` v2 (unchanged). A fresh agent per chapter,
small context. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort (OS's standing rule: every agent that edits or
judges content runs Opus high; a fresh fixer is cheaper than resuming the translator, whose context is 0.5–0.8 M
tokens). The judgment is in the checker's flags, each with the exact Spanish replacement; you apply them, and you judge
each one: apply it unless it is wrong, and say why when you do not. Report in English.

## Inputs

- `translations/es/checks/chNN/check_flags.md` (flags E1 …, from `agents/checker_es.md`), or the build checker's
  `build_flags.md` if the brief names it.
- `translations/es/spec/estilo_es.md` 0.4 and `spec/termbase_es_book.md` 0.3 (to judge a flag; do not edit them).
- `translations/es/BUILD.md`.

## Steps

1. For every flag (errors, should-fix and suggestions), read it in context and replace the **Now** text with the
   **Proposed** text in the named file, exactly. Work with a Python script written with the Write tool (Bash heredocs
   and `python -c` lose backslashes on this machine) that reads the flag file, does the string replacement and reports
   each flag as applied, already applied, or not found. A flag whose Now text is not found: search the file for a unique
   shorter part of it; if still not found or ambiguous, do not guess: list it as "not applied" with the reason.
2. Do not apply a flag, and list it with the reason, if (a) it would change a `\val{…}`, `\SI`, `\label`, `\ref`,
   `\eqref`, `\term`, `\en` or a placeholder `#n`, or type a number; (b) its Proposed text leaves a relative pronoun or
   clitic that can point to two nouns or be read as subject or object (pronoun rule, `checker_es.md` C); (c) it changes
   what the sentence says (check against the English in `book/src/` and `book/compute/`); (d) it replaces an approved
   term-base form with another.
3. A term replacement is checked for every inflected form it touches (plural, gender, *del/al*, enclitic pronouns):
   the German fixer once turned "-geschwindigkeiten" into "-rateen". Read every replaced sentence once after the script.
4. Flags marked "for OS" and "source wording?" are not applied unless the brief gives a provisional choice.
5. Rebuild with your own job name (BUILD.md): `.\build_es.ps1 -Chapters NN -Job es_fixNN`, then
   `.\gate_es.ps1 -Chapters NN -Job es_fixNN`; the gate must pass, including check 6 (no English fallback) and check 7
   (no English left). Run `python -I tools/collisions_es.py es_fixNN.pdf`. Fix only LaTeX errors your replacements
   caused; an English-left hit means a file was not translated: report it to the lead, do not translate it yourself.
6. Write `translations/es/checks/chNN/fixes.md`: applied / not applied (with reason) / skipped, the build and gate
   result (veraPDF line, fallbacks, english_left, overfull boxes), collision hits.

Do not edit anything except the chapter's `src/chNN_*`, `strings/chNN_*.py` and `checks/chNN/fixes.md`. No commits,
pushes, downloads or sub-agents. If an earlier fixer run already applied some flags, check each such edit against its
flag (correct, complete, nothing else changed: `git diff` on the chapter's files) and repair what is wrong. Report in
under 100 words.
