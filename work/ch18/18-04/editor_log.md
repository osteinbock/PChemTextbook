# Editor log: Section 18.4 Labeling atomic states: term symbols and Hund's rules

Editor agent (claude-opus-5-5), 2026-11-15. Prompt: `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Sandbox `sandboxes/s184`. Files edited: `src/ch18_04.tex`,
`src/ch18_04_practice.tex`, `src/ch18_04_solutions.tex`, `compute/ch18/ch18_04.py`.

## Root fixes (one change each, covering several flags)

- **P18.4(e) signs** (S1, P2, N1): ΔS = +1 and ΔL = −1 for ¹D₂ → ³P₂.
- **P18.5(b) reason** (S2, P10): the decisive rule is that no electron changes its orbital (same
  configuration), which no spin–orbit mixing changes; the question now asks "which selection rules".
- **Table 18.1 built in the text** (P1): the Answer of Example 18.1 now fills the table column by
  column (M_S = 1: three pairs of different m_l; M_S = 0: shared m_l once, different m_l twice;
  the (0, 0) cell's three microstates named; M_S = −1 mirrors M_S = 1). C18.1 is now fair.
- **Exchange wording matched to 18.3** (S3, S4, P4, P5): "because their repulsion is smaller"
  deleted; misconception says "electrostatic energy of the electrons ... That energy".
- **Spin combinations pointer** (S6, P3): kept, worded as 18.3 words it ("the antisymmetric
  combination, which carries no net spin (S = 0), or one of the three symmetric combinations with
  S = 1, all of them given in Section 18.3"); the 18.3 editor is adding the three.
- **Mercury lamp** (S5, T11): the cascade sentence is replaced by the single-way-down argument.
- **Symbols and counts** (P6, T5, T1, N4): the Math note names the binomial's inputs in words (six
  spin–orbitals in place of the molecules, two chosen), so N means only the number of electrons
  (as in 18.3's N × N determinant). Small counts below ten are words in the prose; the script
  asserts each of them.
- **Term symbols** (T2): every term symbol is `${}^{3}\mathrm{P}_{0}$` (76 bare prescripts
  converted), and configuration and term are joined by a thin space (`\,`) as in 17.3 (25 places).

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Signs reversed against parts (a)–(d) | ΔS = +1, ΔL = −1 in P18.4(e) |
| S2 | accept | Mixing cannot supply a change of orbital | P18.5(b) solution rewritten around the orbital rule |
| S3 | accept | Contradicted 18.3's hedge | Clause deleted |
| S4 | accept | Same as S3 | "electrostatic energy ... That energy" |
| S5 | accept | Unsourced cascade; the yield argument is the real one | Two sentences rewritten ("slow per excited atom"; one line down, one photon) |
| S6 | accept (as briefed) | 18.3 editor adds the three symmetric functions | Pointer kept, worded to match 18.3 |
| S7 | accept | 18.3 defines a spin–orbital as a function | "Within a subshell a spin–orbital (Section 18.3) is fixed by its values of m_l and m_s" |
| S8 | accept | All three missing terms come from antisymmetry | "a less visible consequence of the same antisymmetry ..., from which the Pauli principle follows" |
| S9 | accept | Carbon has many levels | "the measured levels of carbon's ground configuration" |
| S10 | accept | 17.3 already terms the phrase | \term removed; "of the atom" added |
| P1 | accept | Table never built | Answer fills the table step by step (see above) |
| P2 | accept | = S1 | — |
| P3 | accept (as briefed) | = S6 | — |
| P4 | accept | = S3 | — |
| P5 | accept | = S4 | — |
| P6 | accept | N had two meanings | Math note in words |
| P7 | accept in part | Origin of 36 worth a clause; the 30/2 route would explain the count twice | Clause: as many as the placements of two distinguishable electrons that could share a spin–orbital |
| P8 | accept | Students ask which microstate is the ¹S | One sentence: only counts are sorted, states are combinations; "exactly one state"; "accounts for a ¹S term" |
| P9 | reject | P18.4(e) sets up P18.5, which adds the wavelength and the strength; editing the item is beyond a minimal fix | — |
| P10 | accept | Solution names two rules | "Which selection rules" |
| P11 | reject | Naming nitrogen's ⁴S would give away P18.2's answer; low confidence | — |
| P12 | accept | = S10 | — |
| P13 | accept | Re-teaches 17.3 | Photon reason and letter code cut to citations of 17.3 |
| P14 | accept | 13.3 already makes both points | Cites Section 13.3 for the fingerprint and (with 0.1) for k_BT in place of RT |
| P15 | accept | = S7 | — |
| P16 | accept | Expansion skipped | J(J+1) − (J−1)J = J² + J − J² + J = 2J |
| N1 | accept | = S1 | — |
| N2 | accept | Helium wavelengths are vacuum values | "(all three wavelengths in vacuum)" |
| N3 | accept | e/(hc) is not a wavenumber | "(1 eV)/(hc) = 8065.54 cm⁻¹"; quotients written as (a/b) eV in P18.6 and C18.3 |
| N4 | accept | = T1 | Counts in words |
| N5 | accept | Ratios inflated by two-figure mantissas | Both ratios from the exponents: C18.3 45 → 44 (solution shows exp(22.68 − 18.90)), In practice 5.2 → 5.1 |
| N6 | accept | Order-of-magnitude estimate | 5 × 10⁻⁵ eV; "more than 10⁴ times as much" (exponent from the printed values, robust to the one-figure rounding) |
| N7 | accept | Docstring incomplete | Docstring states the 0.0012 cm⁻¹ excitation-energy uncertainty |
| N8 | accept | Axis range typed twice | One TICKS tuple feeds the ticks, the caption key and the long description |
| T1 | accept | "These 5 levels are the five measured levels" | Counts below ten in words in text and solutions; digits stay in sums and products |
| T2 | accept | Two forms of term symbol | All `${}^{...}$`; separator `\,` as 17.3 |
| T3 | accept | Orbit imagery | "orbitals" |
| T4 | accept | Orbit imagery and a chopped reason | "move around the nucleus in the same sense, so they meet less often" (kept as "a rough picture") |
| T5 | accept | = P6 | — |
| T6 | accept | Said twice | First sentence and the two peeling sentences deleted; the Method keeps the procedure |
| T7 | accept | Said twice; "microstate" before its definition | Merged into one sentence |
| T8 | accept | ¹D before term symbols | "the lower of the two upper levels" |
| T9 | accept | Odd verb | "A term with 2S+1 = 1 is a singlet, and one with 2S+1 = 3 a triplet" |
| T10 | accept | Bare decimal fractions | 0.43% and 44% (script writes percentages) |
| T11 | accept | Garden path | Sentence replaced under S5 |
| T12 | accept | "spectrometry light" | Commas after both introductory phrases |
| T13 | accept | "times less" | "a factor of about 230 smaller" |
| T14 | accept | Few "we" | Two: "we apply the rule again", "we can set ... aside" (plus "We fill Table 18.1" in the new text) |
| T15 | accept | Odd image | "three times as many states in the upper levels" |
| T16 | accept | Not the instructor's word | "vacancies" |
| T17 | accept | Gaps in different units | Both gaps in cm⁻¹ with eV in parentheses |
| T18 | accept | = S7 | "Here a microstate, in the sense of Section 4.1, is ..." |
| T19 | reject | "Orbital, M_L" pairs with "Spin, M_S"; the proposed "Orbital total" is not clearer, and headers must keep text for the HTML header row | — |
| T20 | accept | Merriam-Webster | "severalfold" |
| T21 | accept | Odd collocation | "change steeply" |
| B1 | accept (fixed upstream) | postprocess_html.py updated by the orchestrator at 00:45 | Rebuilt; Table 18.1 header row checked (see below) |
| B2 | accept (fixed upstream) | Same update | Rebuilt; helium data table checked (see below) |
| B3 | defer | Book-wide: a `\termsym` command with a prescript structure in the PDF's MathML needs the style files (orchestrator/editor-in-chief) | — |

Counts: science 10 accepted, 0 rejected, 0 deferred; pedagogy 14 accepted (P7 in part), 2 rejected
(P9, P11); numbers 8 accepted; style 20 accepted, 1 rejected (T19); build 2 accepted (fixed by the
postprocess update), 1 deferred (B3).

## Builds and checks (final)

- Compute script rerun (all asserts pass); `si_comma_check`: 0 hits.
- Print: `PASS ...\sandboxes\s184\book_print.pdf ua2`; no undefined references; the two Overfull
  lines come from the Chapter 19 and 20 opener stubs; `column_gaps.py --pages 8-12`: 0 columns
  over 10%. Pages 8–11 inspected.
- HTML (rebuilt after the 00:45 postprocess update): "Conversion complete: No obvious problems";
  Table 18.1's first row is now `<th scope="col">` cells; the helium data table reads "1s2s ¹S₀"
  (no subscript).
- axe (`audit_all.js`, own tab, FILTER for 18.4): 19 pages, 76 runs, 0 violations; 320 px
  overflow only on Chx1.html (front matter, known). `axe.min.js` removed.
- prose_stats: 3,200 words (target 3,200), median 18, short openers 1, colons 0.3 per 1k.

## Deferred question for the editor-in-chief

- B3: should term symbols get a `\termsym{3}{P}{0}` command so that the tagged PDF's MathML binds
  the multiplicity to the letter (HTML already gives `mmultiscripts`)? Book-wide, Chapters 17–18.

## Not changed, for the chapter reader

- P18.4(e) and P18.5 still share carbon's ¹D₂ → ³P₂ (P9).
- The 18.3 pointer for the three symmetric spin functions depends on the 18.3 editor's addition.
