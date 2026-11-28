# Editor log, Section 22.4 Vibration–rotation bands and Raman spectra

Editor agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s224`. Brief `work/prompts/part4_checks/22.4_editor.md`
with `editor_common_v4.md` and `writer_part4_2026-11-15.md`. Files edited: `src/ch22_04.tex`, `src/ch22_04_practice.tex`,
`src/ch22_04_solutions.tex`, `compute/ch22/ch22_04.py`, and the writer's registry entry
`materials.beehive_panel_pk2.raman_identification_retko` in `registry/data.json` (author diacritics only).

## Root fixes (one change answered several flags)

- **Worked example, J = 2 sentence** (S5, N5, ST10, P2): only the J = 2 value of B̃0 is printed now (10.43, "slightly
  lower"), and "one unit low" names its reference: B̃1 prints as 10.13 against the 10.14 cm⁻¹ that the measured
  constants give for v = 1 (`s224-b1-reg`).
- **Figure 22.2 sign convention** (S6, ST27, P3): the axis is now the Raman shift Δν̃ as the text defines it (Stokes
  positive, on the right; anti-Stokes negative, on the left); caption, long description, CSV header and the text's
  "at Raman shifts of 11.94 and 91.52 cm⁻¹" agree.
- **2 : 1 alternation** (S1): the text, caption, Challenge C22.3(b) and the long description attribute 2 : 1 to the
  weights of the levels; the figure is described as "near the strongest lines each even-J line is about 2.0 times as
  tall as its odd-J neighbors" (`s224-n2-alt`, J = 6/7); the script asserts that the J = 0/1 ratio is below 1.5.
- **Laser precision** (N4, with ST15, ST23, N7, B1): 532 and 785 nm carry three figures, so the laser wavenumbers print
  to the nearest 10 cm⁻¹ (18,800 and 12,740) and the scattered lines to the nearest 10 cm⁻¹ and three-figure
  wavelengths (607, 473, 961, 580, 894, 820 nm); P22.3's solution says where the rounding happens. The misconception
  and In practice boxes keep only the wavelengths and the shift, and the misconception's shift is O2's fundamental,
  1556.4 cm⁻¹.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | 2 : 1 is the ratio of spin weights; J = 0/1 lines differ by 1.13 only | Text, caption, C22.3(b), long description reworded; neighbor ratio printed from the script |
| S2 | accept | Source shows Prussian blue at R4, R5 as well | "most of the blue areas", "ultramarine, one of the two blue pigments on the panel" |
| S3 | accept | Far anti-Stokes lines fall to about half | "weaker ... the more so the farther from the laser line", edge value 0.55 (`s224-n2-bf-edge`), "of comparable strength"; long description likewise |
| S4 | accept | Distortion cancels in the ratio; the gap is rounding | P22.1 solution rewritten with the ratio of combination differences (with P7) |
| S5 | accept | J = 2 value of B̃1 printed equal to J = 1 | Root fix above |
| S6 | accept | Stokes lines at negative values on the old axis | Root fix above (axis is Δν̃) |
| N1 | accept | x must follow from the printed reduced masses | x = 1.5149 × 10⁻³ from the printed μ (five figures), 1 − x/2 = 0.999243 (Decimal, half up), shift 2.18 cm⁻¹ |
| N2 | accept | 127.46 pm is 15.3's print, not 16.3's | r_e cited to Section 15.3 in the example, C22.1 and its solution |
| N3 | accept | B̃e more precise than its inputs | `s224-c1-be` = sig(…, 4) = 10.60 cm⁻¹; r_e still 127.4 pm |
| N4 | accept | Three-figure lasers | Root fix above |
| N5 | accept | Same as S5 | Root fix above |
| N6 | accept | Far P spacing ended beyond the named line | `s224-sp-pfar` = P(9) − P(10) = 25.76 cm⁻¹ |
| N7 | accept | 1556 vs 1556.4 | Misconception cites `s224-o2-fund`; `s224-mc-o2-shift` removed |
| N8 | accept | H2 counts were typed | Computed from `nuclides.H-1.spin_parity_nubase2020` with the (2I+1) formulas; spin string from the registry |
| N9 | accept | Axis ranges duplicated | `RANGE_A`, `RANGE_B` used for set_xlim and the long description |
| N10 | accept | Author diacritics missing | Kavčič, Rogelj Škafar, Strlič, Kralj Cigić in the writer's sandbox entry (merge still pending) |
| ST1 | accept | "we" 0.7 per 1k | "We multiply out", "We now let α change", "we take the Stokes lines", "We now exchange the two nuclei" |
| ST2 | accept | Announcement and "combs are rotation" | "Both features carry information" cut; "The combs come from rotation riding on …" |
| ST3 | accept | "near" + six figures | "at 2885.98 cm⁻¹" |
| ST4 | accept | Five citations in 300 words | Third 22.3 citation dropped |
| ST5 | accept | Comma chain | Rewritten as suggested |
| ST6 | accept | Stiff construction | "as the In practice box of Section 16.3 explained for CO" |
| ST7 | accept | Idiom | "reduces the spacing" |
| ST8 | accept | "so that" hung on one sentence; Math note repeated it | Sentences joined; Math note opens "Since R(J − 1) and P(J + 1) end on …" |
| ST9 | accept | Two unrelated clauses | Split as suggested |
| ST10 | accept | Same as S5 | Root fix above |
| ST11 | accept | "its own frequency" ambiguous; stacked "as" | "radiates at the frequency with which it oscillates"; "We now let α change …, so that" |
| ST12 | accept | Insertion between subject and verb | Definition first, symbol after it |
| ST13 | accept | Idiom, "by about 2.7 times" | "by a factor of about 2.7, which does little to offset the population ratio" |
| ST14 | accept | "shift follows the laser" says the opposite | "its line moves with the laser while the shift stays the same" |
| ST15 | accept | Six numbers in one sentence | Two wavelengths, the laser and the shift; five-digit wavenumbers removed |
| ST16 | accept | "the bond" for every linear molecule; field "feels" | "along the molecular axis"; "leaves the polarizability unchanged" |
| ST17 | accept | "turned through half a turn" | "rotated by half a turn" |
| ST18 | accept | Dangling modifier; B̃0 vs B̃ | "Reading the spectrum backward, we take …"; B̃0 throughout the paragraph |
| ST19 | accept | Idiom | "That is still far larger than …" |
| ST20 | reject | The mechanism is an interpretation; the hedge is calibrated (voice §1 item 10) | none (sentence reordered for ST28 only) |
| ST21 | accept | Agreement | Sentence rewritten for P13 ("Neither the populations nor the other factors … produce", plural nearer subject) |
| ST22 | accept | Two facts joined by "and" | Electronic wavefunction in its own sentence, with its reason |
| ST23 | accept | Five numbers in one sentence | Laser, Stokes wavelength and Raman shift only |
| ST24 | accept | Said three times | One closing clause (with S2) |
| ST25 | reject | "One study" names a specific examination, not a vague claim; no citation can be printed | none |
| ST26 | accept | Digits for small counts in prose; "three" typed | C22.3 solution uses the -w keys; new keys `s224-ns-pairs-w`, `s224-c3-h-*-w` |
| ST27 | accept | Axis is the negative of the Raman shift | Root fix above |
| ST28 | accept | Seven sentences, two ideas | First two sentences merged ("The polarizability of every diatomic molecule, polar or not, also changes …") |
| P1 | accept | Expanded branch formulas not shown | align* display of the multiplied-out R(J) and P(J) before the J² argument |
| P2 | accept | Same as S5, plus missing reference | Root fix above |
| P3 | accept | Two sign conventions | Root fix above |
| P4 | accept | Three steps left to the reader | θ → π − θ with cos(π − θ) = −cos θ; projections +1, 0, −1 (Section 16.2); "two sign changes cancel" |
| P5 | reject | The packet keeps spin statistics brief and C22.3 is the counting exercise; P4's additions already supply the steps a reader needs | none |
| P6 | accept | P22.2(c) asked for an untaught scaling | The item now states the μ^−1/2 and 1/μ scalings and asks which part (b) treats wrongly and why its shift is too large |
| P7 | accept | Four-figure B̃ cannot show 0.15% | P22.1 compares the ratio of the R(0) − P(2) differences, 62.53/62.62 = 0.9986, with 0.9985 |
| P8 | accept | C22.1(c) asked for what the text prints | Part (c) and its solution removed |
| P9 | accept | No item used Eq. 22.1 forward | New P22.1 (`prc-ch22-ban-co`): R(0), R(1), P(1), P(2) and the gap of CO's band from ν̃0 and B̃0, B̃1 (script) |
| P10 | accept | Skipped algebra line; "ten spacings" | Middle step B̃(J + 2)(J + 3) − B̃J(J + 1) in Eq. 22.4, on two aligned lines (the bracketed form was 365 px wide at 320 px, and splitting it inside the bracket broke LaTeXML's math parsing); "ten spacings of 4B̃0, or 40B̃0" |
| P11 | accept | Step to 2B̃(J + 1) not shown | Clause "since B̃(J + 1)(J + 2) − B̃J(J + 1) = 2B̃(J + 1)" |
| P12 | accept | Product not written before the identity | First line of the align* display is the product |
| P13 | accept | "the line-strength factor" undefined in the text | "the other factors in the line strengths" |
| B1 | accept | Comma-valued key in math mode | Math closed before `\val{s224-nu-g}` in the P22.3 solution |
| B2 | accept | Right spine through the isotope labels, leader crossing R(1) | Labels inside the panel left of the R(1) pair; H35Cl leader passes above the short H37Cl stick; rendered and checked |
| B3 | accept | 4B̃ arrowheads merged | Bracket with end ticks above the J = 6 and J = 7 Stokes lines |
| B4 | accept | Dash pattern not the palette's | (0, (5, 2)) |
| B5 | defer | Book-wide isotope markup in MathML; not this section's to change alone | none (orchestrator decides one markup for the book) |
| B6 | accept | Hyphen-minus in the CSV | True minus for negative Raman shifts in the Figure 22.2 CSV |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 6 | 0 | 0 |
| Numbers | 10 | 0 | 0 |
| Style | 26 | 2 | 0 |
| Pedagogy | 12 | 1 | 0 |
| Build | 5 | 0 | 1 |

## Deferred and open

- B5 (orchestrator): one isotope markup for the whole book, so that MathML does not read H³⁵Cl as "H to the 35".
- Still open from the writer note: a measured HCl line list (HITRAN account) would let the Worked example use measured
  lines (editor-in-chief); merge `materials.beehive_panel_pk2` into the book registry (orchestrator); 22.2 and this
  section both open their misconception with "Some students" (chapter reader).

## Checks after editing

- Compute script reruns with every assert passing; both figures rendered and inspected (Figure 22.1b labels clear of
  the spine and of other sticks; Figure 22.2 on the Raman-shift axis with a legible 4B̃ bracket).
- `build_figures.ps1`, `build_print.ps1`: veraPDF PDF/UA-2 **PASS**, no overfull boxes or undefined references;
  `column_gaps.py` pages 10–20: 0 columns over 10%. `si_comma_check.py`: 0 hits.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch22.S4.html h1 1, box titles 3, leftovers 0.
- Headless axe (`audit_all.js`, all 39 pages, 156 runs): **0 violations, no overflow at 320 px** (one interim overflow
  from the new middle line of Eq. 22.4 fixed as noted under P10). `axe.min.js` removed afterward.
- prose_stats: 3094 words (target 3200), median 20, 0 short openers, 0.3 colons per 1k; "we" 6 times (1.9 per 1k).
