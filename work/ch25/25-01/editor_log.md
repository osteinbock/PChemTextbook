# Editor log: Section 25.1 The Boltzmann distribution

Editor agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s251`. Prompt:
`work/prompts/part5_checks/25.1_editor.md` with `editor_common_v4.md` and `writer_part5_2026-11-15.md`.
Files changed: `src/ch25_01.tex`, `src/ch25_01_practice.tex`, `src/ch25_01_solutions.tex`,
`compute/ch25/ch25_01.py` (and its outputs). Root points of the orchestrator fixed once at the cause.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | 11.1's factor is a fraction of collisions above a threshold, not a one-state population (root point) | "has the form of e^(−βε_i), with a molar energy over RT in place of ε_i/k_BT; there it is not the population of one state, however, but rather the fraction of collisions whose energy along the line of centers exceeds a threshold" |
| S2 | accept | Eq. 25.1 counts microstates only for single-state levels (root point: say so where it is written) | Sentence after the 0! = 1 line: the count equals the number of microstates when each level is a single state, as on an oscillator's ladder |
| S3 | accept | Real imprecision in the reason for assumption (2) | "the temperature would change while they give up the step, so the factor would no longer be a single exponential of the step" |
| S4 | accept | The ratio needs collisional equilibrium, which thin interstellar gas may lack | P25.4 (carbon): "in a dense interstellar cloud, where collisions keep the levels in equilibrium at the gas temperature" |
| N1 | accept | Printed fractions did not follow from printed inputs (root point) | x printed as 0.3636, sum as 1.5714 (script: sig 4 and 5); assert that each printed fraction follows from them |
| N2 | accept | Predicted populations must follow from printed values (root point) | Predictions computed from the printed x and sum with sig(); text prints 700/1.5714 = 445.5 and the largest difference (1.5, the ground level, asserted) |
| N3 | accept | Same comparison as 7.2 must print as 7.2 does (root point) | P25.1 logs to one decimal (363.7, 360.5), percent at one figure (two where the leading digit is 1): 14%, 0.9%, 0.07%; asserted against s72-st-* |
| N4 | accept | "several times the gap" is wrong (root point) | P25.4(b) solution: ratio passes 1 where 23.63 K/T = ln 3 = 1.099, above 21.5 K, when k_BT is about 0.91 of the gap (script keys, asserted) |
| N5 | accept | Long description axis range matched neither limit nor ticks (root point: 138.6) | fig2-long prints the y limit from the same factor as set_ylim (YLIM_F2 = 1.32): 0 to 138.6 |
| N6 | accept | Literals in alt/long texts would not follow the model constants | Strings built from WE_N, WE_Q, len(we), NARROW_N, axis limits; fractions rounded with sig() |
| N7 | accept | Hand-typed 3 | key s251-p6-fact3-2 |
| ST1 | accept | British spelling (root point) | Sentence rewritten in the Stirling steps; "cancel" only |
| ST2 | accept | Misplaced modifier in the grave caption (root point) | "log means the natural logarithm, as was usual in Boltzmann's time; this book writes it ln" |
| ST3 | accept | Term defined inside a compound subject | "…because the configuration with the largest weight and the configurations close to it hold nearly all the microstates. That configuration is the most probable configuration, and …" |
| ST4 | accept (reworded) | Long insertion between subject and verb; suggested fix opened a sentence with a cross-reference | "In Section 4.1 we stated that … exactly as 1/T, and this division by e per k_BT is what that statement means in terms of counts" (the 1/T reading kept, not "proves") |
| ST5 | accept | Dense run of numbers | Fractions: f0 and f1 only; 700-molecule check: ground level against the prediction, the largest difference, and "in good agreement with the distribution" |
| ST6 | accept | Four "By …" openers in the Derivation | Assumptions cited in parentheses inside full sentences (rewritten with ST18) |
| ST7 | accept | "hence" never used | Two "therefore" → "hence" (Stirling paragraph; the kinds of levels) |
| ST8 | accept (reworded) | Dangling "Turned into a count"; suggested fix opened with a cross-reference | "The steps of Derivation 25.1 turn this factor into the ratio of two populations," |
| ST9 | accept | Heading symbol upright (root point) | `\texorpdfstring{$1/T$}{1/T}` |
| ST10 | accept | Key idea: "the one" referred to "ways"; "with energy" missing | Key idea reworded as suggested (substance unchanged) |
| ST11 | accept | Imperatives to the reader | "the microstates whose ground population falls short of … by 1% …"; "We take the evenly spaced ladder …" |
| ST12 | accept | Populations ran into the sentence's commas | Parentheses around (2, 1), (4, 2, 1), the Your turn answer and the P25.2 answer |
| ST13 | accept | Faces as words and digits | Faces as digits from the script (s251-dice-f1, s251-dice-faces) |
| ST14 | accept | Bold term away from its definition | \term{configuration} in the subsection's first sentence; later "specifies the configuration" |
| ST15 | accept | Overstatement | "recurs throughout statistical mechanics" |
| ST16 | accept | Levels do not exchange energy | "rotating molecules and atoms with several electronic levels" |
| ST17 | accept | 46-word sentence | Split as suggested |
| ST18 | accept | P_i not approved (root point) | Derivation now works with N_i/N for levels of one state each, then g_i; P_i gone |
| ST19 | accept | Hand-typed computed numbers (root point) | P25.7 3!/2!, P25.4 "3 times as many states", "3 states to the 1 of J = 0", text "6 molecules … 4 molecules" all through \val |
| P1 | accept | The bridge must map the winning sum onto the winning populations, and W name one count (root point) | Dice: "multiplicity" (no W); bridge: fixed energy = keeping one sum; the populations play the role of the sum; their W decides which set wins |
| P2 | accept | Factorial not recalled in Ch. 25 (root point) | N! = 1 × 2 × ⋯ × N in the counting sentence |
| P3 | accept | Log rules not named in the Stirling steps (root point) | Both log rules named; the mixing count of 7.2 cited; first line before cancelling and the −N Σ (N_i/N) ln(N_i/N) line added; "Because W = e^(ln W)" |
| P4 | accept | Repeats 22.2's misconception (root point) | One sentence citing 22.2 |
| P5 | reject | The packet prescribes the statement and the reply; the new point (T of the surroundings, fractions of time) is already there and 1.2 is cited | none |
| P6 | accept (lighter fix) | Real risk of an apparent contradiction with the dominance message | One sentence in the P25.7(c) solution: the single most probable configuration loses share too; what grows is the share near it (Figure 25.2). No new numbers |
| P7 | accept | No item on the step from an entropy change to a factor on the surroundings' count (root point) | New P25.3 `prc-ch25-bol-solvent`: solute in water at 298 K takes 2.00 × 10⁻²⁰ J (chosen); ΔS_sur, the factor on W, and the population ratio; script keys s251-p7-*, k_B asserted against 22.1 |
| P8 | accept in part | C25.1(c) asked for what the text prints; P25.5(c) is the packet's limiting-case item | C25.1(c) and its answer removed; P25.5(c) kept |
| P9 | reject | The packet places the Math note in the Derivation; the main text now gives W = e^(ln W) where it needs it (P3), and repeating the note would say it twice | none |
| P10 | accept | Claim without a number | Stirling's error at N = 7 (22%) added |
| P11 | accept | Dotted line not explained where the figure prints | Caption: "the fraction that the Boltzmann distribution, Eq. 25.4, gives at the same energy" |
| P12 | accept | The temperature was taken on trust | Clause: the temperature at which the fractions, each times its number of quanta, add up to 4 quanta per 7 molecules |
| P13 | accept | Same as ST9 | as ST9 |
| P14 | reject | The packet proposed this (Math skill) item; N3 already ties it to 7.2 | none |
| B1 | accept | Same as ST9 | as ST9 |
| B2 | accept | Unbreakable inline chain | Split at the relation sign |
| B3 | accept in part | Figure 25.1: the orchestrator chose the axis limit (138.6), now computed; Figure 25.2's 0 to 1.1 already states the limit, consistent with 25.1 | as N5 |

Counts: science 4 accepted, 0 rejected, 0 deferred; numbers 7/0/0; style 19/0/0; pedagogy 11 accepted
(two in part or with a lighter fix), 3 rejected, 0 deferred; build 3/0/0. No heading renamed.
Practice items now P25.1–P25.7 (the new solvent item is P25.3, so carbon is P25.4, the limit P25.5,
the laser P25.6, the dice P25.7); Challenges C25.1–C25.2.
