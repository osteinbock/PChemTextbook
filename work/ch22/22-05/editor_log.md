# Editor log, Section 22.5 Normal modes of polyatomic molecules

Editor agent, 2026-11-15. Brief: `work/prompts/part4_checks/22.5_editor.md` with `editor_common_v4.md` and
`writer_part4_2026-11-15.md`. Sandbox `sandboxes/s225`. Files changed: `src/ch22_05.tex`,
`src/ch22_05_practice.tex`, `src/ch22_05_solutions.tex`, `compute/ch22/ch22_05.py` (and the figures and
`compute/out/ch22_05.tex` it writes). No registry entry changed. No heading renamed (the five subsection
headings state the physics and match no commercial heading).

## Root fixes (several flags, one cause)

- **"Every atom moves in every mode"** (ST1, S1, S2, P1): caption now opens "In a normal mode the atoms move
  in step at one frequency, and only the modes that change the dipole absorb infrared light"; the text says
  "In water's modes every atom moves, and in every mode the displacements keep the center of mass in place";
  the misconception reply says "A normal mode is rarely confined to one bond. The atoms around the group move
  too, more or less ...". Carbon at rest in the symmetric stretch of CO2 now contradicts nothing.
- **Formic acid against Table 1** (N4, P3, S4, S8): the paragraph on small shifts moved before the Worked
  example, rewritten without formic acid and with formaldehyde's C=O 15 cm⁻¹ above acetone's; the Method says
  to match the nearest group "allowing for the small shifts that neighboring groups cause"; the Answer says why
  3570 lies 111 cm⁻¹ below methanol (the O–H sits next to a C=O group) and that it lies 196 cm⁻¹ above every
  C–H band of the table; the C–H range 2896–3105 is restricted to the hydrocarbons in text and caption; the
  fundamentals are "of the single molecule".
- **Minus signs in P22.3** (N2, B2): the script writes magnitudes (asserting both estimates fall short), and
  the solution and Answer line say "0.3% and 1.9% below".
- **Practice set** (P4, P5, P6, P10): SO2 item (21.3's) replaced by carbonyl sulfide (exclusion rule, linear
  without a center of inversion); greenhouse item replaced by CO, HCl and Cl2 (rule, plus where their bands
  fall on Figure 22.2: 1.9% and 0.12% of the surface's peak); new group-frequency item (two unlabeled samples,
  formaldehyde and methanol, identified by counting and by Table 1); C22.2(a) dropped (repeated P22.1(b)).

## Decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| ST1 | accept | error: contradicts carbon at rest in CO2's symmetric stretch | root fix above |
| ST2 | accept | therefore 6 / thus 2 against accordingly 1 / hence 1 | now accordingly 2, hence 2, therefore 2, thus 1 |
| ST3 | accept | announcement | "A spectrum does not show all of them, because symmetry decides which modes can absorb or scatter light." |
| ST4 | accept | three paragraphs of 8–9 sentences | puzzle paragraph trimmed (P7) to 5; N2O/ethylene paragraph split; water vapor and methane moved to the subsection's first paragraph; Planck paragraph split |
| ST5 | accept | object-first relative clause | "methane, whose chemistry in air was the subject of Sections 10.1 and 10.4, has bands of its own" |
| ST6 | accept | awkward word order | "decide from the species of a mode whether it appears in a spectrum" |
| ST7 | accept | "it" meant the surface | "where the surface emits only 0.9% of it" |
| ST8 | accept | "Its" in caption | "The symmetric stretch of carbon dioxide is listed ..." |
| ST9 | accept | one settles a case | "settles the case of carbon dioxide" |
| ST10 | accept | appositive between subject and verb | sentence rewritten with S3 |
| ST11 | accept | qualification inside the main clause | "rules out a center of inversion, unless the match is accidental" |
| ST12 | accept | clumsy clause | "because they share the oxygen atom and stretching one pulls on the other; the two combinations then have different frequencies" |
| ST13 | accept | four-word punch sentence | joined: "and that air is cold, because air cools as it rises and expands (Section 2.4)" |
| ST14 | accept | anthropomorphic "needs" | "only an oscillating dipole lets a molecule absorb an infrared photon" |
| ST15 | accept | common name once | "Dinitrogen oxide (nitrous oxide)" |
| ST16 | accept | detour | heat-capacity paragraph cut to one sentence (with P8) |
| ST17 | accept | moot | the gases solution was replaced (P6) |
| N1 | accept | 5.9% did not follow from printed 0.948 | μ(O–H) printed at four figures, 0.9481 u; percent computed from the printed masses (still 5.9%; 0.728 and 2680 unchanged) |
| N2 | accept | hyphen minus in text mode | magnitudes and "below" (root fix) |
| N3 | accept | "two of them form the bends" miscounts | "Its two bends are each a degenerate pair" |
| N4 | accept | 3570 outside the table's O–H values | root fix above |
| N5 | accept | 1500 cm⁻¹ typed, no source | removed; the low bands are named by their highest member from the data ("at 1387 cm⁻¹ and below"), and the fingerprint region is described without a number |
| N6 | accept | stale comments | comments now 96 percent and 426 cm⁻¹ |
| S1 | accept | error, same cause as ST1 | root fix |
| S2 | accept | error in the misconception reply | root fix |
| S3 | accept | three of four CO2 modes make a dipole | entry: "three of them unbalance the molecule's charges as they go, the two bends (in perpendicular planes, at one wavenumber) and a stretch ..." |
| S4 | accept | 2896–3105 holds for hydrocarbons only | text and caption restricted to the hydrocarbons; formaldehyde's 2782/2843 used in the new P22.4 solution |
| S5 | accept | arrows are normalized displacements | caption: "direction and relative size of each atom's displacement ... drawn to one scale"; "half-cycle" and "to scale" removed from caption and text |
| S6 | accept | alt text wrong for the 217 K curve | new alt text (with B4) |
| S7 | accept | 7.4 wording | "the intensive variables that can be changed independently without changing the number of phases" |
| S8 | accept | values are the monomer's | "measured fundamentals of the single molecule in the gas" |
| S9 | accept | same as N3 | as N3 |
| P1 | accept | error, same cause as ST1 | root fix |
| P2 | accept | step from 13.2's law not shown; 2.821 unexplained | starts from 13.2's per-frequency form and its root 2.821, shows dν = c dν̃, says the surface form changes only a constant factor |
| P3 | accept | two of three assignments outside the caption's ranges | root fix; caption "stay near the same wavenumber" |
| P4 | accept | no item trains group frequencies | new P22.4 (prc-ch22-nor-bottles) |
| P5 | accept | duplicates 21.3's prc-ch21-sel-so2 | replaced by carbonyl sulfide (prc-ch22-nor-ocs) |
| P6 | accept | asked for the list the text prints | replaced by CO, HCl, Cl2 and Figure 22.2 |
| P7 | accept | puzzle closed twice | second pass keeps only the inversion argument; repeated wavenumbers cut |
| P8 | accept | heat-capacity detour | one sentence (3.22 k_BT, Figure 2.7, Table 2.2); kT/hc and the Boltzmann factor no longer printed |
| P9 | accept (part) | proportionality left implicit | clause "Because Eq. 15.9 makes the frequency proportional to μ^(−1/2) for a fixed force constant"; masses not spelled out (Eq. 15.8 cited) |
| P10 | accept (part) | C22.2(a) repeats P22.1(b) | C22.2(a) dropped; C22.1(b) kept, because it asks for the ratio to the bend, not the text's percent of the peak, and (c) needs it |
| P11 | accept | why high air is cold | Section 2.4 cited in one clause |
| P12 | accept | Math note restated 3N | note opens "Of the 3N independent motions, ..." |
| B1 | accept | label crossed the bend line | label "air, 217 K" moved to the right of the bend line, between the curves (caption gives 11 km); rendered and checked |
| B2 | accept | as N2 | as N2 |
| B3 | accept | no unit | "peaks at 426 reciprocal centimeters" |
| B4 | accept | alt text missed the message | "Graph of blackbody emission against wavenumber: at the CO₂ bend, 667 cm⁻¹, air at 217 K emits 0.33 times as much as the 288 K surface." |
| B5 | accept | O arrows as dots; CO2 arrows above atoms unexplained; 7.6 pt labels | water's oxygen arrows drawn 5 times enlarged (said in caption and long description); caption says CO2's stretch arrows are drawn above the atoms; Figure 22.2 figsize 3.02 in, saved 3.27 in wide (labels about 8 pt) |
| B6 | accept | break after the en dash | group names written \mbox{O--H}, as 20.3 does (49 places in the three files) |

**Counts:** style 17 accepted; numbers 6 accepted; science 9 accepted; pedagogy 12 accepted (2 in part);
build 6 accepted. None rejected or deferred.

## For the editor-in-chief (carried from the writer note, not decided here)

- Figure 22.1 is a molecular drawing made in matplotlib from Psi4 vectors and needs the human schematic review
  (figures_and_accessibility.md §4); water's oxygen arrows are now enlarged 5 times, said in the caption.
- Figure 22.2 stays a computed model; the measured AIRS spectral outgoing longwave data need an Earthdata login
  (registry flag N6).
- Notation proposals of the writer note (N for the number of atoms; ν̃₁, ν̃₂, ν̃₃ as mode labels).
- The D2O page's reference key for ν3 (1998Var:121) points to an unrelated paper; the value matches the page.

## Builds (final)

- `compute/ch22/ch22_05.py`: 169 values; both figures rendered and inspected.
- `build_print.ps1`: veraPDF PDF/UA-2 PASS; no undefined references or overfull boxes; `column_gaps.py --pages
  10-14`: 0 columns over 10%.
- `si_comma_check.py`: 0 hits. prose_stats: 3198 words, median 21, 8 short sentences (2.5 per 1k), 0 short
  openers, 0.6 colons per 1k, 0 short pairs.
- `build_html.ps1`: complete, every page h1 1, leftovers 0. Headless axe (`tools/axe/audit_all.js`, all 39
  pages of the short book, 320 px and 1000 px, details closed and open): 156 runs, 0 violations, no page
  wider than 320 px; axe.min.js removed afterward. HTML prints the \mbox group names as "O–H".
