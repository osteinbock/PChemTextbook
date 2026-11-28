# Editor log: Section 23.1 Electronic transitions in molecules

Editor, 2026-11-15, sandbox `sandboxes/s231`. Brief: `work/prompts/part4_checks/23.1_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Files edited: `src/ch23_01.tex`,
`src/ch23_01_practice.tex`, `src/ch23_01_solutions.tex`, `compute/ch23/ch23_01.py` (figures and CSVs
regenerated). No registry entry changed.

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The lobe argument points the wrong way | Because-clause replaced: the inner wall steepens toward short R, so the short-R half of the ground-state wavefunction spreads over many levels and the long-R half crowds into fewer levels just below the landing point (two sentences) |
| S2 | accept | Benzene's 255 nm band is g to u, forbidden by D6h species; no central atom | Vibronic paragraph now states the general mechanism (a vibration of the right symmetry lends the forbidden state some allowed character), then the inversion-center case as one instance; benzene "to vibrations that distort the ring" |
| S3 | accept | Iodine's B state contradicts the letter rule as stated | "usually A, B, C, ... roughly in order of energy"; "The letters are historical, and heavy molecules such as iodine, whose B state is a triplet, break the pattern" |
| S4 | accept | pi and pi* are orthogonal; the Math note says so | pi to pi*: orbitals over the same atoms, charge shifts along the chain, large transition dipole; n to pi*: the two orbitals share little space, small transition dipole |
| S5 | accept | Benzene's forbidden pi to pi* row is among the weakest | "Allowed pi to pi* bands are the strongest" |
| S6 | accept | A lower upper-state frequency alone lowers s | C23.3(c) solution rewritten: B's lower frequency spaces the levels closer and they crowd at the top; a parabola of that frequency would land lower (P23.3's exponent cited), but the steep Morse inner wall keeps the landing high |
| S7 | accept | 15.3's a is mu omega/2 hbar | C23.2: "with a = mu omega/hbar (twice the constant a of Derivation 15.1)"; solution cites 15.3 for the units of mu omega/hbar |
| S8 | accept | Morse depth from omega_e and omega_e x_e overstates the wells | Caption caveat: curves "reproduce the levels near the bottom of each well but not the depth of the wells" (axis not cut: the v' = 32 line reaches about 396 pm) |
| S9 | accept | N2+'s small displacement keeps the 0-0 line strongest | "displaced by more than the width of the bell-shaped ground-state wavefunction" |
| S10 | accept | Fourth rule has no atomic counterpart | "the first three of them molecular forms of rules we already know" |
| S11 | accept | Laporte is the parity rule itself | "The parity rule is also called the Laporte rule, and for a molecule or complex ion with a center of inversion it forbids ..." |
| S12 | accept | Figure 1 shows iodine only | "The Morse calculation behind Figure 23.2, with each state's own constants and repeated for N2+, gives ..." |
| S13 | accept | Hot bands: 528 nm is the v'' = 0 maximum | "The strongest line from v'' = 0 falls at ..." |
| S14 | accept | Eq. 18.18 counts 2(2l+1) places | C23.1(a): "with the number of spin-orbitals of the pi pair in place of 2(2l+1)" |
| S15 | accept | A band at 400 nm is violet-blue | Ruby: "in the violet and blue" |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Same as S1 | Fixed with S1 |
| P2 | accept | Parts (a), (b) asked for printed verdicts | P23.2 now N2 X to A 3Sigma_u+ (spin only), N2 to a 1Pi_g (parity only), N2 to b 1Pi_u (allowed), O2 X to A 3Sigma_u+ (+/- rule only); solution rewritten |
| P3 | accept | P23.7 (was nimn) looked up a printed ratio and explanation | Replaced by a prediction: tetrahedral d-d bands stronger than octahedral ones because the Laporte rule does not apply without a center of inversion; solution rewritten. Label kept |
| P4 | accept | No item reads a band backward to a bond change (the Key idea) | New P23.4 (`prc-ch23-ele-bond`): O2+ b 4Sigma_g- <- a 4Pi_u, 0-0 share 0.27 from the script's Morse calculation (same method as Figure 23.2), invert Eq. 23.2 with the a-state frequency: 10.3 pm against the measured 10.18 pm; (c) the sign is lost. Values from the stored O2+ constants and O-16 mass |
| P5 | accept | Same as S7 | Fixed with S7 |
| P6 | accept | Delta l analogy incomplete | "In an atom it likewise lets l change by one or stay the same, before parity removes Delta l = 0 (Section 17.3)" |
| P7 | accept | The + of 1Sigma+ was not derived | "a wavefunction built from filled shells keeps its sign on reflection" |
| P8 | accept | Unit step to m^-2 missing in the example | One sentence after the align: J s = kg m^2 s^-1, units reduce to m^-2, exponent a pure number |
| P9 | accept | Give-away of permanganate's color | Resolved by P3 (the "deep purple" item is gone) |
| P10 | reject | The photon-energy item practices turning a band maximum into an energy, which the packet asked for; the Key-idea item was added (P4) rather than swapped in | Key changed to `s231-p-ru-lam` (452.0 nm), table pointer dropped (the table column is now whole nm) |
| P11 | accept | The step that takes the electronic factor out of the integral was unnamed | "The electronic factor changes so little with the bond length that it comes out of the integral over R as a constant" |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| T1 | accept | Agreement; widths are not vibrations | "Neither the width nor the humps are ...; both come from the vibrations of the molecule" |
| T2 | accept | Questions do not decide | "Two further properties decide" |
| T3 | accept | Elliptical fragment | "the nuclei single out one axis ... Only its component along the axis stays fixed" |
| T4 | accept | A molecule is not a state; triple "every" | "Spins pair off as well"; "The ground state of every closed-shell diatomic molecule is hence 1Sigma+. That of N2 ... is 1Sigma_g+" |
| T5 | accept | Same as S10 | Fixed with S10 |
| T6 | accept | "both kinds" had no antecedent | "Oxygen shows forbidden and allowed transitions side by side, and its absorption ... breaks three rules at once. The spin changes, ..." |
| T7 | accept | Idiom | "the spin rule hence holds only loosely" |
| T8 | accept | Bold term not defined in its sentence | Franck-Condon principle stated in its own sentence; Born-Oppenheimer in the next |
| T9 | accept | "bell" alone; overlaps levels | Merged with S9: "the bell-shaped ground-state wavefunction ... overlaps the wavefunctions of many upper levels" |
| T10 | accept | well/well | "Harmonic wells describe the lowest levels accurately, but near the top of a well ..." |
| T11 | accept | Sentence opened with a cross-reference | "The 0-0 factor of Eq. 23.2 needs ..." |
| T12 | accept | Sentence opened with a cross-reference | "Measured bands of the four common kinds are collected in Table 23.1." (own wording; the flag's join made a claim the table does not show) |
| T13 | accept | Azobenzene has two rows | "at the maximum of each band listed" |
| T14 | accept | Chromophore misused | "Azobenzene shows both kinds of transition in one molecule" |
| T15 | accept | Opener repeated the conclusion; two "Ruby" openers | "Ruby shows d-d bands in a crystal rather than in solution. It is corundum, ..." |
| T16 | accept | Tense for a historical first | "The same ions gave the light of the first laser" (the one forward pointer, kept) |
| T17 | accept | Repeated the g-to-g argument | "In an octahedral complex the Laporte rule forbids these jumps" |
| T18 | accept | Coefficient compared with a compound | "66,000 times smaller than that of beta-carotene" |
| T19 | accept | Unclear "which" | "...; the wheel describes human perception, not the molecule" |
| T20 | accept | 1 and zero | "1 ... and 0" |
| T21 | accept | 0-0 line undefined | "the 0-0 line, from v'' = 0 to v' = 0" |
| T22 | accept | Verbal reading of a value | "The 0-0 line of N2+ takes 0.67 of its band" |
| T23 | accept | Comparison split by an insertion | "The displacement, 8.5 times larger in iodine and squared in the exponent, matters far more than the masses" |
| T24 | accept | "the nuclei" | "with the geometry of the neutral molecule" |
| T25 | accept | "stored" means nothing to a student | Merged with S8: "Computed by our script from measured spectroscopic constants" |
| T26 | accept | Insertion | Parenthesis in P23.1 |
| T27 | accept | Voice fingerprint against a real misconception | "beta-Carotene looks orange not because it absorbs orange light but rather because it absorbs blue light" |
| T28 | accept | Stacked "and" | "passes the red end and the blue and violet end" |

Orchestrator's style points also done: two short paragraph openers created by the edits were joined
(Laporte, oxygen); long sentences split (Delta Lambda, transition dipole, inner wall, Math note,
spin-orbit, n to pi*, d orbitals, bound share). Median sentence stays 21 by prose_stats (the table
rows count as two long sentences); words 3414.

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Thousands commas in math mode print "139, 500" and split MathML | Number in text mode, unit in math: `$\varepsilon_\mathrm{max}={}$\val{...}~$\mathrm{L\,mol^{-1}\,cm^{-1}}$`, `\val{s231-ruby-y-cm}~$\mathrm{cm^{-1}}$` (same for 18,000). PDF prints 139,500; HTML has no `<mn>139</mn>` |
| N2 | accept | Your turn did not follow from printed bond lengths | Script takes Delta R_e as the difference of the printed bond lengths: 5.9 pm, exponent 0.798, factor 0.45 |
| N3 | accept | Displacements did not follow from printed bond lengths | N2+: printed 111.6 and 107.4 pm (as 19.3) give 4.2 pm, exponent 0.404, factor 0.67. I2: bond lengths printed to 0.01 pm (266.63, 302.47 pm, the stored digits; not printed elsewhere in the book), so 35.84 pm, 25.9 and 5.6e-12 are unchanged and follow from print; C23.3's s = 25.9 unchanged (no tie at an integer s) |
| N4 | accept | Typed numbers in long descriptions | Axis ranges from the limit constants; shoulder (430 nm) from the slope minimum; "near zero by 520 nm" from the 3% crossing; "below 0.001 up to v' = 11" from the factors |
| N5 | accept | 520-590 nm is green-yellow | Long description: "the green, yellow, orange, and red light passes" |
| N6 | accept | No source states a temperature | "at room temperature" dropped from both captions |
| N7 | accept | Orchestrator: consistent precision in the column (formatting.md §8) | Table lambda column in whole nm (451, 319, 446, 255, 452, 525, 720); the text keeps 451.0 nm for beta-carotene as 15.1 and 20.2 print it, through its own key |
| N8 | defer | Registry merge question, no section change | At the merge the registry agent replaces the azobenzene n to pi* entry (567 at 447.5 nm) by the smoothed band (446 nm, 520) or points it to the stored rows |
| N9 | accept | 16.3 prints 14.00307 | 14N mass printed 14.00307, reduced mass 7.001535 u; kg value and later steps unchanged |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | Table 23.1 floated past the section end | `table*` moved before the Worked example in the source; it now prints at the top of page 8 of the section (PDF p. 14), beside the color subsection |
| B2 | accept | Same as N1 | Fixed with N1 |
| B3 | accept | Label covered the y axis | "vertical transition" placed right of the arrow (re_x + 4, ha left); rendered and checked |
| B4 | accept | Index filed the math terms under symbols | `\opchemterm{...}\index{pi to pi* transition@...}` and `\index{n to pi* transition@...}` as 19.1 does; the index now lists them under N and P |
| B5 | accept | Figure 23.1 printed above the section heading | Figure block moved after the second paragraph; it now prints in the right column below the heading |
| B6 | accept | Same as N5 | Fixed with N5 |
| B7 | accept | CSV rows paired v' with R | CSV has a first column "Panel" ((b) rows: v', factor, wavenumber; (a) rows: R, X and B energies), no row mixes the panels; long description says so |
| B8 | accept | CSV held every fourth point | All 840 plotted points written |
| B9 | accept | Same as N4 | Fixed with N4 |

## Other editor changes

- Misconception box: the last sentence ("A ruby absorbs yellow-green and blue light and looks red")
  removed; it repeated the ruby paragraph, and it was the one line of the box that broke onto the next
  page (a broken box may not leave a single line).
- P23.5 (photon energy) prints 452.0 nm through its own key `s231-p-ru-lam`.

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 15 | 0 | 0 |
| Pedagogy | 10 | 1 | 0 |
| Style | 28 | 0 | 0 |
| Numbers | 8 | 0 | 1 |
| Build | 9 | 0 | 0 |

Deferred: N8 (registry merge). Still open from the writer note for the editor-in-chief: the notation
proposals (molecular term symbols, Lambda, state letters, primes, Delta R_e, lambda_max, epsilon_max,
pi*, n); vibronic coupling and the Laporte rule are termed here (chapter reader to confirm against
21.3).

## Builds (final)

- Compute script reruns clean through `build_figures.ps1` (all asserts pass); `si_comma_check.py`: 0 hits.
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references. The section prints
  on PDF pages 11–14 (4 pages, the outline's budget); Figure 23.1 under the heading (p. 11), Figure 23.2
  p. 13, Table 23.1 top of p. 14; `column_gaps.py --pages 11-15`: 0 columns over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- Headless axe (`tools/axe/audit_all.js`, every page of the short book): 39 pages, 156 runs, 0 violations,
  no overflow at 320 px. `axe.min.js` removed afterward.
- `prose_stats.py`: 3413 words, median 21 (table rows included), 2.6 short sentences per 1k, 1 colon
  (0.3 per 1k), no short prose openers (the two listed are the table header and table note), 0 short pairs.
- Figures re-rendered and inspected (the "vertical transition" label now clear of the axis).
