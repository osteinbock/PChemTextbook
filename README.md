# Physical Chemistry: A living, adaptable textbook

An open, accessible textbook for a two-semester undergraduate physical chemistry course: thermodynamics and kinetics in
the first semester; quantum mechanics, spectroscopy and statistical mechanics in the second. Version 2.1.1, November
2026. The book was written by Claude agents (Anthropic) under the direction of the editor-in-chief, Oliver Steinbock
(Florida State University), and reviewed by ChatGPT agents (OpenAI) and by the editor-in-chief.

## Read the book

- **Web edition:** https://osteinbock.github.io/PChemTextbook/ (English, German, and Spanish with a decimal point or a
  decimal comma).
- **PDF editions:** on Zenodo, https://doi.org/10.5281/zenodo.24441651.

Both editions are built from the same LaTeX source. The PDFs are tagged for PDF/UA-2, and the web pages are checked
with axe-core and for reflow on a 320-pixel screen. No test with a screen reader or with students using assistive
technology has been done yet (see the known issues).

## License

Text, figures and data collections: Creative Commons Attribution 4.0 International (CC BY 4.0), in
`LICENSE-content.md`. Scripts and build files: MIT License, in `LICENSE`. Historical images and photographs by others
keep their own licenses, which are listed in the Image credits at the end of the book. The fonts have their own
licenses, stored beside the font files. To cite the book, see `CITATION.cff`.

## Known issues and reporting problems

`KNOWN_ISSUES.md` lists the errors and limitations known at this release, for each edition. Please report new problems
as GitHub issues in this repository.

## What is in this repository

| Folder | Contents |
| --- | --- |
| `book/` | The book: LaTeX sources (`src/`), the compute script of every section (`compute/`), figures, fonts, cover, the data registry (`registry/`), and the build scripts |
| `spec/` | The rule files the agents follow: voice, style, formatting, figures and accessibility, notation |
| `agents/` | The role descriptions of writers, checkers, editors and chapter readers |
| `outline/` | The approved outlines of the six parts |
| `work/` | The working record of every section (`work/chNN/`): packets, drafts, final versions, checker flags and editor logs; the version 2 reviews, triage, decisions and reply letter (`work/v2/`, `v21/`, `v211/`); the agent prompts |
| `translations/` | The German and Spanish editions and the Chinese and Indonesian pilots, with their rule files, term bases and checks |
| `tools/` | Checking and build helpers (accessibility audit, page and glyph comparisons, ledger summaries) |
| `ledger/` | Time, tokens and API-equivalent cost of every agent run |
| `process_diary.md`, `process_diary_v2.md` | The dated record of how versions 1 and 2 were made; the translation diaries are in `translations/` |

The diaries and review records are published with personal and account details removed. This repository starts from a
single snapshot of version 2.1.1; commit hashes cited in the diaries refer to the earlier working history, which is
available to editors and reviewers on request.

## Rebuilding the book

The build scripts are PowerShell scripts for Windows. They need:

- MiKTeX 26.5 or later with LuaLaTeX (installed per user), for the tagged print PDF;
- Python 3.12 with NumPy, SciPy, Matplotlib, SymPy, PyMuPDF and Pillow, for the compute scripts and figures;
- portable Strawberry Perl with LaTeXML 0.8.8, for the web edition;
- a Java 21 runtime and veraPDF 1.30.4, for the PDF/UA-2 check;
- Node.js and headless Chrome, for the axe-core audit (`tools/axe/`);
- Psi4 1.11, only to rerun the electronic-structure calculations of Chapter 20.

Put Strawberry Perl, the Java runtime and veraPDF in one tool folder and set the environment variable `OPCHEM_TOOLS` to
it; without it, the folder `tools` in your home directory is used. Then run `book\build_print.ps1` for the print PDF
and `book\build_html.ps1` for the web edition. A full print build takes one to three hours on a laptop. The
translations have their own build and gate scripts in `translations\de` and `translations\es`.

## Adapting the book

Fork this repository and change what your course needs, from one example to whole chapters. The rule files in `spec/`
and the entry point `CLAUDE.md` let an AI coding assistant (Claude Code, Codex or similar) keep the voice, notation,
data and accessibility consistent. Every number in the text comes from a compute script and the data registry, so a
corrected value propagates when the affected scripts are rerun. Rebuild and check the PDF and web editions after each
change.
