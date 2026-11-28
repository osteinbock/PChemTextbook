# German edition: whole-book build check (book_build_flags.md)

Checker: fresh build-and-accessibility checker (`agents/checker_build_de.md`), Claude Opus 5.5 (`claude-opus-5-5`),
high effort, 2026-11-22. No build rerun; no source edited. Outputs checked: `de_book_print.pdf` (21:25, 732 pages),
`build/html/` (242 pages, 21:10; `idx.html` 21:12), `build/figures/` (187 figures: 157 matplotlib, 30 TikZ).
Last source commit 76a027d3 (21:46) carries the two formula fixes (`src/ch03_02.tex`, `src/ch06_01_solutions.tex`,
both 20:07), which predate the print pass 4 and the HTML rebuild.

## Gate (verification of `checks/book_build.md`)

| Item | Result | Evidence (checked here) |
| --- | --- | --- |
| veraPDF PDF/UA-2 | PASS, current | `build/gate/de_book/verapdf.txt` (21:31, after the PDF at 21:25): `PASS ...de_book_print.pdf ua2` |
| Print log | PASS | `de_book_print.log`: "732 pages"; 3 overfull boxes (3.97, 0.73, 0.62 pt), none over 5 pt; no "undefined", no missing characters |
| `??` in text | PASS | PyMuPDF and pdftotext over all 732 pages: 0 |
| axe-core | PASS, current | `axe.json` (21:44, after the HTML and the hand-patched `idx.html`): pages 242 (= 242 `*.html` in `build/html`), runs 968, `viol` [], `overflow` []. The json holds only this summary, no per-page record; `axe_run.txt` (18:03) is the progress log of an earlier run, not this one |
| Reflow 320 px | PASS, current | `reflow.txt` (21:44): "242 pages ... 0 with page-level overflow; FAIL 0, OVERHANG 7, OK-SCROLL 151" |
| Numbers | PASS, current | `numbers.txt` (21:44, after the 20:07 source fixes): "331 file(s), 0 with problems" |
| English fallbacks | PASS | `fallbacks.txt` empty (18:50, start of this build) |
| Decimal points in PDF text | PASS | Script over the PDF text: every `N.M` is a section, equation, figure, item or "Verwendet in" number, a DOI, or the Psi4 input (p. 453, 459); the only others are the English citations on "Quellen" (B21) |
| English words in PDF text | PASS except B21 | Script with 120 common English words: all hits are `engl.` glosses, hyphenation splits (Me-than, Expansi-on), names, code, license quotes in the credits, or the "Quellen" notes |
| English interface words in HTML | PASS | Text and `aria-label`/`title`/`alt` of all 242 pages: none outside `Chx6.Sx3.html` (Quellen, B21) |
| Term base "nicht:" forms | PASS (see B23) | Script over the PDF text, 91 forbidden forms from `spec/termbase_de_book.md`: every hit is outside the row's scope (Gipfel of Mount Everest, Wendepunkt of a curve, asymmetrischer Kreisel, Population of predators, induziertes Dipolmoment, Hamiltonian as `engl.` gloss, "auch Arrhenius-Plot" as the allowed `einmal`); no Edukte, Absorbanz, Molvolumen, Potenzial, Partitionsfunktion, reale Orbitale, RF-Impuls |
| Figures looked at | 16 defects, 2 minor | Contact sheets of all 187 German figures (PyMuPDF), suspect regions zoomed and compared with the English figure: B1–B18 |
| Index | 3 flags | B19, B20, plus the base forms (B19) |
| Front and back matter | 3 flags | B21, B22, B24 |

Figures checked and clean apart from the flags: decimal commas on every axis and in every label (script: no `\d.\d`
in any figure PDF or SVG text), minus signs are U+2212, German labels throughout, TikZ labels fit except B1, B2, B4,
the symmetry flowchart `ch21_01_chart` fits in every box.

## Flags

Figure labels: each overlap below is German-made; the English figure has the label clear at the same place
(checked by rendering `book/figures/<name>.pdf`). Fix is a position or size option in the `strings/` entry.

**B1** Where: `ch02_01_signs` (TikZ), `strings/ch02_01.py:62`. Evidence: "vom System verrichtete" starts on the
right edge of the system box (zoom). Fix proposed: move the node right or break as "vom System verrichtete\\Arbeit"
with the first line shorter ("vom System\\verrichtete Arbeit, $w<0$").

**B2** Where: `ch02_01_paths` (TikZ), panel (a), `strings/ch02_01.py:44`. Evidence: "Wasser" touches the left wall
and the stirrer shaft. Fix proposed: smaller font or move the node left of the shaft, e.g. `(0.75,1.7)` with `\small`.

**B3** Where: `ch04_02_trouton`, `strings/ch04_02.py:11`. Evidence: the labels read "EthanolWasser", no gap.
Fix proposed: `("Wasser", {"dx": ...})` to the right, or lift "Ethanol" left/up.

**B4** Where: `ch04_03_flows` (TikZ), `strings/ch04_03.py:63` and the "Maschine" node. Evidence: "Wärme-" touches the
circle; "Ma-/schine" is hyphenated inside the circle. Fix proposed: smaller type in both circles
("Maschine" unbroken, "Wärme-\\pumpe") or a larger circle.

**B5** Where: `ch04_04_heptane` (a), `strings/ch04_04.py:13`. Evidence: "Flüssigkeit" lies on the data markers
(English "liquid" sits above them). Fix proposed: dy upward or shift right.

**B6** Where: `ch06_01_water`, `strings/ch06_01.py:13` (`dx: -3`). Evidence: "andere Eisformen" sits on the y-axis
ticks and touches the first marker. Fix proposed: drop the negative dx; "andere\nEis-\nformen" if it still does not fit.

**B7** Where: `ch06_02_three`, `strings/ch06_02.py:13`. Evidence: "Wasser" lies on the shaded band and is crossed by
the dash-dot vapor line. Fix proposed: move below the liquid line (dy down) or left of the crossing.

**B8** Where: `ch06_04_nucleation`, `strings/ch06_04.py:12`. Evidence: the "O" of "Oberflächenterm" lies on the
y-axis. Fix proposed: dx to the right.

**B9** Where: `ch07_04_ethanol_water` (a), `strings/ch07_04.py:20`. Evidence: "Flüssigkeits-/kurve" lies across
the dashed vapor curve and its markers; "Flüssigkeit + Dampf" touches the dashed curve. Fix proposed: place
"Flüssigkeitskurve" below the solid curve (dy down), or with a leader line as in panel (a) of `ch07_04_benzene_toluene`.

**B10** Where: `ch10_05_falloff`, `strings/ch10_05.py:11-12`. Evidence: "(Steigung 1)" of the low-pressure label
overlaps "Hochdruck-" of the high-pressure label. Fix proposed: move "Hochdruck-/grenzwert" down or left, or put
"(Steigung 1)" on the line of "Niederdruckgrenzwert".

**B11** Where: `ch11_02_fit` (b), `strings/ch11_02.py:28`. Evidence: "Ausgleichsgerade" is crossed by both lines
(English "straight-line fit" sits below them). Fix proposed: dy down.

**B12** Where: `ch12_02_times`, `strings/ch12_02.py:18`. Evidence: "Sauerstoff," runs across the right plot frame.
Fix proposed: dx left.

**B13** Where: `ch20_03_sto` (a), `strings/ch20_03.py:18-19`. Evidence: the legend entries "1/2/3 Gauß-Funktion(en)"
cross the right frame of panel (a) and run into the tick labels 0,9 and 0,8 of panel (b). Fix proposed: legend
inside (a) with smaller handles and font, or below the plot; for example `fontsize 6`, `handlelength 1.2`, `dx -0.15`.

**B14** Where: `ch22_04_hcl` (a), `strings/ch22_04.py:20`. Evidence: "Lücke" sits on the bar at 2880 cm⁻¹
(English "gap" is centered on the gap). Fix proposed: center the label on the dotted line (dx right).

**B15** Where: `ch22_05_earth`, `strings/ch22_05.py:16`. Evidence: the dotted 2349-cm⁻¹ line crosses "667" in
"CO₂-Deformationsschwingung, 667 cm⁻¹". Fix proposed: two lines ("CO₂-Deformations-\nschwingung, 667 cm⁻¹").

**B16** Where: `ch01_04_isotherms`, `strings/ch01_04.py:11`. Evidence: the 304-K curve runs through "kritischer
Punkt". Fix proposed: dy down, as in the English placement.

**B17** (minor) Where: `ch01_02_mb_speeds`, `strings/ch01_02.py:11`. Evidence: "0,34" of "Fläche 0,34" touches the
dashed 1000-K curve. Fix proposed: dx left.

**B18** (minor) Where: `ch01_04_corresponding`, legend. Evidence: "Kohlenstoffdioxid" ends on the markers at
p_r = 5. Fix proposed: legend fontsize one step smaller or moved left.

Not flagged: label overlaps the English figures have in the same place (`ch07_02_mixing` "Minimum", `ch07_05_ethw`
"ideale Lösung", `ch11_01_energy` "OH + CH4", `ch19_02_orbitals` "minus Mittelwert").

**B19** Where: index, both editions. Evidence: besides the builder's eight, two more entries are not in base form:
"bimolekularen, 231" (`src/ch10_05.tex:26`, `\term{bimolekularen}`; the builder listed only "unimolekularen"), and
"Freiheitsgrade, 162" (`src/ch07_04.tex:414`, `\term{Freiheitsgrade}`), which stands as a second headword next to
"Freiheitsgrad / der Molekülbewegung, 484" (`src/ch22_05.tex:33`). Also "bindende Orbital" next to "antibindendes
Orbital" on the same page (408), already in the builder's list. Fix proposed: `\term[...]` with the base form
("bimolekular", or "bimolekularer Schritt" to pair with "unimolekularer Schritt"; "Freiheitsgrad, Phasenregel" as a
subentry under "Freiheitsgrad").

**B20** Where: index sort. Evidence: print (PDF p. 729): "Multiplizität, 394" before "Møller-Plesset-Störungstheorie,
439" (ø sorted after u; the HTML has it right). Both editions: "180°-Puls" before "90°-Puls" (string order).
Fix proposed: sort key ø → o in `tools/index_de.py` / an `@` key for the print entry; numeric key for the pulses
(or "@90" and "@180").

**B21** Where: "Quellen" (PDF p. 625–628, HTML `Chx6.Sx3.html`). Evidence: beyond the citations themselves, the
registry notes are English: "open NIST reprint", "(the water measurement)", "read in the NIH author manuscript",
"the value as quoted by …", "printed p. 816 (PDF page 25)", "columns “Calculated”", the entry "convention: the
standard enthalpy of formation of H+(aq) is zero at every temperature; listed as 0 in the CODATA Key Values table",
"Clayton 1932 measured by J. O. Clayton and W. F. Giauque". The builder exempted this page as citations "as
published" (`book_build.md`, item 5a). Fix proposed: decision for OS: translate the locator notes (strings in
`backmatter/strings_back.py`, titles stay), or keep and say in one German sentence at the top of the page that the
source notes are in English.

**B22** Where: data cards, `backmatter/strings_data.py:69` and the glucose entry. Evidence: card titles "beta-Carotin"
(p. 605) and "alpha-D-Glucose" (p. 603); the text and figures write "β-Carotin" (p. 345, 357, 484). Fix proposed:
"β-Carotin", "α-D-Glucose".

**B23** (term base, no text change) Where: `spec/termbase_de_book.md`, rows "efficiency → Wirkungsgrad; nicht:
Effizienz" and "canister → Behälter; nicht: Kanister, Flasche". Evidence: "Effizienz" for the FRET transfer
efficiency (p. 518, six times; figure `ch23_02_fret`: "Transfereffizienz") and "Flasche" for a gas cylinder
(Ch. 0, 1, 5, 6; English "cylinder") are right in context but match the forbidden forms. Fix proposed: give the two
rows their scope (heat engines; Chapter 10 canisters) and add "transfer efficiency → Transfereffizienz" and
"(gas) cylinder → Gasflasche" so the next script pass stays clean.

**B24** Where: PDF p. 16 (page xiv). Evidence: a blank verso after "Indizes aus dem Englischen" (p. 15, xiii)
carries the running head "xiv Indizes aus dem Englischen"; the part-page versos and p. 2 are empty. The page exists
because the added page pushes "Semester 1" to the next recto. Fix proposed: empty page style on that blank page
(`\cleardoublepage` with `\thispagestyle{empty}`).

Open, not a flag: `strings_de.py` now writes "siehe" in the HTML index, but this build's `idx.html` was patched by
hand (13 places, 0 "see" left); the next build exercises the new string.
