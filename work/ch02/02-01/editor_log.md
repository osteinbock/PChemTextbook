# Editor log: Section 2.1 Systems, work and heat

Dress rehearsal, 2026-11-11. Files edited in `design_samples/book_test_s21/` (SB); copies in
`final/`. Five problems were flagged by several checkers; each was fixed once (rows marked
"same fix as").

## Decisions

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Eq. 2.1 read ΔU = q − w, contradicting notation.md §1 and every use of it | `ch02_01.tex` Eq. eq-ch02-sys-firstlaw: `q-w` → `q+w` |
| S2 | accept | Hand-typed 580 J contradicts \val{s21-qe-q} = 850 J and ΔU = 530 J | Quick example: `\SI{580}` → `\SI{\val{s21-qe-q}}` |
| S3 | accept | ΔE undefined; the quantity is ΔU | `\Delta E` → `\Delta U` (path subsection, first sentence) |
| S4 | accept | U is the state function, ΔU its change | Last paragraph: "Because $U$ is a state function, $\Delta U$ can be measured" |
| S5 | accept | Opening never said the stirred sample is insulated, though later text refers back to it | Lead: "…of work on an identical one in an insulated flask" |
| S6 | accept | British spelling | `ch02_01_exercises.tex`: idealised → idealized |
| N1 | accept | Same as S2 | same fix as S2 |
| N2 | accept | Same as S1 | same fix as S1 |
| N3 | accept | Same as S3 | same fix as S3 |
| N4 | accept | Same as S6 | same fix as S6 |
| N5 | defer | Whether "300 s" and "300 K" count as three significant figures is a book-wide convention the spec does not settle | none (question 1) |
| N6 | accept | Section 2.2 label exists; formatting.md §9 asks for \ref | "Section~2.2" → `Section~\ref{sec-ch02-work}`; it resolves in the merged book only (2.2 is not built in SB, so SB prints "??"). "Section 1.2" left typed: no label for the kinetic-theory section exists yet |
| ST1 | accept | Same as S1 | same fix as S1 |
| ST2 | accept | Same as S2 | same fix as S2 |
| ST3 | accept | Same as S3 | same fix as S3 |
| ST4 | accept | Same as S4 | same fix as S4 |
| ST5 | accept | Same as S6 | same fix as S6 |
| ST6 | accept | 41-word sentence over the 40-word cap, carrying two steps | Split after "attract one another."; second sentence "The internal energy then changes…" |
| ST7 | accept | Heat's definition sat at the end of the work paragraph, after the 2.2 pointer | Paragraph break moved: the heat definition now opens the molecular-scale paragraph that contrasts the two transfers; the suggested extra examples were not added (padding) |
| ST8 | accept | First sentence of "The first law" restated line 45 and the Key idea | Merged into "Because energy crosses its boundary only as heat or as work, the internal energy of a closed system changes by exactly the heat and the work it receives," |
| ST9 | accept | Box retold the two-samples case a third time and repeated "no measurement can say" | Box body shortened, opening with "A hot body contains not heat but rather internal energy." |
| ST10 | accept | Same as S5 | same fix as S5 |
| ST11 | accept | Lead stated the law a second time (Key idea above, Eq. 2.1 below); defined once, in bold, at Eq. 2.1 | Lead ends "The rule of that account is the first law of thermodynamics." |
| ST12 | accept | Two "whatever" phrases in the defining sentence | "…fixed by the present state of the system and not by the history that led there." |
| ST13 | defer | Title is verbatim from the outline, which the editor may not change | none (question 2) |
| ST14 | accept | Same as N6 | same fix as N6 |
| P1 | accept | Same as S1 | same fix as S1 |
| P2 | accept | Same as S2 | same fix as S2 |
| P3 | accept | Same as S3 | same fix as S3 |
| P4 | accept | Same as S4 | same fix as S4 |
| P5 | accept | Same as S5 | same fix as S5 |
| P6 | accept | Repetition is real; fixed where quoted (the box, via ST9) and at line 132 (via ST8) | Lead sentence kept (the "accordingly" sentence builds on it); the closing line of the path subsection kept (it states the point for paths, not the measurement point) |
| P7 | accept | The step from a sum of dU to an integral was skipped before the closed-path integral | Math note: "gives the same ΔU, written $\int_\mathrm{i}^\mathrm{f}\mathrm{d}U=U_\mathrm{f}-U_\mathrm{i}$"; still four sentences |
| P8 | accept | No exercise tested open/closed/isolated or diathermic/adiabatic | New exercise `exr-ch02-sys-classify` (after the argon exercise, so no renumbering of the script's comments) with full solution; no numbers |
| P9 | accept | Solutions skipped n × R × T and the 0.85/2.50 division | Solutions show both; new keys `s21-R` (8.314) and `s21-p2-frac` (0.34) in the compute script. The text's 3.72 kJ left as is: there it illustrates pressure independence, not a calculation |
| P10 | accept | Same as S6 | same fix as S6 |
| B1 | accept | Same as S1 | same fix as S1 |
| B2 | accept | Same as S2 | same fix as S2 |
| B3 | accept | Same as S3 | same fix as S3 |
| B4 | accept | Same as S6 | same fix as S6 |

## Counts

| Checker | Flags | Accepted | Rejected | Deferred |
| --- | --- | --- | --- | --- |
| Science | 6 | 6 | 0 | 0 |
| Numbers | 6 | 5 | 0 | 1 |
| Style | 14 | 13 | 0 | 1 |
| Pedagogy | 10 | 10 | 0 | 0 |
| Build | 4 | 4 | 0 | 0 |
| Total | 40 | 38 | 0 | 2 |

Distinct problems: 19. Seven were flagged by several checkers: the sign of Eq. 2.1, 580 J, ΔE and
"idealised" by all five; "ΔU is a state function" and the missing insulation by three; the typed
Section 2.2 by two.

## Deferred questions for the editor-in-chief

1. Does the book read integers with trailing zeros, such as 300 s and 300 K, as three
   significant figures, or must chosen inputs show their precision (for example 5.00 min)?
2. Should the section title take the serial comma, "Systems, work, and heat", in the outline and
   the book?

## After editing

- Compute script rerun; figures rebuilt; print build PDF/UA-2 PASS (veraPDF); LaTeXML
  "Conversion complete: No obvious problems". The only new warning in both builds is the expected
  missing target `sec-ch02-work` (Section 2.2 is not built in SB; it resolves in the merged book).
- axe-core: 28 runs (Chapter 2 opener, 2.1, summary, exercises, Solutions, Chapter 2 solutions,
  index; 320 px and 1000 px; details closed and open), 0 violations, no overflow at 320 px.

- Word count 2,216 (prose_stats), below the 2,560–3,840 range; the target is not a floor, and
  the outline's scope (system and surroundings, heat and work in transit, sign convention,
  internal energy, ΔU = q + w, Math note on state functions) is fully covered. No padding added.
