# Pipeline fix: exercise and problem anchors in the HTML edition (2026-11-12)

Sandbox: `sandboxes/p01`. Files changed: `book_html.tex`, `opchemhtml.sty.ltxml`.
Print files (`opchem-print.sty`, `book_print.tex`) are unchanged.

## Cause

`\exercise` and `\problem` in `book_html.tex` set `\hypertarget{label}{}` in front of the item.
LaTeXML's `\hypertarget` places its `ltx:anchor` at the nearest allowed insertion point, which was
the "Section N.S" paragraph heading made by `\exgroup`. In the built pages every exercise
anchor of a group sat inside that `<h2>` (nested, unclosed `<a>` elements), so all 134 solution
links landed on the group heading. The items had no `labels` attribute, so `\ref{exr-...}` could
not resolve and printed "LABEL:exr-...". The items' own paragraphs had no id.

## Change

`opchemhtml.sty.ltxml`, new environment after `\opchemnum`:

```perl
DefEnvironment('{opchemexitem}{} Semiverbatim',
  "<ltx:theorem class='exitem' xml:id='#id' labels='#labels'>#tags"
  . "<ltx:text class='exnum'>#number</ltx:text> #body</ltx:theorem>",
  properties => sub { my ($stomach, $ctr, $label) = @_;
    $ctr = ToString($ctr); $label = ToString($label);
    my %p = RefStepCounter($ctr);
    $p{number} = Digest(T_CS('\the' . $ctr));
    $p{id}     = CleanID($label);
    $p{labels} = CleanLabel($label);
    return %p; });
```

`book_html.tex`, before:

```latex
\newcommand{\exercise}[2]{\par\refstepcounter{exercise}%
  \expandafter\xdef\csname opchemex@#1\endcsname{\theexercise}%
  \hypertarget{#1}{}\opchemnum{\theexercise}#2\par}
```

after (the same for `\problem` with counter `problem`):

```latex
\newcommand{\exercise}[2]{\par\begin{opchemexitem}{exercise}{#1}#2\end{opchemexitem}%
  \expandafter\xdef\csname opchemex@#1\endcsname{\theexercise}}
```

`ltx:theorem` is used because `ltx:para` takes no `labels` or `tags` (LaTeXML schema), and the
numbered boxes already use it the same way. The HTML item is now
`<div id="exr-..." class="ltx_theorem exitem"><div class="ltx_para"><p>
<span class="exnum">E1.2</span> ...`, with no new CSS needed. `\solution` is unchanged: its
`\hyperlink{label}` now resolves to the item on its page.

## Tests

- HTML build: 28 warnings, all "No image processing module found for image sizing", as
  before; no errors.
- Fragment links (scratch checker over all 64 pages): 979 links, 0 unresolved. Exercise and
  problem links: 134, all land on the item's own block (class `exitem`) whose number equals
  the link text (before: 134 of 134 landed on the group heading).
- `\ref` test (temporary, in a scratch copy of the sandbox only, line added to `ch01_02.tex`):
  HTML printed "E1.7", "P1.3" and "E1.1", each linking to `Ch1.Sx2.html#exr-...`.
  Print: `\ref` already worked (the print style sets `\label` after `\refstepcounter`); the
  PDF printed "E1.7", "P1.3", "E1.1". The test line exists only in the scratch copy.
- Whole-site comparison against the baseline build, after removing ids, fragments, link
  titles, the empty anchors and the new wrapper divs: 0 of 64 pages differ.
- Print build in the sandbox: built, veraPDF PDF/UA-2 PASS.
- axe-core over 15 pages (exercises and solutions pages, Ch5.S4), at 320 and 1000 px, details
  closed and open (60 runs): 0 violations, no overflow at 320 px.
