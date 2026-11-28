# Report, lead F (English 2.1.1, figures), 2026-11-25

Sandbox `sandboxes/v211_F` (short book, Chapters 4, 7, 15, 17). Changelog `work/v211/changelog/F.md`, flags
`work/v211/flags/F.json` with decisions in `work/v211/flags/F_editor_log.md`, questions `work/v211/questions/F.md`.

## Summary

- Items applied: 7 of 7 (Fig. 17.6 six panels; text at Fig. 17.6; Figs. 7.6 and 7.9 brighter; Fig. 15.5 arrows;
  Fig. 4.7 "adiabat" labels, the plan's "Fig. 4.3"; N08 Fig. 4.5 alt text; the translators' list below).
- Flags: 3 (0 error, 1 should-fix, 2 suggestions), 3 accepted, 0 rejected.
- Equations: none in F's list.
- Gate: PASS. Print: no undefined references; overfull boxes the same two as the v2.1 baseline (0.73 pt and 0.62 pt, lines 664 and 800 of other files), no new one; veraPDF PDF/UA-2 PASS. HTML built; axe-core 0 violations on the six changed pages (Ch4.S3, Ch7.S3, Ch7.S4, Ch15.S2, Ch17.S2, credits Chx7; 320 and 1000 px, details closed and open, 24 runs); `tools/v2_reflow_check.py` FAIL 0, OVERHANG 0 on the same pages. Regression (`work/v211/regression/F.md`): 11 differences, 0 untraced.
- Pages (short book, PDF pages): 145 → 145 in the short book; Chapter 4 PDF pp. 13–34, Chapter 7 35–59, Chapter 15 62–79, Chapter 17 80–97, all unchanged. Fig. 17.6 stays on printed p. 80 (3.42 × 5.05 in, as approved), with the text of 17.2 unchanged in its page breaks.
- Questions: 3 (defaults applied).

## Files changed (paths relative to the sandbox, except where marked)

- `src/ch17_02.tex` (text at Fig. 17.6, caption of Fig. 17.6)
- `compute/ch17/ch17_02.py` (Fig. 17.6: surfaces, panels, signs, CSV rows, values, alt text, long description)
- `compute/ch04/ch04_03.py` (Fig. 4.7 labels and long description; Fig. 4.5 alt text, N08)
- `compute/ch15/ch15_02.py` (Fig. 15.5 λ arrows)
- `registry/images.json` (modification text of the two photos)
- `figures/thirdparty/rbc_tonicity_zephyris_2012.png`, `figures/thirdparty/kalabinski2022_opalescence_bottom.jpg`
- outputs of the three scripts: `compute/out/ch04_03.tex`, `ch15_02.tex`, `ch17_02.tex`; `figures/ch04_03_cycle.{pdf,svg}`,
  `figures/ch15_02_barrier.{pdf,svg}`, `figures/ch17_02_orb3d.{pdf,svg,csv}` (other outputs of these scripts are
  byte-identical or only re-rendered)
- outside the sandbox: `work/v2/images/brighten_os_rc.py` (new gammas; optional output-folder argument)

## Notes for the orchestrator

- Merge: copy the sandbox files listed above into `book/` (the photos: or rerun `python -I work/v2/images/brighten_os_rc.py` with no argument). The other ch15_02 and ch17_02 figure PDFs/SVGs differ from `book/` only by the re-render (metadata), not in content.
- Build lesson: stopping a print build mid-pass left a truncated `book_print.aux` (ending in "
e"); the next lualatex run then hung without error at the start of the document for 40 minutes. Deleting the aux fixed it. Worth a line in the diary.
- With about ten lualatex and six LaTeXML processes running at once (all leads and translations), one print pass of the short book took about 12 minutes.

## What I looked at in the rendered PDF

Crops of `sandboxes/v211_F/book_print.pdf` (final build), rendered to PNG and read:
- p. 80 (PDF p. 90): Fig. 17.6, whole figure and caption at 3× zoom: six panels as in the approved
  `orb3d_six_v3.png`; 3p_z cut open with the inner lobes and four signs visible; 4f_xyz with seven lobes visible and
  four signs; caption fits the column.
- p. 79 (PDF p. 89): the new paragraph at Fig. 17.5/17.6 (six orbitals, 3p_z radial node and cut, 4f_xyz planes).
- p. 13 (PDF p. 23): Fig. 4.7 at 4× zoom: "adiabat, gas cools" and "adiabat,
gas warms" clear of curves, arrows
  and tick marks (a first placement touched the tick at p = 2; moved and rebuilt).
- p. 60 (PDF p. 70): Fig. 15.5: both λ arrows span minimum to minimum, just below the left troughs; λ labels clear.
- p. 36 (PDF p. 46): Fig. 7.6, before/after crop from the baseline and final PDFs (mean gray of the crop 152 → 159).
- p. 40 (PDF p. 50): Fig. 7.9, brighter, highlights and black background unchanged.
- Fig. 4.5's change is alt text only (checked in the HTML `alt`); the HTML pages of 4.3 and 17.2 carry the new alt
  texts and the new CSV rows.

## Translators' string list (German and Spanish)

Keys are as the translation tools see them (`translations/*/strings/<section>.py`: FIG = matplotlib text, CSV =
CSV cells, VALUES = alt text and long descriptions). Numbers become #n placeholders in the skeleton; run
`figure_skeleton.py` (or add the entries by hand) after the merge. Section texts (caption, the paragraph at Fig. 17.6)
change in `src/ch17_02.tex` and are carried like any other 2.1.1 text edit.

### ch17_02 (Fig. 17.6)

| kind | key | old English | new English |
| --- | --- | --- | --- |
| FIG | (new) | — | `3p$_z$, cut open` |
| FIG | (new) | — | `4f$_{xyz}$` |
| CSV | (new) | — | `3p z, inner lobe` |
| CSV | (new) | — | `3p z, outer lobe` |
| CSV | (new) | — | `4f xyz` |
| VALUES | s172-f4-ax-3p (new) | — | 32 (number only, no words) |
| VALUES | s172-f4-ax-4f (new) | — | 45 (number only, no words) |
| VALUES | s172-f4-alt | Three-dimensional boundary surfaces: 1s is a sphere, 2p z two lobes, 3d z squared two lobes and a ring, 3d xy four lobes; gaps between lobes mark nodes. | Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and 4f xyz; gaps between lobes mark nodes. |
| VALUES | s172-f4-long | Four panels, each with x, y, and z axes through the nucleus and its own scale, show the surfaces of constant absolute psi that enclose 90 percent of the probability. Light lobes marked plus are positive, dark lobes marked minus negative. 1s: a sphere of radius 2.66 Bohr radii. 2p z: a positive lobe above and a negative lobe below the nodal plane z = 0, each reaching 9.1 Bohr radii along z. 3d z squared: positive lobes along z, reaching 19 Bohr radii, and a negative ring around the xy plane, reaching 16; the nodal cones at 54.7 degrees from z run through the gaps between them. 3d xy, seen from above its plane: four lobes between the x and y axes, reaching 18 Bohr radii, positive where x and y have the same sign, separated by the nodal planes x = 0 and y = 0. | Six panels show the surfaces of constant absolute psi enclosing 90 percent of the probability; light lobes, marked plus, are positive, dark lobes, marked minus, negative. Distances are in Bohr radii. 1s: a sphere of radius 2.66. 2p z: a positive lobe above and a negative lobe below the nodal xy plane, reaching 9.1. 3p z, front quarter cut away: in each half a small inner lobe, reaching 5.6, inside a bowl-shaped outer lobe of opposite sign, reaching 21, beyond the nodal sphere of radius 6. 3d z squared: positive lobes along z, reaching 19, a negative ring, reaching 16, and nodal cones at 54.7 degrees from z between them. 3d xy, seen from above: four lobes between the axes, alternating in sign, reaching 18. 4f xyz: eight lobes toward the cube corners, reaching 30, alternating in sign across the nodal planes xy, yz, and xz. |

Unchanged in ch17_02: the other panel titles (`1s`, `2p$_z$`, `3d$_{z^2}$`, `3d$_{xy}$`), the axis letters, the CSV
heading row and the existing CSV cells. The figure is taller (3.42 × 5.05 in printed); German and Spanish panel titles
must fit the same place ("3p$_z$, cut open" is the longest).

### ch04_03 (Fig. 4.5 and Fig. 4.7)

| kind | key | old English | new English |
| --- | --- | --- | --- |
| FIG | `adiabat` (one key, two labels) | adiabat | removed; replaced by the two keys below |
| FIG | (new) | — | `adiabat, gas cools` (the 2 → 3 adiabat, right) |
| FIG | (new) | — | `adiabat,\ngas warms` (the 4 → 1 adiabat, left; the German "Adiabate" sat on this curve, and can now be moved on its own) |
| VALUES | s43-flow-alt | Two energy-flow diagrams: a power plant turns 40 percent of the heat it takes in into work, and a heat pump delivers its work plus heat drawn from outdoors. | Two energy-flow diagrams: a power plant turns 40 percent of the heat it takes in into work; a heat pump delivers as heat the work it receives plus outdoor heat. |
| VALUES | s43-fig-cycle-long | … A dash-dot adiabat then falls more steeply to state 3 (42.4 L, 0.588 bar). … and a second adiabat rises steeply to state 1. … | … A dash-dot adiabat then falls more steeply to state 3 (42.4 L, 0.588 bar) as the gas cools. … and a second adiabat rises steeply to state 1 as the gas warms. … (rest unchanged) |

The CSV of Fig. 4.7 is unchanged ("#0 to #1, adiabat" stays).

### ch15_02 (Fig. 15.5), Figs. 7.6 and 7.9

No string changes. Fig. 15.5 changes only arrow positions (the translated figure follows from the English script).
The two photos are shared files: rebuild them once in `book/figures/thirdparty/`; the translations take them from
there. The credits keep "brightened"; the Spanish and German credit pages need no change unless they print the gamma.
