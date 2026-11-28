# Editor log: Section 4.1 Spontaneous change and molecular arrangements

Editor, Chapter 4 wave, 2026-11-12. Sandbox `sandboxes/s41`. Files changed: `src/ch04_01.tex`,
`src/ch04_01_exercises.tex`, `src/ch04_01_solutions.tex`, `compute/ch04/ch04_01.py`,
`figures/src/ch04_01_arrangements.tex` (and the regenerated figures, CSV and values file). No
registry entry changed.

**Shared `sig()`.** The script now imports `sig` from `compute/registry.py`; its local copy is
deleted. Diff of `compute/out/ch04_01.tex` before and after the switch alone: identical. No printed
value changed (the local copy here already rounded values of 100 or more, as numbers flag N6
found; the values that pass through `sig` at 10^n or more are 2987, 9050 and 10, and all three
come out the same). Values that changed later, because of accepted flags: `s41-ex-dStot` 0.580 to
0.58, `s41-yt-dStot` 0.250 to 0.25, `s41-e6-th-cold` 18 to −18, `s41-p2-pone` 1.91e−6 to 9.54e−7,
`s41-p2-log2` 0.3010 to 0.30103 (P2 answer unchanged, 7.32e6), `s41-fig-alt` shortened; new key
`s41-ex-M` (18.02).

**Registry check (`flags_registry.json`).** None of its ten findings touches a value this section
uses (no supercooled water, no copper, no 4.3/4.4 data); nothing to do here.

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The single most probable macrostate holds a vanishing share; the band near it holds nearly all | "passes into the macrostates close to the one with the most microstates … the macrostates far from it together hold a vanishing fraction" |
| S2 | accept | Same root; the logarithm, not the share, makes the choice of W irrelevant | Sentence rewritten: nearly all microstates belong to macrostates indistinguishable from equilibrium, and on the logarithmic scale the rest is negligible |
| S3 | accept | Work is one way to drive a nonspontaneous change, not the only one | "only when something outside drives it, for example a supply of work" |
| S4 | accept | Fixed-T approximation not good to three figures in the total | ΔS_tot printed as 0.58 J/K (sum of the printed terms, two decimals; with N1); the terms −2.83 and +3.41 stay |
| S5 | accept | The "because" clause asserted the ergodic idea as fact | Clause deleted; the sentence states the assumption only |
| S6 | accept | "Additive" was the wrong property | "because entropy is additive and" deleted (with P6) |
| S7 | accept | Table's last column dips for N = 4, 10 without explanation | Table note: for N = 4 and 10 the range holds only the even split, so the column falls before it rises (with P1) |
| S8 | accept | Proportional to ΔT only for small differences | Solution P1(e): "For small differences the entropy produced is proportional to ΔT" |
| S9 | accept | Printed factors did not reproduce the printed product | log10 2 printed to five decimals (0.30103); product computed from the printed factors (with N3) |
| S10 | reject | Section 3.1 in `book/src/ch03_01.tex` (lines 236–245) has the Common misconception "a large negative reaction enthalpy means a fast reaction"; the checker read the sandbox placeholder | Pointer kept; sentence reworded under P2/Y2 |
| S11 | defer | Mixing CODATA ions with JANAF KCl(s) gives 17.46 kJ/mol against about 17.22 calorimetric; the fix is a source choice for Chapter 3's registry entries, not mine to make | None; question for the editor-in-chief / registry agent |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Totals justified to two decimals and must equal the printed terms | `s41-ex-dStot` = dp(−2.83 + 3.41, 2) = 0.58; `s41-yt-dStot` = 0.25 |
| N2 | accept | Three figures in P1 need exact temperatures | Problem P1: "treat the temperatures as exact" |
| N3 | accept | Same as S9 | As S9 |
| N4 | accept | 90000 lacked the thousands comma | `\num{\val{s41-p1-Tsq}}` |
| N5 | accept | Typed minus sign | Script stores −18; exercise prints `\SI{\val{s41-e6-th-cold}}{\degreeCelsius}` |
| N6 | accept | Local `sig()` printed one digit too many on a carry | Local copy replaced by the shared `sig()` (handles the carry); no printed value changed |
| N7 | accept | CSV too coarse to recover the half-width | N = 1000 rows every molecule for fractions 0.40–0.60, every 25 outside |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| Y1 | accept | "Hence" at 2.6 per 1k | Ten down to three (narrower peak, overwhelming differences, consequence of the second law); others dropped or varied ("thus", "accordingly", "therefore") |
| Y2 | accept | "just as" clause read as circular | Merged with P2: "…not its speed; as Section 3.1 showed for reaction enthalpies, thermodynamics says nothing about how fast a change runs." |
| Y3 | accept | Ungrammatical | "the new state can be realized in overwhelmingly more ways" |
| Y4 | accept | Misattached clause, said twice | "The number of microstates that realize a macrostate is written W; the capital letter keeps it apart from the work w." |
| Y5 | accept | Clumsy double "share it"; vague filler | Suggested wording used |
| Y6 | accept | Unclear "It" | "The entropy gained is also larger…" |
| Y7 | accept | Anthropomorphism | "which does not enter ΔS_sur" |
| Y8 | accept | "times less than" imprecise | "smaller by a factor of about" |
| Y9 | accept | "very", no number | "Such fluctuations are real, and in systems of only a few molecules, like the ten here, they are common." |
| Y10 | accept | "really" | Word deleted |
| Y11 | accept | Section ended on a summary that also gave away E4.7(c) | KCl sentence and "direction of every change" sentence deleted; the section ends on the coffee line |
| Y12 | accept | Multiplication of W explained twice | Clause deleted at the first place |
| Y13 | accept | Paragraphs of 7–8 sentences | Split three: before "At the same time the macrostates…", before "The constant gives entropy the units…", before "Notice, however, that the law…"; the fourth (spontaneous change) shrank to five sentences under P2 |
| Y14 | accept | Four-digit counts without grouping | `\num{}` around 1024 (twice) and 90,000; the table's model integer typed as "1,000" in text (a `\num` there put math alone in a row-header cell, which axe flagged as an empty table header) |
| Y15 | accept | Title already changed by the launching session (pending the editor-in-chief); settled per task | None here; the subsection "The direction of change" kept (a generic phrase) |
| Y16 | accept | Hard-to-parse clause | Suggested wording used (E4.5 solution) |
| Y17 | accept | Misplaced "even" | "Even in the tiny cube of air, …" |
| Y18 | accept (in part) | Long sentences and a repeated number | Lead sentence split; 10^(1.81×10^23) now printed three times (lead, its derivation, W in the entropy subsection) instead of five (with P14); no further splitting |
| Y19 | accept | Announcement | Sentence deleted |
| Y20 | accept | Idiom, announcement | "The entropy of the surroundings explains why the coffee cools." |
| Y21 | accept | Mild anthropomorphism | "each in one of two halves"; "favor none" gone with S5; E4.2 solution "can occupy … as many cells" |
| Y22 | accept | "realize its state" vague | "in how many ways the molecules of a system, and their energy, can be arranged without changing what we observe" |
| Y23 | accept | Imperative in running text | "we line the N molecules up" |
| Y24 | accept | Redefinition of q | "where q is, as always, …" deleted |
| Y25 | accept | Alt text 168 characters; axis named a ratio as a count | Alt text 147 characters (B3 wording); y axis "Relative count, W/W_even" |
| Y26 | accept | P not in notation.md | Table headings without P: "All left"; "0.45 to 0.55"; the table note says both are probabilities (headings beginning "Probability," made the table 48 pt too wide for the column, so they were shortened) |
| Y27 | reject | "one" is a count that the model states directly, and style_guide §7 asks for words from one to nine; a `\val` would print the digit | None |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Same as S7 | As S7 |
| P2 | accept | Repeated Section 3.1's methane-and-spark example | Methane sentence deleted; pointer folded into one sentence (with Y2) |
| P3 | accept | E4.7 answered in the text | ΔS_sur of KCl (58.6 J/K) removed from the text, and the closing KCl sentence (part c) deleted with Y11; the dissolution enthalpy stays in the direction-of-change paragraph as given data |
| P4 | accept | Worked example skipped the amount and q = nC_p,mΔT | "250 g / 18.02 g mol⁻¹ = 13.9 mol … At constant pressure a heat q changes its temperature by ΔT = q/(nC_p,m) (Section 2.3)"; molar mass through `s41-ex-M` |
| P5 | accept | Sign juggling with Eq. for ΔS_sur not shown | Each body changes its entropy by the heat it receives over its temperature, ΔS_sur = q_sur/T; the hot body receives −q, the cold +q |
| P6 | accept | Same as S6 | As S6 |
| P7 | accept | 0.301 = log10 2 never said | Parenthesis: the exponent is log10 2, the power to which 10 must be raised to give 2 |
| P8 | accept | N_A (mol⁻¹) used as a count | N = nN_A in the text; 2^N instead of 2^{N_A} (text and E4.3 solution, which now writes Nk_B = nN_Ak_B = nR) |
| P9 | accept | Exponent rule unnamed | "using (ab)^N = a^N b^N" after the display |
| P10 | accept | 1/T previewed, then stated again | Pointer ends at "Chapter 23 develops the formula in full." |
| P11 | accept | Reversibility-to-zero step hidden | "If it created entropy, its reverse would destroy the same amount, which Eq. 4.x forbids, so it creates none." |
| P12 | accept | Box did not say where the look and the count agree | One sentence: a gas crowded into one half has less entropy because fewer microstates belong to that macrostate; there look and count agree, in the two cases below they do not |
| P13 | accept | Closing summary | As Y11 |
| P14 | accept | Number printed five times | As Y18; text refers back to "the enormous number of the opening" and "the vanishing probability quoted at the opening" |
| P15 | accept | P2(a) and P2(c) asked for different events | P2(a) now asks for one given half; answer 9.54 × 10⁻⁷ |
| P16 | accept | Rule behind the factor 10 not given | "because the width shrinks in proportion to 1/√N" |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | "ABCD" touched the divider and frame | Molecule letters set in TeX Gyre Heros Condensed (same family) at 8 pt; about 2.3 pt clear on each side |
| B2 | accept | Schematic scaled to 6.7 pt | Drawn at column width (246.7 pt against a 246.6 pt column), letters and key 8 pt, labels 9 pt |
| B3 | accept | Alt text over 150 characters | As Y25 |
| B4 | defer | Hyphenated section heading comes from the heading style in `opchem-print.sty`, which the section may not edit | None; for the orchestrator or style owner |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 9 | 1 | 1 |
| Numbers | 7 | 0 | 0 |
| Style | 26 | 1 | 0 |
| Pedagogy | 16 | 0 | 0 |
| Build | 3 | 0 | 1 |

## Checks after editing

- Compute script rerun (python -I); figures rebuilt and inspected (schematic 246.7 pt wide,
  letters 7.97 pt, no label touching a line).
- Print: veraPDF "PASS … book_print.pdf ua2"; no overfull box (a first rebuild found the table
  48 pt too wide with the longer headings; fixed).
- HTML: "Conversion complete: No obvious problems". axe (audit_all.js, FILTER for Ch4.S1, Ch4,
  Ch4.Sx*, Chx*, idx): 10 pages, 40 runs, 0 violations, no overflow at 320 px (a first run found
  empty-table-header from `\num{1000}` in a row-header cell; fixed). axe.min.js removed.
- prose_stats: 3,874 words (97 percent of the 4,000 target; scope complete), median 21,
  2.1 short sentences per 1k, 0 short paragraph openers, 0.3 colons per 1k.

## Questions for the editor-in-chief

1. **S11, KCl dissolution enthalpy.** The registry pairs CODATA ions with JANAF KCl(s) and gives
   +17.46 kJ/mol; the calorimetric value is about +17.22. Should Chapter 3's KCl(s) entry move to a
   compilation consistent with the ion values (CODATA, if it lists KCl(cr)), or the section print
   fewer figures? The sign and the argument are unaffected.
2. **B4, heading hyphenation.** Section headings hyphenate in print ("molecular ar-/rangements");
   a ragged-right, unhyphenated heading style is a change to `opchem-print.sty`.
3. **Notation proposals** from the writer note stand (N_L, N_cell, W_even, W_1, W_2, ΔS_sur,
   ΔS_tot, q_sur, T_hot, T_cold); P for probability is no longer used.
4. **Title** "Spontaneous change and molecular arrangements" is still pending approval.
