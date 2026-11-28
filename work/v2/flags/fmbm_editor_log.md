# Front and back matter, version 2: fix step (editor log)

Front- and back-matter lead acting as fix editor (Opus 5.5), 2026-11-22, sandbox `sandboxes/v2fmbm`. Flags from
`work/v2/flags/fmbm_{science,numbers,style,build}.json`. The build checker ran after the science, numbers and style
fixes were applied, on the fixed sandbox.

| flag | decision | reason | what changed |
| --- | --- | --- | --- |
| S1 (science) | accept | The sandbox registry predates the Chapter 7 merge; copying it whole would revert PC-857 and PC-892 | No sandbox change; merge instruction in the changelog ("Needed elsewhere"): apply only the two changed entries to `book/registry/data.json`, copy the generators, regenerate `data.tex`, `credits.tex` and `frontmatter_constants.tex` from `book/` |
| S2 (science) | accept | Al < Mg, S < P and Ga < Zn are in the table and named by Section 18.3 | D.5 caption adds "and aluminum, sulfur, and gallium repeat the pattern in the next periods"; the script checks all five dips |
| S3 (science) | accept | g/u parity is written in molecular term symbols | "never writes parity in an atomic term symbol" (letter and docstring) |
| N1 (numbers) | accept | Same as S1 | As S1 |
| S1 (style) | accept | "it" pointed to version 1.0; "correct and extend" twice | "…lists every change. Later versions will build on this one as readers and instructors improve it." |
| S2 (style) | accept | 47 words, finding second | D.5 caption in two sentences, finding first |
| S3 (style) | accept | "(Anthropic) (November 2026)" back to back; D1 asks only for the phrase in the citation | "version 2.0 (November 2026), written with Claude Opus 5.5 (Anthropic), https://doi.org/…" |
| S4 (style) | accept | Two ideas joined by "and"; "keep their own licenses" twice | "Both licenses are in the repository, in the files LICENSE-content.md and LICENSE. The fonts have their own licenses, stored beside the font files, and historical images …" |
| S5 (style) | accept | OS [013] asks for the serial comma book-wide; the generators were no chapter's | Serial comma in the Data opening (twice), the D.4 caption, 15 curated labels and `and_list` (three or more items), and CITATION.cff; "Mean activity coefficient, osmotic coefficient, and water activity by molality" |
| S6 (style) | accept | The letter claimed initials that are not printed | Letter quotes the printed citation |
| S7 (style) | accept | Chapters 7 and 24 record no pass-5 change | Letter says so |
| S8 (style) | accept | "outlines" was ambiguous and `outline/` keeps v1 titles | Letter: "PDF bookmarks"; the planning files are named as not updated |
| S9 (style) | accept | OS's reading read as an afterthought | "Oliver Steinbock then read all of version 1, and an independent review by ChatGPT (OpenAI) found [N] errors and [M] smaller problems in its 630 pages; version 2 answers both reviews." |
| S10 (style) | accept | Changing this book still said "text and figures" | "The text, figures, and data collections may be reused …" |
| S11 (style) | accept | Hard to see which DOI is which | Superseded by B1: one labeled row per DOI |
| S12 (style) | accept | Single quotation marks in the Fig. 15.5 credit | `make_credits.py` converts the registry's single-quoted title and license text to US double quotes, as `make_data.py` does |
| B1 (build) | accept | The empty first cell became an empty row header in the HTML (axe empty-table-header) | Rows "This version (Zenodo)" and "All versions (Zenodo)", each with its DOI |
| B2 (build) | accept | The one-formula PbO₂ half-reaction (340 px) made the D.3 page scroll at 320 px | Each half-reaction is two math pieces split before the arrow (`$…$ ${}\rightarrow…$`), the house rule for inline chains; the CSS containment the checker tested is listed under "Needed elsewhere" |
| B3 (build) | accept | Dropping "p" did not stop float pages: the `\clearpage` of the Sources flushed them, centered | Placement back to `[!htbp]` (v1); the generator sets the float-page skips to top alignment (`\@fptop` 0pt) after the Comparison tables heading and restores the kernel default after the Sources heading, guarded by `\ifcsname` for LaTeXML |
| B4 (build) | defer | Underfull lines in Sources and credit entries are set by `\datasource` and `\imagecredit` in the wrappers and style file | Listed for the final layout pass (ragged-right entries) |

Counts: science 3 accepted; numbers 1 accepted; style 12 accepted; build 3 accepted, 1 deferred. Rejected: none.
