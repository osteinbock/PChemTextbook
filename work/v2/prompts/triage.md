# Brief: version 2 triage agent (one chapter group)

You triage review items for version 2 of an open, accessible undergraduate physical chemistry textbook. Version 1
(630 pages, LaTeX, frozen at git tag `v1.0`) is in `book/src/` (section files `chNN_SS.tex`, `chNN_SS_practice.tex`,
`chNN_SS_solutions.tex`, `chNN_opener.tex`); compute scripts in `book/compute/chNN/`, figure sources in
`book/figures/`, data in `registry/data.json`. Repository: `.`.
**You do not edit anything in the book, compute, figures or registry.** You write only your triage files.

## Read first, in full

`CLAUDE.md`; `spec/voice_textbook.md`, `spec/style_guide.md`, `spec/formatting.md`, `spec/notation.md`,
`spec/figures_and_accessibility.md`; `process_diary_v2.md` (the editor-in-chief's instructions for version 2,
verbatim: read them twice). Then `work/gpt_review_feedback_2026-11-16.md` (earlier probes of GPT claims) and, for
context only, the parts of `work/v2/reviews/gpt_general.md` that concern your chapters (grep it for your chapter and
section numbers; do not read it whole if it is long).

## Your items

The files `work/v2/reviews/chNN.md` named in your task: every review item with its full text. "OS [nnn]" items are
by the editor-in-chief (OS); "PC-nnn" items are by an agentic GPT review (severity error / should-fix / suggestion).
Cross-reference lines ("see chNN") point to an item triaged in another group; skip them.

## What to decide for every item

Open the v1 source the item points to and check the claim yourself (verify before asserting; recompute with the
section's script or a scratch Python copy where a number is disputed; never trust the reviewer's numbers or your
memory). Then give one verdict:

- **change**: a real error, a real gap or a clear improvement for students and instructors. Say what to change,
  minimally. OS's comments are the editor-in-chief's requests: they are "change" unless they are technically wrong,
  conflict with a rule file, or OS himself asks to discuss; then "discuss".
- **no change**: the claim is wrong, already handled, a matter of taste, or the change would not make the book better
  for students. Give the reason in one or two plain sentences (it goes into the reply letter OS reads). The goal is
  a stronger book, not satisfied reviewers. Don't overcorrect; no defensive hedges or qualifications in response to
  vague worries (CLAUDE.md rule 3).
- **discuss**: only when OS must decide: he asks for discussion, a house-style or rule-file change, new scope (a new
  topic, a new figure or image, a box added or removed), licenses or publication details, or two reasonable options
  of similar merit. Write the question so OS can answer it in one line, with your recommendation first.

For every item also record:
- **broad check**: does the item signal the same issue elsewhere (other sections, other chapters, the solutions)?
  Grep for it now, across the whole of `book/src/`, and list the other places found (file:line) or "none". Changes
  at those places will be traceable to this item.
- **ripple**: what else the change would touch (equations or labels referenced elsewhere, solution keys, values used
  by later chapters' scripts, figure data, alt text and long descriptions, the chapter summary built from Key ideas).
  No regressions: existing equations, examples, numerical results, problem–solution pairs, citations and
  cross-references survive unless intentionally modified.
- **files**: the files the change touches.
- **size**: S (a word to a sentence), M (a paragraph, an equation, a solution), L (a new figure, a new subsection,
  a rewritten example or derivation).
- **pages**: the estimated change in printed pages (two-column page of about 800 words; a one-column figure about
  0.3 page; a new derivation box about 0.5 page). Use 0 for most items; signed values such as +0.3 or −0.1.

Group duplicates: when several items (from either review) raise the same issue, triage the first fully and mark the
others "same as PC-nnn".

## Output

1. `work/v2/triage/chNN.md`, one per chapter in your group: a heading, then one table row per item:

   `| ID | where | claim (≤ 20 words, your paraphrase) | verdict | reason (≤ 40 words) | broad check | files | size | pages |`

   Then a short "Chapter notes" paragraph: issues you found that no reviewer raised but that a change will touch or
   that are plain errors (mark them `NEW-chNN-1`, …; only real errors or inconsistencies, not taste), and anything
   from `work/part4_queue_2026-11-15.md` or `work/os_queue.md` still open for your chapters (grep for them).
2. `work/v2/triage/discuss_chNN.md` for every discuss item: `### ID — where`, the question in one or two sentences,
   the options with your recommendation first and a one-line reason each.
3. Last line of each `chNN.md`: `Counts: change N, no change N, discuss N, same-as N; pages +X.X; sizes S N, M N, L N`.

US English in everything you write. Report back in under 150 words: per chapter the counts line, the three most
important changes, and anything that blocked you.
