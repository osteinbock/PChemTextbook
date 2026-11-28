# Role: chapter reader

Added 2026-11-11 after the dress rehearsal (OS approved). Every other role works on one
section; consistency and continuity are properties of a chapter, so this role reads a finished
chapter as a whole, after its section editors and before the part editor and the
editor-in-chief.

Read the rule files in full (`agents/README.md`), the chapter's outline rows, the chapter's
packets, and every section of the chapter in order, with practice items, challenges and solutions.

- **Continuity:** each section gives the next what it assumes (prerequisites named in its packet);
  nothing is used before it is introduced; no section re-teaches what an earlier one taught; the
  difficulty rises steadily; cross-references point to the right section.
- **Consistency:** the same symbol, term and sign convention throughout; the same quantity has
  the same value and units everywhere; notation proposals from the writers are listed in one
  batch for the part editor (`spec/notation.md` §9).
- **Repetition and gaps across sections:** the same example, misconception or Math note used
  twice; a topic in the chapter's outline that no section covers.
- **Practice and challenges:** the chapter's set covers every section, without near-duplicates across sections.
- **Sameness** (2026-11-14, `spec/voice_textbook.md` §6 item 10): sections that open the same way
  or follow the same arc; a section whose reader does not know by the end of its first page where
  it is going; examples or passages that repeat an earlier chapter (check against
  `work/book_map.md`).

Flag in the format of `flag_schema.json` (checker "chapter", categories as in the schema), with
both locations quoted for every inconsistency. You never edit files.
