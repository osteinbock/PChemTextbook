# Chapter 14 fix step: decisions on the checkers' flags

Chapter lead (Opus 5.5), 2026-11-22, sandbox `sandboxes/v2c14`. Flags: `ch14_science.json` (4), `ch14_numbers.json`
(2), `ch14_style.json` (20), `ch14_build.json` (6). Changelog and letter updated for every change below.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| S1 | accept | 15.2 matches waves at a wall with E < V, not at a step the electron can enter | "Section 15.2 shows how waves are matched at such an edge" |
| S2 | accept | in the degenerate case the kept state is known only if all systems started alike | "leaves each of them with the sharp value a_n and, when no other eigenfunction shares the eigenvalue, in the known wavefunction ψ_n"; the next sentence's odds are "set by the state that the first measurement left" |
| S3 | accept | e^{±ikx} need complex A, B | "two free constants, which may be complex" |
| S4 | accept | the area belongs to the density | "A density squeezed into a narrow region" (with ST8) |
| N1 | accept | the pass-8 note overstated the asserts | changelog note reworded: the Quick example plugs the printed P by design; 6830 agrees with full precision (6827) to three figures; script unchanged |
| N2 | accept | mixed v1 and v2 numbers | letter states once that item numbers are v1 and how they shift; new items marked "(v2)" |
| ST1 | accept | 46-word sentence | OS [090] clause made a sentence of its own |
| ST2 | accept | 45-word sentence | PC-299 addition made a sentence of its own |
| ST3 | accept | ambiguous "its", long sentence | two sentences; unit written $4.0\ \mathrm{nm^{-1}}$ as in Example 14.2 |
| ST4 | accept | edge conditions said twice in one paragraph pair | clause dropped from the OS [086] sentence |
| ST5 | accept | the operator was written out twice in three lines | "The Hamiltonian Ĥ is this recipe on its own, without the function it acts on: applied to a function, …" |
| ST6 | accept | the sentence broke the Answer's numeric thread | moved to the end of the Answer |
| ST7 | accept | a bound is not a fraction of a motion | "the lower bound set by confinement to a nanometer lies far below the thermal speed …" |
| ST8 | accept | answer about 75 words | shortened to about 60 words |
| ST9 | accept | pass 1 missed | "shows how to use them, and says what they mean" |
| ST10 | accept | pass 1 missed | P14.2(a), P14.4(a) (v2 numbers) |
| ST11 | accept | pass 1 missed | Fig. 14.2 caption "(dash-dot), and" |
| ST12 | accept | reader-facing text | Fig. 14.5 alt text "sin x, sin 2x, and their product" (`ch14_03.py`) |
| ST13 | accept | count was wrong | letter rewritten for OS [083] (see B1–B6: none of the joined displays stays joined) |
| ST14 | accept | wrong equation numbers | letter "After Eq. 14.4"; changelog OS [084] row "Eq. 14.3" |
| ST15 | accept | v2 numbers wrong for 14.3–14.4 in the changelog; letter used v1 numbers silently | changelog rows corrected (P14.20, P14.22, P14.23, P14.26); letter note on numbering (with N2) |
| ST16 | accept | serial commas, heading | two lists fixed; heading "Not raised by a reviewer, and the book-wide passes" |
| ST17 | accept | "hence" twice in four sentences | first one dropped |
| ST18 | accept | trailing participle | "and leaves the system in that part, normalized again" (also in Table 14.1 rule 4) |
| ST19 | accept | "a velocity sharper" misstates the bound | "a velocity defined more sharply than this" |
| ST20 | accept | "moves along x" still suggests directed motion | the triage wording: "Decide whether each of the following functions can be the wavefunction of an electron on the whole line …" |
| B1 | accept | one-line N chain 368 px at 320 px | two lines, broken at the second equals sign |
| B2 | accept | Eq. 14.9 on one line 334 px | v1 two-line form restored (equation unchanged from v1) |
| B3 | accept | Example 14.2's N 321 px in the box | v1 form restored |
| B4 | accept in part | one line 316 px; OS [083] objects only to the break before the plus sign | broken at the relation sign instead, as the flag proposes; letter tells OS that one line does not fit a phone |
| B5 | accept | C14.4(a) display 313 px | v1 form restored |
| B6 | accept | C14.5(c) display 341 px | v1 form restored |

Counts: science 4 accepted; numbers 2 accepted; style 20 accepted; build 5 accepted, 1 accepted in part. Rejected 0,
deferred 0.
