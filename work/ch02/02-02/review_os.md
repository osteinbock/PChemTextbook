# Section 2.2: editor-in-chief's review (pilot step 6)

Reviewer: O. Steinbock. Read the final section (PDF pages 7–10 and 16; web `Ch2.S2.html`)
before opening `editor_log.md` or `flags/`.

- Minutes spent: 30, reading Section 2.2 in the print PDF (exercises not included), plus an
  earlier look at the web edition (items 1–2 below). His annotated copy:
  `~/Downloads\book_print3.pdf`; the comments are listed at the end of this file.

## Errors and edits

| # | Where | What is wrong or what I changed | Kind (science, numbers, style, pedagogy, layout) |
| --- | --- | --- | --- |
| 1 | HTML, Worked example 2.1 | `align` displays: equals signs not aligned (pipeline CSS bug, fixed 2026-11-11) | layout |
| 2 | HTML, chapter summaries | bullet on its own line above the text (pipeline CSS bug, fixed 2026-11-11) | layout |

## Verdict

Would teach from it: as it stands / after my edits / not at all.

Interim (2026-11-11): "too early to say. i liked parts but ..."; OS benchmarks the section
against Atkins's treatment of reversible and isothermal reversible expansion (Topic 2A).

## Flag precision (after the verdict)

Open `flags/*.json` and mark each flag valid or not (a sample of 20 is enough).

## Comments in the PDF (extracted verbatim from book_print3.pdf, 2026-11-11)

PDF page numbers. "Marked text" is what the extraction found under the highlight or
strike-out; it can be off by a few words, and notes and inserts mark a position only.

| # | PDF page | Kind | Marked text | Comment |
| --- | --- | --- | --- | --- |
| 1 | 7 | highlight | on expanding | while expanding |
| 2 | 7 | highlight | 298 K that doubles its volume. In one sudden | needed? shouldnt this be a given V rather than n and T? |
| 3 | 7 | highlight | it does 1.24 kJ of work. If the outside pressure is instead lowered gradually, so that it always matches the pressure of the gas, it does 1.72 kJ. That gradual path, the reversible one, delivers the | feels wrong |
| 4 | 7 | note | (no text extracted) | also up to 1.72 |
| 5 | 7 | highlight | light | weird word choice |
| 6 | 7 | highlight | (no text extracted) | e.g., from |
| 7 | 7 | highlight | 𝑝ex times the area of the piston. When the gas moves the piston outward by a small distance, it moves this force back through that distance, and work is force times distance. | terrible sentence structure and sound |
| 8 | 7 | highlight | read | why plural? discussed an integral... |
| 9 | 7 | delete | and volumes in liters, Eq. 2.2and a liter-bar is | (delete) |
| 10 | 7 | insert | (no text extracted) | which equals |
| 11 | 7 | insert | (no text extracted) | such as astronomical neubula expanding into empty space. |
| 12 | 7 | delete | however | (delete) |
| 13 | 7 | insert | (no text extracted) | regardless of |
| 14 | 7 | highlight | A gas that expands always does work, and the amount is set by the pressure of the gas. | i thought this is true textbook statement. make it more clearly as wrong. |
| 15 | 7 | highlight | 1.00 molstop | weird |
| 16 | 7 | note | (no text extracted) | Explain/state that the temperature drops |
| 17 | 8 | note | (no text extracted) | this definition of reversible seems incomplete |
| 18 | 8 | highlight | i and f lie on the isotherm. | 'i' and 'f' ... not sure |
| 19 | 8 | note | (no text extracted) | Strictly speaking p and other functions of state are not defined during irreversible processes. |
| 20 | 8 | insert | (no text extracted) | this opening sounds weird and unclear. are you defining reversible path in general or selecting a specific one? |
| 21 | 8 | highlight | where 𝑛 is the amount of gas, 𝑅 the gas constant, 𝑇 the constant temperature, and ln the natural logarithm. | not sure this is needed ... more like if n and T are constant. |
| 22 | 8 | insert | (no text extracted) | Note that we avoid writing ln Vf - ln Vi because this ... introduces unnatural logarithmic units. |
| 23 | 9 | highlight | Math The last step of Derivation 2.1 uses ln 𝑎 − ln 𝑏 = ln(𝑎/𝑏): a difference of logarithms is the logarithm of a | we said this already |
| 24 | 9 | highlight | : a difference of logarithms is the logarithm of a ratio. Because ln 1 = 0, the rule with 𝑎 = 1 and 𝑏 = 𝑥gives ln(1/𝑥) = − ln 𝑥. Because ln 𝑥 rises steadily with 𝑥(its derivative 1/𝑥 is positive), it | too long |
| 25 | 9 | note | (no text extracted) | i believe this is Figure 2.1b |
| 26 | 9 | highlight | We can now account for the energy that the gas gives up as work: heat from the bath replaces it. The internal energy of an ideal gas depends only on its temperature: with no forces between the mole | 2 ugly colon sentence . i would start with U(T) and then say now we can account for ... smthg like that |
| 27 | 9 | insert | (no text extracted) | = p_{ex} \Delta V |
| 28 | 9 | note | (no text extracted) | Students might get confused by the minus sign ... more negative is more work done |
| 29 | 9 | highlight | For a compression the inequality reverses. | Don't overdo short opening sentences. it is a bad claude fingerprint |
| 30 | 9 | note | (no text extracted) | add a bit of a vertical space above the Your turn line. always do this |
| 31 | 10 | highlight | (no text extracted) | too many colons |
| 32 | 10 | highlight | can deliver, and the least a compressor must supply, at constant temperature between the same two states. Section 2.4 applies | move to sentence start |
| 33 | 10 | highlight | the same integral to an expansion in which no heat enters the gas. The Carnot cycle of Section 4.3 is built entirely from reversible steps, and for that reason it sets the upper limit on the efficie | not sure this means anything to the students at this point. let's use these forward looking statements sparingly |
| 34 | 10 | highlight | all isothermal expansions between two states, the reversible one, with | one during which |
| 35 | 10 | highlight | Section 2.2E2.1 A gas expands from | font size and/or line spacing doesnt look quite nice enough |
