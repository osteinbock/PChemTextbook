# Editor log: Section 21.2 Representations and character tables

Editor agent, 2026-11-15. Brief `work/prompts/part4_checks/21.2_editor.md` (with `editor_common_v4.md` and
`writer_part4_2026-11-15.md`). Sandbox `sandboxes/s212`. Files changed: `src/ch21_02.tex`, `src/ch21_02_practice.tex`,
`src/ch21_02_solutions.tex`, `compute/ch21/ch21_02.py`, `figures/src/ch21_02_porbitals.tex` (and the generated
`compute/out/ch21_02.tex`, `figures/src/ch21_02_values.tex`, `figures/ch21_02_porbitals.{pdf,svg}`).

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 (error) | accept | Misreading both d orbitals gives chi(C2) = -3 and whole numbers; the printed -1 is one orbital | C21.1(c) now "takes C2 to reverse d_xy"; the script derives the slip by flipping the d_xy entry of D(C2) and asserts the fractions; the solution says how the character falls (all through \val) |
| N2 | accept | Orders and class sizes go through \val (orchestrator) | Script writes spelled-out counts (s212-c2v-h-word, -c3v-h-word, -c3v-n-sv-word, -c2v-nclass-word) from h, class sizes and class count; used in the lead, both captions and the reduction paragraph; "one plus two" is now $1+2=3$ from keys; P21.6 solution says "chi(E) = 4, the number of vectors" |
| N3 | accept | Unused keys hinder auditing | Removed the eight unused keys (assertions kept); s212-c3v-a2-quad stays written (an empty table cell, asserted empty because Table 21.2's note says A2 has none) |

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 (error) | accept | Same as N1 | As N1 |
| S2 | accept | Tangential H functions give A2 + E | Closing paragraph: "every set of three functions, one on each hydrogen atom, that the mirror plane through its own atom leaves unchanged" |
| S3 | accept | Degeneracy is within one E pair of orbitals or vibrations | "The two orbitals or vibrations that form one E pair also share one energy, in any molecule of the group"; "members of an E pair" |
| S4 | accept | A general function is a sum of species | Lead: "Every orbital of water falls into one of four such rows, and any other function of the coordinates, or displacement of its atoms, is a sum of pieces that do"; third paragraph adds "or into a sum of them"; Table 21.1 caption "is one of them or a sum of them" |
| S5 | accept | The 1/2 rule refers to a C2 perpendicular to the principal axis first | Rule now names the perpendicular C2 axis, or a vertical plane in groups without one such as C2v and C3v |
| S6 | accept | Primes only without an inversion center; orbitals lowercase | "horizontal mirror plane but no inversion center"; a' and a''; "Larger groups" replaced (style S12) |
| S7 | reject | Every group of the section and chapter has real characters and the packet excludes complex ones; the checker itself proposes no change now | none |
| S8 | accept | Psi4's labels are printed in 20.3, not 20.4 | Citation changed to sec-ch20-hartreefock |
| S9 | accept | Unsourced history | "once an anesthetic and now" dropped |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The species E must be upright in the italic statement | \textup{E} |
| S2 | accept | Book production machinery; "easy" | "rules that serve as a check on any table"; the script sentence deleted (the captions already say the tables are checked) |
| S3 | accept | Repeats the Method | "A student may ask..." two sentences deleted |
| S4 | accept | Trace defined three times | Text: "from the top left to the bottom right, is its trace"; Math note now opens with the basis independence |
| S5 | accept | Signature connectives | "Accordingly, one number per operation..."; "Accordingly, the three stretches form..." |
| S6 | accept | "at sight", "earns its place" | "by inspection"; "The formula is needed for bases..." |
| S7 | accept | Said twice | Figure reference moved into the "by inspection" sentence; the separate sentence deleted |
| S8 | accept | Flourish and overstatement | As science S3 |
| S9 | accept | Cite items by number | \ref{prc-ch21-chr-product} in C21.2 and its solution |
| S10 | accept | Awkward wording; proper use of "Note that" | "Note that some books ...; this book follows the choice that gives the labels of ..." |
| S11 | accept | h already defined | "where h is the order of the group and" removed |
| S12 | accept | Marks depend on the operations, not group size | "Groups with an inversion center or a horizontal mirror plane need two further marks" |
| S13 | accept | D'(C2) already carries one function into another | "the first operation we meet that turns one function into a combination of two" |
| S14 | accept | Same as science S4 | As science S4 |
| S15 | accept | Same as science S2 | As science S2 |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 (error) | accept | Same as N1 | As N1 |
| P2 (error) | accept | Same as science S2 | As science S2 |
| P3 | accept | Planar water and primes | One sentence: the molecular plane is a sigma_h only when perpendicular to the principal axis or the only element besides E; water's plane contains C2, so it is a sigma_v and Table 21.1 has no primes |
| P4 | accept | M^-1 undefined | Math note: "the inverse undoes what M does, so that M M^-1 is the unit matrix 1 of Section 20.2" |
| P5 | accept | Rotation formula needs a check | One sentence: (1, 0) goes to (cos, sin) and (0, 1) to (-sin, cos), any point a sum of these; the script asserts the two columns |
| P6 | accept | P21.2 asked what the text prints | P21.2 now turns xz by C3 (to -0.5 xz + 0.866 yz) and asks why (xz, yz) is an E pair in C3v but splits in C2v; new script function prc_ch21_chr_pair() asserts it; solution rewritten |
| P7 | accept | Same as style S3 | As style S3 |
| P8 | accept | Same as science S4 | As science S4 |
| P9 | accept | R_z repeated print | P21.5 now asks for R_x (B2: kept by E and by the molecular plane, the plane of the turn); new prc_ch21_chr_rotation() asserts B2; solution rewritten with the B2 keys |
| P10 | accept | Your turn copied the example | Your turn also asks why the result must agree with the stretches; the bracketed answer says so |
| P11 | reject | The set already has six items and three challenges, and P21.2 now covers new ground (flag P6); a seventh item is not a minimal edit | none |
| P12 | accept | Same as style S13 | As style S13 |
| P13 | accept | Same as style S9 | As style S9 |
| P14 | accept | The x arrow read as the line of y | Axis inset x arrow at 235 degrees (was 198), inset raised; p_x lobes slanted the same way (235/55); figure rendered and inspected; still needs the human schematic review |
| P15 | accept | Diagonal shortcut for checking the display | Math note 1: "For diagonal matrices, such as water's, the rule reduces to multiplying matching diagonal entries, and the order makes no difference; in general it does" |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 (error) | accept | Key s212-chl3-e written twice; P21.6 printed chi(E) = 1 | Coefficients renamed s212-chl3-n-{a1,a2,e}(-sum); the script now stops if any key is written twice; P21.6 solution prints chi(E) = 4 (checked in the PDF) |
| B2 | defer | Book-level (opchem.css styles .ltx_font_italic only inside theorems); the brief says leave it | none |
| B3 | accept | Both tables scrolled at 320 px; E row's quadratic cell cut | Quadratic column moved into a table note under each table (packet section 9 fallback), captions and the text ("The last column of a table and the note under it"), C21.1 and its solution updated; print tables now need no \tabcolsep change |
| B4 | accept | Reduction broke mid-bracket across columns | \\* inside each bracketed sum (2p reduction and Worked example; also the P21.6 solution); print checked |
| B5 | accept | P21.3 lost its hanging indent after the display | Parts (a)-(c) now precede the matrices ("given below ... The matrices are"), so the display ends the item; print checked |
| B6 | defer | Book-level (print TH tagging); the brief says leave it | none |
| B7 | defer | Book-level (row headers in postprocess_html.py) | none |
| B8 | accept | Shaded cells meant -1 while shaded lobes meant + | Cell fill dropped (values file writes white for every cell) |
| B9 | defer | Book-level, with B2 (header cells as text) | none |

## Counts

Numbers 3 accepted. Science 8 accepted, 1 rejected. Style 15 accepted. Pedagogy 14 accepted, 1 rejected. Build 5
accepted, 4 deferred (book-level). No heading renamed (the four subsection headings state the physics and follow the
packet).

## Builds and checks (2026-11-15, after the edits)

- `compute/ch21/ch21_02.py`: every assertion passes; 138 keys, none written twice (now asserted).
- `build_figures.ps1`: all short-book scripts pass; `ch21_02_porbitals` PDF + SVG (53 text elements), rendered and
  inspected (oblique x axis, no cell shading).
- `build_print.ps1`: veraPDF **PASS** (PDF/UA-2). No overfull boxes from this section. `column_gaps.py` pages 9–13:
  0 columns with a gap over 10 percent. Pages inspected: the reductions no longer break inside a bracket; P21.3 keeps
  its indent; P21.6 solution prints chi(E) = 4 and 2A1 + E.
- `si_comma_check.py`: 0 hits. `prose_stats`: 3381 words (target 3,200, range 2,560–3,840), median 19, short 1.5 per
  1,000, colons 0.9 per 1,000, short pairs 0; the one "short opener" it reports is the table note, not a paragraph.
- `build_html.ps1`: conversion complete. Headless axe over every page of the short book (39 pages, 156 runs):
  **0 violations, no page wider than 320 px**. A 320 px probe of Ch21.S2: Table 21.1 is 283 px in its 283 px
  container, Table 21.2 256 px; neither scrolls. axe.min.js removed.

## Deferred questions for the editor-in-chief / orchestrator

1. B2, B9: in HTML the italic operation symbols in the table headers render upright bold (opchem.css), and the
   sigma-v-prime header reads with an empty-base script. A book-level fix (.ltx_font_italic everywhere, or math headers
   with a text name added by postprocess_html.py) would serve 21.3 and the data collections too.
2. B6: print table header rows are tagged TD, book-wide (tagging key for header rows).
3. B7: character-table species labels as row headers (th scope="row") in HTML.
4. The writer's Chapter 21 notation proposals (operations italic, species upright, chi, Gamma, D(R) via \vect, n(Gamma_i))
   remain pending in the writer note.
