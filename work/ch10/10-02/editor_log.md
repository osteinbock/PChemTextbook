# Editor log: Section 10.2 Concentration as a function of time

Editor agent (claude-opus-5-5), 2026-11-13, prompt `work/prompts/editor_common_v4.md`, sandbox
`sandboxes/s102`. Files changed: `src/ch10_02.tex`, `src/ch10_02_practice.tex`,
`src/ch10_02_solutions.tex`, `compute/ch10/ch10_02.py` (and the regenerated `compute/out/ch10_02.tex`,
`figures/ch10_02_*`). `opchem-print.sty` copied from `book/` before the build (captions at 9 pt).
No registry entries changed, no heading renamed.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | 300 s is 5.2 times the first half-life, but second-order half-lives double, so the ozone falls only 6.2-fold, 2.6 halvings; the caption contradicted the misconception box | Script: `s102-f2-fold` = 1 + k[O3]0 t (6.2) and `s102-f2-n` = log2 of the printed fold (2.6). Caption: "every 30 s for 300 s, over which the ozone falls about 6.2-fold, or about 2.6 successive half-lives, each twice as long as the one before" |
| S2 | accept | The 230-fold fall assumes instantaneous absorption; the label puts the peak later | Sentence now conditional: "If each dose of amoxicillin were absorbed at once, the level would fall by a factor of about 230 between two doses 8 h apart" |
| S3 | accept | Figure 10.1 starts at fraction 1 at t = 0 and marks the next dose at 8 h, so it models instantaneous absorption; caption said "after absorption" | Caption and long description state the model ("dose treated as absorbed at once, at t = 0; the rise while a real oral dose is absorbed is left out"); text says Figure 10.1 treats the dose so; Your turn says each dose may be treated as absorbed at once. The peak time (1–2 h) is not in the registry, so no number is printed |
| S4 | accept | "Drug elimination is first order" as a rule contradicts the ethanol box | "because that drug's elimination is first order" |
| S5 | accept | The reference is not living wood today (fossil and bomb carbon changed it) | Radiocarbon subsection defines the reference as living matter before the industrial era, with one clause on why; Worked example, P10.1 and C10.2 refer to that pre-industrial level; the Worked example says "the fraction relative to the reference" |
| S6 | accept | The slope −k[A]0 is negative; the rate k[A]0 is positive | "slope −k[A]0, whose magnitude k[A]0 is the initial rate of Section 10.1" |
| N1 | accept | Same as S1 | As S1 |
| N2 | accept | C10.2(a) printed four figures from a three-figure fraction, and two shift values that are a rounding artifact | (a) 9900 years "to the three figures of the fraction"; (b) ages from unrounded logarithms, kept to four figures only to show the shift (9849, 9901, 9953), and one shift value, 52 years either way; relative change 30/5700 = 0.53% |
| N3 | accept | C10.3 carried three figures from a two-figure rate; P10.5 and In practice use two | Times to two figures (6.8 h, 1.8 h, total 8.6 h, 7.5 h, 1.1 h extra); k printed as 1.45 h⁻¹ "or 1.4 h⁻¹ to the two figures of the rate (we carry the third figure below)"; results computed from printed values |
| N4 | accept | 30 mg dL⁻¹ h⁻¹ is a lower bound in the registry | P10.5(c): "a rate that habitual drinkers reach or exceed" |
| N5 | accept | 30/10 is the smallest ratio, not slowest-to-fastest | "differs at least 3-fold between the slowest of these and a habitual drinker" |
| N6 | accept | P10.2's solution took its 10 from P10.3's key | New key `s102-p2-rem` (100/`s102-p2-pct`), used in the P10.2 solution; `s102-p2-ln` computed from it |
| N7 | accept | "8 h" typed in the figure code | Figure 10.1's time axis, marked point, label text and long description read `s102-yt-h` |
| St1 | accept | Circular Key idea | "halves in a fixed time, the half-life $\ln 2/k$" |
| St2 | accept | Vague "direct reading"; awkward condition | Rewritten together with P6: "Over an interval Δt short compared with 1/k, the fraction of A that reacts, 1 − e^(−kΔt), is close to kΔt, so k is nearly the fraction lost per unit time" |
| St3 | accept | Dangling "most of it excreted unchanged" | "Amoxicillin leaves the body mostly unchanged in the urine, and its elimination half-life in adults, 61.3 min, gives k = 0.678 h⁻¹" |
| St4 | accept | Vapor-pressure analogy was a non sequitur where it stood | Moved to the semi-log paragraph: "just as the logarithm of a vapor pressure fell almost linearly with 1/T in Section 6.3" |
| St5 | accept | "With a as the symbol" reads as a stray article | "Writing the year with its unit symbol, a,"; P10.1 solution "where a is the unit symbol for the year" |
| St6 | accept | "then" three times | "The rate is therefore proportional to [A]², and the reaction is a second-order reaction" |
| St7 | accept | "Step" is the chapter's word for an elementary step | "each time the reaction takes place once"; "each reaction event uses one molecule of A" |
| St8 | accept | Crowded In practice box, nine numbers in one sentence, unit missing | Half-lives reduced to the first one (3.0 h from 120 to 60 mg dL⁻¹) and "each later one takes half as long as the one before"; unit added after 30 |
| St9 | accept | Serial commas missing | Added in the order list, Figure 10.1 caption and long description, P10.6 question and solution |
| St10 | accept | Process note about the book's data store | Sentence deleted; "The points are computed from the measured rate constant …" |
| St11 | accept | Convoluted comparison | "takes the same time to halve whatever concentration it starts from" |
| St12 | accept | Time per decade told three times | Sentence in the drug paragraph cut; the two-point paragraph now says "For amoxicillin a decade takes 204 min, so k = …" |
| St13 | accept | "Integrated law(s)" as a working term (Atkins 17B) | "The three solutions give a practical test"; "their solution has kt in place of 2kt" |
| St14 | accept | "On its own" and "independently" say the same | "reacts independently of the others" |
| St15 | accept | Bare c is the speed of light (notation §2) | P10.6 solution writes $c_\mathrm{N_2O_5}$; last sentence "the unit of the concentration … every logarithm" |
| P1 | accept | ln(1/x) = −ln x used unnamed | Named in the half-life derivation and in the radiocarbon age derivation, which now shows ln(N/N0) = −kt first |
| P2 | accept | "1/2 raised to the number of half-lives, whole or not" was asserted | e^(−kt) = (e^(−ln 2))^(t/t1/2) = (1/2)^(t/t1/2), using e^(ab) = (e^a)^b |
| P3 | accept | ∫dx/x = ln x without reason; x not tied to [A] | Math note: "because the derivative of ln x is 1/x …; here x stands for [A]" (still four sentences) |
| P4 | accept | "Only first-order reactions have one" contradicts Eq. 10.4 and Table 10.1 | "Only first-order reactions have a fixed one. For other orders t1/2 is the time to fall to half of the concentration at the start of the interval, and it changes as the reaction proceeds." |
| P5 | accept | Order read off 2A → products | "When 2A → products happens in a single encounter of two molecules of A, which only experiment can establish (Section 10.1), …" |
| P6 | accept | Short-time approximation used before it was introduced | Paragraphs reordered: short-time limit first (with k for amoxicillin), then the direct reading of k, then the long-time remark |
| P7 | accept | ln[A] of a concentration without Section 5.3's rule | "Inside the logarithm, [A] stands for the concentration divided by its unit, a pure number, as Section 5.3 required of a pressure; another unit only shifts the line up or down and leaves its slope unchanged" |
| P8 | accept | ln 10/ln 2 not shown | Math note adds "because each half-life lowers the logarithm by ln 2 and a factor of ten lowers it by ln 10" (no new symbol; n is amount of substance) |
| P9 | accept | Two small steps skipped | Zero order: "Separating the variables gives d[A] = −k dt, and integrating …"; second-order half-life: "so 1/[A]0 = 2kt1/2, and the half-life is" |
| P10 | reject | Suggestion to add items (separation in P10.1, a numeric second-order item, decades); the set (7 practice items, 3 challenges) covers the outline scope and P10.7 and C10.1 practice the integrations; adding items is beyond a minimal edit | None (worth a look by the chapter reader) |
| P11 | accept | A short run can pass for any order | "can pass for any of the three orders" |
| P12 | accept | "Calculate the concentration" when it is given | "Calculate the natural logarithm and the reciprocal of the concentration at each time, decide which of the three (the concentration, its logarithm, or its reciprocal) …" |
| P13 | accept | Same as N6 | As N6 |
| B1 | accept | "next dose, 8 h" sat on the decay line | Label below the line, with a leader to the point; rendered and checked |
| B2 | accept | Panel labels upper right (and mixed in Figure 10.2) | All labels "(a)", "(b)", "(c)" at the upper left, with headroom above the first points; the order each panel tests moved into the caption |
| B3 | accept | Figure 10.2 too tall for a laptop screen in HTML (1.5:1) | Two-column layout within the column width: (a) and (b) side by side above (c) at full width, 3.25 × 3.75 in (about 1.1:1) |
| B4 | accept | Figure 10.1 y labels not aligned | `fig.align_ylabels` (also panels a and c of Figure 10.2) |
| B5 | accept | LaTeXML parse failures of `\ln[\mathrm{A}]_0` | Braces (`\ln{[\mathrm{A}]_0}`) did not help (tested in the first rebuild); written `\ln\mathord{[\mathrm{A}]_0}` at the three places, which parses (tested on a small file) and prints the same |
| B6 | accept | Math piece ending on a dangling × | One piece, `$1.03\times\SI{39}{\second}$ ${}=\SI{40}{\second}$` |

## Counts

Science 6 accepted. Numbers 7 accepted. Style 15 accepted. Pedagogy 12 accepted, 1 rejected (P10).
Build 6 accepted. Deferred: none.

## Build and checks (2026-11-13, after all edits)

- `compute/ch10/ch10_02.py` reruns cleanly; every `\val` key used is defined. Both figures rendered
  and checked (labels clear of curves; Figure 10.2 now 540 × 551 px in HTML, was 696 px tall).
- `build_figures.ps1` done; `build_print.ps1` (final source, 41.9 min): veraPDF
  `PASS sandboxes\s102\book_print.pdf ua2`.
  Section 10.2 on PDF pages 174–178; `tools/column_gaps.py --pages 174-178`: 0 columns over 10 percent.
- HTML (scratch copy of `build_html.ps1` with `--timeout=2400`, 30.1 min): "Conversion complete: No
  obvious problems" (the four not_parsed warnings are gone).
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch10\.S2|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations, no overflow at 320 px; `html/axe.min.js` removed.
- `prose_stats`: 3,512 words, median sentence 21, 1 short opener (the table header row, a false
  positive), 0.6 colons per 1,000 words.

## Notes for the editor-in-chief

- The pre-industrial radiocarbon reference and the clause on fossil-fuel and bomb carbon carry no
  number and no registry source (the registry has none for the reference); the orchestrator asked for
  it. A source could be added to `nuclides.C-14` if wanted.
- The amoxicillin peak time (1–2 h after an oral dose, FDA label) is not stored, so the text states
  the instantaneous-absorption model in words and gives no fall from the peak.
