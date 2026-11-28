# Editor log: Section 17.3 Electron spin and the fine structure of spectra

Editor agent (claude-opus-5-5), 2026-11-15. Brief: `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Sandbox `sandboxes/s173`. Files edited: `src/ch17_03.tex`,
`src/ch17_03_practice.tex`, `src/ch17_03_solutions.tex`, `compute/ch17/ch17_03.py`,
`figures/src/ch17_03_sg.tex` (figures and `compute/out/ch17_03.tex` regenerated).

## Root fixes (each closes several flags)

- **Vectors:** all 43 Unicode bold italic letters replaced by `\vect{l}`, `\vect{s}`, `\vect{j}`;
  head comment updated. Print text layer now holds U+1D48D, U+1D494, U+1D48B (bold italic) and no
  bold upright U+1D425/1D42C/1D423; veraPDF PASS.
- **13.3 overlap:** Example 17.1 retitled "What spin–orbit constant does sodium's doublet imply?";
  it cites 13.3 for the 3p levels and their 17.196 cm⁻¹ splitting (13.3's three decimals) and
  does only new work: ζ, the weighted-center check, and ζ of sodium's 4p pair from Table 17.1
  (3.73 cm⁻¹, 3p's constant 3.07 times as large). The photon-energy, meV and "both look yellow"
  steps are gone. P17.4 is now the spin moment (`prc-ch17-spi-moment`): μ_B from e, ħ, m_e with
  the unit check to J T⁻¹, μ_z for m_s = ±½ and its direction, comparison with an m_l = +1 orbit.
- **Vacuum wavelengths:** 589.1583 and 589.7558 nm, 0.5975 nm apart (difference of unrounded
  values; equals the difference of the printed ones), now in the D-line paragraph, Figure 17.2 and
  its long description.
- **Unchanged storyline;** heading 1 renamed (style S19, below).

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | "right number for the wrong reason" contradicts the 2l + 1 argument; no source for Bohr's exclusion of m = 0 | Look back: "read in 1922 as confirming Bohr's theory …"; number claim dropped |
| science S2 | accept | parity rule holds for electric-dipole lines only | "In an electric-dipole transition, the kind that gives the ordinary strong lines, …" |
| science S3 | accept | 2s does decay (two photons) | 2s paragraph rewritten: no ordinary line to 1s, lives far longer than 2p |
| science S4 | accept | ppm against the level's height above 1s was ambiguous | ratio now against the binding energy of n = 2 (13 ppm, script: limit − 2p mean), said once, with |E₂| of 17.1; preview number at the spin–orbit paragraph removed |
| science S5 | accept | lens-shaped traces need a ribbon beam | end-on view draws a flat ribbon; long description and caption say so. Schematic still needs the human review (deferred, below) |
| science S6 | accept | classical moments precess, they do not just turn | uniform-field sentence: no net force; moment tied to an angular momentum precesses and keeps μ_z |
| science S7 | accept | [Kr]4d¹⁰ fills subshells, not shells | "closed subshells" |
| science S8 | accept | P17.4(a) repeated 13.3 | P17.4 replaced (root fix) |
| numbers N1 | accept | 0.004 nm from rounded values | separation from unrounded wavelengths, printed 0.003 nm; wavelengths to four decimals (819.7077, 819.7044) |
| numbers N2 | accept | 0.598 from rounded values | four decimals, 0.5975 nm (root fix) |
| numbers N3 | accept | mojibake CSV header | "cm−1" with a real U+2212, written by `−` in the script |
| numbers N4 | accept | R∞ printed unlike 17.1 | 109,737.32 cm⁻¹ (sig 8), as the 17.1 draft prints it (no 17.1 final yet); Dirac value from it |
| numbers N5 | accept | 0.2% did not follow from 0.365/0.366 | Dirac 0.3652 against measured 0.3659 cm⁻¹, 0.2% from those printed values |
| numbers N6 | accept | alt text lacked unit | "0.366 reciprocal centimeters apart" |
| numbers N7 | accept | 3 vs 4 figures in one clause | 0.3659 cm⁻¹ with 10.97 GHz |
| numbers N8 | accept | typed values | c from const("c"), T from T_room, k_B from sci(), long-description axis ranges from the plotted limits |
| numbers N9 | accept | same as science S8 | P17.4 replaced |
| style S1–S16 | accept | Unicode bold vectors | `\vect` throughout (root fix) |
| style S17 | accept | short pair and struck/stuck jingle | "on which the atoms condensed into a thin deposit; the whole measurement is now called …" |
| style S18 | accept (reworded) | "Two is not an odd number" | "… nothing between them (Figure 17.1b), an even number, and …" |
| style S19 | accept | heading said spots, text traces | heading "Two traces where theory allowed only an odd number" (not a commercial-heading rename) |
| style S20 | accept | "by then" unanchored | "By the time of the decisive run, Stern had moved to Rostock …" |
| style S21 | accept | calque | "On the night of" |
| style S22 | accept (reordered) | "Their" ambiguous | "In their paper, received by …, Gerlach and Stern presented …" |
| style S23 | accept | stilted | "We start from a classical picture of …" |
| style S24 | accept | "twice" three times, direction twice | "Its measured value is"; last two sentences cut to one |
| style S25 | accept | surplus forward pointer | clause and preview number removed (see S4) |
| style S26 | accept | Math note restated Eq. 17.4 | Math note keeps the general rule, m_j, and the count, which now checks Eq. 17.4 |
| style S27 | accept | comma splice | "… and j = s, so the combination vanishes and an s level does not split." |
| style S28 | accept in part | duplicate clause | duplicate clause dropped; kept in the same paragraph (a one-sentence paragraph would be too short) |
| style S29 | accept | "lies beyond" twice | "A small gap of 0.0353 cm⁻¹ still separates 2s from 2p ²P₁/₂, and even that theory does not account for it." |
| style S30 | accept | second citation of 13.3 for the doublet | "the two D lines of the opening paragraph" |
| style S31 | accept (reworded) | "the upper level is two" | "… the line is double because its upper level is split in two while its lower level is not." |
| style S32 | accept | vague, ratio twice | passage removed with the Example rewrite |
| style S33 | accept | "47 times smaller" | "about 1/47 of sodium's" |
| style S34 | accept | hidden "respectively" | 4p–3s line; then "In the infrared, 3d reaches 3p near … and 4s reaches 3p near …" |
| style S35 | accept | serial commas | all seven places, box title included |
| style S36 | accept | alt text unit | as numbers N6 |
| style S37 | accept | α collision | "the first Lyman line" |
| style S38 | accept in part | thin on "we" | "We start …", "we find", "we write it as"; no "Notice that" added |
| style S39 | accept | P17.3(c) wording | "collisions spread the excited atoms over the two 3p levels. In what proportion …" |
| style S40 | accept | numerals one to nine | words in solutions of P17.2, P17.3, C17.3 |
| pedagogy P1 | accept | Example redid 13.3 | root fix (ζ, center check, 4p comparison) |
| pedagogy P2 | accept | P17.4 redid 13.3 | replaced by the spin-moment item |
| pedagogy P3 | accept | no item on μ_B or g_e | new P17.4 |
| pedagogy P4 | accept | "turn about their sum" contradicts 16.2 | only j keeps a sharp length and z component; l and s drawn on cones about j at a fixed angle |
| pedagogy P5 | accept | step to Eq. 17.5 missing | E_so = (hcζ/ħ²) l·s written first, then the substitution |
| pedagogy P6 | accept | ring-current algebra skipped | period 2πr/v, charge per time, and [−ev/(2πr)] × πr² = −evr/2 shown |
| pedagogy P7 | accept | same as science S1 | as S1 |
| pedagogy P8 | accept | 2p ²P₁/₂ lies below 2s | 2s paragraph names the 2p ²P₁/₂ jump (0.0353 cm⁻¹, far too slow to matter) |
| pedagogy P9 | accept in part | P17.6 copied the text's answers | P17.6 now asks four transitions the text does not discuss (4p→3d, 4p→4s, 4p→3p), wavelengths in µm, and the 3d→3p₃/₂ separation; P17.3 kept (it trains the J and k_BT conversion the text does not show) |
| pedagogy P10 | accept | vector rules unnamed | "multiplying out as for (a + b)²", a·a and ab cos θ cited to 16.2 |
| pedagogy P11 | accept | force rule unnamed | "minus the slope of its energy (Section 15.3), −dE/dz = μ_z dB/dz" |
| pedagogy P12 | accept | parity asserted | clause: a 2p orbital is proportional to z (17.2), an s orbital depends on r alone |
| pedagogy P13 | accept | labels switch silently; l vs L | clause at first bold l ("the L of Section 16.2, written in lowercase"); sentence that states are labeled n, l, j, m_j under the coupling |
| pedagogy P14 | accept | αc stated as fact | "where quantum mechanics gives the electron a root-mean-square speed of αc" |
| pedagogy P15 | accept | Unicode vectors | root fix |
| build B1 | accept | bold upright in print | root fix; text layer checked |
| build B2 | accept | CSV mojibake | as numbers N3; HTML table rebuilt |
| build B3 | accept | e/2m_e misparsed | e/(2m_e) at both places |
| build B4 | accept | band 2.4:1 | fill garnet!65 (about 3.7:1) with a full-garnet 0.6 pt outline |
| build B5 | accept | labels touching | panel stubs moved off the spine; 2p levels in panel b start further right; 2s label below its level; D1/D2 labels on three lines (four-decimal wavelengths); rendered and checked |
| build B6 | accept | alt text unit | as numbers N6 |
| build B7 | accept | single line of the misconception box at the top of page 9 | resolved by the reflow; the box now breaks with four lines on page 9 |
| build B8 | accept | underfull lines in Example 17.1 | Example rewritten; Answer and Your turn reordered; no underfull box left in ch17_03.tex |

## Deferred to the editor-in-chief

1. Figure 17.1 (schematic) needs the human review that `spec/figures_and_accessibility.md` §1
   requires, now with the ribbon-shaped beam in the end-on view.
2. R∞ is printed as the 17.1 draft prints it (109,737.32 cm⁻¹); recheck when 17.1's final lands.

## Checks

si_comma_check 0 hits; prose_stats 3,815 words, median 22, 1 short opener, 0.3 colons per 1,000;
column_gaps pages 13–18: 0 columns over 10%; print veraPDF `PASS …\sandboxes\s173\book_print.pdf ua2`
(text layer: bold italic l, s, j, L only; no bold upright); only remaining box warning in the
section is an underfull line in P17.6 (badness 2837). HTML: "Conversion complete: No obvious
problems"; Ch17.S3.html has 48 bold italic l/s/j, no bold upright, no mojibake, no merror; CSV
header "cm−1". axe (audit_all.js, section FILTER): 19 pages, 76 runs, 0 violations; at 320 px only
Chx1.html overflows (known front matter). axe.min.js removed; own tab closed.
