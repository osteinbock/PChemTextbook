# Short-book sandboxes and the book map (2026-11-14)

OS, 2026-11-14 evening: "no real need to always rebuild thermo and kinetics", and "all agents
should be aware of the existence and content of chapters 0-12". Tools: `tools/make_sandbox.py`
(new `--short`, `--name`, `--plan`), `tools/chapter_files.py` (reads a sandbox's
`short_book.json` and `chapter_plans/`), `tools/book_map.py` (new). The full book in `book/`
builds exactly as before: `chapter_files.py` on `book/` writes byte-identical files (checked on a
copy), and no file in `book/` changed.

## Making a short sandbox

```
python -I tools/make_sandbox.py 13.1 --short III               # writer of 13.1: sandboxes/s131
python -I tools/make_sandbox.py 13.1 --short 13-20 --name x    # same, folder sandboxes/x
python -I tools/make_sandbox.py --short 13 --name c13          # checker, editor or chapter reader
```

`--short` takes a chapter list (`13`, `13-20`, `13,15`) or a part (`III`, `IV`, `V`, or the
start of its title, `quantum`). Chapters of the list without a plan in `work/chNN/` are left out
with a note; `--plan FILE` supplies a plan for a chapter that has none yet (copied into the
sandbox's `chapter_plans/`, never into `work/`). A chapter without `src/chNN_opener.tex` in
`book/` gets a stub opener in the sandbox, marked `% STUB`.

The sandbox is still a full copy of `book/` (every chapter's source stays there for reading), but:

- `src/book_body.tex` holds the front matter, the semester and part pages of the listed chapters,
  the listed chapters and the back matter. A part that is left out becomes
  `\addtocounter{part}{1}`, so Part III stays Part III; parts and the semester page that
  `book/src/book_body.tex` does not list yet come from the table in `make_sandbox.py`
  (spec/formatting.md §1: III 13–20, IV 21–24, V 25–27).
- Chapter numbers come from each opener (`\chapteropener{13}...` sets the counter), and
  equation, figure, table, Example, Derivation, Practice and Challenge counters restart with each
  chapter, so every number inside the short book is the full book's number.
- `short_book.json` lists the chapters; `chapter_files.py` then writes only those chapters and
  only their solutions (rerunning it in the sandbox keeps the book short).
- `build_figures.ps1` runs only the listed chapters' compute scripts and TikZ figures.
- `src/short_refs.tex` (input first in `book_body.tex`) holds the outside labels.

## Outside references in each edition

The book uses only `\ref` (2,484 times), also inside `\practicegroup` and the print
`\solution`; no `\eqref`, `\cref`, `\autoref` or `\pageref`. `make_sandbox.py` reads every
`\newlabel` of `book/book_print.aux` (the last full print build; 953 labels today) and writes
`\opchemextlabel{label}{number}` for each label the short book does not define itself (labels
are found as `\label`, `\practiceitem` and `\challengeitem` arguments in the short book's own
files). `short_refs.tex` then wraps `\ref`:

- **Print (LuaLaTeX):** `\NewCommandCopy` keeps the original `\ref`; the new one prints the
  outside number as plain text, without `\hyperlink` or a Link structure element. A label the
  short book defines (`r@label` from its own .aux) always wins, so a label that moves into the
  short book cannot print a stale number after the second run.
- **HTML (LaTeXML):** the same file. LaTeXML has no .aux, so it cannot read `\newlabel` lines;
  the wrapper (`\let` copy of LaTeXML's `\ref` constructor, chosen when `\opchemdividerlist`,
  defined only in `opchemhtml.sty.ltxml`, exists) prints the number as plain text. Labels of
  the short book go through LaTeXML's own `\ref` and stay links.

One label file serves both editions, so no heading-and-label stubs were needed. The numbers in
both editions are the print build's; the test below shows the HTML edition numbers the same
items the same way.

## Test (sandbox `sandboxes/shorttest_ch13_1114`)

Chapter 13 from a test plan (four sections from `outline/part3_quantum.md`, section labels made
up for the test; not a real plan), 13.1 marked own, 13.2–13.4 placeholders. A test paragraph in
13.1 referenced nine labels; it has been removed again.

| Label | Full book (aux, and full HTML) | Short print | Short HTML |
| --- | --- | --- | --- |
| sec-ch01-ideal | 1.1 | 1.1 | 1.1 |
| eq-ch02-wrev | 2.4 (Ch2.S2) | 2.4 | 2.4 |
| fig-ch10-rat-loglog | 10.2 (Ch10.S1) | 10.2 | 10.2 |
| tab-ch00-uni-constants | 0.2 (Ch0.S1) | 0.2 | 0.2 |
| ex-ch07-act-cacl2 | 7.5 (calcium chloride) | 7.5 | 7.5 |
| der-ch04-car-eta | 4.3 (Carnot efficiency) | 4.3 | 4.3 |
| prc-ch05-gib-boil | P5.3 | P5.3 | P5.3 |
| chl-ch09-cel-beaker | C9.1 | C9.1 | C9.1 |
| sec-ch13-waves (inside) | — | 13.1, linked | 13.1 (same page) |

- Print: Part III, Chapter 13, Sections 13.1–13.4; no undefined reference; the page's only link
  annotation is the internal one. veraPDF: `PASS ...\shorttest_ch13_1114\book_print.pdf ua2`.
  11 pages.
- HTML: no missing labels; axe 26 pages, 104 runs, **0 violations**. Two front-matter pages
  (index.html, Chx1.html) are wider than 320 px (long URLs and the title on the copyright page,
  the authors page); the chapter pages are not.

**Build times** (same loaded machine, 2026-11-14 evening): short print **0.4 minutes** (three
LuaLaTeX runs, makeindex and veraPDF), short HTML **1.6 minutes** (1.7 in a first run beside
the print build). Full-book sandbox: print 25–50 minutes (51 minutes for the 240-page test of
2026-11-13), HTML about 30 minutes. A short book of a real chapter grows with its pages: as a
rough guide from the full build, about 10 seconds per page for print.

## Limits

- `book/book_print.aux` must come from a full print build of the current `book/src`. The script
  warns about labels in `book/src` that the aux file lacks (stale build). After a chapter merge
  that renumbers anything, rebuild `book/` in full and make new short sandboxes.
- Outside references are plain numbers: no link in either edition, and the HTML edition has no
  page to link to. Page numbers of the short book start at the semester page; `\pageref` is not
  used in the book.
- A chapter whose sections are all placeholders but one own section needs a `\keyidea` before
  its first build, or `\chaptersummary` stops on an empty list ("perhaps a missing \item"). Full
  sandboxes behave the same.
- The contents, index and image credits of a short book are the short book's (credits list every
  registry image; that is text only).
- Two problems are in the current front matter, not the short-book machinery, and will appear in
  the next full HTML build too: LaTeXML reports `color 'garnet' is undefined` (and `gold`) in
  `frontmatter_title.tex` and `frontmatter_authors.tex` (the colors are defined only in
  `opchem-print.sty`), and the two pages above overflow at 320 px.
- Labels with the same name in an outside chapter and the short book: print takes the short
  book's; HTML would take the outside number. Label names carry the chapter (`-chNN-`), so this
  should not happen.

## The book map

`python -I tools/book_map.py` writes `work/book_map.md` from `book/src` (default; another book
tree can be given as the argument). Regenerate it at every chapter merge, after the full print
build (the numbers come from `book/book_print.aux`). It lists, for every chapter in
`src/book_body.tex` with real sections and every section that is not a placeholder, in book
order: number, title, label; Key idea; subsections; each numbered equation with number, label
and short LaTeX; figures and tables with the first sentence of the caption; Examples and
Derivations (number, label, title), Quick examples, Math notes and misconceptions (first
sentence), In practice and A look back (title), Try it; defined terms (`\term`, `\opchemterm`);
the registry entries the section's script names (species, materials, kinetics, nuclides,
history; one-letter species only when read as `species("C", ...)`); and the counts of practice
items and challenges. In short forms `#` is a computed value and a `\ref` prints its number.
Today: 49 sections, 1,024 lines (110 KB). Checked by hand against Sections 2.3 and 10.1 (every
labeled equation, figure, table, box and term present, numbers equal to the aux file's).
