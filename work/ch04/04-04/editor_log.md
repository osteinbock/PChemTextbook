# Editor log: Section 4.4 Entropy at absolute zero and above

Editor, 2026-11-12. Sandbox `sandboxes/s44`. Files edited: `src/ch04_04.tex`,
`src/ch04_04_exercises.tex`, `src/ch04_04_solutions.tex`, `compute/ch04/ch04_04.py` (and its
outputs `compute/out/ch04_04.tex`, `figures/ch04_04_heptane.{pdf,svg,csv}`). No registry entry
changed. Flags read: science (11), numbers (8), style (29), pedagogy (18), build (4).

## Points raised by two or more checkers, resolved at the root

- **Table caption contradicted its rows** (science S1, pedagogy P2): the first sentence now
  compares molecules of similar size ("Gases have far more entropy than liquids and solids made
  of molecules of similar size (water vapor against liquid water), ...").
- **Trapezoid-error explanation** (science S2, pedagogy P1): the text now places the undershoot
  below about 70 K, where the curve bulges upward, and says the two sums hardly differ above
  that. The script checks it: pairing the 5 K points, the coarse sum loses 0.222 below 70 K and
  gains 0.039 above (assert that the high part is under a quarter of the low part).
- **R ln 2 is the model value, not CO's measured value** (science S3; registry N6): the text
  now says the count predicts R ln 2 for fully random orientations, that Clayton and Giauque
  found a residual entropy of about this size, and that the measured value is somewhat smaller
  because the orientations are not quite random when they freeze. No number for the measured
  value (none in the registry; deferred, see below). E6(a) now says "assuming fully random
  orientations".
- **Heptane integral end point** (numbers N3, N5): the liquid integral now runs over the
  measured rows to the 298.16 K row (25 °C on the 1948 scale, which the registry says to use as
  298.15 K); the interpolated point is gone from the script, figure and CSV. The four parts and
  the total are printed with two decimals (3.93 + 144.70 + 76.81 + 102.01 = 327.45), so they
  add up and the difference from 327.98 (0.53, 0.2%) and the Debye shortfall (4.41 − 3.93 =
  0.48) follow from the printed numbers.
- **Printed results that did not follow from printed inputs** (science S11, numbers N1, N2,
  N5, N6, N7): the script now computes each such result from the rounded values the text
  prints (helper `rp()`): water vapor − liquid 118.8 (was 118.9), Ar − He 28.6 (was 28.7), P1
  gap 8.0 (was 7.9), E4 −242.86 (was −242.87), E3 149.18 + 76.81 = 225.99, the Worked example's
  trapezoid chain, the shares, E2's sum, P1's chain, and P2 with Δ_rH° printed as 178.97
  (was 179.0). Where 118.9 (difference of the two water reaction entropies) and 118.8 (table)
  would have met, the reaction paragraph no longer repeats the number.

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | Caption's first sentence false for heptane and octane | Caption reworded (see above) |
| science S2 | accept | Undershoot comes from 20–70 K only (rechecked) | Sentence rewritten, script assert added |
| science S3 | accept | R ln 2 is the count for random orientations; measured CO value is smaller | Text and E6(a) reworded; measured number deferred |
| science S4 | accept | NO2 does not dimerize appreciably at atmospheric levels | E5 set "in a sealed flask", "partly pairs up" |
| science S5 | accept | 118.9 is the standard entropy of vaporization, not Δ_vapH/T | "standard entropy of vaporization ... (to vapor at 1 bar)" |
| science S6 | accept | The area grows slowly at first; the curve rises steeply | Sentence merged: "In panel (a) the curve rises steeply from zero, ..." |
| science S7 | accept | 2.9 needs graphite's 5.7 as well | Graphite's entropy named in the sentence; script asserts the printed sum |
| science S8 | accept | The change form follows from the zero form, not the reverse | "A weaker statement of the law, which follows from it" |
| science S9 | accept | Hydrogens freeze in on cooling, not at freezing | "when the rearrangements stopped" |
| science S10 | accept | 5 K grid is the table of smoothed values | "measured with great care and is tabulated every 5 K"; caption and Example likewise |
| science S11 | accept | Differences computed from unrounded values | Computed from printed values (root fix) |
| numbers N1 | accept | Solution sum did not follow from the printed inputs | e4 from two-decimal values: −242.86 |
| numbers N2 | accept | 149.18 + 76.8 ≠ 225.99 | Fusion entropy printed as 76.81 throughout |
| numbers N3 | accept | Integral stopped 0.01 K short of the comparison value's row | Integrate to the 298.16 K row; two-decimal parts and total |
| numbers N4 | accept | Same as science S5 | Same change |
| numbers N5 | accept | 327.98 − 327.4 ≠ 0.5 | Total 327.45, difference 0.53 |
| numbers N6 | accept | Same as science S11 | Same change |
| numbers N7 | accept | 179.0 kJ gives 600.4, not 600.3 | Δ_rH° printed as 178.97; later steps from printed values |
| numbers N8 | accept | Local sig() never rounded 10^n or more | `from registry import sig`; local copy deleted. Checked: no printed value changed (0.2, 1, 4.8, 3, 2.9, 10 and the new 0.2 for P3; the one new call, rx-cco2-ratio, gives 74 as before) |
| style S1 | accept | Median 23 against about 18 | Long sentences split (S2–S7); median now 22 |
| style S2 | accept | 49 words | Split into two sentences |
| style S3 | accept | 44 words and an announcement | Announcement clause dropped |
| style S4 | accept | 46 words | Split at the semicolon (with pedagogy P5) |
| style S5 | accept | 52 words | Split into two sentences |
| style S6 | accept | Over about 40 words | Calorimeter and water-vapor sentences split; the other two left, as suggested |
| style S7 | accept | Where-clauses about 50 words | Both split |
| style S8 | accept | Third statement of the enthalpy convention | Sentence deleted |
| style S9 | accept | Math note restated the display | Second sentence replaced by the two steps of pedagogy P9 |
| style S10 | accept | Procedure told twice | Paragraph cut to "so we must do the integrals ... numerically" (with pedagogy P3) |
| style S11 | accept | Repeated citation | Citation removed from the Math note |
| style S12 | accept | Sentences opened with a cross-reference (formatting.md §6) | All seven reworded ("By Eq. ...", "The sum in Eq. ...", "This relation ...", "In Section 4.1 we ...", "We apply ... in Figure ...", "A selection is listed in Table ..."; solution E5 "By Eq. ...") |
| style S13 | accept | "We" nearly absent from the running text | "we" added at four places (Section 4.1 link, numerical integral, n-heptane figure, residual-entropy count) |
| style S14 | accept | "very" | "a number of arrangements ... that grows with every molecule added" |
| style S15 | accept | "plainly" | Deleted |
| style S16 | accept | Short stand-alone sentence early in the lead | "In contrast, a mole of ..." |
| style S17 | accept | Short second sentence; "classic" twice | Merged: "some substances, carbon monoxide among them, ..." |
| style S18 | accept | "Notice that" not guarding a misreading | Deleted |
| style S19 | accept | "accordingly" five times | Two removed (one dropped, one "therefore") |
| style S20 | accept | Serial comma | Added |
| style S21 | accept | Key idea 33 words, repetitive | Reworded to 31 words |
| style S22 | accept | Agreement stated twice | "Pauling's count can be checked against calorimetric measurements on real ice." |
| style S23 | accept | Two ideas in one paragraph | New paragraph at "Tabulated entropies of water ..." |
| style S24 | accept | Ice number before ice is introduced (also pedagogy P12) | Number removed from the box |
| style S25 | accept | W redefined | Definition dropped (with S13) |
| style S26 | accept | Italic term | Plain "trapezoid rule" (no `\term`: Section 4.2 may also use the rule) |
| style S27 | accept | Alt text 161 characters and awkward (also build B3) | New alt text, 150 characters; script asserts ≤ 150 |
| style S28 | accept | "combines to" | "partly pairs up to form" (with science S4) |
| style S29 | accept | A ratio is not "of the standard molar entropy" | "The residual entropy is ... = 2.9% of the standard molar entropy" |
| pedagogy P1 | accept | Same as science S2 | Same change |
| pedagogy P2 | accept | Same as science S1 | Same change |
| pedagogy P3 | accept | Math note lacked the area idea and undefined y_k; procedure told twice | Note opens with "An integral ... is the area under the curve", defines x_k, y_k for this case; text duplicate cut |
| pedagogy P4 | accept | Same as science S6 | Same change |
| pedagogy P5 | accept | Unbounded integrand does not imply infinite area | Reason now C_p ln(T/T_i) from Section 4.2, unbounded as T_i → 0 |
| pedagogy P6 | accept | The full third-law sum was never practiced; packet lists it first | New problem exr-ch04-thl-coarse (coarse n-heptane table: Debye term, five crystal trapezoids, fusion, two liquid trapezoids; 327.48 against 327.98) with full solution; every number from the script, the errors of the coarse crystal and liquid sums (−1.56, +1.59) explained |
| pedagogy P7 | accept | Inequality step and kJ-to-J step skipped | P2 solution: inequality rearranged in words, enthalpy in J (178970); text: ammonia ΔS_sur shown as 91880 J/298.15 K |
| pedagogy P8 | accept | Section 3.3's term is "reaction heat capacity" | "standard" dropped |
| pedagogy P9 | accept | Two elementary steps unnamed | Added to the Math note (constant factor; dividing powers) |
| pedagogy P10 | accept | Division step not shown | Example gives the three C_p,m values and one division (18.30/25 = 0.7320) |
| pedagogy P11 | accept | Your turn answered in print a few lines later | Paragraph no longer states the fusion share ("melting supplies nearly all of the rest") |
| pedagogy P12 | accept | Same as style S24 | Same change |
| pedagogy P13 | accept | 4 × 3/2 unexplained | Reason added in the Derivation |
| pedagogy P14 | accept | ln a^N = N ln a not named at first use | "using ln a^N = N ln a (Section 4.1)" after the CO display |
| pedagogy P15 | accept | Integral additivity unstated | "because integrals over the same limits add" |
| pedagogy P16 | accept | Rule stated flatly, then refuted by glucose | "usually has a small one" |
| pedagogy P17 | reject | Suggestion; E6 and E7 practice the counting, the arithmetic and the explanation in the student's own words; new substances would be new content beyond a minimal fix, and P6's new problem already adds practice | None |
| pedagogy P18 | accept | Same as style S12 | Same change |
| build B1 | accept | 327.4 label crossed the top spine | y range of panel (b) raised to 380; label 6 units above the end point; rendered and checked |
| build B2 | accept | Inline chain overflowed its column at 320 px | Split at the relation and minus signs |
| build B3 | accept | Same as style S27 | Same change |
| build B4 | accept | number~$unit$ breaks at 320 px | All listed places (text and solutions) now `\SI{...}{...}`; also the C_p/T maximum |

**Editor's own fix (no flag):** the text said the surroundings' gain "outweighs the −198.1 J K⁻¹ mol⁻¹
lost by the reacting gases" (a signed value with "lost"); it now prints the magnitude, 198.1
(new key `s44-qe-nh3-mag`).

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 11 | 0 | 0 |
| numbers | 8 | 0 | 0 |
| style | 29 | 0 | 0 |
| pedagogy | 17 | 1 | 0 |
| build | 4 | 0 | 0 |

## Questions for the editor-in-chief (deferred, not guessed)

1. **Measured residual entropy of CO.** No open source in the registry gives it (registry flag
   N6 names USBM Bulletins 592 and 477 as possible public-domain routes; the 1932 JACS paper is
   paywalled). The text now says only that the measured value is "somewhat smaller" than R ln 2.
   Should someone with library access add the number (with the 1 atm/1 bar correction of N6), so
   the text and E6 can print it?
2. **Ice residual entropy, 0.82 ± 0.05 cal K⁻¹ mol⁻¹**, is a secondary quotation (Berg et al.
   2007) of Giauque and Stout (1936); confirm in the JACS paper if possible (writer's note).
3. **Notation:** the section uses T_low (lowest measured temperature) and T_i (initial
   temperature, already in notation.md) in the C_p ln(T/T_i) clause; T_low is a descriptive
   subscript not listed in notation.md. Accept as is, or list it?

## Checks after editing

- `python -I compute/ch04/ch04_04.py`: runs, all asserts hold (heptane 3.93 + 144.70 + 76.81 +
  102.01 = 327.45 against 327.98; P3 327.48; coarse-sum split −0.222 below 70 K, +0.039 above).
- `build_figures.ps1`: all figures built; `ch04_04_heptane.pdf` rendered at 300 dpi and
  inspected (end-point label 327.45 clear of the top spine, fusion label +76.81 clear).
- `build_print.ps1`: no Overfull boxes, no undefined references; veraPDF
  `PASS ...\sandboxes\s44\book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch4.S4 h1 1, box titles 4,
  leftovers 0.
- axe (audit_all.js, FILTER for Ch4.S4, Ch4, Ch4.Sx*, Chx*, idx; 10 pages, 40 runs): first run
  0 violations but Chx1.Sx3 overflowed by 2 px at 320 px (the new inline
  178970 J mol⁻¹/160.2 J K⁻¹ mol⁻¹ quotient in P2's solution); reworded into prose, rebuilt
  (veraPDF PASS again), second run `{pages: 10, runs: 40, viol: [], overflow: []}`.
  axe.min.js removed; my tab closed.
- prose_stats (section file): 4,032 words (target 4,800, range 3,840–5,760), median sentence
  22 (was 23), 4 short sentences, 0 short paragraph openers, 3 colons (0.7 per 1,000 words).
