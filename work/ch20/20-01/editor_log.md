# Editor log: Section 20.1 Two views of the same bonds: hybrids and delocalized orbitals

Editor, 2026-11-15. Sandbox `sandboxes/s201`. Brief: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Files changed: `src/ch20_01.tex`, `src/ch20_01_practice.tex`,
`src/ch20_01_solutions.tex`, `compute/ch20/ch20_01.py`, `figures/src/ch20_01_walsh.tex` (and the
generated `compute/out/ch20_01.tex`, `figures/ch20_01_*`).

## Root fixes (several checkers, one cause)

- **Hybrids do not set the angle** (S1, P1, T6, with T7 and N5): the H2S paragraph now starts from the
  measured angle and derives the hybrid description from it ("The measured H–S–H angle lies close to the
  right angle between two p orbitals, and Eq. 20.3 accordingly leaves the S–H bonding hybrids only 0.0355
  s, so the bonds are described almost entirely by sulfur 3p orbitals"). "A larger s character goes with a
  wider angle" replaces "Every addition of s opens the angle" (P7).
- **Angles** (N2, N4): two-decimal angles (104.48°, 92.11°, 106.67°, 109.47°) only where an s character is
  computed (Example 20.1, Your turn, P20.1, C20.2, C20.3); said once in Example 20.1 ("given here to the two
  decimals from which this section computes its s characters (Section 19.1 rounds it to 104.5°)").
  Elsewhere 0.1° as in 19.1: ammonia 106.7° in the text, H2S 92.1° in the Walsh paragraph, and the
  Figure 20.2 caption and long description (104.5°, 92.1°), which now agree with the text around them.
- **P20.4 duplicated the lead** (P4): the lead keeps the 1b1–3a1 gap in kJ/mol; P20.4 now converts the
  1b2–3a1 gap (3.8 eV, 366.6 → 3.7×10² kJ/mol, 1.5×10² k_BT). New P20.5 on water's orbital characters
  with Figure 20.2: which hole (1b1, 3a1, 1b2) leaves the ion's angle unchanged, opens or closes it
  (qualitative; solution hedged as predictions). Old P20.5 is now P20.6.

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | circular; contradicts 19.1's misconception | root fix above |
| S2 | accept | two lone pairs do not hold the density of four orbitals | "Together with the two bond orbitals they hold exactly the electron density of the four delocalized orbitals (Eq. 20.2)" |
| S3 | accept | 1b1 is the pure lone pair; lone-pair s comes from 2a1 and 3a1; H2S's s stays in 2a1 | closing paragraph: s–p mixing between the two a orbitals is one of the two effects lowering 3a1; lone pairs draw their s from the a orbitals because 1b1 has none; H2S in the hybrid picture (0.929 to the lone pairs), with its 3s mainly in 2a1 in the delocalized picture |
| S4 | accept | gas-phase BeH2 has been observed (IR emission); no registry entry, so say less | "such a molecule, beryllium hydride for example, should stay linear" (no claim about measurement either way) |
| S5 | accept | no balance visible in the drawn curves | "It cannot give the angle itself, which depends on more than these orbital energies" |
| S6 | accept | 2a1 also moves | "the rise of 1b2 on bending, larger than the slight fall of 2a1" |
| S7 | accept | the a combination has no single energy | "…and the outward combination of 2a1 and 3a1, which the spectrum sees at different energies" |
| S8 | accept | only the orbital-picture wavefunction is a determinant | "In the orbital picture the many-electron wavefunction is unchanged as well…" |
| S9 | accept | a·b = ab cos θ is 16.2's | cites Section 16.2 for the cosine, 14.4 for the component sum (with P2) |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | book prints 96.485 kJ/mol per eV | `s201-evkj` 96.485; products from it (212.3 unchanged; new P20.4 366.6) |
| N2 | accept | 19.1 prints 104.5°, 106.7° | root fix above |
| N3 | accept | book prints 0.0257 eV | `s201-kT` to three figures |
| N4 | accept | caption and nearby text now agree | root fix above |
| N5 | accept | fraction like water's | 0.0355 and 0.929; percent keys removed from the script |
| N6 | accept | Part III writes localized orbitals as \varphi (19.1, 19.2) | \phi → \varphi in text, practice items and solutions; no azimuth in this section |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| T1 | accept | "we" 2 → 8 (2.7 per 1k) | "we square…and find", "We can build…", "Multiplying out…, we obtain", "we again multiply out", "we are left with", "we multiply out the bracket" |
| T2 | accept | "lead" reads as the metal | "The puzzle of water's two unequal lone-pair levels dissolves…" |
| T3 | accept | "either" had no noun | Key idea: "…are two descriptions of the same electrons; … can be read in either description." |
| T4 | accept | "third pair" ambiguous (with P12) | caption: "Bending lowers water's 3a1 orbital, the in-plane lone-pair level." |
| T5 | accept | as S2 | as S2 |
| T6 | accept | as S1 | as S1 |
| T7 | accept | box label as a noun | "The bonding hybrids of hydrogen sulfide show how far sulfur departs from oxygen." |
| T8 | accept | "an a combination" | "the outward combination of 2a1 and 3a1" in the text and the C20.3 solution |
| T9 | accept | repeated the lone-pair descriptions | paragraph cut to one sentence, moved to the end of the preceding paragraph |
| T10 | accept | table caption repeated the figure's | "Water's four valence orbitals differ in shape and role as well as in energy." |
| T11 | accept | verdict stated three times | sentence deleted |
| T12 | accept | odd verb | "On the oxygen side, each of water's localized bond orbitals is a hybrid…" |
| T13 | accept | two ideas in one paragraph | new paragraph for the sum rule (reworded so it does not open short) |
| T14 | accept | insertion before the verb | "The diagram rests on a qualitative argument, that…" |
| T15 | accept | long insertion in the Your turn | split into two sentences |
| T16 | accept | ψ defined twice | "For two delocalized orbitals ψ1 and ψ2 … where φ+ and φ− are the localized orbitals that replace them." |
| T17 | accept | colloquial | "Whether the molecule bends depends on…" |
| T18 | accept | repeated "rather than" | "a rule of thumb, not a derivation"; the BeH2 "rather than" went with S4 |
| T19 | reject | 19.1 writes the hybrid components as p_x, p_y, p_z (s + p_x + …); kept for consistency within the derivation | none |
| T20 | accept | label placement (with B6) | Figure 20.1 relaid: value left of each line, name and short description right, all on one row |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | as S1 | as S1 |
| P2 | accept | skipped step and wrong citation | directed p orbital from 17.2 (each p is the radial function times x, y or z); cross terms vanish, squares give 1, the component sum survives (14.4), equals cos θ (16.2) |
| P3 | accept | inversion of Eq. 20.3 not shown | two lines in the text (multiply out, collect f_s, divide) and the same steps in the P20.1 solution, so its Math-skill label is earned |
| P4 | accept | P20.4 answered in the lead; no item on orbital characters | root fix above |
| P5 | reject | the item trains the relation with exact fractions and links to 19.1's hybrids; small overlap with the text is acceptable for practice | none |
| P6 | reject | C20.2 combines three molecules into a trend; rewriting the challenge is beyond a minimal fix | none |
| P7 | accept | causal wording; cosine range | root fix above |
| P8 | accept (part) | 14.3's argument does not cover degenerate 2s/2p | s–p orthogonality cited to 17.2 ("through their angular parts"); dτ left uncommented (used throughout Part III) |
| P9 | accept | as S6 | as S6 |
| P10 | accept | 19.3 prints adiabatic values | "…unlike the energies of Section 19.3, which reach the lowest vibrational level of each ion state." |
| P11 | accept | 18.3 does not teach the invariance | stated as a fact: "a determinant keeps its value when its orbitals are replaced by orthonormal combinations of themselves" |
| P12 | accept | as T4 | as T4 |
| P13 | accept (part) | the methanol claim had no number | methanol clause dropped; 3.2's C–H numbers kept as the evidence for transfer |
| P14 | accept | figures of the difference | "to the two significant figures of the difference" (new P20.4) |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | defer (orchestrator) | Chapter 20 opener band is the orchestrator's | none |
| B2 | defer (book level) | invisible times in orbital labels: book-level, per the brief | none |
| B3 | defer (book level) | space before the degree sign in HTML: book-level, per the brief | none |
| B4 | accept | 165 words | Figure 20.2 long description cut to 139 words (assert ≤ 150 in the script) |
| B5 | accept | axis needs a unit | "H–A–H angle, θ/°", plain tick numbers |
| B6 | accept | 1b1 label above, others below | as T20; all figure text now 8 pt (descriptions were 7 pt); Figure 20.1 long description updated |
| B7 | accept | break inside the parentheses | the formula is grouped as one unit; P20.1's solution now shows the algebra, so breaks fall at relation signs |

## Counts

Science 9 accepted. Numbers 6 accepted. Style 19 accepted, 1 rejected. Pedagogy 12 accepted (two in
part), 2 rejected. Build 4 accepted, 3 deferred (orchestrator or book level). No heading renamed. Forward
pointers: one (to 20.3), kept.

## Checks

- Compute script rerun; all asserts pass (including the new width check of Figure 20.1 and the
  150-word check of Figure 20.2's long description). `tools/si_comma_check.py`: 0 hits.
- Figures rendered and inspected (Figure 20.1 relaid; Figure 20.2 axis label).
- Print: veraPDF PASS (ua2); only the two opener overfull boxes (Chapters 19, 20; orchestrator's).
  `tools/column_gaps.py --pages 16-21`: 0 columns over 10%.
- prose_stats: 3,008 words, median 19, short 3.3 per 1k, 0 short openers, colons 0.7 per 1k.
- HTML: build_html.ps1, "Conversion complete: No obvious problems". Axe audit (FILTER
  /^(Ch20\.S1|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/): 19 pages, 76 runs, 0 violations; at
  320 px only Chx1.html overflows (known front-matter problem). Localized orbitals render as φ (U+03C6)
  in MathML; vectors a, b as bold italic.
