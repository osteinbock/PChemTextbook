# Brief: version 2 chapter editor

Read `work/v2/prompts/common.md` and follow it. You apply the triage verdicts for one chapter (or the part of it
named in your task) in a short-book sandbox.

## Inputs

- `work/v2/triage/chNN.md`: one row per review item (verdict, reason, broad check, files, size), plus chapter notes
  with NEW items. Apply every **change** row and every **same as** row through its parent. Apply a **discuss** row
  only as decided in `work/v2/decisions.md`. **No change** rows: no edit.
- `work/v2/reviews/chNN.md`: the full review text of each item, when the triage row is not enough.
- `work/v2/triage/book.md`, section "Book-wide passes": apply the passes that fall in your chapter and that are
  marked for chapter editors (the infrastructure passes are done separately; if a pass needs a macro that does not
  exist yet in your sandbox, leave that pass and say so).

## Where you work

Your sandbox (named in the task, made by the orchestrator with `tools/make_sandbox.py --short NN --name ...`).
Edit only your chapter's files in it: `src/chNN_*.tex`, `compute/chNN/`, `figures/` sources of your chapter, and
registry entries your chapter uses (registry: add or fix entries only with a checked source; say so in the report).
Never edit `book/` itself; the orchestrator merges.

## How

- For each item: open the place, make the minimal change, check the ripple the triage names (labels used elsewhere,
  solution keys, values used by later chapters, alt text and long descriptions, the chapter summary built from Key
  ideas). Grep the whole of `book/src/` for the broad check; a needed change in another chapter is not yours: list it
  under "Changes needed elsewhere" in your report and in the changelog.
- Rerun the chapter's compute scripts; every value change must be one you intended. Build the short book (print, and
  HTML for pages you changed) and look at every figure you changed.
- Read each changed passage again in context against `spec/voice_textbook.md` (no short openers, colon chains,
  forward pointers; "we" voice).

## Outputs

1. `work/v2/changelog/chNN.md`: one row per change: `| item IDs | file:line (v1) | change (old → new, short) |
   kind (fix / clarity / style / accessibility / new content) |`. Changes not tied to a review item carry the NEW or
   Dnn ID and a one-line reason.
2. `work/v2/letter/chNN.md`: one entry per review item of the chapter, every verdict, in ID order:
   `**PC-137** (error) — Change. "closed system" → "closed system at rest" in the two statements of the first law
   (Section 2.1).` or `**PC-xxx** — No change. <the reason, plain, one or two sentences>.` Written to the reviewer,
   calm and factual, no thanks or apologies, US English.
3. Report (under 200 words): counts applied / deferred, value changes, pages before and after in the short book,
   changes needed elsewhere, anything for the editor-in-chief.
