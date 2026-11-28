# Editor log: Section 16.2 Angular momentum as a vector

Editor agent (claude-opus-5-5), 2026-11-15. Brief: `work/prompts/editor_common_v4.md` plus the orchestrator's
points to fix at the root. Sandbox `sandboxes/s162`. Files edited: `src/ch16_02.tex`, `src/ch16_02_practice.tex`,
`src/ch16_02_solutions.tex`, `compute/ch16/ch16_02.py`, `figures/src/ch16_02_cross.tex`. No registry entry
added or changed.

## Root fixes (several checkers, one cause)

- **Vectors:** every `\boldsymbol{` replaced by `\vect{` (132 occurrences on 74 lines: 49 in the section, 12 in
  practice, 13 in solutions). Print now has bold italic vectors: PDF text layer of the section and solution
  pages holds 136 math bold italic letters (U+1D482 range), none before; the `TU/texgyretermes-math.otf(1)/b/n
  undefined` font warning is gone. The writer's request to redefine `\boldsymbol` in `opchem-print.sty` is moot.
- **14.4's rule:** the false general rule ("non-commuting observables cannot both be sharp") replaced by 14.4's
  own shared-eigenfunction argument: a state with sharp L_x and L_y gives [L̂x, L̂y]ψ = 0, so L̂zψ = 0, and the
  other two commutators force L̂xψ = L̂yψ = 0; only L = 0 has two sharp components. The C16.3 solution (b) now
  cites 14.4's statement that commuting operators can share eigenfunctions instead of "the rule".
- **Figure 16.1:** redrawn flat in the text's convention (x right, y up, z out of the page): a and b in the
  page, the parallelogram, a dashed height b sin θ, the curved arrow from a to b, a × b as a dot in a circle
  labeled "out of the page", and a small x, y, z triad. Caption, alt text (≈140 characters) and long
  description rewritten to match; one clause added to the right-hand-rule paragraph tying the rule to the
  figure. **The schematic still needs the editor-in-chief's (human) review.**
- **Forward pointers:** one kept (16.3 finds the wavefunctions and checks l(l + 1) for l = 1, which 16.3's draft
  delivers, its lines 143–157). The polar-angle clause and the "shows the shapes" clause (which also promised
  f shapes that 16.3 does not draw) are cut.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | Figure read flat contradicted its caption and the text's axes | Figure 16.1 redrawn flat with z out of the page (above); caption, alt, long description |
| science S2 | accept | Rule false in general and stronger than 14.4 | 14.4's argument, exception shown (above) |
| science S3 | accept | A top under gravity precesses; torque is not a force | Top dropped; "a freely rotating molecule in a gas keeps its axis of rotation between collisions"; torque named in the wrench paragraph and cited to 16.1; gloss removed |
| science S4 | accept | θ > 90° is not the cone's half-angle | "The angle θ between L and the positive z axis, which sets the cone" |
| science S5 | accept | z variable conflicts with "in the xy plane"; r is the distance from the axis | C16.2 reworded ("With r the distance from the z axis and φ the angle around it") |
| science S6 | accept | x + iy is not normalizable | One parenthetical: a real wavefunction multiplies it by a function of the distance, on which the operators do not act |
| science S7 | accept | L_z constant only at constant speed | "moves at constant speed parallel to the y axis" |
| numbers N1 | accept | Trailing zeros on exact values | cos θ = 0.4, cos² θ = 0.16 printed exactly (Fraction, `exact()` helper); P16.1's −0.5 the same way |
| numbers N2 | accept | 2.449 vs 2.45 for one value | Long description uses EX_LEN (2.45); key s162-ex-len4 removed |
| numbers N3 | accept | Typed axis ranges | Long description gives tick ranges from the plotted tick lists (MS, XT) |
| numbers N4 | accept | 100 pm → m typed by hand | add_sci("s162-p4-xm", …); solution keys renamed s162-p4-xm-m/-e |
| numbers N5 | accept | f-string rounding | Fixed-decimal values (angles, 100.5, 9.87, 10.02) through `decimals()`, which calls sig() and asserts agreement; stale comment 9.88 fixed. Also the typed ab factors (5, 2) in the checks now come from variables |
| style S1 | accept | \boldsymbol prints plain italic | \vect (root fix) |
| style S2 | accept | same, practice | \vect |
| style S3 | accept | same, solutions | \vect |
| style S4 | accept | US name | "the Pythagorean theorem" (twice), as in Section 1.2 |
| style S5 | accept | serial comma | ħ, 0, or −ħ (twice); yz, z², and zx |
| style S6 | accept | serial comma | C16.2: r, φ, and z |
| style S7 | accept | serial comma in alt text and long description | lists built with a series() helper |
| style S8 | accept | second forward pointer | polar-angle clause cut |
| style S9 | accept | third forward pointer, and 16.3 has no f shapes | shapes clause cut |
| style S10 | accept | dangling "Using the commutator …" | "In terms of the commutator of that section, …, Derivation 16.1 shows that" |
| style S11 | accept | "and the last Eq." | Sentence after the display rewritten (also P10) |
| style S12 | accept | "is no eigenfunction" | "is hence not an eigenfunction" |
| style S13 | accept | unclear vector-addition sentence | "when b is drawn starting at the head of a" |
| style S14 | accept | component vs sum of squares; said three times | "the square of each of the two components averages half of …"; last sentence shortened |
| style S15 | accept | I = mr² redefined (16.1 defines it) | "where" clause cut |
| style S16 | accept | torque not a force; wrench should name torque | "This turning effect is the torque of Section 16.1"; later sentence "As long as no torque acts" |
| style S17 | accept | top precesses | as science S3 |
| style S18 | accept | connectives | "Accordingly, the length and one component …"; "Both sides hence have …" |
| style S19 | accept | two trailing which-clauses | "as the Pythagorean theorem requires, and their order follows a convention on which the cross product depends" |
| style S20 | accept | analogy does not parse | "; Section 1.2 used such a component, the v_x of a molecule's velocity" |
| style S21 | accept (in the section) | × between scalars next to the cross product | r (mrω); −iħ (ix − y); −iħ (0 − iz); iħ (−iħ). Solutions left as written (between numbers it is fine; the flag named section lines) |
| style S22 | accept | one prepares systems, not states | "many systems prepared in the same state"; solution P16.6 likewise |
| style S23 | accept | cones before the vector model | as pedagogy P8 |
| style S24 | accept | "The same operator" misread | "Applied to z, the operator L̂z gives zero, and applied to x − iy it gives …" |
| style S25 | accept | "How long" reads as time | "What is the length of …" |
| style S26 | accept | punctuation | commas around "turned in the sense from a toward b" |
| pedagogy P1 | accept | as science S2 | 14.4's argument |
| pedagogy P2 | accept | surplus pointer | cut |
| pedagogy P3 | accept | surplus pointer | cut |
| pedagogy P4 | accept | no depth cues | Figure 16.1 redrawn (dashed height b sin θ added as suggested) |
| pedagogy P5 | accept | \boldsymbol | \vect |
| pedagogy P6 | accept | cross product practiced only on bare vectors; right-hand rule never practiced | P16.1 recast on two B–F bonds of planar BF3 (vectors (1, 1, 0) and (−1, 0, 1), 120.0°, part (c): the normal to the molecular plane); P16.3 recast as an electron circulating on the benzene ring in 16.1's classical picture, with a new part (b) on the right-hand rule, clockwise circulation and the sign of m_l; solutions extended |
| pedagogy P7 | accept | component vs sum of squares | as style S14 |
| pedagogy P8 | accept | cones before introduced | "because each new measurement makes the new axis the z axis of Eq. 16.5, with the same cap on the component" |
| pedagogy P9 | accept | l used before defined; "one unit" vs 2^(1/2) | Opening: "A p electron in an atom has the quantum number l = 1, the label that general chemistry gives to the p orbitals" |
| pedagogy P10 | accept | sign tracking | Both products written as −ħ²[ … ], one term per line; the closing step explained in a sentence (swap and i(−i) = 1) |
| pedagogy P11 | accept | ab sin θ and Eq. 16.1 never shown to agree; ab cos θ not in 14.4 | Two sentences after the cyclic-order paragraph: a = (a, 0, 0), b = (b cos θ, b sin θ, 0) give a × b = (0, 0, ab sin θ) and a · b = ab cos θ |
| pedagogy P12 | accept | classical electron with sharp r and p | P16.4: "treated as a classical particle"; solution: a classical estimate lands near ħ, but the allowed lengths are 0, 1.41ħ, 2.45ħ, …, and 1.22ħ is not among them |
| pedagogy P13 | accept | re-teaching 16.1 | "As Section 16.1 noted, angular momentum in a plane points along the axis …; the cross product shows why, and the sign of m_l … is this direction"; torque gloss removed |
| pedagogy P14 | accept | electron "rotating" reads as an orbit | "an electron in an atom can carry angular momentum about any axis" |
| pedagogy P15 | accept | title claims more than the box shows | Derivation retitled "The commutator of two components" |
| build B1 | accept | \boldsymbol plain italic in print | \vect; bold italic confirmed in the PDF text layer |
| build B2 | reject | No symbol exists for the perpendicular component, and none should be invented; the label is clear | none |

Also fixed (no flag; common-block rule "no sentence opens with a cross-reference"): three sentences reworded
("As Section 16.1 noted, …"; "The wavefunctions that carry these values are found in Section 16.3, …"; "The
five cones of the Worked example appear in a side view in Figure 16.2").

Counts: science 7 accepted; numbers 5 accepted; style 26 accepted; pedagogy 15 accepted; build 1 accepted,
1 rejected. Deferred: none. Heading renames: none (the subsection headings are the packet's own suggestions).

## For the editor-in-chief

- Figure 16.1 is a new schematic (flat view, a × b as a dot in a circle). It needs the human review every
  schematic gets.
- P16.1 now uses BF3 with chosen direction vectors in a tilted frame of axes (no registry value: the 120°
  angle follows from the vectors and is the symmetry angle of a trigonal planar molecule).

## Builds and checks (2026-11-15)

- Compute script rerun; `build_figures.ps1` (ch16_02_cross: PDF + SVG, 17 text elements); both figures looked at.
- `si_comma_check`: 0 hits.
- `build_print.ps1`: veraPDF `PASS …\sandboxes\s162\book_print.pdf ua2`; no undefined references; the two
  remaining overfull boxes are in the Chapter 20 opener stub, as before.
- `column_gaps.py` pages 12–17 and 22–23: 0 columns with a gap over 10 percent.
- `prose_stats`: 3,555 words, median 21, short openers 0, colons 1.4 per 1,000, short pairs 0.
- `build_html.ps1`: "Conversion complete: No obvious problems". (A first version of the P10 displays with a
  bracket opened on one align line and closed on another gave eight MathParser "not_parsed" warnings; the
  displays now keep −ħ² apart as L̂xL̂yf/(−ħ²) = …, one balanced term per line, and parse.) Ch16.S2.html
  carries the vectors as Unicode bold italic in MathML.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch16\.S2|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own
  browser-pane tab, closed afterward; `axe.min.js` removed from `html/`): 19 pages, 76 runs, **0 violations**;
  overflow at 320 px only on `Chx1.html` (known front-matter issue).
