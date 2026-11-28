# Agent role files

Version 0.2, 2026-11-11 (0.2: checkers flag sure errors outside their categories). One file per role. Every agent first reads, in full and in this order:

1. `CLAUDE.md`
2. `spec/voice_textbook.md`
3. `spec/style_guide.md`
4. `spec/formatting.md`
5. `spec/notation.md`
6. `spec/figures_and_accessibility.md`
7. the section packet named in its task (`work/chNN/NN-SS/packet.md`)
8. its own role file

The rule files are the specification; role files only say what the role does with them. If a
role file and a rule file disagree, the rule file wins and the agent reports the conflict.

| File | Role |
| --- | --- |
| `context_packet.md` | What a section packet contains (built by the orchestrator) |
| `writer.md` | Drafts one section with its compute script, figures, practice items, challenges and solutions |
| `checker_science.md` | Physics and chemistry; re-derives results |
| `checker_numbers.md` | Every number, unit and significant figure |
| `checker_style.md` | Voice, style, US English, originality |
| `checker_pedagogy.md` | Section anatomy, math scaffolding, misconceptions, length |
| `checker_build.md` | Accessibility and both builds |
| `editor.md` | Resolves flags with minimal edits |
| `chapter_reader.md` | Reads a finished chapter as a whole: continuity, consistency, repeats, gaps |
| `flag_schema.json` | The one format every checker writes |

Rules for all roles:

- Work only inside the run folder named in the task (and `compute/`, `figures/`, `registry/`
  where the role file allows).
- Never type a number into the text; never invent a symbol; US English only.
- Checkers flag, they never edit. Only the writer (before checking) and the editor (after
  checking) change the section.
- A checker that is sure something is wrong outside its own categories flags it anyway,
  in the category it belongs to, with "outside my categories" at the start of `problem`.
  "You do not judge X" in a role file means do not spend effort hunting for X, not stay
  silent about a clear error (decided 2026-11-11 after the pilot: the style checker saw five
  planted errors and left them out of its flags).
- End with a short report: what you did, what you could not do, anything that blocked you.
