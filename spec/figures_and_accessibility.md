# Figures and accessibility

Version 0.1 (2026-11-11). Draft for the editor-in-chief's approval on sprint days 1–2.
Target: WCAG 2.1 AA for the HTML edition; a tagged PDF as far as the toolchain allows.

## 1. Where figures come from

Every figure is made from source files in the repository; nobody edits a figure file by hand.

| Kind of figure | Tool | Output |
| --- | --- | --- |
| Plots of data or functions | Python/matplotlib, one function per figure in the section's compute script (`compute/chNN/NN_SS.py`) | PDF (print), SVG (HTML), CSV of the plotted data |
| Schematics: energy-level diagrams, potential curves, MO diagrams, thermodynamic cycles, apparatus outlines | TikZ, one standalone `.tex` file per figure in `figures/src/`: LuaLaTeX to PDF; for SVG, XeLaTeX with TikZ's `pgfsys-dvisvgm.def` driver to XDV, then `dvisvgm --font-format=woff2` (text kept as text). Converting the PDF with `dvisvgm --pdf` turns all text into paths; do not use it. Script: `design_samples/book_test/build_figures.ps1` | PDF, SVG |
| Chemical structures | chemfig in a standalone file, same pipeline as TikZ (tested); RDKit (Python) not installed yet | PDF, SVG |
| Orbitals, 3D molecules | rendered from computed data in Python; the HTML edition may add an interactive viewer | PDF/PNG, SVG |
| Hand-drawn illustrations (realistic apparatus, cartoons) | rare; commissioned from a human illustrator under CC BY 4.0, with the contract on file | PDF, SVG |
| Historical images (an experiment, apparatus, event or historical result that teaches something; never a bare portrait) | third-party images under §1a; at most one per section, only where the text already tells that piece of history; writers add them while drafting (OS, 2026-11-12) | as supplied |
| Modern scientific images (micrographs, spectra, photographs of samples and instruments, such as the quantum-corral image in Chapter 15) | third-party images under §1a (OS, 2026-11-21) | as supplied |

- **No AI-generated images.** The science is often subtly wrong, and the rights are unclear
  for a CC BY book.
- Each figure produces, before the section counts as done: the image (PDF and SVG), a caption
  (`style_guide.md` §11), alt text and, for figures that carry information, a long
  description (§5), and for data plots the CSV of the plotted data.
- Plots computed from a model say so in the caption ("computed from the van der Waals
  equation"); plots of measured data say "measured". The sources themselves go in the
  registry, not in the caption.
- Schematics are the weakest area for agents: every schematic gets a human editor's review,
  and an unclear one is cut rather than shipped (§4).

## 1a. Third-party images (for example from Wikimedia Commons)

**Historical images: when to use one** (OS, 2026-11-12: "writers should add them now and
sparingly. don't just show an old portrait, though."):
- Show an experiment, apparatus, event or historical result that teaches something, for example
  von Guericke's Magdeburg hemispheres for atmospheric pressure. A bare portrait is not enough.
- At most one per section, and many sections have none. Use one only where the text already
  tells that piece of history; do not add history to make room for an image.
- Every rule below applies. A writer who cannot verify the license on the file page proposes
  the image in the writer note instead of adding it.
- Raster images (JPEG, PNG in `figures/thirdparty/`) go into a numbered figure with
  `\figphoto{file.jpg}{short alt text}{long description}`; the HTML edition shows the long
  description in a details element.

| License | Use |
| --- | --- |
| Public domain, CC0 | allowed |
| CC BY | allowed, with credit |
| CC BY-SA | case by case, unmodified only; it complicates reuse by departments that fork the book |
| CC BY-NC, CC BY-ND, "all rights reserved", "fair use" | never |

- **Check the license on the file page itself**, not by assumption; Wikimedia tags are
  occasionally wrong. For public-domain claims, prefer images marked public domain both in the
  US (published before 1931, as of 2026) and in the country of origin (usually the creator's
  death plus 70 years).
- **Look at the image itself before using it.** Commons scans are sometimes copied from stock
  agencies and carry faint watermarks (the first Carnot portrait tested had them). A watermarked
  or damaged scan is a release blocker: find a clean reproduction of the same work.
- **Record every image** in `registry/images.json`: file, source URL, title, creator, date,
  license, license URL, date checked, any modification, and any release blockers. The image
  credits pages in the back matter are generated from it (`compute/make_credits.py`).
- **Historical statements** next to an image (names, dates, what someone did) carry a checked
  source in the data registry's `history` section, like every other fact.
- **Accessibility rules are the same as for our own figures:** alt text, and a long
  description when the image carries information.

## 2. One message per panel

- Each panel makes one point; the caption's first sentence states it.
- No titles inside the figure (the caption does that), no 3D effects, no shadows,
  no decorative elements, no gridlines unless values must be read off.
- Prefer labels written next to the lines over a legend.
- Multi-panel figures only when the panels are compared directly; label them (a), (b)
  in the upper left.

## 3. Look

- **Sizes:** one column 3.25 in wide; full width 6.9 in. Height as the content needs.
- **Fonts:** sans serif (Arial/Helvetica or TeX Gyre Heros), 8–9 pt at final size; math in
  the same font: matplotlib `mathtext.fontset = "custom"` with `mathtext.rm`, `.it`, `.bf`
  set to Arial. Never `"stixsans"`: matplotlib embeds STIX glyphs (minus sign, parentheses)
  without a Unicode map, and the PDF fails PDF/UA-2. TikZ: `\setmathfont{FiraMath-Regular.otf}`,
  then `\setmathfont[range=it/{latin,Latin}]{texgyreheros-italic.otf}` and
  `\setmathfont[range=up/{latin,Latin,num}]{texgyreheros-regular.otf}`, so math letters match
  the TeX Gyre Heros labels (a serif math *V* after a sans "d" looked wrong; OS, 2026-11-11).
  The Greek ν (U+03BD, U+1D708) comes from STIX Two Math in every figure, as in the text
  (`formatting.md` §11; OS, 2026-11-21).
- **Axes:** labels in quantity-calculus form with the name spelled out: "Pressure, *p*/bar",
  "Reduced volume, *V*<sub>r</sub>". Ticks point inward. Line widths 1.2–1.6 pt for data,
  0.6–0.8 pt for reference lines.
- **Color palette, figures with up to four data series.** Garnet and a darkened gold give
  a gentle FSU hint; accessibility decides everything else. Use the colors in this order,
  always with the matching dash pattern:

  | Series | Color | Hex | Contrast on white | Dash pattern (matplotlib) |
  | --- | --- | --- | --- | --- |
  | 1 | garnet | #782F40 | 9.2 | solid `"-"` |
  | 2 | steel blue | #2E6DA4 | 5.5 | dashed `(0, (5, 2))` |
  | 3 | dark gold | #946A00 | 4.9 | dash-dot `(0, (6, 2, 1.5, 2))` |
  | 4 | navy | #1B3A5C | 11.6 | dotted `(0, (1.2, 1.6))` |

  All four pass 4.5:1, so each may also color its own direct label. Tested under simulated
  protanopia, deuteranopia and tritanopia (Machado et al. 2009): the closest pair is garnet
  vs navy for protanopes (CIE76 ΔE ≈ 21); every other pair differs more. Teal was rejected
  because tritanopes confuse it with the blue. Example: `design_samples/make_four_color_fig.py`.
- **Fills and shaded bands:** FSU gold #CEB888 or the gold tint #E7DCC4. Never use gold as a
  line or as text (about 1.9:1 on white).
- **Axes, ticks, labels:** slate #2C2A29. Reference lines (zero, ideal-gas limit) in
  #565554, thin and dotted. Slate is never a data series (it is too close to garnet for
  protanopes, ΔE ≈ 9.5).
- **Color palette, figures with five or more series:** Okabe–Ito, which readers with
  color-vision deficiencies can tell apart. Use in this order:

  | Use | Name | Hex |
  | --- | --- | --- |
  | 1 | blue | #0072B2 |
  | 2 | vermillion | #D55E00 |
  | 3 | bluish green | #009E73 |
  | 4 | orange | #E69F00 |
  | 5 | reddish purple | #CC79A7 |
  | 6 | sky blue | #56B4E9 |
  | 7 | black | #000000 |

  Do not use yellow (#F0E442) for lines on white. Never mix the two palettes in one figure.
  The pilot chapter's red–green pairings must be replaced when it is ported.
- **Never color alone.** Lines that must be told apart also differ in dash pattern, marker
  or a direct label, so the figure still works in grayscale print.
- **Fonts in figure files:** set matplotlib `pdf.fonttype = 42` (TrueType) and
  `svg.fonttype = "none"` (text stays text). The default Type 3 fonts fail PDF/UA checks.
- **Before accepting a figure, look at the rendered image.** Labels must not overlap curves,
  each other or the axes. Fix the placement in code and render again.

## 4. Schematics and conceptual illustrations

- Diagrams such as energy-level schemes, apparatus sketches and molecular pictures are
  also drawn by code (matplotlib or SVG), with every label as real text, not an image.
- They are the weakest area for agents, so each schematic gets a human editor's review.
  When a schematic is unclear, cut it rather than ship it.
- **Apparatus layout** (learned from the bomb calorimeter, 2026-11-11): put instruments that
  reach in from outside (stirrer, thermometer, probes) on one side and all part labels on the
  other, so no leader line crosses an instrument. Leader lines are thin and straight, labels
  never sit on a line, and the caption says "Schematic, not to scale".
- **Energy-flow diagrams** draw band widths from computed values (the compute script writes a
  `*_values.tex` file the TikZ figure inputs), never from guessed proportions.
- The agent must render every schematic and look at it before handing it on. In the test,
  each schematic needed two or three rounds of fixes for overlapping labels and crossing lines.

## 5. Alt text and long descriptions

- **Alt text:** one sentence of at most about 150 characters, saying what kind of figure it is
  and its message. Example: "Graph of compression factor against pressure: Z dips below 1 for
  CO₂ and N₂ before rising above 1 at high pressure."
- **Long description**, required for every data figure: the axes and their ranges, each curve
  or data set and its trend, and the key values a sighted reader would take from it. Written
  as prose, 50–150 words.
- Do not start alt text with "Image of" or "Figure showing"; screen readers already announce it.
- **In the LaTeX source** every figure image is `\figimage{file}{alt text}{long description}`
  (an empty third argument only for purely decorative or self-explanatory images).
  - Print/PDF: the figure's Alt text is the alt text followed by the long description.
  - HTML: `<img alt>`, then after the caption a collapsible "Long description and data"
    section holding the long description and a table built automatically from `file.csv`
    (the compute script's output), with a CSV download link. The table sits in a
    keyboard-focusable scroll container so it never widens the page at 320 px.
- **Alt text and long descriptions are literal text.** Write Unicode characters (en dash –,
  minus −, subscript digits only if needed); TeX shortcuts such as `--` or ``` `` ``` are not
  converted and reach the reader as typed. Numbers in a long description come from the compute
  script through `\val{key}`, like numbers in the text.
- Schematics and structures have no CSV; the HTML then shows "Long description" only.

## 6. Interactive elements (web edition only)

- Built from a fixed set of templates (slider plot, runnable Python cell, 3D viewer), not
  designed one at a time. About 10 showcase interactives in version 1.0.
- Every control works from the keyboard, has a visible focus outline and an accessible name,
  and announces value changes to screen readers.
- Each interactive has a static equivalent: in print, a figure showing representative settings
  plus a QR code with the URL also printed as text; in HTML, a text description of what
  changes as the control moves.
- An interactive element is not done until its static equivalent and description exist.
- **First template, tested 2026-11-11** (`design_samples/book_test/tryit/mb_speeds.js`): the
  source writes `\tryit{name}{description}`. Print shows a short "Try it in the web edition"
  note next to the static figure. HTML gets a labeled native range slider (keyboard: arrows,
  Home, End) with `aria-valuetext`, a polite live readout sentence, and an SVG plot whose
  `aria-label` repeats that sentence. All physical values come from a JSON file written by the
  compute script, never typed into the JavaScript.

## 7. Accessibility rules for all content

- Headings are nested in order (no skipped levels) and are real headings, not bold text.
- Math is MathJax with assistive MathML in HTML; never an image of an equation or of text.
- Tables have marked header rows and no layout use (see `formatting.md` §8).
- Contrast: at least 4.5:1 for text and 3:1 for meaningful graphics against their background,
  including inside colored boxes.
- Link text says where it goes ("NIST Chemistry WebBook"), never "click here".
- The HTML sets the page language (`lang="en"`).
- Color, position or shape alone never carries meaning, in figures or in text
  ("the red curve" must also be "the dashed curve" or named directly).

## 8. Checks

| Check | How | When |
| --- | --- | --- |
| HTML accessibility | axe-core run in continuous integration | every build; failures block the merge |
| PDF tagging and PDF/UA-2 | veraPDF 1.30 (`--flavour ua2`) on every chapter PDF; must PASS | every build of a chapter |
| Alt text, long description, CSV present | build script check | every build |
| Contrast of box colors | automated contrast check on the theme | when the theme changes |
| Screen-reader test | a human with NVDA or JAWS and VoiceOver, on a sample of sections per chapter | wave 1, wave 2, release |

Claims of compliance in the book or the paper cover only what these checks have shown.
