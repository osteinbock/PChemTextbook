# Editor log: Section 10.3 Reactions that run both ways or in sequence

Editor, 2026-11-13. Sandbox `sandboxes/s103`. Brief: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Files changed: `src/ch10_03.tex`,
`src/ch10_03_practice.tex`, `src/ch10_03_solutions.tex`, `compute/ch10/ch10_03.py` (and its
outputs `compute/out/ch10_03.tex`, `figures/ch10_03_*`); `opchem-print.sty` copied from `book/`
(captions at 9 pt) before the build. No registry entry, style file or build script changed.

## Science (science.json)

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The IUPAC preferred k_f and k_r for N2O4 come from relaxation rates split with literature equilibrium constants, so their ratio largely returns those constants | "Independent test" and "both directions measured" removed; the paragraph now says that relaxation experiments measure how fast the mixture returns to equilibrium, that a literature K inserted into Eq. eq-ch10-seq-k splits that rate, and that the comparison (kinetic K 1.2 times the thermochemical one) is a consistency check of the evaluated data, passed within the stated reliability (factors 2.5 and 2.0) |
| S2 | accept | k_alpha = 0.687 h-1 was computed by the paper's authors from K and the sum | The lactose paragraph now says the measurements give K and k_f + k_r, that Eq. eq-ch10-seq-k turns them into the two rate constants (Example), and that the reported k_f was computed that way, so recovering K from it would compare a number with itself; "in good agreement" and the k_f/k_r = 1.60 check removed |
| S3 | accept | Values oscillate (and dip below zero) for 1/k2 < dt < 2/k2; only beyond 2/k2 do the swings grow | Step-size paragraph rewritten: [B]_{n+1} = (1 − k2 dt)[B]_n + k1 dt [A]_n displayed; factor negative beyond 1/k2 (swings, at 17 h the second value is already −0.025, but they die out); below −1 once k2 dt > 2, i.e. dt > 2/k2 = 17.3 h, and the swings grow (20 h, six values) |
| S4 | accept | 90 percent of the concentration gap, not of the ratio | Lead: "covers 90% of the way to this equilibrium composition" |
| S5 | accept | Wrong pointer (same as Y1, P1) | "of \ref{prc-ch10-seq-tc}" |
| S6 | accept | ln 100 and ln 20 rounded to three figures moved the results | Logarithms printed to four figures (4.605, 2.996, 2.303) and the results computed from them: 99 percent in 4.12 h (was 4.13), P10.2(b) 2.68 h (was 2.69), P10.7 43.9 h (was 44.0); the script asserts agreement with the unrounded logarithms |

## Numbers (numbers.json)

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Printed terms must add to the printed result | Script forms each Euler [B] from the two products rounded as printed: [B]_2 = 0.04206 + 0.04029 − 0.01941 = 0.06294 (rows 3 and 4 unchanged, 0.07248 and 0.07599) |
| N2 | accept | Same point as S2 | See S2 |
| N3 | accept | K = K_c c°RT/p° carries mol L-1 when K_c does | Now K = (K_c/c°)(c°RT/p°) with c° = 1 mol L-1; R = 0.08314 L bar K-1 mol-1 and p° = 1 bar printed (new keys s103-n-RL, s103-cstd, s103-pstd), factor 24.8 computed from the printed R |
| N4 | accept, no change here | 10.3's 4.7 kJ mol-1 follows formatting §7; 8.1's 4.73 is Part I, which the 2026-11-13 decision converts in the maintenance pass | None |
| N5 | accept | The example skipped the step | Example prints k_f = 1.117 h-1 − 0.430 h-1 = 0.687 h-1; script computes k_f from the printed k_r and asserts it equals the source's k_alpha |
| N6 | accept | Long description said the points lie above the curve throughout | Long description: above while technetium-99m builds up, close in past the peak, and the 4 h points lie just below the curve from 44 h on (computed and asserted in the script); trimmed to about 155 words |

## Style (style.json)

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| Y1 | accept | Wrong pointer | See S5 |
| Y2 | accept | Term used before it is introduced | Lead: "This conversion, called mutarotation, runs backward as well" |
| Y3 | accept | 40-word sentence, "rates them reliable", ambiguous "1.2 times larger" | Rewritten with S1: "the kinetic value is 1.2 times the thermochemical one"; reliability in its own sentence ("considers"/"states", no pun) |
| Y4 | accept | Tangled phrase | "For so fast a reaction this relaxation is slow, not because the reaction is slow but rather because the ions are scarce, ..." |
| Y5 | accept | "The two fields" had no antecedent | "divides the work between thermodynamics and kinetics" |
| Y6 | accept | Per-unit-feeding caveat said three times | Box sentence shortened to "with the same timing whatever the fraction of decays that feed it"; first use in the text and "Most, but not all" in the box kept |
| Y7 | accept | Math note narrated the substitution the text performs | Math note 1 ends after "times a constant (Section 10.2)" |
| Y8 | accept | "Halves" overstated 4.8 against 2.5 percent; closing claim without a number | "roughly halves"; last sentence (methods with several slopes per step) deleted |
| Y9 | accept | Dangling participle | Replaced in the t_max derivation (P4) |
| Y10 | accept | Stranded one-sentence paragraph | Multi-step sentence moved to the end of the paragraph that derives Eq. eq-ch10-seq-k |
| Y11 | accept | "It holds" misreads | "At equilibrium the solution contains" |
| Y12 | accept | "1.596 molecules" | "settles at a β-to-α ratio of 1.596" (lead and P10.1) |
| Y13 | accept | Key idea needed "at a rate set by" | Key idea rewritten (with P14) |
| Y14 | reject | "Integrating rate equations step by step" is not near-identical to Levine's "Computer Integration of Rate Equations" (orchestrator's ruling) | Heading kept |
| Y15 | accept | Title fragment in a challenge | "The relaxation of water." deleted |
| Y16 | accept | Not idiomatic | "decays with first-order kinetics" |
| Y17 | accept | Odd noun use | "β is only slightly favored" |
| Y18 | accept | Comparison without its number | "about 14 times longer" (new key s103-p3-res) |
| Y19 | accept | Alt text 169 characters | Shortened to 145 characters (script asserts at most 150) |

## Pedagogy (pedagogy.json)

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Wrong pointer | See S5 |
| P2 | accept | The two-exponential solution was told without equations | Displays d[B]/dt + k2[B] = k1[A]_0 e^(−k1 t); explains why the trial carries e^(−k2 t) (B decaying alone, like u) and e^(−k1 t) (the source); writes the derivative of the trial, the cancellation of the Q terms, (k2 − k1)P e^(−k1 t), the matching at every time, and P + Q = 0 |
| P3 | accept | The A ⇌ B algebra was done in words | Displays d[A]/dt = k_r([A]_0 + [B]_0) − (k_f + k_r)[A] and the equilibrium condition, then the difference d[A]/dt = −(k_f + k_r)([A] − [A]_eq) before u is introduced |
| P4 | accept | Three logarithm steps without equation or rule | 90 percent: e^(−t/τ) = 1/10, ln e^x = x and ln(1/x) = −ln x, t = τ ln 10 = 0.895 h × 2.303; Example: −(k_f + k_r)t = ln 0.01 = −ln 100 by ln(1/x) = −ln x; t_max: derivative of Eq. eq-ch10-seq-b displayed, e^a/e^b = e^(a−b), ln e^x = x |
| P5 | accept | Stability limit asserted, not derived | See S3: the rearranged step displayed, the factor and k2 dt > 2 stated |
| P6 | accept | Four printed values did not show growth | Six values printed: 0.21, −0.11, 0.27, −0.25, 0.41, −0.48 (script asserts growth) |
| P7 | accept | Same as N1 | See N1 |
| P8 | accept | No practice item trains the trial exponential | New P10.3 `prc-ch10-seq-trial` (Math skill): rate equation of B for pure α at [A]_0, trial [B] = P + Q e^(−st), constants from matching constant and exponential terms and from t = 0, then [B] after 1.00 h for 0.100 mol L-1 (0.0414 mol L-1); full solution; seven practice items now |
| P9 | reject | The Worked example already splits K and k_f + k_r into the two rate constants, and the set is at seven items; one more item for the same split adds little | None |
| P10 | accept | f meant two things in the P10.6 solution | β fraction renamed x; the step is written as x_{n+1} = x_n + Δt f(x_n) with f(x) = k_f(1 − x) − k_r x, mapping onto Eq. eq-ch10-seq-euler |
| P11 | accept | The box cut the argument | Misconception moved after the N2O4 paragraphs, before the Worked example (different box types) |
| P12 | accept | Exponent rule unstated | "Because [H+][OH−] = K_w and the two concentrations are equal, each is K_w^(1/2) = 10^(−pK_w/2)" |
| P13 | accept | c° and R needed to reproduce 24.8 | See N3 |
| P14 | accept | Key idea over length and without conditions | "A reaction that runs both ways approaches equilibrium at a rate set by the sum of its rate constants, whose ratio is K; in a chain of first-order steps, the slowest sets the pace." (33 words, "about 30") |
| P15 | reject | Suggestion; the two-part items stay readable and the set is already at seven | None |

## Build (build.json)

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | Scientific notation split after × in print | Every \val{…-m}×10^{\val{…-e}} in the section, practice and solution files wrapped in braces (16 places; two were already braced) |
| B2 | defer | Book-level spacing of the prescribed `$a=b$ ${}=c$` split; not a section matter | None; question for the editor-in-chief |
| B3 | accept in part | Over-broken displays | [B]_{n+1} rejoined in the aligned form ([B]_{n+1} = [B]_n, then "+ Δt(…)" indented, the established form of Eqs. 4.x–6.x); [B]_2 on two lines instead of three. Eq. eq-ch10-seq-relax keeps three lines (lines 2 and 3 now indented alike): measured in the 320 px HTML, its two-line form needs about 250 px of math plus the 4 em equation-number column (about 70 px) against a 298 px text width, and its one-line form 356 px; the three-line layout with the left side alone is the form of Section 5.3's Eq. for Δ_rG°(T_2) |
| B4 | defer | Guessed row headers come from LaTeXML across the book | None; book-level question (postprocess_html.py) |
| B5 | accept | Alt text over 150 characters | See Y19 |
| B6 | accept | End markers clipped | `clip_on=False` on both Euler marker series; rendered and checked |
| B7 | defer | Decimal points tagged as operators in the print MathML, book-wide | None; book-level question (opchem-print.sty) |

## Orchestrator's points (all addressed)

N2O4 as a consistency check (S1); lactose k_f computed from K and the sum, said so, and k_f = 1.117 − 0.430 = 0.687 h-1 shown in the Example (S2, N5); Euler limit derived, 1/k2 to 2/k2 described (S3, P5); "90 percent of the way" (S4); \ref{prc-ch10-seq-tc} (S5); 0.06294 (N1); K = (K_c/c°)(c°RT/p°) (N3); growing swings (P6); two-exponential solution and A ⇌ B algebra written out (P2, P3); three logarithm rules named (P4); trial-exponential practice item (P8); logarithms not rounded to three figures before dividing (S6); long description (N6); mutarotation (Y2); the three phrases (Y3, Y4, Y5); scientific notation (B1); displays (B3); alt text (B5); clipped markers (B6); heading kept (Y14).

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 6 | 0 | 0 |
| Numbers | 6 | 0 | 0 |
| Style | 18 | 1 | 0 |
| Pedagogy | 13 | 2 | 0 |
| Build | 4 | 0 | 3 |

## Builds and checks (2026-11-13)

- Compute script: `python -I compute/ch10/ch10_03.py` runs cleanly, 233 values, all asserts pass; figures rebuilt and Figure 10.2 checked by eye (end markers whole).
- First HTML build at 320 px: the new display [B]_{n+1} = (1 − k2 Δt)[B]_n + k1 Δt [A]_n measured 333 px and widened Ch10.S3.html to 340 px. Fixed by setting it as two aligned lines ([B]_{n+1} = (1 − k2 Δt)[B]_n, then "+ k1 Δt [A]_n" indented), the same form as the chain's Euler step. Rebuilt both editions.
- Print (final build, after that fix): `PASS ...\sandboxes\s103\book_print.pdf ua2` (veraPDF, PDF/UA-2); no undefined references, no overfull boxes; section and items on printed pages 172–177 (P10.1–P10.7, C10.1–C10.3); `tools/column_gaps.py --pages 172-177`: 0 columns over 10 percent. Pages 172–175 read by eye: displays, braced scientific notation and the new derivations print as intended.
- HTML (LaTeXML with `--timeout=2400`, copy of `build_html.ps1` in the scratchpad): "Conversion complete: No obvious problems". Axe audit (FILTER `/^(Ch10\.S3|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 17 pages, 68 runs, 0 violations, no page wider than 320 px. Euler table numeric cells right-aligned; ⇌ is a MathML `<mo>⇌</mo>`. `axe.min.js` removed from `html/`.
- prose_stats: 3,175 words (target 3,200), median sentence 20 words, 0 short paragraph openers, 0.3 colons per 1,000 words.
