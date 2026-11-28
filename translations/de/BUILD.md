# Building the German edition (BUILD.md)

All commands run in PowerShell from `translations\de`:

```powershell
cd translations\de
```

The build reads `book\` and never writes it. Everything it makes goes to `translations\de\build\`
(generated files, HTML) and `translations\de\de_ch*.pdf`, `de_book_print.pdf` (not tracked).

## Translators: build your chapter

```powershell
.\build_de.ps1 -Chapters 10            # print de_ch10.pdf and HTML build\html_ch10\
.\build_de.ps1 -Chapters 10 -NoHtml    # print only (about 7 min for Chapter 10)
.\build_de.ps1 -Chapters 10 -NoPrint   # HTML only
.\build_de.ps1 -Chapters 1,10          # several chapters in one PDF: de_ch01_10.pdf, build\html_ch01_10\
```

- What the chapter build holds: the opener, the sections, the chapter summary, the practice items and
  challenges, the chapter's solutions ("Lösungen") and its index. References to other chapters print
  the English book's numbers, as plain text without a link. They come from a **snapshot of the last
  complete English aux**, `build\english_aux\book_print.aux` (`tools\aux_snapshot.py`, run by every
  build), never from `book\book_print.aux` while an English build rewrites it. The snapshot is
  refreshed only when that file ends with LaTeX's last line (`\@abspage@last`), has not changed for
  60 s, holds labels of every chapter and at least 98 % of the snapshot's labels; the build prints
  which snapshot it uses. If there is no snapshot yet: `python -I tools\aux_snapshot.py --wait`
  (waits until an English pass has finished). A label missing even from the snapshot (a label the
  English book added after it) stops the build; `-Draft` prints `??` instead.
- Your German files win; any file you have not written yet is taken from the English book. The build
  ends with the list of these **English fallbacks** (`build\gen\fallbacks_de_chNN.txt`): sources,
  figures without a German version (`strings\chNN_SS.py`, see `strings\README.md`) and sections whose
  figure texts are still English.
- German macros of your chapter: `macros\chNN.tex` (plain `\newcommand`); both builds read every
  `macros\*.tex`. Shared ones (`\kcm`, `\molekuel`, `\Eahin`, `\khin`, ...) are in `macros\common.tex`.
- **One build per job name at a time.** Two agents building the same chapter at once overwrite each
  other's PDF, aux and HTML folder. A checker building a chapter that its translator may also be
  building uses its own job name: `.\build_de.ps1 -Chapters 10 -Job de_ch10_check`, then
  `.\gate_de.ps1 -Chapters 10 -Job de_ch10_check` (PDF `de_ch10_check.pdf`, HTML
  `build\html_de_ch10_check\`).
- Options: `-NoFigures` skips the figure runner when your figures are already built; `-Job name`
  names the whole build (PDF, HTML folder, generated wrappers); `-Reuse` skips figures, values and
  wrappers and uses the files of the last run of the same job (to build the HTML with
  `-NoPrint -Reuse` beside a running print build); `-Draft` lets a label missing
  from the English aux print `??` instead of stopping the build; `-Aux file[,file]` adds English aux
  files (sandboxes) while an English full build is rewriting `book\book_print.aux`.
- An error stops the build and prints the LaTeX error with six lines of context; the full log is
  `de_chNN.log` (print) or `build\gen\latexml_de_chNN.txt` (HTML).

## Checkers: the gate of a chapter

```powershell
.\build_de.ps1 -Chapters 10
.\gate_de.ps1 -Chapters 10
```

`gate_de.ps1` writes its evidence to `build\gate\de_chNN\` and ends with `GATE PASSED` or
`GATE FAILED: <checks>`. It checks:

1. **PDF/UA-2** with veraPDF (`verapdf.txt`, must say PASS), and the PDF's `/Lang` is `de-DE`.
2. **axe-core 4.14**, 0 violations: every HTML page at 320 and 1000 px, details closed and open
   (`axe.json`; `tools\axe\`, read only). Needs the project's static server on port 8770 (started by
   the gate if it is not running).
3. **Reflow at 320 px**: no page wider than the screen (`reflow.txt`; `tools\v2_reflow_check.py`).
4. **Numbers**: every `\val` key of the English file is in the German file as often, no number typed
   that the English does not type, no decimal point in German text or math (`numbers.txt`;
   `tools\numbers_de.py`).
5. **English fallbacks** (`fallbacks.txt`): allowed in a chapter build (figures not done yet), but
   the checker reports them.

Also read the German pass of the HTML (end of the build output): "English words left" counts
English interface words on the pages; with no English fallback sources it must be 0.

The same checks one by one, if needed:

```powershell
$env:JAVA_HOME = '<tools>/jre21\jdk-21.0.13+9-jre'; $env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
& <tools>/verapdf\verapdf.bat --flavour ua2 --format text de_ch10.pdf
python -I ..\..\tools\v2_reflow_check.py build\html_ch10
python -I tools\numbers_de.py ch10
```

## The final book build

```powershell
tasklist | findstr /i lualatex          # no English build running in book\ (it rewrites book_print.aux)
.\build_de.ps1 -Book                    # de_book_print.pdf and build\html\
.\gate_de.ps1 -Book
```

- The book build also makes the German back matter (`backmatter\make_back_de.py`): constants page,
  the page "Indizes aus dem Englischen" (from `spec\stil_de.md` §4a), data collections, image
  credits, and the registry download of the HTML edition. A string without German stops it and
  lists the string (`backmatter\strings_back.py`, `strings_data.py`; `--extract` writes the missing
  ones to `backmatter\strings_data_missing.py`).
- The index sorts umlauts as their base letters (ä as a, ß as ss), with letter headings and the
  groups "Symbole" and "Zahlen" (`tools\index_de.py`, `tools\index_de.ist`).
- **The final book build must list no English fallback** (the gate fails otherwise). Front-matter
  pages (title, copyright, authors, preface, instructors) are translated as
  `src\frontmatter_*.tex`, like the chapters.
- Time: see `checks\infra_A_report.md` (a draft book build took about 1 h print and 1 h HTML).
