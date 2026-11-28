# Revision brief: Section 2.2 after the editor-in-chief's review

Written by the orchestrator, 2026-11-11. The editor-in-chief (OS) read the final section in print
and left 35 comments. Revise the section to answer every comment, under the updated rules
(`spec/voice_textbook.md` version 0.2, especially the new §5 and §6; `spec/notation.md`;
`spec/formatting.md` §4 box table).

## Inputs

- The comments: `work/ch02/02-02/review_os.md`, table "Comments in the PDF" (35 rows, verbatim,
  with the text each marks where it could be extracted).
- His annotated PDF: `~/Downloads\book_print3.pdf`, PDF pages 7–10. Where a
  row says "(no text extracted)", look at the page (Read tool with `pages`) to find the spot.
- The section in the test book (`design_samples/book_test/`, BT): `BT/src/ch02_02.tex`,
  `BT/src/ch02_02_exercises.tex`, `BT/src/ch02_02_solutions.tex`, `BT/compute/ch02/ch02_02.py`.
- The editor's log `work/ch02/02-02/editor_log.md` (what was already changed and why).

## What the comments ask, in groups

1. **Sound and sentence craft.** The piston paragraph ("terrible sentence structure and sound"),
   the colon chains (two at the internal-energy paragraph, more on the last page), short
   paragraph openers ("For a compression the inequality reverses."), the odd word "light".
   Rewrite these passages in the voice of §5, within the limits of §6; run
   `python -X utf8 -I tools/prose_stats.py BT/src/ch02_02.tex` before and after (before: 2 short
   openers, 9.0 colons per 1,000 words).
2. **Science and precision.**
   - The definition of reversible "seems incomplete", and the opening of the Reversible change
     subsection is unclear (defining reversibility in general, or choosing one path?). Ground the
     definition in equilibrium between system and surroundings: a reversible change keeps the
     system in equilibrium with its surroundings at every stage, so an infinitesimal change in
     an external variable (pressure, or temperature for heat) reverses its direction. Then
     choose the reversible expansion as the case at hand.
   - State that the temperature of the gas drops during a sudden expansion before the bath
     restores it (his note on PDF page 7).
   - Strictly, the pressure and the other state functions of the gas are not defined during an
     irreversible change; the text that says the pressure "varies from place to place" should
     say this plainly.
   - The maximum-work argument can be made physically and briefly: on the reversible path no
     part of the gas's push is wasted, and raising the external pressure by any finite amount at
     any stage would compress the gas instead. Keep the area picture; shorten the rest.
   - The misconception statement reads like a true textbook statement; make it recognizable as
     the wrong idea (`spec/formatting.md` §4).
   - The lead example should be stated by its volumes (his comment: "shouldn't this be a given V
     rather than n and T?").
3. **Teaching.** The minus sign: say plainly that a more negative *w* means more work done by the
   gas. Cut the forward pointers to Sections 2.4 and 4.3 unless one is needed now (§6 item 4).
   Remove the repeated Math note content and shorten the long one; a Math note is never inside a
   box (`spec/formatting.md` §5a), so move the ∫d*x*/*x* note out of the Derivation box. Add his
   insert on why the text avoids writing ln *V*<sub>f</sub> − ln *V*<sub>i</sub> (logarithms of
   quantities with units), as a Math-note sentence or a "Notice that", not both. Check the figure
   reference he marks ("i believe this is Figure 2.1b").
4. **His small edits.** Apply the strike-outs and inserts as written ("while expanding",
   "which equals", "regardless of", the example of a gas expanding into empty space, "one
   during which", move the marked phrase to the sentence start), correcting spelling (nebula).
5. **Layout (both editions).** A little vertical space above every "Your turn" line, in the
   print style (`BT/opchem-print.sty`, `\step`) and the HTML (`BT/book_html.tex` or
   `BT/opchem.css`). The exercises: "font size and/or line spacing doesn't look quite nice
   enough". Compare the exercise list with the body text on the PDF page, adjust the
   `\exercise` and `\problem` layout minimally (size, leading, space between items, hanging
   label), and look at the result.
6. **Originality (orchestrator).** Figure panel (a) uses the shading convention of a well-known
   commercial figure (light area under the isotherm, darker rectangle for the one-step work).
   Change the design: for example, mark the work the one-step path gives up (the region between
   the isotherm and the rectangle) with a hatch and label it, so the figure's own message is the
   lost work. Update caption, alt text and long description (long description at most 150
   words).
7. **A piston schematic (orchestrator, optional).** If a small TikZ drawing of the cylinder,
   piston and external pressure lets the piston paragraph shrink to one or two sentences, draw
   it (`BT/figures/src/`, rules in `spec/figures_and_accessibility.md` §4). Skip it if the prose
   alone reads well.

## Leave alone

- Exercises and problems, except E2.5 and anything a change above makes inconsistent (OS did not
  read the exercises). E2.5 stays as it is; whether to replace it is still OS's question.
- The figure's vertical-axis label (still OS's question).
- Anything no comment or item above concerns. Do not pad toward the word target.

## Done when

- Every one of the 35 comments and items 5–7 has a row in `work/ch02/02-02/revision_log.md`
  (comment number, what you changed, or why not).
- Both editions build: PDF/UA-2 PASS; axe zero violations on the Chapter 2 pages, solutions and
  index at 320 px and desktop, details open and closed, no overflow.
- `prose_stats.py` within §6 limits.
- The revised files are copied to `work/ch02/02-02/revised/` (three .tex files, compute script,
  values file as `values_ch02_02.tex`, figure files, any new TikZ source).
