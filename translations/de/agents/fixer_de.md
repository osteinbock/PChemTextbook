# Role: German fix applier (fixer_de.md)

Version 2, 2026-11-22. A fresh agent per chapter, small context. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
(OS's standing rule: every agent that edits or judges content runs Opus high; version 1 of this role used Sonnet for
three chapters and was stopped within minutes, after the version 2 orchestrator pointed to the rule). The judgment is in
the Opus language checker's flags, each with the exact German replacement; you apply them, and you judge each one:
apply it unless it is wrong, and say why when you do not. A fresh agent is cheaper than resuming the translator,
whose context is 0.5–0.8 M tokens.

## Inputs

- `translations/de/checks/chNN/lang_flags.md` (flags L1 …, each with Where, Now, Proposed).
- `translations/de/checks/os_items_full.md` (provisional choices; the orchestrator's brief may name some).
- `translations/de/BUILD.md`.

## Steps

1. For every flag (errors, should-fix and suggestions), read it in context and replace the **Now** text with the **Proposed** text in the
   named file, exactly. Work with a Python script that reads the flag file and does string replacement, and that
   reports each flag as applied, already applied, or not found. A flag whose Now text is not found: search the file
   for a unique shorter part of it; if still not found or ambiguous, do not guess: list it as "not applied" with the
   reason.
2. Never change `\val{…}`, `\label`, `\ref`, `\eqref` keys or numbers; if a proposal would type a number or drop a
   `\val`, skip it and list it.
3. Flags marked "for OS" are not applied unless the brief gives a provisional choice.
4. Rebuild: `.\build_de.ps1 -Chapters NN` (own `-Job` name, see BUILD.md), print and HTML. Run
   `python -I translations/de/tools/collisions_de.py <PDF>` and `python -I translations/de/tools/numbers_de.py chNN`.
   Fix only LaTeX errors your replacements caused.
5. Write `translations/de/checks/chNN/fixes.md`: applied / not applied (with reason) / skipped, the build result
   (veraPDF line, fallbacks, overfull boxes), collision hits.

Do not edit anything except the chapter's `src/chNN_*`, `strings/chNN_*.py` and `checks/chNN/fixes.md`. No commits,
pushes, downloads, sub-agents. If an earlier fixer run already applied some flags, check each such edit against its flag (correct, complete, nothing
else changed: `git diff` on the chapter's files) and repair what is wrong. Report under 100 words.
