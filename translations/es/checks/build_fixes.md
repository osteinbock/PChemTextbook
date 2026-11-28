# Spanish edition: fixes of the book-wide build flags (build_fixes.md)

Fixer: Spanish fixer (`agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-25. Input:
`checks/build_flags.md` (B1–B22) and the orchestrator's four rulings. No book build, no commit (the orchestrator builds
after this). Every `\val`, `\SI`, `\label`, `\ref` kept; no number typed.

## Numbers (B1, error): applied, tool and gate

- `tools/es_values.py`, `forms()`: `{,}` is read as `,` before `NUM` matches, so the English math groups `15{,}000`
  get a Spanish form. Test (values step, no LaTeX): `python -I tools/es_values.py ch05_03 ch05_04 ch06_03`, point and
  comma build. All five keys now have a line in `build/compute/out/*_esvals.tex` and `build_comma/…`:
  `s53-di-p-bar` 15\,000, `s54-RTcm3` 24\,943, `s54-p3-dGJ` 20\,568.7 (comma build 20\,568,7, math
  `20\,568\opchemdecsep 7`), `s63-e3-HJ` 30\,750, `s63-bp-HJ` 40\,650. The Spanish sources use these keys in exactly the
  12 places the checker lists (5.3 ×1, solutions 5.3 ×1, solutions 5.4 ×8, 6.3 ×1, solutions 6.3 ×1). Only these five
  English values in `book/compute/out` are written with `{,}`.
- New check `tools/digit_groups_es.py <pdf>`: PDF text per page (pdftotext), fails on `\d,\d{3}` not followed by a
  digit. Gate step **4b** in `gate_es.ps1`, decimal-point build only (`digit_groups.txt`; in the comma build 8,314 is a
  decimal comma). Run on the current `es_book_print.pdf` (before the fix): 10 hit lines, all the B1 values (pp. 123, 144,
  619, 620, 622), plus one allowed line: the sources page quotes BioNumbers BNID 115123 verbatim, range field
  “Water: 2,120; bacteria …” (English citation from `book/registry/data.json`, as in the English book). It is in the
  tool's ALLOW list with its reason; no other exception.
- **For the orchestrator:** `tools/es_values.py` is not tracked: `translations/es/.gitignore` line 4 (`es_*.*`, meant
  for build outputs) ignores it. Add it with `git add -f` or an exception line; `tools/digit_groups_es.py` is new.

## Figure labels (B2–B18): strings only, previews looked at

All runs `python -I compute/run_es.py <section> --look` passed (build/ updated; previews in `build/look/`). Point
build only; the comma figures are rebuilt by the comma build.

| Flag | Figure | Change in `strings/` | Result in the preview |
| --- | --- | --- | --- |
| B2 | ch06_03_vapor | `"punto de ebullición\nnormal"` | inside panel (a) |
| B3 | ch06_04_nucleation | `("término de\nsuperficie", {"dx": -0.2})`; `("término de\nvolumen,\n$p/p$* = #0", {"dy": 15})` | both clear of their curves and of the bottom frame |
| B4 | ch04_03_cycle | **not applied** | see below |
| B5 | ch04_03_flows (TikZ) | `{\scriptsize bomba\\\scriptsize de calor}` (a size switch on each line: TikZ resets it at `\\`) | clear of the circle |
| B6 | ch02_03_u_h | `"$H_\mathrm{m}$,\npendiente $\frac{5}{2}R$"` | off the y-axis |
| B7 | ch07_04_benzene_toluene | `dx` −0.06 → 0.04 | inside the axes |
| B8 | ch16_01_waves | `"#0 longitud\nde onda"`, `"#0 longitudes\nde onda"` | clear in all four panels |
| B9 | ch19_01_vb | `("espines\napareados", {"dx": -8, "dy": 0.35})` | clear of the dashed curve |
| B10 | ch19_02_orbitals | `{"dx": 14, "dy": 0.008}` → `{"dy": 0.008}` | inside panel (b) |
| B11 | ch12_02_times | `("oxígeno,\nagua", {"dx": -0.011})` | inside the frame, clear of its line and square |
| B12 | ch07_04_eutectic | `"líquido\n+ ciclo-\nhexano\nsólido"` | “+” off the dashed curve |
| B13 | ch08_01_gxi | `("gases sin mezclar", {"dx": 0.06, "dy": 0.3})` | right of the dotted line, above the dashed line |
| B14 | ch13_02_cmb | `("ley de Planck,\n#0 K (línea)", {"dy": 0.03})` | clear of the data circles and the axis |
| B15 | ch19_04_levels | `"#0π, pares\nsolitarios del F"` (a move right would hit the σ*–F 2p line) | clear of both dotted lines |
| B16 | ch22_04_hcl | `("hueco", {"dy": 0.15})` (above the bar tops; a move right would touch the R(1) bar) | clear of the bars |
| B17 | ch23_03_schemes (TikZ) | `("{pump}", "{\footnotesize bombeo}", 2)` | gap to the pump arrow in both panels |
| B18 | ch25_04_hydrogen; ch02_02_work_area | `dx` −15 → −20; `("trabajo perdido\n#0 kJ", {"dx": -0.4})` | inside the frame |

**B4 not applied (needs a tool or English-script change; listed, not changed).** Both adiabat labels of
`ch04_03_cycle` are the same string (`"adiabat"`, at (29.0, 2.1) and (0.8, 3.6)), and the strings format applies a
move to every text of a key in the figure (`only` selects figures, not labels). The left label cannot move left (it
starts at x = 0.8) and a move up brings it nearer the adiabat; a move down that clears it (dy ≈ −0.8) would put the
right label onto the 2→3 adiabat. A smaller font for both would go further below the 8 pt rule. Needs either a
per-occurrence option in `compute/es_harness.py`/`run_es.py` or distinct label calls in `book/compute/ch04/ch04_03.py`.

## Front matter (B19): applied

`src/frontmatter_instructors.tex`: `\enlargethispage{2\baselineskip}` before the last paragraph of “Crear y compartir
una versión propia” (page vi, right column), with a comment. Two lines, because two lines stood alone on p. vii
(`\baselineskip` alone leaves one). No wording changed: the proposed short sentence “(página~ii)” would drop what the
license asks and type a page reference. LaTeXML ignores the command. To check in the book build: p. vi holds the whole
section, p. vii is gone or blank as the English.

## Index (B20, B21): applied in the sources

- **B20.** `\term[key]{…}` does not do what the flag says: it writes `\index{key@text}`, which *prints* the text and
  only sorts by the key (`opchem-es.sty`, as the English `\term[g-value]{$g$-value}`). So each case is written as the
  English book writes a hand-made entry, `\opchemterm{shown}\index{base}`: `conmutan` → conmutar (14.4), `activa en el
  infrarrojo` → activo en el infrarrojo, `activa en Raman` → activo en Raman (21.3), `normalizada` → normalizado,
  `de cuadrado integrable` → cuadrado integrable, de (14.2), `isotónica` → isotónico (7.3), `exergónica` →
  exergónico, `endergónica` → endergónico (8.3), `diatérmica` → diatérmico (2.1), `entropías molares estándar` →
  entropía molar estándar (4.4), `de pseudoprimer orden` → pseudoprimer orden, de (10.1). The text and its bold look
  are unchanged. `normalizado`: the term base's form is “normalizada (adj.)”; the index takes the masculine as for
  endotérmico, isotónico. `tools/index_forms.py --report` before and after: the same `indexforms.tex` (no mapping
  lost), one “véase” more (activo en IR → activo en el infrarrojo, as B20 expected); it now reports 8 files whose
  `\term` count differs from the English (ch02_01, ch04_04, ch07_03, ch08_03, ch10_01, ch14_02, ch14_04, ch21_03): these
  replacements, not missing terms. (The report run rewrote `build/gen/indexforms.tex` identically; `index_see.tex`
  was restored; the book build writes its own `index_see_<job>.tex`.)
- **B21** (suggestion, applied because it is a source change): `\index{tiempo de vida!decaimiento de primer orden}`
  (10.2; headword with subentry, sorts before “tiempo de vida de fluorescencia”); sort key `vant hoff` on the three
  van 't Hoff entries (7.3 ×2, 8.2): `\index{ecuación de vant hoff@ecuación de van 't Hoff!…}`,
  `\index{factor de vant hoff@factor de van 't Hoff}`, so they follow “van der Waals” (tested with `index_es.entry`).
  No change to `tools/index_es.py`.

## Back matter (B22): introduction reworded, no tool change

`backmatter/strings_back.py`, `VARIANTS_INTRO`: it now says only what the book does. Counted with the generator's own
logic: of 244 rows, 172 give the section where the text writes “(también X)”, 40 the term base's section of first
use (the text does not name the other form), 32 “–”. New text: “… Otras formas son habituales en algunos países o en
otra tradición. La tabla reúne esos pares en orden alfabético: la forma de este libro, la otra forma, dónde se usa (si
las fuentes lo indican) y la sección donde el texto nombra la otra forma, entre paréntesis, junto al término. Si el
texto no nombra la otra forma, la columna Sección da la sección donde el término aparece por primera vez o, si no hay
una, “–”. Cuando la forma de este libro es una entrada del índice alfabético, el índice remite de la otra forma a la de
este libro con un “véase”.” (The ruling's shorter wording, “the section where the text names the form”, would be
untrue for the 40 rows.) Known gap left: “factor g” gets no “véase” although “valor $g$” is a headword (the tool
compares without math stripping); tool change deferred. The first variants page has room for the extra line (text
ends at 600 of 792 pt).

## Files changed

`tools/es_values.py` (untracked, see above), `tools/digit_groups_es.py` (new), `gate_es.ps1`,
`backmatter/strings_back.py`, `src/frontmatter_instructors.tex`, `src/ch02_01.tex`, `ch04_04`, `ch07_03`, `ch08_02`,
`ch08_03`, `ch10_01`, `ch10_02`, `ch14_02`, `ch14_04`, `ch21_03`, `strings/ch02_02.py`, `ch02_03`, `ch04_03`,
`ch06_03`, `ch06_04`, `ch07_04`, `ch08_01`, `ch12_02`, `ch13_02`, `ch16_01`, `ch19_01`, `ch19_02`, `ch19_04`,
`ch22_04`, `ch23_03`, `ch25_04`. Line endings kept (CRLF files restored after the scripted edits).
