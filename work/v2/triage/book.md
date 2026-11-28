# Triage: whole book and items reaching several chapters

Triage agent for the front matter, back matter and book-wide group, 2026-11-21. Items from
`work/v2/reviews/book.md`, read with `work/v2/reviews/gpt_general.md` in full (top-30 list, coordinated edits,
material to preserve, author decisions). Counts per chapter are grep counts over the v1 sources in `book/src/` (all
`chNN_*.tex` files, comments removed). They are listed in the section "Book-wide passes" below, where the column
letters (A–R) are defined. Counts are screens for the chapter editors, not lists of errors. Each pattern catches
some correct uses.

| ID | where | claim (≤ 20 words, your paraphrase) | verdict | reason (≤ 40 words) | broad check | files | size | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OS [013] | whole book, chapter and section titles | Make the Oxford comma consistent in body text and titles; then a separate second pass over the book. | change | `style_guide.md` §7 already requires the serial comma, and v1 mixes both forms. Apply it in one pass, then a second pass by a separate agent, as asked. | Column A: single-word lists 99 with and at least 109 without. Titles: 9 to add, 2 two-item commas to remove (list in pass 1) | all `chNN_*.tex`, `chNN_opener.tex`, `outline/*.md` titles | M | 0 |
| OS [015] | P10.13 and all practice and challenge labels | Labels like "P10.13" touch or overlap their text; widen the gap everywhere, compactly. | change | Confirmed in the macro: a fixed 2.4 em label box (`opchem-print.sty:298–305`) is narrower than a six-character bold label. Size the hang from the widest label in the book plus about 0.4 em, or from each label's own width. | Column C: 747 of 922 labels have 5 or more characters, and 272 have 6. Same fix as PC-030 (ch19) | `opchem-print.sty`; check `opchem.css` (`itemnum`) | S | +0.5 |
| OS [016] | "In practice" box titles (p. 251) and all titled boxes | Put a colon between the box type and its title ("In practice: Warm bodies …"), once approved. | discuss | A house-style and rule-file change (`formatting.md` §5) that OS asked to approve. The HTML already prints "In practice: …" and "A look back: …" (`book_html.tex:62–63`); print uses an en space (`opchem-print.sty:426–436`). | Column D: 102 examples, 44 derivations, 47 In practice, 8 A look back | `opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `spec/formatting.md` §5 | S | 0 |
| OS [017] | all recurring titled box headings | Extend the separator rule to all comparable boxes; no stranded label or punctuation at a line end. | same as OS [016] | Folded into the OS [016] options. The no-break join of label and title is part of the recommendation. | (see OS [016]) | | | |
| OS [028] | Chapter 1 opener; all 28 "Why it matters" fields | "Fails by a factor of two" lacks a basis; review every opener for accuracy and link to its chapter. | change | Confirmed: the chapter's own example, CO₂ at 320 K and 125 bar, has Z = 0.316, about a factor of three (`ch01_03`, keys `s13-co2-*`). Replace it with that number through `\val`, then review all 28 fields. | Ch01 and ch02 openers are orchestrator texts never rewritten by a chapter editor (header comments); ch25–27 had no chapter stage. OS's opener comments [033] (ch02), [068] (ch13), [136] (ch25) are in those chapter files | `ch01_opener.tex`; all `chNN_opener.tex` after review | M | 0 |
| OS [069] | Eq. 13.1 (p. 244) and elsewhere | ν and v look alike; how do other books handle it? | discuss | A font or notation decision for the whole book. The Termes math ν resembles italic v. Other texts use the same two symbols and rely on a font whose ν is clearly Greek. Options in `discuss_book.md`. | 10 section files use frequency ν and italic v together (pass 7); Eq. 13.1 is `v=\lambda/T=\lambda\nu` (`ch13_01.tex:110–112`) | `opchem-print.sty` (math font range), `opchem.css`, figure scripts | M | 0 |
| OS [077] | ħ, first seen by OS on p. 257 | Check that ħ is defined and say how to read it. | change | ħ is defined in §13.2 as the reduced Planck constant (`ch13_02.tex:363–368`) but nowhere says how to say it. Add "(read "h-bar")" there. Write it as h/(2π): inline "h/2π" groups wrongly in MathML (PC-707). | Column L: 745 uses, first in each of Chapters 13–24 listed in pass 6; inline `h/2\pi` 10 times (ch13 3, ch14 1, ch15 2, ch16 2, ch17 1, ch22 1). Same request for N! in ch25 (OS [138]) | `ch13_02.tex`; the 10 `h/2\pi` sites | S | 0 |
| OS [103] | whole book (e.g., p. 324) | Find a rule for more commas after introductory expressions ("At n = 100, the electron …"). | discuss | OS asks for a rule, which goes into `style_guide.md` §7. Proposed wording and options in `discuss_book.md`. The Oxford-comma half is OS [013]. | Column B: 249 sentences open with a phrase ending in inline math and no comma (190 in section files) | `spec/style_guide.md` §7; all `chNN_*.tex` | M | 0 |
| OS [147] | whole book | Six-figure numbers in prose disrupt reading; "room temperature" may read better than 298.15 K. Discuss. | discuss | OS asks to discuss. It changes `formatting.md` §7 and interacts with PC-031's guard digits. Joint options in `discuss_book.md`. | Columns N and O: "298.15" 178 times in section prose; 502 numbers with 5 or more significant figures, 98 with 6 or more | `spec/formatting.md` §7; section files and compute scripts | M | 0 |
| OS [153] | Practice and challenges | [removed] | discuss | It needs a decision on a check that v1 never ran. What v1 did and the options are in `discuss_book.md`. | 657 practice items and 265 challenges; `agents/writer.md:49` and `agents/checker_style.md:16–19` hold the rules | (a check script or agent; no book file unless a hit) | M | 0 |
| PC-031 | ≈155 named results in 25 chapters | Scripts round intermediates before the final step; carry guard digits and round once at display. | discuss | The diagnosis holds: e.g. `ch05_03.py:279–284` rounds two terms before adding them (printed 32.1; PC-031 gives 32.2 unrounded). The fix is a book-wide precision policy that interacts with OS [147]. Joint options in `discuss_book.md`. | Column P: sites named in the item per chapter (ch07 17, ch10 14, ch25 12, ch15 11 …). The item lists the script lines for each | `book/compute/chNN/*.py`, regenerated `compute/out/`, affected solutions | L | 0 |
| PC-069 | §7.2, §§8.1–8.4, §10.1, §26.2, P7.9 | Gas-only mixtures use y_B, against `notation.md` §3 (x_B everywhere except a liquid with its vapor). | change | Confirmed. OS set the rule on 2026-11-13. §8.4 even cites the equation that defines x_B (`eq-ch01-ide-molefrac`) while writing y_B (`ch08_04.tex:33`). Use x for gas-only mixtures; keep y in T–x–y passages. Coordinate with OS [055] (ch07). | Per-file counts in pass 9 (154 uses in 28 files); keep §7.4's T–x–y uses (24); ch02_04 and ch04_04 use y as a plot coordinate (not a mole fraction) | `ch07_02*`, `ch07_05*`, `ch08_0[1-4]*`, `ch10_01*`, `ch10_03`, `ch26_0[12]*`, `ch05_04*`; Fig. 7.2 script, alt text and long description | M | 0 |
| PC-078 | PDF page labels, cover | The cover and its blank verso share page labels 1 and 2 with the Semester 1 divider. | change | Confirmed: both pages are shipped before `\frontmatter` (`book_print.tex:78–81`) with arabic numbering. Give them their own labels (e.g. "Cover", "Cover verso"). | Only those two pages | `book_print.tex` | S | 0 |
| PC-205 | Table D.2; gas and water cards | Labels say 298 K where the registry states 298.15 K; D.2 rounds without saying so. | change | Confirmed: 30 of 31 registry keys named "298K" carry "T = 298.15 K" in their conditions. The generator reads the key name; read the condition. Add D.1's sentence ("the cards give the registry values …") to D.2. | 31 card rows print `\SI{298}{\kelvin}` (C_p, C_V, viscosity, conductivity, transport series); Table 2.2, Fig. 12.1, Ex. 26.1 already say 298.15 K | `book/compute/make_data.py` (`label`, `heat_capacity_table`) | S | 0 |
| PC-335 | Table 1.4, Ex. 22.2, P23.2, §24.1, Data titles | Isotope prescripts sit on empty bases; formulas are split between text and math, so MathML detaches scripts. | change | Confirmed in the source patterns. OS decided on 2026-11-15 to have one `\isotope` macro book-wide (`work/part4_queue_2026-11-15.md`); it was never built. Build it, probe LaTeXML and the PDF MathML first, then replace by script. | Column F: 450 isotope prescripts, 51 with a second isotope directly after an element (ch22 48); column G: 116 text+math formulas; plus all 146 card titles and the D-table formulas (generated) | `opchem-print.sty`, `opchemhtml.sty.ltxml`, `book_html.tex`; all chapters in columns F–G; `make_data.py` (`formula`) | L | 0 |
| PC-428 | short box tails in §§7.4, 10.2, 15.3, 25.4 | One-line box tails start a new column or page. | change | Real, but the rebuild moves every break. So no rewording now. Add "no box ends with a single line at the top of a column or page" to the final layout check, and reword only tails that persist. | All breakable boxes (column D plus 101 misconceptions and 177 Math notes) | (layout check; local rewording only where needed) | S | 0 |
| PC-432 | 9 example and derivation destinations | Links land a page before the visible box title. | change | The destination is set by `\refstepcounter` in `code=` (`opchem-print.sty:422–429`), before the box may break to the next page. Anchor the label at the title fragment, then check all 146 targets. | Column D: 102 examples and 44 derivations | `opchem-print.sty` | S | 0 |
| PC-738 | Ex. 23.1 and five solutions | Page breaks split short calculations, e.g. "4.037 ×" / "10²² m⁻²". | change | TeX may break inline math after a binary ×. Make the mantissa and power unbreakable book-wide (one macro: `\times` followed by `\nobreak` in inline math, or `\num{}`), test MathML, and add short-calculation breaks to the layout check. | Column J: 2,062 `\times 10^` in the sources | `opchem-print.sty`; layout check | M | 0 |
| PC-813 | HTML math grouping (§§14.1, 17.2, 25.3, 26.2–26.3, 27.2; §8.3 reactions) | Squares attach to a closing bar, powers sit on empty bases, and reactions are split across math units. | change | The cited LaTeXML trees are wrong structure, not style. Probe the four bar forms and the reaction form in LaTeXML once, then fix by script. | Column H: 201 squared magnitudes (ch14 108); column I: 6 math units that start with an arrow; Table D.3's 25 generated reactions | ch14–ch27 files in columns H–I; `make_data.py` (`reaction`) | M | 0 |
| PC-845 | HTML operator application (§14.1 and others) | Ĥψ and f′(x) are encoded as multiplication (U+2062), not application. | no change | The print and visual HTML are right, and the difference is one invisible operator character. Rewriting every operator use (`\operatorname` also changes spacing) is out of proportion before the screen-reader sample of `figures_and_accessibility.md` §8 shows a spoken problem. | 46 hat-operator applications (ch14 39) | — | — | 0 |
| PC-878 | four line-broken compound names (Debye–Hückel …) | Literal PDF search fails where a name breaks at its en dash. | no change | Breaking at an en dash is ordinary typesetting, and every rebuild moves the breaks, so pinning four places would not hold. The HTML edition and the index give exact lookup. | 196 en-dash compound names in prose (ch20 45, ch11 26, ch07 22) | — | — | 0 |

## Chapter notes

- **Material to preserve** (`gpt_general.md`): §4.2's three expansion routes and Example 4.4; §10.3's N₂O₄
  consistency check (a wording model for EOS comparisons); Figs. 13.12–13.13, 14.6–14.7 and 25.6; P23.18 and the
  P14.7 solution. The editors of these sections should know that these passages are cited as models.
- **Author decisions named in `gpt_general.md`.** PC-001 (DOI, HTML URL, code license) is OS [003] in `discuss_fm.md`.
  PC-042 (Table 20.4) and PC-105 (Fig. 8.4) are triaged by the ch20 and ch08 groups.
- **Open queue items with a book-wide reach.** `work/os_queue.md` item 13 (write E_a/(RT) in inline math) is part of
  pass 11 (326 slash denominators `/RT` or `/k_BT` in all sources). Item 16 (° for plane angles, against
  `notation.md` §1) is still open; it is not raised by either review, so it is listed only. In
  `work/part4_queue_2026-11-15.md`, the isotope macro (OS decision 2026-11-15) is PC-335, and "Greek ν in figure text
  reads as v" (six matplotlib figures) is part of OS [069]. The rest: the HTML math-only table header workaround,
  `\term` without an index sort key, and the per-element 320 px overflow check before the final audit. The last one
  is needed for NEW-bm-8 and for Section 26.3.
- No NEW-book error was found beyond those recorded in `fm.md` and `bm.md`.

## Book-wide passes

Coordinated edits that span chapters, from `gpt_general.md` ("Coordinate edits that reach multiple chapters" and
the later checkpoints), the book items above and OS's comments in the chapter files. Each pass has one owner. The
chapter editors apply it with the same rule, and the counts below show where to look. "Pending" means the rule
waits for OS's answer in a discuss file.

### Per-chapter counts (v1 sources, all `chNN_*.tex` files of the chapter)

Column definitions (regular expressions over the LaTeX source, comments removed):
- A: lists of single-word items "w, w, and w" / "w, w and w" in prose. Lower bound for missing serial commas.
- B: a sentence that opens with At/In/For/With/Near/Below/Above/Under/After/Before/Over/From/On/Beyond/Without/Between,
  ends its opening phrase in inline math, and runs on without a comma ("For $l=0$ the …").
- C: practice and challenge labels with 5+ / 6 characters (from the item counts).
- D: titled boxes. Worked examples / derivations / In practice / A look back.
- F: isotope prescripts `^{n}\mathrm{X}` / a second isotope right after an element (`\mathrm{X}^{n}\mathrm{Y}`).
- G: formulas split as text plus a math subscript (`H$_2$`).
- H: squared magnitudes `|…|^2` (also `\right|^`, `\rvert^`).
- I: math units that start with a reaction arrow.
- J: `\times 10^` (scientific notation that can break after ×).
- K: inline slash with a two-factor denominator (`/RT`, `/k_\mathrm{B}T`, `/2m`, `/2\pi`, `/hc`, `/zF`, …).
- L: `\hbar`.
- N: "298.15" in the prose of section files (after `\val` substitution).
- O: numbers with 5+ / 6+ significant figures in the prose of section files (after `\val` substitution).
- P: results named in PC-031 (examples, practice, challenges, Quick examples).
- Q: figure / table floats.
- R: line breaks `\\` inside displayed equations.

| Ch | A serial/no serial | B intro-math no comma | C labels 5+/6 chars | D Ex/Der/InP/ALB | F isotope prescripts/adjacent | G text+math formulas | H abs-square | I arrow-start math | J times10^ | K slash 2-factor denominators | L hbar | N 298.15 in prose | O 5+/6+ s.f. in prose | P PC-031 sites | Q figures/tables | R display line breaks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00 | 3/2 | 7 | 8/0 | 3/0/2/1 | 0/0 | 0 | 0 | 0 | 80 | 3 | 0 | 3 | 8/2 | 7 | 4/2 | 40 |
| 01 | 8/1 | 16 | 13/0 | 4/3/0/0 | 0/0 | 6 | 0 | 0 | 47 | 25 | 0 | 1 | 19/2 | 4 | 10/4 | 25 |
| 02 | 8/4 | 9 | 20/0 | 5/4/0/0 | 0/0 | 5 | 0 | 0 | 0 | 0 | 0 | 4 | 6/0 | 2 | 9/4 | 44 |
| 03 | 3/1 | 6 | 11/0 | 4/2/1/0 | 0/0 | 38 | 0 | 0 | 5 | 0 | 0 | 21 | 36/3 | 2 | 5/3 | 35 |
| 04 | 5/7 | 5 | 20/0 | 4/4/1/0 | 0/0 | 0 | 0 | 0 | 36 | 1 | 0 | 12 | 28/0 | 5 | 8/2 | 39 |
| 05 | 6/2 | 11 | 18/0 | 4/4/2/0 | 0/0 | 11 | 0 | 0 | 10 | 31 | 0 | 30 | 35/0 | 5 | 4/2 | 36 |
| 06 | 8/11 | 5 | 18/0 | 4/2/3/0 | 0/0 | 0 | 0 | 0 | 32 | 6 | 0 | 8 | 67/12 | 8 | 9/3 | 16 |
| 07 | 5/5 | 9 | 28/0 | 5/4/5/0 | 0/0 | 0 | 0 | 0 | 37 | 3 | 0 | 9 | 38/7 | 17 | 10/1 | 44 |
| 08 | 5/2 | 10 | 16/0 | 4/1/2/0 | 0/0 | 8 | 0 | 0 | 120 | 24 | 0 | 27 | 34/5 | 9 | 5/3 | 52 |
| 09 | 6/1 | 4 | 13/0 | 3/2/3/0 | 0/0 | 0 | 0 | 0 | 38 | 9 | 0 | 20 | 22/0 | 6 | 3/1 | 39 |
| 10 | 1/1 | 12 | 49/31 | 5/2/4/0 | 3/0 | 0 | 0 | 3 | 250 | 15 | 0 | 1 | 3/0 | 14 | 10/3 | 63 |
| 11 | 0/6 | 8 | 30/12 | 3/2/2/0 | 0/0 | 3 | 0 | 3 | 125 | 52 | 0 | 3 | 7/2 | 6 | 7/3 | 36 |
| 12 | 2/1 | 4 | 22/7 | 2/2/2/0 | 6/0 | 0 | 0 | 0 | 105 | 8 | 0 | 7 | 10/1 | 1 | 4/1 | 33 |
| 13 | 2/7 | 5 | 40/22 | 4/1/2/1 | 0/0 | 0 | 0 | 0 | 187 | 33 | 10 | 5 | 15/4 | 4 | 13/2 | 29 |
| 14 | 2/6 | 1 | 38/20 | 4/2/0/1 | 0/0 | 0 | 108 | 0 | 103 | 52 | 261 | 0 | 2/0 | 1 | 7/1 | 38 |
| 15 | 0/5 | 11 | 29/11 | 3/1/1/0 | 14/2 | 5 | 26 | 0 | 120 | 31 | 87 | 0 | 0/0 | 11 | 7/3 | 37 |
| 16 | 7/3 | 11 | 30/12 | 3/1/1/0 | 13/1 | 1 | 23 | 0 | 79 | 64 | 230 | 0 | 5/4 | 0 | 6/1 | 58 |
| 17 | 2/1 | 19 | 29/11 | 3/1/1/1 | 74/0 | 0 | 11 | 0 | 70 | 6 | 79 | 0 | 21/10 | 3 | 8/4 | 34 |
| 18 | 1/9 | 9 | 37/19 | 4/1/1/0 | 124/0 | 0 | 28 | 0 | 7 | 3 | 35 | 0 | 16/2 | 0 | 6/3 | 25 |
| 19 | 5/1 | 14 | 38/20 | 4/1/0/0 | 0/0 | 15 | 0 | 0 | 26 | 1 | 1 | 4 | 26/4 | 5 | 8/4 | 69 |
| 20 | 2/6 | 10 | 37/19 | 4/0/2/0 | 0/0 | 4 | 2 | 0 | 4 | 0 | 0 | 2 | 13/3 | 3 | 7/7 | 35 |
| 21 | 1/1 | 8 | 26/8 | 3/0/1/0 | 0/0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 0 | 4/4 | 49 |
| 22 | 1/11 | 13 | 45/27 | 5/1/4/0 | 78/48 | 4 | 1 | 0 | 90 | 58 | 9 | 0 | 32/19 | 6 | 9/5 | 40 |
| 23 | 6/2 | 7 | 31/14 | 3/0/2/0 | 4/0 | 0 | 2 | 0 | 163 | 7 | 11 | 1 | 9/2 | 3 | 7/1 | 13 |
| 24 | 2/1 | 7 | 27/11 | 3/0/2/1 | 85/0 | 0 | 0 | 0 | 97 | 20 | 22 | 2 | 3/0 | 5 | 6/2 | 9 |
| 25 | 4/3 | 20 | 33/16 | 4/1/2/1 | 14/0 | 4 | 0 | 0 | 77 | 48 | 0 | 6 | 12/5 | 12 | 10/2 | 35 |
| 26 | 4/6 | 4 | 24/9 | 3/1/1/1 | 27/0 | 0 | 0 | 0 | 80 | 29 | 0 | 12 | 34/10 | 9 | 5/1 | 31 |
| 27 | 0/3 | 4 | 17/3 | 2/1/0/1 | 8/0 | 6 | 0 | 0 | 74 | 37 | 0 | 0 | 1/1 | 7 | 3/1 | 19 |
| all | 99/109 | 249 | 747/272 | 102/44/47/8 | 450/51 | 116 | 201 | 6 | 2062 | 566 | 745 | 178 | 502/98 | 155 | 194/73 | 1023 |

### The passes

1. **Serial comma in prose, titles and box titles** (OS [013], OS [022] in ch15, OS [103] first half; rule
   `style_guide.md` §7). Status: change. Owner: one book-wide copyedit agent, then a second pass by a separate
   agent (OS [013]). Counts: column A. Titles to give a serial comma: "Units, constants and the size of things"
   (`ch00_01`); "Functions, derivatives and integrals in physical chemistry" (`ch00_02`); "Systems, work and heat"
   (`ch02_01`); "Collisions, catalysts and feedback" (Chapter 11); "Diffusion, viscosity and heat flow" (Chapter 12);
   "Waves: wavelength, frequency and speed" (`ch13_01`); "Wavefunctions, operators and measurement" (Chapter 14);
   "Confinement, tunneling and vibration" (Chapter 15); "Pulsed NMR, MRI and EPR" (`ch24_03`). Two-item commas to
   remove: "Boxes in more dimensions, and tunneling" (`ch15_02`, OS [022]) and the subsection "Two walls, and a wave
   that must vanish at both" (`ch15_01`). Example titles with two clauses ("How stiff is the bond in HCl, and how
   far …") are correct and stay. Ripple: the contents, running heads, the opener's section list, the HTML
   navigation, `outline/*.md`, and chapter titles referenced in the paper.
2. **Comma after an introductory phrase** (OS [103]). Status: pending (`discuss_book.md`). Owner: the same copyedit
   agent, in the same pass as 1 once OS approves the rule. Counts: column B (heaviest in ch25 20, ch17 19, ch01 16).
3. **Box-title separator** (OS [016], OS [017]). Status: pending. Owner: one macro change in
   `opchem-print.sty:426–436` and `book_html.tex:62–63` / `opchemhtml.sty.ltxml:70–79`, then a render check of long
   titles in narrow boxes. No source file changes. Counts: column D (201 titled boxes).
4. **Practice and challenge label width** (OS [015], PC-030 in ch19). Status: change. Owner: one macro change
   (`opchem-print.sty:298–305`), then a check of the longest labels (P10.35, C22.14) and the hanging indent.
   Counts: column C.
5. **Chapter openers: "Why it matters"** (OS [028]; also OS [033] ch02, [068] ch13, [136] ch25). Status: change.
   Owner: one reader for all 28 openers, then the chapter editors. Rule: every claim and number in the field is
   delivered by the chapter and comes through `\val` (`formatting.md` §3; `voice_textbook.md` §6.4). Never edited
   by a chapter editor: ch01 and ch02 (orchestrator texts) and ch25–27 (no Part V chapter stage). The ch25 "Before
   you start" field is prose ("We use …"), while `formatting.md` §3 asks for references; check the Part V fields for
   this too.
6. **How to say a symbol at its definition** (OS [077] ħ, OS [138] N!). Status: change. Owner: ch13 and ch25
   editors. ħ is defined once, at `ch13_02.tex:363–368`; first uses in later chapters: `ch14_01:12`, `ch15_01:40`,
   `ch16_01:6`, `ch17_01:46`, `ch18_01:68`, `ch19_02:62`, `ch22_01:432`, `ch23_01:218`, `ch24_01:29`. They need no
   new definition. Counts: column L.
7. **ν against v** (OS [069]; the figure font issue in `part4_queue`). Status: pending. Owner: one font change, plus
   the six matplotlib figures the queue names. Sections where frequency ν and italic v meet: `ch13_01`, `ch13_02`,
   `ch15_01`, `ch15_03`, `ch22_01`, `ch22_03`, `ch23_01`, `ch25_02`, `ch26_03`, `ch27_01`.
8. **Precision in prose and guard digits** (OS [147], PC-031). Status: pending, one joint decision. Owner: the
   chapter editors with their compute scripts. Counts: columns N, O, P. PC-031's text gives the script line for
   each site.
9. **Gas-only mole fractions as x_B** (PC-069; OS [055] in ch07; `notation.md` §3). Status: change. Owner: ch07,
   ch08, ch10 and ch26 editors. Uses of y_B per file: `ch07_02` 24 (practice 2, solutions 13); `ch07_05` 1
   (practice 1, solutions 1); `ch08_01` 8 (practice 3, solutions 16); `ch08_02` 8 (practice 1, solutions 7);
   `ch08_04` 20 (solutions 7); `ch10_01` 2 (solutions 3); `ch10_03` 1; `ch26_01` solutions 1; `ch26_02` 1;
   `ch05_04` 1 (solutions 1). Keep: `ch07_04` 17 (practice 3, solutions 4), which is liquid with vapor. Not mole
   fractions: `ch02_04` (7 in three files) and `ch04_04` (1), where y is a coordinate. Ripple: Fig. 7.2 axis label,
   alt text and long description (ch07_02 script); P7.9(c) "with x written for y"; §26.2's cross-reference.
10. **Chemical formulas and isotopes as one unit** (PC-335; OS decision 2026-11-15 on one `\isotope` macro). Status:
    change. Owner: one macro and probe (book level), then a scripted replacement checked per chapter, and the Data
    generator for card titles and table formulas. Counts: columns F and G.
11. **MathML grouping in shared LaTeX** (PC-707 [ch24 group, error], PC-212 [ch00 group], PC-813, PC-814 [ch08
    group], `work/os_queue.md` item 13). Status: change for the cited sites. Owner: one probe of the LaTeXML forms,
    then the chapter editors by script. Counts: column K (inline two-factor denominators; 326 of them are `/RT` or
    `/k_BT` in all sources), column H (squared magnitudes), column I (reactions starting a math unit), the 10 inline
    `h/2\pi`, and Table D.3's generated reactions.
12. **Operator application** (PC-845). Status: no change now. Revisit only if the screen-reader sample
    (`figures_and_accessibility.md` §8) shows a spoken problem.
13. **Scientific notation kept whole** (PC-738). Status: change. Owner: one macro (book level) and the final layout
    check. Counts: column J.
14. **Print navigation and tagging, one change each in the style files** (PC-002 contents and outline, PC-363 float
    tag order [ch00 group], PC-432 box destinations, PC-078 cover labels, PC-003 PDF title, PC-225 forward links).
    Status: change. Owner: one build agent, before the chapter edits are merged, so that every later build checks
    them. Counts: columns D and Q (272 numbered floats, 146 numbered boxes, 922 items).
15. **Display-equation line breaks** (OS [067] ch12, [092] ch15, [101] ch17, [140] ch25; PC-738). Status: change
    for the cited displays. OS [092] asks for a check of every display for avoidable breaks. Owner: the chapter
    editors, with the print build. Rule to apply: break a display only where one line would not fit the print
    column or a 320 px screen (`formatting.md`, "Equations must reflow at 320 px"), and never move a single factor
    or a column break into a display. Counts: column R (1,023 line breaks in displays; ch19 69, ch10 63, ch16 58,
    ch08 52).
16. **Inline-math, number and cross-reference density** (OS [125] ch22, [133] ch24, [142] and [145] ch25, [160] ch02;
    [128] ch23, [131] ch24). Status: change at the cited places; elsewhere a screen. Inline math per 1,000 words
    (median 68 over 101 sections): highest in `ch02_03` 108, `ch05_02` 102, `ch17_02` 99, `ch16_02` 98, `ch18_04` 98,
    `ch09_02` 97, `ch10_04` 95, `ch24_01` 94, `ch08_04` 93. Cross-references per 1,000 words (median 12.1):
    `ch05_02` 20.9, `ch05_03` 20.8, `ch22_03` 20.3, `ch26_02` 19.6, `ch25_03` 18.1, `ch10_04` 17.7, `ch08_01` 17.6,
    `ch24_01` 17.6. Rule (`voice_textbook.md` §1.5): one or two numbers per claim; dense numbers go into a table.
17. **Measured, reference-EOS and model values named for what they are** (PC-005 [ch01 group, reaching ch01, ch05,
    ch06, ch07 and Data]; PC-040–PC-042 and PC-180 [ch18–ch20]; PC-063 [ch24]; PC-361's Example 23.3 wording stays).
    Status: per chapter group. Screen: "measured" in figure captions, 115 times (ch22 13, ch19 12, ch06 9, ch10 8).
18. **Conditions carried into later uses** (`gpt_general.md`, "Which state or model applies" and "What students can
    carry"): PC-009 (ch05), PC-089 (ch06 with §1.4), PC-090 (ch06 with ch03), PC-084 (ch05), PC-049 (ch10), PC-060
    and PC-064 (ch11), PC-061 and PC-124 (ch12), PC-157 (ch15 with C25.5), PC-403 (ch25 with §2.3), PC-433 and
    PC-102 (ch08), PC-006 (ch25), PC-007 and PC-645 (ch27 with the §11.1 preview), PC-070 (ch10 with ch27), PC-668
    (ch10). Status: per chapter group. The owner edits its passage, and the editor of each touched chapter checks
    the wording that refers to it. `gpt_general.md` notes that several high-impact errors are summaries, captions or
    solutions that repeat a sound calculation with a broader rule. So each owner also greps its chapter summary
    (built from Key ideas) and its solutions for the same statement.
19. **Exercise progression** (PC-213, PC-214, PC-215, PC-216, PC-223). Status: per chapter group (ch10, ch06,
    ch07, ch05, ch27).
20. **Data appendix labels and sources** (NEW-bm-1 with PC-205, PC-206–PC-210, PC-356–PC-362, PC-823–PC-826, PC-866–
    PC-868). Status: change. Owner: one agent on `make_data.py` and the registry. It touches no chapter file except
    `ch08_03.tex:162` (PC-358) and the Fig. 26.5 CSV (PC-362).
21. **Final layout check after the rebuild** (PC-428 tails, PC-738 split calculations, OS [123] ch22 box split, OS
    [062] ch08 reaction break, NEW-bm-8 320 px overflow). Status: change. Owner: the build checker with
    `tools/column_gaps.py` and the per-element 320 px check.
22. **Originality screen of the exercises** (OS [153]) and **conceptual questions** (OS [151]). Status: pending.

Counts: change 12, no change 2, discuss 6, same-as 1; pages +0.5; sizes S 7, M 9, L 2
