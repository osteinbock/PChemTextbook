# Editor log, Chapter 0 (chapter reader's flags)

Chapter editor, 2026-11-13. Flags: `work/ch00/flags_chapter.json` (22). Working copy:
`sandboxes/c00`. Files changed: `src/ch00_opener.tex`, `src/ch00_01.tex`, `src/ch00_02.tex`,
`src/ch00_02_practice.tex`, `src/ch00_02_solutions.tex`, `src/ch00_03.tex`,
`compute/ch00/ch00_02.py`, `compute/ch00/ch00_03.py`, and their outputs
(`compute/out/ch00_02.tex`, `ch00_03.tex`, `figures/ch00_02_area.{pdf,svg,csv}`).
Orchestrator's decisions applied as given (opener; Chapter 0 changes, not Part I; V_i, V_f;
notation batch deferred; steady state in plain words; misconception openers; g; printed inputs).

Summary: 19 accepted (C15 in part, C22 without an edit), 2 rejected, 1 deferred; the notation
batch, which is not a flag, is also deferred.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | "Many students" retired (style_guide §9, 2026-11-13); boxes must open differently | 0.1 box now opens "It is tempting to take the logarithm …" |
| C2 | accept | same rule | 0.2 box now opens "Some students read the slope …" |
| C3 | accept | same rule; third opener differs from the other two | 0.3 box now opens "A common reading of an approximation is that it is an error …" |
| C4 | accept | Franklin's numbers are guesses; no number in the field | Why it matters rewritten (65 words): Franklin's report (year via `\val{s03-fr-year}`), "two guesses and one assumption", film of `\val{s03-fr-dnm}` nm as an upper bound on the length of a molecule, then the three kinds of reasoning |
| C5 | accept | no Math note in Chapters 1–9 sends students to Chapter 0, so the promise is dropped | Before you start rewritten (64 words): prerequisites, who can skim, and the tools the chapter gathers in one place; no promise about Math notes |
| C6 | accept | 0.2's area repeated Section 2.2's example (1.00 mol, 298 K, doubling, 1.72 kJ) and printed nRT another way | 0.2 area case is now 0.500 mol at 400 K doubling from 8.00 to 16.0 L (nRT 1.66 kJ, area 1.15 kJ, bounds 0.832 and 1.66 kJ), computed in `ch00_02.py`; figure `ch00_02_area` redrawn and checked, alt text and long description regenerated |
| C7 | accept | four 0.2 passages nearly copied Math notes of 2.2, 2.3 and 8.3; Part I is final, so 0.2 changes | Base change now derived from $\ln x^n=n\ln x$ applied to $10^{\log_{10}x}$; slope paragraph told through the stone at steady speed; constant of integration explained with heights counted from the roof or the street; sum and constant-factor rule read backward from derivatives as areas |
| C8 | accept | notation.md §3 gives V_i, V_f, as 0.1 and 2.2 use | V_1, V_2 replaced by V_i, V_f in 0.2 text and in the solution of `prc-ch00-clc-triple` |
| C9 | accept | "rate constant" and "rate law" are Chapter 10's | Steady-state sentence in words ("reacts away much more readily than it forms"); exact treatment of a reaction now "the concentration of every species … at every moment"; the sentence on one algebraic rate law removed |
| C10 | accept | g printed as 9.80665 in 0.3 and 9.807 in 0.2 | `s03-gn` now 9.807, and 0.3's chains using g (characteristic height, mass of the atmosphere) start from 9.807; printed results unchanged |
| C11 | reject | checked: with the printed M = 28.96 g/mol, R and g the length is 8.44 km, so the printed result follows from the printed inputs; 8.43 km comes only from the unrounded registry M | no text change; comment and assertion added in `ch00_03.py` |
| C12 | accept | 0.3 used d sin θ/dθ, which 0.2 does not state | one clause: the derivative of sin θ is cos θ for an angle in radians, and cos 0 = 1 |
| C13 | accept | Δx² reads as Δ(x²) | (Δx)² and (Δx)³ in Eq. eq-ch00-est-taylor and the sentence after it; the wider third line overflowed at 320 px in HTML, so "+ ⋯" now takes a fourth line |
| C14 | accept | the text printed the answer of Challenge chl-ch00-est-barometer (c) | sentence ends at the 2% pressure drop; 170 m removed from the text |
| C15 | accept in part | C(d) repeated the Quick example's 2⁻¹² exactly; P(c) of the iodine item practices the Worked example's method with a new number, which a practice item is for | C(d) now asks for the area beyond 6.0 h (three half-lives, 12.5%), script and solution updated; P(c) unchanged |
| C16 | accept | the H–H and O–H derivation repeats Section 3.2 | Worked example quotes D(H–H) = 436.0 kJ/mol as a number, without the atomization argument; Your turn drops the two-step remark; the symbol D(H–H) stays until the part editor decides the notation batch |
| C17 | accept | exponent rules restated without a link to 0.1 | 0.2 paragraph opens "The rules that Section 0.1 gave for powers of ten hold for any positive base, …" |
| C18 | accept | no item used the product or quotient rule | P3 (`prc-ch00-clc-rigid`) gains part (b): the same gas behind a piston, 300 K, 10.0 L, volume growing at 0.050 L/min; quotient rule gives 0.025 bar/min, half the rigid rate; script and solution added |
| C19 | reject | the typed powers of ten are exact definitions of units (1 mL = 10⁻⁶ m³, 1 cm = 10⁷ nm, 1 L = 10⁻³ m³), not data or computed values; Part I types such factors too | none |
| C20 | defer | concerns `ch10_02.tex`, outside Chapter 0's files | for the Chapter 10 editor or part editor: point 10.2's "logarithm undoes the exponential" to Section 0.2 and its tangent approximation to Section 0.3 |
| C21 | accept | "very" is on the avoid list; the claim can carry its numbers | "One straight line thus serves up to |x| ≈ 0.14 or only up to |x| ≈ 0.02, depending on …" (values through `\val`; 170 m not reintroduced, C14) |
| C22 | accept, no edit | decision: print as Part I where the same quantity is meant, or at the precision the calculation needs | checked: Chapter 0 prints R one way, 8.314, in four-figure arithmetic; RT at 298.15 K is 2.479 kJ/mol as in Part I; nRT no longer shared with 2.2 (C6) |

## Deferred to the part editor

1. **Notation batch** (`work/ch00/notation_proposals_ch00.md`), not guessed: D(A–B) for a bond
   enthalpy (still used in Example 0.1), θ for an angle against the provisional Celsius θ, h for
   an altitude, and the rest of the proposals.
2. **C20:** Chapter 10's pointers for the logarithm and the tangent approximation (Chapter 10's
   files).
