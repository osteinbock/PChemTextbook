# Editor log: Section 12.2 Diffusion in liquids and encounter-limited reactions

Editor agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Sandbox `sandboxes/s122`. Files edited: `src/ch12_02.tex`,
`src/ch12_02_practice.tex`, `src/ch12_02_solutions.tex`, `compute/ch12/ch12_02.py` (and its outputs:
`compute/out/ch12_02.tex`, `figures/ch12_02_{gauss,times}.{pdf,svg,csv}`). No registry entry added or
changed. No heading renamed (none matches a commercial heading).

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The 0.19 nm sphere includes the gaps; stick 0.107 nm is too small but not half, slip 0.160 nm is about right | The volume per molecule is now derived in words (a liter holds 55.34 mol, that is 55.34 N_A molecules; sphere radius (3V/4π)^1/3); the text says that volume includes the gaps, so the molecule is somewhat smaller than 0.19 nm but not as small as the stick radius; the slip radius is "about the size of the molecule", and the slip form "thus fits water better than the stick form, which assumes a sphere much larger than its neighbors" |
| S2 | accept | H⁺ + OH⁻ exceeds k_d; 11.1 states its ceiling for neutral molecules of similar size | Opening: "the fastest rate at which two neutral solutes of similar size can react" |
| S3 | accept | 12.1's labeled gas evens out in time; it is not a steady straight profile | "It is the one case that Fick's first law describes completely; a concentration difference that evens out in time, as in the tube of labeled gas of Section 12.1, needs Eq. (fick2)" |
| S4 | accept | k_d uses the stick form, which the section has just shown fails at molecular size | Limits paragraph opens: "8RT/3η rests on the stick form ...; the slip form, which fits water better, would raise it by a factor of 1.5" (new key s122-kd-slip, from 6π/4π in the script) |
| S5 | accept | Consumption lowers the amount delivered, not the speed | In practice: "The cells along the way also consume part of the oxygen, so less of it reaches a distant cell." |
| S6 | accept | "The last few micrometers" understates the diffusion leg | "lie close to a capillary, about 10 µm away, and diffusion covers only this last stretch"; 10 µm parsed in the script from the registry's O2 derive ("a capillary-to-cell distance") as s122-ip-cap-um |

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | 1.0 mmol/L has two figures; results had three | k_d[A] = 7.4 × 10⁶ s⁻¹ (two figures, from the printed k_d); waiting time 0.14 µs (from the printed 7.4 × 10⁶; key s122-kd-tau-us replaces -ns) |
| N2 | accept | Solution used digits the item does not print | P (GFP) solution uses 8.90 and 9.58 × 10⁻⁴ Pa s (new keys s122-p3-etaa-4, s122-p3-etab-4, three figures); 6πηD and r recomputed from the printed steps; radii unchanged (2.8, 2.6 nm; asserted) |
| N3 | accept | Holz's D is good to about 1 percent | D(30 °C)/D(25 °C) printed as 1.13 measured and 1.13 predicted; step factors 1.017 and 1.115 kept; assert updated |
| N4 | accept | 1.7² = 2.9 against the printed 2.8 | Height ratio printed to three figures, 1.67 (assert that its square rounds to the printed 2.8) |
| N5 | accept | 3.2 typed in the script | Parsed from the GFP entry's conditions with a regular expression ("relative viscosity (cytoplasm/water) of 3.2") |
| N6 | accept | Converted values typed in solutions | New keys s122-p1-t1-e (−3), s122-p1-t2-s (60), s122-p1-x-e (−3), s122-p2-x-e (−3), s122-cell-e (−5), computed from the chosen values; used in the P (water), P (oxygen) and C (3D) solutions |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Serial comma rule | Added in the opening, the Figure 12.1 and 12.2 captions, "x, y, and z" (text and C), the misconception's three times, and the Figure 12.2 long description; the rewritten Figure 12.1 sentence has none to fix |
| S2 | accept | 45 words | Split into two sentences (paragraph also rewritten for P5) |
| S3 | accept | Eight numbers in one sentence | "Between 0.01 s and 1 s the width grows from 6.5 µm to 65 µm, while the peak falls to 0.10 of its first height." |
| S4 | accept | Square law said twice | "To spread twice as far takes four times as long" removed (kept once, in the "twice as wide ... four times as long" sentence); "Quadrupling the number of steps merely doubles it" removed as well |
| S5 | accept | "Stored" is registry jargon | "tabulated viscosities" (the isobar is a reference correlation, not a single measurement) |
| S6 | accept | Caption stutter and 50-word noun phrase | Caption rewritten as suggested, with serial comma |
| S7 | accept | Repeats the sentence before the box | "A tenfold longer path thus costs a hundredfold longer wait" removed |
| S8 | accept | Same as science S5 | See science S5 |
| S9 | accept | Restated the limit at molecular size | Sentence cut in the S1 rewrite |
| S10 | accept | Vague | "Heating changes the viscosity of a liquid in the opposite direction from that of a gas." |
| S11 | accept | "Accordingly" inside an if-clause | Removed |
| S12 | accept | Two ideas in one paragraph | Limits of 8RT/3η are their own paragraph (three sentences, with S4's clause and "as for H⁺ and OH⁻"); carbonic anhydrase joined the H⁺ + OH⁻ paragraph (one idea: two measured constants against the ceiling) rather than standing as a two-sentence paragraph; the cell paragraph split at "In the cytoplasm" |
| S13 | accept | No sentence opens with a cross-reference (common block) | "... times further, as Figure 12.1 shows for oxygen in water."; "These times fall on one scale in Figure 12.2, ..." |
| S14 | accept | Same as numbers N6 | See N6 |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Math note must sit at first use; two notes were adjacent | Partial-derivative note moved to directly after the Fick's-first-law display and reworded to open with what a partial derivative is (citing 2.5); the curvature note stays after Fick's second law; "Read with these two notes" became "Read in this way" |
| P2 | accept | Square of a sum skipped | Display x² = (s₁ + s₂)² = s₁² + s₂² + 2s₁s₂, then "in the same way" for N steps; angle brackets explained as the average over many molecules |
| P3 | accept | Factor 2 looked arbitrary | "The factor 2 is chosen so that this D is the diffusion coefficient of Fick's laws, because Eq. (msd) then matches the width of the Gaussian"; the "not by chance" sentence reworded into the same paragraph |
| P4 | accept | Path-length comparison made twice | Water's path sentence removed; the comparison stays once, for oxygen, in the misconception box (key s122-w-path-e dropped) |
| P5 | accept | Why the flow grows with d_AB, not d_AB² | Scaling estimate added: area 4πd_AB² × D_AB × gradient [A]/d_AB = 4πd_AB D_AB[A], "and adding up ... shows that this estimate is exact"; "A larger target therefore gains in proportion to its radius, not to its area" |
| P6 | accept | No item uses the encounter limit inside a chemical question | New P (sucrose): acid-catalyzed sucrose hydrolysis, k = 4.0 × 10⁻⁴ L mol⁻¹ s⁻¹ at 30 °C (registry kinetics.sucrose_hydrolysis.k_acid_30C_vyas), against 8RT/3η = 8.42 × 10⁹ at 303.15 K with the text's interpolated 0.798 mPa s; fraction of encounters 4.8 × 10⁻¹⁴, one in 2.1 × 10¹³; limited by the chemical step. All values from the script (s122-p7-*) |
| P7 | accept | Pointer to C (Gaussian) not delivered | Part (d) added: where ∂²c_B/∂x² = 0 (x = ±x_rms) and the sign of the curvature on either side; solution added |
| P8 | accept | No item trains "change in time equals curvature" | New qualitative P (curvature): hump, dip, straight stretch; solution added. "(Math skill)" removed from the water item (a plain use of the square law). Set: 8 Practice items, 3 Challenges |
| P9 | accept | D_A + D_B stated without reason | One sentence: the separation of two independent walkers, cross term averaging to zero, gives 2(D_A + D_B)t |
| P10 | accept | Link to 11.1's term | "... an encounter-limited reaction, the case that Section 11.1 called diffusion control" |
| P11 | accept | Cheap link to the gas picture | "In a gas the step would be the mean free path of Section 1.2, but the jostling in a liquid has no clean step" (cites 1.2, which owns the mean free path, not 12.1's equations) |
| P12 | accept | Consequence of the ceiling not stated | "A reaction between neutral molecules of similar size that has no barrier at all is then limited not by its chemistry but rather by how fast its partners find each other." |
| P13 | accept | Two steps skipped for 0.19 nm | Done in the S1 rewrite (1 L holds 55.34 N_A molecules; r = (3V/4π)^1/3) |
| P14 | accept | 3.2 is √10 | "only 10^1/2, about 3.2, times further" |
| P15 | reject | Truncating the glutamate line at 1 µm leaves no room for a direct label (the three parallel lines are 0.8 and 1.1 decades apart), and the slope-2 comparison of the three lines is the figure's message; the caption ties the line to the cleft. The "1 h" label overlap is fixed under B1 | None beyond B1 |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | "1 h" touched the 10⁴ tick | Long-time guide labels start at x = 2.5 × 10⁻⁸ m; y ticks moved (see B2), so no tick sits at the label |
| B2 | accept | "10⁻⁸" and "10 nm" overlapped | y ticks now 10⁻⁶, 10⁻³, 1, 10³, 10⁶, 10⁹ (none at the lower-left corner); rendered and inspected |
| B3 | accept | "1.52e-07" in the HTML data table | Figure 12.2 CSV now gives distances as "10 nm" ... "1 m" and times in µs, ms, s, min, h, days, or years (two figures, through sig()) |
| B4 | accept | Alt text 158 characters | "Graph of three bell-shaped profiles of oxygen in water: ..." (144 characters, asserted ≤ 150 in the script); times in it now from the script's labels |

## Counts

Science 6 accepted, 0 rejected, 0 deferred. Numbers 6/0/0. Style 14/0/0. Pedagogy 14 accepted,
1 rejected (P15), 0 deferred. Build 4/0/0. No questions for the editor-in-chief.

## Builds and checks (2026-11-14)

- `compute/ch12/ch12_02.py` runs clean under `python -I` (all asserts pass); every `\val{s122-…}` used in
  the three source files exists. Both figures rendered and inspected (Figure 12.2: "1 h" clear of the
  axis, no label at the lower-left corner).
- `build_figures.ps1`: done. `build_print.ps1`: `PASS …\sandboxes\s122\book_print.pdf ua2`; no
  undefined references, no "Label(s) may have changed", no "??". Section on PDF pages 176–180, practice
  on 181, solutions on 211; `tools/column_gaps.py` on 176–182 and 210–212: 0 columns over 10 percent.
- HTML (copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No obvious problems".
  axe-core (FILTER `/^(Ch12\.S2|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 17 pages, 68 runs,
  0 violations, no page wider than 320 px. `axe.min.js` removed.
- prose_stats: 3,704 words (was 3,511; target 4,000, range 3,200–4,800), median sentence 20 words,
  3.8 short sentences per 1,000, 1 short paragraph opener, 0.3 colons per 1,000.
