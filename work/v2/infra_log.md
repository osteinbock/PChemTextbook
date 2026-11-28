# Version 2 book-level infrastructure: log (2026-11-21/22)

Engineer: the book-level engineer for version 2 (Opus 5.5, high effort), in the sandbox `sandboxes/v2infra` (front
matter, Chapters 2, 13, 22 and 24, back matter, copied from `book/`) and `tools/`. Two helper agents (Opus 5.5): one
built `tools/v2_reflow_check.py` (item 10), one wrote the curated data-card labels in `compute/make_data.py` (item 11).
Nothing is committed and `book/` is untouched. Rule files are unchanged; the rule texts for D22, D26 and D30 are the
rule-file agent's.

**Test chain.** Print: `build_print.ps1` (LuaLaTeX three times, makeindex, veraPDF 1.30.4 `--flavour ua2`). HTML:
`build_html.ps1` (LaTeXML 0.8.8 and `postprocess_html.py`), then axe-core 4.14 through `tools/axe/headless_axe.mjs`
with `audit_all.js` (320 px and 1000 px, details closed and open), and `tools/v2_reflow_check.py`. Each macro was first
tried in small probe documents in both editions (`probe_print.tex`, `probe_d49.tex`, `probe_ch02.tex`,
`probe_body.tex` with `probe_html.ps1`). These probe files are test scaffolding and are not for merging.

## Final builds of the sandbox (2026-11-22, 00:10 ET)

- **Print:** veraPDF **PASS** (PDF/UA-2). No undefined references. The two duplicate `page.1`/`page.2` destination
  warnings of v1 are gone. The build has 140 pages; the v1 files built in the same sandbox have 134 (see Pages below).
  It took 36 minutes because the machine was shared with other agents' builds; the baseline took 12.
- **HTML:** 59 pages, axe **0 violations** in 236 runs.
- **Reflow:** `v2_reflow_check.py` finds 2 pages wider than 320 px. Both causes are in chapter sources that are listed
  under item 10: Eq. 22.3 in `ch22_01.tex:315`, and the inline chain in `ch02_04_solutions.tex:94`. It also lists 25
  OK-SCROLL elements, which are focusable scroll regions.
- **Pages:** +6 in the short book. **Data +5:** the curated labels average 40 characters against 30 in v1 (card titles
  are unchanged), and a card never breaks. Widening the Quantity column, 0.30 to 0.37, cut the wrapping but not the
  page count. **Chapter 2 +1:** the practice and challenge label column is wider. Over the full book this projects to
  about +5 (Data, the same in every build) plus about +1 to +2 (labels), against the triage's +0.5. **Question for
  OS**, because the +10 warning line is close.

## Items

### 1. `\isotope{A}{X}` (PC-335, OS decision 2026-11-15): done, tested in both editions

- **Usage:** `\isotope{35}{Cl}` works in text or math: `\isotope{13}{C} NMR`, `$\mathrm{H}\isotope{35}{Cl}$`,
  `$\isotope{16}{O}_2$`, `$\isotope{12}{C}\isotope{16}{O}$`. No pair form is needed, because each isotope is its own
  group. A subscript after it (O₂) goes on the isotope atom.
- **Print:** the macro typesets `{}^{A}\mathrm{X}` as a luamml-flattened group, so the print looks as before.
  `opchem-isotope.lua` (new) rewrites the group's MathML as
  `<mmultiscripts><mi>Cl</mi><mprescripts/><none/><mn>35</mn></mmultiscripts>`. The leaf elements are luamml's own,
  so every glyph stays tagged. Probe: all six forms correct; veraPDF PASS.
- **HTML:** `\isotope` is defined in `opchemhtml.sty.ltxml`, and LaTeXML writes `<mmultiscripts>`. After an atom
  (`H\isotope{35}{Cl}`) the old `H^{35}Cl` had put 35 on the H; now it does not. `\isotope{16}{O}_2` becomes one
  mmultiscripts. Probe: axe 0.
- **Not done:** no speech hint ("chlorine-35"). The MathML structure is right, but there is no `intent` attribute.
- **`tools/v2_isotope_scan.py [tree] [--chapters] [--md] [--apply]`** lists every site per chapter with the proposed
  replacement. It separates term symbols (²P₃/₂, ³P) from isotopes by the rule A ≥ Z, and marks alt text, headings and
  index entries "check". `--apply` writes only to a sandbox. Book-wide count: **257 to convert**, 0 to check, and 215
  term symbols left alone (all of ch17 and ch18). Per chapter: ch10 3, ch12 8, ch15 15, ch16 13, ch22 78, ch23 3,
  ch24 104, ch25 4, ch26 23, ch27 6. The data generator now writes `\isotope` (17 sites).

### 2. Practice and challenge label width (OS [015], pass 4): done, print

`opchem-print.sty`: the label column is the width of the chapter's widest possible label (P or C, the chapter number,
then .88) plus 0.45 em. Labels never touch their text, every item in a chapter lines up, and Chapter 0 to 9 keep a
narrow column. Checked on P22.13, C22.14 and P2.x. The HTML is unchanged: there the label is inline, with a 0.3 em
margin.

### 3. Box-title separator (D22, OS [016]/[017]): done, both editions

- **Format:** "Example 22.1: Work …", "Derivation 2.1: …", "In practice: …", "A look back: …". No-break spaces join
  the label words, the number, the colon and the first word of the title, so neither the label nor the colon can end a
  line alone. An empty title prints "Derivation 22.1" with no colon.
- **Files:** print `opchem-print.sty`; HTML `book_html.tex` (practice, lookback) and `opchemhtml.sty.ltxml` (numbered
  boxes; the no-break space is `UTF(0xA0)`, because a bare `\x{A0}` broke LaTeXML's XML).
- **PC-432, also done:** the link target of a numbered box now sits at its title (`\LinkTargetOff` around
  `\refstepcounter`, then `\MakeLinkTarget` in the title). Checked: `example.22.1` lands on the title line.

### 4. D30, the nu from STIX Two Math: done, both editions and figures

- **Print:** `\setmathfont{STIXTwoMath-Regular.otf}[range={"03BD,"1D708}]`. ToUnicode is right: PyMuPDF extracts
  U+1D708 for `\nu` and U+03BD for `\upnu`. veraPDF PASS.
- **HTML:** `opchem.css` defines the family "OPChem Math" as two faces: Termes Math, and STIX Two Math limited by
  `unicode-range: U+03BD, U+1D708`. The STIX file is embedded unmodified, with its OFL text, in
  `fonts/STIXTwoMath-Regular.otf` and `fonts/STIXTwoMath-OFL.txt`. The STIX face needs `ascent-override: 78.2%;
  descent-override: 21.8%; line-gap-override: 20%` (Termes's metrics). Without them, Chrome on Windows used STIX's
  Windows metrics (2.6/1.6 em), and every equation row with a nu became a scroll region: 36 axe
  `scrollable-region-focusable` hits. With them, axe 0.
- **TikZ:** `tools/v2_figure_nu.py` (new) replaces the v1 NewCM Sans Math line with the STIX Two range line. Applied in
  the sandbox to 28 `figures/src/*.tex` setups. Only `ch22_01_processes.tex` draws a nu; it was rebuilt, has the STIX
  glyph, ToUnicode 𝜈, and woff2 fonts in the SVG.
- **matplotlib:** plain-text font fallback cannot be used. Tested: a fallback font's U+1D708 was embedded with an empty
  ToUnicode. Recipe (in the tool's docstring): `font_manager.fontManager.addfont(BOOK/fonts/STIXTwoMath-Regular.otf)`,
  `rcParams["mathtext.cal"] = "STIX Two Math"`, and write `$\mathcal{\nu}$` in figure text. Tested: ToUnicode U+03BD,
  and the SVG keeps the text. **Scripts to edit and rerun:** `ch13_02.py` (lines 620, 625), `ch17_03.py` (417),
  `ch22_04.py` (586, 587, 653), `ch22_05.py` (334, 413), that is 6 figures. Optional: put the nu back where v1 worked
  around it: `ch13_01.py:695` ("Frequency/Hz"), `ch22_02.py:631`, and the 24.3 figure.

### 5. Scientific notation kept whole (PC-738, pass 13): done, print

`\times` is followed by `\nobreak`, everywhere, siunitx's exponent product included. Breaks after + and − are kept.
The penalty is invisible to MathML (luamml ignores penalties, and LaTeXML's inline math never breaks). Probe: no
break after ×; MathML unchanged. Pages with a split calculation still go to the final layout check (pass 21).

### 6. Contents, PDF outline, page labels and the rest of pass 14: done, print

- **PC-002:**
  - Contents lines and bookmarks for About the authors, Preface, Changing this book, Physical constants, Data,
    Solutions, Image credits and Index. `\opchemcontentsline` (new) is used in `\opchemchapterstar`, in
    `frontmatter_authors.tex` and in the constants generator.
  - Bookmark for Contents.
  - The outline nests each semester's parts and chapters under it (semester at level −2), and front and back matter
    sit at the top level.
  - Semester and part titles are tagged H1, chapters H2, sections H3 (`\tagpdfsetup{title=H1}`); v1 tagged them P.
  - The HTML navigation already listed the front and back matter: no change.
- **PC-078:** page labels "Cover" and "Cover verso".
- **PC-003:** the PDF title, and the HTML `\title`, are "Physical Chemistry: A living, adaptable textbook".
- **PC-363:** `\tagpdfsetup{float/here}`: floats are tagged where they stand in the source, not after the index.
- **PC-432:** see item 3.
- **PC-225, both editions:**
  - Print: each P/C label links to its solution. `\solution` writes `\opchemhassolution` to the .aux and sets the
    target `sol-<label>`.
  - HTML: `postprocess_html.py` links each item number to `Chx…#sol-<label>`. Checked: 150 forward links.
- All of this is checked in the final build: PASS.

### 7. D18, credits of modified CC BY images: done

`compute/make_credits.py`: a CC BY image's credit prints "Modified: …" and "License: \url{license_url}". The text
comes from a new optional field `credit_modification`, falling back to `modification`. The field is added for Fig. 15.5
in `registry/images.json` and leaves out the workflow note ("prepared for the editor-in-chief's decision"). A CC BY
entry without `license_url` stops the script. Only Fig. 15.5 is affected.

### 8. D50, Method, Answer and Your turn as headings: done, HTML only

`postprocess_html.py` (`step_headings`) makes each step an `<hN class="ltx_title step">`, one level below the
example's title. `opchem.css` keeps it run-in, and "Your turn" keeps its space above. Box titles now have one size at
any level. Print is unchanged. Final HTML: 51 step headings, axe 0.

### 9. D26 slash denominators and the D49 trial: done

- **`tools/v2_slash_denoms.py [tree] [--chapters] [--display] [--md] [--apply]`:**
  - Finds slash fractions whose denominator has two or more factors and proposes `/(…)`.
  - Skips units (`\mathrm`, `\SI`, `\val` …), derivatives and function notation `p^*(T_1)`.
  - Classes: **group**, and **check** for a number over a number and symbols, where both readings, `1/(2\pi\tau)` and
    `(1/2)\pi\tau`, are offered.
  - Book-wide inline: **833 group, 39 check**. Per chapter (group/check): ch0 3/0, ch1 31/0, ch2 1/0, ch4 1/0,
    ch5 31/0, ch6 6/0, ch7 5/0, ch8 24/0, ch9 25/0, ch10 14/0, ch11 40/0, ch12 54/3, ch13 54/0, ch14 107/7,
    ch15 94/3, ch16 60/12, ch17 20/3, ch18 4/0, ch19 1/0, ch20 10/0, ch22 73/5, ch23 15/0, ch24 27/1, ch25 50/2,
    ch26 38/3, ch27 45/0.
  - `--apply` (sandbox only) writes the group class; a checker reviews the result (D26).
- **D49, no source edits needed:**
  - Grouping in the source, `{(a+b)}^2`, fixes the MathML but freezes the spacing inside the group. In the probe the
    plus signs no longer shrank with the justified line, so it changes the print.
  - Instead, `opchem-mathgroup.lua` (new) runs around luamml's conversion in `pre_mlist_to_hlist_filter`. Before
    conversion, each closing delimiter that carries a script (`)` `]` `|` `‖`, also `\bigr)`) is moved, with its
    opening partner, into a group that takes the scripts. After conversion the group is taken apart again.
  - `\left…\right` already worked.
  - **Chapter 2 trial** (`probe_ch02.tex`, built with and without the filter):
    - MathML: 47 scripts on a closing delimiter without the filter, 0 with it.
    - Print: 0 of 19 pages changed (every word in the same position).
    - veraPDF PASS for both.
  - **Sandbox:** 0 such cases remain in the 140-page build.
  - **Recommendation:** keep the filter book-wide; it needs no chapter edits.

### 10. `tools/v2_reflow_check.py <html-dir> [pages]` (+ `tools/v2_reflow_check.mjs`): done

- **How it works:** headless Chrome at 320 px, `file://` URLs, fonts loaded, details closed and open. It reports
  page-level overflow and each equation, table, figure or `pre` wider than its container, as FAIL, OVERHANG or
  OK-SCROLL. `--css RULES` tries a CSS fix first; `--json` writes the raw data. The whole v1 book runs in about 30 s.
- **v1 (`book/html`):**
  - Three pages overflow: Ch26.S3 (Eq. 26.13, 330 px), Chx6.Sx3 (325 px) and Chx6.Sx11 (322 px).
  - 15 FAIL in all. Chrome also hid the wrapped words of `\text{}` in 9 places: (19.14), Table 20.3, (22.3), (23.9),
    (27.5), and others.
- **CSS fixes applied in `opchem.css`:** `math mtext { white-space: nowrap; }`, and on phones (≤ 480 px) display math
  at 1rem instead of 1.1rem. Together they fix Ch26.S3 (no source edit needed) and all 9 truncations.
- **Chapter source edits needed:**
  - `ch02_04_solutions.tex:94`: split the chain into
    `$q/n=\Delta U/n$ ${}=C_{V,\mathrm{m}}\Delta T$ ${}=-\SI{…}{…}$`. This fixes Chx6.Sx3 (Chx6.Sx1 in the sandbox).
  - `ch10_03_solutions.tex:82`: `$[\mathrm{B}]/[\mathrm{A}]$ ${}=[k_1/(k_2-k_1)]\bigl(…\bigr)$`. This fixes
    Chx6.Sx11.
  - `ch22_01.tex:315` (Eq. 22.3, 363 px):
    `\frac{\text{states in upper level}}{\text{states in lower level}}`. Do not use g, which is reserved for Part V.
  - `ch23_03.tex:229`: `\Phi=\frac{n}{n_\mathrm{ph}}`, with "the amount of reactant used or product formed" moved
    into the sentence.
  - `ch19_03.tex:148–149`: split over two aligned lines.
  - `ch27_01.tex:314`: move "number of equivalent passes" into the prose.
  - Rerun the tool after these edits.

### 11. Data-card labels and sources (pass 20): done

- **Labels:**
  - `compute/make_data.py` has a curated label table, `LABELS`: 156 labels, all used. Phase, basis and conditions are
    taken from each entry's conditions, units and fields, never typed.
  - The build stops on an unlabeled row, a raw `\_` key or an unresolved placeholder.
  - Raw keys and source words are gone from all labels.
- **Review items:** PC-205 (298.15 K from the conditions; D.2 caption), PC-206, PC-207 and NEW-bm-4 (Bratsch 1989 in
  D.3's note and in Sources), PC-208 (B̃e/B̃0, isotopologues with `\isotope`), PC-210, PC-356 to PC-361, PC-823 to
  PC-826, PC-809 and NEW-bm-2 (title regex), NEW-bm-3 (NUBASE2020), D51 (workflow notes not printed; I added the
  "(PDF page = printed page + 1)" pattern).
- **PC-209:** `registry/data.json` `constants.alpha.uncertainty` is now "relative 1.6e-10". `make_constants.py`'s 5%
  check rejected it, so it now checks rounding bounds; only α's row changed.
- **Also fixed:** the Huber 1979 full source (PC-868).
- **Check against v1:** 796 rows. Seven value cells changed on purpose: polarizability unit Å³ ×3, osmotic B ×2, the
  body-temperature amount density, and the Debye–Hückel unit. No Used-in cell changed.
- **Left open:** McBeath's URL with a trailing colon (PC-660, not in this brief) and figure numbers in the credits
  (PC-211, NEW-bm-5).
- **Chapter edits needed:**
  - `ch08_03.tex:162`: "The IAPWS correlation gives pK_w = …" (PC-358).
  - The Fig. 26.5 CSV in `compute/ch26/ch26_03.py:565–605` needs the measured point and its spread (PC-362).

## Files to merge into `book/` (from `sandboxes/v2infra`)

**Style and build files:** `opchem-print.sty`, `opchem-isotope.lua` (new), `opchem-mathgroup.lua` (new),
`book_print.tex`, `book_html.tex`, `opchemhtml.sty.ltxml`, `postprocess_html.py` and `opchem.css`.

**Fonts:** `fonts/STIXTwoMath-Regular.otf` and `fonts/STIXTwoMath-OFL.txt` (both new).

**Generators and registry:** `compute/make_data.py`, `compute/make_credits.py`, `compute/make_constants.py`,
`registry/data.json` (α only) and `registry/images.json` (`credit_modification` for Fig. 15.5).

**Sources and figures:** `src/frontmatter_authors.tex` (one contents line). The 28 TikZ setups in `figures/src/`: run
`python -I tools/v2_figure_nu.py book --apply` on the merge copy, or copy them; then rebuild
`ch22_01_processes`.

**Regenerated by the builds, not to merge by hand:** `src/data.tex`, `src/credits.tex` and
`src/frontmatter_constants.tex`.

**Tools (already in `tools/`):** `v2_isotope_scan.py`, `v2_slash_denoms.py`, `v2_figure_nu.py`,
`v2_reflow_check.py` and `v2_reflow_check.mjs`.

## Open points and questions for OS

1. **Pages:** +5 Data and +1 to +2 for the labels (see above). Shorter data labels would recover part of the Data
   pages.
2. **Print MathML splits decimal numbers:** luamml writes `4.037` as `<mn>4</mn><mo>.</mo><mn>037</mn>`. It is in v1
   too, it is not in any review item, and this run did not fix it. The same kind of filter as D49 could merge the
   pieces.
3. **The STIX Two nu in sans-serif figures** has not been seen by OS; the sample OS chose showed serif text.
   `figures/ch22_01_processes.pdf` in the sandbox shows it.
4. **Isotopes are not spoken as "chlorine-35":** no MathML `intent` was added, only the right structure.
