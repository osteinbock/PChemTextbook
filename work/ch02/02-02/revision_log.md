# Revision log: Section 2.2 after the editor-in-chief's review

Pilot run `pilot-2.2`, revision step, November 11, 2026. Model: claude-opus-5-5. Rules read in
full: `CLAUDE.md`, `spec/voice_textbook.md` 0.2, `style_guide.md`, `formatting.md`,
`notation.md`, `figures_and_accessibility.md`, the packet, `agents/README.md`, `writer.md`,
`editor.md`, `revision_brief.md`. Files changed in `design_samples/book_test/` (BT):
`src/ch02_02.tex`, `compute/ch02/ch02_02.py` (so `compute/out/ch02_02.tex` and
`figures/ch02_02_work_area.{pdf,svg,csv}`), new `figures/src/ch02_02_piston.tex` (so
`figures/ch02_02_piston.{pdf,svg}`), `opchem-print.sty`, `opchem.css`. Exercises and solutions
are unchanged (no change made them inconsistent; E2.5 left as it is).

Comment numbers are those of `review_os.md`, "Comments in the PDF". Positions of the comments
without extracted text were read from the annotation rectangles in `book_print3.pdf`.

## Comments

| # | Change, or why not |
| --- | --- |
| 1 | Applied. Key idea: "while expanding". |
| 2 | Applied. The lead now states the expansion by its volumes and starting pressure ("an ideal gas at 2.00 bar that expands at constant temperature from 12.4 L to 24.8 L"); *n* and *T* appear only where the bath and the setup need them (Reversible change). |
| 3 | Applied. "Lowered gradually" claimed the full reversible work for any gradual path; now "lowered in a series of steps, the work grows with the number of steps, up to 1.72 kJ when the outside pressure matches the pressure of the gas at every stage. That limiting path, the reversible one, …". |
| 4 | Applied with 3 ("up to 1.72 kJ"). |
| 5 | Applied. "Light" dropped; the piston "slides without friction". |
| 6 | Applied as "for example, from the atmosphere, …" (spelled out; the book avoids "e.g." in prose). |
| 7 | Applied. The force-times-distance chain is now one sentence of ordinary length ("The work the gas does in pushing the piston outward is the force on the piston times the distance it moves, which equals p_ex times the small volume the piston sweeps out, dV."), with a new schematic, Figure 2.1 (item 7). |
| 8 | Applied. Math note: "Section 1.2 discussed an integral as the area under a curve." |
| 9 | Applied with 10. |
| 10 | Applied. "… gives the work in liter-bar, which equals 100 J." |
| 11 | Applied, spelling corrected: "… a gas that meets no opposition at all, such as an astronomical nebula expanding into empty space." |
| 12 | Applied ("however" deleted). |
| 13 | Applied. "Then p_ex = 0 and w = 0, regardless of how much the volume grows." |
| 14 | Applied. The italic statement now names who holds it: "Many students expect that a gas that expands always does work, and that the pressure of the gas sets the amount." |
| 15 | Applied. "Stop" (the marked word) replaced by "pin" ("A pin holds the piston in place …; When the pin is removed …"). |
| 16 | Applied. "The sudden expansion cools the gas, and heat from the bath then brings it back to 298 K." |
| 17 | Applied. The definition is now grounded in equilibrium: a process that keeps the system in equilibrium with its surroundings at every stage is a reversible change, because an infinitesimal change in an external variable reverses its direction; for the gas the variable is the external pressure, for heat the temperature of the surroundings. |
| 18 | Applied. The prose says "only the initial and final states lie on the isotherm"; i and f remain only as labels in the figure and its caption. |
| 19 | Applied. "During a one-step expansion, in contrast, the gas swirls and is out of equilibrium, so strictly its pressure, temperature and other state functions are not defined until it settles again. Only the external pressure has a definite value, …" |
| 20 | Applied. The caret sits at the opening of "Work along an ideal-gas isotherm"; it now says which path: "We now follow the reversible expansion, the limit of the staircases, and calculate its work. Because p_ex = p at every stage, …". The general definition stays in the subsection before (17). |
| 21 | Applied. The "where n is the amount …" clause is gone; the conditions are stated instead ("For an ideal gas at constant n and T that curve is the isotherm …"). |
| 22 | Applied at the place he marked, the end of Derivation 2.1, as one "Note that" sentence: "Note that we avoid writing the result as ln V_f − ln V_i, because the logarithm of a volume would introduce unnatural logarithmic units." The derivation itself no longer writes ln V_f − ln V_i (it goes from the integral straight to ln(V_f/V_i)), and the old "Notice that" in the log Math note is deleted, so the point is made once. |
| 23 | Applied. The second Math note no longer restates ln a − ln b = ln(a/b); the ratio rule is stated once, in the ∫dx/x Math note where it is first used. |
| 24 | Applied. The log Math note is now two sentences (sign of ln x; ln(1/x) = −ln x). |
| 25 | Partly applied. Checked: the isotherm and its −w = 1.72 kJ label appear in both panels, so the reversible expansion is not specific to panel (b), and the reference stays to the whole figure (now Figure 2.2, renumbered by the new schematic) with "the whole area under the isotherm in either panel". The comparison that follows now points to a panel: "the hatched region in Figure 2.2(a)". |
| 26 | Applied. The paragraph now starts with U(T) ("The internal energy of an ideal gas depends only on its temperature, because …"), then ΔU = 0 and q = −w, then "We can now account for the energy that the gas gives up as work, since heat from the bath replaces all of it." No colons left. |
| 27 | Applied. The display reads −w = ∫p_ex dV = p_ex ΔV ≤ ∫p dV = −w_rev, now introduced as the one-step case, "and the same holds step by step for every staircase". |
| 28 | Applied after the inequality: "Because w is negative for an expansion, a more negative w means more work done by the gas, and the reversible path has the most negative w of all." |
| 29 | Applied. "When the gas is compressed instead, the inequality reverses, because the surroundings must press harder than the gas …". prose_stats: no short paragraph openers left. |
| 30 | Applied in both editions: `\step` in `opchem-print.sty` adds 6 pt above "Your turn"; `opchem.css` gives the Your-turn paragraph (the last step of every Worked example) 0.9 rem above. |
| 31 | Applied. The closing paragraph has no colon. |
| 32 | Applied. "At constant temperature and between the same two states, the reversible work is the yardstick for real expansions and compressions." |
| 33 | Applied. Both forward pointers (Section 2.4, the Carnot cycle of Section 4.3) cut, and so is "the complete proof uses the second law (Chapter 4)". The section has no forward pointer beyond its own subsections. The section now closes on its own consequence. |
| 34 | Applied in the Key idea (so also the chapter summary): "the reversible one, during which the external pressure matches the gas pressure at every stage, yields the most work". |
| 35 | Applied (item 5 below). |

## Items 5–7 of the brief

| Item | Change, or why not |
| --- | --- |
| 5 Layout | "Your turn": see 30. Exercises (`opchem-print.sty`): each item gets 4 pt above it; the label sits in a 2.4 em hanging column so the text lines up beside it; the label is set at `\small`, like the other run-in labels (Key idea, Math), instead of full size; 2 pt below the "Section 2.2" group label. Body size and leading (10/12, as the text) unchanged. The HTML exercise list was not part of the comment and is unchanged. |
| 6 Originality | Figure redesigned (`compute/ch02/ch02_02.py`): the work the irreversible path gives up, the region between the isotherm and the external pressure, is hatched in garnet and labeled "work given up, 0.48 kJ" (one step) and "0.27 kJ" (two steps, one leader to each hatched piece); the work the path does is a plain gold-tint area. No light area under the isotherm, no darker rectangle. New value `w22-extra2`. Caption ("… the less work an expansion gives up"), alt text and long description (146 words) updated. The vertical-axis label is unchanged (still OS's question). |
| 7 Piston schematic | Drawn: `figures/src/ch02_02_piston.tex` (TikZ, Heros text, Termes math as in `carnot.tex`): cylinder, gas at pressure p, piston with rod, the swept slice dV, external-pressure arrows. Alt text, long description and caption ("Schematic, not to scale"). Lets the piston passage shrink to one sentence (7). Needs a human editor's look (figures §4). |

## Also changed, because of the comments

- Math note on ∫dx/x moved out of Derivation 2.1 to just before it (`formatting.md` §5a: never
  inside a box; this answers the editor's deferred question 4). The derivation refers to it.
- Colons: "Notice that … not the pressure of the gas, because …"; "ΔV > 0 and w < 0, so …; …,
  and …"; the units sentence in the first Math note; "dimensions check out, because …"; the
  displays of Eq. 2.1, 2.2 and 2.4 are introduced without colons.
- One "hence" fewer (the Math note), to keep the connective near its rate.

## prose_stats (`tools/prose_stats.py`)

| | Words | Median sentence | Short sentences per 1k | Short openers | Colons per 1k | Short pairs |
| --- | --- | --- | --- | --- | --- | --- |
| Before | 2,117 | 20 | 3.8 | 2 | 9.0 | 1 |
| After | 2,170 | 22 | 1.4 | 0 | 0.9 | 0 |

## Builds and checks

- `build_figures.ps1`: all compute scripts and TikZ figures built, including the new
  `ch02_02_piston` (PDF + SVG, 8 text elements). Looked at both Chapter 2 figures as rendered
  PNGs and in the HTML page; one round of fixes on the work-area labels (leader placement in
  panel (b), one leader per hatched piece).
- `build_print.ps1`: no Overfull or undefined-reference lines; **veraPDF PDF/UA-2 PASS**.
  Section 2.2 is on PDF pages 7–10 (folios 5–8), as before; exercises on page 10, solutions
  unchanged on page 16. Looked at pages 7–10, the "Your turn" spacing and the exercise layout
  at 200 dpi. Page 8 ends its right column early, because Derivation 2.1 does not fit and
  moves to page 9 (ragged bottom), and page 9 likewise before Example 2.1.
- `build_html.ps1`: completed, 33 pages, each one h1, no leftovers.
- axe-core 4.14 (`tools/axe/HOW_TO_AUDIT.md`) on Ch2.html, Ch2.S2.html, Ch2.Sx1.html,
  Ch2.Sx2.html, Chx1.html, Chx1.Sx1–Sx3.html (solutions), Ch1.S2.html and Ch1.Sx2.html (the
  exercise and Your-turn styles are shared), idx.html and index.html, at 320 px and 1000 px,
  details closed and open: **48 runs, 0 violations, no overflow at 320 px**. "Your turn" margin
  above: 16.2 px (Method and Answer 6.3 px). `axe.min.js` removed from `html/`.
- The port-8765 server was not running at audit time; the `static` configuration from
  `.claude/launch.json` was started for the audit and stopped afterward.
- Copies in `work/ch02/02-02/revised/`: the three .tex files, `ch02_02.py`,
  `values_ch02_02.tex`, `ch02_02_work_area.{pdf,svg,csv}`, `ch02_02_piston.{tex,pdf,svg}`.

## Questions for the editor-in-chief

1. The new piston schematic (Figure 2.1) needs a human editor's look (figures §4).
2. Comment 25: the reversible work appears in both panels, so the text keeps "Figure 2.2"
   (whole figure). Did you mean something specific to panel (b)?
