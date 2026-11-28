# Front and back matter: questions for the editor-in-chief (morning list)

- D3: the version DOI and the concept DOI print as marked placeholders ("[DOI of this version, to come]") from
  `src/frontmatter_version.tex`, and a build note reminds of them. Default: nothing invented.
- D7: the preface prints "[N] errors and [M] smaller problems" until the reply letter is finished. Which counts?
  Default: from the final letter, N = the outside review's findings confirmed as errors and M = its other findings
  that led to a change (not the reviewer's own ratings, as D7 says); filled by the orchestrator, sentence as written.
- D6: the reviewing model is printed as "ChatGPT (OpenAI)" (copyright page and preface), and both places say you read
  the whole of version 1. Default: as written; replace with the exact model name if you know it.
- D5/D1: `LICENSE` (MIT, © 2026 Oliver Steinbock), `LICENSE-content.md` (CC BY 4.0 notice) and `CITATION.cff` are
  prepared in the sandbox root for the repository root; `CITATION.cff` uses type "software", the only book-like type
  besides "dataset" that CFF allows. Default: copied to the root at the merge.
- D5: the copyright page now licenses "the text, figures, and data collections" under CC BY 4.0 (D5 named data),
  where v1 said "text and figures". Default: as written.
- OS [150]: "All links were checked on …" needs a scripted link check on the release date. Default: the release step
  runs it (a `tools/` script), fixes or reports dead links, and adds the sentence to the Sources lead in
  `make_data.py`.
- OS [148]: the wider card gap (6 → 10 pt, about +0.3 pages) and the fix of the lost space after starred openers are
  in `book_print.tex` and `opchem-print.sty`, outside this edit. Default: left for the book-level step; with the page
  count near the warning line, the card gap could also be dropped.
- PC-736, PC-827, PC-828, PC-810: deferred to the book-level step (HTML post-processor, print wrapper, shared
  `compute/registry.py`). Default: done after the last chapter merge, then the data pages rebuilt.
- D34: the sentence is in the preface and, in parallel wording, in the Data opening. Default: both kept.
