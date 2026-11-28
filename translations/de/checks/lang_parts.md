# Language of parts (WCAG 2.1 SC 3.1.2, AA) and the half acre: German edition

2026-11-23, fix run (Claude Opus 5.5, `claude-opus-5-5`, high effort). Two fixes, then the
book rebuilt and gated.

## 1. The half acre (OS)

`src/ch00_opener.tex` now reads "auf vielleicht einem halben Acre (etwa
`\SI{\val{s03-fr-A}}{\metre\squared}`) beruhigte". `s03-fr-A` exists
(`book/compute/out/ch00_03.tex`: `\opchemsetval{s03-fr-A}{2000}`; `book/compute/ch00/ch00_03.py`
writes it as the half-acre area in m²). Section 0.3 uses the same key for the same thing ("half an
acre is about $A_s$ = 2000 m²", example and practice item P0.3). The English opener does not use it, so
the German opener now has one `\val` key that its English file lacks. `tools/numbers_de.py` would
fail on that ("\val keys only in German"), so it now has an allow list, `APPROVED_EXTRA =
{"ch00_opener": {"s03-fr-A": 1}}`, with OS's decision as the reason. Franklin's quoted half acre
in the Section 0.3 example stays a quote, as the text converts it two lines later.

## 2. The macro `\engl{...}`

One macro for English words in the German text, defined for both editions.

**Print** (`opchem-de.sty`):
```latex
\NewDocumentCommand\engl{m}{\leavevmode\foreignlanguage{american}{#1}}
\text_declare_purify_equivalent:Nn \engl { \use:n }     % inside an alt key: the text alone
\pdfstringdefDisableCommands{\let\engl\@firstofone}       % bookmarks: the text alone
```
and the wrapper (`tools/make_wrappers.py`) now passes babel the option `babel-metadata=tagging`:
`\PassOptionsToPackage{ngerman,main=ngerman,babel-metadata=tagging}{babel}`. babel already has
`american` loaded (`book/opchem-print.sty`: `\RequirePackage[american]{babel}`), so
`\foreignlanguage{american}` switches to American English hyphenation patterns; German hyphenation
never applies inside the span. With the option, babel (v26.15, `tagbabel.def`) wraps every
`\foreignlanguage` in a tagged structure element `Span` with `lang=\BCPdata{tag}`, which is `en-US`
for `american`. `\leavevmode` first, so a paragraph that `\engl` opens starts before the Span (as
the Spanish `\en` does).

**HTML** (`opchem-html-de.tex` loads the new binding `opchemhtml-de.sty.ltxml`):
```perl
DefConstructor('\engl{}', "<ltx:text class='opchem-en' xml:lang='en'>#1</ltx:text>", mode => 'text');
```
LaTeXML writes `<span class="ltx_text opchem-en" lang="en">`. `postprocess_de.py` (new function
`lang_en`) counts these elements, adds `lang="en"` to any `opchem-en` element that lacks it, and
prints "English spans lang=en N" in its summary line.

The first HTML form was `\lxWithClass{opchem-en}{#1}` plus `lang="en"` added by `postprocess_de.py`.
The Spanish pipeline then found that `\lxWithClass` puts its class on a whole paragraph and splits it
when the macro opens that paragraph. The German Chapter 4 HTML built that way had no split: the
number of `<p>` and `ltx_para` elements was the same as in the previous build (`build/html_ch04`)
on every page, and every span sat inside its paragraph. But none of the German spans opens a
paragraph, so the test could not show the failure. The binding was changed to a constructor
anyway, the same form as `translations/es/opchemhtml-es.sty.ltxml` (read only). Chapter 4 was then
built and gated again (below).

Limits:
- **The /Alt of a figure is one string.** `\figphoto`'s long description goes into the PDF /Alt
  together with the short alt (`alt={#3 #4}` in `book/opchem-print.sty`). A PDF text string has no
  language parts, so the English in the long descriptions of four figures (Thurston's page, the
  lettering in three photographs) is tagged in the HTML only. In print, `\engl` gives only its text
  there; without the purify rule the /Alt read "„americanPGM-free catalyst layer“" (test document,
  first try). The short alt of the Carnot figure, which quotes "Every one knows that heat can produce
  motion.", is an HTML `alt` attribute and is not tagged in either edition.
- `\engl` is not for `\term`, `\index` or headings. None of the tagged spans is in one.

## How the tag reaches the PDF and the HTML (evidence)

A test document in the scratchpad (same `\DocumentMetadata` and babel options as the German wrapper,
LuaLaTeX, MiKTeX of 2026-11-23). It covered `\engl` in running text, in italics, in a tcolorbox, in a
quote, in a caption, in an alt key and opening a paragraph. The structure tree was read with pypdf,
and the text of each Span came from its marked content via pdfminer. Result: 6 elements `/Span` with
`/Lang (en-US)` and the right words. All 6 have the same parent type (`/text-block`, the paragraph's
structure element), including the one that opens a paragraph. The catalog `/Lang` stayed `de-DE`.
The /Alt held the plain text.

Chapter 4 (`.\build_de.ps1 -Chapters 4 -Job de_ch04_lang`, final run with the constructor binding
and `\leavevmode`):
- veraPDF PDF/UA-2: **PASS**; catalog `/Lang` de-DE; 32 pages, as before the change; 0 overfull
  boxes (0 before).
- Structure tree: 3 `/Span` with `/Lang (en-US)`: "working substance" (p. 11), "coefficient of
  performance" (p. 15), "residual entropy" (p. 20); parent `/text-block` for all three.
- HTML: 5 elements with `lang="en"` (the 3 glosses and the 2 English quotations in the long
  description of Figure 4.6), e.g.
  `Arbeitsmedium (engl. <span class="ltx_text opchem-en ltx_font_italic" lang="en">working substance</span>), Dampf ...`;
  0 `opchem-en` elements without `lang`. Paragraph counts per page are the same as in the old build.
- German pass: 0 problems. Gate: veraPDF PASS, axe 48 runs 0 violations, reflow 0 pages wider
  than 320 px, numbers 13 files 0 problems, 0 fallbacks: **GATE PASSED (de_ch04_lang)**.

Chapters 0, 9, 20, 25 together (`-Job de_lang_test`, before the binding change): veraPDF PASS;
30 `/Span` en-US in the PDF, all with parent `/text-block`. The HTML had 34 `lang="en"` elements:
the 30 plus the 4 in long descriptions, which go to /Alt in print. Among them are the opener with the
acre, the `\texttt` program output, the caption with Kennedy Space Center and the CCCBDB name across
a line break. 0 overfull boxes; German pass 0 problems.

## Tagged spans (143 in 70 files)

106 "engl. *…*" glosses (every one in the German sources; "englisch *quenching*" in 23.2 included),
wrapped as `engl. \engl{\textit{…}}`; where a gloss gives two English forms joined by "und" or
"oder", both are wrapped. 37 more: the requested acronym expansions and Thurston's page; names of
institutions, a database, a journal, a license, a program window and program output; English
words quoted in the text; English lettering described in long descriptions.

- `ch00_01.tex` (2): 237: Calories; 334: reaction
- `ch00_02.tex` (3): 337: root mean square; 384: initial; 384: final
- `ch00_03.tex` (3): 76: surface; 103: cup; 126: Nature
- `ch01_01.tex` (1): 282: mole fraction
- `ch01_02.tex` (5): 8: Royal Society; 42: kinetic model; 131: root-mean-square speed; 154: Royal Society; 156: Philosophical Transactions
- `ch01_03.tex` (2): 23: compression factor; 101: excluded volume
- `ch01_04.tex` (1): 133: critical
- `ch02_01.tex` (1): 32: isolated system
- `ch02_04.tex` (1): 140: heat-capacity ratio
- `ch02_05.tex` (1): 58: internal pressure
- `ch03_01.tex` (8): 64: transition; 67: vaporization; 70: fusion; 72: sublimation; 183: reaction; 185: combustion; 189: mole of reaction; 198: extent of reaction
- `ch03_02.tex` (2): 20: formation; 334: atomization
- `ch03_03.tex` (1): 199: differential scanning calorimetry
- `ch04_03.tex` (4): 24: working substance; 111: Thurston's page, "III. Reflections on the motive-power of heat … and of which" (long description); 118: its footnote, "* Sadi Carnot's Réflexions … is reproduced." (long description); 398: coefficient of performance
- `ch04_04.tex` (1): 352: residual entropy
- `ch05_01.tex` (2): 64: Helmholtz energy; 138: Gibbs energy
- `ch06_01.tex` (2): 29: polymorphs; 59: phase boundary
- `ch06_04.tex` (1): 326: nucleation
- `ch07_03.tex` (3): 215: boiling; 216: freezing; 413: Hypertonic, Isotonic, Hypotonic (long description)
- `ch07_04.tex` (2): 79: tie line; 209: theoretical plate
- `ch07_05.tex` (1): 257: ionic atmosphere
- `ch08_03.tex` (2): 33: acid; 288: solubility product
- `ch08_04.tex` (1): 77: ICE table
- `ch09_01.tex` (1): 113: cell potential
- `ch09_02.tex` (1): 24: standard hydrogen electrode
- `ch09_03.tex` (5): 151: PGM-free catalyst layer; 153: Pt catalyst layer; 156: Gas diffusion layer (GDL) (the three in a long description); 340: concentration cell; 371: membrane
- `ch10_01.tex` (2): 38: rate of reaction; 114: rate constant
- `ch10_03.tex` (2): 376: rate-determining step; 409: Euler method
- `ch10_04.tex` (1): 85: least-squares fit
- `ch10_05.tex` (3): 74: pre-equilibrium; 130: steady-state approximation; 415: falloff
- `ch11_01.tex` (3): 80: collision theory; 116: Jet Propulsion Laboratory; 411: potential-energy surface
- `ch11_02.tex` (5): 92: catalyzed; 140: fractional coverage; 262: turnover number; 334: catalytic proficiency; 507: apparent
- `ch11_03.tex` (3): 96: positive feedback; 555: PYREX USA; 556: BOTTOM (both in a long description)
- `ch12_01.tex` (1): 32: flux
- `ch12_02.tex` (2): 190: random walk; 207: mean square displacement
- `ch13_01.tex` (2): 161: angular wavenumber; 340: path difference
- `ch13_02.tex` (2): 371: stopping potential; 403: work function
- `ch13_04.tex` (2): 9: Bell Telephone Laboratories; 19: Bell Laboratories
- `ch14_01.tex` (1): 94: Hamiltonian
- `ch14_04.tex` (1): 362: bracket
- `ch15_02.tex` (3): 126: degeneracy; 395: scanning tunneling microscope; 543: corral
- `ch16_03.tex` (1): 119: spherical harmonics
- `ch17_02.tex` (1): 483: boundary surface
- `ch17_03.tex` (1): 234: spin–orbit coupling
- `ch18_01.tex` (1): 32: trial function
- `ch20_02.tex` (1): 387: HOMO–LUMO gap
- `ch20_03.tex` (5): 92: basis set; 214: Slater-type orbital from three Gaussians; 244: polarization functions; 257: polarized valence double, triple, and quadruple zeta; 292: Computational Chemistry Comparison and Benchmark Database
- `ch20_03_solutions.tex` (1): 64: @RHF Final Energy (program output)
- `ch20_04.tex` (7): 96: coupled cluster with singles and doubles; 141: level of theory; 157: exchange–correlation; 271: scale factor; 454: Miniforge Prompt; 539: Final optimized geometry and variables; 544: Harmonic Vibrational Analysis (the last two program output)
- `ch21_01.tex` (1): 97: improper rotation
- `ch21_02.tex` (1): 193: symmetry species
- `ch21_03.tex` (2): 170: normal mode; 201: vibration
- `ch22_01.tex` (2): 149: absorbance; 151: molar absorption coefficient
- `ch22_02.tex` (3): 103: symmetric rotor; 103: symmetric top; 289: centrifugal distortion
- `ch22_03.tex` (1): 262: hot band
- `ch22_04.tex` (1): 251: induced
- `ch22_05.tex` (4): 67: stretch; 69: bend; 163: exclusion rule; 163: mutual exclusion
- `ch23_02.tex` (2): 46: internal conversion; 249: quenching
- `ch23_03.tex` (2): 11: Hughes Research Laboratories; 39: light amplification by stimulated emission of radiation
- `ch24_02.tex` (3): 69: chemical shift; 75: reference; 77: parts per million
- `ch24_03.tex` (1): 296: magnetic resonance imaging
- `ch25_01.tex` (1): 84: weight
- `ch25_02.tex` (1): 38: partition function
- `ch25_03.tex` (2): 475: Liquefied hydrogen, flammable gas (long description); 482: Kennedy Space Center (caption)
- `ch25_04.tex` (1): 380: National Bureau of Standards
- `ch27_01.tex` (1): 21: transition-state theory
- `ch27_02.tex` (1): 414: falloff
- `frontmatter_authors.tex` (3): 32: Cottrell Family Professor of Chemistry; 32: Florida State University; 38: American Association for the Advancement of Science
- `frontmatter_copyright.tex` (1): 13: Creative Commons Attribution 4.0 International
- `frontmatter_preface.tex` (1): 28: NIST Chemistry WebBook

How the candidates were found: grep for `engl.`, `englisch`, `Englisch`; a scan of every line for
English function words (the, of, and, with, for, from, by, is, that, which, on, to); a scan for runs
of capitalized words that hold an English institution or title word (University, Laboratory,
Society, Database, Bureau, Center, Transactions, ...); and a scan of every `\textit`, `\emph`,
`\texttt` and „…“ quotation without umlauts.

Left untagged, by the brief or by judgment: names of people and their titles (Lord Kelvin, Lord
Rayleigh); places (Clapham Common, New York, Malibu); symbols and units; English loanwords and
locked German terms (HOMO, LUMO, Intersystem Crossing, Quantum Corral, Fork, Pull Request,
Spin-up); program and file names that are not English words (Psi4, Python, conda, numpy.roots) and
command lines in `\texttt` (code, not prose); the short alt text of Figure 4.6 (an attribute).

Not English, so outside this brief, but also WCAG 3.1.2 parts: the French in Section 4.3 (the
title *Réflexions sur la puissance motrice du feu*, „météores“, „la chute des pluies et des autres
météores“) and the Dutch quotation „Meneer ontvangt niet“ in Section 26.2 (`src/ch26_02.tex`,
line 453). They would need `french` and `dutch` loaded in babel and macros like `\engl`. Also
outside the brief: the back matter that `backmatter/make_back_de.py` generates (data sources and
image credits keep their English titles as published).

## Files changed

`src/ch00_opener.tex` and the 69 source files listed above; `opchem-de.sty`; `opchem-html-de.tex`;
`opchemhtml-de.sty.ltxml` (new); `postprocess_de.py`; `tools/make_wrappers.py`;
`tools/numbers_de.py`. Nothing in `book/`. Nothing committed.

## Whole book (`.\build_de.ps1 -Book`, `.\gate_de.ps1 -Book`)

GATE_RESULT_PLACEHOLDER
