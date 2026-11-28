# Editor log: Section 17.2 Shapes and sizes of orbitals

Editor agent (claude-opus-5-5), 2026-11-15, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Sandbox `sandboxes/s172`; files edited: `src/ch17_02.tex`,
`src/ch17_02_practice.tex`, `src/ch17_02_solutions.tex`, `compute/ch17/ch17_02.py` (and its outputs).
The writer's draft is preserved in `work/ch17/17-02/draft/`.

## Root fixes (several checkers, one cause)

| Cause | Flags | What changed |
| --- | --- | --- |
| Angular-node count stated for Y_l^{m_l}, true only for real orbitals | sci S1, ped P1, ped P2, style S16, sci S8 (term part) | Count now stated for the real orbitals (Figure 17.3), with one parenthetical clause that a complex orbital with m_l ≠ 0 has only l − \|m_l\| such surfaces; "angular nodes" cited to 16.3, no second \term |
| Real p orbitals dropped 16.3's ∓ sign | sci S2, ped P3 | Adopted 16.3's convention (Y_1^{±1} = ∓ const sinθ e^{±iφ}): 2p_x = (ψ_{2,1,−1} − ψ_{2,1,+1})/√2, 2p_y = (iψ_{2,1,+1} + iψ_{2,1,−1})/√2, one sentence says the signs are 16.3's; C17.2 and its solution rewritten to match (checked by hand: both positive along +x, +y) |
| "Only the complex ones have sharp L_z" | sci S3 | Sharp L_z belongs to the complex orbitals and to 2p_z (m_l = 0); 2p_x, 2p_y are equal mixtures |
| Steps skipped or out of order | ped P4, P5, P6, P9, P16, sci/ped "squares" (style S25, ped P8) | r^{2l+2} and the centrifugal sentence moved after Eq. 17.4; aligned display for P(r)dr = R²r²dr × ∫∫\|Y\|² sinθ dθ dφ and R_1s = (4π)^{1/2}ψ_1s; l = n − 1 derivation now says why P ∝ r^{2n}e^{−2Zr/na0} and solves 2n = 2Zr/na0; chain rule named with 1.2's Math note; R_2p's factor r named for 2p_z; new Practice item P17.4 (2s peaks of He⁺ from dP/dρ = 0, script values); "squares" → probability densities \|ψ\|² (text and misconception) |
| Quick example nine lines, two calculations | style S10, ped P7, num N7 | Cut to one calculation, P(a0)dr = (0.541/a0)(0.0189 a0) = 0.0102, units on both factors |
| Repeats and paragraph shape | style S4, S5, S9, S12, S14, S20, S21, S26, S28, S18, sci S4, S6, S7 | See per-flag rows below |
| HTML reflow and headers | build B1, B2, B3 | Table headers carry text; Eq. 17.2 drops the arguments on its left side; Example 17.1 align starts with d/dr(...) on its own line; Eq. 17.6 uses stacked fractions; solution chains split at relation signs (P17.5, C17.1, C17.2, new P17.4) |

## Per-flag decisions

### Science (8: 7 accepted, 0 rejected, 1 deferred in part)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | l nodal surfaces only for real orbitals | Root fix above |
| S2 | accept | Formula labeled p_x gave imaginary p_y with 16.3's harmonics | Root fix above; 16.3's convention adopted |
| S3 | accept | 2p_z is real with L_z = 0 | Root fix above |
| S4 | accept | "adds a node" true only at fixed l | Text, Figure 17.2 caption, alt text: "for the same l" |
| S5 | accept | 3d_xy reach was max \|x\|, not distance | Script computes max √(u² + v²) inside the contour: 18 a0; 2p reach unchanged (9.1) |
| S6 | accept | IUPAC letters skip j | "continue alphabetically from g, skipping j" |
| S7 | accept | Rule is stated in 15.2 (and used in 16.1), not 14.3's body | Cites Section 15.2 with "because the Schrödinger equation is linear", and 16.1's ring functions |
| S8 | defer (glyph) / accept (term) | φ vs 16.3's φ-variant is a chapter-wide choice | \term{angular node} removed, 16.3 cited; φ glyph left for the chapter reader |

### Numbers (8: 8 accepted)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Same as science S5 | Long description: "reaching 18 Bohr radii from the nucleus" |
| N2 | accept | 17.1 prints 0.054% | sig(100 m_e/m_p, 2) = 0.054 (assert: same as 17.1's m_e/(m_e + m_p) form) |
| N3 | accept | 1.2 prints 1.128 | s172-c1-vratio to four figures |
| N4 | accept | One strain, one condition, order of magnitude | Text: "about 2 µm long" (s172-ecoli-about, from the stored range); P17.6 keeps the range "measured ... for one strain" |
| N5 | accept | Ratio 0.39–0.55 | Lead: "roughly half the length of an Escherichia coli bacterium" |
| N6 | accept | Band and Δn typed in the script | Read by regex from the registry entry's conditions field; assert that 25.5–26.6 MHz lies within 1 MHz of the band; Δn key now feeds the In practice formula |
| N7 | accept | Units missing | Quick example writes (0.541/a0) × (0.0189 a0) |
| N8 | accept | 3/2 printed as 1.50 and 3/2 | Text writes ⟨r⟩ = 3a0/2Z and 3n²a0/2; exact mean radii printed without implied zeros (13.5, 12.5, 10.5); C17.1 ratio "3/2"; s172-c1-ratio removed |

### Style (33: 33 accepted)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Lead firmer than data | Merged with numbers N5 |
| S2 | accept | Idiom | "that a measurement most often finds" |
| S3 | accept | Pointer to next subsection | "The label 1s names the ground state." |
| S4 | accept | Second forward pointer | Clause cut |
| S5 | accept | Math note restated 4πr²dr | Paragraph ends at "volume of the shell"; the Math note supplies 4πr²dr |
| S6 | accept | Not the same sphere | "A sphere of the same kind ... collected all the velocities with one speed" |
| S7 | accept | Tacked-on clauses | Two sentences |
| S8 | accept | Fourth 1.2 parallel | Peak-parallel clause cut |
| S9 | accept | Eight sentences, repeat of the lead | Place/distance restatement cut; reduced-mass sentence moved to the 1s paragraph |
| S10 | accept | Quick example too long | Root fix above |
| S11 | accept | "times less" | "19 times larger"; P17.3 solution "by a factor of 26"; Quick example comparison gone |
| S12 | accept | "There" misplaced; seven sentences | "The number l fixes ..."; new paragraph at "On a sphere alone ..." |
| S13 | accept | Long insertion | "the total is n², the sum of the first n odd numbers, 1 + 3 + ..." |
| S14 | accept | Three "Each" in a row | Rewritten; r^{2l+2} sentence moved (pedagogy P4) |
| S15 | accept | A node is a distance | "A distance at which ... is a radial node"; "a radius at which P(r) falls to zero" |
| S16 | accept | Stacked appositives | Superseded by the S1 rewrite |
| S17 | accept | Near straw man | "The radial node of 2s is required by the orthogonality of the s orbitals" |
| S18 | accept | "moves the electron outward" | Caption and alt text: "moves the distribution outward"; Example: "so it is found farther from the nucleus" |
| S19 | accept | Repeats r^4 point | "as for every orbital with l > 0" |
| S20 | accept | Double list | "grows from a0 for 1s to 4a0 for 2p and 9a0 for 3d" |
| S21 | accept | Binding-energy point twice; two "At large n" | End paragraph of the n² subsection cut; its 1/n² statement opens the Rydberg binding-energy paragraph |
| S22 | accept | Awkward | "Measured on the thermal scale of Section 0.1" |
| S23 | accept | Bracket is dimensionless | "the exact formula gives" |
| S24 | accept | Carbon core unintroduced | "The carbon core, which also has a net charge of +1" |
| S25 | accept | \|ψ\|², not ψ² | Merged with pedagogy P8 |
| S26 | accept | d paragraph says its point twice | m_l assignments follow the naming sentence; "two angular nodes (l = 2)" |
| S27 | accept | US usage d_xz | d_xz in both places |
| S28 | accept | "this picture" reversed | "not a question quantum mechanics can pose, because it assigns the electron no path" |
| S29 | accept (in part) | "we" rate low | "we find" (1s derivative), "we obtain" (real p combinations) |
| S30 | accept | Upright n, no panel letters | Figure 17.2: italic n, (a)–(c) at upper left (y ranges raised so the letters clear the curves), caption "(a) n = 1 ..."; Figure 17.3 caption says the axes are Cartesian coordinates in units of a0 |
| S31 | accept | Garbled labels | Merged with build B4 |
| S32 | accept | Notation memo; 17.1 already warns | "The radial wavefunction R_nl(r) of Section 17.1 is a function of r alone." |
| S33 | accept | Label only where it helps | "(Math skill)" dropped from the E. coli item; kept on the quadratic, F(ρ) and C17.1 |

### Pedagogy (16: 14 accepted, 1 rejected, 1 deferred)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | = science S1 | Root fix |
| P2 | accept | 16.3 terms angular node | Cited, no \term |
| P3 | accept | = science S2 | Root fix |
| P4 | accept | r^{2l+2} before P = r²R² | Moved after Eq. 17.4 |
| P5 | accept | dτ → r²dr in words only | Aligned display and R_1s = (4π)^{1/2}ψ_1s |
| P6 | accept | l = n − 1 steps skipped; chain rule | Added both steps; product and chain rules named |
| P7 | accept | Hidden cancellation; too long | Quick example now one step with units |
| P8 | accept | "squares" | \|ψ\|² in the shapes paragraph and the misconception |
| P9 | accept | No item on dP/dr = 0 | New P17.4: peaks of the 2s distribution of He⁺ (ρ = 3 ± √5 = 0.764, 5.24; 20.2 and 139 pm; outer peak higher by 3.7), all from the script; 7 Practice items, 3 Challenges |
| P10 | accept | 17.1 already warns about R | Merged with style S32 |
| P11 | accept / defer (form) | Re-teaches 16.3's cone | Cites 16.3's double cone for Y_2^0; "about 55 degrees" kept in words (notation.md reserves °, 16.3 prints \degree): for the chapter reader |
| P12 | accept | Reason missing | "because the Schrödinger equation is linear ... (Section 15.2)" |
| P13 | accept | Step from slope to bracket | f(n) − f(n + 1) ≈ −f′(n), power rule named |
| P14 | reject | Text already says normalized as 14.2 requires; deriving the constant is outside the scope and C17.1 practices the same integral | none |
| P15 | defer | φ glyph is the chapter reader's call (with science S8) | none |
| P16 | accept | Factor r unexplained | "Because R_2p is a constant times r e^{−Zr/2a0} (Table 17.2) and r cos θ = z" |

### Build (10: 10 accepted)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Math-only header cells | Table 17.1: "Shell, n", "Values of l", "Total, n²" (tabcolsep 4 pt so the table fits its column); Table 17.2: the n and l columns, which repeat the orbital label, were dropped to keep the table in one column, header "Radial function, R_nl/(Z/a0)^{3/2}" |
| B2 | accept | 341 px at 320 px | Eq. 17.2 as ψ_{nlm_l} = R_nl(r) Y(θ, φ); Example 17.1 align on three lines; Eq. 17.6 with stacked fractions |
| B3 | accept | Solutions page 564 px | P17.5 (a) split at = and −; F(1), F(2) at each =; C17.1 at each =; C17.2 (a) and (c) at each =; new P17.4 split |
| B4 | accept | "2px" read as pixels | "2p x", "2p z", "3d xy", "3d z squared" in alt text and long description |
| B5 | accept | Dotted curve through "(b)" | Dotted curve ends at P a0 = 0.70; its label and the peak label moved apart |
| B6 | accept | Alt text 165 characters | Shortened (script asserts ≤ 155) |
| B7 | accept | Long description 238 words | Rewritten, 149 words (script asserts 50–150 for all three) |
| B8 | accept | "psi" in CSV header | "density \|ψ\|² × π a0³" |
| B9 | accept | Upright n | Merged with style S30 |
| B10 | accept | Serial comma | Alt text and long description of Figure 17.2 |

## Totals

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 7 | 0 | 1 (S8, φ glyph) |
| Numbers | 8 | 0 | 0 |
| Style | 33 | 0 | 0 |
| Pedagogy | 14 | 1 (P14) | 1 (P15) |
| Build | 10 | 0 | 0 |

## Deferred to the chapter reader / editor-in-chief

1. **Azimuth glyph** (science S8, pedagogy P15): 16.3 writes φ as `\varphi`, 17.1 and 17.2 write `\phi`. One form for Chapters 16–17, recorded in notation.md.
2. **Angles in degrees** (pedagogy P11): 16.3 prints the cone angle with `\SI{..}{\degree}`; this section writes "about 55 degrees" in words because notation.md reserves ° for standard states.

## Other notes

- a0 stays 52.9 pm in the text (as 14.4 and 17.1); 52.92 pm appears only in the P17.3 solution, which now says why ("to four figures, so that the quotient keeps three").
- Phase convention for the chapter reader: the section now uses 16.3's Condon–Shortley sign throughout (Eq. 17.6, C17.2 and its solution).
- Length after editing: prose_stats 3,738 words (from 3,822), plus captions and tables; median sentence 22, 0 short openers, 3 colons (0.8 per 1,000). The cuts are the repeats the flags named.
- No registry entries were changed or added.

## Checks after editing (2026-11-15)

- `compute/ch17/ch17_02.py` reruns clean (all asserts, including the new ones on alt-text length, long-description words, the 2s peak derivative and the 26 MHz band); `si_comma_check`: 0 hits.
- Print: `build_print.ps1`, no undefined references, no overfull box in the section (the two left belong to later opener stubs); veraPDF: `PASS ...\sandboxes\s172\book_print.pdf ua2`; `column_gaps.py --pages 7-12`: 0 columns over 10%.
- HTML: `build_html.ps1`, conversion complete. axe (FILTER `/^(Ch17\.S2|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs): 0 violations; 320 px overflow only on Chx1.html (front matter, known). Ch17.S2.html and Chx4.Sx1.html now reflow.
- All three figures rendered and inspected after the changes.
