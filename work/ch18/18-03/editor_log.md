# Editor log: Section 18.3 The Pauli principle and the order of filling

Editor agent (claude-opus-5-5), prompt `work/prompts/editor_common_v4.md` plus the orchestrator's
root points, 2026-11-15. Sandbox `sandboxes/s183`. Files changed: `src/ch18_03.tex`,
`src/ch18_03_practice.tex`, `src/ch18_03_solutions.tex`, `compute/ch18/ch18_03.py` (and its outputs
`compute/out/ch18_03.tex`, `figures/ch18_03_ie.{pdf,svg,csv}`). No registry entry added or changed.
Heading renames: none (no subsection heading is near a commercial one).

## Science (14: 14 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | 4.1 labels its molecules so they can be followed; swapping across halves is a new microstate there | Analogy turned into a contrast: "Unlike the molecules A to D of Section 4.1, which we labeled so that we could follow them, electrons carry no labels, and swapping two of them produces nothing …" |
| S2 | accept | 14.2 teaches that any factor of modulus 1 leaves the density unchanged | "Equal squared moduli allow … a factor of modulus 1 (14.2). Swapping the labels twice restores the original function, so this factor squared is 1, and either …" |
| S3 | accept | As defined, Ga had 13 and Br 17 valence electrons | "The electrons outside the last noble-gas core, apart from a filled d subshell, are the valence electrons." |
| S4 | accept | Ethane, hydrazine, H2O2 and F2 have like-atom single bonds | "Across a period the molecules X2 are held together by bonds of different order, a triple bond in N2 and a double bond in O2, so they give no comparable series." |
| S5 | accept | Relativity explains the liquid at room temperature, not the 458 K gap (say less) | Zinc dropped (key `s183-mp-zn` removed); "… and of why mercury, which melts at 234.3 K, is a liquid at room temperature." |
| S6 | accept | The energy stands because the Hamiltonian has no spin terms | "The Hamiltonian of that section contains no spin, and the spin part is normalized, so the energy estimates made there stand unchanged." Symmetry moved to the next paragraph, where antisymmetry is placed in the spin part |
| S7 | accept | Orthonormality is defined in 14.3 | Cites `sec-ch14-operators`; the splitting step added (see P4) |
| S8 | accept | 4s below 3d holds for K and Ca | "At the start of the fourth period, in potassium and calcium, the 4s orbital penetrates the argon core deeply and falls below 3d." |
| S9 | accept | The speed estimate is 17.3's rms speed, not 17.1 | "the root-mean-square speed of a 1s electron, c/137 in hydrogen (Section 17.3), grows with the nuclear charge to a typical speed of about v/c ≈ Z/137" |
| S10 | accept | Ground-state lithium already has such a pair | P18.3: "In a lithium atom in its ground state, two of the three electrons occupy …" |
| S11 | accept | False for the M_S = 0 triplet (same as P1) | "Electrons whose spin part is antisymmetric are not kept apart in this way." The three symmetric spin parts are listed (P15) |
| S12 | accept | Period 1 has no p subshell | "(in the first period, when 1s is full)" |
| S13 | accept | Krypton has no following alkali metal in the figure | Long description: "Each of the first three drops to an alkali metal" |
| S14 | accept | notation.md §1 | `\boldsymbol{r}` → `\vect{r}` (five times, P18.3 solution) |

## Numbers (5: 5 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept (in part) | Two decimals carry this section's 36-element trend; nothing needs three | Kept two decimals, no remark in the text; C18.2 no longer recomputes 18.2's lithium Z_eff (P10). Chapter-wide precision is left to the chapter reader |
| N2 | accept | The numbered Eq. 18.3 held only the space part | Eq. 18.3 is one numbered `equation` holding the whole product in a two-line `gathered` block: ψ1s(1)ψ1s(2) on line 1, × (1/√2) times the 2 × 2 determinant of α and β on line 2, followed by "in which the determinant of the spin functions is α(1)β(2) − β(1)α(2) by the Math note"; the sentence before it names ψ(1, 2) ("taking it out writes ψ(1, 2) as a space part times a spin part"). Tried and measured first: "ψ(1, 2) = …" with the bracketed spin part on two lines overflowed at 320 px (the equation-number column leaves about 194 px in the Worked example box; the lines were 196 and 250 px; page 360 px wide); splitting the bracket with `\left[ … \right.` gave two LaTeXML MathParser warnings. The determinant form is narrow and parses |
| N3 | accept | 17.1 and 18.2 print 13.6057 eV | `s183-c2-half-eh` = sig(E_h/2, 6) = 13.6057; C18.2 writes hcR∞ = E_h/2 = 13.6057 eV as 18.2 does; ratios unchanged |
| N4 | accept | Shared sig(); typed counts | `dp()` now wraps the shared `sig()`; parallel-spin counts of Cr derived from the configurations (`unpaired()`, asserted 6 and 4) |
| N5 | accept | Hydrogen's value is calculated | Caption: "measured except for hydrogen's, which is calculated"; long description the same |

## Style (28: 27 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| St1–St3 | accept | notation.md §1 | `\vect{r}` (with S14, B1, P18) |
| St4 | accept | "A factor of 14.0 less" | "…; the ion's electron needs 14.0 times as much." |
| St5 | accept | odd word | "more tightly still" |
| St6 | accept (variant) | The clause announced the section | Clause cut; the sentence ends at "a postulate about identical particles." |
| St7 | accept | "obvious" | "a natural first guess" |
| St8 | accept | anthropomorphic | "It also gives each labeled electron a definite spin, …" |
| St9 | accept | two ideas in one paragraph | New paragraph at "An atom with N electrons …" |
| St10 | accept | numbered box by name | `Example~\ref{ex-ch18-pau-helium}` |
| St11 | accept | "simply" | "or the Pauli principle for short" |
| St12 | accept | Puzzle answer split across a break | Shell paragraph ends at "18 for n = 3"; the next opens "The puzzle of lithium now resolves itself, because its first two electrons fill 1s …" and carries the whole answer (one sentence, so no short opener) |
| St10 note | | | The opener became "The zero of Example 18.1 is not special to helium but holds in every atom." (prose_stats counted the shorter form as a short opener) |
| St13 | accept | "move" after "no trajectories" | "are found relative to each other" |
| St14 | accept | "The safe summary" | "Either way, electrons with parallel spins keep apart, and the energy is lower." |
| St15 | reject | The packet asks for this hedge; the proposed wording is no more attributed | none |
| St16 | accept | "usual" six times | Kept "usually" and "The usual picture" (exchange); O dip "probably held less tightly"; 3d hedge dropped; sizes "This growth evidently outpaces …"; the sixth went with the IE sentence (P7) |
| St17 | accept | Oxygen's pairing said twice | Sentence in the Hund paragraph deleted; kept at the dip |
| St18 | accept | "follow" | "are added from scandium …" |
| St19 | accept | nested appositives, digits under ten | Semicolons; "two", "eight" printed as words from the script (`WORDS`) |
| St20 | accept | "one contribution" lacked an object | "In chromium exchange probably helps to lower [Ar]3d⁵4s¹, because it has six …" |
| St21 | accept | ambiguous "it" | "which shield the nucleus" |
| St22 | accept | "0.58 of the speed of light" | "more than half the speed of light in mercury (Z = 80, v/c ≈ 0.58)" |
| St23 | accept | "explain, largely," | Sentence rewritten (S5) |
| St24 | accept | "for" as a conjunction | Sentence removed with the IE observation (P7) |
| St25 | accept | six sentences | Two sentences (P7) |
| St26 | accept | dangling participle | "With two electrons per orbital in the given order, sulfur's 16 electrons give …" |
| St27 | accept | = S4 | as S4 |
| St28 | accept | = S2 | as S2 |

## Pedagogy (19: 18 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Contradicts 18.4's triplet | as S11 |
| P2 | accept | = S2 | as S2 |
| P3 | accept | = S6 | as S6 |
| P4 | accept | wrong section; missing step; spin "integral" undefined | Cites 14.3; "The integral of |ψ|² over both electrons splits into a product of one-electron integrals … each cross term contains the integral of a*b over one electron, which is zero"; at the spin functions: "the integrals that test orthonormality (Section 14.3) become sums over the two values of m_s" |
| P5 | accept | Central fact of exchange left to a Practice item | "… vanishes wherever the two electrons are at the same point, because the two rows of its determinant are then equal (Math note); P18.3 works this out for 1s and 2s." |
| P6 | accept | = S9; no definite orbital speed | as S9 ("a typical speed") |
| P7 | accept | outline: one or two sentences | Two sentences: speed (17.3's rms speed scaled by Z, 0.58 for Hg), then contraction and the accepted explanation of gold's color and liquid mercury. IE sentence (Au/Ag, Hg/Cd) and zinc cut. The mass-to-size clause was not added, to stay within two sentences |
| P8 | accept | No item on atomic size | New P18.6 `prc-ch18-pau-size`: Na2 and K2 bond lengths, ratio of half bond lengths (1.27) against (4/3)² = 1.78, why smaller (effective charge grows) |
| P9 | accept | Repeated the text's pairs | P18.5 now Mg/Al and P/S, naming the subshells; solution notes they repeat Be/B and N/O |
| P10 | accept | C18.2 re-derived 18.2's formula and its lithium value | C18.2 cites Section 18.2 for Z_eff = n(E_b/hcR∞)^{1/2} and computes Na–Cs only; new part (a): with a constant effective charge, 1/n² predicts 0.598 eV for Cs from Li, against 3.89 eV measured |
| P11 | accept | N and Cu printed in the text | P18.1 now S, Fe, Ag (order extended by 5s, 4d; script asserts [Kr]4d⁹5s² predicted, [Kr]4d¹⁰5s stored); Ag recognized by analogy with Cu |
| P12 | accept | mostly answered in the text | P18.2 now: n = 4 holds 32; the fifth period (Rb–Xe, 18 = 5s + 4d + 5p) and why 4f does not fill there |
| P13 | accept | Your turn repeated the text | Your turn: show that the spin part of Eq. 18.3 is normalized |
| P14 | accept | tiny smallmatrix, "diagonal" ambiguous | Display in the Math note; "top left times bottom right, minus top right times bottom left" |
| P15 | accept | 18.4 cites 18.3 for the three symmetric combinations | Listed: α(1)α(2), β(1)β(2), [α(1)β(2)+β(1)α(2)]/√2 ("the second although each of its terms has opposite values of m_s"); no singlet/triplet names |
| P16 | accept | repeated explanation | "The reason is the exchange effect described above." |
| P17 | reject | Suggestion; normalization is now in the text (P4) and the Your turn (P13); the Challenge keeps the general relabeling | none |
| P18 | accept | = S14 | as S14 |
| P19 | accept | Sc–Zn stretch unmarked | Thin gray bracket labeled "3d metals" under Z = 21–30; caption and long description mention it; figure rendered and checked |

## Build (5: 5 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | `\boldsymbol` printed plain italic | `\vect{r}` |
| B2 | accept | Eq. 18.2 split by a page turn | `\postdisplaypenalty=10000` inside the numbered equation forbids a break before the expansion line. (Merging both lines into one numbered `gathered` was tried first; at 320 px it overflowed to 344 px, so the writer's two displays stay, each line a true equation) |
| B3 | accept | smallmatrix too small | display with `matrix` (with P14) |
| B4 | accept | Shell column guessed as row headers | `\num{}` alone did not stop LaTeXML's guess (checked); the shell column moved to the last place (Atom X, bond length, half bond length, shell n), so only the element is a row header |
| B5 | accept | underfull line before the long configuration | "The order of filling predicts [Ar]3d⁴4s² for chromium and [Ar]3d⁹4s² for copper. The measured ground configurations are instead [Ar]3d⁵4s¹ and [Ar]3d¹⁰4s¹." |

## Builds and checks (2026-11-15, final state)

- Compute script reruns: 168 values; asserts pass (Cr and Cu the only misses H–Kr; Ag predicted
  [Kr]4d⁹5s²; Cr unpaired 6 and 4). Figure rendered and inspected (3d bracket, no overlaps).
- `si_comma_check.py`: 0 hits. `prose_stats.py`: 3,111 words (target 3,200), median 19, one short
  opener, 0.3 colons per 1,000.
- Print: `build_print.ps1` → `PASS …\sandboxes\s183\book_print.pdf ua2`; no overfull or underfull box
  in the section (the two overfull boxes are the Chapter 19 and 20 opener stubs); `column_gaps.py
  --pages 14-17`: 0 columns over 10%. Eq. 18.2 and its expansion now sit together.
- HTML: "Conversion complete: No obvious problems"; Table 18.1 has only the header row as `th`.
  axe-core (FILTER `/^(Ch18\.S3|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs,
  0 violations; 320 px overflow only on Chx1.html (known front matter). axe.min.js removed; own tab
  closed.

## Totals

Science 14/0/0, numbers 5/0/0, style 27/1/0, pedagogy 18/1/0, build 5/0/0 (accepted/rejected/deferred).
Deferred: none.
