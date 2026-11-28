# Editor log: Chapter 2 chapter-reader flags

Editor pass on `work/ch02/flags_chapter.json` (20 flags), 2026-11-11, in the sandbox
`sandboxes/c02`. Sections 2.1–2.3 were reviewed by the editor-in-chief, so they were changed only
where a flag showed a real error or an inconsistency with 2.4–2.5, and minimally. The chapter
opener (`src/ch02_opener.tex`) and the wrappers are outside the editor's files, so flags on them
are handed on, not applied.

Totals: 11 accepted (one in part), 1 rejected, 8 deferred.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | Argon *C*<sub>*p*,m</sub> is 20.786 (ideal gas, Shomate fit) in 2.3 and 20.83 (real gas, 1 bar) in Table 2.4, with neither basis named | 2.3: "The tabulated ideal-gas value for argon"; Table 2.4 note: the real-gas values at 1 bar "lie at or slightly above the ideal-gas values of Section 2.3" (helium is equal to four figures, hence "at or") |
| C2 | accept | Same split for nitrogen (29.12 vs 29.17) and carbon dioxide; 2.4 and 2.5 already state 298.15 K and 1 bar, 2.3 did not say "ideal gas" | 2.3: "In the same tables, nitrogen at room temperature has …" ties the nitrogen value to the ideal-gas tables; the Table 2.4 note (C1) names the relation. 2.5 unchanged (it states its conditions) |
| C3 | accept | The excess of *C*<sub>*p*,m</sub> − *C*<sub>*V*,m</sub> over *R* was given twice, as 2% (2.4) and 2.3% (2.5), first without its reason | Table 2.4 note keeps "slightly exceeds *R*" with a pointer to Section 2.5 and drops the percentage; `s24-tab-co2-dpct` removed from `ch02_04.py` |
| C4 | accept | 2.2 re-derived "U of an ideal gas depends only on T" with its own reason and a pointer to 1.2, after 2.1 established it | 2.2: one sentence, "Because the internal energy of an ideal gas depends only on its temperature (Section 2.1), an isothermal change … has ΔU = 0, …" |
| C5 | accept | Derivation 2.2 credited the fact to Section 2.2; it is established in 2.1 | 2.3: reference now points to Section 2.1 (`sec-ch02-systems`) |
| C6 | defer | Repetition of the ideal-gas picture across 1.2, 2.1 and 2.3; which section trims is an editorial choice across two chapters, and 2.1 and 2.3 are reviewed by the editor-in-chief with no error involved | none |
| C7 | defer (fix recommended) | Real serial-comma slip, but `src/ch02_opener.tex` is the orchestrator's file and outside the editor's files | none here; orchestrator to write "Every engine, battery, and metabolism" |
| C8 | defer | Opener content (Before you start, a number in Why it matters) is the orchestrator's and editor-in-chief's text | none |
| C9 | accept | 2.4 solution said "bar liter" and set `\bar\litre`; 2.2 and 2.5 use "liter-bar" and `\litre\bar` | `ch02_04_solutions.tex`: `\litre\bar`, "one liter-bar" |
| C10 | defer | "Isotherm" is first used, and plotted, in Section 1.4 ("Van der Waals isotherms"), so the `\term` belongs in Chapter 1, outside this chapter's files; marking it in 2.2 would define it after first use | none; for the Chapter 1 editor |
| C11 | accept in part | Bicycle pump appears in 2.2 E, 2.3 E, the 2.4 text and 2.4 P: accepted for the problem. Rejected for 2.4 E(b): the free expansion there asks for *q*, *w*, Δ*U* and Δ*T* and makes a new point for this section (an adiabatic change with no temperature change), which 2.2 E(b) does not | `ch02_04_exercises.tex`: P "A tire inflator compresses air …"; solution (c) "the inflator"; comment in `ch02_04.py` |
| C12 | defer | One or two math-skill items per chapter (spec) against one per section (packets) needs the part editor's or editor-in-chief's decision | none |
| C13 | accept | 2.4 and 2.5 cite "the power rule for derivatives" by name, but no place in the chapter states it | 2.4, at its first use by name: "By the power rule for derivatives, which multiplies a power by its exponent and lowers the exponent by one, …". Placed in 2.4 rather than in the reviewed 2.3 Math note, and stated in words to avoid a generic exponent letter (*k* and *n* are taken) |
| C14 | accept | Generic *A*, *B* in the 2.4 Math note against the packet's advice (Helmholtz energy, virial coefficient); trivial to avoid | 2.4 Math note: e<sup>ln *x*</sup> = *x*, so if ln *x* = ln *y*, then *x* = *y* |
| C15 | defer | A `\dbar` macro needs both wrappers, and đ versus δ is a notation decision (`notation.md` §3, provisional) | none |
| C16 | accept | Plain section numbers break silently if sections move; every target label exists | 30 references in 2.1–2.5 converted to `Section~\ref{…}` with the labels of `work/ch02/chapter_plan.json` and `work/ch01/chapter_plan.json` (comment lines untouched) |
| C17 | accept | "a problem at the end of the chapter" did not say which of ten problems | 2.4: "which P2.7 at the end of the chapter derives", in the plain-text form of `formatting.md` §9. `\ref` to an exercise label does not work in the HTML edition (exercises carry only a hypertarget, defined after the section text), so the number is plain text; P2.7 checked in the built PDF |
| C18 | fixed upstream | The orchestrator fixed the HTML anchors of Derivation and Example boxes in the wrapper | none here; checked in the rebuilt HTML (see below) |
| C19 | defer | An In practice environment must first be defined in both wrappers (orchestrator); converting the 2.5 liquefaction or 2.4 cloud paragraphs then needs the editor-in-chief's choice | none |
| C20 | reject (no change) | Information on the page budget (11,424 words against 21 pages), not a defect; scope fully covered | none; for the Part I budget |

## Deferred questions for the editor-in-chief

1. C6: trim the ideal-gas picture in 2.1 and 2.3 to a reference to Section 1.2, or keep the
   recall in each place?
2. C7, C8: apply the serial comma in the opener; add Sections 1.2–1.4 to Before you start and a
   number to Why it matters?
3. C10: make "isotherm" a `\term` in Section 1.4, where it is first used?
4. C12: keep "(Math skill)" on six items (one per section) or cut to two or three, and amend the
   spec accordingly?
5. C15: add `\dbar` to the wrappers, and đ*q* or δ*q*?
6. C19: define the In practice box, and convert the 2.5 liquefaction paragraphs (or the 2.4
   cloud paragraph)?

## Builds and checks

- Compute scripts `ch02_01.py` to `ch02_05.py` rerun without errors (`ch02_04.py` writes 150
  values; the unused `s24-tab-co2-dpct` and its print line removed).
- `build_figures.ps1`: all figures built. `build_print.ps1`: no undefined references;
  `PASS …\sandboxes\c02\book_print.pdf ua2`. The aux file confirms `exr-ch02-adi-irrev` = P2.7.
- `build_html.ps1`: built. C18 check: every Derivation and Example reference in Ch2.S1–S5 and the
  solutions now prints the box number, the same as print (Derivation 2.1–2.4, Example 2.1–2.5);
  the converted `Section~\ref` links print 1.2–1.4 and 2.1–2.5 correctly.
- axe-core 4.14 over the 12 Chapter 2 pages (Ch2, Ch2.S1–S5, Ch2.Sx1–Sx2, Chx1, Chx1.Sx1–Sx2,
  idx) at 320 px and 1000 px, details closed and open: 48 runs, 0 violations, no horizontal
  overflow at 320 px.
- Files changed in `sandboxes/c02`: `src/ch02_01.tex`, `src/ch02_02.tex`, `src/ch02_03.tex`,
  `src/ch02_04.tex`, `src/ch02_05.tex`, `src/ch02_04_exercises.tex`,
  `src/ch02_04_solutions.tex`, `compute/ch02/ch02_04.py` (and the regenerated outputs).
