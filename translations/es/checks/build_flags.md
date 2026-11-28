# Spanish edition: book-wide build-and-accessibility check (build_flags.md)

Checker: fresh build-and-accessibility checker (`agents/checker_build_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`),
high effort, 2026-11-25 (03:16 ET). No build rerun, no source edited. Rule files read: CLAUDE.md, the role file,
`full_run_brief.md` §5, `BUILD.md`, `spec/estilo_es.md` (R12, R14, R45, R62, R63), German book check
`translations/de/checks/book_build_flags.md`. Outputs checked: `es_book_print.pdf` (01:59, 712 pages), `es_book_print.log`,
`es_book_print.ind`, `build/html/` (02:40), `build/figures/` (187 Spanish figures, all newer than their strings; the
pilot TikZ `ch10_04_profile` is from 11-23 but its `.built` hash matches today's source), `build/gate/es_book/` (02:57).
Method: contact sheets of all 187 figures, then side-by-side Spanish vs English renderings of 40 suspects
(PyMuPDF, scratch scripts); a text/line overlap script over every figure PDF; PDF text of all 712 pages; page images of
front matter, contents, part and semester pages, back matter, index and cover.

Known and not flagged: the two 20.4 tables (4.7 pt, 15.1 pt; fixed in 2cf90650 after the build); two data-card rows under
1 pt (0.73, 0.62 pt).

## Gate

| Item | Result | Evidence |
| --- | --- | --- |
| PDF/UA-2, /Lang | PASS | `verapdf.txt`: `PASS ...es_book_print.pdf ua2`; `PDF /Lang: es` |
| Print log | PASS | 4 overfull boxes (15.15, 4.75, 0.73, 0.62 pt): the two known 20.4 tables and two data cards; no "undefined", no `??` on any page |
| axe-core | PASS | `axe: 976 runs, 0 violations` |
| Reflow 320 px | PASS | `FAIL 0, OVERHANG 6, OK-SCROLL 132`. Five overhangs are the same displays as in the German book (#Ch14.Ex13, #Ch18.Ex11, #Ch21.Ex8, Sx28.EGx229, Sx28.EGx99: English math, 1–3 px); the sixth, solutions EGx394 (19.14), 2 px. All inside the viewport. Accept |
| Numbers, labels, fallbacks, English left | PASS as scripted, but see B1 | `numbers_es: 337 ... 0 with problems`; `labels_es: 2010 ... 0 differ`; fallbacks 0; English left 0 |
| Digit groups (R14) | **FAIL** | B1: five computed values print with comma groups (15,000), 12 places in print, also in HTML |
| Figures | 17 Spanish-made defects | B2–B18; each checked against the English figure, which is clean at the same place unless said |
| Front matter, contents, part pages, running heads | 1 flag | B19. Contents page numbers match; no running head on a blank page (pp. 2, 16 blank, no head) |
| Back matter | 1 flag | B22. Constants, "Subíndices del inglés" (R45 list complete, *even* included), data cards, sources, credits Spanish |
| Index | 2 flags | B20, B21; "véase" renders as *véase* in print and HTML (238) |
| Cover | PASS | Spanish title, subtitle, "Iniciado por"; text clear of the image |

## Flags

### Numbers

**B1** (error; tool change) Where: values `s53-di-p-bar`, `s54-RTcm3`, `s54-p3-dGJ`, `s63-e3-HJ`, `s63-bp-HJ`; print
pp. 123 (5.3), 144 (6.3), 619, 620, 622 (solutions 5.3, 5.4, 6.3), 12 places; HTML `Ch5.S3.html`, `Chx7.Sx6.html`.
Evidence: PDF text "unos 15,000 bar", "(40,650 J mol−1)", "𝑅𝑇= 24,943 cm3 bar mol−1", "20,568.7/2494.34",
"(30,750 J mol−1)". A reader who writes the decimal comma reads 15,000 as fifteen. Cause: the English values are
written `15{,}000` (`book/compute/out/ch05_03.tex:53`), and `tools/es_values.py` matches only a bare comma
(`NUM = ...(\d{1,3}(?:,\d{3})+|\d+)...`), so no `_esvals` line is written and the English form prints; `numbers_es.py`
does not look at value contents, so the gate passed. Fix proposed: in `es_values.py` strip `{,}` to `,` before `NUM`
(15{,}000 → 15\,000; 20{,}568.7 → 20\,568.7), rebuild values; add a gate line that fails on `\d,\d{3}` in the PDF text
outside the sources and credits pages.

### Figure labels (Spanish-made; fix in the `strings/` entry)

**B2** (should-fix) `ch06_03_vapor` (a), `strings/ch06_03.py:11`. "punto de ebullición normal" runs past the right frame
of panel (a) (English "normal boiling point" ends inside). Now `"punto de ebullición normal"` Proposed
`"punto de ebullición\nnormal"`, or a move left (`{"dx": ...}`).

**B3** (should-fix) `ch06_04_nucleation`, `strings/ch06_04.py:11-12`. The dashed surface curve crosses "térm|ino de
superficie"; the dash-dot bulk curve crosses "volumen,". Proposed: "término de superficie" left of the curve
(`"término de\nsuperficie"`), and `"término de\nvolumen, $p/p$* = #0"` or a move left.

**B4** (should-fix) `ch04_03_cycle`, `strings/ch04_03.py:16` (left label only). "adiabática" runs onto the dash-dot
adiabat and its arrow head (English "adiabat" ends before it). Proposed: move the left label left or up
(`("adiabática", {"dx": ..., "only": "ch04_03_cycle"})` if both labels share the key).

**B5** (should-fix) `ch04_03_flows` (TikZ), `strings/ch04_03.py:93`. "bomba / de calor" touches the circle on both sides.
Now `("{heat\\\\pump}", "{bomba\\\\de calor}")` Proposed `("{heat\\\\pump}", "{\\scriptsize bomba\\\\de calor}")`, as
"máquina" in panel (a).

**B6** (should-fix) `ch02_03_u_h`, `strings/ch02_03.py:23`. "H_m, pendiente 5/2 R" starts on the y-axis (the H sits on
the spine beside the tick 10). Proposed: a move right (`{"dx": ...}`) or `"$H_\\mathrm{m}$,\npendiente $\\frac{5}{2}R$"`.

**B7** (should-fix) `ch07_04_benzene_toluene` (a), `strings/ch07_04.py:13`. "curva del / líquido" lies on the y-axis
(the `dx: -0.06` pushes it there; English "liquid curve" is inside). Proposed: drop `dx` and move right/down to the
leader line's start, e.g. `("curva del\nlíquido", {"dx": 0.04})`.

**B8** (should-fix) `ch16_01_waves`, `strings/ch16_01.py:18`. In the m_l = 3 panel "3 longitudes de onda" crosses the
solid curve and the dotted circle (English "3 wavelengths" fits). Proposed: `"#0 longitudes\nde onda"` (all four panels
use it; "1 longitud de onda" also touches the circle).

**B9** (should-fix) `ch19_01_vb`, `strings/ch19_01.py:23`. The dashed paired-spin curve crosses "apareados" (English
"spins" is clear). Proposed: a move left/up (`("espines\napareados", {"dx": ..., "dy": ...})`).

**B10** (should-fix) `ch19_02_orbitals` (b), `strings/ch19_02.py:25`. "densidad / enlazante menos / el promedio" runs
over the right frame of panel (b). Proposed: smaller `dx` (now 14), e.g. `{"dx": 0, "dy": 0.008}`, or
`"densidad enlazante\nmenos el promedio"` with a left move.

**B11** (should-fix) `ch12_02_times`, `strings/ch12_02.py:19`. "oxígeno," crosses the right frame. Proposed: a move left
(`("oxígeno,\nagua", {"dx": ...})`).

**B12** (suggestion) `ch07_04_eutectic`, `strings/ch07_04.py:26`. The "+" of "líquido +" sits on the dashed curve.
Proposed `"líquido\n+ ciclo-\nhexano\nsólido"` or a move left.

**B13** (suggestion) `ch08_01_gxi` (a), `strings/ch08_01.py:14`. The dotted line at ξ = 0.19 crosses the "g" of "gases
sin mezclar" (English starts right of it). Proposed: a small move right.

**B14** (suggestion) `ch13_02_cmb`, `strings/ch13_02.py:30`. "(línea)" runs onto the last data circles. Proposed: a
move left, or `"ley de Planck,\n#0 K (línea)"`.

**B15** (suggestion) `ch19_04_levels`, `strings/ch19_04.py:16`. The dotted correlation line from H 1s crosses "1π".
Proposed: a move right.

**B16** (suggestion) `ch22_04_hcl` (a), `strings/ch22_04.py:20`. The bar at 2865 cm⁻¹ crosses the "h" of "hueco".
Proposed: a move right.

**B17** (suggestion) `ch23_03_schemes` (TikZ), `strings/ch23_03.py:80`. In both panels "bombeo" touches the pump arrow
(English "pump" has a gap). Proposed: `("{pump}", "{\\footnotesize bombeo}", 2)` or the node shifted left.

**B18** (suggestion) Labels touching a frame: `ch25_04_hydrogen`, `strings/ch25_04.py:27-28` (")" of "(mezcla congelada
3 : 1)" on the right frame; proposed `dx` −20 instead of −15); `ch02_02_work_area`, `strings/ch02_02.py:13`
("trabajo perdido" 1 pt from the frame in both panels; proposed a small move left).

Not flagged (the English figure has the same contact): `ch06_02_three` "líquido", `ch07_02_mixing` "mínimo",
`ch07_05_ethw`, `ch08_02_ammonia`, `ch17_03_levels` (b) "media", `ch22_05_earth`, `ch25_03_para`.

### Front matter

**B19** (should-fix) p. vii (PDF p. 9), "Cómo adaptar este libro": a page with only the last two lines ("este libro,
incluir un enlace a la licencia e indicar qué se ha cambiado."); the English section fits on one page. Where
`src/frontmatter_instructors.tex` (last paragraph). Proposed: `\enlargethispage{\baselineskip}` in the last paragraph
(page vi), or shorten that sentence: Now `El texto, las figuras y las colecciones de datos pueden reutilizarse
y adaptarse con la licencia CC~BY~4.0, que pide reconocer este libro, incluir un enlace a la
licencia e indicar qué se ha cambiado.` Proposed `El texto, las figuras y los datos pueden reutilizarse y adaptarse
con la licencia CC~BY~4.0 (página~ii).`

### Index

**B20** (should-fix) Headwords not in base form (R62), all from `\term` text that no term-base form matched:
`conmutan` (`src/ch14_04.tex:34`), `activa en el infrarrojo`, `activa en Raman` (`src/ch21_03.tex:249` and nearby),
`normalizada` (`src/ch14_02.tex:129`), `isotónica` (`src/ch07_03.tex:400`), `endergónica`, `exergónica`
(`src/ch08_03.tex:445`), `diatérmica` (`src/ch02_01.tex`), `entropías molares estándar`, `de cuadrado integrable`,
`de pseudoprimer orden`; while `endotérmico`, `exotérmico`, `aromático`, `degenerado` stand in the masculine. Proposed:
explicit keys, e.g. `\term[conmutar]{conmutan}`, `\term[activo en el infrarrojo]{activa en el infrarrojo}`,
`\term[activo en Raman]{activa en Raman}`, `\term[normalizado]{normalizada}`, `\term[isotónico]{isotónica}`,
`\term[endergónico]{endergónica}`, `\term[exergónico]{...}`, `\term[diatérmico]{diatérmica}`,
`\term[entropía molar estándar]{...}`, `\term[cuadrado integrable, de]{...}`, `\term[pseudoprimer orden, de]{...}`.
The `activo` keys also restore the missing "activo en IR, *véase* activo en el infrarrojo" (B22).

**B21** (suggestion) Sorting: "tiempo de vida, decaimiento de primer orden" stands after "tiempo de vida media" (the
comma sorts after the space; as in the English "lifetime, first-order decay"); proposed headword "tiempo de vida" with
subentry "decaimiento de primer orden". "ecuación de van 't Hoff" precedes "ecuación de van der Waals" (and "factor de
van 't Hoff"): with punctuation ignored (R62) "vant" follows "vander"; proposed a sort key `vant Hoff` in
`tools/index_es.py`.

### Back matter

**B22** (should-fix; tool change) "Variantes regionales" (pp. 682–686) promises two things the book does not keep:
"el texto la nombra una vez ... y la sección donde el texto la nombra" and "El índice alfabético remite de cada otra
forma a la de este libro". 43 of the 244 "other forms" have no index entry (script over `build/gen/backmatter_variants.tex`
against `es_book_print.ind`), among them *disolvente*, *ajustada*, *razón*, *julio*, *vatio*, *rapidez*, *foco caliente*,
*foco frío*, *factor g*, *tubo de ensaye*, *número de moles*, *activo en IR*, *ley cúbica de Debye*; 32 rows show
Sección "–" (the text never names the other form). Cause: `tools/index_forms.py` writes a "véase" only when the
target is a headword of the build's index (*solución*, *velocidad*, *joule*, *watt* are not; "valor g" ≠ "valor $g$").
Fix proposed (tool): write the "véase" for every table pair, to the headword if it exists, else to the table itself
("véase Variantes regionales"), and match headwords with math stripped; and either drop the rows whose section is "–"
from the table or reword the intro: Now `Donde otra forma es habitual en algunos países o en otra tradición, el texto
la nombra una vez, entre paréntesis, donde define el término.` Proposed `Donde otra forma es habitual en algunos países
o en otra tradición, el texto suele nombrarla una vez, entre paréntesis, donde define el término; la columna Sección
lo indica.` (and the same "remite" sentence: `El índice alfabético remite de la otra forma a la de este libro cuando el
término está en el índice.`).
