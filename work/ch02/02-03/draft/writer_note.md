# Writer note: Section 2.3 Heat capacity and enthalpy

Dress rehearsal `rehearsal-2.1-2.3`, writer draft, November 11, 2026.

## Files

All in `design_samples/book_test_s23/` (SB):

- `src/ch02_03.tex` (section), `src/ch02_03_exercises.tex` (5 exercises, 2 problems),
  `src/ch02_03_solutions.tex` (full worked solutions)
- `compute/ch02/ch02_03.py` writes `compute/out/ch02_03.tex` (all `\val{s23-...}` keys) and
  `figures/ch02_03_cp_gases.{pdf,svg,csv}`, `figures/ch02_03_u_h.{pdf,svg,csv}`
- `registry/data.json`: three new entries (below)

Labels: `sec-ch02-heatcap`; equations `eq-ch02-cap-qv`, `-cv`, `-h`, `-qp`, `-cp`, `-cpcv`,
`-poly`, `-dh-int`, `-dh-poly`; `fig-ch02-cap-uh`, `fig-ch02-cap-gases`;
`tab-ch02-cap-coeffs`; `der-ch02-cap-cpcv`; `ex-ch02-cap-co2`; exercises `exr-ch02-cap-rigid`,
`-which`, `-poly`, `-n2`, `-slope`; problems `exr-ch02-cap-co2heat`, `-sameheat`.
(The table label uses `tab-`, as `formatting.md` §9 and Chapter 1 do; §2 of the same file says
`tbl-`. The two places in `formatting.md` disagree.)

Boxes (four): Quick example (argon in a rigid flask), Common misconception (enthalpy as "heat
content"), Derivation (C_p − C_V = nR), Worked example (heating CO2 with a temperature-dependent
C_p,m). Math notes: derivative as a slope; integrating a polynomial (power rule).

## Registry values added (`SB/registry/data.json`, `species/*/cp_shomate`)

All from the NIST Chemistry WebBook (SRD 69), Gas phase thermochemistry data, table "Gas Phase
Heat Capacity (Shomate Equation)", original data Chase, NIST-JANAF Thermochemical Tables, 4th
ed. (1998). Retrieved and parsed from the WebBook HTML on 2026-11-11 (not transcribed by hand).
Form: Cp° = A + Bt + Ct² + Dt³ + E/t², t = T/(1000 K), J K⁻¹ mol⁻¹.

| Species | Range | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- | --- |
| N2 (CAS 7727-37-9) | 100–500 K | 28.98641 | 1.853978 | −9.647459 | 16.63537 | 0.000117 |
| N2 | 500–2000 K | 19.50583 | 19.88705 | −8.598535 | 1.369784 | 0.527601 |
| CO2 (CAS 124-38-9) | 298–1200 K | 24.99735 | 55.18696 | −33.69137 | 7.948387 | −0.136638 |
| Ar (CAS 7440-37-1) | 298–6000 K | 20.78600 | 2.825911e−7 | −1.464191e−7 | 1.092131e−8 | −3.661371e−8 |

The registry entries carry the page URL (`...cbook.cgi?ID=C7727379&Mask=1&Type=JANAFG&Table=on`
and the same for C124389, C7440371), the valid range, and a "check" field. The compute script
asserts that its integrals reproduce the WebBook's own enthalpy table on the same page
(CO2: H − H298 = 33.40 − 0.07 kJ mol⁻¹ from 300 to 1000 K; N2: 5.91 − 0.05 kJ mol⁻¹ from 300 to
500 K) and its Cp values at 300 and 1000 K.

C_p,m at 298 K (N2 29.12, Ar 20.786, CO2 37.13 J K⁻¹ mol⁻¹) is evaluated from these fits; the
WebBook pages for these three gases give no separate tabulated Cp at 298.15 K.

## Notation proposals (not in `spec/notation.md`; `spec/` not edited)

1. **q_V, q_p**: heat transferred at constant volume and at constant pressure (italic V, p as
   subscripts, since they name the quantity held fixed).
2. **τ = T/(1000 K)**: scaled temperature in the heat-capacity polynomial (Section 2.3, and
   Section 3.3 for Kirchhoff's law). τ is unused elsewhere in `notation.md`.
3. **c_0, c_1, c_2, c_3, c_−2**: coefficients of C_p,m = c_0 + c_1τ + c_2τ² + c_3τ³ + c_−2/τ²
   (the NIST Shomate A–E). The subscript is the power of τ, which supports the power-rule Math
   note. This avoids the packet's collision (a, b are van der Waals constants) and also the
   NIST letters, which collide too (A Helmholtz energy, B and C virial coefficients, D diffusion
   coefficient, E cell potential). Residual risk: c is the speed of light (Part III) and c_B is
   concentration (always with a species label); a numeric subscript keeps them apart. An
   editor may prefer another letter.
4. **C (no subscript)**: heat capacity under unstated conditions, used once to introduce
   q = CΔT. It collides with the third virial coefficient C of Section 1.3; the two never meet
   in one section, so the collision rule allows it, but it should be listed.
5. **U_m, H_m, ΔH_m**: molar internal energy and enthalpy, by the general "subscript m" rule;
   listed here only for completeness.

## Things I was unsure about

- **Word count and length.** `prose_stats.py` counts 2,026 words of running prose (equations,
  displays and figure captions excluded; median sentence 21 words, 1 short sentence, 0 short
  paragraph openers, 0.5 colons per 1,000 words); a raw count of the source is about 2,340.
  Both are below the packet's 2,560–3,840. In print the section runs from page 5 (below the
  chapter opener) to the middle of the first column of page 8, about 3.4 pages of the 4
  budgeted, with two figures, one table and four boxes. For comparison, the same tool gives 2,170 words for Section
  2.2, which fills five printed pages, so the "800 words per page" calibration and
  `prose_stats.py` evidently count differently. The outline's scope is covered; I stopped there
  (`style_guide.md` §13). The printed length is in the report below.
- **"Tabulated" not "measured"** for argon and the fits. The JANAF ideal-gas heat capacities are
  computed from spectroscopic data by statistical mechanics, so the argon value 20.786 equals
  (5/2)R by construction. The text therefore says the tabulated value "agrees with it to all
  five figures" and avoids calling it a measurement that confirms the model.
- **Rotation of N2** (the extra R in C_V,m) is stated in one clause without derivation;
  equipartition belongs to Part V. A checker may want it shorter or hedged.
- **Vibrations as the cause of the rise** of C_p,m (CO2 bending versus the stiff N2 stretch) is
  stated plainly, without frequencies. Adding numbers would need vibrational wavenumbers in the
  registry.
- **Coefficient table rounded to four decimals** for decimal alignment and one column width;
  the compute script uses the full NIST values. The rounding changes ΔH_m in the worked example
  by less than 0.01 kJ mol⁻¹, so a student who recomputes from the table gets the printed
  answer.
- **Lead numbers for N2 at constant volume** use C_V,m = C_p,m − R (ideal gas), before the
  derivation that justifies it. The lead is a hook; the derivation later accounts for the
  83.1 J explicitly.
- **Forward pointers:** none. Partial-derivative notation is introduced in one sentence ("the
  curly ∂ and the subscript V mark a derivative taken while the volume stays fixed") without
  pointing to Section 2.5.
- **The heater/stirrer caveat** after ΔU = q_V is one sentence; it may be more than a student
  needs here.

## Build findings (for the orchestrator and the build checker)

- **`postprocess_html.py` changed in SB (one line).** With two data figures on one page, both
  data-table regions had the same `aria-label` ("Data plotted in the figure"), and axe reported
  `landmark-unique`. The label now ends with the CSV file name ("Data plotted in the figure,
  file ch02_03_u_h.csv"). Section 2.2 had one data figure, so it never triggered. The fix has
  to be merged into `design_samples/book_test/` as well; a nicer label (with the figure number)
  would need the caption, which the script does not see at that point.
- **`split` inside `equation` breaks tagging.** It gave "tagpdf Warning: Structure … has 1 kids
  but no parent" (veraPDF still passed). Bisected to Eq. 2.9; replaced by `align` with
  `\notag` on the first two lines and the number on the last. Worth a line in
  `spec/formatting.md` (tagging constraints).
- **Row headers that hold only math** (`$c_0$`) fail axe `empty-table-header`, because a MathML
  `<th>` has no text for axe. Row labels now read `$c_0$/(J K⁻¹ mol⁻¹)`, which is also the
  quantity-calculus form `formatting.md` §8 asks for.
- **Long inline products overflow at 320 px** even when split at relation signs
  (`0.500 mol × 3/2 × 8.314 J K⁻¹ mol⁻¹ × 50 K` was one math piece). Split again before the
  last `×`. Display equations needed the same care: the polynomial (Eq. 2.7) and its integral
  (Eq. 2.9) are now `align` with one or two terms per line, and the last line of the worked
  example's term list was shortened (it overflowed a 320 px screen by 3 px inside the box).

## Rules I could not follow, or conflicts

- `formatting.md` §2 gives `tbl-` as the table-label prefix, §9 and the existing chapters use
  `tab-`. I used `tab-`.
- The `practice` box (In practice) is not defined in the sandbox's `opchem-print.sty`; I did not
  need it.
- No new LaTeX commands were needed.
- As instructed for this rehearsal, I did not read or write `ledger/` or `process_diary.md`
  (CLAUDE.md rule 6); the orchestrator holds the log for this run.
