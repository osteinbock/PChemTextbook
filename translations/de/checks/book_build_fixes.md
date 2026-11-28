# German edition: fixes for the whole-book build flags (book_build_fixes.md)

Fixer: Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22/23, role `agents/fixer_de.md` (version 2),
brief: apply B1–B20, B22, B24 of `checks/book_build_flags.md`; B21 and B23 go to OS. Nothing in `book/` or
`spec/` edited; no `\val`, label or number touched. No commit.

## Flags

Every figure was rerun with `python -I translations/de/compute/run_de.py chNN_SS --look` and its PNG
(`build/look/de_<figure>.png`) looked at, zoomed where the gap is small, until clean.

| Flag | Applied | What |
| --- | --- | --- |
| B1 `ch02_01_signs` | yes | Both work labels in three lines: "am System / verrichtete / Arbeit, w > 0", "vom System / verrichtete / Arbeit, w < 0"; clear of the system box. (The proposed two-line form "vom System / verrichtete Arbeit, w < 0" would have made the second line wider than the first one is now.) |
| B2 `ch02_01_paths` | yes | "Wasser" in panel (a) `\scriptsize` at (1.0, 1.7): clear of the wall and the stirrer shaft. Not moved left as proposed (the wall is there). |
| B3 `ch04_02_trouton` | yes | "Wasser" `dx 7` (K): a gap after "Ethanol". |
| B4 `ch04_03_flows` | yes | "Maschine" unbroken and "Wärme-/pumpe" in `\scriptsize`; both circles radius 0.55 → 0.6 cm (the TikZ entry replaces the two `circle (0.55)`). |
| B5 `ch04_04_heptane` | yes | "Flüssigkeit" `dx 8, dy 0.13`: above the markers. |
| B6 `ch06_01_water` | yes | `dx` dropped; with it alone "Eisformen" still ran from the axis onto the markers, so "andere / Eis- / formen" (`fontsize 7, dy -6e7`), as the flag's fallback says. |
| B7 `ch06_02_three` | yes | "Wasser" `dx -20, dy -0.6`, only in `ch06_02_three` (new option `"only"`, below): left of the crossing, off the band. The same string in `_mu_t` and `_lowp` keeps its place. |
| B8 `ch06_04_nucleation` | yes | "Oberflächenterm" `dx 0.09`: off the y-axis. |
| B9 `ch07_04_ethanol_water` | yes | "Flüssigkeits-/kurve" in panel (a) only (`"only"`): level, 7 pt, below the solid curve where it falls steeply (x 0.08, T 354.3), clear of the dashed curve; `benzene_toluene` unchanged. "Flüssigkeit + Dampf" `dx -0.03`: off the dashed curve. |
| B10 `ch10_05_falloff` | yes | Low-pressure label in two lines, "Niederdruckgrenzwert, / k0 (Steigung 1)": clear of "Hochdruck-/grenzwert". |
| B11 `ch11_02_fit` | yes | "Ausgleichsgerade" `dx 0.015, dy -0.12`: below both lines. |
| B12 `ch12_02_times` | yes | "Sauerstoff, / Wasser" at `x 4.5e-3` m: inside the right frame, below its line. |
| B13 `ch20_03_sto` | yes, other means | The "legend" is hand-drawn (line samples fixed in the English script), so handle length and `dx -0.15` are not available. Entries in two lines, "1 Gauß- / Funktion", "2 Gauß- / Funktionen", "3 …", `fontsize 6, linespacing 0.9`: inside panel (a), off panel (b)'s ticks. |
| B14 `ch22_04_hcl` | yes, other means | "Lücke" `dy 0.17`: above the P(1) bar, still centered over the gap arrow (a shift right put it onto the R(0) side). |
| B15 `ch22_05_earth` | yes | "CO₂-Deformations- / schwingung, 667 cm⁻¹" (`fontsize 6.5, linespacing 1.0, dy -0.006`): clear of the 2349 line. |
| B16 `ch01_04_isotherms` | yes | "kritischer Punkt" `fontsize 7, dx -0.01, dy -0.8`: off the 304-K curve and the maximum marker. |
| B17 `ch01_02_mb_speeds` | yes | Both "Fläche" labels `dx -12, dy -0.02` (one key for both): "0,34" off the dashed curve; "Fläche 0,010" still clear of the tick and the curve. |
| B18 `ch01_04_corresponding` | yes, other means | A legend cannot be moved from the strings module, and one font step smaller moved the entry only ~5 px. "Kohlenstoff- / dioxid" in two lines (`only` this figure): the legend narrows and the entry ends left of the markers at p_r 4.5–5. |
| B19 index base forms | yes | `tools/index_forms.py`: new table `EXTRA` (shown text → index form) written into `build/gen/indexforms.tex` with the paired forms, for terms the term base has no row for: the builder's eight, "bimolekularen" → "bimolekular", "Freiheitsgrade" → "Freiheitsgrad", plus "Lambert-Beersche Gesetz" → "Lambert-Beersches Gesetz" (same fault, seen in the index keywords). "Freiheitsgrad" is now one headword, "Freiheitsgrad, 162 / der Molekülbewegung, 484", as the English "degrees of freedom" entry is, instead of the proposed subentry "Phasenregel". Source `\term`s unchanged (an `\opchemterm`+`\index` would break the file's term pairing). Print and HTML index checked. |
| B20 index sort | yes | Print: `tools/index_de.py` folds ø/Ø to o (Møller-Plesset now before Multiplizität) and pads a leading number in the sort key (90°-Puls before 180°-Puls). HTML: `postprocess_de.py` sorts the "Zahlen" group by the leading number. Both checked in `de_book_print.ind` and `build/html/idx.html`. |
| B21 "Quellen" notes | no | For OS (brief). |
| B22 data cards | yes | `backmatter/strings_data.py`: "β-Carotin", "α-D-Glucose" (PDF p. 603, 605; HTML `Chx6.Sx1.html`). |
| B23 term base scopes | no | For OS (brief). |
| B24 running head on a blank page | yes | `opchem-de.sty`: `\cleardoublepage` gives its blank verso `\thispagestyle{empty}`. The blank page came from `\mainmatter` (its `\cleardoublepage`) after "Indizes aus dem Englischen". PDF p. 16 (xiv) is now empty. |

## Infrastructure changes the flags needed

- `compute/de_harness.py`: (1) option `"only": "<figure>"` (or a list) in a FIG entry limits its moves to
  those figures (B7, B9, B18: one English string, several figures); (2) the options are applied at the
  start of each `savefig`, before matplotlib lays out the figure, as well as at draw. Before, a legend
  entry's `fontsize` came after the legend had measured it, so the PDF and the SVG differed. Check: all
  101 sections rerun; apart from the flagged figures, every German SVG is byte-identical to the one
  before the change.
- `strings/README.md`: the `"only"` option and the layout timing.

## Build and gate (2026-11-22/23)

`.\build_de.ps1 -Book -NoHtml -TrustEnglishOut` (print) with `.\build_de.ps1 -Book -NoPrint -Reuse
-TrustEnglishOut` (HTML) started beside it once the wrappers were written, as BUILD.md describes;
`-TrustEnglishOut` because `book/compute/out/ch01_03.tex` is still older than the registry (`book_build.md`
item 2). Then `.\gate_de.ps1 -Book`: **GATE PASSED (de_book)**.

| Check | Result |
| --- | --- |
| Pages | `de_book_print.pdf`, **732 pages**; 0 undefined references; no "Label(s) may have changed" after pass 3 (no fourth pass needed); no `??` in the PDF text |
| veraPDF | `PASS …\translations\de\de_book_print.pdf ua2`; `/Lang` de-DE |
| Overfull boxes | the same 3 as before, all under 5 pt (3.97, 0.73, 0.62 pt) |
| axe-core | 242 pages, 968 runs, **0 violations**, 0 pages wider than 320 px |
| Reflow 320 px | 242 pages, 0 with page-level overflow; FAIL 0, OVERHANG 7, OK-SCROLL 151 |
| Numbers | 331 files, 0 with problems |
| English fallbacks | 0 |
| German pass of the HTML | 242 pages, 0 problems; index 27 letter groups; cross-references read "siehe" (no "see" left) |
| Times | figures and wrappers 4.5 min; LuaLaTeX passes at 34.5 / 62.8 / 89.2 min; print done 92.3 min; HTML 51.7 min in parallel; gate about 15 min |
