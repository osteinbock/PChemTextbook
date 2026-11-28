# Print style changes, 2026-11-13

## Captions at 9 pt (approved by OS, 2026-11-13)
- `book/opchem-print.sty`: `\AddToHook{cmd/@makecaption/before}{\small}` after `\fnum@table`.
  The tagging code defines `\@makecaption` at begin document and calls this hook inside the
  caption's group, so the Caption structure is untouched (no caption package, no redefinition).
- Measured on p. 10: caption text 9.0 pt (Termes), label 8.3 pt (Heros at scale 0.92).
- Structure tree after the build: 86 Caption elements (63 Figure, 23 Table).

## Table of contents (proposal for OS, 2026-11-13)
- `book/opchem-print.sty`: `\l@part` and `\l@chapter` redefined after the tagging code's own
  versions for the book class (latex-lab-toc), with every contentsline hook kept:
  - semester and part lines (both `\l@part`): Heros bold, `\large`, garnet, title and page number;
    a local `\numberline` prints "Part I" + `\enspace` (the number keeps its number hooks);
  - chapter lines: serif bold, garnet number, title and page number;
  - section lines unchanged. Link color set locally with `\hypersetup{linkcolor=garnet}`.
- Garnet #782F40 on white: 9.2:1 (WCAG AA and AAA for normal text).
- HTML: the contents list and navigation show semesters and parts (`li.ltx_tocentry_part`), so
  `book/opchem.css` gives part entries Heros bold garnet and chapter entries serif bold garnet;
  copied to `book/html/opchem.css` (checked in the browser: computed colors and fonts as
  intended). The HTML part tag still reads "I", not "Part I" (that would need a postprocess
  change and an HTML build).

## Build and checks
- `build_print.ps1` (2026-11-13, about 40 min): veraPDF
  `PASS book\book_print.pdf ua2`.
- Column gaps (`tools/column_gaps.py`), before: p. 48 L 12.8%. After: p. 46 L 12.5%
  ("per CH2 group. For other molecules the error"), p. 48 L 12.8%. The new gap comes from the
  shorter captions moving a float.
- Renders (110 dpi): `toc_page1.png` (contents, p. i), `caption_page.png` (p. 10, Figure 1.4 and
  Table 1.2).
- `spec/formatting.md` (§11 and the tagging constraints) and `spec/CHANGELOG.md` updated.
