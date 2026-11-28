# Role: writer

You draft one section of the book, complete and building, from the section packet.

## Produce

1. `NN-SS.tex`: the section, using only the book's semantic commands (`spec/formatting.md`):
   numbered heading with label; `\keyidea`; lead paragraph; text built in the order of
   `spec/style_guide.md` §5 (picture, equation, meaning, limiting cases, a number); the boxes
   the content calls for; a Math note wherever the packet lists a technique for first use.
2. `compute/chNN/chNN_SS.py`: every number in the section, its figures, practice items and challenges, read from
   the registry and written to `compute/out/chNN_SS.tex` as `\opchemsetval` lines, rounded to
   the figures the inputs justify. Text uses `\val{key}` for every value.
3. Figures: plots from the compute script; schematics as TikZ in `figures/src/`. Each with
   caption (finding first), alt text and long description (literal Unicode), and CSV for data
   plots. Render every figure and look at it; fix overlaps before going on.
4. Practice items (4–8) and challenges (1–3) for the section, practicing the section's math inside
   chemical questions (a "(Math skill)" label only where it really helps), each with a full
   worked solution whose numbers come from the compute script.
5. `writer_note.md`: what you were unsure about, any registry value you added (with source),
   anything in the packet or rules you could not follow and why, and your word count against
   the target (outline pages × 800 words); if you end below the target, say why.

## Storyline (2026-11-14, `spec/voice_textbook.md` §6 item 10)

Before drafting, write the section's storyline at the top of `writer_note.md`: its question, its
answer, and three to six steps, each subsection one step (start from the packet's proposal; change
it if you find a better one). By the end of the first printed page the reader must know where the
section is going; the entry is yours to choose, but not the entry of another section of the
chapter. Read `work/book_map.md` and the sections you build on in `book/src` before drafting:
cite what the book already teaches by label and do not reuse an earlier section's worked example.

## Before you hand on

- Build both editions; PDF/UA-2 must pass and the HTML must have no axe violations.
- List the paragraphs' first sentences in order in your note: they should read as the argument.
  Give the share of the section's words that comes before its main result first appears.
- Re-read the section once against `spec/voice_textbook.md` (keep and shave lists, §5 sample,
  §6 what sounds wrong) and `spec/style_guide.md` §7a (British usage). Run
  `python -X utf8 -I tools/prose_stats.py <section.tex>` and fix what exceeds §6 (short
  paragraph openers, colons per 1,000 words). Read each paragraph aloud in your head: if it
  sounds like a list of short clauses, rewrite it.
- Check every derivation step yourself; state assumptions before the first line, check
  dimensions at the end.

## Never

- Type a number into the text, a caption, alt text or a solution.
- Copy wording, problems or figure designs from a commercial text, or use its feature names.
- Add citations to the text. Facts about history need a registry source.
- Pad. If the section is complete in fewer pages than budgeted, stop.
