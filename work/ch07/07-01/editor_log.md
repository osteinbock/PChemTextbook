# Editor log: Section 7.1 Partial molar quantities

Section editor (claude-opus-5-5), 2026-11-12, prompt `work/prompts/editor_common_v2.md` plus the
orchestrator's points to fix at the root. Sandbox `sandboxes/s71`. Files edited: `src/ch07_01.tex`,
`src/ch07_01_exercises.tex`, `src/ch07_01_solutions.tex`, `compute/ch07/ch07_01.py` (and its outputs),
`registry/data.json` (the writer's two Onuk et al. entries only).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The water curve has a shoulder; "falls ever more steeply" misdescribes it | Long description: "falls, steeply at first, then more gently through a shoulder in the middle of the range, and most steeply near pure ethanol, reaching 13.8 …" |
| S2 | accept | Measuring out the liquids does give % by volume; what fails is adding the volumes that went in | In practice: "cannot be found by adding the volumes of the ethanol and water that went in" |
| S3 | accept | Infinite-dilution value holds only while the solution stays very dilute | E7.3 solution: "as long as the solution stays very dilute" (with N1) |
| S4 | accept | Additive-volume mixture is a reference, not a limit or an end of a scale | "Two limiting cases" paragraph rewritten (with P3, St2) |
| S5 | accept | Both curves come from one fit, so the agreement is by construction | "Both curves come from one fitted density function, so they obey it exactly"; "which is the slope of the water curve there" (with P5) |
| S6 | accept | Same as B1 | Fixed under B1 |
| N1 | accept | 5.00 g MgSO4 per liter (0.042 mol/kg) lies outside the source's 0.001–0.03 mol/kg; three figures overstate the input | E7.3 now 1.00 g of each salt (0.0083 and 0.017 mol/kg, asserted inside the range); amounts to three figures, results to two (0.039 mL, 0.28 mL) |
| N2 | accept | E7.1 and Your turn last digits did not follow from the printed inputs | E7.1: V and contraction to whole milliliters (1052 mL, 32 mL), the precision four-figure inputs justify; Your turn: V_A, V_B printed to three decimals (18.092, 53.302), answers 517.4 mL and 11.2 mL now equal the fit; asserts compare printed with unrounded results |
| N3 | accept | Table 1 does not label its parentheses | Registry uncertainty strings for NaCl and MgSO4 reworded as suggested |
| St1 | accept | Water-into-ethanol "only" illustration mirrors Atkins Topic 5A | Sentence dropped; the paragraph ends on "depends on what it is added to"; water's value now appears only as a property of the figure's curve; key s71-VAinf-pct removed |
| St2 | accept | Same paragraph as P3/S4; "thus" did not follow; "far from it" had no number | Rewritten: pure-B end value, pure-liquid volumes, additive mixture as "a useful reference"; departure given as 3.5 mL in the opening example |
| St3 | accept | Lab narrative "we" | Passive for the standard procedure |
| St4 | accept | Five short "it" sentences in a row | Joined into two sentences |
| St5 | accept | Odd wording | "In a mixture, each component moves toward lower values of its own chemical potential." |
| St6 | accept | Comma-set list inside a comma sentence | Paired em dashes; "thus" to "hence" |
| St7 | accept | "Thus/therefore" outnumbered "hence/accordingly" | Two more "thus" changed to "hence" (G as a sum of shares; V_B sets the pressure response); the new tangent sentence also uses "hence" |
| St8 | accept | Tank is not in the previous paragraph | "at the start of this subsection" |
| St9 | accept | Announces the section's ending again | "This is a first sign …" cut, with the ungrounded "opposite directions" sentence (P1) |
| St10 | accept | Unused ρ | Dropped with St3 |
| St11 | accept | One-sentence paragraph that opened with a cross-reference | Joined to the paragraph after the figure, reworded to "… are plotted in Figure 7.1" |
| St12 | accept | End values repeated | Ethanol's end values replaced by a back-reference; water's given once |
| St13 | accept | Awkward order | "Both have the unit of a molar volume, cm³ mol⁻¹." |
| St14 | accept | Sentences opening with an equation reference | Reworded (fundamental equation, Eq. …; Because Eq. … holds …) |
| St15 | reject | Subsection headings are standard names (a quantity, an equation, a plain verb phrase), kept under the title principle of 2026-11-12; no heading renamed | None |
| St16 | accept | X is not in notation.md | Stated with the enthalpy, H_B and H = Σ n_J H_J, which follow notation.md §1 ("subscript species label"), plus "a sum of the same form for every other extensive property" |
| St17 | accept | °C without K | 25 °C (298 K) at first use in the text, in the caption and in E7.1; 60 °F (15.56 °C, 288.71 K) in the In practice box (new key s71-ip-Ktemp, from the registry's T_celsius_zero, two decimals as the input) |
| P1 | accept | Tangent construction stated without the connecting step and no figure | The sag given as a number (1.07 cm³ mol⁻¹ at x_B = 0.50, where V_m = 37.31; new keys s71-sag-*), the formulas introduced as the slope route, then the tangent evaluated at x_B = 1 and 0 to give V_B and V_A; "opposite directions" sentence dropped |
| P2 | accept | Step uses product and chain rules | "by the product rule and the chain rule (Section 2.5; P7.1)" |
| P3 | accept | Composition limit and model mixed | See St2 |
| P4 | accept | Answer depended on where the mole fractions are taken | E7.4: "taking the mole fractions at the middle of the step" |
| P5 | accept | Identity presented as agreement | See S5 |
| P6 | accept | Misconception box far from where the picture forms | Box moved to just after the figure discussion, before the general partial molar quantity paragraph; not adjacent to another misconception box |
| P7 | reject | Low-confidence suggestion; turning E7.1 into the reverse question is a rewrite, not a fix, and E7.1 adds the comparison with the pure-liquid volumes | None (N2 fixed its numbers) |
| P8 | accept | Skipped steps in E7.6 solution | Products shown (new key s71-e6-nBdmuB); kJ result before the conversion to J (new key s71-e6-dGmovekJ) |
| P9 | accept | Same as St8 | Fixed under St8 |
| B1 | accept | (a) on the dotted pure-ethanol line | Panel (a) y-range top raised to 60.3; label clear (rendered and checked) |
| B2 | accept | Labels at 7.5 pt | Four direct labels at 8 pt; no overlaps in the render |
| B3 | accept | Underscore read aloud in HTML table | CSV headers "Mole fraction of ethanol, xB", "Ethanol, VB/(cm3 mol-1)", "Water, VA/(cm3 mol-1)" |
| B4 | accept | Sentences opening with a cross-reference | All six fixed (lines on Figure, Section 5.4 twice, Eq. pmq-dg, Eqs. pmq-dg and gsum, Eq. pmq-gsum) |

**Counts.** Science 6 accepted; numbers 3 accepted; style 16 accepted, 1 rejected; pedagogy 8
accepted, 1 rejected; build 4 accepted. Nothing deferred.

**Orchestrator's points:** all addressed (tangent sentence and sag number: P1; limiting cases: P3;
E7.4 mole fractions: P4; E7.1 and Your turn digits: N2; MgSO₄ range: N1; In practice wording: S2;
long description: S1; Atkins-like illustration: St1; (a) label: B1; cross-reference openers: B4,
St14; X: St16; °C without K: St17).

**For the chapter notation batch (no flag, carried from the writer note):** species labels A and B,
J as running label, superscript * for pure substances, n_{J≠B} as a subscript; H_B now illustrates
the general partial molar quantity in place of X.
