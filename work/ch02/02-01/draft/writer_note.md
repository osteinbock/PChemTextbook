# Writer note: Section 2.1 Systems, work and heat

Dress rehearsal `rehearsal-2.1-2.3`, writer draft, November 11, 2026. Sandbox:
`design_samples/book_test_s21/` (SB).

## Files

| File | Contents |
| --- | --- |
| `SB/src/ch02_01.tex` | the section: Key idea, lead, five subsections, two figures, Math note, Quick example, Example 2.1, Common misconception |
| `SB/src/ch02_01_exercises.tex` | E2.1–E2.5 (E2.4 is the math-skill item), P2.1–P2.2 |
| `SB/src/ch02_01_solutions.tex` | full worked solutions for all seven items |
| `SB/compute/ch02/ch02_01.py` | every number (keys `s21-…`), alt text and long descriptions; writes `SB/compute/out/ch02_01.tex` and `SB/figures/src/ch02_01_values.tex` |
| `SB/figures/src/ch02_01_signs.tex` | Figure 2.1, system, boundary and surroundings with the sign convention (TikZ) |
| `SB/figures/src/ch02_01_paths.tex` | Figure 2.2, the same energy as stirring work or as heat from a hot plate (TikZ; energy from the values file) |

Labels: `sec-ch02-systems`, `eq-ch02-sys-firstlaw`, `fig-ch02-sys-signs`, `fig-ch02-sys-paths`,
`ex-ch02-sys-boundary`, `exr-ch02-sys-signs`, `-du`, `-q`, `-cycle`, `-argon`, `-coil`, `-engine`.

## Build results

- `build_figures.ps1`: both schematics built as PDF and SVG with text kept as text (signs 14,
  paths 19 text elements); I looked at both renders and fixed one fill artifact on the
  insulation band.
- `build_print.ps1`: veraPDF PDF/UA-2 **PASS**; no undefined references, no overfull boxes.
  Section 2.1 runs from printed page 5 to 7 (PDF pages 7–9), about 2.5 pages, ending in the left
  half of page 7; exercises follow on page 7, solutions on page 15. I looked at all four pages.
- `build_html.ps1`: "Conversion complete: No obvious problems"; the section page `Ch2.S1.html`
  has three box titles, both figures with alt text and a "Long description" panel.
- axe-core 4.14 per `tools/axe/HOW_TO_AUDIT.md`, all 33 pages, at 320 px and 1000 px with details
  closed and open (132 runs): **0 violations**, no page wider than 320 px.
- `prose_stats.py`: 2,263 words, 113 sentences, median 20 words, 7 short sentences (3.1 per
  1k), 24 paragraphs, 0 short openers, 1 colon (0.4 per 1k), 0 short pairs. The first draft had
  a median of 26 words; I split the long sentences.

## Registry

No values added. The only registry input is the gas constant, through `gas_constant()`
(k_B times N_A). Every other number is a chosen condition (an amount, a temperature, a current, a
time, a heat or a work), set once in the compute script and passed through `\val` like the
computed results, as Section 2.2 does.

## What I was unsure about

1. **3RT/2 per mole from Section 1.2.** The internal-energy subsection says the translational
   kinetic energy of a monatomic ideal gas is 3RT/2 per mole "(Section 1.2)". The outline lists
   kinetic energy of molecules in 1.2 but I could not read that section (the test book's
   Chapter 1 is a different sample). If 1.2 states the mean kinetic energy only per molecule
   (3k_BT/2), the reference still holds but the step to per mole is not shown.
2. **Cross-references to 1.2 and 2.2 are plain text** ("Section~2.2", "Section~1.2"), as 2.2 does,
   because those labels do not exist in my sandbox. After the merge, `Section~2.2` could become
   `Section~\ref{sec-ch02-work}`.
3. **Terms that later sections may also define.** I bolded `adiabatic` (wall) and `diathermic`
   here, because the scope "system and surroundings" needs them. Section 2.4 (Adiabatic changes)
   should then use "adiabatic" without a second `\term`, or the index gets two entries.
4. **Internal energy of an ideal gas depends only on T** is stated here with its molecular
   reason, as the packet allowed, so 2.2 can refer back. 2.2 currently gives its own one-line
   reason as well; the editor may want to shorten one of the two.
5. **"Following IUPAC"** in the Notice-that paragraph on the other sign convention. I read this as
   a statement of the book's convention, not a citation; a checker may disagree.
6. **The hot-plate path has w = 0**, with the work of the water's expansion against the
   atmosphere called negligible without a number (it would need the expansion coefficient of
   water from the registry). The caption says the term is neglected.
7. **Length.** The draft has about 2,260 words of prose by `prose_stats.py` (which drops inline
   math and display equations), below the 2,560-word lower end of the target. The outline's
   scope is covered; I stopped rather than pad (`style_guide.md` §13). The PDF pages are given
   above.

## Notation

- No new symbols in the text. Electrical work is written in words (voltage times current times
  time), because current, voltage, power and time have no entries in `spec/notation.md` (and *t*
  appears only in *t*<sub>1/2</sub>). If later sections need them, I propose *I* (electric
  current), *P* (power) and *t* (time); *V* for voltage would collide with volume, so
  Δ*φ* (electric potential difference) is the IUPAC alternative.
- The packet suggested đ*q* for an inexact differential. I did not need it: the Math note says
  there is no Δ*q* and that *q* and *w* stand for the amounts transferred along a path. I propose
  adding đ*q*, đ*w* to `spec/notation.md` §3 before Section 2.5 (exact differentials) needs them.
- The Math note uses ∮d*U* = 0 for a closed path (a mathematical operator, not a quantity
  symbol). Section 4.3's Math note covers cyclic integrals in full; this is a one-clause preview.

## Rules I could not follow, or bent

- `spec/formatting.md` §5 lists an "In practice" box, but neither `opchem-print.sty` nor
  `book_html.tex` in the sandbox defines `practice`, so I used none.
- None otherwise.
