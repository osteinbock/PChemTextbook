# Writer note: Section 0.2 Functions, derivatives and integrals in physical chemistry

Writer agent, 2026-11-13. Sandbox `sandboxes/s02`. Prompt `work/prompts/writer_common_v4.md`; packet
`work/ch00/00-02/packet.md` (with the orchestrator note of 2026-11-13: 4–6 Practice items, 1–2
Challenges).

## Files

- `src/ch00_02.tex` (section), `src/ch00_02_practice.tex` (5 Practice items, 2 Challenges),
  `src/ch00_02_solutions.tex` (7 full solutions).
- `compute/ch00/ch00_02.py` writes `compute/out/ch00_02.tex` (all `s02-` keys) and
  `figures/ch00_02_decay.{pdf,svg,csv}`, `figures/ch00_02_area.{pdf,svg,csv}`.
- Not edited: `src/ch00.tex`, the opener, the 0.1 and 0.3 placeholders, Chapters 1–9, style files,
  build scripts. SB's `src/ch00.tex` already inputs `ch00_02_practice` and `src/solutions.tex` already
  inputs `ch00_02_solutions`, so no scaffolding was missing.

## Length

`tools/prose_stats.py` counts 3,763 words of running prose and boxes (each inline formula counted as
one word, displays not counted), against the target of 5 x 800 = 4,000, so about 6% below the target
and inside the range. Median sentence 19 words, 0 short paragraph openers, 0.5 colons per 1,000 words,
"hence" twice. In print the section fills about 4.6 pages (printed pp. 2–6 of the sandbox PDF, starting
under the chapter opener), with its two figures and four boxes, so the page budget is used. Every item in
the packet's §6 list is covered; I stopped there rather than pad, since the seven techniques are the
section's subject and each has its physical case and a number.

## Structure (subsection headings, so Part I Math notes can point to them)

Exponentials and the rules for exponents (Quick example) · The natural logarithm and its rules (Worked
example 0.1) · Natural and base-10 logarithms (In practice: blood pH) · The derivative as a slope and a
rate (Figure 0.1) · Rules for derivatives (sum, constant factor, power rule, e^ax, ln x, product rule,
quotient rule, maxima, second derivative, inflection point) · The chain rule (also d a^x/dx = (ln a) a^x
and d ln u/dx) · The integral as an area (Figure 0.2; integral as inverse of the derivative, power rule for
integrals, ∫dx/x, ∫e^ax dx, definite integrals, the cancelling constant, negative area for a compression)
· A first look at partial derivatives · Straight lines from exponentials (Common misconception, option a).
Four boxes, no two of a type adjacent. Numbered equations: `eq-ch00-clc-exp`, `-ln10`, `-chain`,
`-lnint`, `-lin`. Terms: exponential function, natural logarithm, derivative, power rule, product rule,
chain rule, integral, definite integral, partial derivative, semi-log plot. One forward pointer only:
"Section 2.5 develops partial derivatives in full" (`sec-ch02-dependence`). Section 0.1 cited once,
backward, for the pure-number argument.

## Registry findings and how the script handles them

- **N3 (iodine-131):** printed to three figures, 8.02 d; k = 0.693/8.02 d = 0.0864 per day and every
  derived time (53.3 d, 34.7 d, 26.7 d per decade, 18.5 d) is computed from the printed values.
- **N2 (carbon-14 stored twice):** carbon-14 is not used anywhere in this section.
- **Ibuprofen half-life is a range (1.8–2.0 h):** the text says "we take it as 2.0 h"; Challenge C0.1
  uses both ends; no midpoint is used. k for 2.0 h is printed as 0.347 per hour with a third figure kept
  for later steps (said in the text), so the tangent slope 0.347 x 0.25 = 0.087 per hour follows from
  printed inputs. The peak "one to two hours after a dose" comes from the same label (registry note).
- N1, N4–N11 concern other sections' keys; none is used here.

## Registry values used (none added)

`nuclides.I-131.half_life`; `materials.ibuprofen.serum_half_life_fda` (and its note: peak 1–2 h,
"virtually complete" in 24 h); `materials.blood_acid_base.reference_ranges_arterial`;
`materials.ph_standard_buffers` (phthalate SRM 185i 4.005, equimolal phosphate SRM 186g 6.864 at 25 °C);
`species.N2.isochores_300K` (1 mol/L rows only, as the packet asks); `species.N2.molar_mass`;
`kinetics.collision_parameters.lennard_jones_svehla` (argon σ = 3.542 Å, ε/k_B = 93.3 K; Svehla, NASA
TR R-132) for Challenge C0.2; `constants.k_B`, `constants.N_A`; `standards.g_n`.

Stated conditions chosen in the script (not data): 300 K and 5.0 K/min for the chain-rule example; a
stone falling 1.50 s; 1.00 mol at 298 K from 10.0 to 20.0 L for the area; the practice-item amounts,
volumes, temperatures, heating rates; the tracer activity 400 MBq at t = 0 in P0.5 (its 20.0-d value,
71.1 MBq, is computed from the iodine-131 half-life, so the item's answer is 8.02 d).

## Departures from the packet, and why

- **298 K, not 298.15 K, for the work-area figure.** The packet asks for 298.15 K, but
  `spec/formatting.md` §7 (OS, 2026-11-12) reserves 298.15 K for the exact standard temperature; the gas
  in the figure is at an ordinary temperature. With 1.00 mol the work is 1.72 kJ either way.
- **Figure 1 axis label** is "Concentration relative to the peak" without a symbol: the packet offered
  c/c0, but a bare c is the speed of light (notation §2); the text and caption write
  c_ibu/c_ibu,0.
- **Iodine-131 Worked example** is a hospital storing leftover iodine-131 until its activity falls to
  1.00%, not "a patient's iodine-131": in a patient the body also removes iodine, so radioactive decay
  alone would give the wrong time.
- **The thyroid is not named** (not in the registry); iodine-131 is "a radioactive isotope of iodine used
  in medicine", which the registry entry's name supports.
- **Maximum in passing** uses the ibuprofen peak (label: 1–2 h after a dose), with the second derivative
  and the inflection point in one paragraph. Challenge C0.2 finds a minimum (Lennard-Jones potential of
  argon) and checks it with the second derivative, rather than a maximum; the Maxwell–Boltzmann peak
  (1.2) is avoided as asked.
- **Product and quotient rules** are illustrated with an ideal gas: pV constant at constant T (product
  rule), and p = nRT/V with T and V both changing (quotient rule).

## Symbols not in notation.md (for the chapter's batch)

- N, N_0: number of radioactive nuclei now and at t = 0.
- c_ibu, c_ibu,0: serum concentration of ibuprofen and its peak value.
- x, y, a, b, n, u, w, f(x), F(x), C: general symbols in the statement of a rule. The two functions of
  the product and quotient rules are u and w, not u and v, because v is the speed in the same section.
  The exponent n of the power rule and the amount n of the gas appear in the same subsections; the text
  says "the exponent −1" and "the amount n" where they meet.
- x for the distance fallen by the stone; v for its speed; g = 9.81 m s⁻² (standards.g_n).
- v_rms as in Section 1.2; M molar mass.
- V′ for the volume along the way inside an integral (as Section 5.4 writes p′).
- E_p(r) for the Lennard-Jones potential energy in Challenge C0.2 (V would collide with volume; ε, σ
  are notation §3's Lennard-Jones symbols); r_min for the position of its minimum.
- pH upright; [H⁺] for the hydrogen-ion concentration.

## Unsure

- Word count method (see Length).
- "Pharmacologists use this area under the concentration curve as a measure of a patient's total
  exposure to a drug" has no registry source (the packet allows one clause).
- The In practice box says the logarithmic scale is why blood acidity is reported as a pH; this is an
  interpretation, kept to one sentence as the packet asks.

## Builds

All final builds from the current files, in the sandbox (2026-11-13).

- `build_figures.ps1`: all compute scripts and TikZ figures built; both figures rendered and inspected
  (labels moved twice to clear the curves).
- `build_print.ps1`: no undefined references; veraPDF
  `PASS ...\sandboxes\s02\book_print.pdf ua2`. Chapter 0 numbers as 0 in print (Eq. 0.1–0.5, Figure
  0.1–0.2, Example 0.1, P0.1–P0.5, C0.1–C0.2, solutions under "Chapter 0").
- `column_gaps.py --pages 4-9`: 0 columns with a gap over 10%.
- HTML (copy of `build_html.ps1` with `--timeout=2400` in my scratchpad): "Conversion complete: No
  obvious problems". Pages `Ch0.S2.html`, `Ch0.Sx2.html` (Practice and challenges), solutions in
  `Chx1.Sx1.html`.
- axe (`audit_all.js`, FILTER `/^(Ch0\.S2|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 17 pages,
  68 runs, 0 violations, no page wider than 320 px. Two earlier runs found 320 px overflow from the
  two-column logarithm rules, the doubling integral, Eq. 0.2 with its number, and one inline chain in
  the P0.3 solution; all four are now split into lines. `axe.min.js` removed afterward.
- MathML checked: upright e as `mi mathvariant="normal"`, pH as one `mi`, log with subscript 10, the
  partial derivative with its subscript V.
- `prose_stats.py`: see Length.
