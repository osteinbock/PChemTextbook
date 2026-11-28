# Writer's note: Section 2.2 Expansion work and reversibility

Pilot run `pilot-2.2`, step 1 (writer), 2026-11-11. Model: claude-opus-5-5.
Paths below are relative to `design_samples/book_test/` unless they start with `work/`.

## Files written or changed

| File | What |
| --- | --- |
| `src/ch02_02.tex` | the section (label `sec-ch02-work`) |
| `src/ch02_02_exercises.tex` | 5 exercises (E2.1–E2.5) and 2 problems (P2.1–P2.2) |
| `src/ch02_02_solutions.tex` | full worked solutions for all 7 items |
| `compute/ch02/ch02_02.py` | every number; writes `compute/out/ch02_02.tex` (keys `w22-…`) and the figure |
| `figures/ch02_02_work_area.{pdf,svg,csv}` | the computed figure and its data table |
| `src/ch02.tex` | added `\input{compute/out/ch02_02}` after the header comment (as the packet allows) |
| `opchem-print.sty`, `book_html.tex` | new `\problem{label}{text}` command (see below) |

## Section at a glance

- Key idea; lead paragraph with the section's hook (1.24 kJ in one step versus 1.72 kJ
  reversibly for the same doubling of volume).
- Subsections: Work against a constant external pressure; Reversible change; Isothermal
  reversible expansion of an ideal gas; Why the reversible path gives the most work.
- Equations (numbered, all referenced later): `eq-ch02-work` (w = −∫p_ex dV),
  `eq-ch02-wconst` (w = −p_ex ΔV), `eq-ch02-wrev` (w = −nRT ln(V_f/V_i)), `eq-ch02-wrev-p`
  (pressure form).
- Boxes (4, no two of a type adjacent): Quick example (hydrogen from zinc and acid pushes back
  the atmosphere), Common misconception ("a gas that expands always does work, set by its own
  pressure"), Derivation 2.1 (`der-ch02-wrev`), Example 2.1 (`ex-ch02-compress`, one-step versus
  reversible compression; Your turn: a reversible expansion).
- Math notes (3, the book's first use of each): integral as the area under p_ex(V), building on
  Section 1.2 (main text); ∫dx/x = ln x with the cancelling constant and the area reading
  (inside the derivation); ln a − ln b = ln(a/b), ln(1/x) = −ln x and the sign of ln x
  (inside the derivation). The sign of w is then argued again in the main text in words, so a
  reader who skips the derivation does not lose it.
- Figure `fig-ch02-work-area`: two stacked panels, one column wide; the isotherm with (a) the
  one-step and (b) the two-step external pressure, work as shaded area. Alt text and long
  description are `\val{w22-fig-alt}` and `\val{w22-fig-long}`, generated with the numbers.

## Decisions and things I was unsure about

1. **Ideal-gas U depends only on T.** Used (ΔU = 0 for an isothermal ideal-gas change, so
   q = −w), stated as a fact with a one-sentence reason pointing to Section 1.2's molecular
   picture, as the packet asks. **Section 2.1 or 2.5 must carry this fact properly.**
2. **No symbol for a small amount of work.** The packet's notation list has no inexact
   differential (đw or δw). I avoided one: the text says "the gas receives the work
   −p_ex dV in this small step" and goes straight to the integral. Proposal for
   `spec/notation.md`: decide whether the book writes đ*w* (with a Math note on inexact
   differentials in 2.1 or 2.5) or avoids it throughout.
3. **Notation proposals for `spec/notation.md`** (not edited, per the packet):
   - *p*<sub>ex</sub>: external (opposing) pressure, upright subscript (IUPAC Green Book practice).
   - *w*<sub>rev</sub>, *q*<sub>rev</sub>: work and heat on a reversible path (descriptive
     subscript; *q*<sub>rev</sub> is also needed in Section 4.2). Used only in the inequality
     of the last subsection.
   - Subscripts i and f (initial, final) are approved by the outline; I also apply them per
     step in the solution to P2.1 and per process in P2.2.
   - The piston area has no symbol: it is spelled out in words, as the packet prefers (no
     collision with Helmholtz *A*).
4. **"Most work" argument.** The text proves it exactly for staircase paths (each step's
   external pressure lies on or below the isotherm), states that it holds for every path because
   an expanding gas cannot push back a higher external pressure, and says in one clause that the
   complete proof uses the second law (Chapter 4). The common textbook argument
   ("p_ex ≤ p at every stage") is shaky for a fast expansion, where the gas pressure is not
   defined; I preferred not to rest the claim on it. A science checker may want to look at this
   wording.
5. **Section cross-references to sections that do not exist in the test book** (1.2, 2.1, 2.4,
   4.2/4.3, Chapter 4) are plain text, like the chapter stub's own opener. `\ref` would give
   wrong numbers: in the test book the speeds section is 1.1, not 1.2. Only references inside
   2.2 use `\ref`.
6. **Problems need their own numbering** (formatting.md §1: P2.1). No `\problem` command
   existed, so I added a minimal one: `opchem-print.sty` (counter `problem`, label, garnet
   number, same look as `\exercise`) and `book_html.tex`, next to the HTML `\exercise` (it stores
   the number for `\solution` and sets the `\hypertarget`). The packet named
   `opchemhtml.sty.ltxml` for new commands, but the HTML `\exercise` and `\solution` live in
   `book_html.tex`, so the twin belongs there. Labels use the packet's `exr-ch02-` prefix for
   problems too.
7. **Guard digits in displayed arithmetic.** Intermediate values (nRT, logarithms, the
   fractions 1 − p_f/p_i) are written to 4 significant figures so that every multiplication shown
   in the text reproduces the rounded result (for example 2.494 kJ × 2.303 = 5.74 kJ; with 3
   figures it would read 5.73). Final answers are 3 significant figures, from the inputs.
   The reversible-minus-one-step difference (0.48 kJ) is a difference of two 3-figure values,
   given to 2 figures.
8. **Unit conversion.** "A liter-bar is 100 J" comes through `\val{w22-lbar-j}`, computed from
   the definitions of the bar and the liter in the script, so no number is typed. Math-note
   statements such as "ln x is positive for x > 1" use pure mathematical numbers; I treated
   those as mathematics, not data.
9. **Exercise E2.4 (math skill)** routes even its pure numbers (limits 1, 2, 3, 6) through
   `\val`, to stay inside the "never type a number" rule.
10. **Figure y-axis label** is "Pressure/bar" rather than "Pressure, *p*/bar", because the
    dashed staircases are the external pressure *p*<sub>ex</sub>, not *p*. The caption says which
    curve is which.
11. **Figure fills**: FSU gold for the irreversible path's work and the gold tint for the extra
    reversible work, as the figure rules allow. The two areas are told apart by their boundary
    lines (garnet solid isotherm, steel-blue dashed external pressure) and by text labels inside
    the panels, not by the fill color alone.
12. **Misconception chosen**: "a gas that expands always does work, set by its own pressure."
    It is the error behind computing w = −pΔV with the gas pressure, including for free
    expansion. "The reversible path is the fast one" is handled in the text instead, with the
    voice's "not X but rather Y" sentence.
13. **Realistic contexts** without substance data: hydrogen from zinc and acid (lab),
    nitrogen compression (Example), argon (E2.3), an air compressor (E2.5), an idealized
    compressed-air energy store (P2.2, energy). All treated as ideal gases; no registry value
    beyond *R* was needed, so **no registry entries were added**.

## Length: under the page budget, and why I did not pad

- About 2,250 words of prose in the section including boxes (math tokens counted as one word;
  displays not counted), median sentence 20 words. The PDF text of the section is about 2,540
  words with display math and figure labels.
- In `book_print.pdf` the section runs from page 5 (under the chapter opener) to page 7
  (PDF pages 7–9), about 2.6 printed pages; the chapter summary and exercises start on page 7
  and end on page 8; solutions are on page 14.
- The packet asks for 5 ± 1 pages and 2,500–3,500 words. The word target is nearly met, but the
  page target is not: this layout (two columns, 10/12 Termes, US letter) holds about 900–1,000
  words per page, so 2,500–3,500 words fill only 3–4 pages. The two targets in
  `spec/style_guide.md` §13 are inconsistent with the adopted page design; one of them needs
  adjusting. The outline's scope is covered in full, so I stopped rather than pad (writer.md:
  "If the section is complete in fewer pages than budgeted, stop").

## Builds and checks

- `compute/ch02/ch02_02.py` runs clean; it asserts that no value contains a TeX special
  character (a `%` in the long description had silently commented out the rest of the line in
  the first run).
- `build_print.ps1`: three full builds, no undefined references, **veraPDF PDF/UA-2 PASS**
  each time (last: after the final edit).
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch2.S2 has its figure with alt
  text and the "Long description and data" table from the CSV; E2.1–E2.5 and P2.1–P2.2 number
  correctly and the solutions link to them.
- axe-core (browser pane, served from the already-running server on port 8765; the `static`
  preview started on 8766 but did not answer): first run on all 33 pages, 320 px and desktop,
  details open and closed: **0 violations in 132 runs**, but Ch2.S2 overflowed at 320 px by
  3 px. Cause: the display "= −2.478 kJ × 0.6931 = −1.72 kJ". Fixed by putting each step of
  that display and of the two similar displays in Example 2.1 on its own aligned line.
  After rebuilding both editions, the rerun gave **0 violations in 132 runs and no horizontal
  scrolling at 320 px** on any page, details open or closed. `axe.min.js` was removed from
  `html/` afterward.
- I rendered the figure and the PDF pages and looked at them: no overlapping labels; panel
  labels, state labels i and f, and the in-area text sit clear of the curves.

## Not done by me

- Ledger line and `process_diary.md` entry: the orchestrator writes these for each step
  (`ledger/README.md`); I did not touch them.
