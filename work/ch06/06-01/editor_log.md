# Editor log: Section 6.1 Phases and phase diagrams

Editor, 2026-11-12. Sandbox `sandboxes/s61/`. Files changed: `src/ch06_01.tex`,
`src/ch06_01_exercises.tex`, `src/ch06_01_solutions.tex`, `compute/ch06/ch06_01.py` (and the
figures and `compute/out/ch06_01.tex` it writes). The registry entry the writer added
(`C.graphite_diamond_equilibrium_rj1938`) needed no change. Section 5.3's pressure is now read from
`book/compute/out/ch05_03.tex` (`s53-di-p-GPa` = 1.5 GPa printed, `s53-di-p-GPa3` = 1.54 GPa to place
the point), because the sandbox's Chapter 5 is a placeholder; in the book the script finds the key in
its own `compute/out/`.

Points raised by two or more checkers, fixed at the root:

- **Carbon figure** (science S1, S8; numbers N3, N5; build B1, B2, B3, B4, B6, B7). Redrawn as two
  stacked panels. (a) 0–500 K: the Rossini–Jessup line, solid from 273 K (the lower limit of Eq. 38,
  parsed from the registry) to 470 K (the paper's last stated point, the registry row), the dashed
  extrapolation to 0 K, and Section 5.3's point labeled "simpler estimate" (no section number in the
  figure). (b) 0–6000 K: the old 4100 K point and the melting line drawn from it are gone. The
  graphite–diamond–liquid triple point is a shaded box spanning the later temperature range
  (4400–4800 K) at the first estimate's pressure and uncertainty (12.5 ± 1 GPa); a dashed straight
  guide joins it to the calculated line, and the caption says the guide's shape is not known. No
  melting line is drawn (the registry's graphite melting maximum near 4600 K and the 5000 K
  graphite–liquid–vapor point do not agree on a shape). The y axis starts at −0.4 GPa so the
  graphite–liquid–vapor marker sits inside the frame. Caption, long description and CSV all say
  273–470 K; alt text and long description are built from computed values.
- **Definition of "phase"** (science S7): rewritten in the book's own words.
- **Worked example significant figures** (numbers N1): differences keep the decimals of the less
  precise input (5.4/12.3), so x = 0.44, 4.4 L and 5.6 L, computed by a shared `diff_printed()`.
- **"about 99 atm" from "~10 MPa"** (numbers N2; style S13; pedagogy P7): the conversion now has one
  figure (about 100 atm) and moved from the text to the P2 solution, where the problem asks for it.
- **Values typed in the script** (numbers N3, N4; build B4): 101325, 1.01325, 0.01325, 2.00e7,
  "1 Pa to 1 GPa (10⁹ Pa)", 273, 470, the 10^7 exponent, 1.3 GPa in the alt text, and 1000 L per m³
  all now come from constants or registry values in the script.
- **E3(b) repeating the Math note** (style S24; pedagogy P2): E3(b) now asks where the triple-point
  pressure sits between the 10² and 10³ Pa ticks (log10 6.11657 = 0.79). The Math note keeps its
  example.
- **Math note tied to log10 p** (pedagogy P1, P15): the note opens with "distance proportional to
  log10 p", compares it with the pH scale, explains √10 as two equal steps multiplying to ten, and
  names the unlabeled minor ticks; still four sentences.
- **"the other way round"** (style S11): gone with the rewritten E6 solution (pedagogy P6).
- The subsection heading "Carbon dioxide" is kept (style S25), as instructed.

## Science (9 flags: 8 accepted, 0 rejected, 1 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The figure plotted the superseded 4100 K estimate, with a melting line that was an artifact of that choice | Carbon figure redrawn (see above); text gives 12.5 GPa, then the later 4400–4800 K range, then the first estimate of 4100 K |
| S2 | accept | The critical point is not a boiling point | Misconception box: boiling points climb up to the critical point, "where liquid and vapor merge into one fluid"; "every point of the curve below its end" |
| S3 | accept | Placing the boundary at high pressure also needs the molar volumes | "Enthalpies of combustion, heat capacities, and densities"; caption "calorimetric and density data" |
| S4 | accept | 2.2-fold is not "several-fold" | Table caption gives the factor (2.2 between 75 and 100 bar) from the script; P1 solution likewise |
| S5 | accept | A metastable form is not unstable | "not the stable form on the diagram, yet stable in every practical sense" |
| S6 | accept | Section 1.1 does not say the triple point defined the kelvin | "was long used to define the kelvin", cross-reference dropped |
| S7 | accept | Near-verbatim Atkins definition | "a body of matter in which the composition and the physical structure are the same everywhere, so that no property changes abruptly inside it" |
| S8 | accept | 470 K in caption, 475 K in long description | The solid line now ends at the registry's 470 K row; both say 273–470 K |
| S9 | defer | A symbol for the volume fraction of liquid is a notation proposal (x collides with the mole fraction x_B) | None; question for the editor-in-chief (below) |

## Numbers (8 flags: 8 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | 10.2 − 4.77 justifies 5.4, not 5.43 | x = 5.4/12.3 = 0.44; 4.4 L and 5.6 L (Your turn unchanged at 0.28 L) |
| N2 | accept | "~10 MPa" has one significant figure | `s61-glv-atm` with sig(…, 1): about 100 atm (now in the P2 solution) |
| N3 | accept | 1.3 GPa typed in the alt text | Alt text built from `rj_pts[0] * atm_GPa` |
| N4 | accept | Literals in the script | All derived from ATM, PSTD, BAR, W_YMIN/W_YMAX, the Eq. 38 range and the registry rows |
| N5 | accept | Caption and long description disagreed (470 vs 475 K) | Same fix as science S8 |
| N6 | accept | Intermediate differences more precise than their inputs | E4 prints 1.0830 bar (four decimals, like 0.9054); P1 prints 5.58 mol/L |
| N7 | accept | Three-figure inputs moved the second figure of the P3 fraction | Critical density and P3 coexistence densities to four figures (10.62; 18.28, 3.907, …): 0.47, 0.48, 0.49; the script asserts that the printed fractions equal those from unrounded data |
| N8 | accept | 517950 Pa reads as six figures | E2(b) solution divides 0.51795 MPa by 0.101325 MPa; the Pa key is gone |

## Style (26 flags: 25 accepted, 1 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Median sentence 24 words | Split the five sentences named (lines 34–36, 41–43, 92–94, 280–282, 339–341); median now 22 |
| S2 | accept | Five to seven numbers in one sentence | Melting-line sentence split; the coexisting-density sentence keeps one ratio and one pair; carbon triple-point sentence split |
| S3 | accept | "Under the triple-point pressure" reads as "below" | "At the triple-point pressure"; "at 1 GPa ice VI melts" |
| S4 | accept | The pattern paragraph repeated the earlier sentence and its analogy explained nothing | Rewritten with the counting of conditions (with pedagogy P5) |
| S5 | accept | "here a chosen 100 Pa", "6.1 times below" | "We take 100 Pa, which lies below the triple-point pressure of water by a factor of 6.1" |
| S6 | accept | Object-fronted relative clause | "This is dry ice; Section 3.1 describes its use as a coolant." |
| S7 | accept | "holds a state" | "holds liquid at the bottom and vapor above it, so its contents lie on the vapor-pressure curve" |
| S8 | accept | "where" attached to "the figure" | "(the figure marks three with open circles)" |
| S9 | accept | "The same behavior" pointed at the wrong idea | "Going around the critical point also matters in power plants." |
| S10 | accept | "remarkable" as a teaser; two-sentence paragraph | "Surprisingly, at 1 GPa ice VI melts only at 300 K"; paragraph now carries the log-axis remark (pedagogy P3) |
| S11 | accept | British "the other way round" | Removed with the E6 solution rewrite |
| S12 | accept | IUPAC "enthalpy of combustion" | Changed |
| S13 | accept | atm added a third unit to the carbon discussion | 16,000 atm and 13,000 atm dropped from the text; "about 100 atm" moved to the P2 solution, where comparing with atmospheric pressure is the question |
| S14 | accept | One feature, several names | "vapor-pressure curve", "melting line", "sublimation curve" in text, captions and long descriptions; CO2 caption describes where the dashed line meets the sublimation curve |
| S15 | accept | Compared an amount with a pressure | "as long as the partial pressure of water in the air stays below p*" |
| S16 | accept | Reason stated twice; "that temperature" pointed at the wrong case | "because the air touching the glass is cooled until its water vapor reaches the vapor-pressure curve" |
| S17 | accept | Compressed phrasing; "serves" twice | "run above the critical point at temperatures mild enough"; "is a solvent"; "acts as a dial" |
| S18 | accept | Loose "which is how" | "and Section 5.3 used this difference in molar volume to find …" |
| S19 | accept | "only 0.32 of the density" | "only 0.32 times the density" |
| S20 | accept | Lead paragraph ended on a teaser | Names the three differences |
| S21 | accept | Thin fingerprint (low confidence) | "we" in the dew paragraph and the Quick example; "note that" at the dotted guides; no other additions |
| S22 | accept | Two-sentence paragraph finishing the path | Joined to the preceding paragraph |
| S23 | accept | Pressure conversion stated twice | E6 solution rewritten once (with pedagogy P6) |
| S24 | accept | E3(b) repeated the Math note | See above |
| S25 | reject | "Carbon dioxide" is a substance name and stays (editor-in-chief's standing title principle); the checker said "Phases and transitions between them" can stay | None |
| S26 | accept | "While it runs"; 37-word sentence | "While the transition proceeds, the energy supplied as heat drives the change of phase …" and a second sentence with "hence" |

## Pedagogy (15 flags: 15 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | The Math note never stated the rule (distance ∝ log10 p) | See above |
| P2 | accept | E3(b) answerable by copying | See above |
| P3 | accept | The "166-fold" comparison and the log axis's hook invite a misreading | Compared by pressure difference (about 0.1 MPa); one sentence says the hook at the top comes mostly from the logarithmic axis |
| P4 | accept | The axis read as total pressure for boiling and partial pressure for dew without saying so | One sentence: boiling compares p* with the total pressure, evaporation into air with the partial pressure of the water vapor |
| P5 | accept | "three conditions" without the counting | Two phases meet one condition (equal chemical potentials), each further phase adds one |
| P6 | accept | Unit algebra and Z skipped | E6 solution shows Pa = J m⁻³, 7517 mol m⁻³, 1000 L per m³, and Z = Vm/Vm^id = (p/RT)/(amount density) |
| P7 | accept | P2 answerable by copying | (a) now asks how many times atmospheric pressure (about 16,000); (b) asks for the liquid-carbon limit in bar and atm and its ratio to the CO2 triple-point pressure (about 20), then the 4000 K question; (c) kept |
| P8 | accept | No exercise on the key idea | New E2 (`exr-ch06-pha-count`): phases in a flask of ice, water and air; three phases at 1 atm or only at the triple point; why four phases never coexist |
| P9 | accept | "The present temperature scale" unexplained | "the reference data place it at 373.12 K, or 99.97 °C" |
| P10 | accept | Ratio stated between Pa and bar | Critical pressure given as 2.2064 × 10⁷ Pa in that sentence; the two figures keep their own units (the CO2 diagram stays in bar, the book's default) |
| P11 | accept | "6.1 times below" | With style S5 |
| P12 | accept | E2(b) answer printed in the text | "or 5.11 atm" removed from the text |
| P13 | accept | "Heats of combustion" | With style S12 |
| P14 | accept | Power-plant link | With style S9 |
| P15 | accept | Minor ticks not explained | One sentence in the Math note |

## Build (8 flags: 8 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Leader touched the error bar | No leader; the triple-point box is labeled beside it |
| B2 | accept | Calculated segment invisible at full scale | Panel (a) shows it at 0–500 K |
| B3 | accept | Long description and caption disagreed | 273–470 K in both |
| B4 | accept | 1.3 GPa and 101325 typed | Computed (with numbers N3, N4) |
| B5 | accept | Water long description missed the open circles, squares and area labels | Added (three triple points, 209–632 MPa; open squares; area labels) |
| B6 | accept | Marker covered the spine and tick | y axis of panel (b) from −0.4 GPa |
| B7 | accept | Section number typed in the figure | Marker labeled "simpler estimate"; the caption carries the \ref |
| B8 | accept | "Ih" reads as "lh" in Arial | Area labeled "ice"; caption: "the area labeled ice is ice Ih" |

## Totals

Accepted 64, rejected 1, deferred 1 (of 66).

## Deferred questions for the editor-in-chief

1. **Volume fraction of liquid** (science S9): the Worked example and P3 call it $x$, which can be
   read as the mole fraction $x_\mathrm{B}$. Propose a symbol for the Chapter 6 batch (for example
   $\phi_\mathrm{l}$), or write it in words?
2. **$p^*$ for the vapor pressure** (writer note; packet §4): not yet in `notation.md`; the Chapter 6
   batch proposes it so that Chapter 7 can continue it in Raoult's law.

Notes, not questions: the triple-point box in panel (b) combines the later temperature range with the
first estimate's pressure; the caption says so. The registry's secondary rows 5 and 6 of
`C.phase_diagram_key_points` (1.3 GPa at 0 K, 2 GPa at 500 K; registry flag N1) are still open for
the registry agent; this section does not use them.

## Builds and checks

- `python -I compute/ch06/ch06_01.py`: runs, all asserts pass. Every `\val{s61-…}` in the three
  section files is defined, and every key the script writes is used.
- `build_figures.ps1`: completed. All three figures rendered and inspected (carbon PDF at 250 dpi
  and in the print PDF, page 81); fonts ArialMT and Arial-ItalicMT only; no label touches a line.
- `build_print.ps1`: veraPDF `PASS …\sandboxes\s61\book_print.pdf ua2`; no undefined references.
- `build_html.ps1`: "Conversion complete: No obvious problems". The first HTML build flagged a
  parenthesis split across two math pieces in the E6 solution I had rewritten; fixed, and both
  editions rebuilt.
- axe-core (`tools/axe/audit_all.js`, FILTER
  `/^(Ch6\.S1|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab):
  `{"pages":12,"runs":48,"viol":[],"overflow":[]}`. `axe.min.js` removed afterward.
- `prose_stats.py`: 3,497 words (target 4,000, range 3,200–4,800), median sentence 22 words (was
  24), 1 short paragraph opener, 0.3 colons per 1,000 words, no short pairs.
