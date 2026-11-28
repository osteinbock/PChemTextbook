# Section packet: what it contains

Built by the orchestrator before the writer starts, saved as `work/chNN/NN-SS/packet.md`.
Everything in it is a fact the agents need and cannot get from the rule files.

1. **Assignment:** section number and title, page budget, the outline row verbatim (scope and
   math notes), the chapter's "Why it matters" idea.
2. **Neighbors:** the outline rows of the sections before and after it in the chapter, and for
   each earlier section that already exists, its Key idea. If an earlier section does not exist
   yet, say what it will cover (from the outline), so the writer can refer to it by number
   without re-teaching it.
3. **Prerequisites the reader brings:** from earlier chapters and from general chemistry.
4. **Notation for this section:** the symbols from `spec/notation.md` that the section will
   need, and any collision rule that applies.
5. **Registry values available** (filled for the whole chapter before its writers start, decided
   2026-11-11: data-heavy sections cost twice as much when the writer has to find the data) (`registry/data.json`), and the rule that a needed value not
   there is proposed with its source, never typed into the text.
6. **Math to explain at first use**, from the outline's math-notes column.
7. **Reference sources to imitate for form, not content:** `design_samples/book_test/src/ch01.tex`
   (sections, boxes, Math note, figure with `\figimage`, `\val`, exercises, the old name for practice items) and
   `design_samples/book_test/compute/ch01/ch01_02.py` (compute script).
8. **Files and labels:** the exact file names to create, the label prefix (`eq-ch02-…`,
   `fig-ch02-…`, `ex-ch02-…`, `prc-ch02-…` for practice items, `chl-ch02-…` for challenges), and the values key prefix.
9. **Build:** how to build the section in both editions and run the checks.
10. **Length:** target pages and words (`spec/style_guide.md` §13); boxes per section (at most
    about four).
11. **Storyline** (2026-11-14, `spec/voice_textbook.md` §6 item 10): the section's question, its
    answer, and three to six steps between them, one per planned subsection; a suggested entry
    (free: puzzle, history, number, observation, or the result itself) that differs from the
    entries of the chapter's other sections. A proposal the writer may change for a better one.
12. **What the book already has** (2026-11-14): from `work/book_map.md` (generated from the merged
    chapters), the sections that already teach what this one uses, by label, and the worked
    examples, molecules and data sets already used, so the writer cites instead of re-teaching
    and does not reuse an example.
