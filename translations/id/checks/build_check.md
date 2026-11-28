# Indonesian pilot: build and accessibility check by eye (ID-B, 2026-11-26)

Checker: ID-B, Claude Opus 5.5 (`claude-opus-5-5`). Role model `translations/es/agents/checker_build_es.md`, applied
to what a scripted gate cannot see. Rule files read: `translations/pilots/BRIEF.md`, `spec/figures_and_accessibility.md`,
`translations/id/BUILD.md`, `checks/pipeline_report.md`, `checks/wiring.md`, `spec/style_id.md` 0.2 (R1a, R15 to R33,
R55 to R58). Flags only; nothing in the build or the translation was edited. No rebuild (no `build.lock` taken).

Builds checked (as left by ID-W, both gates `GATE PASSED`):

| File | Built |
| --- | --- |
| `id_pilot.pdf` (comma, 19 pages) | 2026-11-26 12:05 |
| `id_pilot_point.pdf` (point, 19 pages) | 2026-11-26 12:12 |
| `cover/cover_id.pdf` | 2026-11-26 11:57 |
| `build_comma/html_id_pilot/` and `build_point/html_id_pilot_point/` (22 pages each) | same runs |

Page images: `checks/build_check_pages/` (`c-01.png` to `c-19.png` and `cover-1.png` at 150 dpi; zooms at 300 dpi;
`en_*` are the English book's pages for comparison; `html320_*` are the HTML at 320 px).

## What was looked at, and the result

| Item | Result | Evidence |
| --- | --- | --- |
| All 19 PDF pages and the cover at 150 dpi | read in full | `c-*.png`, `cover-1.png` |
| Hyphenation | **no wrong break found**. All 160 line-end breaks listed by script (PyMuPDF words, lines ending in "-") and read against EYD *pemenggalan kata*: affix breaks right (ber-ubah, per-ubahan, peng-garis, turun-annya, tetap-an, di-ubah, diselesai-kan), no single letter at a line edge, no break in a number or between number and unit. "Arrhe-nius" only inside `\en{}` (English patterns). Already open for the native reader (wiring.md): hid-roksil, ja-uh; "Keti-dakpastian" (p. 13) and "ketidak-pastian" (p. 16) are both legal | scan output in this run |
| Decimal marker | **clean**. Every `\d.\d` in the PDF text layer is a section, figure, equation or exercise number, a version (2.1.1, 5.5, 1.0), a license or standard (4.0, WCAG 2.1) or a URL/DOI (R1a, R27). No point between digit groups anywhere; groups are thin spaces from five digits (12 400, 11 080, 11 109,8); fractional digits ungrouped on the constants page (R16). Figure tick labels with commas (−31,8 … 3,5) | `c-10.png`, `p12_fig10_7-12.png` |
| Identifiers (R1a) | intact: versi 2.1.1, Claude Opus 5.5, CC BY 4.0, ISO 14289-2:2024, WCAG 2.1, `doi.org/10.5281/zenodo.24441651`, all URLs and file paths, L10.23 … T10.11 | `c-04.png`, `c-08.png` |
| Figure labels | no overlap or cut label in Figures 10.7, 10.8, 10.9; Indonesian labels fit. The floating superscripts of the y-axis title and the "−33,2"/"2,9" corner are the same in the English figure | `p12_fig10_7-12.png`, `en_fig10_7-1.png`, `p13_fig10_8-13.png` |
| Watermark, small-print page | light, legible, behind the text; text colors on the page measured from the PDF: slate 2C2A29 10.5:1, garnet links 782F40 6.8:1, black 15.4:1 on the mark color E7DCC4 | `p04_zoom_watermark-04.png` |
| Watermark, cover | behind the title lines, in front of the art; the brown title 672E17 on the mark 7.8:1 where "Steinbock" crosses the T. Over the pale bands of the art the mark nearly disappears (about 1.1:1 against the light gold), but the word reads as a whole. A look question for OS (pipeline report, open choice 6), not a defect | `cover-1.png`, `cover_zoom_title-1.png` |
| Loose and overfull lines | 0 overfull boxes, 20 underfull in the log. Visible loose lines: T10.10 (p. 16, "k = C(T/K)ⁿ exp(−D/T), dengan C ="), L10.25 and L10.26 solutions (p. 17), T10.11 solution (p. 18, the semicolon list of six energies, R27), the example box on p. 13. The English book has the same kind in the same places (English p. 211, C10.10 and C10.12). Not a translation error; no flag | `c-13.png`, `c-16.png` to `c-18.png`, `en_p223_C10_10-223.png` |
| PDF structure | `/Lang id`; 28 `/Span /Lang en-US` = the 28 `\en{}` in `src/`; 4 Figures, each with Indonesian Alt (author photo; 10.7, 10.8, 10.9 as alt text plus long description, decimal commas); 868 Formula elements with MathML children, decimals one `<mn>` (`<mn>286,0</mn>`); watermark inside `/Artifact` on p. 4 and on the cover (`tools/check_artifact.py`); on book p. 1 the whole cover is an artifact form (English design). veraPDF UA-2 PASS for book and cover (gate) | `tools/check_artifact.py`, structure dump in this run |
| HTML language | `<html lang="id">` on all 22 pages; `lang="en"` on every `\en{}` term (Arrhenius equation, flow tube, build, fork, pull request, Issues, NIST Chemistry WebBook, …) | lxml scan |
| HTML English interface words | none (Example, Derivation, Figure, Section, Long description, Your turn, Contents, Previous, Next, Solution, Index … searched; only CSS class names match "Math"; the box label prints MATEMATIKA, see wiring.md note) | grep |
| Alt texts and long descriptions | Indonesian; figure alts 140, 135, 140 characters (≤ 150); author photo 195 (English 200); long descriptions 128, 98, 142 words, decimal commas, data tables with commas | lxml scan |
| PILOT mark in HTML | `<div class="pilot-mark" aria-hidden="true" data-word="PILOT">` on `index.html` only, word in CSS generated content; pilot sentence present as text; text colors on the mark 10.5, 6.8 and 5.5:1 | `html320_index_pilotmark.jpg` |
| 320 px reflow by eye | start page, 10.4, constants page, solutions: no page wider than the screen (scrollWidth 320), wide tables scroll in their containers as in English | `html320_*.jpg` |
| Spoken subscripts | no letter-subscript label in the pilot's HTML, so "indeks" is not exercised; no English " sub " left in any attribute | lxml scan |
| Point build against comma build | PDF: identical line breaks and page breaks on all 19 pages; after mapping 0,5 → 0.5 the only difference is the deliberate number note in "Tentang Terjemahan Ini" (p. 7). HTML: the same single difference | text diff in this run |

## Flags

### B1. HTML groups four-digit numbers; print does not

- **Where:** HTML of both builds, 21 numbers: 1 721 (Figure 10.7 caption, text), 1 846, 1 312, 1 706, 1 711, 1 741,
  1 690, 6 460, 1 234, 1 310, 1 827, 3 243, 1 000 (L10.24 solution "−1,706 × 1 000 K"), 2 625 (constants page). The
  PDF prints 1721, 1846, 2625.
- **Severity:** medium (R16: four digits ungrouped; print and HTML disagree; the gate's number checks read the
  sources and the PDF, not the HTML MathML).
- **What:** `<mn>1 721</mn>` with a thin space, alttext `-1\,721`. The English HTML prints `<mn>1721</mn>`, the Spanish
  comma HTML `<mn>1721</mn>`. The Spanish overlay writes `group-minimum-digits=5`; the Indonesian overlay writes
  `group-minimum-digits=\opchemidgroupmin`, which LaTeXML's siunitx binding evidently does not expand to 5.
- **Proposed fix:** in `translations/id/opchem-html-id.tex` line 18, `group-minimum-digits=5` (a literal, as in
  Spanish); add an HTML check to `tools/digit_groups_id.py` (`<mn>` of the form `\d \d{3}` with nothing after).
- **Owner:** pipeline, `opchem-html-id.tex` (and `tools/digit_groups_id.py`). Evidence: `html320_ch10_04_fig10_7.jpg`,
  `html320_solutions.jpg`.

### B2. Split decimal in a table label (comma HTML)

- **Where:** `build_comma/html_id_pilot/Chx4.html`, constants page, `aria-label="Kombinasi pada T = 298 , 15 K"`
  (point build: `298.15`).
- **Severity:** low (a screen reader announces the table as "298, 15").
- **What:** the label is built from the caption text, after the MathML decimal joining. German and Spanish comma
  builds have the same split ("Kombinationen bei T = 298 , 15 K", "Combinaciones a T = 298 , 15 K"); report only.
- **Proposed fix:** `postprocess_id.py`: in `aria-label` values, replace `(\d) , (\d)` by `\1,\2`.
- **Owner:** pipeline, `postprocess_id.py`.

### B3. PILOT mark shows through in forced-colors mode

- **Where:** HTML start page with Windows contrast themes (forced colors).
- **Severity:** low (text stays readable on its backplates).
- **What:** headless Chrome with `forced-colors: active` draws the generated word in the forced text color (white on
  black); fragments of a white "PILOT" appear between the lines. Normal mode is fine.
- **Proposed fix:** add `@media (forced-colors: active) { .pilot-mark { display: none; } }` to the style string that
  `postprocess_id.py` writes (line 65); the pilot sentence stays in the text.
- **Owner:** pipeline, `postprocess_id.py`. Evidence: `html320_index_forcedcolors_forced.png`,
  `html320_index_forcedcolors_normal.png`.

### B4. The stand-alone cover PDF says "pilot" only in the picture

- **Where:** `cover/cover_id.pdf`.
- **Severity:** low.
- **What:** the watermark is an artifact (as required), and neither the cover's Alt text nor its title ("Kimia Fisik:
  sampul") says that this is a pilot, so a screen-reader user of the cover file alone does not learn what a sighted
  reader sees. The book PDF is fine (title "Kimia Fisik, Subbab 10.4 (uji coba)", sentence on p. ii).
- **Proposed fix:** cover PDF title "Kimia Fisik: sampul (uji coba)".
- **Owner:** decider's word in `strings_id.py` (cover title), used by `cover/make_cover_id.py`.

### B5. XMP title split at the comma

- **Where:** `id_pilot.pdf` and `id_pilot_point.pdf`, XMP `dc:title`.
- **Severity:** low (metadata; the Info `/Title` is right and veraPDF passes).
- **What:** `dc:title` has two `x-default` entries, "Kimia Fisik" and "Subbab 10.4 (uji coba)": hyperxmp splits the
  title at its comma. Inherited from Spanish (`translations/es/es_10_04_comma.pdf`: "Fisicoquímica" / "sección 10.4").
- **Proposed fix:** write the comma in the PDF title as `\xmpcomma{}` (hyperxmp's escape for a literal comma; not
  tested here) where the wrapper sets the title.
- **Owner:** pipeline, `tools/make_wrappers.py` (Spanish: report only).

## Verdict

**PASS with five minor flags.** The print PDF is clean by eye: no wrong hyphenation, decimal commas everywhere a
decimal is, no point grouping, identifiers untouched, figure labels clear, the watermark legible and at least 5.5:1
behind every text color, MathML and alt texts in place, the point build differs only in its deliberate note. B1 should be
fixed before the pilot goes to the native readers, because print and HTML disagree on a rule of R16; B2 to B5 can
ride along with the next pipeline change.
