# Spanish strings for figures and figure texts (translators read this)

Every Spanish figure, alt text, long description, CSV cell and TikZ label is made from the English
compute script's own numbers. You write only Spanish words, in one module per section:
`translations/es/strings/chNN_SS.py`. Never edit `book/`. Run everything from `translations/es`.
The mechanism is the German edition's (`translations/de/strings/README.md`, with worked examples in
`translations/de/strings/ch10_04.py`); this page says what differs.

## Workflow

1. **Skeleton.** The pilot's modules exist (`ch10_04.py`, `ch14_01.py`, `ch25_01.py`), every string
   marked `TODO`. For another section: `python -I tools/figure_skeleton.py chNN_SS` (it refuses to
   overwrite a module; `--force` overwrites and loses your Spanish).
2. **Fill.** Replace every `TODO` with Spanish. Do not change the keys (left side): they are the English
   exactly as the script produces it. Words: `spec/termbase_es_book.md` and `spec/strings_glossary_es.md`.
3. **Run.** `python -I compute/run_es.py chNN_SS --look`. It lists every missing string and every failed
   check and exits nonzero; then nothing in `build/` changes. When it passes, it writes the Spanish
   figures, CSV files and TikZ sources to `build/figures/` and the Spanish texts to
   `build/compute/out/chNN_SS_es.tex`. A module with a `TODO` left keeps the English figures; the build
   lists them as English fallbacks.
4. **Look.** `--look` writes PNG previews to `build/look/es_<figure>.png`. Open every one: Spanish labels
   run about 20 percent longer than English ones and may touch a curve, an axis or another label. Fix
   with a line break (`\n`), a shorter word, or a move (`("texto", {"dy": 0.3})`, as in German).
5. **Comma build.** Run once more with the comma build to see the decimal commas:
   PowerShell `$env:OPCHEM_ES_COMMA='1'; python -I compute/run_es.py chNN_SS --look; Remove-Item Env:OPCHEM_ES_COMMA`
   (previews in `build_comma/look/`). The Spanish text is the same in both builds; only the numbers change.

## The module

`FIG` (matplotlib texts), `CSV` (CSV headings and text cells, Unicode, no `$...$`), `VALUES` (alt texts
`-alt`, long descriptions `-long`, values that are words), `TIKZ` (pairs of English source text and
Spanish), `TIKZ_KEEP`. `#0`, `#1`, ... are the numbers of the English string in order; use each exactly
once, never type a number. The numbers come out in the build's form: point build `2.90`, `12 400`,
`−33.2`; comma build `2,90`, `12 400`, `−33,2` (inside `$...$` of a label `2{,}90`).

## Spanish rules (estilo_es.md §11 and §3)

- Axis titles "Magnitud, *símbolo*/unidad": "Temperatura, $T$/K", "Temperatura inversa, 1000 K/$T$";
  "molécula⁻¹" in units. Shared labels are in `strings/common.py` (locked glossary rows only); propose
  more in your report instead of editing it.
- **Sine is "sen"** (R46): a label "sin $\theta$" becomes "sen $\theta$"; in alt texts "sen θ".
- Book-specific English subscripts change (§6a): E_a,f → E_a,dir, E_a,r → E_a,inv, k_f → k_dir,
  q_hot → q_caliente; IUPAC ones stay. In TikZ write `$E_\mathrm{a,dir}$`.
- Alt text: one sentence, at most about 150 characters (the runner stops above 160). Long descriptions:
  full sentences that say what the English says, no more and no less.
- Percent with a space, `#0 %` (the runner makes it a narrow no-break space). CSV number cells keep the
  point in both builds (R15).
- Word values ("seven" → "siete") are prefilled from `common.auto_value`; check the gender in the
  Spanish sentence ("un", "una").
- A count the English script writes as a word inside an alt text or long description
  (`NUM_WORDS[len(x)]`: "three triple points") is a word placeholder, never typed: `#w0`, `#w1`, ...
  count the English number words (zero to twenty) of the string in order, computed or not; `#wf0` gives
  "una" for one, `#W0` capitalizes. Use it only where the English script computes the word (2026-11-25).
- In a figure text a section, figure or equation number keeps its point in both builds ("figura 14.3").
