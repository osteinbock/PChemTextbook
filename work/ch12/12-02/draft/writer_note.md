# Writer note: Section 12.2 Diffusion in liquids and encounter-limited reactions

Writer agent (claude-opus-5-5), 2026-11-13, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch12/12-02/packet.md` (with the orchestrator note of 2026-11-14). Sandbox `sandboxes/s122`.

## Files

- `src/ch12_02.tex` (section), `src/ch12_02_practice.tex` (P: 6 items, C: 3 challenges),
  `src/ch12_02_solutions.tex` (9 full solutions).
- `compute/ch12/ch12_02.py` writes `compute/out/ch12_02.tex` (all `\val{s122-...}` keys), the figures
  `figures/ch12_02_gauss.{pdf,svg,csv}` and `figures/ch12_02_times.{pdf,svg,csv}`, alt texts and long
  descriptions. Rounding with the shared `sig()`; printed results follow from printed inputs where a
  step prints them (asserted in the script for the D(30 °C)/D(25 °C) prediction and the k_d ratio).

## Length

Body text (prose_stats): about 3,510 words against the target of 4,000 (5 pages × 800). Within the
range (3,200–4,800) but below the target. The whole scope of the outline row and every box and figure
of the packet are covered; the packet's 550 words for the Stokes–Einstein part and 700 for k_d are
met, while the misconception, the cells part and the In practice box came out shorter because their
numbers (O2 over 10 µm, 1 cm, 1 m) are given once, in the misconception, and not repeated (the
"same point twice" rule). I did not pad to reach 4,000.

## Structure and boxes

Subsections: Curvature drives change; A profile that spreads as a bell; Distance grows as the square
root of time; How viscosity slows a molecule; When meeting is the slow step; Diffusion inside a cell.
Boxes: Derivation (`der-ch12-dif-fick2`), Common misconception (opens "It is tempting to think that",
because 12.1's box opens "Some students expect"), Worked example (`ex-ch12-dif-synapse`), In practice
("Why oxygen needs a bloodstream"); three Math notes (curvature, a PDE in words, the Gaussian and its
width). Equations labeled as the packet asks: `eq-ch12-dif-fick2`, `-gauss`, `-msd`, `-se`, `-smol`,
`-kd`. Figures: `fig-ch12-dif-gauss`, `fig-ch12-dif-times`. No third figure (viscosity against T is a
Practice item instead), no table, no historical image, no interactive.

## Cross-references outside the sandbox (undefined until the merge)

None. I cite 12.1, 11.1, 11.2, 10.1, 10.3 and 10.4 only by their section labels
(`sec-ch12-gases`, `sec-ch11-collisions`, `sec-ch11-catalysis`, `sec-ch10-rates`,
`sec-ch10-sequence`, `sec-ch10-arrhenius`), which the sandbox placeholders define. Fick's first law is
displayed once, unnumbered, citing `sec-ch12-gases`; I did not use 12.1's `eq-ch12-flx-fick`. From
Chapters 1–2: `sec-ch01-speeds`, `eq-ch01-spd-vmean`, `sec-ch01-vdw`, `sec-ch02-dependence`.

Pointers delivered: 11.1's "a value that Section 12.2 derives" (the ceiling, "the ceiling quoted in
Section 11.1", with k_d = 7.43 × 10⁹ L mol⁻¹ s⁻¹ at 298.15 K against 11.1's "about 7 × 10⁹"); 12.1's
possible pointer (how a profile changes in time). No forward pointers.

One addition beyond the packet: the waiting time between encounters, 1/(k_d[A]) = 135 ns at a chosen
[A] = 1.0 mmol L⁻¹, citing pseudo-first-order kinetics in 10.1 (`sec-ch10-rates`, where
`eq-ch10-rat-pseudo` and the term live in the book source).

## Registry findings (work/ch11/flags_registry.json) and how the script handles them

- **N2:** carbonic anhydrase II is printed "about 50 times below k_d" (7.43e9/1.5e8 = 49.5, sig 1 →
  50); the registry derive's "within an order of magnitude" is not used. C3 adds that against the
  unequal-radius ceiling (3.025 × k_d) it is about 150 times below.
- **N3:** the 37 °C row of `self_diffusion_holz` is filtered out in the script (assert). Only 25 and
  30 °C are used; body-temperature water self-diffusion is left out.
- **N5:** no pH or temperature is printed for kcat or K_M (cited to Section 11.2).
- **N6:** no GFP radius in the text. Practice item P (`prc-ch12-dif-gfp`) states the assumed
  temperature beside each radius (2.8 nm at an assumed 298.15 K, 2.6 nm at an assumed 295 K; the
  solution adds 3.8 nm at 310.15 K) and asks why the assumption matters. I tried the optional check of
  Swaminathan et al.'s Methods: PMC's HTML page carries only the abstract and Europe PMC's full-text
  service returned an error, so no temperature was added to the registry.
- **N10:** O2 in water is rounded to 2.1 × 10⁻⁹ m² s⁻¹ before any use, and never printed with more
  figures (the µm² s⁻¹ form, 2100, was dropped because its trailing zeros look significant).
- N1, N4, N7–N9, N11 do not touch this section.

## Choices that a checker may question

- **Temperatures.** Viscosity-based quantities are printed at 298.15 K and 310.15 K, the stored
  temperatures ("37.0 °C (310.15 K)"); water self-diffusion at "25 °C" and "30 °C" as stored by Holz;
  O2 at 25 °C; glutamate free at "37 °C" as stored; the cleft value without a temperature; GFP without.
  The D(30 °C)/D(25 °C) check uses 298.15 and 303.15 K and a log-linear interpolation of η between the
  stored 300 and 305 K rows (said so in the text): predicted 1.134 against measured 1.130.
- **Water's Stokes–Einstein radius** (0.107 nm stick, 0.160 nm slip) is compared with the radius of a
  sphere of the volume per molecule from the stored molar concentration 55.34 mol L⁻¹ at 298.15 K and
  1 bar (0.0300 nm³, r = 0.19 nm). The slip boundary is named in one clause.
- **Mean speeds** of water (592 m/s) and O2 (444 m/s) at 298.15 K are recomputed in my script from
  Eq. 1.x (`eq-ch01-spd-vmean`) with the registry molar masses; "about 10⁷" and "some 10⁶" times the
  net displacement are printed as powers of ten from the script.
- **Chosen values**, all said to be chosen in the text and passed through `\val`: the cell size 10 µm,
  the In practice distances 100 µm and 1 mm, the figure times 0.01, 0.1 and 1 s, the heartbeat 0.80 s
  (P), [A] = 1.0 mmol L⁻¹, the size ratio 10 (C3).
- **"The protons pass along chains of hydrogen-bonded water molecules"** and "opposite charges attract
  from beyond contact" are given as "the accepted explanation", with no numbers.
- **The flux into a sphere, 4π d_AB D_AB [A],** is outlined in words (constant flow through every
  shell, gradient falling as the inverse square of the distance), not derived.
- The GFP "photobleaching" sentence states the method in words, from the registry entry's conditions;
  the half-times in the entry (30 and 83 ms) are not printed, because their ratio (2.8) differs from the
  stored relative viscosity 3.2 and would need the paper's correction to explain.

## Notation used that is not in notation.md (for the chapter batch)

J_B; c_B(x, t); ⟨x²⟩ and x_rms; ⟨r²⟩ (one sentence and C2; r here is a distance from the start,
while radii always carry a label, r_A, r_B, so plain r never means a radius); l (step length), N
(number of steps, said once), Δt (time per step); r_A, r_B, d_AB = r_A + r_B, D_AB = D_A + D_B; k_d;
w (inside Math note 3 only, for the general Gaussian); A (area of the slab, inside the Derivation box
only); C (a constant in C1 only). The drag force is "6πηr_A times v" in words, v the speed; this
section writes no rate symbol v.

## Build and checks (2026-11-14)

- `compute/ch12/ch12_02.py` runs clean under `python -I` (asserts on the printed chains pass).
- Figures rendered and inspected; Figure 12.2's line labels sit at the right ends of the lines
  (oxygen inside the axes), because the lines are only one decade apart.
- Print (`build_print.ps1`): `PASS ...\sandboxes\s122\book_print.pdf ua2`; no undefined references
  and no "??" in the PDF. The last pass reported "Label(s) may have changed" because I edited the
  solutions file while the build ran (two inline solution steps rewritten for HTML math parsing);
  the PDF shows the final text and values, and the section's own references resolve. A clean rerun
  would remove the warning. Section 12.2 prints on PDF pages 176–180 (printed 174–178);
  `tools/column_gaps.py` on 176–182 and on the solutions pages: 0 columns over 10 percent.
- HTML (copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No obvious problems".
  A first build showed a 320 px overflow in the Derivation's slab equation and in six inline solution
  chains; both fixed (aligned lines; inline math split at relation and product signs), and two
  parenthesized products rewritten so that each math piece parses.
- axe (`audit_all.js` logic, FILTER `/^(Ch12\.S2|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations, no page wider than 320 px. `axe.min.js` removed afterward.
- MathML spot checks: ∂ as an operator, ⟨x²⟩ with ⟨ ⟩ operators, x_rms and k_d with upright
  subscripts, µs as a unit, 8RT/3η as a fraction.
- prose_stats: 3,511 words, median sentence 20 words, 4.3 short sentences per 1,000, 1 short
  paragraph opener, 0.3 colons per 1,000; "hence" twice; no "notice", "very" or "really"; no
  paragraph over six sentences; no sentence opening with a cross-reference.
