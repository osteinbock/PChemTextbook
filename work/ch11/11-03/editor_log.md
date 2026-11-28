# Editor log: Section 11.3 Oscillating reactions

Editor, 2026-11-13. Brief: `work/prompts/editor_common_v4.md` plus the orchestrator's root points.
Files edited in `sandboxes/s113`: `src/ch11_03.tex`, `src/ch11_03_practice.tex`,
`src/ch11_03_solutions.tex`, `compute/ch11/ch11_03.py` (and its outputs `compute/out/ch11_03.tex`,
`figures/ch11_03_cycles.{pdf,svg,csv}`, `figures/ch11_03_euler.*`). No registry edit.

## Root fixes (several checkers, one cause)

| Root | Flags | What changed |
| --- | --- | --- |
| Elementary steps | sci S1, S2 | Worked example Method: R2 and R5 have the mechanism's rate laws, first order in each species on the left (H⁺ included), fitted to kinetic data, not read from the equations as for an elementary step. Brusselator: "constructed to show how oscillations arise, not taken from any real reaction, and judged by what it shows rather than by whether its steps could occur as written" (no molecularity argument). Lotka–Volterra and Brusselator steps are "taken to be elementary" as model steps. Critical-bromide result unchanged |
| Misconception opener | style S1, ped G1, sci S16 | "It is tempting to think that …" (11.1's box opens with "Some/Many students", so the chapter varies) |
| History and sources | sci S3, style S9, S10, sci S15, style S11, sci S14 | Names Field, Kőrös, Noyes removed: "is known as the FKN mechanism" (FKN kept as a label; the orchestrator can add a `history` entry and the names at the merge). "As in the table of current rate constants" and the caption's "evaluated table" replaced by "inorganic steps numbered R1 to R6"; caption "its inorganic steps R1 to R6". Waves: "Two fronts that meet therefore annihilate" (flat); "curls at each free end …, so a broken front gives a pair of spirals turning in opposite directions" |
| Steps a weak student needs | ped G2–G7, G8, sci S10 | Q/K = v_r/v_f shown for A ⇌ B (rates, K = k_f/k_r, Q, ratio, log of a ratio below 1); why the Lotka–Volterra curves close (minimum at the steady state, contour lines of a bowl); 2π clause cut, the two periods now make the point that the period depends on the start; a walk once around the inner loop of Figure 11.1a (counterclockwise, [Y] peaks a quarter turn after [X]); Brusselator unscaled rate equations with the bookkeeping of the autocatalytic step, then the scaling (time unit 1/k4, concentration unit (k4/k2)^1/2; k1 and k3 move into the scaled [A] and [B]); why equal R2 and R5 rates are a switch (each R5 event with R5a and twice R6 gains one HBrO2, each R2 event removes one); new Practice item prc-ch11-osc-phase (direction of the limit cycle, where the spike lies) |
| Numbers | num N1–N5, sci S11, S12 | LV practice terms to four decimals (both sums −0.3712); bromate ratio from k_R2/k_R5 (now 7 × 10⁴); Euler table stepped with its printed values, rates of each row from that row (row 3 now −1.8281, 1.8863; other rows unchanged); 3 mL read from the registry conditions string with an assertion; s113-yt-bro3 set to 38.5 (unused keys left) |
| Build | build B1–B4, sci S4 | FKN table reactions split at ⇌ (and the net step's words taken out of math) so cells wrap at 320 px; Figure 11.1 long description gives panel (b)'s direction (clockwise), shape and the outside start moving inward, and says the panel (a) rows carry no time; CSV: curve name first (row header), panel (a) time cells "none"; "steady state" label removed from panel (a) (no room inside the inner cycle; the caption says filled circles mark the steady states); "After a first excursion" replaced by what Figure 11.2a shows (the start lies close to the cycle, [X] drops immediately) |
| R4 and the second law | sci S5, S6 | "Apart from its disproportionation (R4), whose rate grows with the square of its concentration and which therefore matters only when HBrO2 is plentiful, it has two possible fates"; the batch "eventually winds down, because its G keeps falling until the mixture reaches equilibrium, where oscillations cannot occur" |

## Every flag

### Science (16: 16 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | R2, R5 are three-body steps; 10.5 calls such steps rare | Method sentence rewritten (rate laws of the mechanism, fitted) |
| S2 | accept | molecularity argument would also rule out FKN | Brusselator judged as a model by what it shows |
| S3 | accept | no `history` entry; editors do not edit the registry | names removed; history entry left to the orchestrator |
| S4 | accept | Figure 11.2a shows no first excursion | sentence says the start lies close to the cycle |
| S5 | accept | R4 is a third fate | clause on R4 added |
| S6 | accept | ties the end to the second law | clause in the first subsection |
| S7 | accept | "undoes" suggests reversal | "a slower process that removes that product again" |
| S8 | accept | period also depends on the rate constants | "not on the rate constants alone" |
| S9 | accept | unsourced as a measured fact | worded as what a model of a chemical clock must do (both places) |
| S10 | accept | two units set two constants | scaling paragraph rewritten |
| S11 | accept | only [X] differs in the third decimal | "the Euler value of [X]" |
| S12 | accept | double rounding | ratio from k_R2/k_R5, 7 × 10⁴ |
| S13 | accept | R1 only forms Br2 | "bromine forms (it then brominates malonic acid)" |
| S14 | accept | each free end gives a spiral | pair of counter-rotating spirals |
| S15 | accept | observation, not hypothesis | stated flat |
| S16 | accept | "Many students" ruled out | "It is tempting to think that" |

### Numbers (5: 5 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | sum of three-decimal terms gave −0.372 | terms to four decimals, sums −0.3712, asserted equal and against the exact value |
| N2 | accept | double rounding | ratio from k_R2/k_R5 |
| N3 | accept | row 3 rates not from the printed row | table stepped with printed values; assertion that the values match the unrounded run |
| N4 | accept | 3 mL typed | read from the registry conditions string by regex, asserted |
| N5 | accept (in part) | the brief lets unused keys stay | s113-yt-bro3 = 38.5 (exact halving); other unused keys kept |

### Style (23: 22 accepted, 0 rejected, 0 deferred, 1 accepted in part)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | rule of 2026-11-13 | opener changed |
| S2 | accept | three-word punch | "In fact the reactants are used up steadily, …" |
| S3 | accept | "either" dangled | "While the second law permits such oscillations, it does not require them, …" |
| S4 | accept | chain of short clauses | turn explained once, in the walk around Figure 11.1a |
| S5 | accept | four stacked clauses | split into two sentences |
| S6 | accept | seven values in one sentence | recipe in two sentences |
| S7 | accept | "thus" did not follow | "It is not merely an indicator, however, but …" |
| S8 | accept | said twice | "Because its reactants are slowly consumed, a closed batch … eventually stops oscillating." |
| S9 | accept | no history entry | names removed |
| S10 | accept | points to a table not in the book | text and caption point to R1–R6 of Table 11.x |
| S11 | accept | hedge on an observation | stated flat |
| S12 | accept | "spreads" twice | "diffuses into the next" |
| S13 | accept | ambiguous "at once" | "and at once removes the HBrO2 so formed" |
| S14 | accept | one term | "The term … makes" |
| S15 | accept | "amount" is n | "twice the concentration in this section's recipe" |
| S16 | accept | trailing clause | solution sentence reordered |
| S17 | accept | guards a listed misreading | "Notice that bromate itself …" |
| S18 | accept | stilted, repeated | merged with sci S9 |
| S19 | accept in part | tic | "in turn" cut at the catalysts and the waves; "at once" cut in the waves and the Euler paragraph; the rest kept |
| S20 | accept | G attached to the reaction | key idea: "A reacting mixture can cycle … while its Gibbs energy only falls" |
| S21 | accept | odd words | "the hot water arrives"; "The person under it" |
| S22 | accept | ambiguous | "times as much" (both places) |
| S23 | accept | hard to parse; "undoes" | merged with sci S7 |

### Pedagogy (18: 17 accepted, 1 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| G1 | accept | rule | opener changed |
| G2 | accept | skipped step | Q/K = v_r/v_f shown for A ⇌ B, with the logarithm of a ratio below 1 |
| G3 | accept | closure not shown | bowl clause |
| G4 | accept | 2π unexplained | cut; periods now show dependence on the start |
| G5 | accept | no walk around a loop | new paragraph after the figure reference |
| G6 | accept | unscaled equations missing | unscaled equations and the bookkeeping, then the scaling |
| G7 | accept | why a switch | net-gain argument in the Worked example, replacing the old above/below sentence |
| G8 | accept | no phase-plane item | new prc-ch11-osc-phase with solution (values s113-pp-*) |
| G9 | accept | doubling time step | one sentence |
| G10 | accept | [Y] = [B]/[A] step | one sentence |
| G11 | accept | "nonlinear" unexplained | clause added |
| G12 | accept | "isolated" unexplained | "with no other closed curve beside it" |
| G13 | accept | rule is 10.3's | sentence cites 10.3 (not as an opener) |
| G14 | accept | opposite roles of Y and bromide | "same timing …, although bromide blocks the autocatalysis where Y feeds it" |
| G15 | accept | G of the mixture | merged with style S20 |
| G16 | accept | Your turn and item overlapped | item now also asks how far the added bromide must fall (1 × 10⁴) |
| G17 | reject | optional; the set now has seven items and the doubling time is worked in the text (G9) | none |
| G18 | accept | bromide not yet introduced as cycling | "bromide is used up and released again in every cycle" |

### Build (4: 4 accepted, 0 rejected, 0 deferred)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | table did not reflow | reactions split at the arrow; net step's words out of math |
| B2 | accept | panel (b) direction missing | long description rewritten (about 150 words) |
| B3 | accept | row header was the panel | curve first; time "none" for level curves, explained in the long description |
| B4 | accept | cramped label | label removed; caption carries it |

## Builds and checks (2026-11-13/14)

- Compute script rerun (194 values, all asserts pass); `build_figures.ps1` clean; every `\val` key
  used in the three section files is defined.
- First round: print PDF/UA-2 PASS; HTML "No obvious problems"; axe 0 violations, but
  Chx1.Sx10 (Chapter 11 solutions) wider than 320 px (the new four-decimal sums) and the FKN table
  still 352 px in its 283 px scroll box. Fix-up round: the sums split at signs; the table's
  reactions split at every + as well as the arrow.
- Final: veraPDF `PASS …\sandboxes\s113\book_print.pdf ua2`, no undefined references;
  `column_gaps.py` pages 173–180: 0 columns over 10 percent; HTML "Conversion complete: No obvious
  problems"; axe (FILTER of the brief) 17 pages, 68 runs, 0 violations, no page wider than 320 px.
  The FKN table is now 292 px in a 283 px scroll box (was 576 in 298): 9 px of sideways scroll
  remain, set by the "Process" column; rows wrap.
- prose_stats: 4,269 words (target 4,000, band 3,200–4,800), median 21, 2 colons (0.5 per 1k),
  short openers 2 (both table artifacts).

## For the orchestrator

- **History entry:** Field, Kőrös and Noyes (J. Am. Chem. Soc. 94, 8649 (1972), cerium-catalyzed
  reaction; Field's 2007 Scholarpedia article states it) need a registry `history` entry before the
  names return to the text ("is known as the FKN mechanism" is the place).
- No forward pointers outside the section. No heading renamed (none matches a commercial heading
  that the checkers named).
