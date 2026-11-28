# Editor log: Section 20.3 Mean-field orbitals and the choice of basis

Editor agent (claude-opus-5-5), 2026-11-15. Brief: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Sandbox `sandboxes/s203`. Files changed: `src/ch20_03.tex`,
`src/ch20_03_practice.tex`, `src/ch20_03_solutions.tex`, `compute/ch20/ch20_03.py`,
`compute/ch20/ch20_03_psi4.py` (new part `--run listing`), new `compute/ch20/ch20_03_water.in` (the
printed input file) with its two Psi4 outputs (`ch20_03_water_cc-pVTZ.out`, `ch20_03_water_6-31G.out`)
and the JSON's new `listing_run` entry. `postprocess_html.py` and `opchem.css` copied from `book/`
on the orchestrator's instruction (listing quotes and monospace; not a section change).

## Root fixes (orchestrator)

| Point | What changed |
| --- | --- |
| Polarization figure | The script reads the stored 6-31G row: 3-21G to 6-31G gives 399.4 mE_h, 6-31G to 6-31G* (the d functions) 25.3 mE_h, from the printed four-decimal energies (the unrounded share is 25.39; 25.4 would not sum to the table's 424.7). Text now attributes 424.7 to the step as a whole, most of it to the larger split-valence set. |
| SCF factor 0.07 | The script now also measures the orbital's error per round by its mean r^2: it alternates (too compact, too diffuse, too compact) and shrinks by -0.27 per round, the g' of the Math note; the energy's error shrinks by 0.07 = 0.27^2 (asserted). Text says so and maps x and g of the Math note onto the loop. |
| Variation principle and unrelated sets | Rewritten in three places: helium's four Gaussians against 18.2's exponential (not required by the principle; the best single orbital must lie at or below it, four Gaussians get there, three do not); "a set containing it can do no worse"; Table 20.1's rows are not nested, the fall is observed, and the principle guarantees only the floor (HF limit). The ladder of re-optimized helium sets is nested ("each set can at least repeat the one before"). |
| Best set | Lead names cc-pVTZ. |
| STO-3G contracted 1s | Cited as the minimal Gaussian set of Section 19.2; "keeps the shape it has in the free atom" replaced by "one fixed shape, fitted once for atoms in molecules (Section 19.2)". |
| Cusp | s orbitals only; Slater radial form given for s functions, p and d carry a power of r and angular factors. |
| HOMO range | 13.44-13.92 eV over the nine bases beyond 3-21G (script excludes 3-21G). |
| "First step" | Removed; the lead now just names the method (with its \term). |
| C20.3 x1 | Printed 2.67 mmol/L (three figures, as K_a = 7.11e-3 justifies). The brief's 2.667 comes from the unrounded K_a (pK 2.148); from the printed K_a the fourth figure is 2.666, so the script prints 2.67, which both routes give (asserted). |
| Challenge duplicating Example 18.1 | Replaced by chl-ch20-har-helium1: Example 18.1's Gaussian given a new job, both electrons of helium in one Gaussian orbital; minimum, exponent against H and He+, orbital energy and E = 2 eps_1 - J (practices the misconception), and how much of the gap to the measured energy more functions recover (93%). Derivatives written with \tfrac (B4). |
| Psi4 practice item | New prc-ch20-har-psi4: run the box's file, then the 6-31G variant; cites 20.4 for installation. Answers from the actual runs of the file. |
| Psi4 listing | Input-file form of 20.4 (molecule block, set { }, optimize('scf'); optimize, not energy, because Table 20.1's energies are at each basis's optimized structure, and the text says what energy('scf') would do). Printed with verbatim; the script asserts that the verbatim block equals compute/ch20/ch20_03_water.in character for character, and that the file, run with "psi4 water.in" (Psi4 1.11), reproduces the cc-pVTZ and 6-31G rows to 1e-10 E_h. Each line explained once in the box. |
| Helium IE1 | 24.587 eV as 18.2 prints it; Your turn error 0.39 eV from the printed 24.98 and 24.587. |
| Tolerance round | Figure 20.1 now plots the change from the previous round (the quantity the tolerance applies to); round 5 lies above the line, round 6 below; text, caption, long description and script agree (asserted). |
| 7 meV | aug-cc-pVTZ to aug-cc-pVQZ step from the unrounded values ("about 7 meV"). |

## Flags

| ID | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | 424.7 mE_h is not the d functions' share | split via 6-31G row (399.4 + 25.3) |
| S2 | accept | 0.07 is the square of the orbital's factor | orbital factor -0.27 from mean r^2; text explains |
| S3 | accept | unrelated trial functions | rewritten as above |
| S4 | accept | range is cc-pVTZ's | "of the cc-pVTZ set" |
| S5 | accept | contradicts 19.2 | fixed shape, cite 19.2 |
| S6 | accept | cusp only for s | "Slater s function ... s orbitals of real atoms" |
| S7 | accept | range included 3-21G | script excludes it; "nine larger sets" |
| S8 | accept | overstatement | clause removed |
| S9 | accept | false trailing zero | 2.67 (see root table) |
| S10 | accept | rows not nested | observed order; floor guaranteed |
| S11 | accept | | "Within the average field, its one assumption ..." |
| S12 | accept | | about 7 meV, unrounded |
| S13 | accept | | figure plots change between rounds |
| S14 | accept | | radial form for s; p, d add a power of r |
| S15 | accept | | closed-shell clause |
| S16 | accept | | "the physicists" dropped |
| N1 | accept | = S1 | |
| N2 | accept | = S2 | |
| N3 | accept | = S4 | |
| N4 | accept | = S13 | |
| N5 | accept | = S12 | |
| N6 | accept | | 24.587 eV |
| N7 | accept | = S9 | 2.67 |
| N8 | accept | | kJ mol^-1 in P20.2, P20.3; eV E_h^-1 in solutions |
| N9 | accept | = S7 | |
| N10 | accept | | "the last function added" |
| N11 | accept | challenge replaced | new challenge defines zeta as the exponent in a0^-2 |
| N12 | accept | | s203-k-dbdiff derived from the computed maximum, rounded up |
| N13 | accept | | new listing is the file as run; "exactly as shown" now true |
| N14 | reject | no change needed in 20.3 | chapter reader's note |
| N15 | accept | names beyond the metadata | "named after Hartree and Fock", "named after Koopmans" |
| N16 | accept | = B5 | |
| Y1 | accept | | every line of the new listing explained, Å with 1 Å = 100 pm |
| Y2 | accept | | input-file form of 20.4 |
| Y16 | accept | | verbatim; book-level postprocess fixes the curly quotes |
| Y3 | accept | | \term in the lead; later sentence plain |
| Y4 | accept | | first choice named |
| Y5 | accept | | diffuse functions moved to the polarization paragraph, number agreement fixed |
| Y6 | accept | | split |
| Y7 | accept | | rewritten (with P13) |
| Y8 | accept | | split |
| Y9 | accept | | both internal pointers cut; the one pointer to 20.4 kept |
| Y10 | accept | = N8 | |
| Y11 | accept | | long description uses the word "four" |
| Y12 | accept | | CCCBDB expanded in the text |
| Y13 | accept | | "The 6-31G set uses ..." |
| Y14 | accept | | "We run the loop", "We fit"; captions keep "this section's script" |
| Y15 | accept | | "gives an energy that rounds to -76.0578 E_h" |
| P1 | accept | = S2 | |
| P2 | accept | duplicate of Example 18.1 | new challenge (root table) |
| P3 | accept | | x is the orbital, g one round |
| P4 | accept | | opposite spins, exchange plays no role |
| P5 | accept | | round 0 includes the repulsion; it is 18.2's first-order estimate in four Gaussians |
| P6 | accept | | Example 18.1 cited for the two failures |
| P7 | accept | | STO-3G = 19.2's minimal Gaussian set; H2+ ladder reached the exact energy, many electrons stop short |
| P8 | accept | | one-dimensional product of Gaussians by completing the square (align* display) |
| P9 | accept | | six Cartesian d functions, 19 for water |
| P10 | accept | | the four extra bases named |
| P11 | accept | = S7 | |
| P12 | accept | | what eps_i contains, before Eq. 20.4 |
| P13 | accept | | energy of avoidance named; more pairs in the neutral molecule |
| P14 | accept | | qualified by same-spin avoidance |
| P15 | accept | | one sentence: better orbital removes 13.9 mE_h of 18.2's single-exponent error, 41.8 remain |
| P16 | accept | | linear approximation (0.3) in the Math note; semi-log plots (0.2) |
| P17 | accept | | "orbitals of real atoms" |
| P18 | accept | | Psi4 practice item |
| P19 | accept (via P2) | | new challenge practices E = 2 eps_1 - J |
| P20 | reject | decoding is the skill; the counts in text are the check the item asks for | none |
| P21 | accept | density functional undefined here | "HF/6-31G*" instead of B3LYP |
| P22 | accept | | "after the exponent zeta" |
| P23 | accept | = Y4 | |
| P24 | accept | | helium paragraph shortened to the cited essentials |
| P25 | accept | | closing sentence states the slope condition |
| B1 | defer (book level) | orchestrator: book-level | none here; book CSS copied in |
| B2 | accept | \mbox is lost in LaTeXML | tested \mbox, \makebox, \hbox, \text, \nobreakdash, \raisebox, \scalebox and math forms in a scratch LaTeXML run; only $\mathord{\text{...}}$ survives as <math><mtext>cc-pVTZ</mtext></math>, which browsers do not break and screen readers read as text; print keeps it in one box. Used for every basis name. |
| B3 | accept | | \tabcolsep 4pt in Table 20.1; no overfull box left in the section |
| B4 | accept | | derivatives in the new solution with \tfrac |
| B5 | accept | | CSV headers "Round", "Energy/hartree", "Change from the previous round/millihartree"; plain decimals (right-aligned) |
| B6 | defer (book level) | orchestrator: leave | none |
| B7 | accept | | printed listing checked against the stored file character by character |
| B8 | accept | | no n on the figure, CSV or long description |
| B9 | accept | = S13 | |

## Counts

science 16 accepted; numbers 15 accepted, 1 rejected; style 16 accepted; pedagogy 24 accepted,
1 rejected; build 7 accepted, 2 deferred (book level).

## Orchestrator notes during the edit

- Listing quotes in HTML: `book/postprocess_html.py` and `book/opchem.css` copied into the sandbox
  before the HTML build (not a section flag).
- Section 20.4 cites 20.3 for the molecule block and the set line: the listing now carries the
  charge and multiplicity line `0 1`, explained in one sentence. The input file was rerun with
  `psi4 water.in` (cc-pVTZ and 6-31G); energies unchanged to 1e-10 E_h, and the script's
  character-for-character check passes.

## Notes

- Example 18.1 (`ex-ch18-app-gauss`) is cited twice; Chapter 18 is a placeholder in this sandbox, so
  the reference prints "??" here and resolves in book/src.
- Section 20.4 owns the installation steps; the Psi4 practice item cites it (the orchestrator asked
  for it), besides the section's one forward pointer at its end.
- prose_stats after editing: about 3,620 words (range 2,560-3,840), median 20, colons 0.8 per 1k,
  short openers 0 (one after the listing merged into the next sentence).
- Builds: print PDF/UA-2 PASS (veraPDF); HTML "No obvious problems". axe (19 pages, 76 runs, 320 and
  1000 px, details closed and open): 0 violations; 320 px overflow only on Chx1 and Chx3.Sx2 (front
  matter, not this section). All 38 basis names in Ch20.S3 stay on one line at 320 px; Table 20.1's
  name cells are one line high. column_gaps pages 10-16: 0.
