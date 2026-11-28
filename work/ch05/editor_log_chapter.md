# Chapter 5 editor log: chapter reader's flags

Chapter editor, 2026-11-12. Flags: `work/ch05/flags_chapter.json` (checker "chapter", 17 flags).
Working copy: `sandboxes/c05`. Files changed: `src/ch05_opener.tex`, `src/ch05_01.tex`,
`src/ch05_01_exercises.tex`, `src/ch05_01_solutions.tex`, `src/ch05_02.tex`,
`src/ch05_02_exercises.tex`, `src/ch05_02_solutions.tex`, `src/ch05_03.tex`, `src/ch05_04.tex`,
`src/ch05_04_exercises.tex`, `src/ch05_04_solutions.tex`, `compute/ch05/ch05_02.py`,
`compute/ch05/ch05_03.py`, `compute/ch05/ch05_04.py`. Exercises are cited as `\ref{exr-…}`, which
prints "E5.4" or "P4.2" in both editions (formatting §9 form).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener was the orchestrator's stub, without a number or section references | Opener rewritten: "Why it matters" (68 words) with the fuel-cell and Carnot limits through `\val{s51-fc-eff}`, `\val{s51-carnot}`, and what the chapter builds; "Before you start" (68 words) names Sections 1.3, 1.4, 2.2, 2.3, 2.5, 3.2, 3.3, 4.1–4.4 by `\ref` |
| C2 | accept | The lime example repeated the 4.4 problem step for step | Example 5.x now cites P4.x (`\ref{exr-ch04-thl-lime}`) for Δ<sub>r</sub>S° and the crossover; the new work is Δ<sub>r</sub>G° from Δ<sub>f</sub>G° and its check; the crossover is one sentence naming the temperature P4.x found, with "G does that bookkeeping in one function"; the three molar entropies (and with them CO<sub>2</sub>'s 213.785) left the example |
| C3 | accept | The one-mole doubling at 298 K was worked in 4.2, 5.1 and 5.2 | 5.1: the doubling is now the one of Section 4.2 (`\ref{sec-ch04-entropy}`), building on its 1.72 kJ of heat to give −ΔA; the repeated surroundings entropy dropped. 5.2: the vacuum paragraph cut to two sentences citing 4.2, keeping only the new point (each term is the reversible heat or work); its 1.72 kJ dropped (exr-ch05-max-free carries the numbers) |
| C4 | accept | 5.3 used "gas flows toward lower G<sub>m</sub>", which 5.4 owns and derives | 5.3: the two sentences deleted; the paragraph ends with a clause pointing to Section 5.4 |
| C5 | accept | 5.3 and 5.4 said opposite things about what tables list | 5.3 keeps its statement (tables list Δ<sub>f</sub>G°, not G<sub>m</sub>°); 5.4's sentence "Tables give μ° = G<sub>m</sub>° … standard Gibbs energy of formation" deleted, and its "no absolute zero" sentence now cites 5.3. 5.4 no longer relies on the element convention |
| C6 | accept | 5.3 repeated 5.2's reading-off of the slopes of G | 5.3: the total-differential argument replaced by "The same section read off its two coefficients as the slopes of G against its natural variables"; the numbered equations stay |
| C7 | accept | 5.3 recomputed Δ<sub>f</sub>G°(diamond) and repeated 5.1's rates point | 5.3: Δ<sub>f</sub>G°(diamond) taken from Table 5.x (`\ref{tab-ch05-gib-table}`; same 2.9 kJ mol⁻¹ from its own script), the ΔH, ΔS arithmetic removed (P5.x still gives the entropies it needs); the last sentence now cites Section 5.1 |
| C8 | accept | The ammonia example continues Example 3.x unannounced | 5.3 Example statement cites `Example~\ref{ex-ch03-cal-ammonia}` as the converter whose Δ<sub>r</sub>H° Chapter 3 found |
| C9 | accept in part | Orchestrator: match the precision Chapter 4 prints for water and CO<sub>2</sub> | 5.3: S<sub>m</sub>°(H<sub>2</sub>O, l) now 70.0, as 4.4 and 5.1 E3 print it (script rounds the input first; the 38.7 bar offset is unchanged). CO<sub>2</sub>: 213.785 no longer printed (C2). Not changed: O<sub>2</sub> 205.152 (5.1 E1) and diamond/graphite 2.38/5.74 (5.1 P1, 5.3 P1), registry precision kept in problems whose answers use the digits (P5.x is an uncertainty problem) |
| C10 | accept in part | Orchestrator: α printed as Chapter 2 prints it; one temperature label | Ocean exercise: α = 2.57e-4 K⁻¹ as Table 2.x prints it; ΔS<sub>m</sub> and q recomputed from the printed inputs (−0.464 J K⁻¹ mol⁻¹, 138 J mol⁻¹). The 1694 bar of water now carries 298.15 K in the lead and the misconception box, as in the Quick example and Table 2.x's note. α/κ<sub>T</sub> = 5.686 bar K⁻¹ kept: 5.2 quotes it "from the data behind Table 2.x", as Example 2.x itself prints 5.686 with the same words |
| C11 | accept | Same quantity printed with two precisions | 5.4 E4 solution: R = 0.083145 L bar K⁻¹ mol⁻¹, as 1.1, 1.4 and 5.2 print it (assert that T<sub>B</sub> is unchanged). Methane B′: 5.4 Example now says a fourth figure is kept for comparing the two routes (B′ also starts the trapezoid column, whose values carry four figures) |
| C12 | reject | Orchestrator's decision: cite Chapter 4 by `\ref` to its section labels, not its equations | Chapter 5 already cites every Chapter 4 result by section label; the one plain "Chapter~4" in the 5.1 lead is now `Section~\ref{sec-ch04-spontaneous}`. 5.1's first subsection keeps its own derivation, which treats the constant-volume and constant-pressure cases in one line |
| C13 | accept | The chapter's first ∫dV/V (5.2) had no support; 5.4's note re-explained 5.3's | 5.2: one clause gives ∫dV/V = ln(V<sub>f</sub>/V<sub>i</sub>) and points to the Math note of Section 4.2; 5.4's Math note now cites the integral of 1/x in 5.3's Math note |
| C14 | accept | p<sub>0</sub> beside p° | 5.4 Derivation and P5.x with its solution: p<sub>0</sub> → p<sub>1</sub>, f<sub>0</sub> → f<sub>1</sub> (listed notation, no new symbol) |
| C15 | accept | Drifts from listed notation (i = initial; Δν<sub>g</sub> of 3.1) | 5.2: "reference state" → "initial state" at T<sub>i</sub>, V<sub>i</sub>; 5.1 P2 solution argues with Δν<sub>g</sub> only, no n<sub>gas</sub> |
| C16 | accept in part | 5.4 E1(a) repeated 5.3's Quick example | 5.4 E1 rewritten: the cylinder at 200 bar and a vessel given by its chemical potential; (a) pressure from μ, (b) compare the μ and give the direction of flow. Same `\val` keys. Lesser pairs kept: 5.1 E4 and 5.2 E1 are reversible against free expansion, and the two ocean exercises ask for entropy (5.2) and Gibbs energy (5.3), each its section's skill |
| C17 | accept | Exercises cited by position break when items move | "the exercise on the methane fuel cell" (5.1 P2), "the previous exercise" (5.2 E5 and its solution), "the last problem of this chapter" (5.4 text) replaced by `\ref{exr-…}` |

**Counts:** 17 flags; accepted 16 (three in part: C9, C10, C16), rejected 1 (C12), deferred 0.

**Deferred to the part editor (not a flag):** the notation batch `work/ch05/notation_proposals_ch05.md`
(π<sub>T</sub>, w<sub>nonexp</sub>, w<sub>exp</sub>, Δ<sub>c</sub>, Δ<sub>f</sub>S°, Δ<sub>r</sub>A, G<sub>m</sub>°,
μ<sub>B</sub>°, μ<sub>B</sub><sup>id</sup>, μ<sub>B</sub>(1), formula labels on μ, the φ glyph, p′, T<sub>sur</sub>
and friends). Nothing was decided here; the drifts it lists (p<sub>0</sub>, subscript i, n<sub>gas</sub>) are
removed under C14 and C15.

**Not a flag, found in the audit:** after the merge, equation numbers have two digits, and three
displays overflowed 320 px by 1–7 px (Ch5.S3: eq-ch05-gtp-cond, eq-ch05-gtp-ghcp; Ch5.S4:
eq-ch05-fug-virial). The first and third are now two `align` lines, and the continuation lines of
the second are indented by `\quad` instead of `\qquad` (formatting.md, reflow at 320 px).

**Checks (2026-11-12):** the four compute scripts rerun; `build_figures.ps1`, `build_print.ps1`
and `build_html.ps1` in `sandboxes/c05`. veraPDF: `PASS …\sandboxes\c05\book_print.pdf ua2`; no
undefined references. Exercise references print as "P4.10", "P5.10" in both editions and link in
HTML. axe-core 4.14 on the 15 Chapter 5, solutions and index pages (FILTER
`/^(Ch5(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$/`), 60 runs at 320 and 1000 px, details
closed and open: zero violations, no page wider than 320 px. prose_stats: 5.1 3,940 words, 5.2
3,026, 5.3 2,710, 5.4 2,937; at most one short paragraph opener and 0.7 colons per 1,000 words
in each.
