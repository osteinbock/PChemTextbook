# Editor log: Section 10.4 Activation energy and the Arrhenius plot

Editor (Claude Opus 5.5, `claude-opus-5-5`), prompt `editor_common_v4.md` plus the orchestrator's
points to fix, 2026-11-13. Sandbox `sandboxes/s104`. Files changed: `src/ch10_04.tex`,
`src/ch10_04_practice.tex`, `src/ch10_04_solutions.tex`, `compute/ch10/ch10_04.py`,
`figures/src/ch10_04_profile.tex`; `opchem-print.sty` copied from `book/` (9 pt captions).

## Decisions taken at the root

- **One reaction enthalpy for N2O4 <=> 2 NO2.** The text printed 57.3 kJ/mol (IUPAC data-sheet
  header), P10.4 57.1 (JANAF, as in 8.2). Both now print 57.1 kJ/mol (`s104-n4-dH`, JANAF formation
  enthalpies, 0.1 kJ/mol), the value of Section 8.2, and the text says so ("from the enthalpies of
  formation, the value of Section 8.2"). This keeps `prc-ch10-arr-percent`'s 7.7 %/K and 9.0 K equal to 8.2's printed
  values. Balance: 57.1 − 2.48 = 54.6 kJ/mol against the evaluated 53.7 (0.9 below, inside ±4.2);
  gap to ΔrH° 3.4, of which RT is 2.5. `s104-e4-H` removed. (8.2 itself still prints 57.11; the
  0.1 kJ/mol conversion of Chapter 8 is the orchestrator's, as the numbers checker noted.)
- **N2O4 as a consistency check.** "puts … to the test" became "offers a consistency check"; "The
  measured 53.7" became "The evaluated 53.7"; one closing sentence says the agreement checks
  consistency rather than testing the equation independently, because the evaluation links the
  forward temperature coefficient to a temperature-independent recombination constant (registry
  conditions of `kinf_iupac`).
- **Practice item added** (`prc-ch10-arr-slope`, first in the set): E_a and A from a least-squares line
  through the canister-B points drawn on the axes of Figure 10.1 (two points on the line, the
  1000 K scale factor, the intercept b = y1 − m x1 and A = e^b). Answer 14.2 kJ/mol,
  2.0 × 10⁻¹² cm³ molecule⁻¹ s⁻¹. Set is now 7 Practice items and 2 Challenges.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | 53.7 is R × E/R of the evaluated expression, tied to a T-independent recombination | "evaluated", "consistency check", one sentence on why (above) |
| science S2 | accept | Caption must say the curve is extended beyond its fit range | Fig. 10.3 caption: "fitted to measurements between 195 K and 420 K and is extended beyond them here"; long description likewise |
| science S3 | accept | Higher-barrier path dominates only if its A is larger | "gains faster on heating and, if its A is larger, comes to dominate" |
| science S4 | accept | Two E_a at 298 K (14.3, 15.2) in the set | C10.1 solution (b): 15.2 lies 0.9 kJ/mol above the fit (`prc-ch10-arr-percent`); different data (evaluation of older measurements vs the newer ones of the figure), agree in k at 298 K within 0.9% but differ slightly in slope, which sets E_a (`s104-p1-dEa`, `s104-p1-k298pct`) |
| science S5 | accept | ±200 K in E/R gives about ±2 kJ/mol | NO + O3 reverse barrier printed as ≈ 211 kJ/mol (sig 3); reverse exponential factor from 211 |
| science S6 | accept | Canister-A uncertainties run 4.0–5.1% | C10.2 prints "4.0–5.1%" (`s104-p2-ulo`, `-uhi`); solution uses "about 5%", 0.05, "some 40% of its value" |
| numbers N1 | accept | Standard error of ln A is 0.12 | A = 2.1 × 10⁻¹² and 1.3 × 10⁹ L mol⁻¹ s⁻¹; A computed from the printed intercept; Worked example now 52% |
| numbers N2 | accept | 1.4% is not "within 1%" | Your turn: "1.4% above the fit" |
| numbers N3 | accept | as science S6 | as science S6 |
| numbers N4 | accept | 0.48 has two figures | Lead ratio 2.8; Your turn ln(k2/k1) from the two rate constants |
| numbers N5 | accept | Two ΔrH° for one reaction | One value, 57.1, with its source (above) |
| numbers N6 | accept | −1710 K reads as four figures | $-1.71\times10^{3}$ K |
| numbers N7 | accept | Factor should follow from printed 10.9 kJ/mol | `s104-m-no` from the printed E_a: now 1.17 |
| numbers N8 | accept | Mean of printed values is 15.55 | Decimal mean, half up: 15.6 |
| numbers N9 | accept | Double rounding | `s104-e6-pct` from the unrounded factor: 36% |
| numbers N10 | accept | Hand-typed restatements | "nearly twice as large" cut; "more than a factor of three" → "by this factor"; "a third" → `s104-p2-dlnpct`; long-description tick and axis values built from TT1, TT2, Y1, Y2 and the registry ranges |
| style S1 | accept | Second forward pointer to 10.5 | Parenthetical (Section 10.5) cut at the high-pressure limit; the pre-equilibrium pointer stays |
| style S2 | accept | Speculation about weighting | Said plainly: a fit weighting each point by its stated uncertainty gives 1711 K (`s104-f-EoRw`), closer to the published value |
| style S3 | accept | 41 words | Split into two sentences |
| style S4 | accept | "near … close to" | "near 49.5 kJ/mol and temperatures near room temperature" |
| style S5 | accept | Spell out four | Script writes the word ("four") |
| style S6 | reject | Not near-identical to McQuarrie & Simon 28.7 (verb "climb" states a direction none has); orchestrator: keep unless near-identical | none |
| style S7 | accept | Clipped heading with a typed number | "What a small warming does to a rate constant" |
| style S8 | accept | "the other extreme" did not fit | "In the same way," |
| style S9 | accept | "about it by about" | "with a scatter of about 2% in k" |
| style S10 | accept | "The authors" had no antecedent | "The fit published with the measurements gave" |
| style S11 | reject | "at least about" is needed: the printed evaluated 53.7 lies 0.9 below ΔrU° = 54.6, so "at least" alone would contradict the paragraph above | none |
| style S12 | accept | "enormous" twice | "an equally large equilibrium constant" |
| style S13 | accept | Position reference to a box | "Derivation 10.1 shows" (`\ref`) |
| style S14 | accept | "N times smaller" is ambiguous | "a factor of 5.3 below its value at 298 K" |
| style S15 | accept | as numbers N10 | as numbers N10 |
| pedagogy P1 | accept | Linearization step not shown | align* display ln k = ln A + ln exp(−E_a/RT) = ln A − E_a/RT, and a clause writing E_a/RT as (E_a/R)(1/T) |
| pedagogy P2 | accept | Subtraction not shown | align* display ln k2 − ln k1 = …, then "factoring out −E_a/R gives" |
| pedagogy P3 | accept | A from the intercept not taught | Intercept ln A = −26.90 printed; "lies at 1/T = 0, far off the graph"; A = e^−26.90 × unit |
| pedagogy P4 | accept | Exponentiation and sign flip silent | Misconception: reorder the parentheses to absorb the minus sign, then take the exponential, which undoes the logarithm; Worked example Method: dividing by e^−x is multiplying by e^x |
| pedagogy P5 | accept (partly) | Link from slope to d ln k/dT | Definition sentence says "the slope of the Arrhenius plot there, written as a derivative with respect to T"; Math note writes the chain rule in general form. Math note not moved |
| pedagogy P6 | accept | as style S1 | as style S1 |
| pedagogy P7 | accept | Practice item needed the Challenge's derivation | `prc-ch10-arr-balance` states E_a = R(D + nT) for C(T/300 K)^n exp(−D/T) and points to `chl-ch10-arr-local`; its solution no longer derives it |
| pedagogy P8 | accept | No item on E_a and A from a plot | New `prc-ch10-arr-slope` (above) |
| pedagogy P9 | reject | The item practices applying Eq. 10.3 to an exp(+E/RT) form; the text gives only the result | none |
| pedagogy P10 | accept | One clause applies the general definition | "so there its local activation energy, Eq. 10.3, passes through zero and turns positive" |
| pedagogy P11 | accept | Three operations in one clause | align* display of RT² d ln Kc/dT = RT² d ln kf/dT − RT² d ln kr/dT = E_a,f − E_a,r |
| build B1 | accept | Hyphen for minus | `$\val{s104-r-y2}$` |
| build B2 | accept | Error bar hidden by marker | Open square (3.2 pt) with caps (2.2 pt); render checked at 800 dpi: bar and caps visible; caption and long description say "open square" |
| build B3 | accept | "reactants" 1.6 pt from the E_a,f arrow | Arrow moved to x = 1.45 cm, its label to 1.38 |
| build B4 | accept | ASCII units in CSV headers | Unicode headers (cm³, molecule⁻¹, 10⁻¹⁴, kJ mol⁻¹, en dashes); the curved CSV names both fit ranges and "extended" |
| build B5 | defer | Inline E_a/RT parses as (E_a/R)T in MathML; a book-wide convention, not this section's to settle | none |

Counts: science 6 accepted; numbers 10 accepted; style 13 accepted, 2 rejected; pedagogy 10 accepted,
1 rejected; build 4 accepted, 1 deferred.

## Deferred to the editor-in-chief

1. (build B5) Should inline E_a/RT be written E_a/(RT) book-wide (at least in Key ideas, which feed
   the chapter summary), since LaTeXML's MathML reads it as (E_a/R)·T?

## Checks after editing

- `python -I compute\ch10\ch10_04.py` runs cleanly; `build_figures.ps1` rebuilt all figures (the
  three ch10_04 figures rendered and inspected: 1234 K error bar and caps visible; "reactants" clear
  of the E_a,f arrow).
- Print (`build_print.ps1`, stale .aux/.toc/.idx removed first, `opchem-print.sty` from `book/`):
  `PASS …\sandboxes\s104\book_print.pdf ua2`; no Overfull boxes, no undefined references. Section
  on printed pp. 172–176 (practice and challenges from p. 176). `column_gaps.py --pages 173-178`:
  0 columns with a gap over 10%.
- HTML (copy of `build_html.ps1` with `latexml --timeout=2400`): "Conversion complete: No obvious
  problems". Axe (FILTER of the brief, own tab): 17 pages, 68 runs, 0 violations, no page wider
  than 320 px. `html\axe.min.js` removed.
- prose_stats: 2,815 words (target 3,200, range 2,560–3,840), median 20, 0 short openers,
  0.4 colons per 1,000 words.
