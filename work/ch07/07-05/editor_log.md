# Editor log: Section 7.5 Real solutions and activities

Editor, 2026-11-12. Sandbox `sandboxes/s75`. Brief: `work/prompts/editor_common_v2.md` plus the
orchestrator's points to fix at the root. Files edited: `src/ch07_05.tex`,
`src/ch07_05_exercises.tex`, `src/ch07_05_solutions.tex`, `compute/ch07/ch07_05.py`, and the two
registry entries the writer added (`species.CaCl2.activity_osmotic_goldberg_nuttall`,
`materials.food_water_activity.*`) in `registry/data.json`.

## Heading renames (standing title rule; logged for `spec/CHANGELOG.md`)

| Old heading | New heading | Reason |
| --- | --- | --- |
| The activity of the solvent | Activity from the vapor pressure | Atkins 11th 5F.1 "The solvent activity" in another word order |
| The activity of a solute | Solutes on the molality scale | Atkins 11th 5F.2 "The solute activity" in another word order |
| Ions and the mean activity coefficient | Electrical neutrality and ionic strength | Joins Atkins 5F.4 "The activities of ions" and 5F.4(a) "Mean activity coefficients" |
| The Debye–Hückel limiting law | kept | Standard name of the law (title principle of 2026-11-12: standard names stay) |

The Atkins headings are quoted from the style checker's memory, not from a contents page.

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Curves cross near x = 0.43; the generalization is false | E1 solution ends after "departs much further from Raoult's law" |
| S2 | accept | Ideal count explains 76%, not "nearly all" | Script computes the two differences and the share (s75-p2-daw, -dxw, -share); P2(c) solution states them |
| S3 | accept | "Two kinds of coefficient" read as two scales of one component | "the coefficients of solvent and solute" |
| S4 | accept | Hypothetical by construction, not because gamma_B is rarely 1 | Checker's sentence |
| S5 | accept | Law predicts the activity coefficient, from charges and ionic strength | Lead's last sentence |
| S6 | accept | r^-6 is the attraction energy, inverse sixth power | Misconception box (with T13, P8) |
| S7 | accept | Hamer–Wu minimum lies at 1.2 mol kg-1 | E4 solution: "has nearly stopped falling (its minimum lies just above this molality)" |
| N1 | accept | Long description quoted −0.558, below the axis end (−0.42) | Long description now compares the last CaCl2 square where the dashed line is visible (0.05 mol kg-1: −0.239 against −0.395), says the line leaves the plot near 0.41, and gives the last squares (−0.286); axis unchanged |
| N2 | accept | Hand-typed data value | P_TOT parsed from the registry entry's conditions ("p = 101.3 kPa") |
| N3 | accept | Page numbers no tables; rows confirmed | Registry sources cite the tables by heading; `checked` field added to both entries; note on "moulds" |
| N4 | accept | Registry note only | `note` on the CaCl2 entry: the table's fits use A = 0.5108 |
| N5 | accept | One precision per constant | E5 prints 18.0153 g mol-1 (n_w unchanged, asserted); lead prints 55.51 mol (x_H2O stays 0.819, asserted) |
| N6 | reject | The printed chain is internally consistent, which is the rule ("printed results follow from printed inputs"); low confidence | none |
| T1 | accept | Title rule | Three subsection headings renamed (table above) |
| T2 | reject | Standard name of the law; the title principle keeps standard names | none |
| T3 | accept | "first/second expression" ambiguous | "When we subtract the expression for the pure liquid from that for the solution" |
| T4 | accept | "Therefore" outnumbered "accordingly/hence" | Lines on Gibbs–Duhem ("Accordingly"), electroneutrality ("hence"), sucrose (rewritten in T13), atmosphere (T5); the Math note keeps its one "therefore" |
| T5 | accept | "which" ambiguous | "This energy varies as the inverse of the thickness, so the lowering grows as the square root of the ionic strength" (also P7) |
| T6 | accept | Dangling participle | "With the ions counted separately" |
| T7 | accept | Twelve numbers in two sentences | In practice keeps the three growth limits, fresh meat and jams; parenthesis, salami and dried fruits dropped |
| T8 | accept | Three parallel comparisons, middle one repeated | One sentence with the 0.00100 and 0.100 comparisons |
| T9 | accept | Permittivity screening said three times; three short parallel claims | Two claims joined into one sentence; the permittivity sentence dropped (kept at the value of epsilon_r and at A_DH) |
| T10 | accept | Repeat of "only gamma± can be measured" and of the 0.0100 values | Sentence shortened; values left to the misconception box |
| T11 | accept | "Combined measure" had no antecedent | "The measure that combines the molalities and charges of all the ions" |
| T12 | accept | "which" hung on "derivation"; defensive aside | Checker's sentence |
| T13 | accept | Doubled causal link; "sixth power" | "The difference lies in the range of the force. The attraction energy ... falls off roughly as the inverse sixth power ..., so ..." |
| T14 | accept | Forward pointer in one sentence (brief) | One sentence on Chapter 8 |
| T15 | accept | "Boiling temperature" on the §7a list | Caption and CSV header: boiling point |
| T16 | accept | "much closer" without a number; the solute-scale value needs gamma at infinite dilution, which the data do not fix | "lies near 1 at this composition" |
| T17 | accept | Axis label without the name | y axis "Log of mean activity coefficient, log10 γ±" |
| T18 | accept | Same as S5 | Lead (S5) |
| T19 | accept | Terms do not "are" a solution | "give the chemical potential in the ideal solution"; "the ideal-dilute term" |
| T20 | accept | Contrast, not consequence | "yet" |
| T21 | accept (in part) | "we" below target | "We take a salt ..."; T3 adds a "we". No "not X but rather Y" added (a new sentence no error asks for) |
| T22 | accept | Values read as fractions | "the relative humidity, written as a fraction," |
| T23 | accept | "measurable fraction" for a computed ratio | Prints the ratio from part (b) |
| P1 | accept | Your turn answer was printed in the text | Your turn moved to NaCl at 0.00500 mol kg-1 (law 0.920, measured 0.928, 0.86% below; own key s75-yt-dev) |
| P2 | accept (E4), reject (P3) | E4(a) at 0.100 was worked in the text; P3 asks the student to derive a spacing and energy the text only states, which is practice, not lookup | E4's first molality 0.200 mol kg-1 (distinct from P1's 0.0200 and 0.0500); P1(c) now refers to 0.100 (s75-na-b3) |
| P3 | accept | No exercise on the solute's activity and standard state | New exercise exr-ch07-act-solute (illustrative gamma_B = 1.040 at 0.500 mol kg-1, generated in the script like E3): activity, RT ln gamma_B, exact and approximate x_B, the standard state |
| P4 | accept | Step to Eq. act-salt skipped | Display (align*) of the two ion terms before "Adding the terms" |
| P5 | accept | Origin of x_B ≈ b_B M_A and the b° split not shown | One clause on n_B/n_A and the amount of A per kilogram; x_B written as (b°M_A)(b_B/b°) |
| P6 | accept | e and epsilon_0 first used undefined | "where e is the elementary charge, epsilon_0 the vacuum permittivity" |
| P7 | accept (in part) | Reciprocal step hidden | Shown in one sentence (with T5); no clause added at the law |
| P8 | accept | Same as S6 | Misconception box |
| P9 | accept (in part) | Repeats reduced by T8 and T10 | Box unchanged |
| P10 | accept | Rule unnamed; sign of ln gamma unstated | "with ln(xy) = ln x + ln y"; "RT ln gamma_A is positive and" |
| P11 | accept | Answer depended on limits the box does not give | E5 solution drops the xerophilic sentence; molds "at best at the edge of growth" |
| B1 | accept | Line through its own label | Both limiting-law labels set along their lines, clear of them; rendered and inspected |
| B2 | accept | Splits inside parentheses gave not_parsed warnings | Quick example and Example 7.1 split only at the relation sign; in Example 7.1 the unit is a separate math piece after the closing bracket, because the whole bracket with its unit overflowed at 320 px (found by the axe reflow check) |
| B3 | accept | Bare b clashes with the van der Waals b | b_B (E2) and b_NaCl (E4, P1, P3) in the solutions |
| B4 | accept | Screen readers read "gamma underscore p m" | CSV headers in words, kg⁻¹ in Unicode |
| B5 | accept | Axis label, line width, alt length | y label (T17); lines 1.2 pt; alt text 151 characters |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 7 | 0 | 0 |
| Numbers | 5 | 1 | 0 |
| Style | 22 | 1 | 0 |
| Pedagogy | 11 | 0 | 0 |
| Build | 5 | 0 | 0 |

(P2, P7, P9 and T21 counted as accepted in part.)

## Builds and checks (final source)

- Compute script reruns cleanly; registry re-dumps byte-identical in the house layout.
- Figure 7.2 rendered and inspected: both limiting-law labels clear of their lines and of the data.
- `build_print.ps1`: no undefined references; veraPDF `PASS ...\sandboxes\s75\book_print.pdf ua2`.
- `build_html.ps1`: no LaTeXML not_parsed warnings (the four from B2 are gone); Ch7.S5.html h1 1,
  box titles 4, leftovers 0.
- axe-core (`audit_all.js` logic, FILTER `/^(Ch7\.S5|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  13 pages, 52 runs, 0 violations, no overflow at 320 px (the first run found the Example 7.1
  overflow noted under B2). axe.min.js removed afterward.
- prose_stats: 2,902 words, median 19, 3 short sentences, 0 short openers, 0.3 colons per 1,000.

## Deferred questions for the editor-in-chief

None. The three heading renames fall under the standing title approval; please confirm or name
better headings.
