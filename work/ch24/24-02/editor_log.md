# Editor log, Section 24.2 Chemical shifts and spin–spin coupling

Editor agent (claude-opus-5-5), 2026-11-15. Brief `work/prompts/part4_checks/24.2_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Sandbox `sandboxes/s242`. Files changed:
`src/ch24_02.tex`, `src/ch24_02_practice.tex`, `src/ch24_02_solutions.tex`, `compute/ch24/ch24_02.py`
(and its outputs). No registry entry changed.

**Root decisions.**
- *One-figure inputs* (J = 7 Hz; DMF's 0.08 ppm): products are carried inside a chain and said so;
  every stated result gets one figure (J in ppm 0.02 and 0.009; k_c about 70 s⁻¹; 1/k_c about 0.01 s;
  P24.5 about 5 × 10¹ and 1 × 10² s⁻¹; P24.1(b) 0.1 and 0.01 ppm). The Δν/J ratios keep two figures
  with "about", as the numbers checker advised. Figure 2's model separation stays the chosen 32 Hz;
  its k_c label reads "k ≈ 70 s⁻¹, coalescence", like the text.
- *Four-figure hertz from three-figure shifts*: rounded to three figures and printed in kHz (1.49 and
  2.98 kHz; 1.23, 2.47, 1.24 kHz; 1.48 kHz), so no trailing zero reads as significant.
- *C24.2 replaced* (G5): the Arrhenius exercise that repeated prc-ch11-cls-ea is now
  `chl-ch24-shi-field`: from m-DEET's measured k at 25 °C, the separation that would coalesce at
  25 °C (3.4 × 10² Hz, 0.85 ppm at 400 MHz), then the coalescence temperature at 800 MHz from the
  split Eyring form (entropy cancels) by bisection (13.2): 306 K, 8 K higher. Only measured
  parameters enter; the separation is derived, not invented.

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Shielding is tens of ppm (water 25.7); only differences are a few ppm | Key idea reworded (29 words); lead "by some tens of parts per million" |
| S2 | accept | A T-jump takes the mixture out of equilibrium first (10.3) | Sentence rewritten: T-jump must first push a mixture out of equilibrium, here none |
| S3 | accept | Second-order lines still follow from δ and J; only the simple rules fail | "no longer follow from δ and J by the simple rules" |
| S4 | accept | Magnetic inequivalence never becomes first order | "a spectrum that is second order only because its shifts lie close together"; added "no magnet removes a magnetic inequivalence such as that of 1,1-difluoroethene" |
| S5 | accept | CH2 protons of ethanol are equivalent by the mirror plane, not rotation | Text and P24.3(b) solution |
| S6 | accept | Traces are scaled to equal height | "and lower" removed from the Figure 2 long description |
| S7 | accept | Qualify "Equivalent nuclei" | "such as the three protons of a methyl group" |
| S8 | accept | 11.1 teaches no Eyring plot | "Fitted to the Eyring equation split into its enthalpy and entropy factors, Eq. 11.6" (with G4) |
| S9 | accept | The exchanged proton appears in the HOD line | One clause in the P24.7 solution |
| S10 | accept | RT is added to the activation energy, not the slope | Moot: the C24.2 solution was replaced (G5) |
| G1 | accept | Subtraction step skipped | Added the line ((1−σ)−(1−σ_ref))/(1−σ_ref) and "the 1s cancel" |
| G2 | accept | Factorials not shown | 3!/(1! 2!) = (3×2×1)/[1×(2×1)] = 6/2 = 3, all through \val |
| G3 | accept | k is binomial index and rate constant | Binomial index renamed r in the Math note |
| G4 | accept | Eyring plot not taught in 11.1 | See S8; cites Eq. 11.6 |
| G5 | accept | C24.2 repeated prc-ch11-cls-ea and was circular | Replaced by chl-ch24-shi-field (above) |
| G6 | accept | Items asked for what the text prints | P24.5(b) dropped (the new C24.2 quantifies it); P24.6 keeps the assignment and asks only why no line is split; P24.3(d) now asks whether toluene's ortho protons are magnetically equivalent |
| G7 | accept | α and β equally likely needs saying | One clause citing 24.1's population difference |
| G8 | accept in part | Box over length | Closing ratio clause cut (box shorter); the NMR closing reading is not added, because no Δν is stored for DEET and the new C24.2 carries that link |
| G9 | accept | ΔG/RT step not shown | Added the exp(−56.55/2.478) line in the align |
| G10 | accept | Hz to ppm conversion not stated | "Divided by the spectrometer frequency in megahertz, ..." |
| G11 | accept | Link k against J to k against Δν | "where J ... now plays the part of Δν" |
| ST1 | accept | therefore/thus outnumber accordingly/hence | Lines 132, 154 → accordingly; 160 → hence (now 3 accordingly, 2 hence, 3 therefore, 1 thus) |
| ST2 | accept | "It is small." choppy and ambiguous | "This magnetic shielding is small: the protons ..."; the name remark moved after the value |
| ST3 | accept | Double because | Split into two sentences |
| ST4 | accept | "it matters exactly when" | "so we need a precise test of when two protons are equivalent" |
| ST5 | accept | Repeats the stronger-magnet sentence | "Because the shifts in hertz grow with the field and J does not, ..." (with S4) |
| ST6 | accept | Ester singlet explained twice | Paragraph reduced to the five-bond sentence |
| ST7 | accept | "at a 400 MHz spectrometer" | "on a ..." in the Quick example, Figure 1 caption and long description, DMF paragraph, P24.4 |
| ST8 | accept | Dangling participle | Moot: P24.5(b) removed (G6) |
| ST9 | accept | "For us" | "In this section" |
| ST10 | accept, reworded | Signpost sentence; the suggested fix opened a sentence with a cross-reference | "The measured shifts of named molecules in Table 24.1, all in the same solvent, show the effect." |
| ST11 | accept | Missing noun | "move its two remaining protons" |
| ST12 | accept, reworded | Odd construction | "Accordingly, the protons of benzene feel a larger local field than they would without the ring current" |
| ST13 | accept | Clumsy; k meant k_c | "Δν and k_c double ... depends only on how k compares with Δν in hertz" |
| ST14 | accept | Spectrum "judges" | "sets the time scale that decides whether the spectrum shows two sites or their average" |
| ST15 | accept | "a few hertz" for a printed number | 5 Hz through \val; later "this coupling" |
| ST16 | accept | A bond does not turn | Box title "How fast an insect repellent turns about its amide bond" |
| ST17 | accept | Insertion before the verb | Example moved after the main clause |
| ST18 | accept | Run-on instruction | Split; "Which signal lies further downfield?" |
| N1 | accept | 0.08 ppm has one figure | False sentence removed; P24.5 solution now states one figure and rounds; script comment fixed |
| N2 | accept | Two-figure results from one-figure inputs | Root decision above |
| N3 | accept | Hz on one side, ppm on the other | Dimensionless numbers: 7/60 ≈ 0.1, so J is 0.1 ppm |
| N4 | accept | Typed 400 and areas in the long description | {NU0}, {NH[...]} in the f-string |
| N5 | accept | Four-figure Hz from three-figure shifts | Root decision above (kHz, three figures) |
| N6 | defer | The CODATA condition of the shielded proton (H2O sphere, 25 °C) needs its place in the registry source; no text change | For the registry agent |
| B1 | accept | Long description 167 words and "lower" | Rewritten, assert ≤ 150 words in the script |
| B2 | accept | Tight crop scaled Figure 1 by 1.33 | Axes fill the column (subplots_adjust); inset text raised to 8 pt; now 3.06 in, text prints at 8.9 pt |
| B3 | accept | Figure 2 labels 7.1 pt | Labels 8 pt, room on the right so the figure stays one column wide (8.8 pt printed) |
| B4 | accept | Long description named a vertical axis that is not drawn | "no vertical axis is drawn" |

## Counts

Science 10 accepted, 0 rejected, 0 deferred. Pedagogy 11 accepted (G8 in part), 0, 0. Style 18
accepted, 0, 0. Numbers 5 accepted, 0 rejected, 1 deferred (N6). Build 4 accepted, 0, 0.

## Checks after editing

Compute script rerun (all asserts pass, new asserts on the C24.2 bisection against the full-precision
Eyring root and on both long descriptions ≤ 150 words); si_comma_check 0 hits; every \val key used is
defined. prose_stats: 3182 words (target 3200), median 22, 5 short sentences (1.6 per 1k), 0 short
openers, 3 colons (0.9 per 1k), 0 short pairs. Print build: veraPDF PASS (ua2), no undefined
references; column_gaps pages 12–19: 0 columns over 10 percent; figure text 8.8–8.9 pt in the PDF.
HTML build and headless axe (`tools/axe/audit_all.js`, every page of the short book): the first
audit found two pages wider than 320 px, both from my own displays (the added ΔG/RT line in the In
practice box, 331 px; the ratio display in the new C24.2 solution, 350 px). The ΔG/RT step moved into
the sentence before the display, and the ratio display was split into two short lines. Final audit:
39 pages, 156 runs, 0 violations, 0 pages wider than 320 px; axe.min.js removed afterward. Final print
build after that change: veraPDF PASS (ua2), column_gaps 0; prose_stats 3186 words.
