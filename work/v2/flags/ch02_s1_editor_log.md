# Editor log: Section 2.1, version 2 sample edit (fix editor)

Fix editor, Opus 5.5 (claude-opus-5-5), high effort, 2026-11-21, started 22:00 ET. Sandbox `sandboxes/v2c02`, file
`src/ch02_01.tex`. Flags read: `ch02_s1_science.json` (2), `ch02_s1_numbers.json` (0), `ch02_s1_style.json` (7),
`ch02_s1_build.json` (0, one note). Line numbers are those of the sandbox file before this step.

| flag | decision | reason | what changed |
| --- | --- | --- | --- |
| science S1 | accept (first option, at one of the two places) | "At rest" is used at :106 for a system in which nothing happens, so "a closed system at rest changes by q + w" can read as a contradiction. "As a whole" ties the qualifier to the definition of U at :90. Once the law is stated that way, "at rest" at :133, three lines later, has only one reading, so it stays short; :106 is untouched | :126 "closed system at rest changes" → "closed system at rest as a whole changes" |
| science S2 | reject | "The gas" is the one ideal gas of the sentence; a reaction makes it a different gas, and Chapter 2 has only single, unreacting gases. "A given gas" adds words without excluding more. The letter (style S5) now answers the composition half of PC-138 | letter only |
| style S1 | accept | "is in the end shared" stumbles and "ends" follows at once; "eventually" keeps the OS [040] point | :58 "in the end" → "eventually" |
| style S2 | accept | "individually" is OS's own word and carries the contrast between the parts and the sum; with symbols q and w (they match ΔU = q + w in the same clause) the Key idea grows by one word | :4–5 "although q and w depend" → "although q and w individually depend"; letter OS [034] says what of his wording was kept and changed |
| style S3 | accept | The letter claimed the section review found PC-137, PC-138 and the box opener; they came from the GPT review and the chapter triage. Stated plainly now | letter OS [039] |
| style S4 | accept | The reason for ending the first sentence was unclear, and "two quite different ways" → "more than one way" was not mentioned | letter OS [035] |
| style S5 | accept | Temperature and pressure fix the state, not the amount; the composition half of PC-138 was unanswered | letter PC-138 |
| style S6 | accept | The sentence is rewritten under OS [040] anyway, and D23 (`style_guide.md` §7) asks for the comma after a four-word introductory phrase. The unchanged "On the hot plate the same energy enters as heat" (:182) is left to pass 2, which owns every untouched sentence | :179 "In the insulated flask the stirrer" → "In the insulated flask, the stirrer" |
| style S7 | defer to pass 1 (no change here) | See the title decision below | none |
| build (note) | no action | Box-title colon (formatting §5) is the infrastructure sandbox's macro change, not a Section 2.1 change | none |

**Section title, "Systems, work and heat" (OS [013]).** Left to the book-wide pass 1. The heading itself is the only
TeX source of the title (contents, running heads, the opener's section list and the HTML navigation are generated
from it), but other files do depend on it: `outline/part1_thermodynamics.md:58` and the v1 regression inventory
(`work/v2/regression/v1/ch02.json`, title field). More important, OS decided on 2026-11-11 (16:50,
`process_diary.md:524–526`, answering question 2 of `work/ch02/02-01/editor_log.md`) that this title "keeps its
single comma as an exception". OS [013] now asks for the serial comma in section titles too, which reverses that
exception; pass 1 should apply it with the outline row and say in the letter that it supersedes the 2026-11-11
exception. A single comma here would bypass that note.

## Counts

- Science: 1 accepted, 1 rejected, 0 deferred.
- Numbers: no flags.
- Style and pedagogy: 6 accepted (text: S1, S2, S6; letter: S2, S3, S4, S5), 0 rejected, 1 left to pass 1 (S7).
- Build: no flags; one note, no action.

## After editing

- `compute/ch02/ch02_01.py` rerun: `compute/out/ch02_01.tex` byte-identical to before and to `v1.0`.
- Print rebuilt: 61 pages, 2.1 on printed pp. 3–5 as before, no undefined references, no over- or underfull box in
  2.1, column gaps 0; veraPDF PDF/UA-2 PASS.
- HTML rebuilt: LaTeXML "No obvious problems"; axe-core 4.14 on `Ch2.S1.html` and `Ch2.Sx1.html` (320 and 1000 px,
  details closed and open): 8 runs, 0 violations, no overflow; `tools/v2_reflow_check.py`: FAIL 0, OVERHANG 0.
- `python -I work/v2/regression/compare.py work/v2/regression/v1 sandboxes/v2c02 --chapters 2 --changelog
  work/v2/changelog/ch02_s1.md`: 3 differences, all traced, 0 UNTRACED.
- Prose statistics: 2201 words (v1 2171), 0 short openers, 1 colon.
- Not done here: ledger line and diary entry (the orchestrator writes them from the run record); no commit (the
  orchestrator commits the sample with the checkers' flags).

## For the editor-in-chief

- The title's serial comma: OS [013] reverses your 2026-11-11 exception for "Systems, work and heat"; pass 1 applies
  it unless you want the exception kept.
- PC-137: "at rest as a whole" at the first statement only; say if you want it at both.
