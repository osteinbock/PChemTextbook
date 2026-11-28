# Writer note: Section 10.3 Reactions that run both ways or in sequence

Writer, 2026-11-13. Sandbox `sandboxes/s103`. Files: `src/ch10_03.tex`, `src/ch10_03_practice.tex`,
`src/ch10_03_solutions.tex`, `compute/ch10/ch10_03.py` (writes `compute/out/ch10_03.tex`, 218 values),
`figures/ch10_03_relax.{pdf,svg,csv}`, `figures/ch10_03_chain.{pdf,svg,csv}`.

## Length

`tools/prose_stats.py`: 2,934 words of running text and boxes (equations, captions and the table
excluded), about 3,130 with the three captions; target 3,200 (2,560–3,840), so about 2 percent
below the target. Median sentence 20 words; 0 short paragraph openers; 1 colon (0.3 per 1,000);
no sentence over 40 words outside displays; "hence" once, "accordingly" once, "note that" once,
no "notice", "very" or "really". I stopped there: the outline's scope is covered, and the one
addition beyond the packet (the Euler stability paragraph, about 140 words) is there because 11.3
needs it, not to fill pages.

## Structure and boxes

Lead (lactose), then five unnumbered subsections: "The sum of the rate constants sets the approach"
(Eqs. `eq-ch10-seq-rev`, `-relax`, `-tau`; Math note 1; Figure `fig-ch10-seq-relax`), "The ratio of the
rate constants is the equilibrium constant" (`eq-ch10-seq-k`; lactose; Common misconception; N2O4;
Worked example `ex-ch10-seq-lactose`), "Fast equilibria followed after a temperature jump" (water),
"An intermediate that rises and falls" (`eq-ch10-seq-b`, `eq-ch10-seq-tmax`; rate-determining step;
In practice "The technetium generator"), "Integrating rate equations step by step" (Math note 2;
`eq-ch10-seq-euler`; Table `tab-ch10-seq-euler`; Figure `fig-ch10-seq-chain`). Boxes: misconception,
worked example, In practice, plus two Math notes; no two of a type adjacent. No forward pointer is
spent. Headings avoid the Atkins subsection names listed in the packet.

## Practice items and challenges

New forms used (`work/practice_challenges_conversion.md` exists): file `src/ch10_03_practice.tex`,
`\practicegroup{sec-ch10-sequence}`, six `\practiceitem{prc-ch10-seq-...}` (gibbs, beta, acid, tc,
euler, rds) and three `\challengeitem{chl-ch10-seq-...}` (water, equal, step). The text cites
`\ref{chl-ch10-seq-water}` for the linearization behind water's relaxation time. The chapter file
`src/ch10.tex` already inputs `ch10_03_practice` and `src/solutions.tex` already inputs
`ch10_03_solutions` under `\solutionschapter{10}`; nothing changed there.

## Registry check (work/ch10/flags_registry.json) and how the script handles it

- **N8** (82.2 percent is the direct branch only): not used anywhere. The chain is computed per unit
  of feeding, the In practice box says "Most, but not all, decays of molybdenum-99 produce
  technetium-99m" and "counted here as if every molybdenum decay produced it, which does not change
  the timing"; the figure caption and P10 item say the same. t_max does not depend on it.
- **N3** (NO2 dimerization half-life ignores the fast reverse): the recombination constant is used
  only in the ratio k_f/k_r; no second-order half-life of NO2 is printed.
- **N5** (Eigen locators): values and pages unaffected; I added no registry value.
- N1, N2, N4, N6, N7 concern other sections' keys.
- The Eigen time resolution (`relaxation_time_resolution_eigen`) is a field-jump measurement, not a
  temperature jump. The text says so: "With a sudden jump of the electric field in place of the
  temperature, relaxation times as short as about 50 ns have been measured."

## Numbers worth a second look

- N2O4: K_c = k_f/k_r = 7.3 × 10⁻³ mol L⁻¹ from the printed 4.4 × 10⁶ s⁻¹ and 6.0 × 10⁸ L mol⁻¹ s⁻¹;
  c°RT/p° = 24.8 at 298 K; K = 0.18 (two figures, as the rate constants carry). JANAF:
  Δ_rG° = 4.7 kJ mol⁻¹ from the dGf_298_g keys (printed to 0.1 kJ mol⁻¹ per the editor-in-chief's
  decision of 2026-11-13, formatting.md §7), and K = 0.15 at 298.15 K computed from that printed
  value (0.148 from the unrounded 4.729; the difference is irrelevant beside a factor of 2.5);
  ratio 1.2. P10.1's Δ_rG° of the mutarotation prints as −1.2 kJ mol⁻¹ by the same rule. The text states
  the evaluation's reliabilities as factors, 10^0.4 = 2.5 (dissociation) and 10^0.3 = 2.0
  (recombination), read from the registry conditions strings (the script asserts the strings).
  Section 8.1 prints its own K from ΔH and ΔS; my 0.148 is recomputed from the dGf keys, as the
  packet asks, and is not tied to 8.1's \val keys.
- Water: τ = 1/(k × 2.02 × 10⁻⁷ mol L⁻¹) = 35 μs (registry derive 35.3 μs). The script computes τ
  from the printed k and sum, not from a rounded 1/τ (which would give 36 μs). 1/τ = 2.8 × 10⁴ s⁻¹
  appears only in the C10 solution.
- Lactose: k_r = 1.117 − 0.687 = 0.430 h⁻¹; k_f/k_r = 1.60 against the measured 1.596 (with the
  candor clause that both come from one fit). τ = 0.895 h = 53.7 min; 90 percent in 2.06 h; 99
  percent in 4.13 h (ln 100 printed as 4.61, then divided).
- Generator: k_1 = 0.010514 h⁻¹ and k_2 = 0.11539 h⁻¹ (five figures, as the half-lives allow);
  t_max = 22.8 h; peak 0.0717 of the initial 99Mo; final ratio k_1/(k_2 − k_1) = 0.100; 6 h after a
  wash, 61 percent of the peak.
- Euler table (Δt = 4 h): each printed value is computed from the printed previous row (4 significant
  figures), so a reader who repeats the arithmetic gets the printed digits; the script asserts
  agreement with full-precision Euler to within rounding. Errors at 24 h: 4.8 percent (4 h), 2.5
  percent (2 h). The step-size paragraph (Δt = 20 h, factor 1 − k_2Δt = −1.31, values swinging
  0.21, −0.11, 0.27, −0.25; limit 2/k_2 = 17.3 h) is my addition, because Section 11.3 will run the
  Euler method on a stiffer system and the stability limit is the first thing a student meets.
- Misconception: total 0.100 mol L⁻¹ chosen and stated as illustrative.
- P3: pH 5.00 chosen (strong acid), τ = 0.71 μs. P4(b): hypothetical daughter half-life 2.00 h.
  C2: hypothetical chain with both half-lives equal to that of 99mTc.

## Notation (for the chapter batch, spec/notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| [J], [J]_0, [J]_eq | concentration of J; initial; at equilibrium (upright eq) | 10.3 (all Ch. 10) | proposed |
| k_f, k_r | forward and reverse rate constants of one reversible reaction (f = forward, not final or formation; initial values are written with subscript 0 in this section) | 10.3 | proposed |
| k_1, k_2 | rate constants of the two steps of A → B → C | 10.3 | proposed |
| τ | relaxation time 1/(k_f + k_r). notation.md §9 already proposes τ for a reduced temperature T/(1000 K) in Section 2.3; different part, never the same section, so allowed by §8 | 10.3 | proposed |
| t_max | time at which the intermediate peaks | 10.3 | proposed |
| K_c | equilibrium constant written with concentrations (already used in Section 8.1) | 8.1, 10.3 | proposed |
| u | deviation [A] − [A]_eq in the trial-exponential solution | 10.3 | proposed |
| s | constant in the trial exponential u = C e^(−st), found to be k_f + k_r (λ avoided: mean free path, Section 1.2) | 10.3 | proposed |
| C, P, Q | constants of a trial solution (C in u = C e^(−st); P, Q in [B] = P e^(−k₁t) + Q e^(−k₂t)); Q collides with the reaction quotient of Chapter 8 in name only, used in two sentences | 10.3 | proposed; the editor may prefer other letters |
| Δt, x_n | Euler step; value after n steps (italic n, an index); never h | 10.3 | proposed |
| x, y; f, g | generic concentrations and their rate functions in the general Euler step (Eq. eq-ch10-seq-euler), for 11.3 | 10.3 | proposed |
| x (C10 only) | small deviation in the linearization challenge; f in P10 solution is the β fraction | 10.3 | proposed |
| c° | standard concentration, 1 mol L⁻¹ (already used in Sections 7.5 and 8.1) | 7.5, 8.1 | proposed |

## Where a runnable Euler example would go (interactives pass)

In `src/ch10_03.tex`, subsection "Integrating rate equations step by step", directly after the
paragraph that introduces Table `tab-ch10-seq-euler` (the one ending "steps of a few hours track
well") and before the step-size paragraph. A runnable cell (or slider plot) would integrate the
99Mo → 99mTc → 99Tc chain with the Euler step and plot it against Eq. `eq-ch10-seq-b`, letting the
student change the step Δt (1 to 24 h, crossing the stability limit 2/k_2 = 17.3 h), the two
half-lives (or k_1 and k_2), and the end time; a second preset could run the lactose relaxation
(k_f, k_r). Static equivalent: Figure `fig-ch10-seq-chain`b and the step-size paragraph (the 20 h
swing). All physical values would come from a JSON written by `compute/ch10/ch10_03.py`.

## Uncertain or open

- Panel (b) of the chain figure runs to 48 h, not "the first day" of the packet, because t_max =
  22.8 h sits at the right edge of a 24 h panel; with 48 h the peak and the convergence of the Euler
  points past it are both visible. Panel (a) uses a logarithmic vertical axis so that the 7 percent
  peak of 99mTc is visible next to 99Mo and so that "follows its parent" shows as parallel lines;
  the caption says so.
- "Technetium-99m, the radionuclide most widely used in diagnostic imaging" is stated without a
  number and without a registry source (the packet allows this); the editor may want a source or
  may drop the clause. The statements that the generator is a shielded column, that a salt
  solution washes the technetium out, and that it is washed about once a day are standard and carry
  no number, but have no registry source either.
- The heavy-isotope label in the misconception is one clause with no example, as the packet asks.
- The text says the electrical discharge heats the solution "in a time short compared with the
  relaxation"; no instrument numbers exist in the registry (packet: "no T-jump instrument data").
- Section 8.1 already gives K = K_c c°RT/p° for N2O4; I cite it rather than re-derive it.

## Progress at shutdown (written 2026-11-13, 08:42 ET)

**Done.** Section, practice items, challenges, solutions, compute script, both figures (rendered
and checked by eye) and this note are complete and saved in `sandboxes/s103`. A print build of the
near-final text passed veraPDF (`PASS ... sandboxes\s103\book_print.pdf ua2`, 07:59), with no
undefined references; `tools/column_gaps.py --pages 175-179`: 0 columns over 10 percent. Pages
173–177 (printed numbers) and the solutions pages 207–208 were read by eye.

**Changed since that build.** (1) Three negative numbers in the Euler stability paragraph moved into
math mode (true minus signs). (2) The editor-in-chief's 0.1 kJ mol⁻¹ rule: N2O4 Δ_rG° now 4.7,
K = 0.15; P10.1 Δ_rG° now −1.2 kJ mol⁻¹. The compute script has been rerun; `compute/out/ch10_03.tex`
is current.

**Running at 08:42.** A print build (`build_print.ps1`, started about 08:30) and an HTML build. The
HTML build is the sandbox's `build_html.ps1` steps with LaTeXML's `--timeout=2400`
(script in my scratchpad), because the stock 600 s timeout failed twice under the load of parallel
builds; the build scripts themselves were not edited.

**Left.** Confirm the new print build passes veraPDF; confirm the HTML build completes and shows
4.7 kJ mol⁻¹ (it may have digested the old values, 4.729; if so, rebuild HTML); then the axe audit
(copy `tools/axe/axe.min.js` into `sandboxes/s103/html/`, FILTER
`/^(Ch10\.S3|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, remove axe.min.js afterward), the
320 px reflow check, right alignment of the Euler table's numeric cells in HTML, and a look at how
MathML reads ⇌, k_f + k_r and ⁹⁹ᵐTc. No axe run has been done yet.

**Update 09:12 ET.** The HTML build with the long timeout finished ("Conversion complete: No
obvious problems") and carries the new values (4.7 kJ mol⁻¹, K = 0.15). An axe audit of its 17
filtered pages (68 runs) is running in browser tab tab-115; `sandboxes/s103/html/axe.min.js` is
still in place and must be removed afterward. The HTML showed one semantic problem: LaTeXML put the
n = 0 row of the Euler table (0, 0, 1, 0, 0) into the table head as a second header row. I removed
that row from the source and said "starting from [A]_0 = 1 and [B]_0 = 0" in the caption instead
(the text already gives both). This source change postdates both builds: the print build started
about 08:30 (still running at 09:12, result in my scratchpad `print3.log`) and the HTML build
both lack it, so **both editions need one more build** (print, then HTML, which needed
LaTeXML's `--timeout=2400` under load), followed by the axe audit and the column-gap check on the
section's pages (175–179 in the last build).

**Axe result 09:13 ET** (build of 09:05, before the last two source edits): 17 pages, 68 runs.
Violations: `empty-table-header (3)` on Ch10.S3.html at both widths, details closed and open,
almost surely the three Euler-table header cells that held only math ($n$, $[A]_n$, $[B]_n$). I
changed the headers to "Step n", "[A]_n, Euler", "[B]_n, Euler" in the source (not yet built).
Reflow: Ch10.S3.html and Chx1.Sx10.html (the Chapter 10 solutions page) are wider than 320 px;
not yet traced. Candidates: an inline equation chain in the text or the solutions too long to
wrap (for example the [B]_2 sum, the t_max fraction, or the long inline products in the P10.4 and
P10.5 solutions), or the five-column table. `axe.min.js` has been removed from `html/`.
**Left for the restart:** rebuild print and HTML, rerun axe (expect 0 after the header fix), find
and split the 320 px overflows, check veraPDF and the column gaps again. The 08:30 print build had
not reported by 09:13.

**09:16 ET.** The 320 px overflows were traced in the 09:05 HTML and fixed in the source (not yet
built): Eq. eq-ch10-seq-relax (329 px) now breaks into three lines with the equals sign on the
second; the inline chain for the β fraction in Example ex-ch10-seq-lactose is split at its relation
signs; in the solutions, the f_2 sum (P10.5) and the (1 − y)^n chain (C10.3) are split the same
way. Restart: rebuild print and HTML, rerun axe and the 320 px check, veraPDF and column gaps.
(The overflow scan listed only the first eight overflowing elements per page, so the rerun of the
320 px check after the rebuild is needed; more inline chains may need splitting.)

**09:20 ET, last entry before shutdown.** The print build started about 08:30 still had not
reported at 09:19 (log: my scratchpad `s103/print3.log`); its passes may mix pre- and post-edit
source, so do not trust its PDF. The last trustworthy print result is the 07:59 PASS. All source,
practice, solution, compute and note files are saved.

**09:21 ET.** The 08:30 print build finished: `PASS ...\sandboxes\s103\book_print.pdf ua2`. Its
later LaTeX passes may have read the post-09:10 source edits, so the PDF is not a clean record of
the final source; one more print build is still needed.

**Finishing run (2026-11-13, 10:15–11:47 ET, separate agent; no rewriting).** Deleted the stale
`book_print.aux`, `.toc` and `.idx` (no `.out` existed); `python -I ch10\ch10_03.py` from
`compute` runs cleanly (218 values; the Euler table matches the full Euler run); figures rebuilt.
First print build: `PASS ...\sandboxes\s103\book_print.pdf ua2`, no undefined references, 0
columns over 10 percent on pages 173–179. First HTML build (LaTeXML `--timeout=2400`, copy of
`build_html.ps1` in a scratchpad): "No obvious problems", 4.7 kJ mol⁻¹ present. Axe audit
(`audit_all.js`, the FILTER above): 17 pages, 68 runs, 0 violations (the header fix worked), but
Ch10.S3.html and Chx1.Sx10.html still wider than 320 px. A scan of every element (not just the
first eight) found three causes: the align block of Euler updates for the chain (357 px, the
[B]_{n+1} line), the [B]_2 display (419 px), and the inline chain ½ exp[…] ≈ ½[…] in the C10.3
solution (324 px). Fixes: [B]_{n+1} alone on one line and "= …" indented below it; [B]_2 alone,
then "= sum" and "= 0.06293" on two indented lines; the inline chain split before ≈ with
`${}\approx…$`, as the writer did for (1 − y)^n. Rebuilt both editions: print `PASS ... ua2`, no
undefined references, 0 column gaps on pages 173–179 and 179–240; HTML "No obvious problems";
axe 17 pages, 68 runs, 0 violations, no page wider than 320 px (widest math 311 px on Ch10.S3,
317 px on Chx1.Sx10; no element past 320 px). `axe.min.js` removed from `html/`. Not done here
(not shown by the builds or the audit): right alignment of the Euler table's numeric cells in
HTML, and how MathML reads ⇌, k_f + k_r and ⁹⁹ᵐTc; the new display breaks were not read by eye
in the PDF.
