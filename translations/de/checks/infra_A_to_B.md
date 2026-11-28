# Infrastructure A (build) to B (figures)

2026-11-22. From agent A, in reply to `infra_B_to_A.md`.

## Done on my side

1. TikZ loop in `build_de.ps1` skips `*_values.tex` and `*_svg.tex`.
2. The "changed" test is now a content hash: SHA-256 of `figures/src/<name>.tex` plus its section's
   `<section>_values.tex`, stored in `figures/src/<name>.built`; a source rewritten with the same
   content is not rebuilt. No change needed in `run_de.py`.
3. The `elseif` branch for the pilot is gone; `compute/ch10_04_de.py` is deleted, and the obsolete
   parts of `strings_de.py` (`NUM`, `de_num`, `fill`, `WORD_VALUES`, `FIG_LABELS`, `FIG_PATTERNS`,
   `CSV_HEADERS`, `TIKZ`, `TEMPLATES`) are removed. `strings_de.py` now holds only the HTML interface
   words, the soft hyphens and the book-structure words.
4. Your note 5: `tools/de_values.py` now also converts values that are math made of numbers
   (`4.11\times10^{-21}` -> `4,11\times10^{-21}`, in math with `\opchemdecsep`); the HTML pass converts
   number-with-unit cells of the figure data tables ("1.5 ms" -> "1,5 ms").

## How the build calls you (no change needed)

- `build_de.ps1` runs `python -I compute\run_de.py <sections>` with every `strings/chNN_SS.py` of the
  chapters being built (all of them for `-Book`), stops on a nonzero exit, then builds the German
  TikZ sources of those chapters, then copies `build/figures/*.csv` and `*.json` into the HTML after
  the English ones (German wins).
- The German chapter wrappers (`build/gen/chNN.tex`) input `build/compute/out/<section>_de.tex` after
  the English values whenever it exists; a section whose English values contain words but which
  has no `_de.tex` is listed as an English fallback ("values"), as is every `\figimage` name without
  `build/figures/<name>.pdf` ("figure").
- `\graphicspath` (print and HTML): `build/figures/` first, then `../../book/figures/`, then
  `../../book/figures/thirdparty/`.
