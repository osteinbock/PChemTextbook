# Historical images in Chapter 1 (editor task, 2026-11-12)

Requested by the editor-in-chief: von Guericke's Magdeburg hemispheres for pressure (Section 1.1)
and the photograph of Kamerlingh Onnes at the Leiden helium liquefier (Section 1.4). Rule:
`spec/figures_and_accessibility.md` §1, §1a (2026-11-12).

## 1. Magdeburg hemispheres (Section 1.1, Figure 1.1, `fig-ch01-ide-hemispheres`)

- **Image:** https://commons.wikimedia.org/wiki/File:Magdeburg.jpg (4196 × 3381, color scan of
  the book plate). File: `book/figures/thirdparty/guericke_magdeburg_hemispheres_1672.jpg`.
- **Which book:** Guericke's own *Experimenta nova (ut vocantur) Magdeburgica de vacuo spatio*
  (Amsterdam, Janssonius a Waesberge, 1672), plate "Iconismus XI", inscribed "Cap. 23 Lib. III",
  not a book by Schott. Evidence: the inscription on the scan; the Bibliothèque nationale de
  France copy of the same plate (Commons file "Illustrations de Experimenta nova… btv1b21000144
  (06 of 10)", "planche dépliante en regard de la p.104", BNF C 108651) and its catalogue record
  https://catalogue.bnf.fr/ark:/12148/cb38495163d (engraver "non identifié"); the Linda Hall
  Library page (below) says the demonstration is depicted in the 1672 book. The Commons file page
  names Gaspar Schott as author and gives 1657; both are wrong for this plate, and the credit
  follows the plate and the BnF record.
- **License, read on the file page:** {{PD-old-100}}, Public Domain Mark 1.0. Country of origin:
  published 1672 in Amsterdam, anonymous engraver, so public domain in the Netherlands. US:
  published 1672, before 1931, so public domain. (The file page lacks a US tag; the US status
  follows from the publication date.)
- **Looked at:** clean scan, no watermark, no damage; the book's center fold is visible.
- **Modification:** downscaled to 2000 × 1612 px, JPEG quality 85 (1.27 MB).
- **History source:** Linda Hall Library, Scientist of the Day: Otto von Guericke,
  https://www.lindahall.org/about/news/scientist-of-the-day/otto-von-guericke/ (mayor of
  Magdeburg, born 1602, copper hemispheres not otherwise attached, a team of eight horses on each,
  fell apart when air was let in, depicted in the 1672 book).

## 2. Leiden helium liquefier (Section 1.4, Figure 1.9, `fig-ch01-vdw-leiden`)

- **Image:** https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg
  (691 × 980, grayscale). File: `book/figures/thirdparty/kamerlingh_onnes_van_der_waals_leiden_1908.jpg`,
  unmodified.
- **Who is in it:** van der Waals (right, standing, white beard) and Kamerlingh Onnes (left).
  The editor-in-chief's recollection is right. Evidence: the file page's description, and the
  source it cites, the University of Amsterdam Institute for Theoretical Physics history page,
  read in its archived copy
  (http://web.archive.org/web/20140527044826/http://www.science.uva.nl:80/research/itf/history.php):
  "Van der Waals (rechts) en Heike Kamerlingh Onnes in Leiden voor de helium-'liquefactor'
  (1908)". The date 1908 comes from that caption only.
- **License, read on the file page:** {{PD-old-1923}} (a redirect to PD-old-70-expired), whose
  text says public domain where the term is life + 70 years or less and in the US because
  published before January 1, 1931; Public Domain Mark 1.0. Photographer unknown.
- **Open issue (release blocker in `images.json`):** no publication before 1931 is documented on
  the file page or its source, and I found none. If the photo was first published later, its US
  status is uncertain (an unpublished anonymous 1908 work would be protected in the US to the end
  of 2028). Needs a documented early publication or the holder's statement (Museum Boerhaave,
  Leiden University archives) before release.
- **Looked at:** clean, no watermark or damage; small (about 210 dpi at the 0.72-column width
  used in print).
- **History sources:** NobelPrize.org facts and biography of Kamerlingh Onnes (1853–1926,
  liquefied helium in Leiden in 1908; built the cryogenic laboratory to verify van der Waals's
  law of corresponding states) and facts on van der Waals (1837–1923); D. van Delft, Physics
  Today 61(3), 36 (2008) ("first liquefied helium", July 10, 1908).

## Changes made

- `book/src/ch01_01.tex`: two sentences on Guericke after the weight-of-the-air sentence in
  "Pressure"; Figure 1.1 with caption and alt text.
- `book/src/ch01_04.tex`: one sentence (no pressure liquefies helium above its critical
  temperature; Kamerlingh Onnes first liquefied it in Leiden in 1908, in a laboratory built to
  test van der Waals's theory) right after the helium critical temperature, below Eq. 1.26;
  Figure 1.9. A first version with two sentences repeated the 5.20 K value and was cut back.
- `book/figures/thirdparty/`: the two JPEG files.
- `book/registry/images.json`: two entries (all §1a fields, plus notes).
- `book/registry/data.json`, `history`: eight entries (guericke-life, guericke-hemispheres,
  guericke-plate-1672, onnes-life, onnes-helium-1908, onnes-cryolab-vdw, vdw-life,
  onnes-vdw-photo-1908), written with `tools/registry_json.py` `dump()`.
- `book/src/credits.tex`: regenerated by `compute/make_credits.py` (the build scripts do not run
  it).

## Compromise on the long description

`\figimage` appends `.pdf`/`.svg`, so it cannot take a JPEG. Both figures use a plain `figure`
with `\includegraphics[alt={…}]` in both editions. Without a style-file change the long
description cannot become the HTML `<details>` block, so the alt text holds a one-sentence
summary followed by the long description (exactly what print does with `\figimage`). In HTML the
alt attribute is therefore longer than the 150-character target of §5. A `\figphoto{file}{alt}{long}`
command in `opchem-print.sty` and `opchemhtml.sty.ltxml` would fix this; not added (style files
not edited).

## Builds and checks (2026-11-12)

- Print: `build_print.ps1` after the final edit; veraPDF: `PASS ...\book\book_print.pdf ua2`.
  Figure 1.1 sits beside the Pressure subsection (page 3), Figure 1.9 beside the critical-constants
  paragraph (page 15), the "Image credits" page lists both (page 50). All three looked at in the PDF.
- HTML: `build_html.ps1` ("Conversion complete: No obvious problems"; the "No image processing
  module found for image sizing" warnings are LaTeXML's and the image sizes are still set).
  Both JPEGs are copied to `html/figures/thirdparty/` and load (2000 × 1612 and 691 × 980).
  Credits page: `Chx2.html`.
- axe-core 4.14 (`tools/axe/audit_all.js`, FILTER `/^(Ch1\.S1|Ch1\.S3|Ch1\.S4|Ch1|Chx2)\.html$/`):
  5 pages, 20 runs (320 px and 1000 px, details closed and open), no violations, no overflow
  at 320 px.
- HTML look: the browser pane was hidden, so screenshots failed after the first partial one; the
  image elements were checked by script (loaded, centered, 540 px wide). The Leiden photo shows
  540 × 766 px in HTML because `figure img` is 100% wide up to 30rem; a narrower portrait would
  need a CSS rule (style file not edited).

## Step 2: conversion to \figphoto (2026-11-12, after the orchestrator added the command)

- Both figures now use `\figphoto{file}{short alt}{long description}`: alt text one sentence
  ("Engraving of two teams of horses pulling in opposite directions on a small metal sphere while
  onlookers watch." / "Black-and-white photograph of two men beside the helium liquefier, a tall
  assembly of glass vessels, pipes, and gauges."), the long descriptions unchanged as the third
  argument. The "Compromise on the long description" above is resolved.
- `\figphoto` sets every photo at full column width in print, so the Leiden portrait is now
  about half a page tall (it was 0.72 column width before); it reads well.
- The Leiden photo's US-status release blocker stays in `images.json` unchanged (the
  editor-in-chief decides).
- Rebuilt together with the Chapter 2 change (see `work/ch02/historical_images_log.md`):
  veraPDF `PASS ...\book\book_print.pdf ua2`; LaTeXML "Conversion complete: No obvious problems".
  HTML: each photo is followed by a "Long description" details element.
- The engraving was re-saved at 1600 × 1289 px (from the same original) while chasing the
  defect below; `images.json` records the new size. It made no difference to the defect.

### Open defect in the HTML pipeline (not fixed: `postprocess_html.py` is not mine to edit)

- For Figure 1.1, LaTeXML emits an extra `<div class="ltx_flex_break"></div>` before the closing
  `</div>` of the flex figure (in the full book build only; a one-page test of the same figure
  did not show it). `postprocess_html.py`, `figures()`, second regex, requires
  `</details>\s*</div>\s*</div>`, so the lazy `.*?</details>` runs on into Figure 1.2's
  details, and the wrappers of both figures end up mismatched. Result: the long description of
  Figure 1.1 sits after its caption but outside a valid figure structure, and axe reports
  `region` on Ch1.S1 (12 nodes, 14 with details open) at both widths. Figures 1.9 and 2.2 are fine.
- Tested fix (on a scratch copy of the raw LaTeXML output; all three photo figures then collapse
  to `<figure><img><figcaption><details>`, and the div counts balance): in that regex, replace
  `(<details class="figdetails">.*?</details>)\s*</div>\s*</div>` with
  `(<details class="figdetails">(?:(?!</figure>).)*?</details>)\s*</div>\s*(?:<div class="ltx_flex_break"></div>\s*)?</div>`.
- axe after the final build (Ch1, Ch1.S1, Ch1.S3, Ch1.S4, Ch2, Ch2.S1, Chx2 = Image credits;
  28 runs): only the `region` violations on Ch1.S1 above; no overflow at 320 px. Photos show at
  396 px wide in HTML (the new 22rem cap); Figures 1.9 and 2.2 have their "Long description"
  details element directly under the caption.
