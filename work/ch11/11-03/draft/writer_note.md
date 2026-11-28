# Writer note: Section 11.3 Oscillating reactions

Writer, 2026-11-13. Sandbox `sandboxes/s113`. Files: `src/ch11_03.tex`, `src/ch11_03_practice.tex`,
`src/ch11_03_solutions.tex`, `compute/ch11/ch11_03.py` (writes `compute/out/ch11_03.tex`, 187 values),
`figures/ch11_03_cycles.{pdf,svg,csv}`, `figures/ch11_03_euler.{pdf,svg,csv}`.

## Length

`tools/prose_stats.py`: 3,791 words (it drops the two figure captions, about 170 words, and counts the
FKN table), so about 3,960 words against the target of 4,000 (5 pages × 800). Median sentence 20
words, 2 colons (0.5 per 1,000), no real short paragraph openers (the two the tool lists are the FKN
table's caption and header row). "hence" twice. Practice items, challenges and solutions not counted.

## Structure, boxes and figures

Order as in the outline: second law (open systems, batch far from equilibrium), Common misconception,
autocatalysis and feedback, Lotka–Volterra (about half a page), Brusselator with Euler (Math note 1), a
table of the first Euler steps, Figure 11.x (Euler time series) and the phase plane, the BZ experiment,
the FKN mechanism in outline with its table, the Worked example on the critical bromide concentration,
the Oregonator named, one paragraph on waves, the In practice box. Boxes: misconception, worked
example, In practice (no two adjacent), plus two Math notes. No A look back (no history source), no
photograph.

- **Phase-plane Math note placed in the Lotka–Volterra subsection, not the Brusselator one.** The
  packet puts it "where the Brusselator's [Y] is first plotted against its [X]", but Figure 1(a) (the
  Lotka–Volterra cycles) is the first phase plane the reader meets, so the rule "Math note where the
  technique is first used" put it there.
- **Figure 1** `fig-ch11-osc-cycles` (two stacked panels): (a) Lotka–Volterra cycles as level curves
  of the conserved quantity (computed by bisection along rays from the steady state, not by
  integration, per the packet); (b) Brusselator, one start inside and one outside, both joining the
  limit cycle, which is drawn separately (navy dotted, one settled period of the accurate run) because
  the converged trajectories hide it otherwise.
- **Figure 2** `fig-ch11-osc-euler`: (a) Euler Δt = 0.01, [B] = 3, with an accurate solution
  (scipy DOP853, rtol 1e-11) as dots every 0.5 time units; drawn as a thin line it coincided with the
  dashed curve and made the dash pattern look like series 3's dash-dot; (b) [B] = 1.5, damped.
- Both rendered and inspected; no overlaps. Alt text and long descriptions come through `\val`.

## Numbers and registry findings

- **N1 (R4 / Oregonator units):** no R4 constant, no Oregonator rate constant or scaled parameter is
  printed or used. The table lists R4 without a constant; the Oregonator is named in words only.
- **N4 (revised constants):** the text says "current rate constants" with no attribution and never
  mentions 1972. Primary references for the registry fix, from memory and to be verified by the
  registry agent: J. J. Tyson, "A quantitative account of oscillations, bistability, and travelling
  waves in the Belousov–Zhabotinskii reaction", in R. J. Field and M. Burger (eds.), *Oscillations and
  Traveling Waves in Chemical Systems* (Wiley, 1985), pp. 93–144; R. J. Field and H.-D. Försterling,
  J. Phys. Chem. 90, 5400–5407 (1986).
- **N11 (trailing zeros):** handled in the script, not the registry: the printed forms 77, 20, 100,
  8 mmol L⁻¹ are rebuilt as strings and asserted against the stored values; 0.9 mol L⁻¹ and 0.05 %
  from the stored numbers.
- N2, N3, N5–N10 do not touch this section.
- **Significant figures of the critical bromide:** k_R2 = 3 × 10⁶ has one significant figure, so
  [Br⁻]crit = 1 × 10⁻⁶ mol L⁻¹ (the packet's "about 1.1 × 10⁻⁶" would overstate it); the ratios
  (2 × 10⁴ for the added bromide, 8 × 10⁴ for bromate) are computed from the printed 1 × 10⁻⁶.
- **The 3 mL batch volume** comes from the recipe entry's conditions string ("3 mL in a glass vial")
  and is set in the script (VOL_ML) with that comment.
- No registry value added. No temperature, wave speed, batch lifetime or overall equation printed.
- Model parameters (Lotka–Volterra k = 1, [A] = 1, starts 1.5, 2.2, 3.2; Brusselator [A] = 1,
  [B] = 3 and 1.5, Δt = 0.01 and 0.005, starts (1, 1), (1.0, 2.6), (2.5, 0.2); the practice item's
  Lotka–Volterra set) are chosen in the script and called chosen or scaled in the text.
- Every printed result follows from printed inputs (periods printed to four figures so that the 0.1 %
  and 0.2 % differences follow; the hand Euler steps to five decimals, which are exact).

## Things I was unsure about (for the science checker and the part editor)

1. **"Named the FKN mechanism after its authors, Field, Kőrös and Noyes."** The only support is the
   registry entry's conditions string ("FKN (Field-Koros-Noyes) mechanism"); there is no `history`
   entry. If the editor wants a history source, the sentence can drop the names.
2. **Ferroin as a catalyst and BrO2• oxidizing ferroin** ("and in this recipe ferroin to ferriin as
   well"): stated as the packet asks; the registry's R6 is written for cerium only.
3. **Close-to-equilibrium relaxation without oscillation** is stated as a hedged general result ("the
   theory of reaction networks shows … provided that every step is reversible and runs equally fast
   in both directions at equilibrium").
4. **ΔrG = RT ln(v_r/v_f) for an elementary step** (misconception box): follows from K = kf/kr
   (10.3) and ΔrG = RT ln(Q/K) (8.1) for an ideal dilute solution; I added it to answer "climbs
   uphill" precisely. Cut it if the editor finds it beyond the level.
5. **Shower analogy** for delayed negative feedback (one short paragraph): concrete and physical, my
   own wording.
6. **Waves**: annihilation of colliding fronts is hedged ("are thought to"); "a broken front curls
   at its free ends into a rotating spiral" is stated flat. No speeds, no wavelengths.
7. **"Stirring keeps a vial at one composition throughout"** is my explanation of why the stirred
   vial switches everywhere at once; the source states only that the unstirred vial showed temporal
   and spatial color variations.
8. **Delay before the first oscillation**: explained by the mechanism (the added 20 mmol L⁻¹ bromide
   must fall below the critical value); no time is given.
9. **The unstirred period is shorter**: reported as measured, no explanation.
10. "The best-studied chemical clock" is a consensus statement without a registry source.

## Notation (proposed for the chapter batch, `spec/notation.md` §9 format)

| Proposed | Meaning | Status |
| --- | --- | --- |
| [X], [Y], [A], [B] | scaled concentrations of the model species (Lotka–Volterra, Brusselator), species labels upright; P, D, E products | as the packet asks |
| k₁ … k₄ | rate constants "of the steps of this model" (each model separately) | as the packet asks |
| k_R2, k_R5 | forward constants of FKN steps R2, R5 (registry names R1–R6, R5a used unchanged) | as the packet asks |
| [Br⁻]_crit | critical bromide concentration | as the packet asks |
| Δt, [X]_n, t_n | Euler step and values after n steps (10.3's forms) | as the packet asks |
| BrO₂• | the radical, `\mathrm{BrO_2^{\bullet}}`, used throughout (table, text, practice item) | as the packet asks |
| v_f, v_r | rates of one elementary step in its forward and reverse directions (misconception box) | new, proposed |
| t_c | duration of one Lotka–Volterra cycle (Challenge on time averages only) | new, proposed |

No symbol is used for the conserved Lotka–Volterra quantity (V would collide with volume); it is
written out or called "the quantity". The period has no symbol in the text.

## Labels

`sec-ch11-oscillations`; `eq-ch11-osc-lv`, `eq-ch11-osc-bru`, `eq-ch11-osc-euler`,
`eq-ch11-osc-crit`; `fig-ch11-osc-cycles`, `fig-ch11-osc-euler`; `tab-ch11-osc-euler`,
`tab-ch11-osc-fkn`; `ex-ch11-osc-crit`; practice `prc-ch11-osc-net`, `-double`, `-lvsteady`,
`-euler`, `-threshold`, `-count`; challenges `chl-ch11-osc-lvconst`, `-lvaverage`, `-artifact`.

**References to Chapter 10, 11.1 and 11.2** (defined in the sandbox only as placeholder headings,
so they resolve there; check them after the merge): `sec-ch10-time`, `sec-ch10-sequence` (Euler
method, relaxation, K = kf/kr), `sec-ch10-mechanisms` (elementary steps, termolecular steps, chains),
`sec-ch10-arrhenius`, `sec-ch11-catalysis` (the word catalyst). No reference to 11.1. Forward
pointers: none outside the section.

## Where a runnable example would go (interactives pass)

After the paragraph that begins "A computer continues for thousands of steps" (subsection "A cycle
that forgets"), next to Figure 2 and Figure 1(b): a Brusselator stepper that lets a student change
[B] (across the threshold 1 + [A]² = 2), [A], the step Δt (to see the period converge and, for large
steps, the spike misplaced), and the starting point (to see every start join the same limit cycle),
with the time series and the phase plane side by side. A second, smaller one in the Lotka–Volterra
subsection could show the Euler artifact of Challenge `chl-ch11-osc-artifact` (cycles that spiral
outward as Δt grows).

## Images (proposal, not used)

No photograph was added: I did not verify a license on a file page. Candidates for the orchestrator:
photographs of target patterns and spiral waves in a thin BZ layer on Wikimedia Commons (several
exist; many are CC BY-SA, which is case by case and unmodified only), for the waves paragraph as a
`\figphoto`. The editor-in-chief may also have photographs of his own that he could release under
CC BY.

## Progress at shutdown (2026-11-13, 18:32)

**Written (all saved in the sandbox):** the section text `src/ch11_03.tex` (complete, about 3,960
words with captions; prose_stats 3,795 words, median 20, 2 colons, no real short openers), the compute
script `compute/ch11/ch11_03.py` (187 values; runs clean), both figures with PDF, SVG and CSV
(`ch11_03_cycles`, `ch11_03_euler`; rendered and inspected), six practice items and three challenges
(`src/ch11_03_practice.tex`), full solutions (`src/ch11_03_solutions.tex`), and this note. Nothing
of the content is left to write.

**Builds run and results:**
- Print (`build_print.ps1`, run that finished at about 18:05): PDF/UA-2 **PASS** (veraPDF:
  `PASS ...\sandboxes\s113\book_print.pdf ua2`), no undefined references; the log said "Label(s) may
  have changed" because I edited the source during that build. `tools/column_gaps.py` on pages
  175–181: 0 columns with a gap over 10 percent. Pages inspected by eye.
- HTML (second build, about 18:15): "Conversion complete: No obvious problems". Axe audit with the
  FILTER of the brief: 17 pages, 68 runs; **4 violations**, all `empty-table-header` on Ch11.S3 (the
  Euler table's header cells held only math); **320 px overflow** on Ch11.S3 (four wide display
  equations: eq-ch11-osc-lv, the conserved quantity, eq-ch11-osc-bru, eq-ch11-osc-euler) and on
  Chx1.Sx10 (the Chapter 11 solutions: two long inline sums and two wide displays).
- **Fixed in the source after that audit, not yet rebuilt or re-audited:** table headers now carry
  text ("Step $n$", "Time $t_n$", "X, $[\mathrm{X}]_n$", ...); the four displays are broken into
  shorter `align` lines; in the solutions, the net-step sum is rewritten in words with a two-line
  display, long inline chains are split at relation signs, and the two Challenge displays are two-line
  `align*`. The Brusselator figure's "start inside" label was also moved off the curve.
- The final print and HTML builds started at 18:28 were stopped for the shutdown (the print run had
  failed at once on a truncated `book_print.aux` left by an earlier stopped run; I deleted that aux
  file). `axe.min.js` was copied into `html/`; the stopped HTML build has since emptied that folder.

**Left to do after the restart:** (1) run `build_print.ps1` (keep the orchestrator's updated version)
and confirm PASS and no undefined references; (2) run the HTML build with the scratch copy
(`--timeout=2400`), copy `axe.min.js`, re-run the axe audit with the FILTER and confirm 0 violations
and no page wider than 320 px, then remove `axe.min.js`; (3) column_gaps on the section's new pages;
(4) final report.

## Final builds after the restart (2026-11-13, 21:50–22:55)

- Print (`build_print.ps1`, the orchestrator's updated version with the raised LuaTeX limits):
  veraPDF `PASS ...\sandboxes\s113\book_print.pdf ua2`; no undefined references and no "Label(s) may
  have changed" in the final log. `tools/column_gaps.py` on pages 174–181: 0 columns with a gap over
  10 percent.
- HTML (scratch copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No obvious
  problems" (the earlier MathParser warnings on the Euler display are gone).
- Axe (`audit_all.js` logic, FILTER `/^(Ch11\.S3|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, **0 violations, no page wider than 320 px**. `axe.min.js` removed afterward.
