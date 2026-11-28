# Build and accessibility flags: German pilot, Section 10.4

Checker: build (fresh reviewer), 2026-11-22. Model: claude-opus-5-5.
Rule files read: `agents/checker_build.md`, `spec/figures_and_accessibility.md`,
`translations/de/spec/stil_de.md` §1, §5, §7.
Builds checked as found (not rebuilt): `translations/de/de_print.pdf` (8 pages, 09:33) and
`translations/de/build/html/` (09:35). Raw tool outputs and probe scripts are in
`translations/de/build/checks/`.

## Flags

### B1. Numbers from `\SI`/`\num` are split into number, comma, number in the HTML MathML
- **Category / severity:** accessibility, numbers / **error**
- **Where:** HTML only: `Ch10.S4.html` (34), `Ch10.Sx2.html` (13), `Chx1.Sx1.html` (42),
  `Ch10.html` (1); 90 numbers in all. Every quantity typeset through siunitx (`\SI{\val{…}}{…}`) is
  affected; bare `\val` numbers (`\mathord{,}`) are correct (116 single `<mn>`). The print PDF's
  MathML is correct (209 single comma `<mn>`, 0 split).
- **Evidence** (`build/checks/de_html_check.txt`):
  `Ch10.S4.html: MathML: single comma <mn>: 45; split number , number: 34`;
  markup `<mn>340</mn><mo>,</mo><mn>7</mn>` (alttext `340,7\text{\,}\mathrm{K}`),
  `<mn>11 109</mn><mo>,</mo><mn>8</mn>`. Sighted readers see it too: the chapter opener at 320 px
  renders "in 61, 3 min" with a gap after the comma (`build/checks/shot_ch10_fix.png`). Screen
  readers read "61 Komma 3" as two numbers.
- **Cause:** the HTML overlay (`tools/make_wrappers.py` line 49, written to `de_html.tex` line 119)
  sets `output-decimal-marker={,}`; LaTeXML's siunitx binding emits that comma as punctuation `<mo>`.
- **Proposed fix:** in the HTML overlay try `output-decimal-marker={\mathord{,}}` (untested in the
  LaTeXML binding); if the binding ignores it, merge in `postprocess_de.py`:
  `<mn>(D)</mn><mo…>,</mo><mn>(\d+)</mn>` → `<mn>\1,\2</mn>`, only inside a `<math>` whose alttext
  contains the same digits joined by a bare comma (e.g. `340,7`), and count the merges.

### B2. The HTML figure data tables still show decimal points; the German pass silently does nothing
- **Category / severity:** accessibility, numbers / **error**
- **Where:** `Ch10.S4.html`, both tables (`ch10_04_plot`, `ch10_04_curved`): every number cell.
- **Evidence:** visible cells `340.3 | 2.9386 | 1.40 | 0.07 | -31.900 | -31.956` (dot-in-text
  lines in `build/checks/de_html_check.txt`). `postprocess_de.py` line 45 matches `(<td>)…`, but the
  cells are `<td class="num">`, so `figdata()` replaces nothing and nothing counts it.
- **Proposed fix:** `(<td[^>]*>)([\-−]?\d+)\.(\d+)(</td>)`, and fail the pass if a page with
  `table.figdata` gets zero replacements. While there, write U+2212 for the leading hyphen-minus
  (`-31.900` → `−31,900`), as in the text (suggestion; the English table also has hyphen-minus).
  The CSV files keep the point (stil_de.md D2); this is only the HTML table.

### B3. Pages scroll sideways at 320 px: long German compounds in headings
- **Category / severity:** accessibility (WCAG 1.4.10 reflow) / **error**
- **Where:** `Ch10.html` chapter title (h1 `span.chaptitle`, "Reaktionsgeschwindigkeiten …",
  28.8 px) and `Ch10.S4.html` subsection titles (h2, 27 px: "Geschwindigkeitskonstanten, die mit der
  Temperatur steigen", "Was eine kleine Erwärmung mit einer Geschwindigkeitskonstante macht").
  The English pages are 320/321 px wide.
- **Evidence** (`build/checks/reflow.txt`, `textover_320.txt`):
  `Ch10.S4: PAGE OVERFLOW [closed+open] scrollWidth 391 > 320`;
  `Ch10: PAGE OVERFLOW [closed+open] scrollWidth 452 > 320 / widened by span.chaptitle (right edge 452, width 362)`;
  text runs: h2 right edge 391 and 367, `hyphens: manual`. The German CSS hyphenates only `.ltx_p`,
  captions and details text, not headings; the chapter title is a flex item (`min-width: auto`), so it
  cannot shrink below its longest word.
- **Proposed fix (tested in the page):** in `postprocess_de.py` insert soft hyphens (U+00AD) in the
  heading words: Reaktions|geschwindig|keiten, Geschwindigkeits|konstante(n), and add
  `h1.ltx_title_chapter .chaptitle { min-width: 0; }` to the German CSS. With both, Ch10 and Ch10.S4
  measure 320 px (`build/checks/shy.js`). `hyphens: auto` alone is not enough: headless Chrome did
  not hyphenate German and `overflow-wrap` then broke "Reaktionsgesc|hwindigkeiten" without a hyphen
  (`build/checks/shot_ch10_fix.png`).

### B4. Figure 10.8 (energy profile): "Reaktanten" runs into the energy axis
- **Category / severity:** accessibility, build (figure) / **error**
- **Where:** `build/figures/ch10_04_profile.pdf` and `.svg`, generated from `strings_de.py` TIKZ
  (`{reactants}` → `{Reaktanten}`) on the English node `\node[anchor=south] at (0.62,0.03)`.
- **Evidence:** pymupdf word box `[16.1, 96.0, 56.6, 107.4] Reaktanten`; energy axis line at
  x = 18.8 pt (y 6.4–119.6); the "R" sits on the axis (`build/checks/profile_zoom_reaktanten.png`).
  The right end is 3.3 pt from the E_a,f arrow at x = 59.9. The English label ("reactants") is
  shorter and fits.
- **Proposed fix:** replace the whole node in the TIKZ table, e.g.
  `\node[anchor=south west] at (0.1,0.03) {Reaktanten};`, and move the E_a,f arrow and its label
  right by about 0.15 cm (arrow at x = 1.6, label at 1.53) so the label clears both; render and look.

### B5. Figure 10.9: "Arrhenius-Gerade," touches the dashed line
- **Category / severity:** accessibility, build (figure) / **should-fix**
- **Where:** `build/figures/ch10_04_curved.pdf`/`.svg`; label from `strings_de.py` line 51
  (`"Arrhenius-Gerade,\nverlängert"`).
- **Evidence:** word box `[48.1, 99.4, 113.9, 108.4] Arrhenius-Gerade,`; the final "e," meets the
  dashed steel-blue line (`build/checks/curved_zoom_arrhenius.png`).
- **Proposed fix:** put the long word on the lower line, where the falling line is farther right:
  `"verlängerte\nArrhenius-Gerade"` (or drop the comma); render and look.

### B6. English box names left in link title attributes
- **Category / severity:** accessibility (language) / **should-fix**
- **Where:** `a@title` on `Ch10.S4.html`, `Ch10.Sx2.html`, `Chx1.Sx1.html` (8 attributes): "Derivation
  10.1: Die beiden Aktivierungsenergien …", "In Derivation 10.1: …", "Example 10.4: Die
  Aktivierungsenergie aus zwei Temperaturen …". Shown as tooltips and offered by some screen readers.
- **Evidence:** `EN? attr a@title: 'Example 10.4: Die Aktivierungsenergie aus zwei Temperaturen ‣ …'`
  (`build/checks/de_html_check.txt`). The pass's English-leftover check (`LEFT`) scans visible text
  only, so it reports 0.
- **Proposed fix:** in `postprocess_de.py` replace `title="Derivation `, `title="In Derivation `,
  `title="Example `, `title="In Example ` with Herleitung/Beispiel, and extend `LEFT` to `title`,
  `aria-label` and `alt` attributes.

### B7. Stale PNG previews in build/figures
- **Category / severity:** build / **suggestion**
- **Where:** `build/figures/ch10_04_plot.png`, `ch10_04_curved.png`, `ch10_04_profile.png` (09:12–09:13).
- **Evidence:** the PNGs show the earlier terms "Kreise: Flasche A / Quadrate: Flasche B" and
  "Edukte"; the PDFs and SVGs (09:32) show "Behälter" and "Reaktanten". No build input uses the PNGs.
- **Proposed fix:** regenerate them in `build_de.ps1` from the PDFs, or delete them, so reviewers do
  not judge an old figure.

### B8. German hyphenation patterns fall back to legacy in the print build
- **Category / severity:** build / **suggestion**
- **Where:** `de_print.log` line 2287.
- **Evidence:** `Package babel-german Warning: Hyphenation patterns 'ngerman-x-latest', requested by
  german-germany, not available. Falling back to legacy!`
- **Proposed fix:** install the MiKTeX package `dehyph-exptl` (the PDF passes as is; this only
  improves line breaking).

## Checks run

| # | Check | Tool / how | Result |
| --- | --- | --- | --- |
| 1a | PDF/UA-2 | veraPDF 1.30.4, `--flavour ua2` (`build/checks/verapdf_ua2.txt`) | PASS |
| 1b | PDF document language | pymupdf, catalog `/Lang` = `de-DE` | PASS |
| 1c | PDF figure alt text German | 3 Figure tags, each with German /Alt (alt text + long description, 910–1053 chars) | PASS |
| 2 | axe-core 4.14, 8 pages × 320/1000 px × details closed/open (32 runs) | `tools/axe/headless_axe.mjs` with an explicit page list (`build/checks/audit_de.js`, `axe_result.json`) | PASS (0 violations; 18 color-contrast items "needs review") |
| 3 | Element-level reflow at 320 px | `tools/v2_reflow_check.py` (`build/checks/reflow.txt`) | FAIL: 0 element FAIL, 2 OK-SCROLL (data tables), 2 pages with page-level overflow (B3) |
| 4a | `html lang="de"` | all 8 pages | PASS |
| 4b | No English interface words | visible text, summaries, aria-labels, page titles: none; link titles: B6 | FAIL (B6) |
| 4c | Decimal comma, PDF | pymupdf page text: every `d.d` is a section, equation, figure or item number; PDF MathML 209 single comma `<mn>`, 0 split | PASS |
| 4d | Decimal comma, HTML text, alt texts, long descriptions | parser over all pages | PASS |
| 4e | Decimal comma, HTML MathML | 90 split numbers (B1) | FAIL |
| 4f | Decimal comma, HTML figure data tables | B2 | FAIL |
| 4g | Digit groups | 11 080, 11 109,8 with a thin space (one `<mn>` for the integer part) | PASS |
| 5a | Figure labels German, decimal comma on axes | SVG and PDF text of all three figures | PASS |
| 5b | No overlapping labels | figure PDFs rendered at 220–600 dpi (`build/checks/*_render.png`, zooms) | FAIL (B4, B5) |
| 5c | Alt text ≤ about 150 characters | 137, 152, 137 | PASS |
| 5d | Long description present | 3 of 3 (details in HTML, /Alt in PDF) | PASS |
| 5e | CSV data table for data plots | `ch10_04_plot.csv`, `ch10_04_curved.csv`, linked and tabled | PASS (numbers: B2) |
| 6 | Structure against the English 10.4 | `de_print.aux` vs `book/book_print.aux` (09:44) and `sandboxes/v2bw/book_print.aux`: 21 of 21 labels, same numbers: Section 10.4, Gl. 10.18–10.22, Abbildung 10.7–10.9, Beispiel 10.4, Herleitung 10.1, Ü10.23–Ü10.30 (P), V10.10–V10.11 (C); no `??`, no undefined references in `de_print.log` (`sandboxes/v2bw2/book_print.aux` has no Chapter 10 labels) | PASS |
