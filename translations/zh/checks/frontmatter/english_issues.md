# Front matter: issues in the English source (ZH-T2, 2026-11-26)

Found while translating English 2.1.1 (tag v2.1.1, commit 8ae61457). None was fixed in the Chinese only (style_zh.md
R48); the Chinese translates what the English says. All are minor.

1. **"version 1.0" against "version 1"** (source wording?). `book/src/frontmatter_preface.tex`, section "A living
   textbook": "It corrects and extends version 1.0"; the same file and the copyright page say "version 1" elsewhere.
   The Chinese follows each place (第 1.0 版, 第 1 版).
2. **"This page describes ..."** (source wording?). `book/src/frontmatter_instructors.tex`, first paragraph: the part
   "Changing this book" runs over more than one page. The Chinese says 这一部分 ("this part"), which is the meaning.
3. **"an independent review by ChatGPT (OpenAI) found 20 errors and 357 smaller problems"** (source wording?).
   `book/src/frontmatter_preface.tex`, "How this book was made", with the counts from `frontmatter_version.tex`. The
   comment there says the counts are findings confirmed by the triage and checkers that led to a change, sorted by
   the reviewer's rating, and "for OS to confirm or recount". The printed sentence reads as the reviewer's raw count.
   Translated as written.
4. **"The fonts have their own licenses, stored beside the font files"** (small print). True of the English book's
   fonts in the repository. Not an English error, but it does not carry over to the Chinese edition: its Noto CJK fonts
   and their OFL text are in `<tools>/fonts\noto-cjk\`, outside the repository (BUILD.md). See
   `notes.md` item 3.
