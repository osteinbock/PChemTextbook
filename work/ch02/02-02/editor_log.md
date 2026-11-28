# Editor log: Section 2.2 Expansion work and reversibility

Pilot run `pilot-2.2`, step 3 (editor), November 11, 2026. Model: claude-opus-5-5.
Files edited in `design_samples/book_test/` (BT): `src/ch02_02.tex`, `src/ch02_02_exercises.tex`,
`src/ch02_02_solutions.tex`, `compute/ch02/ch02_02.py` (and so `compute/out/ch02_02.tex`).
The figure image itself is unchanged (no accepted flag concerned it); only its alt text and long
description, which are values, changed. A = accept, R = reject, D = defer to the editor-in-chief.
"Same as" means the problem was fixed once, under the flag named.

## Decisions

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | A | Sign error: the line contradicts the one before and the next | Derivation 2.1: `(\ln V_f - \ln V_i)`; the step now names the rule it uses (see P5) |
| S2 | A | `w22-qe-w` is in joules; the text printed kJ, a factor of 1,000 | Quick example unit `\kilo\joule` → `\joule` |
| S3 | A | Hand-typed and wrong (72%, not 68%) | `68\%` → `\val{w22-w1-pct}\%` |
| S4 | A | Alt text swapped the one-step and two-step values | Script: `w1` and `w2` swapped back in `w22-fig-alt` (now 1.24 and 1.45 kJ) |
| S5 | A | Slow with friction is still irreversible; contradicted the frictionless piston | "with or without friction" → "and without friction" |
| S6 | A | Work against a heavier load is not larger in general; only for the same ΔV | Misconception box: "The same gas pushing a loaded piston through the same change in volume does work $p_\mathrm{ex}\Delta V$ on it." |
| S7 | A | Opening sentence stated the misconception the box corrects | "A gas that expands against an opposing pressure pushes back …" |
| S8 | A | Capital P is undefined; pressure is p | `$p_\mathrm{ex}\ge p$` |
| S9 | A | "Stored work" implies the gas contains work (style_guide §9); ΔU = 0 here | P2.2(d) "fraction of the compression work"; solution (b) "the air delivers as much work as the compression took"; (d) "of the compression work" |
| S10 | A | 1.24 kJ follows only for an outside pressure equal to the final pressure | Lead: "against a constant outside pressure equal to its final pressure" ("outside" kept: the term is defined in the next subsection) |
| S11 | A | A suddenly expanding gas has no single temperature; the bath restores it | "Heat from the bath brings it back to 298 K." |
| S12 | A | Caption's "work done on the reversible path" reads as work on the gas | Caption: "the work done by the gas on the reversible path" |
| S13 | A | "This" pointed at w = −1.72 kJ, but the area is −w | "The work done by the gas, $-w$, is the whole shaded area under the isotherm." |
| S14 | A | The sign rule and ln(1/x) = −ln x need ln 1 = 0 and ln x increasing | Math note rewritten in four sentences: ln 1 = 0 gives ln(1/x) = −ln x; derivative 1/x > 0 gives the sign rule |
| S15 | A | "Most work / least work" holds only isothermally between the same two states | Closing sentence adds "at constant temperature between the same two states" |
| N1 | A | Same as S3 | (S3) |
| N2 | A | Same as S4 | (S4) |
| N3 | A | Same as S2 | (S2) |
| N4 | A | Same as S1 | (S1) |
| N5 | A | British spelling | "litres" → "liters" |
| N6 | A | Same as S10 | (S10) |
| N7 | R | Printed step works are correct; no arithmetic with the rounded volumes is displayed, and the difference lies within their three figures | none |
| N8 | R | The solution prints −2.40 L bar one step earlier, so the three figures of −240 J are visible; scientific notation would add clutter for no gain | none |
| N9 | R | `%` cannot pass through `\val` into alt text (TeX comment character); screen readers say "percent" either way | none |
| Y1 | A | Same as N5 | (N5) |
| Y2 | A | Sentence began with a cross-reference; "First, the sign." was a fragment | "Three things follow from Eq. 2.3. First, it fixes the sign of the work." |
| Y3 | A | Solution opened with a cross-reference | E2.5 solution: "The reversible isothermal work follows from the pressures by Eq. 2.4." Same rule, one more instance in the same file fixed: P2.1(c) "By Eq. 2.4, $w=…$" |
| Y4 | A | Same as S7 | (S7) |
| Y5 | A | Definition was a light rewording of Atkins's (CLAUDE.md rule 4) | "\term{reversible change}: the system stays in equilibrium with its surroundings at every stage, so the process can run backward along the same path." (the next sentence already gives the infinitesimal-p_ex test) |
| Y6 | A | Subsection title near-identical to an Atkins heading (rule 4) | Subsection renamed "Work along an ideal-gas isotherm"; derivation title kept (a generic description, not a heading match) |
| Y7 | A | Metal-in-acid gas-production setup mirrors a well-known Atkins example (style_guide §12) | Quick example now dry ice subliming in a room; same values, compute comment updated |
| Y8 | A | Same as S6 | (S6) |
| Y9 | A | Long description 181 words, limit 150 | Script: long description cut to 149 words (axes merged into one sentence, "lighter strip" sentence and a repeated phrase dropped); all axes, ranges and the three work values kept |
| Y10 | A | Serial comma | "$n$, $R$, and $T$" |
| Y11 | A | Missing serial comma; 45-word sentence | E2.2 split into a stem and three sentences, serial comma |
| Y12 | A | Serial comma | P2.1 pressures list |
| Y13 | A | Serial comma | P2.1 solution fractions list |
| Y14 | A | Defined term "external pressure" should replace "outside pressure" after its definition | Quick example: "Taking the external pressure as …" |
| Y15 | A | Paragraph carried two ideas | New paragraph at "Because the gas stays in equilibrium, …" |
| Y16 | A | Same as S12 | (S12) |
| Y17 | A | "We" as experimenter is lab narrative (voice §2) | "Splitting the expansion into two steps gets more work out of the same change." |
| Y18 | R | A one-clause forward pointer inside a "Notice that" guard, not an announcement; the suggested replacement is circular | none |
| P1 | A | Same as S1 | (S1) |
| P2 | A | Same as S5 | (S5) |
| P3 | A | Key idea dropped the isothermal, same-states condition and used "outside pressure" | Key idea: "… of all isothermal expansions between two states, the reversible one, with the external pressure matched to the gas pressure at every stage, yields the most work." |
| P4 | A | "Every other way" is false for non-isothermal paths and clashed with the conclusion | "every other isothermal way of expanding the gas" |
| P5 | A | The main text used log rules taught only inside a skippable derivation | Log-rules Math note moved out of Derivation 2.1 to just before the paragraph that uses it; inside the derivation the step names the rule ("using ln a − ln b = ln(a/b)"). The ∫dx/x note stays in the derivation; see deferred question 4 |
| P6 | A | Same as S14 | (S14) |
| P7 | A | Eq. 2.4 stated without the step V_f/V_i = p_i/p_f | "Because $pV=nRT$ is the same at both ends of an isothermal change, $p_iV_i=p_fV_f$, so $V_f/V_i=p_i/p_f$, and …" |
| P8 | A | Worked example (b) skipped the substitution and multiplying out | Two aligned lines added: $-p_f(nRT/p_f-nRT/p_i)$ and $-nRT+nRT\,p_f/p_i$ (one step per line for 320 px) |
| P9 | D | Page budget versus word budget is a spec question, not an edit; no padding | none; deferred question 1 |
| P10 | A | The area reading had no sign rule for a compression, used in Example 2.1 and E2.5 | Math note (first): "When the volume decreases, the integral runs from right to left and counts this area as negative, so $-w<0$." (now four sentences) |
| P11 | R | The limiting case belongs in the main text (style_guide §5, step 4) and the box uses it against the misconception; cutting either puts two boxes back to back or removes the box's counterexample | none |
| P12 | A | Same as S6 | (S6) |
| P13 | A | "Takes" is wrong for an expansion; holds at fixed n and T | "… so at a given amount and temperature, doubling the volume delivers the same work whether the gas starts in a small flask at high pressure or a large tank at low pressure." |
| P14 | A | Same as S12 | (S12) |
| P15 | R | Checked the rendered figure: the label sits above the isotherm in the white area, not inside the light strip | none |
| P16 | A | The math-skill item handed over the integral, so ∫dx/x was never practiced | E2.4 gains part (a): write the area under 1/x as an integral and evaluate it; old (a), (b) become (b), (c); solution (a) added |
| P17 | D | Replacing an exercise is new content, beyond a minimal edit | none; deferred question 2 |
| P18 | R | The solution says explicitly that p_i and p_f are a step's start and end, and parts (a)–(c) use numbers, so nothing can be mixed | none |
| P19 | A | Same as S3 | (S3) |
| P20 | A | Same as S2 | (S2) |
| P21 | A | Same as S4 | (S4) |
| P22 | A | Same as S8 | (S8) |
| B1 | A | Same as S4 | (S4) |
| B2 | A | Same as Y9 | (Y9) |
| B3 | D | figures §3 asks for "Pressure, p/bar", but the dashed lines are p_ex, which the section insists is not p; the writer chose "Pressure/bar" for that reason | none; deferred question 3 |
| B4 | A | Same as S3 | (S3) |
| B5 | A | Same as N5 | (N5) |
| B6 | A | Same as S8 | (S8) |

## Counts per checker

| Checker | Flags | Accepted | Rejected | Deferred |
| --- | --- | --- | --- | --- |
| Science | 15 | 15 | 0 | 0 |
| Numbers | 9 | 6 | 3 | 0 |
| Style | 18 | 17 | 1 | 0 |
| Pedagogy | 22 | 17 | 3 | 2 |
| Build | 6 | 5 | 0 | 1 |
| **Total** | **70** | **60** | **7** | **3** |

Distinct problems behind the 60 accepted flags: 37 (23 accepted flags duplicate another).

## Questions for the editor-in-chief

1. (P9) Section 2.2 fills about 3 printed pages (PDF pages 7–10, under the opener to the top of page 10) at about 2,400 words; the layout holds about 1,000 words a page. Should `style_guide.md` §13 budget sections in words (2,500–3,500, about 3–4 pages) rather than 4–6 pages?
2. (P17) E2.5 (reversible compression of air) nearly repeats Example 2.1(a) and P2.2(a); replace it with a short conceptual exercise on reversibility (for example, why a slow expansion with friction is irreversible)?
3. (B3) Should the figure's vertical axis read "Pressure, *p*/bar" as `figures_and_accessibility.md` §3 asks, even though the dashed lines show *p*<sub>ex</sub>, or keep "Pressure/bar"?
4. (P5) May a Math note sit inside a Derivation box (the ∫d*x*/*x* note in Derivation 2.1 does), given that `formatting.md` §5a says Math notes are "never parked in boxes" and §5 says a derivation may be skipped?

## Change not asked for by a flag

- Example 2.1(a), first display line `w = nRT ln(p_f/p_i) = 4.989 kJ × ln 5.00`: 312 px wide in
  the HTML at 320 px, over the about 300 px limit of `formatting.md` (equations reflow), and
  14 px wider than the page whenever a vertical scrollbar is shown (the audit script's
  `innerWidth` test does not catch this). Split at the second "=" onto its own aligned line.
  Found in the editor's own 320 px check; no text changed.

## Builds and checks after editing

- `compute/ch02/ch02_02.py`: runs clean; values unchanged except `w22-fig-alt` (order fixed)
  and `w22-fig-long` (149 words).
- `build_figures.ps1`: exit 0; `ch02_02_work_area.{pdf,svg,csv}` regenerated (image identical in
  content; looked at the rendered PDF).
- `build_print.ps1` (final run, after the last edit): no Overfull or undefined-reference lines;
  **veraPDF PDF/UA-2 PASS**. Section 2.2: PDF pages 7–10 (folios 5–8; page 7 shared with the
  chapter opener, the body ends near the top of page 10); exercises on PDF page 10; solutions on
  PDF page 16. Looked at pages 8–10 and 16.
- `build_html.ps1`: "Conversion complete: No obvious problems" (7 harmless image-sizing
  warnings); 33 pages, each one h1, no leftovers; alt text in `Ch2.S2.html` reads
  one-step 1.24 kJ, two-step 1.45 kJ.
- axe-core 4.14 (`tools/axe/HOW_TO_AUDIT.md`) on Ch2.html, Ch2.S2.html, Ch2.Sx1.html,
  Ch2.Sx2.html, Chx1.html, Chx1.Sx2.html (Chapter 2 solutions), idx.html and index.html, at
  320 px and 1000 px, details closed and open: **32 runs, 0 violations, no page wider than
  320 px** (and none wider than its client width). `axe.min.js` removed from `html/`.
- Final copies in `work/ch02/02-02/final/`: the three .tex files, `ch02_02.py`,
  `values_ch02_02.tex`, `ch02_02_work_area.{pdf,svg,csv}`.
