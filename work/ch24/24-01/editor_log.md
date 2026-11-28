# Editor log: Section 24.1 Nuclear spins in a magnetic field

Editor agent (claude-opus-5-5), 2026-11-15. Brief: `work/prompts/part4_checks/24.1_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Sandbox `sandboxes/s241`; files edited:
`src/ch24_01.tex`, `src/ch24_01_practice.tex`, `src/ch24_01_solutions.tex`, `compute/ch24/ch24_01.py`
(and the figure, CSV and values it writes). No registry change; no heading renamed (the A look back box
title changed, S17).

## Decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | 55.4 mK is the error of Eq. 24.5, not of the Math note's step alone | "The excess of Eq. 24.5 is accurate as long as x stays well below 1; ... reaches 1% only at 0.0554 K (C24.1)" |
| science S2 | accept | Delta m_I = 0 is excluded because m_I alone labels the levels, not by 17.3's parity rule | "one unit of angular momentum (17.3), so a single photon can change m_I by at most one. Since m_I alone labels the levels, a step that leaves m_I unchanged is no transition at all, and the allowed steps are Delta m_I = +-1"; "as in the selection rule of 17.3" dropped |
| science S3 | accept | shielding is tens of ppm for 1H, hundreds for 13C, 19F, 31P | Table 24.1 caption: "shift each frequency slightly, by tens of parts per million for 1H (25.7 ppm in water) and by up to hundreds for 13C, 19F, and 31P (Section 24.2)"; 25.7 computed from constants.gamma_p_shielded (new key s241-shield-ppm) |
| science S4 | accept | the quotation sits only in the registry note (papers not read; Purcell refers to Bloch's lecture) | quoted clause and the water-sample implication dropped; "Bloch's group detected the precession itself." kept; script no longer asserts the note phrase |
| science S5 | accept | like nucleons pair | "protons pair their spins with protons, and neutrons with neutrons" |
| science S6 | accept | the static net moment is the source of the signal, not what the coil detects | misconception: "is the source of the signal that an NMR instrument detects" |
| science S7 | accept | 500 nm is blue-green | "blue-green light of 500 nm" |
| numbers N1 | accept | k_BT must match Chapters 1, 4, 15, 16, 17 (4.114e-21 J) | script: kT = KB*T_ROOM (asserted 4.114); x printed to four figures, 6.446e-5 (halved, see N2); excess 3.22e-5, 32 per million, 500,016/499,984 unchanged; vis-x 96.6 now follows from the printed k_BT (asserted) |
| numbers N2 | accept | halving a three-figure x rounded up | x printed to four figures wherever halved: Example 9.669e-6 -> 4.83e-6, 4.83 per million, 3.22e17 protons; P24.3 molar gap 0.05095 J/mol, x 1.977e-5 -> 9.89e-6, 6.59e14 (each asserted) |
| numbers N3 | accept | tanh printed to three figures gave 1.27%, not 0.988% | tanh(0.1732) printed 0.17149; shortfall computed from the printed values, 0.987% |
| numbers N4 | accept | same as science S1 | see S1 |
| numbers N5 | accept | typed numbers in alt text and long description | YMAX variable for the axis and the long description; "about {sig(slope,1)} times" in the alt text |
| numbers N6 | accept | stale comments | comments refreshed (96.6, 0.987, 0.17149, 4.83, 8.461, docstring 8 digits) |
| pedagogy P1 | accept | same root as science S2 | see science S2 (worded with the levels argument rather than the field direction) |
| pedagogy P2 | accept | caption must stand alone | Figure 24.1 caption gives both fields: "marked at 1.41 T (a bar with end caps; the benchtop magnet of Example 24.1) and at 9.40 T (a double arrow)" |
| pedagogy P3 | accept | two magnets kept (orchestrator); the promise of one field is false | "the field we keep throughout this section" dropped; Example 24.1 adds 'which makes this a "60 MHz spectrometer"' (s241-ex-spec) |
| pedagogy P4 | accept | P24.5 asked for what the text prints | replaced by prc-ch24-nuc-glycine: which nuclei of natural glycine give a signal and with how many levels; fraction of molecules with at least one 13C (2.11%) |
| pedagogy P5 | accept | P24.2(c) was read off the table | (c) is now the 2H lock signal of a chosen 500 MHz spectrometer (ratio of gammas, 76.8 MHz) and why the 1H spectrum does not show it; (b) kept (orchestrator named (c)) |
| pedagogy P6 | accept | P24.6(a)-(b) recomputed printed values | mu_N and mu_B given as printed values; (a) the moment ratio 658, (b) its split into magnetons (1836) and g-factors (0.3585) |
| pedagogy P7 | accept | text printed C24.1(c)'s answer | the text keeps 0.0554 K at 9.40 T (S1); C24.1(c) asks for a chosen 1000 MHz spectrometer (0.139 K, 139 mK) |
| pedagogy P8 | accept | text states the sense of rotation | C24.2(c): "Show that ... turns clockwise" |
| pedagogy P9 | accept | no item on the 1/T dependence (why not cool?) | P24.4 (precession period, a reciprocal of a printed number) replaced by prc-ch24-nuc-cooling: 44.7 K for the 1.41 T magnet to match 9.40 T at 298 K, and why a solution cannot be cooled so far |
| pedagogy P10 | accept | x and the opening's 1 in 15,500 never linked | "It is the same 1 part in 15,500 by which the opening compared the gap with RT, because R = N_A k_B ..." (asserted in the script) |
| pedagogy P11 | accept | three pictures unreconciled | misconception: "In the classical picture, which describes the average moment of spins in superpositions of alpha and beta, each moment precesses ..."; "whose square never vanishes" -> "that is never zero" |
| pedagogy P12 | accept | NMR used before defined | "the two nuclei that organic chemists observe most", "fluorine spectra"; table caption cites Eq. 24.3 |
| pedagogy P13 | accept, fixed differently | printed 42.58 x 9.40 gives 400.25 | 400.3 would disagree with Table 24.1 (400.2, from 26.75) and Figure 24.1; instead gamma_p and gamma_p/2 pi are printed to five figures (2.6752e8, 42.577 MHz/T, "both to five figures because the frequencies we compute from them need four"), so 42.577 x 9.40 = 400.2 from printed inputs and agrees with the table (asserted). Knock-on: Example 60.03 MHz (was 60.04, now equal to the unrounded value) |
| pedagogy P14 | accept | rad s-1 T-1 to MHz T-1 hidden | Method shows 6.728e7/2 pi = 1.071e7 s-1 T-1 = 10.71 MHz T-1, "dividing by 2 pi counts cycles instead of radians, and 10^6 s-1 is one megahertz" |
| style S1 | accept | "these few protons" contradicts the example and repeats the lead | entry: "This small excess carries the whole signal ..."; lead: "Because the excess in the lower level grows with the field, chemists keep buying stronger magnets." |
| style S2 | accept | stacked appositives | "the nuclear spin; it is the angular momentum behind ..." |
| style S3 | accept | NMR before defined | see pedagogy P12 |
| style S4 | accept | first sentences contradicted | "The scale of a nuclear moment follows from the ring of charge" |
| style S5 | accept | word inside a formula | "A positive charge e circling ... carries the moment (e/2m)L" |
| style S6 | accept | inverted whose-clause | "and neither does the electron, whose spin moment is about twice the ring's value (Section 17.3)" |
| style S7 | accept | sign stated three or four times | dropped "For a positive nucleus the moment therefore points along ..." and "A positive gamma means ..."; 15N sentence ends at "against its spin"; g_e = -2.0023 moved into the one sign paragraph; EPR sentence "... and leaves the sign to this picture" |
| style S8 | accept | serial comma, which columns are computed | caption: "g_N, magnetogyric ratio gamma (both computed from the measured moment of each nucleus), and ..." |
| style S9 | accept | table note named CODATA | "are the measured values themselves" |
| style S10 | accept | caption self-contained | see pedagogy P2 |
| style S11 | accept | theta undefined, then "now" | theta defined at first use ("for an angle theta between moment and field"); "now" gone |
| style S12 | accept | 44-word sentence | "The tip of L traces a circle of radius L sin theta about the field, and in a short time dt it moves along this circle by ..." |
| style S13 | accept | "stands across it" | "perpendicular to it/to B0" (torque sentence, radio-wave field, misconception) |
| style S14 | accept | Math note restated the size; awkward clause | size dropped; "so a torque points along the axis about which it turns a body" |
| style S15 | accept | "motion ... the motion of" | "like that of a spinning top" |
| style S16 | accept | paper titles with a received date read as a citation | titles and the received date dropped: "reported resonance absorption by the nuclei of a solid in January 1946, and Bloch, Hansen, and Packard followed in February 1946 with what they called nuclear induction" (new key s241-lb-jan; registry: published January 1, 1946) |
| style S17 | accept | "answered" anthropomorphic | box title "Resonance in ordinary matter" |
| style S18 | accept | "measured NMR on samples" | "recorded NMR spectra of such samples" |
| style S19 | accept | N defined after a display without N | definition moved to its first use ("half the total N = N_alpha + N_beta of nuclei of one kind") |
| style S20 | accept | "waits" | "sits" |
| style S21 | accept | "whose square never vanishes" | see pedagogy P11 |
| style S22 | accept | qualification wedged in commas | paired em dashes in the C24.1 solution |
| style S23 | accept | sentences opening with a cross-reference | "The nuclei that chemists observe most often are listed ... in Table 24.1"; "By Eq. 24.3, each frequency follows ..."; the P24.2(c) solution no longer opens with "Table" |
| build B1 | accept | spin column read as row headers in HTML | math cells alone did not help, and moving the column made LaTeXML mark three columns; a scratch LaTeXML test showed that an S column with braced math cells ({$1/2$}) leaves Nucleus as the only row-header column. Final: Spin is S[table-format=1.1] with {$\val{...}$}; HTML has 8 row headers (header Nucleus plus the 7 nuclei) |
| build B2 | accept | \textit upright in HTML headings | "Spin, $I$" and "$g$-factor, $g_N$" in math |
| build B3 | accept | print numbers not decimal-aligned | siunitx S columns (3.4, -1.4, -2.3, 3.2), headers braced; veraPDF still passes |
| build B4 | accept | 1.41 T double arrow collapsed into a diamond | 1.41 T gap marked by a bar with end caps, the leader ends on the lower cap; caption and long description say so |
| build B5 | accept | "-0.0000" in the CSV | round(v, 4) + 0.0 before formatting |
| build B6 | accept | numbers broke after the times sign | every \val mantissa-times-power group (and \val x 10^n with a literal power) braced in the three files (45 places) |

## Builds and checks (final)

- `compute/ch24/ch24_01.py` and `build_figures.ps1`: all asserts pass; Figure 24.1 rendered and inspected
  (the 1.41 T bar with end caps reads clearly across the dashed 13C lines).
- `build_print.ps1`: `PASS ... book_print.pdf ua2`; 0 overfull boxes; `column_gaps.py --pages 12-17`: 0 columns
  with a gap over 10%. Table 24.1 is decimal-aligned; the section prints on 3.3 pages as before.
- `build_html.ps1`, headless axe (`audit_s241.js`, FILTER for Ch24.S1, Ch24, the back matter and the index):
  `{"pages":19,"runs":76,"viol":[],"overflow":[]}`; axe.min.js removed afterward.
- `si_comma_check.py`: 0 hits. `prose_stats`: 2951 words, median sentence 21, 1.7 short sentences per 1,000
  words, 0 short openers, 0.3 colons per 1,000 words.

Counts: science 7 accepted; numbers 6 accepted; pedagogy 14 accepted (P13 by a different fix); style 23
accepted; build 6 accepted. None rejected, none deferred.

## Not changed

- Two magnets (9.40 T text, 1.41 T Example) kept, as the orchestrator decided.
- Forward pointers: one (Table 24.1's caption to Section 24.2), as before.
- The writer note still says 4.84 and 60.04 (N2, P13): it is the writer's record, outside the files an
  editor edits; the values in the section are as above.
- Unused keys from the old P24.4 and P24.6 (s241-omegaL, s241-e, s241-hbar, s241-mp) are still written; harmless.
