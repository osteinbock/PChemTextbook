# Formatting rules

Version 0.1 (2026-11-11). Draft for the editor-in-chief's approval on sprint days 1–2.
**Source format: LaTeX** (decided 2026-11-11; replaces the earlier Quarto plan).

**One source, two outputs.**
- **Print/PDF edition:** LuaLaTeX (MiKTeX) with LaTeX's tagging, producing PDF 2.0 declared
  PDF/UA-2 with every equation tagged as MathML. Reference:
  `design_samples/sample3/sample3_tagged.tex`. Never print the PDF from HTML in a browser.
- **HTML edition** (the fully accessible edition): generated from the same LaTeX with
  LaTeXML (as arXiv does), then audited with axe-core. Target look and accessibility:
  `design_samples/sample2/sample.html` (passed axe-core WCAG 2.0–2.2 A/AA).

**Book-level build** (working example: `design_samples/book_test/`, two chapters, both semester
dividers, two parts, contents, solutions and index; PDF/UA-2 PASS and zero axe violations on all
20 HTML pages at 320 px and desktop width, 2026-11-11):
- `src/book_body.tex` holds the order of the book (front matter, semesters, parts, chapters,
  back matter); `book_print.tex` + `opchem-print.sty` and `book_html.tex` +
  `opchemhtml.sty.ltxml` are the two wrappers. `build_print.ps1` runs lualatex, makeindex,
  lualatex twice and veraPDF; `build_html.ps1` runs LaTeXML with `--splitat=section` (one page
  per section) and `postprocess_html.py` over every page.
- With tagging on, the LaTeX kernel implements `\chapter` and `\part` with heading templates:
  style them with `\EditInstance{heading}{chapter}{…}`, never by redefining
  `\@makechapterhead`. A `tcolorbox` inside a heading leaves untagged content and fails
  PDF/UA-2; draw the chapter band with `\colorbox`.
- The chapter opener spans both columns as `\twocolumn[{\chapter{…} opener box}]`. Semester
  and part pages are headings at the same level (semester pages are `\part*`), with the
  outer-edge color strip drawn in the `shipout/background` hook.
- **Computed values reach the text only through `\val{key}`.** Each compute script writes
  `compute/out/<chNN_SS>.tex` with `\opchemsetval{key}{value}` lines (already rounded); the
  chapter file `\input`s it, and the text writes `\SI{\val{mb-vmp-300}}{\metre\per\second}`.
  An unknown key stops the print build. Data come from `registry/data.json` (with sources);
  `build_figures.ps1` runs all compute scripts and builds every figure. Tested 2026-11-11.
- Numbered boxes step their counter with tcolorbox's `code=` key. Using `before upper=` for
  that silently removes the box title (it replaces "attach title to upper").
- Practice items and challenges are their own blocks in the HTML edition (`opchempcitem` in
  `opchemhtml.sty.ltxml`, id = the item's label), because LaTeXML attaches a `\hypertarget` or
  `\label` to the enclosing heading; solutions link to the item, and `\ref` prints its number
  (2026-11-12).
- In the HTML edition `\backmatter` starts a "Back matter" part; otherwise LaTeXML nests the
  solutions and the index inside the last part.
- `\mainmatter` and `\backmatter` start on a right-hand page, so the page after the contents
  may be blank in print. That is standard for a printed book.

**File architecture of a single page** (working example: `design_samples/sample3/`):
- `body.tex`: the content. It uses only the book's semantic commands (`\chapteropener`,
  `\term`, `\step`, `\figimage{file}{alt}`, `\tablefont`, `\tablenote`, the box environments).
- `print.tex`: print preamble defining those commands for LuaLaTeX; `\input{body}`.
- `html.tex` + `opchemhtml.sty.ltxml`: LaTeXML wrapper and binding mapping the same commands to
  HTML elements with CSS classes; `postprocess_html.py` and `opchem.css` finish the page;
  `build_html.ps1` runs the whole HTML build.
- Never put output-specific code in a body file.

**LaTeXML constraints:** load siunitx with `per-mode=reciprocal` and `\DeclareSIUnit\litre{L}`
in the HTML wrapper; do not load babel there; in `.ltxml` bindings never use a `font=`
attribute (it crashes LaTeXML's final pass): use a class and CSS.

**Equations must reflow at 320 px (WCAG 1.4.10):** split long inline chains at relation
signs into separate math pieces (`$a=b$ ${}=c$`); set any display that would exceed about
300 px on a phone as aligned lines (`align*`).

**Tagging constraints for the LaTeX source** (current state of LaTeX's tagging code):
- The preamble starts with
  `\DocumentMetadata{lang=en-US, pdfversion=2.0, pdfstandard=ua-2, tagging=on, tagging-setup={math/setup=mathml-SE}}`.
- Do not use `titlesec` (style headings with `\@startsection`), the `caption` package
  (style captions through `\fnum@figure`, `\fnum@table` and the kernel hook
  `cmd/@makecaption/before`), or `polyglossia` (use `babel`).
- Define colors immediately after `\usepackage{xcolor}`, before any package uses them.
- Every `\includegraphics` carries its alt text: `\includegraphics[alt={…}]{…}`.
- Build with `lualatex` twice; `tectonic` builds only untagged drafts.
- Check every new package against the LaTeX tagging project's compatibility list before
  adding it.

## 1. Structure and numbering

| Level | Numbering | Example |
| --- | --- | --- |
| Part | Roman numeral | Part II Kinetics |
| Chapter | 1–24, numbered through the whole book | Chapter 10 Rate laws and mechanisms |
| Section (unit of work, 4–6 pages) | chapter.section | 10.3 Integrated rate laws |
| Subsection | unnumbered heading | Second-order reactions |
| Equation, figure, table | chapter.n, each type counted separately | Eq. 10.7, Figure 10.2, Table 10.1 |
| Worked example, derivation | chapter.n, each type counted separately | Example 10.2, Derivation 10.1 |
| Practice item, challenge | P/C chapter.n | P10.4, C10.2 |

**Book structure** (decided 2026-11-11; target about 590 printed pages, raised from 550 for full solutions, then about 525 once the full solutions moved to a companion PDF and the HTML edition, 2026-11-15; chapter list and page
budgets in the plan doc):

1. **Front matter** (roman page numbers, about 10 pages): copyright and license page (CC BY 4.0,
   ownership, AI-use statement); foreword and how to use this book (box types, print and HTML
   editions, accessibility features, the one statement on data sources); contents; contributors;
   **one page of constants** right after the contents (OS, 2026-11-15), generated from the
   registry in two columns: the exact or CODATA value (the seven SI defining constants marked
   exact; the others at full CODATA precision with their relative standard uncertainty) and the
   value as this book prints it (four figures), plus the combinations students use (RT and
   k<sub>B</sub>T at 298.15 K, F, 1 eV in kJ mol⁻¹, E<sub>h</sub> in eV).
2. **Semester 1 divider page**: white page with a full-height garnet strip, 0.35 in wide, on the
   outer edge (a thumb tab in the printed book), a short garnet accent bar and a 40 pt garnet
   title, "Semester 1", with its parts and
   chapters listed (Chapter 0 Foundations, Part I Thermodynamics, Part II Kinetics).
3. **Introduction**, Chapter 0 "Foundations" (about 13 pages; `outline/part0_foundations.md`):
   units, constants and the size of things; functions, derivatives and integrals; estimates and
   approximations.
4. **Part I Thermodynamics** (Chapters 1–9) and **Part II Kinetics** (10–12).
5. **Semester 2 divider page**, the same design (part pages use it too, with a gold strip and
   bar; never a full-color page, which wastes ink in print), listing Part III Quantum mechanics (13–20),
   Part IV Spectroscopy (21–24) and Part V Statistical mechanics (25–27).
6. **Parts III–V.** Kinetics treats transition-state theory qualitatively; the quantitative
   treatment is Chapter 27.

The semester dividers are a build setting, like the order of the parts: a department that teaches
quantum first, or on a quarter system, regroups or drops them. In the HTML edition each divider
is a landing page listing its chapters, and the semester appears as a level in the navigation.
In the tagged PDF the divider title is a real heading one level above the chapter titles.
7. **Back matter:** data collections (generated from `registry/data.json`, each table with its
   sources), solutions to all practice items and challenges (§10), image credits (generated from
   `registry/images.json`; CC BY images require the credit), index. The data collections (OS,
   2026-11-15) are organized **by substance**: one compact card per molecule or element with
   every value the book uses, its source and the sections that use it; then a few comparison
   tables where comparing is the point (formation enthalpies and entropies, standard potentials,
   diatomic constants, ionization energies). Character tables stay in Section 21.2, where they
   are used (OS, 2026-11-21). The HTML edition also offers the
   whole registry as CSV and JSON, with sources. There is no glossary
   and no mathematics appendix: terms are found through the index, and Chapter 0 is the math
   refresher.

The index's core entries are generated: `\term{…}`, used where a key term is defined, also
creates its index entry. Add `\index{…}` only for important places that `\term` does not mark.

Headings use sentence case ("Integrated rate laws", not "Integrated Rate Laws").

## 2. Files

- One body file per section: `src/ch10/10-03-integrated-rate-laws.tex`.
- Chapter opener: `10-00-opener.tex`; chapter closing material (checklists, practice and challenges):
  `10-99-review.tex`.
- One compute script per section: `compute/ch10/10_03.py`. It writes every number, table
  value, figure and answer the section uses.
- Labels are lowercase with hyphens, never colons (a colon breaks the HTML anchor), and start
  with the type and chapter: `eq-ch10-first-order`, `prc-ch10-half-life` for practice items and `chl-ch10-…` for challenges (worked examples are `ex-`),
  `fig-ch10-half-life`, `tbl-ch10-rate-constants`, `sec-ch10-integrated`.

## 3. Chapter anatomy

1. **Opener** (`\chapteropener{n}{title}{why it matters}{before you start}`):
   - title band (chapter number in gold, title centered on the number's height);
   - **Why it matters**: 2–3 sentences on why the chapter is worth learning, with a concrete
     hook and a number where possible;
   - **Sections**: a short list of the chapter's numbered sections, generated from the section
     headings (print: written to the .aux file and read back on the next LaTeX run; HTML:
     built by `postprocess_html.py`, each entry a link);
   - **Before you start**: prerequisites as references to earlier sections ("partial
     derivatives, Section 0.3"), not prose.
2. **Sections** in order (§4).
3. **Chapter end:**
   - **Chapter summary**: one bullet per section, generated from the sections' Key ideas
     (`\chaptersummary`), so it cannot drift from the text;
   - **Practice and challenges**, grouped by section, practicing the chapter's math inside
     chemical questions (no fixed number of math-skill items; see §10), and two conceptual
     items per chapter (§10); solutions in the back matter.

There is no list of key equations: it invites memorizing instead of understanding. There is no
"Sources and further reading" section either (`style_guide.md` §10).

## 4. Section anatomy

1. Numbered heading.
2. **Key idea** directly under the heading (`\keyidea{…}`): one sentence of at most about
   30 words, the single thing to remember. Highlighted with a run-in label, not boxed. It also
   feeds the chapter summary.
3. A lead paragraph that states what the section establishes. Not an announcement
   ("In this section we will…").
4. Body: unnumbered subsections, equations, figures, tables, boxes (§5) and MATH notes (§5a),
   following the order in `style_guide.md` §5.
5. No summary at the end of a section.

## 5. Box types

These names are fixed. Do not use names from commercial texts (see `CLAUDE.md` rule 4).

| Box | LaTeX | Numbered | Contents | Rule |
| --- | --- | --- | --- | --- |
| Derivation | `\begin{derivation}{title}` | yes | Full derivation of a key result | Every step shown and checked symbolically; elementary steps name their rule; may be skipped on a first reading without losing the thread |
| Worked example | `\begin{example}{title}` | yes | Problem, **Method**, **Answer**, **Your turn** (answer in brackets), via `\step{…}`; always a little vertical space above Your turn, in both editions | All numbers from the compute script |
| Quick example | `\begin{quick}` | no | 2–5 lines plugging numbers into one equation | Values from the registry |
| Common misconception | `\begin{misconception}` | no | The wrong idea in italics, worded so it is recognizable at a glance as the wrong idea (for example "Some students expect that …" or "It is tempting to think that …"; never "Many students"; vary the opener within a chapter), then why it is wrong | Written or approved by a part editor |
| In practice | `\begin{practice}{title}` | no | A real application with a number attached; title printed as "In practice:" plus the title | Sources go to the registry; numbers from the compute script; defined in both style files (OS, 2026-11-12) |
| A look back | `\begin{lookback}{title}` | no | History; the home for occasional historical images | Image license rules in `figures_and_accessibility.md` §1a; at most about one per chapter |
| Try it (HTML only) | `\begin{tryit}` | no | Interactive figure or runnable Python | Static equivalent and text description required |

- At most about four boxes per section; never two of the same type back to back; at least one
  Worked example in any section that introduces a quantitative relation.
- A box title is printed as the label, a colon and the title ("Example 10.2: …", "Derivation
  10.1: …", "In practice: …", "A look back: …"), in both editions, with a no-break space after
  the colon so the label never ends a line alone (OS, 2026-11-21).
- Box colors are the garnet-and-gold scheme in §11. The HTML theme uses the same colors, and
  box titles are real headings (h3) in HTML.
- Boxes are light: thin rules, pale or no fill (sample 3). Quick examples never split
  across columns or pages; every other box (derivations, worked examples, misconceptions, In
  practice, A look back, Math notes) may break, because an unbreakable box taller than the
  space left jumps ahead and leaves a hole under `\raggedbottom`. A broken box never leaves its
  title alone or with a single line. The chapter opener box has clear space
  below it before the two-column text.
- In print, figures and tables float to the top or bottom of a column, near their first
  reference.

## 5a. MATH notes: mathematics in the flow of the text

Mathematics is an active, integral part of the text, never parked in boxes. Many students
have not retained their calculus (see `style_guide.md` §5a), so when a step relies on a
technique, the text explains it on the spot in a MATH note (`\begin{mathnote} … \end{mathnote}`):

- one to four sentences, in the same paragraph flow, exactly where the technique is needed;
- marked by a small garnet run-in label "MATH" (real text, so screen readers announce it) and a
  thin gold rule beside it; no background, no frame, no title;
- used at the first use of a technique **in each chapter**, including elementary ones:
  ∫dx/x = ln x, rules for logarithms and exponentials, the chain rule, partial derivatives,
  exact differentials, series expansions, complex numbers;
- never a detour: if a technique needs more than four sentences, it belongs in Chapter 0, with
  a cross-reference.

## 6. Equations

- Display equations use `equation` (numbered, with `\label{eq-…}`) when referenced later or
  central to the chapter; otherwise `\[ … \]` or `align*`.
- Number only equations that are referenced later.
- A display that is broken over lines only so that it reflows on a phone is written as `eqchain`
  (or `eqchain*`), with `\eqbreak` at each break: one line in print, aligned lines in the HTML
  edition. A chain whose lines are separate steps the reader should see stays an aligned display
  (OS, 2026-11-22).
- A display equation is part of the sentence: punctuate it, and define its symbols right after
  it ("where a and b are…").
- In running text, refer to equations as "Eq. 1.7" (`Eq.~\ref{eq-…}`). Never start a sentence
  with a cross-reference.
- Typography: quantity symbols italic (*p*, *T*, *V*); units, descriptive subscripts and labels
  upright (`V_\mathrm{m}`, `T_\mathrm{c}`, `\Delta_\mathrm{r}H`); upright d, e and i for the
  differential, Euler's number and the imaginary unit (`\mathrm{d}`, `\mathrm{e}`, `\mathrm{i}`).
- In inline math, a denominator of more than one symbol is grouped: 1/(*πT*<sub>2</sub>),
  *E*<sub>a</sub>/(*RT*), never 1/*πT*<sub>2</sub> (ISO 80000-2; MathML reads *a*/*bc* as
  (*a*/*b*)*c*; OS, 2026-11-21).
- In a mechanism display, step labels follow the reaction in a second aligned column, as the
  plain numbers the prose uses ("step 1"): A + M ⇌ A\* + M (1, −1); a remark joins with a
  comma, "(1, −1), fast" (OS, 2026-11-21).
- No equations as images, ever.

## 7. Numbers and units

- SI units and those IUPAC accepts. Defaults:
  - pressure in **bar** (Pa in derivations; atm and Torr only when explaining conversions);
  - temperature in **K** (°C only for everyday conditions, with K alongside);
  - energy in J or kJ, molar quantities in kJ mol⁻¹;
  - volume in **L** and mL for laboratory amounts, m³ in derivations;
  - concentration in mol L⁻¹ (M only in the solutions chapter, after it is defined).
- Write units with negative exponents in text and equations: J K⁻¹ mol⁻¹, not J/(K·mol).
  Quantity calculus is the exception, in table headings and axis labels: *p*/bar,
  *V*<sub>m</sub>/(L mol⁻¹).
- Units with exponents are written in math mode so screen readers read them correctly:
  `$-285.8\ \mathrm{kJ\,mol^{-1}}$`. Units without exponents can be plain text with a
  non-breaking space: `298 K`, `1 bar`.
- A space separates a number from its unit (3.2 K). Percent is written with the sign and no
  space (5%).
- Decimal point; in prose, four-digit numbers stay ungrouped (1000) and commas group thousands
  from 10,000 (12,400) (OS, 2026-11-21). Scientific notation in math mode:
  `$6.022\times10^{23}\ \mathrm{mol^{-1}}$`.
- Ranges use an en dash without spaces: 10–15 K. Negative values use a true minus sign
  (math mode), not a hyphen.
- Significant figures follow from the inputs; the compute script rounds, and the text
  never re-rounds by hand. An input written with trailing zeros, such as 300 K or 300 s, counts
  as three significant figures (OS, 2026-11-11).
- Formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and
  tables (water's Δ<sub>f</sub>*H*° as −285.8 kJ/mol), with more digits only where a calculation
  needs them, and the text says so where it happens (OS, 2026-11-13).
- A converted temperature keeps the decimal places of its input: 20.0 °C becomes 293.2 K,
  25 °C becomes 298 K. Write 298.15 K only where the exact standard temperature is meant
  (OS, 2026-11-12); elsewhere write room temperature (298 K) or 25 °C (OS, 2026-11-21).
- Computed values are carried at full precision in the scripts and rounded once, for printing;
  a printed value is never fed back into a later calculation. In running prose a result shows the
  significant figures its inputs justify, but at most three unless the argument needs more (a
  small difference of large numbers, a spectroscopic constant, a comparison at the fourth digit);
  tables, data cards, Method lines and solutions keep the full justified precision
  (OS, 2026-11-21).

## 8. Tables

- Caption above the table, numbered, and its first sentence states the point.
- Tables are set in the serif body font (TeX Gyre Termes) at small size, in print and HTML.
  Never sans-serif: header symbols such as *T*<sub>c</sub>/K are serif math, and a sans
  table mixes two typefaces in one row.
- Column headings use quantity calculus with units: *T*<sub>c</sub>/K, *B*/(cm³ mol⁻¹).
- No vertical rules; three horizontal rules (top, below the header, bottom).
- Numbers aligned on the decimal point in print; consistent precision within a column. The
  HTML edition right-aligns numeric cells and accepts unaligned decimals, because LaTeXML drops
  siunitx decimal alignment (`postprocess_html.py` marks numeric cells; OS, 2026-11-12).
- No source footnote under the table: data sources are recorded in `registry/data.json` and
  printed with the data collections in the back matter. A note under a table is only for
  content, such as how derived values were calculated.
- Every table has a marked header row (for screen readers). Avoid merged cells; never use
  a table for layout.
- At most about 8 columns in the print edition.

## 9. Cross-references

| Item | Written as | LaTeX |
| --- | --- | --- |
| Figure | Figure 3.2 | `Figure~\ref{fig-ch03-…}` |
| Table | Table 3.1 | `Table~\ref{tab-ch03-…}` |
| Equation | Eq. 3.5 | `Eq.~\ref{eq-ch03-…}` |
| Section | Section 3.4 | `Section~\ref{sec-ch03-…}` |
| Example, derivation | Example 3.2, Derivation 3.1 | `Example~\ref{ex-ch03-…}`, `Derivation~\ref{der-ch03-…}` |
| Practice item, challenge | P3.4, C3.2 | `\ref{prc-ch03-…}`, `\ref{chl-ch03-…}` (prints the number in both editions, since 2026-11-12) |

## 10. Practice, challenges and solutions

- Practice items (P) and challenges (C) are listed at the end of the chapter under the heading
  "Practice and challenges", grouped under the section they belong to (`\practiceitem` and
  `\challengeitem`; renamed from Exercises (E) and Problems (P) by OS, 2026-11-12, because that
  pair is Atkins's).
- **Every practice item and challenge has a full worked solution, public in both editions**
  (decided 2026-11-11). There is no separate instructor-only manual. Where they appear (OS,
  2026-11-15): the print book's back matter has **answers only** ("Answers", grouped by chapter:
  the final value with units, or a one-line result, marked `\answer{…}` at the end of each
  solution); the **full worked solutions** are a free companion PDF built from the same sources
  (a build setting of `book_print.tex`); in the **HTML** edition each item carries two
  collapsible lines under it, "Show answer" and "Show solution". Until every solution has its
  `\answer`, the print build keeps the full solutions in the back matter. Version 2 defers the
  answers-only edition: print keeps the full solutions, and in the HTML each item links forward
  to its solution (OS, 2026-11-21).
- Each item has an ID matching its function in the compute script (`P10_4()`); the numbers in
  the solution come from that function, so question, solution and answer cannot disagree.
- A solution follows the Worked-example pattern in brief: the method in a sentence, the steps
  with every number from the script, the answer with units and justified significant figures.
- Solutions are never printed next to the question. (The pilot chapter put answers next to
  the question; that changes.)
- Practice items and challenges train the math the section uses inside chemical questions (for example,
  integrating d*p*/*p* for an isothermal expansion), as the text integrates math into its flow.
  There is no fixed number of math-skill items; a "(Math skill)" label is used only where it
  really helps the reader (OS, 2026-11-12).
- Each chapter has two **conceptual practice items**, answered in words (OS, 2026-11-21). Each
  comes first in the practice group of its section and has a written answer of at most about
  60 words instead of a computed one (no script function); it is written and checked like a
  Common misconception box. Every conceptual item carries the label "(Concept)" at the start of
  its text (OS, 2026-11-22); never "Discussion questions" (`CLAUDE.md` rule 4).

## 11. Page design (print edition)

Reference design: `design_samples/sample_garnet_gold.tex` (adopted 2026-11-11). Layout and
fonts follow the real-gases pilot. Colors give a gentle hint of FSU's garnet and gold
(https://brand.fsu.edu/web/colors); FSU's brand-usage rules do not bind the book.
Accessibility decides every color choice. Colors live in one theme file so that other
institutions can swap them.

- US letter (8.5 × 11 in), two columns, margins of about 0.7 in.
- Body: TeX Gyre Termes, 10 pt; headings and box titles: TeX Gyre Heros; math: TeX Gyre Termes Math,
  except the Greek ν (U+03BD, U+1D708), taken from STIX Two Math so that it never reads as an
  italic v, in print, in the HTML CSS and in the figures (OS, 2026-11-21).
  The fonts are embedded in every output (HTML via `@font-face`, PDF by the build); never rely
  on fonts installed on the reader's or the builder's system. (A system fallback to Cambria
  Math is what gave sample 2 its heavy fraction bars.)
- Leading: 1.2 (10 pt type on 12 pt lines). Paragraph spacing about 0.45 em.
- Ragged-bottom pages (`\raggedbottom`): columns end naturally instead of stretching vertical
  space when a box or float moves to the next page.
- Generous space around non-text elements (print values; HTML scales them):
  figures 1.6 em above and 1.4 em below, caption 0.7 em under the figure; boxes 1.4 em above
  and below; display equations 0.9 em; tables 1.0 em above; section headings 1.6 em above.
- Inline fractions written with a slash have no space around the slash: *RT*/*p*, not
  *RT* / *p* (MathML: `<mo lspace="0" rspace="0">/</mo>`).
- Chapter opener: a full-width garnet title band with the chapter number in gold, the title
  in white and a gold rule beneath; the section list; the three opener fields in a gold-tinted box.
- Running heads: chapter number and title on the left, page number on the right, in garnet,
  over a gold rule.
- Figure and table captions: label in Heros bold garnet, caption text at small size (9 pt), like
  boxes and tables (OS, 2026-11-13).
- Contents page (proposal for OS, 2026-11-13): semester and part lines in Heros bold garnet, a
  part line with the word in full ("Part I Thermodynamics"); chapter lines in serif bold garnet,
  number, title and page number; section lines in the body color. The HTML contents list uses
  the same colors and fonts.

### Colors

| Name | Hex | FSU name |
| --- | --- | --- |
| garnet | #782F40 | Garnet |
| gold | #CEB888 | Gold |
| goldA | #DACAA6 | Gold +1 Canvas |
| goldB | #E7DCC4 | Gold +2 Canvas |
| goldC | #F3EDE1 | Gold +3 Canvas |
| slate | #2C2A29 | Slate |
| slateB | #565554 | Neutral +2 Slate |
| offwhite | #F4F4F4 | White |

| Element | Color |
| --- | --- |
| Body text | slate |
| Headings, key terms, box titles, caption labels, running heads | garnet |
| Chapter band | garnet background, gold number, white title, gold rule |
| Opener fields | goldC background, gold left bar, garnet labels |
| Derivation | offwhite background, 1.2 pt slateB left rule |
| Worked example | goldC background, 0.8 pt garnet rules above and below |
| Quick example | white background, 1.5 pt gold left rule, title run in |
| Common misconception | white background, 2 pt garnet left rule |
| In practice | goldC background, 2 pt garnet left bar |
| Try it | goldC background, garnet left bar (to be confirmed in a sample) |
| Checklists in the chapter review | goldC background, garnet rule above |

**Contrast rule.** Gold on white is about 1.9:1, so gold is never used for text, thin lines
or anything a reader must see to understand the content; it is only for fills, bars and rules.
Garnet on white (about 9:1), slate on any gold tint, and gold text on garnet (about 4.8:1)
all pass WCAG AA.

The HTML edition is single-column and reflows on phones; it uses the same colors.
