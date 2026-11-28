# Editor log: Section 8.4 Calculating equilibrium compositions

Editor agent (claude-opus-5-5), 2026-11-13. Sandbox `sandboxes/s84/`. Brief:
`work/prompts/editor_common_v3.md` plus the orchestrator's points to fix at the root. Files edited:
`src/ch08_04.tex`, `src/ch08_04_exercises.tex`, `src/ch08_04_solutions.tex`,
`compute/ch08/ch08_04.py` (and the regenerated `compute/out/ch08_04.tex`, `figures/ch08_04_ammonia.*`),
one new registry entry (`materials.haber_bosch.world_ammonia_production_year`, below).
`opchem-print.sty` copied from `book/` before the build (the sandbox copy predated the breakable
boxes and the display-break fix).

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | "steeply at first and then more slowly" describes a linear axis; the figure's axis is logarithmic | Now: each curve starts almost flat on the log axis, where y grows in proportion to p, then climbs more and more steeply; only the 600 K curve levels off within the range shown (checked against the CSV) |
| S2 | accept (part deferred) | The main error is the van der Waals B itself, not the higher virial terms | Paragraph says plainly that the size is a rough estimate, names the van der Waals B as the main error (ammonia the kind of molecule the equation describes worst, Section 1.4) and the higher virial terms as smaller at 200 bar; P (fugacity) solution (d) rewritten the same way. The registry holds no reference B or phi at 700 K (species.*.eos has only R), so the reference-EOS numbers (K_phi about 0.67, y about 0.33) are not used; deferred: add them to the registry? |
| S3 | accept | The pure-gas rule treats unlike neighbors as like ones; it does not ignore them | Text: "which treats its unlike neighbors as if they were molecules of its own kind", and later "surrounds each ammonia molecule, in a gas rich in hydrogen, with ammonia-like neighbors and so overstates its attractions"; same in the P (fugacity) solution |
| S4 | accept | The 30% is the ideal-gas value and the section later gives 34% | Opening: "30% ammonia if the gases are treated as ideal, and a little more for the real gases"; In practice: "only 46% of the feed would react in one pass for ideal gases" |
| S5 | accept | Monotonic Q holds for ideal gases | Math note: "For ideal gases Q(xi) rises steadily ..." |
| S6 | accept | The shift leaves more methane at 1 bar but less at 10 bar | Coupling sentence tied to 1 bar; new sentence with 10 bar from the script (32.5% left for reforming alone, 31.4% with the shift) |
| S7 | accept | Only temperature pulls the two reactions in opposite directions | Paragraph now opens on pressure acting on the reforming alone (the shift has none), then "Only the temperature pulls the two reactions in opposite directions" |
| S8 | accept | At 1.0e-6 mol/kg water's ions hardly change the pH, so P (acetic) did not show what it was chosen for | Molality lowered to 1.0e-7 mol/kg (script): approximation pH 5.89 (impossible), cubic pH 6.80, water supplies 39% of the H+, acid alone pH 7.00; solution says so |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Shift extent printed to two figures under three-figure amounts | sig(r2, 3): xi_2 = 0.397 mol; H2 per CH4 3.35; P (shift) inputs 0.588, 1.62, 3.35, 0.397 and results 0.483, 0.105, 82%, 3.83 |
| N2 | accept | 2 x 164.38 = 328.76, not 328.75 | Reaction Gibbs energy computed from the printed formation value |
| N3 | accept | Section 8.2 prints the same factor as 4.00 x 10^4 | Mantissa to three figures |
| N4 | accept | Brief: print the shift K as 8.2 prints it | K_2 at 800 and 1200 K (and K_1 beside them) to three figures, 4.23 and 0.729; K of P (shift) at 600 K 28.4 (P's quadratic and answers follow). The 1000 K reformer keeps the chapter's two figures (K_1 = 26, K_2 = 1.4) |
| N5 | accept | Typed strings in the script | Derived from the constants: first midpoint, tolerance (now 0.001, see P2), 600/800 K, 800/1200 K, 1 bar, the 2/3 limit (Fraction), the acetic-acid molality, the E1 total, E4's limit, 298.15, 25 degC, the reformer table's 3 mol and 4 mol (\val{s84-r-steam}, \val{s84-r-n0tot}) |
| N6 | accept | The year 2018 was typed and the registry did not hold it | New registry entry `materials.haber_bosch.world_ammonia_production_year` = 2018 (source: the same briefing, Figure 2 note, p. 6, as quoted by the registry check N1 and confirmed by this section's numbers checker; added_by editor 8.4); the script reads it. The conditions field of `world_ammonia_production` ("as stated in 2020") still needs registry N1's fix at the merge; it is not this section's entry and a changed value would conflict in `registry_json.py merge` |
| N7 | accept | The 1 bar extent printed at two precisions | One key, three figures (0.00604), in both places |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | An extent is not a Gibbs energy | "The extent at 1.00 bar marks the minimum of the Gibbs energy that Section 8.1 plotted ..." |
| S2 | accept | Misdescribed where the totals sit (same as orchestrator point and P3) | "each mole fraction has the total 4 - 2x in its denominator, twice under ammonia and four times under the reactants, which leaves (4 - 2x)^2 on top" |
| S3 | accept | Invented motive | "A feed lean in hydrogen, 1:2, replaces ..." |
| S4 | accept | Ellipsis misreads | "where a reactant runs out" |
| S5 | accept | "win back the yield" twice | Figure paragraph ends on the curve shapes; the box keeps the one sentence |
| S6 | accept | Five mole fractions in one sentence | Equilibrium y_B column added to the reformer table; sentence now gives methane left, "hydrogen makes up more than half of the gas (Table)", and the H2 yield |
| S7 | accept | Two "it"s, hidden steam effect (with P8) | "The shift removes carbon monoxide, which lowers the reforming quotient, but it also adds hydrogen, which enters that quotient cubed, and uses up steam, which stands in its denominator; at 1 bar ... the last two effects win." |
| S8 | accept | Topic sentence did not fit (with science S7) | See science S7 |
| S9 | accept | Conditions as agent; 46% is not "so little" | "Even if the gas reached equilibrium ..., only 46% of the feed would react ..."; "Because a single pass leaves more than half of the feed unreacted" |
| S10 | accept | Unidiomatic, stacked quantifiers, repeated reforming fact | "on which the food of about half of the world's population depends. The synthesis uses about 1.8% of the world's energy output, most of that to make the hydrogen by steam reforming." |
| S11 | accept | Brief: at most one forward pointer; pointers to this section's own exercises are not forward pointers | The one in-section forward pointer ("the water-gas shift below") replaced by the reaction itself; the three exercise pointers kept. The section now has no forward pointer |
| S12 | reject | Standard name of the topic (and the section's \term); the title rule exempts standard names, and the brief says keep it | Heading kept. Note for the editor-in-chief: the checker recalls Levine §6.5 "Simultaneous Equilibria" (not verified) |
| S13 | accept | Repetition; the example's quadratic is solved by a square root | "because its equation in the extent is only a quadratic" |
| S14 | accept | "Shortcut" used for two different things | 'The "x is small" approximation of general chemistry ...' |
| S15 | accept | Not "formation entropies" | "standard enthalpies of formation and the standard entropies" |
| S16 | accept | Roadmap sentence | "The same bookkeeping explains why the ammonia plants whose product feeds about half the world run as they do." |
| S17 | accept | Number mismatch in the key idea | "turns each equilibrium constant into an equation in the extents, and the root ..." |
| S18 | accept | A real misconception, the natural home for the fingerprint | Box: "the composition is set not by K alone but rather by K together with the pressure"; "therefore" to "hence" in the limits paragraph |
| S19 | accept | Eight-sentence paragraph | New paragraph at "Inserting the root back" |
| S20 | accept | "number of moles" belongs at amount of substance; redefinition | "which changes by Delta nu_g xi (Section 3.1)" |
| S21 | accept | a, w, h, c collide with notation.md | Exercise and solution rewritten with activities a_H+, a_A-, a_OH-, a_HA (notation.md a_B with a label) and b_acid |
| S22 | accept | "per mole of water" read as a unit of x | "Starting from 1 mol of pure water vapor at 1 bar, write the equilibrium condition in x" |
| S23 | accept | Idiom for forces | "differ only in sign" |
| S24 | reject | The three B values are needed for P (fugacity), which reuses them, and the three phi values let a student reproduce K_phi; they sit in two sentences, one per kind | No change |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Function not named, two names for Q | Math note: "the function is Q - K"; walkthrough uses Q throughout and states the sign of Q - K at the first midpoint |
| P2 | accept | No stopping rule; ends silently skipped | "Its ends are never evaluated, because Q is zero at one and infinite at the other"; "Each step halves the interval, so n steps shrink it by a factor of 2^n. After 10 steps, a factor of 1,024, the interval is only 6.5 x 10^-4 wide, which fixes the root, x = 0.331, more finely than the two figures of K justify; further steps would add digits without meaning." The script now runs exactly these 10 steps without evaluating the ends, and asserts that the result agrees with a converged root to the printed figures |
| P3 | accept | Same as style S2 | See style S2 |
| P4 | accept | The step that makes both sides squares was skipped | New display 27K(p/p°)^2(1 - x)^4 = [4x(2 - x)]^2, then the positive square roots |
| P5 | accept | Inert gas without a number; the writer's finding missing | New paragraph: 0.40 mol argon with the 1:3 feed (stated in the script) keeps both sides perfect squares; y(NH3) 0.25 instead of 0.30; argon acts like a lower pressure (Section 8.2); only a feed ratio other than 1:3 gives a quartic. In practice: inert gases "build up in the loop and cost yield, as the argon above lowered the equilibrium ammonia fraction from 0.30 to 0.25, so a small stream of gas is purged" |
| P6 | accept | No exercise on two extents | New exercise exr-ch08-cmp-methanol (set up only): CO + 2 H2 = CH3OH with CO2 + H2 = CO + H2O from 1 mol CO2 and 3 mol H2; table, limits 0 <= xi_1 <= xi_2 <= 1 mol, both K equations; full solution |
| P7 | accept | Why the nested bisection always has a root | One sentence: for each xi_1 the shift quotient rises from zero to infinity on 0 < xi_2 < xi_1, and the reforming quotient runs from zero to infinity as xi_1 goes from 0 to 1 mol |
| P8 | accept | Same as style S7 | See style S7 |
| P9 | accept | The 1 bar against 200 bar contrast three times | Paragraph after the box no longer restates the pressures; it starts from the box ("This 100-fold rise ... is far smaller than the factor 4.00 x 10^4") |
| P10 | accept | Quadratic formula not named | "whose roots by the quadratic formula simplify to x = 1 +/- 2/sqrt(4 + s)"; the numeric quadratic line dropped (asserted in the script) |
| P11 | accept | Total row unexplained | \tablenote: the stoichiometric-number columns give Delta nu_g |
| P12 | accept | E (ratio) illustrates, does not prove | "as E8.n illustrates" |
| P13 | accept | Same as style S21 | See style S21 |
| P14 | accept | x_1, x_2 look like liquid mole fractions; the brief asks for xi_1, xi_2 | Reformer table, equations, limits and results in xi_1, xi_2 with amounts in mol (1 mol - xi_1, ...); results 0.985 mol and 0.397 mol. The single-reaction x = xi/mol stays (the brief names only x_1, x_2) |
| P15 | accept | Length: fix P1, P2, P5, P6 | Done; see Length |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | The sandbox style file predated breakable boxes | `book/opchem-print.sty` copied in; column_gaps rerun on the section's pages (result below) |
| B2 | defer | Paragraph spacing inside boxes is a style-file decision for the editor-in-chief | No change to the section |

## Orchestrator's points not tied to one flag

- Bisection (Q - K, one name, stopping rule, ends not evaluated): P1, P2.
- Square-root shortcut, inert gas, two-extent exercise, fugacity reason, Lewis–Randall wording, 30 against 34 percent, log-axis description, "for ideal gases", 1 bar against 10 bar, temperature not pressure, acetic-acid symbols, xi_1 and xi_2, the numbers flags, forward pointers, style flags, heading: as above.

## Length

prose_stats before: 2,318 words. After: 2,630 words, 117 sentences, median 20, 4 short sentences
(1.5 per 1k), 29 paragraphs, 0 short openers, 0 colons, 0 short pairs. The section is now just
inside the bottom of the ±20 percent band (2,560–3,840) of the 3,200-word target. The fixes added
about 300 words (argon paragraph, square-root display, bisection stopping rule, nested-bisection
clause, 1 bar against 10 bar). Nothing in the outline's scope is missing, so no words were added
for length alone.

## Builds and checks (2026-11-13)

- Compute script: runs clean, 214 values; all asserts pass (bisection after 10 steps agrees with
  the converged root to the printed figures; argon case quadratic agrees with bisection).
- build_figures.ps1: complete (ch08_04_ammonia unchanged in content).
- build_print.ps1: veraPDF `PASS ... book_print.pdf ua2`; no undefined references; no overfull
  boxes (the widened reformer table was 24 pt too wide; headings shortened to "Gas", "nu_B (1)",
  "nu_B (2)").
- column_gaps.py, printed pages 113–118: 0 columns with a gap over 10% (B1's 49% gap on p. 118 is
  gone with the breakable boxes).
- build_html.ps1: "Conversion complete: No obvious problems".
- axe (audit_all.js, FILTER `/^(Ch8\.S4|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 14 pages,
  56 runs, 0 violations, no page wider than 320 px (two rounds of fixes: the K_1 and K_2 displays
  and the methanol solution's displays were split into more align lines). axe.min.js removed.

## Deferred questions for the editor-in-chief

1. (Science S2) Add reference pure-gas second virial coefficients or fugacity coefficients of N2,
   H2 and NH3 at 700 K from the NIST WebBook reference equations to the registry, and compare them
   with the van der Waals estimate in the last subsection (the science checker's values give
   K_phi about 0.67 and y(NH3) about 0.33 against the text's 0.59 and 0.34)?
2. (Build B2) Paragraph spacing inside multi-paragraph boxes (style file, every box in the book).

## Notes for the merge

- Registry: new entry `materials.haber_bosch.world_ammonia_production_year`; apply registry-check N1
  to the conditions of `world_ammonia_production` in the book registry.
- History years 1908 and 1913 stay typed in the In practice box, as Sections 1.1 and 1.4 type
  theirs; the registry's history entries hold them in their statements only.
