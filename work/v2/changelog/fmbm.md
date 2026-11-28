# Changelog, front matter and back matter (version 2)

Lead and editor: front- and back-matter lead (Opus 5.5), 2026-11-22, sandbox `sandboxes/v2fmbm` (front matter,
Chapter 0, back matter; it already held the merged book-level infrastructure). Line numbers are those of
`book/src/<file>` and `book/compute/<file>` at tag `v1.0`. The items the infrastructure engineer did (PC-002, PC-003,
PC-078, PC-205–PC-210, PC-225, PC-356–PC-361, PC-363, PC-432, PC-809, PC-823–PC-826, PC-868, NEW-bm-1 to NEW-bm-4,
D18, D51 and the rest of `work/v2/infra_log.md`) are not repeated here; the letter answers them from its log.

Files changed: `src/frontmatter_title.tex`, `frontmatter_copyright.tex`, `frontmatter_preface.tex`,
`frontmatter_instructors.tex`, new `src/frontmatter_version.tex`; `compute/make_data.py`, `compute/make_credits.py`,
`compute/make_constants.py`; `registry/data.json` (two entries); generated `src/data.tex`, `src/credits.tex`,
`src/frontmatter_constants.tex`. New files for the repository root and `book/fonts/` (prepared in the sandbox, not
in `book/`): `LICENSE`, `LICENSE-content.md`, `CITATION.cff`, `fonts/README.md`, `fonts/TeXGyre-GUST-FONT-LICENSE.txt`
and three TeX Gyre manifests.

| item IDs | file:line (v1) | change (old → new, short) | kind |
| --- | --- | --- | --- |
| OS [001], D2, OS [003], PC-001 | src/frontmatter_version.tex (new) | One file sets the version (2.0), the date (November 2026), the HTML address, the two DOI placeholders and the two D7 count placeholders for both editions; input at the top of the title page | new content |
| OS [001], D2 | frontmatter_title.tex:17 | "Version 1.0, [month year]" → "Version \opchemversion, \opchemdate" (prints "Version 2.0, November 2026") | fix |
| D1, OS [002] | frontmatter_copyright.tex:21–22 | Citation "O. Steinbock and Claude Opus 5.5, *Physical Chemistry …*, version 1.0 ([month year]), https://doi.org/[Zenodo DOI]" → "O. Steinbock, *Physical Chemistry: A living, adaptable textbook*, version 2.0 (November 2026), written with Claude Opus 5.5 (Anthropic), https://doi.org/[version DOI, to come]" (order after style flag S3) | fix |
| D3, OS [003], PC-001 | frontmatter_copyright.tex:22, 28; frontmatter_instructors.tex:72 | "[Zenodo DOI]" → the version DOI (citation; copyright-page row "This version (Zenodo)") and the concept DOI (row "All versions (Zenodo)"; Changing this book), both clearly marked placeholders ("[version DOI, to come]", "[concept DOI, to come]") in `frontmatter_version.tex` until OS reserves the Zenodo record. One labeled row per DOI (build flag B1: an empty first cell became an empty HTML row header) | fix |
| D4, OS [003], PC-001 | frontmatter_copyright.tex:26; frontmatter_instructors.tex:73 | "[book's own web address]" → https://osteinbock.github.io/PChemTextbook/ (one macro). On the copyright page ", hosted on GitHub Pages" is dropped: the address names the host, and with it the row ran 19 pt past the text block. Repository and issue links printed unchanged; they work once the repository is public at the release | fix |
| D5, OS [003], PC-001 | frontmatter_copyright.tex:14, 17–19; frontmatter_instructors.tex:73–74 | "The text and figures" → "The text, figures, and data collections" (also in Changing this book, style flag S10); "licensed under [the MIT License]. Historical images … keep their own licenses, …" → "licensed under the MIT License. Both licenses are in the repository, in the files LICENSE-content.md and LICENSE. The fonts have their own licenses, stored beside the font files, and historical images and photographs by others keep their own licenses, which are listed in the Image credits at the end of the book." | fix |
| D5 | LICENSE, LICENSE-content.md (new, repository root) | MIT license (© 2026 Oliver Steinbock) for scripts and build files; CC BY 4.0 notice for text, figures and the data collections, with what it does not cover | new content |
| D5 | fonts/README.md, fonts/TeXGyre-GUST-FONT-LICENSE.txt, fonts/MANIFEST-TeX-Gyre-{Termes,Heros,Termes-Math}.txt (new) | GUST Font License and manifests beside the TeX Gyre files (copied unchanged from MiKTeX); README names the license of each font file (STIX Two Math's OFL text was already there; Inter is not in the repository) | new content |
| D1 | CITATION.cff (new, repository root) | GitHub "Cite this repository" file: OS as author, version 2.0, "written with Claude Opus 5.5 (Anthropic)"; DOI and release date to add when reserved | new content |
| D6, NEW-fm-1 | frontmatter_copyright.tex:33–35 | "…following rules written for this book, and were reviewed in part by Oliver Steinbock." → "…following rules written for this book, and Oliver Steinbock reviewed samples of them as they were written. Version 2 was revised in response to his reading of the whole of version 1 and to an independent review by ChatGPT (OpenAI); a reply letter in the repository answers every point." | fix |
| D30 (accuracy ripple) | frontmatter_copyright.tex:51 | Colophon "Typeset … in TeX Gyre Termes and TeX Gyre Heros; cover in Inter." → "…TeX Gyre Heros, with the Greek ν from STIX Two Math; cover in Inter." (the infrastructure now embeds STIX Two Math for ν) | fix |
| D34 | frontmatter_preface.tex:24–25 | New sentence after "…computed by a short script from those values.": "Values that the book calls measured include evaluated reference data, such as the fluid properties that the NIST Chemistry WebBook computes from reference equations fitted to many experiments." (requested by the Chapter 1, 2, 5 and 9 leads) | new content |
| OS [023] | frontmatter_preface.tex:34–36 | "Math notes explain each mathematical step …, so that no one has to turn to an appendix in the middle of an argument." → OS's exact wording "Math notes show each mathematical step …, in the middle of an explanation." | style |
| D47, OS [151] | frontmatter_preface.tex:43 | "Each chapter closes with Practice items and harder Challenges." → "Each chapter closes with conceptual and numerical Practice items and harder Challenges." | clarity |
| D7, NEW-fm-2, D6 | frontmatter_preface.tex:70–77 | TODO comment and "The agents made mistakes, and the checkers caught most of them." → "…and their checkers caught many of them."; new sentence after the nitrogen dioxide example: "Oliver Steinbock then read all of version 1, and an independent review by ChatGPT (OpenAI) found [N] errors and [M] smaller problems in its 630 pages; version 2 answers both reviews." N and M are placeholders (`\opchemreviewerrors`, `\opchemreviewproblems`) until the reply letter gives the confirmed counts. "as they do in every first edition" → "as they do in every textbook" (version 2 is not a first edition) | fix |
| D2, OS [001] | frontmatter_preface.tex:81–82, 89 | "The book you are reading is version 1.0, completed in [month year], and later versions will build on it as readers and instructors correct and extend it." → "…is version 2.0, completed in November 2026. It corrects and extends version 1.0, and the reply letter in the repository lists every change. Later versions will build on this one as readers and instructors improve it." (style flag S1); signature date "[month year]" → "November 2026" | fix |
| OS [024] | compute/make_constants.py:267 (frontmatter_constants.tex:7) | "The relative uncertainty is the CODATA relative standard uncertainty." → OS's exact wording "The relative uncertainty is the estimated uncertainty divided by the value of the constant, using values recommended by CODATA." | style |
| OS [148] | compute/make_data.py:930 (data.tex:3) | The Data opening paragraph starts with `\noindent` (no indent) | style |
| OS [148] | compute/make_data.py:944 (data.tex:5) | Small space before the "Substances" heading: `\vspace{20pt plus 3pt minus 2pt}` before it (the heading's own 14 pt above becomes 20 pt) | style |
| OS [150] | compute/make_data.py:963–964 (data.tex, Sources lead) | `\vspace{4pt}` between the Sources lead and the first source | style |
| D34 | compute/make_data.py:936 (data.tex:3) | New sentence in the Data opening: "Values that the text calls measured include evaluated reference data, such as fluid properties computed from reference equations fitted to many experiments." | new content |
| PC-521 | compute/make_data.py:945–949 (data.tex:6) | 52-word Hill-order sentence → five sentences, one rule each ("The cards are sorted by formula in Hill order. A formula with carbon lists carbon first, then hydrogen, then the other elements alphabetically. A formula without carbon lists all its elements alphabetically. A neutral species comes before its ions. Proteins and biochemical reactants … come last, alphabetically by name.") | clarity |
| PC-204 | registry/data.json `species.C._name`; compute/make_data.py:554 (conditions), :834 (thermo_table) | Card title "C carbon atom" → "C carbon"; the graphite rows "S°m(s)", "Vm(s)" → "S°m(s, graphite)", "Vm(s, graphite)" (read from the entries' conditions, never for a diamond row); Table D.1 "C(s)" → "C(s, graphite)" | fix |
| OS [149] | compute/make_data.py:910–921 (ie_table) | Table D.5 gains a column "Term symbol of the ground level", from the registry's ASD `ground_level` in the notation of Section 18.4 (²P₁/₂), without ASD's odd-parity mark | new content |
| PC-077 | compute/make_data.py:917–918 | D.5 caption "First ionization energies of the atoms, in order of atomic number: the energy rises across each period and drops at the first atom of the next." → "Ionization energy generally rises across a period and drops at the first atom of the next, but boron falls below beryllium and oxygen below nitrogen, and aluminum, sulfur, and gallium repeat the pattern in the next periods (Section 18.3). The table lists the first ionization energies of the atoms from hydrogen to rubidium and of five heavier atoms, in order of atomic number." Range and count computed from the registry rows; the script reports a problem if one of the five named dips does not hold (science flag S2, style flag S2) | fix |
| PC-076 | compute/make_data.py:794 (table_tex), :950–962 (data_tex) | Float pages of the comparison tables are top-aligned: the generator sets `\@fptop` (and `\@dblfptop`) to 0pt after the Comparison tables heading and restores the kernel default after the Sources heading, guarded by `\ifcsname` for LaTeXML; placement stays `[!htbp]` (a first try with `[!ht]` changed nothing, build flag B3) | layout |
| PC-813 (Table D.3 part) | compute/make_data.py:222–248 (reaction) | Half-reactions in Table D.3 written as the chapters write them, `$\mathrm{Pb^{2+}(aq)}+2\,\mathrm{e^-}$ ${}\rightarrow\mathrm{Pb(s)}$`: each species and the left side one formula, split before the arrow into two math pieces so the longest row wraps at 320 px (build flag B2), instead of text with separate math scripts and a separate math arrow | accessibility |
| PC-660 | registry/data.json `species.MnO4^-.absorption_mcbeath.source` and `.note` | Source cut to the citation with its DOI (checked on Crossref, 2026-11-22); the institutional URL with the trailing colon and the quoted CC BY-NC-ND abstract sentence leave the source; the note keeps the check record without the quotation | fix |
| PC-866 | compute/make_data.py:444–480 (full_sources, new DATASET_LINKS) | Sources link the dataset pages instead of host home pages: NIST masses → https://physics.nist.gov/Comp (NIST's short link, which opens the database page nist.gov/pml/atomic-weights-and-isotopic-compositions-relative-atomic-masses; the long address overran its column by 63 pt); NIST SRD 108 → nist.gov/pml/handbook-basic-atomic-spectroscopic-data; LNHB → lnhb.fr/home/nuclear-data/nuclear-data-table/; IAEA Nuclear Data → the LiveChart of Nuclides page. Each page opened on 2026-11-22 | fix |
| PC-867 | compute/make_data.py (DATASET_LINKS) | CDMS source links the entry documentation page (cdmsinfo?file=e028503.cat; already recorded in the registry) instead of the raw catalog file | fix |
| D28, NEW-bm-6 | compute/make_data.py:960 | Placeholder comment "Character tables … come here with Part IV" removed; nothing printed changes | fix |
| NEW (chapter merges) | compute/make_data.py (LABELS, SRC_RULES, WORKFLOW) | Curated labels for three registry entries that the Chapter 6 and 8 leads added after the infrastructure run (`species.He.lambda_point_svp`: "Lambda-point temperature (liquid helium-4, on the vapor-pressure curve)"; `species.AgCl.log_beta1_aq_wateq4f`, `log_beta2_aq_wateq4f`: "log₁₀K of formation of AgCl(aq) from Ag⁺(aq) and Cl⁻(aq) (298.15 K)" and the AgCl₂⁻ analog); short source names "WATEQ4F" and "BIPM ITS-90"; the BIPM entry's check record (page and quotation) is not printed (D51). Without the labels the generator stops (NEW-bm-1) | fix |
| PC-211, NEW-bm-5 | compute/make_credits.py:2–20 | Each credit's place is found in the section files (the `\figphoto` that shows the file and the figure label around it) and printed as "Section~\ref{…}, Figure~\ref{…}"; the two Chapter 25 credits now carry Figures 25.3 and 25.8; credits follow the order of the book; an image not yet shown by a section falls back to the registry's `used_in` and is reported. The registry's single-quoted titles and license text print with US double quotes (style flag S12) | fix |

| OS [013] (pass 1, style flag S5) | compute/make_data.py (Data opening, D.4 caption, LABELS, `and_list`); CITATION.cff | Serial comma in the generated prose: "thermochemical, structural, spectroscopic, and electronic data", "the molecules, ions, and atoms", "…its anharmonicity correction, and the equilibrium rotational constant", 15 curated labels (for example "pressure, amount density, and phase", "Nuclear spin, natural abundance, and magnetic moment" through `and_list`), "Mean activity coefficient, osmotic coefficient, and water activity by molality" | style |

Fix step (same agent, after the four checkers): 19 flags accepted, 1 deferred, 0 rejected
(`work/v2/flags/fmbm_editor_log.md`); the rows above show the final wording.

## Not done here, and why

- **OS [148], card gap** (6 pt → about 10 pt between data cards): the gap is set in the `datacard` environment in
  `book_print.tex`, a wrapper this lead may not edit. Needed elsewhere.
- **OS [148], the macro fix**: the lost space after every starred chapter opener (Preface, Changing this book, Data,
  Solutions, Image credits) belongs in `\opchemchapterstar` (`opchem-print.sty`). The hand-set space in the Data
  generator follows the preface's existing workaround; if the macro is fixed, both hand-set spaces go.
- **OS [150], link check**: the space before the first source is added; the sentence "All links were checked on …"
  needs a scripted check at the release (a `tools/` script), so it is left for the release step (question).
- **PC-736, PC-827, PC-828** (accessible names of tables and data cards in the HTML, heading role of card titles in
  print, the header row of one-row cards): all in `postprocess_html.py` and `book_print.tex`. Needed elsewhere.
- **PC-810** (Used-in lists from recorded reads): needs `compute/registry.py` (shared by every chapter script) to log
  the reads and every chapter script to run after the last merge. Needed elsewhere, after the chapter merges.
- **PC-362, figure part** (the measured point in the Fig. 26.5 CSV): Chapter 26 script. Needed elsewhere (the card
  label is done, infrastructure).
- **NEW-bm-8**: already fixed by the Chapter 2 and Chapter 10 leads (`ch02_04_solutions.tex:94`,
  `ch10_03_solutions.tex:82`, now in `book/`).

## Needed elsewhere

- **Merge (science S1, numbers N1):** the sandbox registry predates the Chapter 7 merge. Do not copy
  `registry/data.json`, `src/data.tex`, `src/credits.tex` or `src/frontmatter_constants.tex` from the sandbox. Apply
  only the two changed entries to `book/registry/data.json` (`species.C._name`; `species.MnO4^-.absorption_mcbeath`
  `source` and `note`), copy `compute/make_data.py`, `make_credits.py`, `make_constants.py` and the five
  `src/frontmatter_*.tex` (including the new `frontmatter_version.tex`), then regenerate the three generated files
  in `book/` (the lysozyme card must read 14305.1).
- `opchem.css`: `figure.ltx_table{position:relative}` (or `contain: paint`) keeps a wide table's overflow inside its
  scroll figure (build flag B2, tested by the build checker with `--css`); the data generator now avoids the case.
- Final layout pass: ragged-right Sources and credit entries (`\datasource`, `\imagecredit`; build flag B4).

- `book_print.tex`, `datacard`: `\addvspace{6pt plus 2pt}` → `\addvspace{10pt plus 2pt}` (OS [148]; about +0.3 pages
  in the full book).
- `opchem-print.sty`, `\opchemchapterstar`: restore the space above the first heading after a starred opener and
  then drop the hand-set `\vspace{14pt}` in the preface and Changing this book and the generator's space before
  "Substances" (OS [148]).
- `postprocess_html.py`: PC-736 (`aria-labelledby` of each numbered table to its caption; distinct names for the two
  D.1 halves), PC-827 (card title id and `aria-labelledby` on the card's table; print: card title tagged as a heading
  under Substances, tested with veraPDF), PC-828 (header row of one-row cards into `thead`).
- `compute/registry.py` and `make_data.py`: PC-810, Used-in lists from recorded reads, after the last chapter merge.
- Chapter 26: Fig. 26.5 CSV with the measured point and its spread (PC-362).
- Repository root: copy `LICENSE`, `LICENSE-content.md` and `CITATION.cff` from the sandbox; `book/fonts/`: copy
  `README.md`, `TeXGyre-GUST-FONT-LICENSE.txt` and the three manifests.
- Release: fill the DOI placeholders (D3) and the D7 counts in `src/frontmatter_version.tex`; add DOI and date to
  `CITATION.cff`.
