# Column gaps in the print edition (2026-11-12)

Sandbox: `sandboxes/lay` (copy of `book/`, Chapters 1–6 real, 7–9 placeholders).
Tool: `tools/column_gaps.py` (PyMuPDF 1.28.2).

## Cause

With `\raggedbottom`, any unbreakable block taller than the space left in a column moves to
the next column and leaves the space empty. Of the seven gaps over 10% of the text height in
the "before" build, six were boxes that could not break: five Math notes (pages 21, 33, 95,
104, 107; page 104 is the editor-in-chief's example, a Math note of about eight lines after
"...does not change with temperature.", 11% of the text height) and one In practice box
(page 40). The seventh (page 87) is a tall multi-line display. Once the Math notes broke, a
17% gap opened on page 8 because a misconception box moved; making misconceptions
breakable closed it.

The editor-in-chief's example is 11% of the text height, and the largest gap in the before
build is 23%. A threshold of a quarter of the text height lists none of them, so the tool's
default threshold is 10% (about six lines); ordinary ragged-bottom columns end less than
about 5% short.

Measured box heights in Chapters 1–6 (the thin left rule of each box):

| Box | Count | Tallest | Percent of text height |
| --- | --- | --- | --- |
| Math note | 45 | 161 pt | 23.6% |
| Common misconception | 24 | 244 pt | 35.7% |
| In practice | 7 | 201 pt | 29.4% |
| Quick example | 18 | 100 pt | 14.6% |
| A look back | 0 | – | – |

Misconceptions are not short, so they break too. Quick examples stay unbreakable: the tallest
is 100 pt (about eight lines), and the formatting rule keeps short boxes whole.

Floats: no float page occurs in Chapters 1–6 (every float is `[!tb]`), no float is too large,
and the four `table*` floats (Tables 1.4, 3.3, 5.1, 6.2) all sit at the top of their page
with full columns on that page and the page before. No float parameter needed changing.
`\raggedbottom` stays: the remaining gaps are single tall displays, which `\flushbottom`
would hide by stretching the space between paragraphs on that page, not remove.

## What changed (`opchem-print.sty` only)

- `mathnote`, `practice`, `lookback`, `misconception`: added `breakable` (as `derivation`
  and `example` already have).
- `mathnote`: `\clubpenalty=10000\widowpenalty=10000` at the start of the note, so a broken
  note keeps at least two lines on each side of the break.
- `base` style (all titled boxes): `attach title to upper={\par\nobreak\smallskip\clubpenalty=10000\relax}`
  instead of `{\par\smallskip}`. The title can no longer end a column alone or with a single
  line under it; if two lines do not fit, tcolorbox starts the box in the next column.
- Comment above the box definitions rewritten to state which boxes break and why.
- `quick` unchanged (unbreakable). No float parameter, no `\raggedbottom` change.

To copy into `book/`: `sandboxes/lay/opchem-print.sty` only (the rest of the sandbox source
is unchanged; its `registry/data.json` is older than `book/`'s, so do not copy it back).
The new tool is already in place at `tools/column_gaps.py`.

A broken box looks right on both sides: the left rule (Math note, misconception, In practice)
or the background (In practice, derivation) continues on the second part, the title appears
only on the first part, and every first part holds the title and at least two lines (checked
on all 16 broken boxes of the after build, among them the misconception on page 8, the In
practice box on page 40 and Math notes on pages 7, 33 and 76). Before the club penalty, a
misconception on page 12 and Derivation 2.4 on page 34 broke after a single line. PDF/UA-2:
veraPDF PASS after the change ("PASS ...\sandboxes\lay\book_print.pdf ua2").

## Gap counts per chapter (gaps over 10% of the text height)

| Chapter | Before | After |
| --- | --- | --- |
| 1 | 0 | 0 |
| 2 | 2 (pp. 21, 33: Math notes) | 1 (p. 28) |
| 3 | 1 (p. 40: In practice) | 1 (p. 44) |
| 4 | 0 | 0 |
| 5 | 1 (p. 87: display) | 1 (p. 87) |
| 6 | 3 (pp. 95, 104, 107: Math notes) | 0 |
| Total | 7 | 3 |

Over 25% of the text height: 0 before, 0 after. Over 6%: 16 before, 10 after. Page numbers
are the printed numbers of the sandbox build; chapter openers are on the same pages before
and after (3, 20, 39, 53, 76, 95). PDFs (session scratchpad, temporary):
`<scratchpad>\before.pdf`
and `...\scratchpad\after.pdf`.

## Remaining gaps

All three are tall multi-line displays (`align`/`align*`), which amsmath never breaks, and
LaTeX does not break a page just before a display, so the display and its lead-in line
move on together:

| Page | Column | Gap | Display |
| --- | --- | --- | --- |
| 28 | L | 10.1% | Eq. 2.14 (Section 2.3), five lines, after "Dividing both sides" |
| 44 | R | 10.1% | the combustion of octane and its four-line enthalpy sum (Section 3.2) |
| 87 | R | 12.6% | Eq. 5.32 (Section 5.3), eight lines |

Pages 28 and 44 are new in the after build (the text moved); page 87 was there before. One
column just under the threshold, page 31 R at 9.9%, is a quick example that moved whole.
Options, not applied: `\allowdisplaybreaks` in the print style (lets every multi-line display
break between lines; changes how derivation chains read and is untested with MathML
tagging), or a local fix by the section's editor (reword, or move the display's lead-in).

## Draft for `agents/checker_build.md` (not applied)

Add after the Color bullet:

> - Column gaps: run `python -I tools/column_gaps.py <sandbox>/book_print.pdf --pages a-b`
>   with the section's printed pages and flag each column it lists (should-fix, category
>   `build`), with the tool's output line as evidence. Each listed column ends more than 10%
>   of the text height short because a box, display or float did not fit and moved on.

## Draft for `spec/formatting.md` §5 (not applied)

Replace "Short boxes never split across columns or pages; derivations and worked examples may
break (an unbreakable long box jumps ahead and strands the Math notes and text around it)."
with:

> Quick examples never split across columns or pages; every other box (derivations, worked
> examples, misconceptions, In practice, A look back, Math notes) may break, because an
> unbreakable box taller than the space left jumps ahead and leaves a hole under
> `\raggedbottom`. A broken box never leaves its title alone or with a single line.

## Draft CHANGELOG row (not applied)

| 2026-11-12 | formatting.md §5 (box breaking); agents/checker_build.md (column gaps); opchem-print.sty | Math notes, misconceptions, In practice and A look back become breakable like derivations and worked examples; a broken box keeps its title with at least two lines; quick examples stay whole. The build checker runs `tools/column_gaps.py` on the section's pages and flags every column that ends more than 10% of the text height above the bottom (should-fix) | Large empty regions at the foot of print columns (Chapter 6 build): unbreakable boxes jumped to the next column under `\raggedbottom` | approved by OS, 2026-11-12 |

## In book/, Chapters 1–7 (orchestrator, 2026-11-12, about 22:40 ET)

The fix was copied into `book/opchem-print.sty` after Chapter 7 was merged; print rebuilt, veraPDF
PDF/UA-2 PASS. `python -I tools/column_gaps.py book/book_print.pdf` (threshold 10 percent):

| Ch. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
|---|---|---|---|---|---|---|---|---|
| Before (old style file) | 1 | 2 | 0 | 0 | 2 | 3 | 2 | 10 |
| After | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 3 |

Remaining: p. 28 (10.1 percent), p. 44 (10.1 percent), p. 87 (12.6 percent), each before a tall
multi-line display that amsmath does not break. Chapter 3's gap is new and borderline (pagination
moved). Chapter 7's chapter editor works with the new style file in sandboxes/c07.

## \allowdisplaybreaks[1] (orchestrator, 2026-11-12, about 23:30 ET)

Tested in a copy of the book (sandboxes/lay2, Chapters 1–7): veraPDF PDF/UA-2 PASS; column gaps over
10 percent of the text height 3 → 1 (the remaining one, p. 47 at 12.8 percent, is new: pagination
moved). The pages where a display now meets a column or page break were rendered and read: each break
falls between whole displays or between a display and text; no break leaves a single equation line
alone. Kept: one line added to book/opchem-print.sty after \RequirePackage{amsmath}.
