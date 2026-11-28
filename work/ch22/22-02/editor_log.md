# Editor log: Section 22.2 Rotational spectra

Editor agent, 2026-11-15 (brief `work/prompts/part4_checks/22.2_editor.md`, common block v4, Part IV writer rules).
Files changed: `sandboxes/s222/src/ch22_02.tex`, `ch22_02_practice.tex`, `ch22_02_solutions.tex`,
`compute/ch22/ch22_02.py` (and its outputs `compute/out/ch22_02.tex`, `figures/ch22_02_co.{pdf,svg,csv}`).
No registry entry changed. Item numbers below are the new ones: a Practice item was inserted as P22.2, so the
writer's P22.2–P22.5 are now P22.3–P22.6.

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | J_max did not follow from the printed ratios | Ratios printed to four figures (1.808, 180.8), k_BT/hc of the cloud to four (6.950); J_max computed from the printed ratio (0.84, 12.9) |
| N2 | accept | 3458.16 − 19.8 ≠ 3438.3; residual misstated | Distortion term to four figures (19.82 GHz), predicted line 3438.34 GHz from the printed numbers (subtraction shown), residual 0.025 GHz; Answer line follows |
| N3 | accept | r0 to five figures from B0 printed to four | Table B0 to four decimals (CO 1.9225, as in the text), r0 computed from the printed B0 and asserted against the unrounded value |
| N4 | accept | "27, 000" in math mode | Solution prints 4 × 0.1835 MHz × 30³; key `s222-p4-jcube` removed |
| N5 | accept | Fifth figure of the 13CO prediction not supported; measured line not in the registry | Printed to four figures (110.2 GHz) and called "the predicted line" |
| N6 | accept | Half the spacing is c(B0 − 14D̃), printed to ten figures | cB̃0 = 57.6334 GHz and B̃0 = 1.9224 cm⁻¹; one sentence says why it lies below the catalog's 1.9225 (distortion) and that this moves r0 by 0.003 pm; chain to r0 from the printed values |
| N7 | accept | Percentage from the unrounded B | Computed from the printed 1.479 (0.05%) |
| N8 | accept | u → kg factor missing in the Math note | Note prints I = 4.319 × 10⁵ u pm², 1 u = 1.661 × 10⁻²⁷ kg and 1 pm² = 10⁻²⁴ m² before the kg m² value |
| N9 | accept | Typed J values in C22.1 | J values through `\val` (`s222-c1-j10` …) in item, solution and text |

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | "three kinds", then a fourth | "How many of the three moments are equal sorts molecules into kinds of rotor, and three of these kinds have simple patterns of levels" (heading kept) |
| S2 | accept | Caption said "most common isotopic form" while HBr is H81Br | Caption: "… most common isotopic form of each molecule except HBr, whose constants are tabulated for H81Br"; the duplicate note sentence removed |
| S3 | accept | "lightest atoms have the largest constants" is false (HI > 3 × CO) | Caption: "the molecules that contain a hydrogen atom have the largest constants"; text: "whose light hydrogen atom and short bond" |
| S4 | accept | Example's B0 is B0 − 14D̃ at seven figures | See N6 |
| S5 | accept | 13CO at five figures; isotope sentence | See N5; "not the equilibrium bond lengths" in the isotopic-substitution paragraph |
| S6 | accept | Any three axes vs the principal axes | "about three particular perpendicular axes … (the principal axes, which a symmetry axis fixes)" |
| S7 | accept | "Each single state of J = 0" | "The single state of J = 0" |
| S8 | accept | "well on the way" overstates 0.17 | "would already miss the line by that fraction of the distance to its neighbor" |
| S9 | accept | "although" runs the wrong way | C22.2: "A chlorine atom is much heavier than a fluorine atom, and the bond of HF is shorter." |
| S10 | accept in part | "Equilibrium" geometry not backed by the registry | "a fixed one"; the umbrella-vibration mechanism (low confidence) not added, and the analogy to Table 22.1 dropped so no mechanism is asserted |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Model as agent in the first sentence | "Starting from the known bond length of carbon monoxide, we predicted its first rotational line in Section 16.3 and found it close to …" (does not open with the cross-reference) |
| S2 | accept | Same as science S1 | As science S1 |
| S3 | accept | Bold at third use | `\term{rotational spectrum}` in the lead's first sentence; plain at the figure |
| S4 | accept | Chain stated three times | Second sentence of the paragraph before the Example cut; "and it starts from the spacing of the lines" keeps the link |
| S5 | accept | Lead promised line heights = populations | "rise and fall with the populations" |
| S6 | accept | Announcement | "Run backward, from the lines to the bond, the reasoning of Section 16.3 answers the second question." |
| S7 | accept | "we" at 1.0 per 1000 | "we obtain the rotational terms"; "We find the most populated level"; plus the opening sentence |
| S8 | accept | "therefore" vs accordingly/hence | Line 119 "hence"; radio-telescope sentence "accordingly" |
| S9 | accept | Idiom | "inversely proportional to the moment of inertia" |
| S10 | accept | Spectrometers read wavenumbers vs microwave frequencies | "what an infrared spectrometer reads" |
| S11 | accept | `\emph` for a defined term | `\opchemterm{rotational terms}\index{rotational term}` (bold, singular index entry) |
| S12 | accept | 47-word Math note sentence | Split; the note stays at four sentences (first two merged with a semicolon) |
| S13 | accept | Two 8–9 sentence paragraphs | New paragraphs at "A symmetric rotor …" and "The gross selection rule …" (split there, not at "The strength …", so no two-sentence paragraph) |
| S14 | accept | "a joule is a kg m² s⁻²" | "1 J = 1 kg m² s⁻²" |
| S15 | accept | Respectively construction | "by 0.24 pm for N2, by 0.26 pm for CO, and by 0.89 to 1.05 pm for the hydrogen halides" |
| S16 | accept | Fluorine not light | As science S3 |
| S17 | accept | "term" twice | "small negative correction" |
| S18 | accept | Two "at" phrases | "In a spectroscopic catalog that computes …, the strongest line at 300 K is J = 13 ← 12, …" |
| S19 | accept | Verb split from object | "outweighs the Boltzmann factor for several levels, because that factor falls only slowly at first" |
| S20 | accept | Anthropomorphism | "Each polar molecule has its own comb of lines, which identifies it." |
| S21 | accept | Vague | As science S8 |
| S22 | accept | "This" without antecedent | "The fitted cB̃ agrees closely …" |
| S23 | accept | "average hydrogen atoms" | "whose hydrogen atoms lie on average slightly farther from the axis" |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Central chain never practiced | New P22.2 (`prc-ch22-rot-lines`): two CO lines a radio telescope records (J = 3 ← 2, 4 ← 3, measured, catalog): assign J from the spacing, then cB̃0, B̃0, I, r0 (113.10 pm, 0.01 pm above the Example because the higher lines close up more). The registry holds no line list for another polar diatomic, and editors add no registry entries; see the question below |
| P2 | accept | Text printed P22.3's 1000 K answer | Text now: "so quadrupling the temperature merely doubles J_max + ½"; the 1000 K number left to the item |
| P3 | accept | Answers printed in the text | P22.1 list: N2, acetylene, NH3, benzene, SO2, formaldehyde (four the text does not classify); solution uses the threefold-axis and inversion rules; dipoles of SO2 and CH2O from the registry |
| P4 | accept in part | C22.1(c) duplicated P22.5 | Last clause of C22.1(c), its solution sentence and Answer clause removed (keys `s222-c1-shift30*` removed). P22.5 kept: a one-idea item at another J is legitimate practice |
| P5 | accept | "although" | As science S9 |
| P6 | accept | Expansion skipped | Sign bookkeeping sentence and (J + 2)² − J² = J² + 4J + 4 − J² = 4(J + 1) shown |
| P7 | accept | J_max steps skipped | Bracket form of the derivative; "An exponential is never zero, so the bracket must vanish"; square root, subtract 1, divide by 2 with (2/x)^½/2 = (1/2x)^½. The analogy clause to Section 1.2 not added |
| P8 | accept | Math note after the result | Math note moved directly after the derivative, before the steps to Eq. 22.6 |
| P9 | accept | Parity link missing | "a photon joins only states of opposite parity … so two states with the same J have the same parity, and ΔJ = 0 is excluded" |
| P10 | accept | Conversion skipped | As numbers N8 |
| P11 | accept | Ångström never defined | P22.4 and P22.6 in u pm², constant 1.6858 × 10⁵ cm⁻¹/(I/u pm²); conversion to kg m² shown in P22.4 |
| P12 | accept | Distortion used before introduced | As N6, with "(the distortion of the next subsection)" |
| P13 | accept | Square root and m → pm silent | "r0 = 1.13091 × 10⁻¹⁰ m (the square root halves the exponent), or 113.09 pm" |
| P14 | accept | Which F̃ in the derivative | "using the rigid-rotor terms of Eq. 22.1, since the distortion correction is negligible for the levels that matter at room temperature" |
| P15 | reject | The packet asks for the box; its per-state numbers (15 states, 0.59 each) are new, and the earlier paragraph states the reasoning once in general | none |
| P16 | accept | Same as style S10 | As style S10 |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | "27, 000" in print and split in MathML | As N4 |
| B2 | accept | Example display split across pages | `\\*` between the align* rows; in the new build the display stays whole |
| B3 | accept | Leader line touched sticks 2 and 3 | Label "J = 1 ← 0" placed just right of and above its stick with a nearly vertical leader; PDF rendered and checked |
| B4 | accept | Arial ν reads as v | Axis labels "Frequency/GHz" and "Wavenumber/cm⁻¹", as the figure of Section 13.1 does (an italic Arial ν also reads as v, per the 13.1 script); CSV headers keep the symbols |
| B5 | accept | In-panel labels 7.8 pt final | 7.5 pt in the figure (about 8.4 pt at the printed column width) |

## Counts

Numbers 9 accepted; science 10 accepted (S10 in part); style 23 accepted; pedagogy 15 accepted (P4 in part), 1 rejected
(P15); build 5 accepted. Nothing deferred.

## Question for the editor-in-chief (not blocking)

- P22.2 practices the central chain on CO's J = 3 ← 2 and 4 ← 3 lines, because the registry holds no measured line
  list for another polar diatomic. A CDMS line list for CS or SiO (molecules found in space) would let the item use a
  second molecule; that is a registry addition for a registry agent.

## Checks after editing

- `compute/ch22/ch22_02.py` reruns with every assert; all `\val` keys in the three files exist.
- `tools/si_comma_check.py`: 0 hits. `tools/prose_stats.py`: 3081 words (target 3,200; range 2,560–3,840), median
  sentence 21, 4.2 short sentences per 1,000, colons 0.6 per 1,000, 2 short "openers" (the Quick example's first line and
  a table row, both artifacts).
- `build_figures.ps1`, `build_print.ps1`: PDF/UA-2 PASS (veraPDF). `column_gaps.py --pages 4-8`: 0 columns over 10%.
- `build_html.ps1`, then the headless axe audit over every page of the short book (39 pages, 156 runs): first run 0
  violations but a 320 px overflow on the Chapter 22 solutions page (the new P22.2 solution's inline chain for I); the
  chain was split into separate math pieces, and after a rebuild of both editions the audit gives 0 violations and no
  overflow. Final print build: PDF/UA-2 PASS.
