# Editor log: Section 24.3 Pulsed NMR, MRI and EPR

Editor agent (claude-opus-5-5), 2026-11-15. Brief `work/prompts/part4_checks/24.3_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Sandbox `sandboxes/s243`. Files edited:
`src/ch24_03.tex`, `src/ch24_03_practice.tex`, `src/ch24_03_solutions.tex`, `compute/ch24/ch24_03.py`
(and its outputs). Registry, style files, chapter file, opener and placeholders untouched.

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The argument gives only T2 <= 2T1; T2 <= T1 holds in practice | "is hence at most" -> "is in practice at most" |
| S2 | accept | The lower level has its moment along the field for both; only the spin direction differs | Rewritten: "...the one whose moment lies along the field, as for the proton. Here that is m_s = -1/2, with the spin against the field, as Section 24.1 explains through the sign of gamma." |
| S3 | accept | 22.1 prints 1/2 pi tau; a student would get half the width | Added: T2 is the decay time of the amplitude rather than the lifetime of a population, so the width is 1/pi T2 and not 1/2 pi T2; "case" -> "counterpart" |
| S4 | accept | M precesses classically already as the average of one spin; the number of nuclei makes it large and free in direction | "Like the average moment of a single spin (24.1), M moves as a classical vector (16.2). Because it sums an enormous number of nuclei, it is large enough to measure and can point in any direction, not only along the cones of a single spin." |
| S5 | accept | Only spin echoes refocus fixed field differences | "...scanners read their signals as spin echoes when they need the true T2" (with ST7, P10) |
| S6 | accept | "Only if" overstated; the two limits differ by pi | C24.1(c): "Take as a criterion that each line must be narrower than their separation"; solution: "the limit of (b), within a factor of pi" |
| (Figure 1) | keep | Brief: +y' for positive gamma is correct | none |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Gray-matter and CSF T2 were not printed | T2-weighted sentence now gives all three T2 (68, 82, 1359 ms) |
| N2 | accept | Chosen value, so choose three figures | s243-gd-c = 0.500; printed results unchanged |
| N3 | accept | 94.0 GHz has three figures | P24.6 answers 3.35 T and 143 MHz (n = 3; h nu, g mu_B keep a guard figure) |
| N4 | accept | T2 = 68 ms has two figures | P24.2 white-matter width 4.7 Hz |
| N5 | accept | Fractions from two-figure T2 | T2-weighted fractions 0.23 and 0.30 (CSF 0.929 stays, from 1359 ms); P24.5's fractions removed with the item (P5) |
| N6 | accept | gamma 2.675 and gamma/2pi 42.58 were not a consistent pair | gamma printed once with five figures, 2.6752 x 10^8, "so that gamma/2pi = 42.58 MHz T-1 is correct to four" (text and P24.1); asserted in the script; all printed results unchanged |
| N7 | defer | mu_B prints 9.27 in 17.3 and 9.274 here; 17.3 is final and outside this section | Question for the editor-in-chief below |
| N8 | accept | Shifts printed as stored; the 1.3 ppm peak is fixed in the fits | Text, figure labels and long description print 4.7, 1.3 and 3.4 ppm; caption "Computed from the tabulated shifts" (not "measured"). Table 1 still not compared (reCAPTCHA) |
| N9 | accept | Sources say "3 T" | New key s243-B0-src = 3, read from the registry key and conditions (asserted); used for the measured tissue and relaxivity data (lead, white matter, CSF, Example, Your turn, In practice, P24.2, P24.5). 3.00 T kept where it is an input to a calculation |
| N10 | accept | Cheap, removes a rounding-mode difference | fixed() now rounds half-up through Decimal; no printed value changed |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| ST1 | accept | Sentence opened with a cross-reference | "The electron g-factor printed in Section 17.3, g_e = -2.0023, carries a minus sign that records..." |
| ST2 | accept | Same | "The computed FID ... (Figure 24.2a) is a tangle..." |
| ST3 | accept | Five-word step in a chain | "...tips across the field, where it precesses and decays." |
| ST4 | accept | Nine sentences, two ideas | New paragraph at "To see how, we follow..." |
| ST5 | accept | Seven sentences, three topics | New paragraph at "Only species with unpaired electrons..." |
| ST6 | accept | 49 words | Split after "its own spin state." |
| ST7 | accept | Awkward spin-echo sentence | Rewritten in three sentences with the picture of P10 and the scope of S5 |
| ST8 | accept | Comma splice | "inverts M; M_z then recovers during the delay, and a 90 degree pulse turns whatever has regrown..." |
| ST9 | accept | "before reading ... before it is read"; misplaced hedge | "have lost nearly all their signal by then" |
| ST10 | accept | Name joined to an unrelated clause | "...appears dark. An image taken with pulses repeated this fast is called T1-weighted." (reworded from the suggestion to avoid a pair of short sentences) |
| ST11 | accept | Seven-sentence paragraphs | Splits at "If instead the magnetization recovers fully" and before "A real spectrometer"; the line-width sentences got their own paragraph |
| ST12 | accept | 42-word Math-note sentence with an insertion; two 41-word sentences | Math note rewritten (with P2); line-140 sentence split after the Euler reference; the g-value sentence split |
| ST13 | accept | Hedge the causal claim; "lead on to" | "the main reason that ..."; "lead to"; sentence split |
| ST14 | accept | "nothing else happens" vague | "the pulse is far shorter than the time M takes to return to equilibrium, so M only turns while the pulse acts" |
| ST15 | accept | "gets this" vague | "MRI finds the position with a field gradient, a small field added to the static one that grows steadily along one direction, x." (reordered from the suggestion so the appositive does not attach to the static field) |
| ST16 | accept | Insertion split "relaxivity ... times concentration" | "a rate equal to its concentration times its relaxivity, the rate it adds per unit concentration" |
| ST17 | accept | Appositive misread | "and O2, whose paramagnetism Section 19.3 explains" |
| ST18 | accept | A real misconception, the natural place for "not X but rather Y" | "The brightness does not show the density of protons but rather the signal at the chosen timing..." |
| ST19 | accept | Method restated the Math note | "On the semi-log plot of the Math note its logarithm is a straight line, and two points fix it." |
| (brief) median, "we" | accept | Median 22, "we" 1.3 per 1k | Long sentences split where the main clause allowed; six natural "we" added (reasoning, not lab narrative). Now median 19, "we" 10 (3.1 per 1k), 0 short openers, 0 short pairs, colons 1.6 per 1k, words 3177 |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Flip-angle step missing | "There M precesses about B1 alone, at the angular frequency gamma B1 that the rule omega = gamma B of Section 24.1 gives for this field." |
| P2 | accept | Math note named no rule, took the log of a magnetization, and its "gap" differed from the Example's | Math note: the gap as a fraction of its starting value, [M0 - Mz(t)]/[M0 - Mz(0)] = e^(-t/T1); ln e^x = x named; one sentence on taking the log of the ratio, citing 0.1. Example Method: "the gap as a fraction of its starting value 2M0, (1 - Mz/M0)/2" |
| P3 | accept | 658 without the division | "Dividing nu = g mu_B B/h by the proton's nu_L = gamma B/2 pi, we find that the field cancels, and with h = 2 pi hbar the ratio is g mu_B/hbar gamma = 658." |
| P4 | accept | P24.7(a) asked for printed equal 14N lines | (a) now a 15N-labeled nitroxide (I = 1/2, in 24.1's table, read from the registry in the script): two lines 1:1 |
| P5 | accept | P24.5 repeated the text's T2-weighted calculation; "rates add" unpracticed | New P24.5 (prc-ch24-pul-agent): gadoterate concentration that halves CSF's T1 (0.0899 mmol/L), white matter's T1 at that concentration (622 ms), why the long-T1 tissue changes more (18% vs 100%) |
| P6 | accept, in part | Contexts heavy on the brain | P24.3(b) now a laboratory spectrometer: pure, oxygen-free water (stored T1 4.5 s), time to 95% recovery, 13 s. P24.6 left as is (no sourced radical data to set it in combustion) |
| P7 | accept | Sign of the gap | "we find ... the gap E(+1/2) - E(-1/2) = -g_e mu_B B = abs(g_e) mu_B B, positive because g_e is negative" |
| P8 | accept | Chain not shown | "42.58 MHz T-1 x 10.0 mT m-1 = 426 kHz m-1, or 4.26 kHz per centimeter" (new key s243-grad-m) |
| P9 | accept | Condition unstated; t changes meaning | "If we repeat 90 degree pulses every 500 ms ... each pulse leaves Mz = 0, and the next finds ... regrown, with t now the interval between pulses." |
| P10 | accept | Picture of the echo missing | "turns the fan of moments over, so that the moments that had run ahead now trail behind. Still precessing faster, they catch up after an equal time" |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | defer (book-level) | Style file, not the section (brief: leave it) | none in the style; see the related finding below |
| B2 | accept | Trough touched the frame | ylim -2.9 |
| B3 | accept, adapted | Arial draws the Greek nu exactly like v also as plain Unicode (checked at 800 dpi) | Axis label "Frequency in the rotating frame/Hz" (name/unit), the checker's alternative. CH2 stays mathtext: Arial has no subscript-two glyph |
| B4 | defer (book-level) | \term has no sort key | none |

## Found while rebuilding (editor)

- **Example title alone at a column foot.** After the edits, Example 24.1's two-line title stood alone at
  the foot of a column; moving the label off the vertical list then let the box break *inside* the
  two-line title. Section fix: `\leavevmode\label{ex-ch24-pul-t1}` (the label no longer makes a legal
  break, B1's mechanism) and a one-line title, "How fast does gray matter forget a pulse?" (same question).
  The box now starts whole at the top of the next column. **Book-level, for the orchestrator:** every
  `\begin{example}{...}\label{...}` in the book has the same breakpoint, and a box title of two lines can
  split between its lines (the style protects only the break after the title).

## Questions for the editor-in-chief

1. (N7) Section 17.3 prints mu_B as 9.27 x 10^-24 J T-1; Part IV and the constants page print four figures
   (9.274). Reprint 17.3 at four figures?
2. (N8) Hamilton et al. Table 1 (water 4.7, fat CH2 1.3 ppm) is still unchecked against the page (PMC
   reCAPTCHA); someone with browser access should confirm the values and add a "printed" field.

## Headings

No heading renamed. The Example's title changed for the layout reason above (not a title-rule rename).

## Builds and checks

- Compute script rerun (140 values; every both() assertion holds); `build_figures.ps1` (Figure 24.1 PDF +
  SVG, 17 text elements); Figure 24.2 rendered and inspected (trough clear of the frame, label legible).
- `build_print.ps1`: no LaTeX warnings; veraPDF `PASS ... book_print.pdf ua2`.
- `column_gaps.py` PDF pages 12-17: 0 columns with a gap over 10 percent. Section on printed pages 6-9
  plus Figure 24.3 on page 10, as before.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch24.S3.html with 3 box titles.
- Headless axe (`tools/axe/audit_all.js`, every page of the short book): 39 pages, 156 runs, 0 violations,
  no overflow at 320 px. axe.min.js removed afterward.
- `si_comma_check.py`: 0 hits. prose_stats: 3184 words, median 19, short 3.5 per 1k, 0 short openers,
  colons 1.6 per 1k, 0 short pairs; "we" 10.
