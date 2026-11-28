# Book-level fixes before the full build (2026-11-15)

You are the book-level build engineer of an open, accessible undergraduate physical chemistry textbook
(LaTeX source; print = LuaLaTeX with tagging, PDF/UA-2; HTML = LaTeXML + post-processing). ROOT =
.. Read ROOT\CLAUDE.md, ROOT\spec\formatting.md and
ROOT\spec\figures_and_accessibility.md first (in full). Never edit spec\ or agents\. Never type a data
number by hand. US English in everything you write.

## Where to work

1. Make a test sandbox: copy ROOT\sandboxes\s212 to ROOT\sandboxes\b01 (a short book of Part IV that
   holds character tables, a figure*, examples, practice sets, and Chapter 21's opener). Also look at
   ROOT\sandboxes\s241 (Table 24.1 with math headers) and ROOT\sandboxes\s221 if you need test material,
   but copy, never edit, those (other agents may still be using s221: do not touch it at all; copy its
   files only if it has an editor_log.md in ROOT\work\ch22\22-01, otherwise use other sandboxes).
2. Develop and test each fix in b01 (print: b01\build_print.ps1; HTML: b01\build_html.ps1; never pipe a
   build script into Select-Object -First; run long builds in the background and wait for them).
3. When a fix works in b01, apply the same change to the book's own infrastructure files in ROOT\book:
   opchem-print.sty, book_print.tex, book_html.tex, postprocess_html.py, opchem.css, the figure setup
   (find where TikZ/matplotlib fonts are set: ROOT\book\figures\src, ROOT\book\compute) and
   ROOT\tools\si_comma_check.py. Do NOT edit any section source in ROOT\book\src (chNN_SS*.tex) and do
   not build ROOT\book itself (the orchestrator merges Part IV and runs the full build). Book files may
   have CRLF line endings: keep each file's line endings as they are.
4. Do not commit; the orchestrator commits. Use only uniquely named files (prefix b01_) in your scratch
   folder.

## The fixes (in this order; skip one only if it proves impossible, and say why)

1. **Print table header rows tagged TH.** Every table with a header row (booktabs \toprule ... \midrule)
   is tagged with TD cells, except the constants page (book_print.tex \opchemconstantstable uses
   \tagpdfsetup{table/header-rows={1}}). Make header rows TH book-wide (for example in the table or
   tabular setup in opchem-print.sty), without breaking tables that have no header row (data cards,
   layout tabulars, minipages). Verify with veraPDF (ua2 PASS) and a structure dump (for example
   ROOT\tools or a short pikepdf/pdfminer script) that TH cells appear in b01's character tables.
2. **HTML: header cells holding only math.** A th that holds only math fails axe empty-table-header
   (21.1, 21.2 worked around it with text headers). In postprocess_html.py give such th cells an accessible
   text (for example a visually hidden span with the math's alttext), so headers can be math again.
   Also: italic math in table headers renders upright through opchem.css (21.2 B2, 24.1): fix the CSS so
   math keeps its own style in headers. Species labels in the first column of character tables should be
   row headers (th scope="row") in HTML (21.2 B7), if this can be done generally and safely.
3. **Commas inside plain math.** Values >= 10,000 stored with a thousands comma (\val keys) and used inside
   plain math ($...\val{key}...$ or equation environments, not \SI) print as "27, 000" in the PDF and split
   in MathML. Extend ROOT\tools\si_comma_check.py to report these too (keep its old checks and its usage).
   Run it on ROOT\book and on every Part IV final (ROOT\work\ch2[1-4]\*\final, which has src\ and
   compute\out\) and list every hit in your report (file:line key value). Do not edit section sources.
   Also propose (and implement if it is clean) a book-level remedy: for example \val printing such values
   with {,} inside math, so the existing sources print right without edits. Test it in print and HTML.
4. **Wide figures.** (a) A \figimagewide command for figure* (21.1 set \columnwidth to 0.8\textwidth as
   a stopgap; 21.1's flow chart is 465.43 bp wide): the image at its natural width up to \textwidth.
   (b) In HTML, figure* images are capped at 30rem by CSS, so flow-chart labels are about 5 px at 320 px:
   let wide figures use the full content width (and stay inside 320 px without page overflow).
5. **Example titles and practice headings at a column foot.** Every \begin{example}{...}\label{...} can
   leave the title alone at a column foot or split a two-line title (24.3); practice headings can be left
   alone at a column foot because the \label in \practiceitem creates a break (24.3 B1). Fix in the
   environments (keep the title with the first lines; a label that does not create a breakpoint).
6. **Commas after inline math wrap to the next line in HTML** (21.1 B8): in postprocess_html.py keep a
   comma or period that directly follows a math element on the same line (a no-break wrapper).
7. **\term with an index sort key** (24.3 B4: "g-value" sorts among symbols): an optional sort-key argument
   for \term, in print and HTML, without changing existing uses.
8. **Greek nu in figures reads as "v"** (22.1 Fig 1 via the TikZ font setup; 24.3 and 22.2 axis labels
   in Arial): find the book-wide figure font setup and make a nu that reads as nu (math italic nu in
   TikZ; for matplotlib, mathtext or a font with a distinct nu). Report which figures would change; do
   not regenerate figures in ROOT\book.
9. **Chapter opener Sections list** justified with very wide gaps (22.1 B6): set it ragged right in the
   opener macro.
10. **Data card overflow**: the beta-carotene source line (PhotochemCAD) overflows in the data
   collections; fix in the datacard/datasource macros or CSS (look at ROOT\book\src\data.tex and
   compute\make_data.py; test in a copy).

## Checks before you report

b01 print: veraPDF ua2 PASS (command in CLAUDE.md), no new overfull boxes; b01 HTML: headless axe over
every page (copy ROOT\tools\axe\axe.min.js into b01\html, run node ROOT\tools\axe\headless_axe.mjs
http://localhost:8770/sandboxes/b01/html/index.html ROOT\tools\axe\audit_all.js <scratch>\b01_axe.json,
then remove axe.min.js; a local server on port 8770 serves ROOT; if it is not running, start
`python -m http.server 8770` in ROOT in the background and stop it afterward), 0 violations, no page
wider than 320 px. Never end your turn while a background command is still running.

## Report (under 400 words)

Per fix: done / partly / not done, the files changed in ROOT\book and ROOT\tools, and how you verified
it. The full comma-hit list goes into ROOT\work\booklevel_comma_hits.md (not into the report).
