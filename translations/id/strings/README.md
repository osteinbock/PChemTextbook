# Indonesian strings for figures and figure texts (translators read this)

Every Indonesian figure, alt text, long description, CSV cell and TikZ label is made from the English
compute script's own numbers. You write only Indonesian words, in one module per section:
`translations/id/strings/chNN_SS.py`. Never edit `book/`. Run everything from `translations/id`.
The mechanism is the Spanish and German editions' (`translations/es/strings/README.md`,
`translations/de/strings/ch10_04.py` with worked examples); this page says what differs.
(ID-P, 2026-11-26, from the Spanish README.)

## Workflow

1. **Skeleton.** The pilot's module exists (`ch10_04.py`), every string marked `TODO` (word values
   prefilled from `common.auto_value`: check them). For another section:
   `python -I tools/figure_skeleton.py chNN_SS` (it refuses to overwrite a module; `--force`
   overwrites and loses your Indonesian).
2. **Fill.** Replace every `TODO` with Indonesian. Do not change the keys (left side): they are the
   English exactly as the script produces it. Words: the decider's term base (`translations/id/spec/`,
   when it exists).
3. **Run.** `python -I compute/run_id.py chNN_SS --look`. It lists every missing string and every failed
   check and exits nonzero; then nothing in `build_comma/` changes. When it passes, it writes the
   Indonesian figures, CSV files and TikZ sources to `build_comma/figures/` and the Indonesian texts to
   `build_comma/compute/out/chNN_SS_id.tex`. A module with a `TODO` left keeps the English figures; the
   build lists them as English fallbacks.
4. **Look.** `--look` writes PNG previews to `build_comma/look/id_<figure>.png`. Open every one:
   Indonesian labels run longer than English ones and may touch a curve, an axis or another label. Fix
   with a line break (`\n`), a shorter word, or a move (`("teks", {"dy": 0.3})`).
5. **Point build.** Run once more with the decimal point to see that nothing depends on the comma:
   PowerShell `$env:OPCHEM_ID_MARKER='point'; python -I compute/run_id.py chNN_SS --look; Remove-Item Env:OPCHEM_ID_MARKER`
   (previews in `build_point/look/`). The Indonesian text is the same in both builds; only the numbers
   change.

## The module

`FIG` (matplotlib texts), `CSV` (CSV headings and text cells, Unicode, no `$...$`), `VALUES` (alt texts
`-alt`, long descriptions `-long`, values that are words), `TIKZ` (pairs of English source text and
Indonesian), `TIKZ_KEEP`. `#0`, `#1`, ... are the numbers of the English string in order; use each exactly
once, never type a number. The numbers come out in the build's form: comma build (the default) `2,90`,
`12 400`, `−33,2` (inside `$...$` of a label `2{,}90`); point build `2.90`, `12 400`, `−33.2`. Digit
groups are always a thin space, never a point.

## Indonesian rules (provisional, until the decider's rule file exists)

- Axis titles "Quantity, *symbol*/unit" as in English ("Suhu, $T$/K" is the form, the words are the
  decider's). `strings/common.py` has no shared labels yet; propose them in your report.
- **Sine stays "sin"** (no change, `strings_id.OPERATORS` is empty).
- Book-specific English subscripts (E_a,f, k_f, q_hot, T_low) are flagged by the runner like English
  words. Whether Indonesian keeps them is the decider's question; until then keep them unchanged with
  `TIKZ_KEEP` and say so in your report. IUPAC subscripts stay.
- Alt text: one sentence, at most about 150 characters (the runner stops above 160). Long descriptions:
  full sentences that say what the English says, no more and no less.
- Percent without a space, `#0%` (provisional, norms research I3; `strings_id.PERCENT_SPACE`).
- CSV number cells keep the point in both builds (the data files are for software).
- Word values ("seven" -> "tujuh") are prefilled from `common.auto_value`. A count the English script
  writes as a word inside an alt text or long description is a word placeholder, never typed: `#w0`,
  `#w1`, ... count the English number words (zero to twenty) of the string in order; `#W0`
  capitalizes. Indonesian has no gender: `#wf0` is the same as `#w0`.
- In a figure text a section, figure or equation number keeps its point in both builds ("Gambar 14.3",
  "Subbab 10.4", "Persamaan (10.4)").
- TikZ labels with a decimal value use the Indonesian number macro `\ID<name>` (the runner names it).
