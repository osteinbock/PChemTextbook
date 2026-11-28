# Writer note: Section 7.1 Partial molar quantities

Writer agent (claude-opus-5-5), 2026-11-12, prompt `work/prompts/writer_common_v2.md` plus the
orchestrator's brief. Sandbox `sandboxes/s71`.

## Files

- `src/ch07_01.tex` (section), `src/ch07_01_exercises.tex` (6 exercises, 2 problems),
  `src/ch07_01_solutions.tex` (8 full solutions)
- `compute/ch07/ch07_01.py` (every number; writes `compute/out/ch07_01.tex`, 132 values; asserts
  the formula against the 21 table rows, the analytic derivative, Gibbs–Duhem consistency of the fit,
  and that every printed result follows from its printed inputs)
- `figures/ch07_01_vpartial.{pdf,svg,csv}` (one two-panel figure, rendered and inspected)
- `registry/data.json` in the sandbox: four entries added (below)

## Length

2,787 words by `tools/prose_stats.py` (target 3,200; range 2,560–3,840). The section covers the
whole outline row and every topic the packet assigns to 7.1 (partial molar volume as a slope, the
contraction, V = n_A V_A + n_B V_B with the filling argument, measurement from densities and the
tangent construction, partial molar quantities in general, negative partial molar volumes of ions,
the chemical potential in a mixture, the fundamental equation with composition terms,
G = n_A μ_A + n_B μ_B, flow toward lower μ_B and equality across phases, (∂μ_B/∂p) = V_B, the
Gibbs–Duhem equation for μ and V with its general form, slopes and an integration in numbers).
The remaining ~400 words would have gone into the 7.2 material (μ_B as a function of composition,
mixing functions) or into repeating the same point in a second example, so I stopped. A second
figure (molar volume with the tangent) was left to Problem P (exr-ch07-pmq-tangent): on the full
scale the ethanol–water molar volume is so close to a straight line (1.04 cm³ mol⁻¹ below it at
x_B = 0.30, out of 29) that the tangent's intercepts cannot be read from a drawing.

Prose stats: median sentence 20 words (the tool joins a sentence to the display equation that
follows it, which lengthens the long tail; no real sentence is longer than about 35 words). There is 1 short
paragraph opener ("The derivation held the temperature and the pressure fixed."), 0.4 colons per
1,000 words, "hence" once, and no "notice", "very" or "really". No paragraph has more than six sentences.

## Registry values added (sandbox registry; for the merge)

1. `species.NaCl.partial_molar_volume_inf_25C_onuk` = 16.37 cm³ mol⁻¹ (±0.09) and
2. `species.MgSO4` (new species key, with `_name`): `partial_molar_volume_inf_25C_onuk` = −4.74
   cm³ mol⁻¹ (±0.10) and `molar_mass` = 120.368 g mol⁻¹.
   Source for both partial molar volumes: Onuk, Stefaniuk, Doroshenko and Poznański, Sci. Rep. 15,
   29005 (2025), doi:10.1038/s41598-025-14329-w, open access CC BY 4.0, read in full through
   Europe PMC (PMC12334640); Table 1, column V2⁰(25 °C), upper row (linear V(T) model); measured
   densities at 0.001–0.03 mol kg⁻¹ extrapolated to infinite dilution with the Debye–Hückel slope.
   The abstract states that MgSO4 is the only one of 16 salts with a negative value. The same table
   lists literature values (NaCl 16.8 and 16.620; MgSO4 −3.9 and −3.4), stored in the `note`. The
   packet asked for "a cited compilation" (Millero's Chem. Rev. 1971 review is behind a paywall);
   this is a primary measurement that agrees with the compilations in sign and, for NaCl, within
   0.4 cm³ mol⁻¹. For MgSO4 the measured value is about 1 cm³ mol⁻¹ more negative than the older
   literature values; the text uses only the value and its sign. A registry agent may prefer to
   replace it with a compilation value if one becomes reachable.
   MgSO4 molar mass: NIST WebBook (CAS 7487-88-9), 120.368.
3. `materials.ethanol_water.proof_definition_us_cfr`: proof is defined at 60 °F (15.56 °C, as the
   regulation states it) as twice the percent ethanol by volume (27 CFR 5.1); labels state percent
   by volume, proof optional (27 CFR 5.65); proof is determined with hydrometers and thermometers
   (27 CFR 30.21) and Table 1 of 27 CFR 30.61 converts hydrometer readings. Each section was read on
   the Cornell LII eCFR mirror on 2026-11-12. I used the US definition rather than OIML's 20 °C
   alcoholic strength because the book is a US text and the CFR text was readable; the OIML R 22
   definition (20 °C) could be added from the same PDF the registry agent read.

## Registry check (flags_registry.json) and how 7.1 handles it

The final check has no errors. N5 (the OIML formula's range below 0 °C is limited to liquid
mixtures) does not affect 7.1, which evaluates the formula only at 25 °C and 15.56 °C, where it holds
for all compositions. N1–N4 concern data that 7.1 does not use.

## Choices and things I was unsure about

- **All ethanol–water numbers come from the OIML formula**, differentiated analytically
  (partial specific volumes v + (1 − w) dv/dw and v − w dv/dw, times the molar masses), not from
  the tabulated 5% rows, which the script uses only to check the formula (every row within
  0.0055 kg m⁻³). The figure caption says "computed from a fit to measured densities".
- **Temperature.** The OIML column is 25 °C on IPTS-68 (298.144 K). The text writes 25 °C, and 298 K
  where a kelvin value is needed (exercise E7.6, RT); 298.15 K appears nowhere.
- **Labels.** Water is A and ethanol B throughout, so x_B is the mole fraction of ethanol; I did not
  use formula subscripts, to keep the Gibbs–Duhem algebra readable. Toluene A, benzene B in E7.6.
  Superscript * for pure substances (V_m,A^*, μ_B^*) as the packet asks.
- **New symbols to collect in the chapter batch** (packet §4): A/B species labels, J as running
  label, superscript * for pure substances, n_{J≠B} in a subscript. ρ appears once as "the
  density ρ" in prose; no equation uses it.
- **Exercise E7.6** gives chemical potentials of benzene and toluene relative to the pure liquids
  at x_B = 1/3. The script computes them as RT ln x (the registry's Lee et al. data show the pair is
  ideal within about 1%), but the exercise does not say so, to stay out of 7.2's territory; a
  checker may want that stated in the solution.
- **The general Gibbs–Duhem form** S dT − V dp + Σ n_J dμ_J = 0 is in the text in three sentences
  (not in the packet's list, but it is the standard form and links back to the slopes of μ in
  5.4). The last sentence of that paragraph says the intensive variables cannot all be varied
  independently; it does not mention the phase rule (7.4's).
- **The "lowered Gibbs energy on mixing" paragraph** in 7.1 shows only that
  Σ n_J(μ_J − μ_J^*) < 0 for spontaneous mixing, with no model, and does not name Δ_mix G.
- **Forward pointers:** 7.2 twice (the ideal-mixture clause the packet allows, and where μ_B gets
  its composition dependence) and 7.5 once (activities through Gibbs–Duhem); none outside
  Chapter 7.
- **No historical image.** Gibbs and Duhem are named as namesakes only.
- **The In practice box** uses °F once (the legal definition); `\textdegree F` is written in the
  source because siunitx has no Fahrenheit unit. Check how the HTML renders it.
- **Hedge to check:** the lead says the molecules of the two liquids "pack more closely together
  than they do in either pure liquid" (the standard reading of a negative excess volume, stated
  without mechanism); the misconception box gives electrostriction in one sentence as the accepted
  explanation.

## Build results

- Print: `build_figures.ps1` and `build_print.ps1` run to the end; veraPDF line
  `PASS ...\sandboxes\s71\book_print.pdf ua2`; there are no undefined references and no errors in my files.
  I looked at the rendered pages (figure, worked example, derivation, boxes, exercises).
- HTML: `build_html.ps1` reports "Conversion complete: No obvious problems"; Ch7.S1 has 4 box titles,
  0 leftovers; °F renders as text.
- axe (audit_all.js, FILTER `/^(Ch7\.S1|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): the first run
  gave 13 pages, 52 runs, 0 violations, and 320 px overflow on Ch7.S1 (the worked-example display and an
  inline slope chain) and Chx1.Sx6 (two solution chains). I split those at relation signs and rebuilt.
  Second run: 13 pages, 52 runs, 0 violations, no overflow. axe.min.js removed afterward; own tab
  closed.
