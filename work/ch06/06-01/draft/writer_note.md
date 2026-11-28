# Writer note: Section 6.1 Phases and phase diagrams

Writer, 2026-11-12. Sandbox `sandboxes/s61/`. Files: `src/ch06_01.tex`, `src/ch06_01_exercises.tex`,
`src/ch06_01_solutions.tex`, `compute/ch06/ch06_01.py` (writes `compute/out/ch06_01.tex`),
`figures/ch06_01_water.{pdf,svg,csv}`, `figures/ch06_01_co2.{pdf,svg,csv}`,
`figures/ch06_01_carbon.{pdf,svg,csv}`; one registry entry added (below).

## Length

`tools/prose_stats.py`: 3,361 words of running text and boxes; the three captions, the table
caption and its note add about 370, so about 3,730 words against the target of 4,000 (5 pages x
800; range 3,200-4,800). I stopped below the target because the outline's scope is covered and what
would fill the rest belongs to neighbors: the slopes of the lines and boiling at altitude (6.3), why
the lines lean (6.2), and Andrews's history, which I left out because I could not verify an image
license or open the 1869 paper (below). The packet's split, against what I wrote (approximate):
phases and polymorphs 450 (packet 700), water 1,500 (1,100), carbon dioxide 850 with the worked
example (700), critical point and supercritical fluids 800 with the table and In practice box
(900), carbon 500 (600).

Boxes (4): Common misconception (boiling at one fixed temperature, option (a) of the packet,
because the In practice box is on supercritical carbon dioxide), Quick example (freeze-dryer at a
chosen 100 Pa), Worked example (how 4.50 kg of carbon dioxide divides between liquid and vapor in a
10.0 L cylinder at 295 K; the inputs are chosen example values), In practice (supercritical carbon
dioxide extraction). Math note: reading a logarithmic axis, at the first log-axis figure. One
table (densities of carbon dioxide at 320 K). Six exercises, three problems, all with solutions
from the script. No interactive elements, no `\tryit`.

## Registry

- **Added `species.C.graphite_diamond_equilibrium_rj1938`** to `sandboxes/s61/registry/data.json`
  (written with `tools/registry_json.py dump()`; mergeable with `registry_json.py merge`): the three
  statements of Rossini and Jessup, J. Res. Natl. Bur. Stand. 21, 491 (1938), RP1141, printed
  p. 509 (about 13,000 atm as the lowest pressure of diamond stability; about 16,000 atm at 300 K;
  about 20,000 atm at 470 K), and their Eq. 38 (Delta F of graphite -> diamond in cal/mol as a
  function of T and P, 273-1400 K, 0-20,000 atm; coefficients from the abstract, p. 491, and p. 509,
  cross-checked against Eqs. 35-37). The source is the open primary source named by the registry
  check (flags_registry.json N1). I read the text layer of the NIST PDF (23.8 MB, so WebFetch
  refused it; downloaded into my scratchpad). Check: Eq. 38 gives 686.0 cal/mol at 298.15 K and
  1 atm, the paper's 686 +- 31 cal; solved for Delta F = 0 it gives 16,036 atm at 300 K and reaches
  20,000 atm at 475 K, against the paper's rounded "about 20,000 atm at 470 K". A numbers checker
  should look at the page image of p. 509 for the Eq. 38 coefficients (the OCR read "1.17662 T log T"
  and "0.7830 x 10^-10 T^2"; both consistent with Eqs. 35-36 and the abstract).
- I did **not** change the existing `C.phase_diagram_key_points` rows 5 and 6 (secondary paraphrase
  of Rossini-Jessup, 1.3 GPa at 0 K and 2 GPa at 500 K); the registry agent should fix or drop them
  as flag N1 suggests. My script does not use them.
- Used as approximate, labeled so in the text, caption and long description: the
  graphite-diamond-liquid triple point (4100 +- 200 K, 12.5 +- 1 GPa; later 4400-4800 K) and the
  graphite-liquid-vapor triple point (about 5000 K, 10 MPa). I did not use the "graphite melting
  maximum about 4600 K at 6-7 GPa" row: with the 5000 K low-pressure triple point it would make the
  graphite melting line non-monotonic in a way the two sources do not resolve. The figure joins the
  two triple points with a straight dashed line, and the diamond-liquid boundary is not drawn
  (no sourced point); the caption says both.
- Section 5.3's pressure at 298.15 K is recomputed in my script from the USGS values only to place
  its point (1.54 GPa, printed 1.5 GPa); the text cites 5.3 for how it was obtained and does not
  redo the calculation. Rossini-Jessup gives 1.62 GPa there (printed 1.6); "in good agreement".
- Standard boiling point of water (1 bar), 372.76 K, interpolated in ln p against 1/T between the
  370 and 375 K rows of `H2O.vapor_pressure_curve` (an interpolation inside the compute script, not
  shown to the reader). Exercise E4 has the student interpolate linearly in p and get 0.37 K for
  the difference, against 0.36 K from the printed boiling points.
- Critical constants recomputed from the registry and asserted equal to Section 1.4's printed
  table values (647.10 K, 220.64 bar; 304.13 K, 73.77 bar).

## Notation (for the Chapter 6 batch)

- *p*\*(*T*) for the vapor pressure, as the packet asks (`p^*`), not yet in notation.md.
- No *T*<sub>trs</sub>, *T*<sub>tp</sub> or *p*<sub>tp</sub> needed; triple points are in words.
- Densities are written in words ("amount density", "mass density"); I used no *ρ*. The solution
  of P3 writes the mass balance in words for the same reason.
- *Z* (Section 1.3) in E6; *μ*<sub>B</sub> once, with its label.

## Historical image: proposed, not added

Thomas Andrews's 1869 isotherms of carbon dioxide (Phil. Trans. R. Soc. 159, 575) would suit the
critical-point subsection. Wikimedia Commons has no scan of the original plate; the only match,
`File:IsothermesAndrews.png`, is a modern redrawing under GFDL/CC BY-SA 3.0, not a historical image.
The Royal Society page returned HTTP 403, so I could not confirm the history or find a page-level
license for a scan. Proposal: a scan of the original plate from the Biodiversity Heritage Library
or the Internet Archive copy of Phil. Trans. vol. 159 (public domain by age; check the file page and
look for watermarks), plus a `history` registry entry, and two sentences on Andrews in the
critical-point subsection. The text currently tells no history, so no image belongs there now.

## Things I was unsure about / could not follow

- **Print build:** the first build failed at Chapter 1's first `\section` ("Misplaced '=' in
  key-value input") because of `\hyphenpenalty=10000` in the heading styles of `opchem-print.sty`.
  I did not edit the style file; a scratch copy with the setting written without "=" built and
  passed. The orchestrator then replaced the sandbox's style file with a fixed version, and the
  final build below is from the sandbox itself.
- The Quick example gives the crossing temperature of the 100 Pa line with the sublimation curve
  (about 253 K) as a reading of the diagram; it does not print the sublimation pressure equation or
  a sublimation pressure at a stated temperature, which are 6.3's.
- The melting-line paragraph gives two readings of the water melting curve (0.007 K lower at 1 atm;
  251.2 K at 209 MPa, the ice Ih-III-liquid triple point) to show that the line leans backward and
  bends; it gives no slope. If 6.3 uses the same numbers, the chapter reader may want one of them
  dropped.
- In practice box: no `materials` source for decaffeination or hops extraction conditions, so the
  applications are described in words and the only numbers are the critical constants and the
  320 K isotherm, as the packet allows.
- The dew paragraph treats water vapor in air as if the air were absent ("to a good
  approximation"); Chapter 7 may refine this.
- Long descriptions of the log-axis figures give the pressures as numbers.

## Builds and checks (2026-11-12, final sources)

- `build_figures.ps1`, then `build_print.ps1` in the sandbox (after the orchestrator's style fix):
  veraPDF `PASS ... sandboxes\s61\book_print.pdf ua2`; no undefined references or unknown `\val`
  keys. Section 6.1 with its exercises fills printed pages 77-81 (about 4.5 pages after the
  chapter opener).
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe-core, FILTER `/^(Ch6\.S1|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`: 12 pages, 48 runs,
  0 violations, no page wider than 320 px. (The first audit found one 320 px overflow, a long
  inline equation in the E6 solution; split and re-audited.) `axe.min.js` removed afterward.
- Every figure rendered and inspected (labels moved off lines in all three; the water figure's
  x axis starts at 150 K to make room for the ice labels).
- `prose_stats.py`: 3,361 words, median sentence 24 words, 1 short paragraph opener ("The
  vapor-pressure curve of every substance ends."), 0.3 colons per 1,000 words. No sentence over 40
  words, no paragraph over six sentences, no sentence opening with a cross-reference; "hence" once,
  "notice", "very" and "really" not at all; numbers of 10,000 or more go through `\num`/`\SI` and get
  thousands commas (plain-text long descriptions use commas from the script). The section ends on
  diamond's metastability, not a summary.
