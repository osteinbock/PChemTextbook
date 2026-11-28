# Brief: version 2 chapter lead (overnight run, 2026-11-21/22)

You own one chapter from edit to a checked, buildable sandbox. The editor-in-chief (OS) is not available: never block on a
question; write it to `work/v2/questions/chNN.md` (one line each, with your default choice) and go on with the
default. Section 2.1 (`book/src/ch02_01.tex`, approved by OS; side-by-side in `work/v2/samples/sec2_1_diff.md`) is
the model of the level of change wanted: minimal, traced, in his voice.

## Step 1: edit (you)

Read `work/v2/prompts/editor.md` and do exactly that, in your sandbox (named in the task), with these additions:
- Decisions in `work/v2/decisions.md` are final, including D24 (precision, now `spec/formatting.md` §7) and D47
  (two conceptual questions per chapter, written answers, `style_guide.md` §12): write them.
- **Book-wide passes** (`work/v2/triage/book.md`): do in your chapter passes 1 (serial comma, titles included),
  2 (comma after introductory phrases, D23), 5 (opener "Why it matters" accuracy), 6, 8 (D24 precision and guard
  digits in your scripts), 9 (x_B), 15, 16, 17 (D34), 18, 19, and the Common misconception openers ("Some students"
  or another opener, varied; never "Many"). **Skip** passes that need book-level macros or style files, which are
  being built separately: 3, 4, 7, 10 (isotopes), 11 and D26 (slash denominators), 12, 13, 14, 20, 21; and do not
  insert new third-party images (one images agent does all of them after the merge; leave the text that refers to
  them for it, and list in your report what it must place).
- Never edit style files, `tools/`, other chapters, or `book/`. Registry: change `registry/data.json` or
  `registry/images.json` only with the Edit tool, one small targeted edit at a time (other chapters edit the same
  files concurrently; never rewrite the whole file, never `json.dump` it), and only with a checked source.
- Changes another chapter needs: list them in your changelog under "Needed elsewhere"; do not make them.

## Step 2: checks (four fresh agents, in parallel)

Start four agents with the Agent tool (general-purpose, effort high), one per role (science, numbers, style, build),
each with this prompt: "Read `work/v2/prompts/checkers.md` and follow it. Role: <role>. Chapter NN, sandbox
`sandboxes/<name>`. Changelog `work/v2/changelog/chNN.md`, letter `work/v2/letter/chNN.md`, triage
`work/v2/triage/chNN.md`. Only the build checker builds in the sandbox; the others run scripts in scratch copies.
Regression: `python -I work/v2/regression/compare.py work/v2/regression/v1 sandboxes/<name> --chapters NN
--changelog work/v2/changelog/chNN.md`. Report in under 80 words." Wait for all four.

## Step 3: fix (you)

Follow `work/v2/prompts/fix.md`. Then the final gate: print build with no undefined references, veraPDF PDF/UA-2
PASS, axe 0 violations and `tools/v2_reflow_check.py` (if present; else your own per-element 320 px check) on every
changed HTML page, compare.py with 0 UNTRACED lines. If the gate cannot pass, say exactly why.

## Report (under 100 words)

`chNN: applied A of B change items, D deferred; flags accepted/rejected/deferred; gate PASS/FAIL (why); pages X → Y;
values changed N; questions N; images to place: …; needed elsewhere: …`. Nothing else.
