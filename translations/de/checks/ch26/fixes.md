# Fixes applied: German Chapter 26

Fix applier: `translations/de/agents/fixer_de.md` (v2), Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch26/lang_flags.md` (15 flags, L1–L15). No earlier fixer run (no `fixes.md`; the files are untracked, so
no `git diff` to check). Applied by a Python script (exact string replacement, each Now found once).

## Applied (15 of 15)

L1, L2, L3 (a, b), L4, L5, L6, L7, L8 (a, b), L9, L10 (a, b), L11, L12 (a, b), L13, L14, L15: Proposed text exactly as
flagged. L10 and L12 move the same `\val` keys (`s263-x-KTm`, `s263-p0`, `s263-en-T`); no number typed, no key dropped.

## For OS item 1 (provisional choice from the orchestrator's brief)

"Gibbs-energy function" = „freie Enthalpiefunktion":

- `src/ch26_03.tex:115`: by L2 („als freie Enthalpiefunktion"). It is the chapter's only occurrence; the later
  „ihre Funktion", „einer solchen Funktion" stay.
- `backmatter/strings_data.py:259` and `:464` (data-collection table titles), outside this role's usual files, on the
  brief's instruction. Both stand after „Standardwerte von …" and so take the dative: „…, {2}, freier
  Enthalpiefunktion, {3}, …" and „… {2} und freier Enthalpiefunktion in Abhängigkeit …". Nothing else in the file
  changed; it still parses.

## Not applied / skipped

None.

## Build and checks

- Figure strings: `python -I translations/de/compute/run_de.py ch26_01` (L4 changed `strings/ch26_01.py`): 8 files, 5
  values.
- `.\translations\de\build_de.ps1 -Chapters 26 -Job de_ch26_fix`: print `de_ch26_fix.pdf` veraPDF „PASS … ua2";
  0 overfull boxes in `de_ch26_fix.log`; HTML `build\html_de_ch26_fix`, German pass 0 problems; 0 English
  fallbacks. LaTeXML MathParser warnings (not_parsed) on lines no fix touched only.
- `collisions_de.py de_ch26_fix.pdf`: 0 candidates (pdftotext reads no math glyphs here; see the checker's note).
- `numbers_de.py ch26`: 10 files, 0 with problems.
