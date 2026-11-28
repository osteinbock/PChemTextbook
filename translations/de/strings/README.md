# German strings for figures and figure texts (translators read this)

Every German figure, alt text, long description, CSV cell and TikZ label is made from the English
compute script's own numbers. You write only German words, in one module per section:
`translations/de/strings/chNN_SS.py`. Never edit `book/`. Run everything from the repository root.

## Workflow

1. **Skeleton.** `python -I translations/de/tools/figure_skeleton.py chNN_SS` runs the English
   script (output redirected; `book/` is not written) and writes `strings/chNN_SS.py`, listing every
   English string the section needs in German, each marked `TODO`. It refuses to overwrite an
   existing module (`--force` overwrites, and loses your German).
2. **Fill.** Replace every `TODO` with German. Do not change the keys (left side): they are the
   English exactly as the script produces it.
3. **Run.** `python -I translations/de/compute/run_de.py chNN_SS --look`. It lists every missing
   string and every failed check and exits nonzero; then nothing in `build/` changes. When it passes,
   it writes the German figures, CSV files and TikZ sources to `translations/de/build/figures/`
   and the German texts to `build/compute/out/chNN_SS_de.tex`.
4. **Look.** `--look` writes PNG previews, `translations/de/build/look/de_<figure>.png` (also for
   the TikZ sources). Open every one: German labels are longer than English ones and may touch a
   curve, an axis or another label. Fix with a line break (`\n`), a shorter word, or a move (below).
   A module with any TODO left stops the German build of the chapter, so finish it before you stop.

Options of `run_de.py`: `--check` runs all checks without changing `build/`; `--trust-english-out`
is needed for ch01_04 only while `book/compute/out` is older than `book/registry/data.json` (the
English script checks the time stamps; the skeleton tool takes the same option). Sections that
need care: `translations/de/checks/infra_B_report.md` §4.

## The module

```python
from common import TODO

FIG = {      # figure texts (matplotlib): English as the script passes it -> German
    "least-squares line": "Ausgleichsgerade",
    "measured, #0 K": "gemessen, #0 K",
    "Arrhenius line,\nextended": "verlängerte\nArrhenius-Gerade",
    "range of\nthe line": ("Bereich\nder Geraden", {"dy": 0.3, "fontsize": 7}),   # moved
}
CSV = {      # CSV cells with English words (headings, text cells); Unicode, no $...$
    "Canister": "Behälter",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended":
        "ln[k/(cm³ Molekül⁻¹ s⁻¹)], Arrhenius-Gerade (#0–#1 K), verlängert",
}
VALUES = {   # alt texts (-alt), long descriptions (-long), values that are words
    "s104-fig2-alt": "Auftragung von ln k gegen 1/T für OH + CH4 von #0 bis #1 K: ...",
    "s104-b-nT": "sieben",
}
TIKZ = {     # TikZ sources: (English text in the source, German[, how often it occurs])
    "ch10_04_profile": [
        ("{Energy}", "{Energie}"),
        ("{IC}", "{IC}", 2),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label ("Laser")
```

**Templates.** `#0`, `#1`, ... are the numbers of the English string in order; the skeleton shows
the English with the placeholders marked and lists them (`#0=1000, #1=2.90, ...`). Use each
placeholder exactly once, in any order; never type a number (the runner refuses digits that are not
a placeholder, except in formulas and exponents such as CH4, cm³, 10⁻¹⁴, `$^{-1}$`, 1/T). The numbers come
out in German form: 2,90; −33,2; 12 400; inside `$...$` of a figure label as `2{,}90`.

**Word values** ("seven", "four", "November 7, 1773") are prefilled with a suggestion
("sieben", "#0. November #1"). Check each in its German sentence in `translations/de/src/` and
change the form if the grammar needs it ("ein", "einmal", "zweimal").

**Moving a matplotlib text.** Give a pair `(German, {...})`. Keys: `dx`, `dy` (shift, in the text's
own coordinates: data units for `ax.text`, the annotation's units for `annotate`), `x`, `y`
(absolute), and any matplotlib text property (`fontsize`, `ha`, `va`, `linespacing`, `rotation`).
An entry's options hold in every figure of the section that has the string; `"only": "chNN_SS_name"`
(or a list of names) limits them to those figures, the others keep the English place
(`strings/ch06_02.py`). The options are applied before matplotlib lays out the figure, so a legend
entry's `fontsize` also resizes the legend.

**TikZ.** The skeleton lists every label with English words as `("{label}", TODO)`. The English must
occur in the source exactly as often as stated (default once); widen it to include the node's
position if you need to move the node, as `strings/ch10_04.py` does for "Reaktanten". Packages the
German needs go in by replacing `\usepackage{tikz}`. A script value printed in a label (`\pathE`,
with a decimal point) has a German form `\DEpathE` (5{,}00); the runner refuses the English one.

**Alt texts in the source.** 17 TikZ figures have their alt text and long description written in
`book/src/*.tex` (`\figimage{ch21_01_chart}{Flow chart ...}{...}`), not in a script: translate those
in `translations/de/src/` with the text. The skeleton lists only what the scripts write.

**Common strings.** `strings/common.py` holds labels many sections share ("Temperature, $T$/K") and
the helpers. Your module's entry wins over a common one. Propose a new common label in your
report instead of editing `common.py` yourself.

## Rules (stil_de.md §1, §7)

- Figure labels: German words, decimal comma, quantity calculus as in English: "Temperatur, $T$/K",
  "Inverse Temperatur, 1000 K/$T$", "Geschwindigkeitskonstante, ln[$k$/(cm$^3$ Molekül$^{-1}$ s$^{-1}$)]".
  Use the term base (`spec/termbase_de.md`) and stil_de.md §3a (current university German).
- Alt text: one sentence, at most about 150 characters (the runner stops above 160, or above the
  English length plus 10 where the English is already longer).
- Long descriptions: full German sentences, saying what the English says, no more and no less.
- Numbers only from placeholders. Units as in English. Percent with a space, `#0 %`; the runner
  makes it the narrow no-break space (20 %).
- CSV files keep the decimal point in their number cells (D2); headings and text cells are German.
- Subscripts follow stil_de.md §4a: IUPAC ones stay (vap, fus, r, c, m, rev); the book's English ones
  change (q_hot -> q_w, ΔS_tot -> ΔS_ges, Δ_unf -> Δ_entf, E_a,f -> E_a,hin, k_obs -> k_eff). The
  skeleton lists a label that has only such a subscript, too.
- TikZ labels must fit: look at the preview.


STATUS: READY
