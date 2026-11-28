# Brief: book-wide German fluency pass (prompt version 1, 2026-11-24)

OS, 2026-11-24: the German edition is to be wrapped up today as the translation of English 2.1, with no further
changes expected; he asked for the fluency pass over the whole book ("yes start it now"), after judging 12 flags of
the Chapter 10 pilot (`translations/de/checks/ch10/fluency_sample_os.md`: 11 real, 10 proposals taken as written, the
two misses both from an ambiguous relative pronoun). One final whole-book build and gate follow tonight, so every
chapter must build and pass its chapter gate when you are done.

## You are a chapter lead

You coordinate; you do not judge German yourself. For each chapter on your list:

1. **Checker** (fresh agent, Opus 5.5 high, `model: opus`): role `translations/de/agents/checker_fluency_de.md`
   (version 0.2) in full; output `translations/de/checks/chNN/fluency_flags.md`. Chapter 10 already has its flags
   (pilot): skip its checker.
2. **Fixer** (a fresh agent, Opus 5.5 high, after its chapter's checker): role `translations/de/agents/fixer_de.md`,
   with these differences: the input is `checks/chNN/fluency_flags.md` (F-flags, not L-flags); apply should-fix flags
   and suggestions alike, each as written, unless (a) its Now text is no longer in the file (another agent changed the
   passage today; then apply it only if a unique, clearly equivalent passage remains), (b) the Proposed text leaves a
   relative pronoun that can point to two nouns or be read as subject or object, (c) it would change a `\val`,
   `\SI`, label, `\ref`, `\term` or a number, or (d) it changes what the sentence says (check against the English in
   `book/src/`). Flags "for OS" are not applied. Chapter 10 only: apply F35 as OS rewrote it and do not apply F98
   (both in `fluency_sample_os.md`). Output `translations/de/checks/chNN/fluency_fixes.md` (applied, not applied with
   reason, counts).
3. **Build and gate** (the fixer, or you): from `translations/de`, `.\build_de.ps1 -Chapters NN -Job de_flu_chNN`, then
   `.\gate_de.ps1 -Chapters NN -Job de_flu_chNN` (read `translations/de/BUILD.md`; the English print build of 2.1 may
   still be rewriting `book/book_print.aux`: if a build stops on a missing English label, wait ten minutes and retry
   once, then report). Fix only LaTeX errors the replacements caused. Report the page count against the last gated
   build of that chapter (`translations/process_diary_translations.md`, or 732 pages / the de21 builds).

Run the checkers of your chapters in parallel; start each fixer when its checker is done; run at most one chapter
build at a time (the machine also runs the English print build and three other leads). Commit nothing; touch only the
files of your chapters (`translations/de/src/chNN*.tex`, `translations/de/strings/chNN_*.py` only if a flag names a
string, and the checks files above). Bash heredocs and `python -c` lose backslashes on this machine: write scripts with
the Write tool, edit LaTeX with the Edit tool or a script file.

A decisions agent is applying OS's open decisions today in Chapters 1 and 19–25 and in the front matter
(`translations/de/checks/decisions_2026-11-24.md`, which ends with a line "DONE" when it is finished). For those
chapters, start the fixer only once that file says DONE (check every ten minutes); their checkers may start at once.

## Report

At most 20 lines: per chapter, flags (should-fix / suggestion), applied / not applied, gate result and pages; the
total; anything for OS (at most five items in all).
